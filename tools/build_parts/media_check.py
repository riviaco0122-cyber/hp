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
    [("area", "家の間取りは？", "",
      [("lt60", "1R〜2DK｜約60㎡まで"), ("m60", "2LDK〜4LDK｜約60〜150㎡"), ("m150", "5LDK〜7LDK｜約150〜200㎡"), ("gt200", "8LDK以上｜約200㎡より広い")]),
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
# 下田の宿の月々の運営費（万円。docs/brand/experience.md 確認済みの節。試験営業の月の売上 約33万円に対して）。売上の行き先の円グラフに使う
CHECK_OPEX = [("rent", "家賃", 5), ("system", "予約サイトの手数料などのシステム利用料", 8), ("util", "光熱水費・Wi-Fi・消耗品", 3), ("clean", "清掃の委託", 2)]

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
    title = (f'<h2 class="mchk__q" tabindex="-1">間取りと状態は？</h2>' if multi else "")
    return f"""          <section class="mchk__step" data-step="{i}" data-multi="{1 if multi else 0}"{"" if i == 1 else " hidden"} aria-label="質問 {i} / {n}">
            {title}{"".join(inner)}
          </section>"""


def media_check_page():
    n = len(CHECK_QUESTIONS)
    steps = "\n".join(_check_step(i, g) for i, g in enumerate(CHECK_QUESTIONS, 1))
    labels = {name: ({p: p for p in CHECK_PREFS} if opts == "select" else {v: t.partition("｜")[0] for v, t in opts})
              for groups in CHECK_QUESTIONS for name, _, _, opts in groups}
    order = [name for groups in CHECK_QUESTIONS for name, _, _, _ in groups]
    short = dict(place="場所", type="建物", zone="用途地域", hazard="災害の心配", area="間取り", state="建物の状態", goal="ご希望")  # 相談のメッセージ欄に入れる見出し
    plans = {sv["key"]: dict(name=sv["name"], who=sv["eyebrow"], title=sv["title"].replace("\n", ""), href=f"{sv['slug']}.html")
             for sv in MEDIA_SERVICES}
    data = dict(n=n, labels=labels, order=order, short=short, plans=plans, occAvg=CHECK_OCC_AVG, caseMonthly=CHECK_CASE_MONTHLY,
                base=CHECK_BASE_PREF, adr=CHECK_ADR, margin=CHECK_MARGIN, cost=CHECK_START_COST, year=CHECK_LODGING["year"],
                opex=[dict(k=k, name=nm, v=v) for k, nm, v in CHECK_OPEX],
                occ={p: CHECK_LODGING["prefs"][p] for p in CHECK_PREFS + ["全国"]})
    crumbs = media_crumbs([("アキヤド", "media.html"), ("民泊できる？1分診断", "")])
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

            <section class="mchk-card mchk-sum" aria-label="結果の要約">
              <div class="mchk-sum__score">
                <p class="mchk-card__label">宿としての目安</p>
                <p class="mchk-score__num"><b data-out="score">0</b><small>/ 100点</small></p>
                <p class="mchk-score__band" data-out="band"></p>
                <div class="mchk-meter" aria-hidden="true"><i data-out="meter"></i><span style="left:45%"></span><span style="left:70%"></span></div>
                <p class="mchk-meter__legend" aria-hidden="true"><span>宿以外の道も</span><span>条件しだい</span><span>有望</span></p>
                <figure class="mchk-radar" data-out="radar"></figure>
              </div>
              <div class="mchk-sum__main">
                <p class="mchk-sum__verdict" data-out="verdict"></p>
                <dl class="mchk-kpi">
                  <div class="mchk-kpi__item mchk-kpi__item--main"><dt>年の売上</dt><dd data-out="kpiSales"></dd></div>
                  <div class="mchk-kpi__item"><dt>手元に残る目安</dt><dd data-out="kpiKeep"></dd></div>
                  <div class="mchk-kpi__item"><dt>投資回収期間の目安</dt><dd data-out="kpiPay"></dd></div>
                </dl>
                <p class="mchk-sum__note" data-out="kpiNote"></p>
                <div class="mchk-sum__act">
                  <a class="mbtn" data-out="topCta" href="contact.html">この結果で無料相談する</a>
                  <button type="button" class="mbtn mbtn--sub mchk-share">この結果のURLをコピー</button>
                </div>
                <p class="mchk-share__msg" role="status" data-out="shareMsg"></p>
              </div>
            </section>

            <section class="mchk-card mchk-law">
              <p class="mchk-card__label">宿にする2つの方法</p>
              <h3 class="mchk-card__title" data-out="lawTitle"></h3>
              <div class="mchk-law__grid">
                <ul class="mchk-law__list" data-out="law"></ul>
                <figure class="mchk-cmp" data-out="cmp"></figure>
              </div>
            </section>

            <section class="mchk-card mchk-month">
              <p class="mchk-card__label">月ごとの売上と手元に残る額</p>
              <h3 class="mchk-card__title" data-out="monthTitle"></h3>
              <ul class="mchk-legend" aria-hidden="true">
                <li><i class="is-keep"></i>手元に残る額</li><li><i class="is-cost"></i>運営費</li><li><i class="is-line"></i>県の平均の埋まり方での売上</li>
              </ul>
              <figure class="mchk-plot" data-out="month"></figure>
              <p class="mchk-plot__src" data-out="monthSrc"></p>
              <details class="mchk-table"><summary>月ごとの数字を表で見る</summary><div data-out="monthTable"></div></details>
            </section>

            <div class="mchk-res__grid mchk-money">
              <section class="mchk-card mchk-where">
                <p class="mchk-card__label">売上の行き先</p>
                <h3 class="mchk-card__title" data-out="whereTitle"></h3>
                <div class="mchk-donut" data-out="donut"></div>
                <p class="mchk-plot__src">下田の宿の月々の運営費から。持ち家なら家賃はかかりません。</p>
              </section>
              <section class="mchk-card mchk-pay">
                <p class="mchk-card__label">投資の回収</p>
                <h3 class="mchk-card__title" data-out="payTitle"></h3>
                <figure class="mchk-plot" data-out="pay"></figure>
                <p class="mchk-plot__src" data-out="paySrc"></p>
              </section>
            </div>

            <section class="mchk-card mchk-rank">
              <p class="mchk-card__label">47都道府県の中での位置</p>
              <h3 class="mchk-card__title" data-out="rankTitle"></h3>
              <figure class="mchk-plot" data-out="rank"></figure>
              <p class="mchk-plot__src" data-out="rankSrc"></p>
            </section>

            <div class="mchk-res__grid mchk-know">
              <div class="mchk-card"><p class="mchk-card__label mchk-know__h">わかったこと</p><ul class="mchk-know__list mchk-know__list--ok" data-out="found"></ul></div>
              <div class="mchk-card"><p class="mchk-card__label mchk-know__h">まだわからないこと</p><ul class="mchk-know__list" data-out="unknown"></ul>
                <p class="mchk-know__close">この先は、現地を見て私たちが無料で確かめます。</p></div>
            </div>

            <div class="mchk-plans" id="mchk-plans">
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
