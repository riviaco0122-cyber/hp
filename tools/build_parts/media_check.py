# -*- coding: utf-8 -*-
# build.py の一部：アキヤド：民泊できる？1分診断（media/minpaku-check.html）。
# 仕様は docs/tools/minpaku-check.md だけを正とする（質問・判定・点数・数字と出典・案内するプラン・GA4 イベント）。
# 文言と数字はここ（Python）に置き、判定の計算は js/check.js が行う。見た目は css/check.css（このページだけで読む）。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。

CHECK_SLUG = "minpaku-check"

# 質問（仕様 2章）。(名前, 質問, 補足, [(値, 選択肢)])。5問目は面積と状態の2つを1画面で聞く
CHECK_QUESTIONS = [
    [("place", "物件のある都道府県は？", "place", "select")],
    [("type", "建物の種類を選んでください", "",
      [("house", "一戸建て"), ("condo", "マンション・アパートの1室")])],
    [("zone", "用途地域はわかりますか？", 'zone',
      [("unknown", "わからない｜旅館業と民泊新法、両方の場合の結果を出します"),
       ("both", "旅館業も民泊新法もできる地域｜第一種住居・第二種住居・準住居・近隣商業・商業・準工業地域、用途地域の指定がない区域"),
       ("minpaku", "民泊新法だけできる地域｜低層住居専用・中高層住居専用・田園住居地域、工業地域"),
       ("indx", "どちらも難しい地域｜工業専用地域"),
       ("chosei", "個別の相談が必要な地域｜市街化調整区域")])],
    [("hazard", "大雨のときの水や、がけ崩れの心配はありますか？", 'hazard',
      [("none", "ハザードマップで確かめて、色は付いていなかった"), ("colored", "川・海・がけの近くで心配がある（色が付いていた）"), ("unknown", "わからない")])],
    [("area", "家の広さは、どれくらいですか？", "",
      [("lt60", "小さめ（2DKくらいまで）"), ("m60", "ふつうの一戸建て（3〜5LDKくらい）"), ("m150", "大きめの家・古民家"), ("gt200", "とても大きい（部屋が10以上など）")]),
     ("state", "建物の状態は？", "",
      [("ready", "今すぐ住める"), ("care", "掃除や小さな修理が必要"), ("major", "雨もり・傾きなど、大きな修理が必要")])],
    [("goal", "この家を、どうしたいですか？", "",
      [("sell", "売りたい・手放したい"), ("lend", "貸したい・任せたい"), ("start", "自分で宿をはじめたい"), ("undecided", "まだ決めていない")])],
]
# 1問目の選択肢（47都道府県を地方ごとに）。値は都道府県名のまま（稼働率のデータのキーと同じ）
CHECK_REGIONS = [
    ("北海道・東北", "北海道 青森県 岩手県 宮城県 秋田県 山形県 福島県"),
    ("関東", "茨城県 栃木県 群馬県 埼玉県 千葉県 東京都 神奈川県"),
    ("中部", "新潟県 富山県 石川県 福井県 山梨県 長野県 岐阜県 静岡県 愛知県"),
    ("近畿", "三重県 滋賀県 京都府 大阪府 兵庫県 奈良県 和歌山県"),
    ("中国", "鳥取県 島根県 岡山県 広島県 山口県"),
    ("四国", "徳島県 香川県 愛媛県 高知県"),
    ("九州・沖縄", "福岡県 佐賀県 長崎県 熊本県 大分県 宮崎県 鹿児島県 沖縄県"),
]
CHECK_PREFS = [p for _, ps in CHECK_REGIONS for p in ps.split()]
# 都道府県別の客室稼働率（観光庁 宿泊旅行統計調査。tools/lodging_occupancy.py が作る。仕様 3-3）
with open(os.path.join(OUT, "tools", "data", "lodging-occupancy.json"), encoding="utf-8") as _f:
    CHECK_LODGING = json.load(_f)
assert all(p in CHECK_LODGING["prefs"] for p in CHECK_PREFS), "lodging-occupancy.json に都道府県が足りない"

CHECK_HELP = {
    "place": '都道府県ごとの宿の埋まり方（観光庁の統計）で、売上の目安を計算します。',
    "zone": ('用途地域は、土地ごとに建ててよい建物を決めた区分です。<b>1年中営業できる「旅館業」の許可がとれるかは、これで決まります。</b>'
             'わからなければ、両方の場合の結果を出します。<br>調べ方：市町村のウェブサイトの「都市計画図」、国土交通省の'
             '<a href="https://www.reinfolib.mlit.go.jp/" target="_blank" rel="noopener">不動産情報ライブラリ</a>（住所で地図を開く）、'
             '市町村の都市計画の窓口（住所を伝えて聞く）、家を買ったときの重要事項説明書。'),
    "hazard": 'ハザードマップは、災害の心配がある場所を色で示した地図です。<a href="https://disaportal.gsi.go.jp/" target="_blank" rel="noopener">国土交通省のサイト</a>で、住所を入れると見られます。わからなければ、そのまま進めます。',
}

# 下田の宿の1年目の月別稼働率（仕様 3-3。docs/brand/experience.md 確認済み。開業月の7月を除く）
CHECK_OCC_AVG = 53          # 下田の宿の1年目の平均稼働率（%。8月58・9月60・10月52・11月33・12月71・1月39・2月57・3月61）
CHECK_BASE_PREF = "静岡県"   # 下田の宿がある県。ほかの県は、この県との宿の需要の差（全体の客室稼働率の比）で調整する
CHECK_ADR = 2.1             # 1泊の料金の初期値（万円）。下田の宿の試験営業 売上 約100万円 ÷（約92日 × 稼働率 約52%）
CHECK_MARGIN = 45           # 手元に残る割合（%）。下田の宿の試験営業 営業利益 約45万円 ÷ 売上 約100万円（家賃を含む）
CHECK_START_COST = [350, 450]  # はじめにかかる費用（万円。オーナーの事例の総予算）
CHECK_CASE_MONTHLY = [40, 55]  # オーナーの事例の月の売上（万円。docs/brand/experience.md・サービスページと同じ出典）
CHECK_CASE_SRCS = ["case-rental-house-inn-first-year", "case-owner-setouchi-cycling", "case-owner-castle-town-nagaya", "case-owner-satoyama-airdna"]

CHECK_FAQ = [
    ("用途地域がわからなくても、診断できますか？",
     "できます。「わからない」を選ぶと、旅館業の許可がとれた場合と、民泊新法で届け出た場合の、両方の結果を出します。用途地域は、市町村の都市計画図や国土交通省の不動産情報ライブラリで調べられます。ご相談いただければ、私たちが無料で調べます。"),
    ("民泊新法と旅館業は、何が違いますか？",
     "民泊新法（住宅宿泊事業）は、住居専用地域でも届出ができますが、営業は年180日までです。旅館業（簡易宿所）は通年で営業できますが、営業できる用途地域が決まっています。"),
    ("診断で出る売上は、私の家でも見込めますか？",
     "お約束するものではありません。表示する数字は、観光庁の統計（都道府県別の稼働率）と、オーナーの事例、私たちが下田で開業した宿の実績から計算した目安です。その場所の料金の相場や建物の状態は、現地を見て無料で確かめます。"),
    ("47都道府県のどこでも、診断できますか？",
     "できます。宿の埋まり方は、観光庁の宿泊旅行統計調査の都道府県別の数字を使います。同じ県の中でも、観光地か、駅から近いかで大きく変わるため、目安としてご覧ください。"),
]


def _opt_text(t):
    main, _, sub = t.partition("｜")
    return f'<span class="mchk__opt-main">{e(main)}<small>{e(sub)}</small></span>' if sub else e(main)


def _check_select(name, qid):
    groups = "".join(f'<optgroup label="{e(r)}">' + "".join(f'<option value="{p}">{p}</option>' for p in ps.split()) + "</optgroup>"
                     for r, ps in CHECK_REGIONS)
    return (f'<div class="mchk__select"><select name="{name}" aria-labelledby="{qid}">'
            f'<option value="" selected disabled>選んでください</option>{groups}</select></div>')


def _check_step(i, groups):
    n = len(CHECK_QUESTIONS)
    multi = len(groups) > 1
    inner = []
    for gi, (name, q, help_key, opts) in enumerate(groups):
        qid = f"mchk-q-{name}"
        if opts == "select":
            help_html = f'<p class="mchk__help">{CHECK_HELP[help_key]}</p>'
            inner.append(f'<div class="mchk__group"><h2 class="mchk__q" id="{qid}" tabindex="-1">{e(q)}</h2>{help_html}{_check_select(name, qid)}</div>')
            continue
        items = "".join(f'<label class="mchk__opt"><input type="radio" name="{name}" value="{v}"><span>{_opt_text(t)}</span></label>' for v, t in opts)
        help_html = f'<p class="mchk__help">{CHECK_HELP[help_key]}</p>' if help_key else ""
        head = (f'<h2 class="mchk__q" id="{qid}" tabindex="-1">{e(q)}</h2>' if gi == 0 and not multi else
                f'<p class="mchk__subq" id="{qid}">{e(q)}</p>')
        inner.append(f"""<div class="mchk__group" role="radiogroup" aria-labelledby="{qid}">{head}{help_html}
            <div class="mchk__opts mchk__opts--{len(opts)}">{items}</div></div>""")
    title = (f'<h2 class="mchk__q" tabindex="-1">広さと状態は？</h2>' if multi else "")
    return f"""          <section class="mchk__step" data-step="{i}" data-multi="{1 if multi else 0}"{"" if i == 1 else " hidden"} aria-label="質問 {i} / {n}">
            {title}{"".join(inner)}
          </section>"""


def _check_chart():
    """選んだ都道府県の、簡易宿所の月ごとの客室稼働率（棒は js/check.js が描く）"""
    return """<figure class="mchk-chart" data-out="chart">
              <figcaption class="mchk-chart__cap"><b data-out="chartTitle"></b><span>簡易宿所の客室稼働率・月別</span><span class="mchk-chart__avg" aria-hidden="true" data-out="chartAvg"></span></figcaption>
              <div class="mchk-bars" aria-hidden="true">
                <span class="mchk-bars__avg"></span>
                <ol data-out="bars"></ol>
              </div>
            </figure>"""


def media_check_page():
    n = len(CHECK_QUESTIONS)
    steps = "\n".join(_check_step(i, g) for i, g in enumerate(CHECK_QUESTIONS, 1))
    labels = {name: ({p: p for p in CHECK_PREFS} if opts == "select" else {v: t.partition("｜")[0] for v, t in opts})
              for groups in CHECK_QUESTIONS for name, _, _, opts in groups}
    order = [name for groups in CHECK_QUESTIONS for name, _, _, _ in groups]
    short = dict(place="場所", type="建物", zone="用途地域", hazard="災害の心配", area="広さ", state="建物の状態", goal="ご希望")  # 相談のメッセージ欄に入れる見出し
    plans = {sv["key"]: dict(name=sv["name"], who=sv["eyebrow"], title=sv["title"].replace("\n", ""), href=f"{sv['slug']}.html")
             for sv in MEDIA_SERVICES}
    data = dict(n=n, labels=labels, order=order, short=short, plans=plans, occAvg=CHECK_OCC_AVG, caseMonthly=CHECK_CASE_MONTHLY,
                base=CHECK_BASE_PREF, adr=CHECK_ADR, margin=CHECK_MARGIN, cost=CHECK_START_COST, year=CHECK_LODGING["year"],
                occ={p: CHECK_LODGING["prefs"][p] for p in CHECK_PREFS + ["全国"]})
    srcs = "".join(f'<li><a href="media/{sl}.html">{e(ARTICLE_BY_SLUG[sl]["title"])}</a></li>' for sl in CHECK_CASE_SRCS if sl in ARTICLE_BY_SLUG)
    crumbs = media_crumbs([("アキヤド", "media.html"), ("民泊できる？1分診断", "")])
    score_rows = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{p}点</td><td>{e(d)}</td></tr>" for k, p, d in [
        ("宿にできるか", 40, "旅館業できそう 40／民泊新法のみ 25／わからない・要相談 20／難しい 0"),
        ("災害", 20, "色なし 20／わからない 10／色あり 5"),
        ("建物の状態", 25, "すぐ住める 25／手入れが必要 15／大きな修繕が必要 5"),
        ("広さ", 15, "60〜150㎡ 15／150〜200㎡ 12／60㎡未満 8／200㎡超 8")])
    body = f"""    <section class="mhero mchk-hero">
      <div class="container">{crumbs}
        <p class="mhero__en">Check</p>
        <h1 class="mhero__title mchk-hero__title">空き家で民泊できる？<br>1分診断</h1>
        <p class="mchk-hero__lead">6つの質問に答えると、宿として営業できそうかと、目安の点数、都道府県の統計から計算した売上の目安がわかります。</p>
        <ul class="mchk-hero__chips"><li>全{n}問</li><li>約1分</li><li>名前・連絡先の入力なし</li></ul>
      </div>
    </section>

    <section class="mchk-sec">
      <div class="container">
        <div class="mchk" id="mchk">
          <noscript><p class="mchk__noscript">この診断は JavaScript を使います。ブラウザの設定で有効にしてください。</p></noscript>
          <div class="mchk__panel" id="mchk-panel">
            <div class="mchk__top">
              <button type="button" class="mchk__back" hidden><span aria-hidden="true">←</span> 戻る</button>
              <p class="mchk__count" aria-live="polite">質問 <b>1</b> / {n}</p>
            </div>
            <div class="mchk__progress" role="progressbar" aria-label="進み具合" aria-valuemin="0" aria-valuemax="{n}" aria-valuenow="1"><i style="width:{100 / n:.2f}%"></i></div>
            <form class="mchk__form" onsubmit="return false">
{steps}
              <div class="mchk__nav"><button type="button" class="mbtn mchk__next" disabled>次へ</button></div>
            </form>
          </div>

          <div class="mchk__result" id="mchk-result" hidden>
            <div class="mchk-res__head">
              <h2 class="mchk-res__title" tabindex="-1">診断の結果</h2>
              <button type="button" class="mchk__retry">はじめからやり直す</button>
            </div>
            <div class="mchk-res__grid">
              <div class="mchk-card mchk-score">
                <p class="mchk-card__label">宿としての目安</p>
                <p class="mchk-score__num"><b data-out="score">0</b><small>/ 100点</small></p>
                <p class="mchk-score__band" data-out="band"></p>
                <div class="mchk-meter" aria-hidden="true"><i data-out="meter"></i><span style="left:45%"></span><span style="left:70%"></span></div>
                <p class="mchk-meter__legend" aria-hidden="true"><span>宿以外の道も</span><span>条件しだい</span><span>有望</span></p>
                <ul class="mchk-break" data-out="break"></ul>
              </div>
              <div class="mchk-card mchk-law">
                <p class="mchk-card__label">宿にする2つの方法と、売上の目安</p>
                <ul class="mchk-law__list" data-out="law"></ul>
              </div>
            </div>

            <div class="mchk-card mchk-nums">
              <p class="mchk-card__label">売上のシミュレーション</p>
              <div class="mchk-adr">
                <label class="mchk-adr__label" for="mchk-adr">1泊の料金<small>（家まるごと1泊。近くの宿の料金に合わせて動かせます）</small></label>
                <div class="mchk-adr__row"><input type="range" id="mchk-adr" data-out="adr" min="1" max="8" step="0.1" value="{CHECK_ADR}"><output data-out="adrVal" for="mchk-adr">{CHECK_ADR}万円</output></div>
              </div>
              <div class="mchk-nums__grid">
                <dl class="mchk-stats">
                  <div class="mchk-stat"><dt>泊まりが入る日</dt><dd data-out="nights"></dd><p data-out="nightsNote"></p></div>
                  <div class="mchk-stat"><dt>売上</dt><dd data-out="sales"></dd><p data-out="salesNote"></p></div>
                  <div class="mchk-stat"><dt>手元に残る目安</dt><dd data-out="keep"></dd><p>うまく運営できた場合の売上の約{CHECK_MARGIN}%（下田の宿の試験営業の割合。家賃・清掃・システム・光熱費などを引いたあと）</p></div>
                  <div class="mchk-stat" data-out="cost"></div>
                </dl>
                {_check_chart()}
              </div>
              <p class="mchk-nums__note" data-out="note180" hidden></p>
              <p class="mchk-nums__note" data-out="place"></p>
            </div>

            <div class="mchk-res__grid mchk-know">
              <div class="mchk-card"><p class="mchk-card__label mchk-know__h">わかったこと</p><ul class="mchk-know__list mchk-know__list--ok" data-out="found"></ul></div>
              <div class="mchk-card"><p class="mchk-card__label mchk-know__h">まだわからないこと</p><ul class="mchk-know__list" data-out="unknown"></ul>
                <p class="mchk-know__close">この先は、現地を見て私たちが無料で確かめます。</p></div>
            </div>

            <div class="mchk-plans">
              <h2 class="mchk-plans__title">この結果に合うご相談</h2>
              <p class="mchk-plans__lead" data-out="plead"></p>
              <div class="mchk-plans__list" data-out="plans"></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="mchk-doc">
      <div class="container mchk-doc__wrap">
        <h2 class="mchk-doc__title">判定のしくみ</h2>
        <p>用途地域がわからない方には、旅館業の許可がとれた場合と、民泊新法で届け出た場合の、両方の結果を出します。</p>
        <p>売上は「泊まりが入る日 × 1泊の料金」で計算します。泊まりが入る日は、2つの場合を出します。1つは、選んだ都道府県の簡易宿所の平均の客室稼働率（観光庁の統計）。もう1つは「うまく運営できた場合」で、創業メンバーが下田で開業した宿の1年目の稼働率（約{CHECK_OCC_AVG}%）を、その都道府県と静岡県の宿の埋まり方の差（すべての宿の客室稼働率の比）で調整したものです（上限80%）。月ごとの波は、その都道府県の簡易宿所の月別の数字を使います。</p>
        <p>民泊新法は年180日までなので、泊まりが入る日を180泊で止めて計算します。1泊の料金は、下田の宿の試験営業の実績（約{CHECK_ADR}万円）を初めの値にしていますが、場所と家の広さで大きく変わるため、結果の画面で動かせます。手元に残る目安は、下田の宿の試験営業で、営業利益が売上の約{CHECK_MARGIN}%だったことから計算しています（家賃を含むため、持ち家なら、もう少し残ります）。</p>
        <p>制度は、用途地域と建物の種類・広さで判定します。旅館業（簡易宿所）は、建築基準法の別表第二で、第一種住居・第二種住居・準住居地域と、近隣商業・商業・準工業地域で営業できそうと判定します（第一種住居地域は3,000㎡以下）。民泊新法（住宅宿泊事業）は住居専用地域でも届出ができますが、年180日までで、条例で日数・区域が制限されることがあります（住宅宿泊事業法 第18条）。工業専用地域は住宅が建てられないため対象外です。</p>
        <p>市街化調整区域は、旅館業では用途の変更に許可が要り、難しいことが多く、民泊新法は自治体の判断によるため、保健所・市町村への事前の相談が必要と出します。マンション・アパートの1室は、管理規約で民泊が禁止されていないことが必要で、旅館業は現実的に難しい扱いにしています。200㎡を超える建物を旅館業にするには、用途変更の確認申請が要ります（2019年の建築基準法の改正で、200㎡以下は不要になりました）。</p>
        <div class="mchk-doc__table"><table>
          <caption>点数の決め方（100点満点・目安）</caption>
          <thead><tr><th scope="col">項目</th><th scope="col">配点</th><th scope="col">決め方</th></tr></thead>
          <tbody>{score_rows}</tbody>
        </table></div>
        <p class="mchk-doc__note">※ 70点以上は「宿として有望」、45〜69点は「条件しだいで有望」、44点以下は「宿以外の道も比べたい」と表示します。</p>

        <h2 class="mchk-doc__title">前提と出典</h2>
        <ul class="mchk-doc__list">
          <li>一棟貸しの宿の売上（月 約40万〜55万円）と初期費用（総予算 約350万〜450万円）は、オーナーの事例です。</li>
          <li>稼働率と初期費用（改修 約410万円＋家具・家電・備品 約240万円）は、創業メンバーが静岡県下田市で開業した宿（賃貸・家具家電込み）の1年目の実績です。</li>
          <li>稼働率（都道府県別・月別）は、観光庁「宿泊旅行統計調査」{CHECK_LODGING["year"]}年（年確定値）の第8表、客室稼働率（施設所在地・宿泊施設タイプ別）です。</li>
          <li>1泊の料金の初めの値（約{CHECK_ADR}万円）と手元に残る割合（約{CHECK_MARGIN}%）は、下田の宿の試験営業（3か月。売上 約100万円・営業利益 約45万円・稼働率 約52%）から計算しています。</li>
        </ul>
        <ul class="mchk-doc__srcs">
          <li><a href="https://laws.e-gov.go.jp/law/325AC0000000201" target="_blank" rel="noopener">建築基準法（別表第二）｜e-Gov 法令検索</a></li>
          <li><a href="https://laws.e-gov.go.jp/law/429AC0000000065" target="_blank" rel="noopener">住宅宿泊事業法（第18条）｜e-Gov 法令検索</a></li>
          <li><a href="{CHECK_LODGING["url"]}" target="_blank" rel="noopener">宿泊旅行統計調査 {CHECK_LODGING["year"]}年 年確定値｜観光庁（e-Stat）</a></li>
          <li><a href="https://disaportal.gsi.go.jp/" target="_blank" rel="noopener">ハザードマップポータルサイト｜国土交通省</a></li>
          {srcs}
        </ul>

        <h2 class="mchk-doc__title">よくある質問</h2>
        <div class="faq">
{faq_html(CHECK_FAQ)}
        </div>
        <p class="mchk-doc__disclaim">この診断は、答えをもとにした目安です。<strong>将来の収益や金額を保証・約束するものではありません。</strong>表示する数字は事例で、実際の収支は、物件・立地・季節・運営によって大きく変わります。営業できるかどうかは、保健所・市町村・消防への相談で決まります。</p>
      </div>
    </section>
    <script type="application/json" id="mchk-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
    <script src="js/check.js?v={asset_version("js/check.js")}" defer></script>"""
    # このページだけの見た目（css/check.css）。本文の先頭で読み込む（共通の <head> は layout.py が作るため）
    body = f'    <link rel="stylesheet" href="css/check.css?v={asset_version("css/check.css")}">\n' + body
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "空き家で民泊できる？1分診断", "applicationCategory": "UtilitiesApplication",
           "operatingSystem": "Web", "url": f"{SITE}/media/{CHECK_SLUG}.html", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in CHECK_FAQ]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"},
              {"@type": "ListItem", "position": 2, "name": "民泊できる？1分診断"}]}]
    page(f"media/{CHECK_SLUG}.html", "空き家で民泊できる？1分診断｜用途地域・災害・売上の目安｜アキヤド",
         "6つの質問で、空き家が旅館業・民泊新法で営業できそうかと、47都道府県の宿の稼働率（観光庁の統計）から計算した売上の目安がわかります。名前・連絡先の入力はいりません。",
         body, current="media", jsonld=ld)
