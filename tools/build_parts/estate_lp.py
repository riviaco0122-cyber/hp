# -*- coding: utf-8 -*-
# build.py の一部：不動産関連の3ページ（空き家再生・開業運営支援・不動産会社との協業）の組み立て。単独では動かない。
# 集客・採用のページ（web_lp.py）と同じ部品・並び・書体を使う（人の指示 2027-01-02「不動産関連事業も同じようなデザインに統一したい」）。見た目は css/service-lp.css
# プランの金額・試算は plans.py、よくあるご質問は layout.py の SERVICE_DATA から読む（ここに数字を書き写さない）

ESTATE = {
    "operation": dict(
        hero=("u-old-living-room", "50% 50%", "thatched-house", "山あいに建つ、かやぶき屋根の古い家"),
        copy="使わない空き家を、|収入のある宿へ。", lead="調査、改修、宿の運営まで、当社が担当します。",
        ask="空き家の活用",
        pains=("空き家は、持つだけで|費用がかかります。", [("固定資産税と管理の負担が重い", "相続した実家に、住む予定がない。"), ("古くて売れず、解体費用も高い", "解体の見積もりが数百万円になった。"), ("思い出のある家を残したい", "壊さずに、使い続ける方法を探している。"), ("活用の収支が分からない", "改修費と、宿泊客が来るかが不安。")]),
        back=("決めかねている間に、|選べる方法が減ります。", "使わない家は、換気や修理の機会が減り、傷みが進みやすくなります。傷みが進むほど改修の費用は増え、売却や活用の条件も厳しくなります。", ["住む予定がないまま、|空き家になる", "税金と管理の費用が|毎年かかる", "建物が傷み、|売却も活用も難しくなる"]),
        support=("調査から運営まで、|まとめて担当します。", [("収支の比較", "建物と周辺の宿を調べ、貸す、売る、解体する場合の収支を比べます。"), ("改修と開業", "改修の計画、許可の申請、家具の準備、予約サイトへの掲載を行います。"), ("宿の運営", "集客、予約、清掃、宿泊者への対応を行います。貸していただく場合は、毎月家賃をお支払いします。")]),
        scheme="貸す場合も、売る場合も、|運営は当社が行います。",
        flow=[("ご相談", "所在地と建物の状況を伺います。", ""), ("物件の調査", "宿にできるかを、現地で確認します。", "1〜2週間"), ("計画と収支の作成", "改修の内容と、収支の見通しをまとめます。", "2〜3週間"), ("改修と開業準備", "工事、許可、予約の仕組みを整えます。", "1〜2か月"), ("運営の開始", "地域と連携しながら、宿を運営します。", "継続")],
        band=("空き家の状況を、|お聞かせください。", "売るか貸すか、決まっていない段階でも相談できます。"),
    ),
    "management": dict(
        hero=("white-bedroom", "50% 50%", "irori-room", "いろりのある、古い家を活かした宿の部屋"),
        copy="宿の開業を、計画から|運営まで支援する。", lead="許可の確認から、開業後の集客と清掃まで、必要な範囲を担当します。",
        ask="宿の開業",
        pains=("開業の前と後で、|判断することが続きます。", [("許可が取れるか分からない", "何から手を付けるべきか、決められない。"), ("必要な資金と回収の期間が見えない", "何年で回収できるかが不安。"), ("本業があり、運営に手が回らない", "深夜の対応や清掃を任せたい。"), ("利益が残るか分からない", "手数料と清掃費を引いた額が見えない。")]),
        back=("物件を決めた後では、|直せないことがあります。", "宿にできるかは、建物の場所、構造、設備で変わります。契約の後に要件を満たさないと分かると、追加の工事や、計画の見直しが必要になる場合があります。", ["許可の要件を確かめずに、|物件を契約する", "工事や設備の費用が|想定を超える", "開業が遅れ、|資金の回収も延びる"]),
        support=("開業の判断から運営まで、|必要な範囲を担当します。", [("開業の計画", "許可の要件と必要な資金を、契約の前に確認します。自社で運営する宿のデータをもとに、収支を試算します。"), ("開業の準備", "許可の申請に必要な準備、家具、予約サイト、清掃の体制を整えます。"), ("運営の代行", "問い合わせ、清掃、価格の調整を行い、毎月の結果を報告します。")]),
        scheme="物件はオーナー様、|運営は当社が担当します。",
        flow=[("ご相談", "予算と、始めたい時期を伺います。", ""), ("計画と物件の確認", "予算と、許可が取れるかを確かめます。", "2週間"), ("設計と許可の申請", "宿の方針を決め、許可の申請に必要な準備を支援します。", "1か月"), ("開業の準備", "家具、予約サイト、清掃の体制を整えます。", "1か月"), ("運営と振り返り", "毎月の報告をもとに、売上と利益を見直します。", "継続")],
        band=("始めたい宿について、|お聞かせください。", "物件が決まっていない段階でも相談できます。"),
    ),
    "partnership": dict(
        hero=("riverside-town", "50% 50%", "u-two-houses", "並んで建つ、2軒の住宅"),
        copy="売りにくい物件を、|投資物件として売る。", lead="物件の選定、利回りの算出、購入後の運営まで、当社が担当します。",
        ask="協業",
        pains=("価格を下げる前に、|見直せることがあります。", [("地方の古い物件が売れない", "賃貸の利回りでは、投資家に響かない。"), ("想定利回りの根拠を示せない", "民泊の収益を、数字で説明できない。"), ("購入後の運営を任せる先がない", "「運営は誰が」と聞かれても、紹介できない。"), ("許可と改修の要否が分からない", "宿にできる物件か、判断できない。")]),
        back=("賃貸の基準だけでは、|価値が伝わりません。", "築年数や駅からの距離で選ばれにくい物件も、宿としての収益を示せると、投資家の判断が変わる場合があります。そのためには、利回りの根拠と、購入後の運営先が必要です。", ["築年数や立地で、|比較の対象から外れる", "価格を下げて、|販売を続ける", "利益が減り、|管理の負担が残る"]),
        support=("販売の支援から、|購入後の運営まで。", [("物件の選定", "保有物件から宿に適した物件を選び、市場のデータと運営の実績から利回りを算出します。"), ("販売の支援", "販売用の資料を用意します。ご要望に応じて、投資家向けの説明会にも登壇します。"), ("開業と運営", "許可の確認、改修、集客、清掃を行い、家賃や収益を投資家へお返しします。")]),
        scheme="販売は不動産会社様、|運営は当社が担当します。",
        flow=[("ご相談", "保有物件と、販売の状況を伺います。", ""), ("物件の選定", "宿に適した物件を選び、利回りを算出します。", "2〜3週間"), ("販売の支援", "販売資料と説明会で、販売を支援します。", "販売期間中"), ("購入後の準備", "許可、改修、予約サイトへの掲載を行います。", "1〜3か月"), ("運営と報告", "宿を運営し、収益と報告書をお届けします。", "開業後〜")],
        band=None,
    ),
}
ESTATE_REASONS = [("自社でも、|宿を運営しています。", "予約、清掃、価格の調整を日々行い、その経験を計画と運営に反映します。"), ("調査から集客まで、|1社で担当します。", "不動産、改修、許可、集客の依頼先を、分ける必要がありません。"), ("収支を、|契約の前に示します。", "改修費、家賃、手数料を含む試算をもとに、ご判断いただけます。")]
LP_STEP_PH.update({"物件の調査": "u-house-gate-pine", "計画と収支の作成": "px-laptop-graph", "改修と開業準備": "u-carpenter-mark", "運営の開始": "u-ryokan-table", "計画と物件の確認": "px-laptop-graph", "設計と許可の申請": "px-notepad-pen", "開業の準備": "u-made-bed", "運営と振り返り": "u-room-key", "物件の選定": "u-two-houses", "販売の支援": "px-meeting-plants", "購入後の準備": "u-made-bed", "運営と報告": "u-room-key"})


def es_btn(key):
    """相談のボタン。協業は、ページの中の物件情報のフォームへ進む"""
    return f'<a href="#send" class="btn">物件の情報を送る {ARROW}</a>' if key == "partnership" else f'<a href="contact.html?category={key}" class="btn">{e(ESTATE[key]["ask"])}を無料で相談する {ARROW}</a>'


def es_ask(key):
    return f'<div class="lp-ask"><p>ご契約前は<b>無料</b></p>{es_btn(key)}</div>'


def es_parent(key):
    """事業の下のページ（協業）のパンくずに、親の事業を入れる"""
    if key not in SUB_SERVICES:
        return ""
    parent = SUB_SERVICES[key][0]
    return f'<a href="service-{parent}.html">{e(SERVICE_NAMES[parent])}</a><span class="crumbs__sep" aria-hidden="true">/</span>'


def es_partner():
    """開業・運営支援のページから、不動産会社様との協業へ進む入口（人の指示 2027-01-02：協業は開業・運営支援の一部）"""
    pic, alt = ESTATE["partnership"]["hero"][2:]
    url, w, h = webp_cover(pic, 1000)
    return f"""    <section class="lp-sec lp-partner" id="partnership">
      <div class="container reveal"><img src="{url}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">
        <div><p class="lp-partner__who">不動産会社様へ</p><h2>{lines_html(ESTATE["partnership"]["copy"])}</h2><p>保有物件から宿に適した物件を選び、利回りを算出します。投資家様への販売は不動産会社様、購入後の開業と運営は当社が担当します。</p>
          <a href="service-partnership.html" class="btn btn--ghost">不動産会社様との協業を見る {ARROW}</a></div></div>
    </section>"""


def es_hero(key, name):
    d = ESTATE[key]
    bg, pos, pic, alt = d["hero"]
    url, w, h = webp_cover(bg, 1600)
    badges = "".join(f"<li><span>{a}</span><b>{b}</b><span>{c}</span></li>" for a, b, c in [("当社の宿の評価", "4.88", "Airbnb・51件"), ("ご相談は", "全国", "から"), ("ご返信は", "2<small>営業日</small>", "以内")])
    return f"""    <section class="lp-hero" id="hero">
      <div class="lp-hero__bg"><img src="{url}" alt="" width="{w}" height="{h}" style="object-position:{pos}" fetchpriority="high" decoding="async"></div>
      <div class="container">
        <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a><span class="crumbs__sep" aria-hidden="true">/</span>{es_parent(key)}<span aria-current="page">{e(name)}</span></nav>
        <div class="lp-hero__main"><h1><span class="lp-hero__label">{e(name)}</span><span class="lp-hero__copy">{lines_html(d["copy"])}</span></h1>
          <p class="lp-hero__lead">{lines_html(d["lead"])}</p>
          <ul class="lp-badges">{badges}</ul></div>
        <div class="lp-hero__card"><p class="lp-hero__tip">ご契約前は<b>無料</b></p><div class="hs is-photo">{photo(pic, alt=alt, width=1200, height=900, sizes="420px", lazy=False)}</div>{es_btn(key)}</div>
      </div>
    </section>"""


def es_pains(d):
    title, items = d["pains"]
    li = "".join(f"<li><h3>{CHECK}<span>{e(t)}</span></h3><p>{e(x)}</p></li>" for t, x in items)
    return f"""    <section class="lp-sec lp-pains is-dark" id="pains">
      <div class="container">{lp_head("pains", title)}<ul class="lp-worry reveal">{li}</ul></div>
    </section>"""


def es_support(key):
    d = ESTATE[key]
    title, items = d["support"]
    li = "".join(f"<li><p><small>支援</small><b>0{i}</b></p><h3>{e(t)}</h3><p>{e(x)}</p></li>" for i, (t, x) in enumerate(items, 1))
    return f"""    <section class="lp-sec lp-support" id="support">
      <div class="container">{lp_head("support", title)}
        <ol class="lp-three reveal">{li}</ol>
        <div class="lp-scheme reveal"><h3>{lines_html(d["scheme"])}</h3>{flow_html(key)}</div>
        <p class="lp-note">全国からご相談いただけます。運営を伴う場合は、現地の清掃と対応の体制を確かめてからお受けします。</p>{es_ask(key)}</div>
    </section>"""


def es_why():
    """選ばれる理由：当社が運営する宿（写真・場所・評価）→ 理由3つ"""
    li = "".join(f"<li><h3>{lines_html(t)}</h3><p>{e(x)}</p></li>" for t, x in ESTATE_REASONS)
    return f"""    <section class="lp-sec lp-why" id="reasons">
      <div class="container">{lp_head("why", "自社の宿で得た経験を、|計画に反映します。")}
{project_card(compact=True)}
        <ul class="lp-reasons reveal">{li}</ul>
        <a href="about.html" class="wmore">代表の紹介 {ARROW}</a></div>
    </section>"""


def es_flow(d):
    """流れ。期間の目安を、段ごとに添える"""
    steps = [(t, x + (f"|目安：{p}" if p else "")) for t, x, p in d["flow"]]
    return lp_flow(steps, 1, "期間は、物件によって変わります。")


def estate_body(key, name):
    d = ESTATE[key]
    title, text, chain = d["back"]
    articles = [a for a in ARTICLES if key in a["services"]]
    short = {"operation": "空き家を借りるか買い取り、宿として運営します。", "management": "宿の開業から運営までを支援します。", "marketing": "問い合わせが増えない理由を見つけて改善します。"}
    parts = [es_hero(key, name), es_pains(d), lp_back(title, text, lp_chain(chain)), es_support(key), es_why(), es_flow(d)]
    if key in PLANS:
        parts.append(plans_section(key))
    if key == "management":
        parts.append(es_partner())
    if key == "partnership":
        parts.append(property_send_section())
    parts.append(lp_faq(SERVICE_DATA[key]["faq"]))
    if articles:
        parts.append(media_section(articles, eyebrow="関連する記事", title="アキヤドの記事"))
    if d["band"]:
        t, x = d["band"]
        parts.append(f"""    <section class="lp-band" id="ask">
      <div class="container reveal"><h2>{lines_html(t)}</h2><p>{lines_html(x)}</p>{es_ask(key)}</div>
    </section>""")
    parts.append(lp_next([(f"service-{k}.html", dict(SERVICES)[k], x) for k, x in short.items() if k != key]).replace("""
        <p class="lp-note">掲載している画面は、説明用に制作したものです。</p>""", ""))
    return lp_wrap(parts).replace('<div class="lp">', '<div class="lp lp-estate">', 1)
