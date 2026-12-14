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
# 任せる・売るの金額の目安（都道府県の平均。総務省 住宅・土地統計調査と国土交通省 地価公示。tools/property_value.py が作る。仕様 3-4c）
with open(os.path.join(OUT, "tools", "data", "property-value.json"), encoding="utf-8") as _f:
    CHECK_VALUE = json.load(_f)
assert all(p in CHECK_VALUE["prefs"] for p in CHECK_PREFS), "property-value.json に都道府県が足りない"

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
# 下田の宿の月々の運営費（万円。docs/brand/experience.md 確認済みの節。試験営業の月の売上 約33万円に対して）。売上の行き先の円グラフに使う
CHECK_OPEX = [("rent", "家賃", 5), ("system", "予約サイトの手数料などのシステム利用料", 8), ("util", "光熱水費・Wi-Fi・消耗品", 3), ("clean", "清掃の委託", 2)]

# 3つの道の比べる表（仕様 3-4b）。文言は、サービスページのデータ（media_services.py の MEDIA_SERVICES・MEDIA_SERVICE_CARDS・
# MEDIA_SERVICE_MORE の比較表・MEDIA_FLOWS）にあることだけを使う。金額は JS が添える（自分で宿にする＝売上の試算、
# 任せる＝県の同じ広さの家賃の平均、売る＝県の土地の値段の目安。どちらも公的な統計の平均で、借り上げの家賃・買取の価格そのものではない）。
# 記号：best とてもよい／good よい／warn 負担・注意／none 比べない。「|」は改行してよい位置（スマホの狭い列で語の途中で折らない）
CHECK_WAY_ROWS = [("effort", "手間"), ("cost", "はじめの|費用"), ("income", "収入"), ("house", "家"), ("who", "向いて|いる人"), ("money", "お金の|目安")]
CHECK_WAYS = {
    "side": dict(name="自分で|宿にする", effort=("warn", "清掃・|ゲスト対応など"), cost=("warn", "自分で|用意"),
                 income=("warn", "季節で|変わる"), house=("best", "持ったまま"), who="自分の宿を|持ちたい方"),
    "use": dict(name="任せる", effort=("best", "ほぼなし"), cost=("best", "ほぼなし"),
                income=("best", "毎月の|家賃"), house=("best", "持ったまま"), who="家を残し、|手間は|かけたくない方"),
    "sell": dict(name="売る", effort=("good", "書類の|用意など"), cost=("best", "相談・|査定は無料"),
                 income=("none", "代金を|一括で"), house=("none", "手放す"), who="管理の負担を|なくしたい方", money="査定額を|根拠つきで|お出しします"),
}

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


# ---------------------------------------------------------------- 診断の共通の部品（民泊できる？1分診断・宿の伸びしろ診断・物件の宿向き診断）
# 質問は [(名前, 質問, 補足, 選択肢)] の並び（1画面に1つ以上）。選択肢は [(値, 文言)]、"select"（都道府県のプルダウン）、
# ("num", 単位, 最小, 最大, 刻み, 入力の例)（数字の欄と「わからない」）のどれか。動きは js/tool-core.js の wizard()
def tool_select(name, qid):
    groups = "".join(f'<optgroup label="{e(r)}">' + "".join(f'<option value="{p}">{p}</option>' for p in ps.split()) + "</optgroup>"
                     for r, ps in CHECK_REGIONS)
    return (f'<div class="mchk__select"><select name="{name}" aria-labelledby="{qid}">'
            f'<option value="" selected disabled>選んでください</option>{groups}</select></div>')


def tool_step(i, n, groups, helps, title=""):
    """質問の1画面。title は、1画面で2つ以上を聞くときの見出し"""
    multi = len(groups) > 1
    inner = []
    for name, q, help_key, opts in groups:
        qid = f"mchk-q-{name}"
        help_html = f'<p class="mchk__help">{helps[help_key]}</p>' if help_key else ""
        head = (f'<h2 class="mchk__q" id="{qid}" tabindex="-1">{e(q)}</h2>' if not multi else
                f'<p class="mchk__subq" id="{qid}">{e(q)}</p>')
        if opts == "select":
            inner.append(f'<div class="mchk__group">{head}{help_html}{tool_select(name, qid)}</div>')
        elif opts[0] == "num":
            _, unit, lo, hi, step, ph = opts
            inner.append(f"""<div class="mchk__group mchk__num">{head}{help_html}
            <div class="mchk__numrow"><label class="mchk__field"><input type="number" name="{name}" min="{lo}" max="{hi}" step="{step}" inputmode="decimal" placeholder="{e(ph)}" aria-labelledby="{qid}"><span class="mchk__unit">{e(unit)}</span></label>
            <label class="mchk__unk"><input type="checkbox" name="{name}_unknown"><span>わからない</span></label></div></div>""")
        else:
            items = "".join(f'<label class="mchk__opt"><input type="radio" name="{name}" value="{v}"><span>{_opt_text(t)}</span></label>' for v, t in opts)
            inner.append(f"""<div class="mchk__group" role="radiogroup" aria-labelledby="{qid}">{head}{help_html}
            <div class="mchk__opts mchk__opts--{len(opts)}">{items}</div></div>""")
    title_html = f'<h2 class="mchk__q" tabindex="-1">{lines_html(title)}</h2>' if multi else ""
    return f"""          <section class="mchk__step" data-step="{i}" data-multi="{1 if multi else 0}"{"" if i == 1 else " hidden"} aria-label="質問 {i} / {n}">
            {title_html}{"".join(inner)}
          </section>"""


def tool_gate(behind):
    """結果のまとめの下に置く「くわしい結果」の入口（仕様 docs/tools/diagnosis-log.md 4章）。
    名前とメールアドレスを入れると、下の節（js/tool-core.js の gate() が包む）が開き、同じ結果がメールでも届く。
    behind は、入力のあとに見られるものの一文"""
    return f"""            <section class="mchk-gate" data-gate aria-labelledby="mchk-gate-title">
              <div class="mchk-gate__text">
                <h2 class="mchk-gate__title" id="mchk-gate-title">くわしい結果を見る</h2>
                <p class="mchk-gate__lead">お名前とメールアドレスを入れると、{behind}が開きます。同じ内容を、メールでもお送りします。</p>
              </div>
              <form class="mchk-gate__form" novalidate>
                <label class="mchk-gate__field"><span>お名前</span><input type="text" name="name" autocomplete="name" placeholder="山田 太郎" required></label>
                <label class="mchk-gate__field"><span>メールアドレス</span><input type="email" name="email" autocomplete="email" inputmode="email" placeholder="your@email.com" required></label>
                <label class="mchk-gate__agree"><input type="checkbox" name="privacy_agree" value="同意する" required><span><a href="../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>に同意する</span></label>
                <button type="submit" class="mbtn mchk-gate__btn">くわしい結果を見る</button>
                <p class="mchk-gate__note">営業はしません。</p>
                <p class="mchk-gate__err" role="alert" hidden></p>
              </form>
              <p class="mchk-gate__done" role="status" hidden></p>
            </section>
"""


def tool_panel(questions, helps, titles=None):
    """質問の枠（戻る・何問目・進み具合・質問・次へ）"""
    n = len(questions)
    titles = titles or {}
    steps = "\n".join(tool_step(i, n, g, helps, titles.get(i, "")) for i, g in enumerate(questions, 1))
    return f"""          <noscript><p class="mchk__noscript">この診断は JavaScript を使います。ブラウザの設定で有効にしてください。</p></noscript>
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
          </div>"""


def tool_labels(questions):
    """答えの値 → 選択肢の言葉（結果の文と、相談のメッセージ欄に入れる）"""
    out = {}
    for groups in questions:
        for name, _, _, opts in groups:
            if opts == "select":
                out[name] = {p: p for p in CHECK_PREFS}
            elif opts[0] != "num":
                out[name] = {v: t.partition("｜")[0] for v, t in opts}
    return out


def tool_assets(js):
    """診断のページだけで読む見た目（css/check.css。本文の先頭）と動き（js/tool-core.js のあとに各診断の JS。本文の最後）"""
    return (f'    <link rel="stylesheet" href="css/check.css?v={asset_version("css/check.css")}">\n',
            f'    <script src="js/tool-core.js?v={asset_version("js/tool-core.js")}" defer></script>\n'
            f'    <script src="js/{js}?v={asset_version("js/" + js)}" defer></script>')


def tool_data(data):
    """診断の文言と数字（JS が読む）"""
    return f'    <script type="application/json" id="mchk-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n'


def media_check_page():
    n = len(CHECK_QUESTIONS)
    labels = tool_labels(CHECK_QUESTIONS)
    order = [name for groups in CHECK_QUESTIONS for name, _, _, _ in groups]
    short = dict(place="場所", type="建物", zone="用途地域", hazard="災害の心配", area="間取り", state="建物の状態", goal="ご希望")  # 相談のメッセージ欄に入れる見出し
    plans = {sv["key"]: dict(name=sv["name"], who=sv["eyebrow"], title=sv["title"].replace("\n", ""), href=f"{sv['slug']}.html")
             for sv in MEDIA_SERVICES}
    ways = {k: dict(v, plan=plans[k]["name"].replace("アキヤド", "")) for k, v in CHECK_WAYS.items()}
    data = dict(n=n, labels=labels, order=order, short=short, plans=plans, ways=ways, wayRows=CHECK_WAY_ROWS, occAvg=CHECK_OCC_AVG,
                base=CHECK_BASE_PREF, adr=CHECK_ADR, margin=CHECK_MARGIN, cost=CHECK_START_COST, year=CHECK_LODGING["year"],
                opex=[dict(k=k, name=nm, v=v) for k, nm, v in CHECK_OPEX],
                occ={p: CHECK_LODGING["prefs"][p] for p in CHECK_PREFS + ["全国"]},
                val={p: dict(rent=CHECK_VALUE["prefs"][p]["rent"], land=CHECK_VALUE["prefs"][p]["land"]) for p in CHECK_PREFS},
                landYear=CHECK_VALUE["landYear"])
    crumbs = media_crumbs([("アキヤド", "media.html"), ("民泊できる？1分診断", "")])
    body = f"""    <section class="mhead mchk-hero">
      <div class="container">{crumbs}
        <div class="mhead__grid">
          <p class="mhead__en">Check</p>
          <h1 class="mhead__title mchk-hero__title">{lines_html("空き家で|民泊できる？|1分診断")}</h1>
          <p class="mhead__lead mchk-hero__lead">6つの質問に答えると、宿として営業できそうかと売上の目安、そして自分で宿にする・任せる・売るのどれが合いそうかがわかります。</p>
          <ul class="mchk-hero__chips"><li>全{n}問</li><li>約1分</li><li>要点は入力なしで見られる</li></ul>
        </div>
      </div>
    </section>

    <section class="mchk-sec">
      <div class="container">
        <div class="mchk" id="mchk">
{tool_panel(CHECK_QUESTIONS, CHECK_HELP, {5: "間取りと状態は？"})}

          <div class="mchk__result" id="mchk-result" hidden>
            <div class="mchk-res__head">
              <h2 class="mchk-res__title" tabindex="-1"><span class="mchk-res__en">Result</span>診断の結果</h2>
              <button type="button" class="mchk__retry">はじめからやり直す</button>
            </div>

            <section class="mchk-card mchk-top" aria-label="結果のまとめ">
              <p class="mchk-top__meta" data-out="meta"></p>
              <p class="mchk-top__verdict" data-out="verdict"></p>
              <p class="mchk-top__note" data-out="verdictNote"></p>
              <div class="mchk-unc" data-out="unc"></div>
              <a class="mbtn mchk-top__cta" data-out="topCta" href="contact.html">この結果で無料相談する</a>
              <div class="mchk-know">
                <div><p class="mchk-know__h">わかったこと</p><ul class="mchk-know__list mchk-know__list--ok" data-out="found"></ul></div>
                <div><p class="mchk-know__h">まだわからないこと</p><ul class="mchk-know__list" data-out="unknown"></ul></div>
              </div>
              <div class="mchk-top__foot">
                <p class="mchk-score" data-out="score"></p>
                <button type="button" class="mchk-share">この結果のURLをコピー</button>
              </div>
              <p class="mchk-share__msg" role="status" data-out="shareMsg"></p>
            </section>

{tool_gate("3つの道の比べと、売上・回収のくわしい数字")}
            <section class="mchk-ways" aria-labelledby="mchk-ways-title">
              <p class="mchk-ways__en">Your options</p>
              <h3 class="mchk-ways__title" id="mchk-ways-title" data-out="waysTitle"></h3>
              <ul class="mchk-ways__legend" aria-label="記号の意味"><li><i class="mchk-mk is-best" aria-hidden="true"></i>とてもよい</li><li><i class="mchk-mk is-good" aria-hidden="true"></i>よい</li><li><i class="mchk-mk is-warn" aria-hidden="true"></i>負担・注意</li><li><i class="mchk-mk is-none" aria-hidden="true"></i>比べない</li></ul>
              <table class="mchk-ways__table" data-out="ways"></table>
              <p class="mchk-ways__note">記号は、持ち主から見た目安です。借り上げは、おまかせプランの場合です。<span data-out="valNote"></span><span data-out="waysNote"></span></p>
            </section>

            <section class="mchk-card mchk-more" data-out="more" aria-labelledby="mchk-more-title">
              <h3 class="mchk-more__title" id="mchk-more-title">くわしい数字</h3>
              <div class="mchk-tabs" role="tablist" aria-label="くわしい数字">
                <button type="button" role="tab" id="mchk-tab-money" aria-controls="mchk-panel-money" aria-selected="true" data-tab="money">お金</button>
                <button type="button" role="tab" id="mchk-tab-pay" aria-controls="mchk-panel-pay" aria-selected="false" tabindex="-1" data-tab="pay">回収</button>
                <button type="button" role="tab" id="mchk-tab-occ" aria-controls="mchk-panel-occ" aria-selected="false" tabindex="-1" data-tab="occ">県の埋まり方</button>
              </div>

              <div class="mchk-tabpanel" role="tabpanel" id="mchk-panel-money" aria-labelledby="mchk-tab-money" data-panel="money">
                <h4 class="mchk-more__h" data-out="monthTitle"></h4>
                <ul class="mchk-legend" aria-hidden="true">
                  <li><i class="is-keep"></i>手元に残る額</li><li><i class="is-cost"></i>運営費</li><li><i class="is-line"></i>県の平均の埋まり方での売上</li>
                </ul>
                <figure class="mchk-plot" data-out="month"></figure>
                <p class="mchk-plot__src" data-out="monthSrc"></p>
                <details class="mchk-table"><summary>月ごとの数字を表で見る</summary><div data-out="monthTable"></div></details>
                <div class="mchk-more__split">
                  <div>
                    <h4 class="mchk-more__h" data-out="lawTitle"></h4>
                    <ul class="mchk-law" data-out="law"></ul>
                  </div>
                  <div>
                    <h4 class="mchk-more__h" data-out="whereTitle"></h4>
                    <div class="mchk-where" data-out="where"></div>
                    <p class="mchk-plot__src">下田の宿の月々の運営費から。持ち家なら家賃はかかりません。</p>
                  </div>
                </div>
              </div>

              <div class="mchk-tabpanel" role="tabpanel" id="mchk-panel-pay" aria-labelledby="mchk-tab-pay" data-panel="pay" hidden>
                <h4 class="mchk-more__h" data-out="payTitle"></h4>
                <figure class="mchk-plot" data-out="pay"></figure>
                <p class="mchk-plot__src" data-out="paySrc"></p>
              </div>

              <div class="mchk-tabpanel" role="tabpanel" id="mchk-panel-occ" aria-labelledby="mchk-tab-occ" data-panel="occ" hidden>
                <h4 class="mchk-more__h" data-out="occTitle"></h4>
                <figure class="mchk-plot" data-out="occ"></figure>
                <p class="mchk-plot__src" data-out="occSrc"></p>
              </div>
            </section>

            <div class="mchk-next">
              <p class="mchk-next__lead">プランの中身と、ご相談からの流れは、資料でも確かめられます。</p>
              {plan_doc_link("check", cta="minpaku-check-doc")}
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
"""
    # このページだけの見た目は本文の先頭で、文言と数字・動きは最後に読み込む（共通の <head> は layout.py が作るため）
    css, js = tool_assets("check.js")
    body = css + body + "\n" + tool_data(data) + js
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "空き家で民泊できる？1分診断", "applicationCategory": "UtilitiesApplication",
           "operatingSystem": "Web", "url": f"{SITE}/media/{CHECK_SLUG}.html", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in CHECK_FAQ]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"},
              {"@type": "ListItem", "position": 2, "name": "民泊できる？1分診断"}]}]
    page(f"media/{CHECK_SLUG}.html", "空き家で民泊できる？1分診断｜用途地域・災害・売上の目安｜アキヤド",
         "6つの質問で、空き家が旅館業・民泊新法で営業できそうかと、47都道府県の宿の稼働率（観光庁の統計）から計算した売上の目安がわかります。結果の要点は、名前・連絡先を入れずに見られます。",
         body, current="media", jsonld=ld)
