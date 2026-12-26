# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページの、ページごとの場面（web_short.py が並べる）。単独では動かない。見た目は css/service-scenes.css。
#
# 決まり（docs/service-pages/scoring.md 1-3b・1-3c、docs/design-guide.md）
#   ・そのメニューで届くもの・お客様の場面・作業の中身を、ページごとに違う絵で見せる。同じ部品の並べ替えにしない
#   ・会社・店・人・場所はすべて架空（みどり浜市の、のき葉工務店・旅館 みなも坂・喫茶 ひるね舟・ほしみず設備・茶房 つゆくさ庭）。見本には「見本」と、架空であることを添える
#   ・含まれないものを描かない。成果の数字を作らない。当社が支援した例（WEB_CASES）とは、節も見た目も分ける
# ホームページの画面は、tools/samples/ の HTML を shoot.js で撮った画像（images/samples/）。


def pic(name, alt="", pos="50% 50%"):
    """見本の中の写真（軽量版）。飾りでないものだけ alt を書く"""
    webp_variants(name)
    return f'<img src="images/photos/w/{name}-800.webp" alt="{e(alt)}" style="object-position: {pos}" loading="lazy" decoding="async">'


@functools.lru_cache(None)
def sample_size(name):
    from PIL import Image
    return Image.open(os.path.join(OUT, "images/samples", name + ".webp")).size


def shot(name, alt, w=0, h=0, eager=False, cls=""):
    """見本の画像。大きさは画像から読む"""
    if not w:
        w, h = sample_size(name)
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="images/samples/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" {"fetchpriority" if eager else "loading"}="{"high" if eager else "lazy"}" decoding="async">'


def shot2(name, alt, eager=False):
    """横長の書類・画面。狭い画面では、同じ中身を縦に組んだ「名前-sp」に替える（縮めて読めなくしない）"""
    w, h = sample_size(name + "-sp")
    return f'<picture><source media="(max-width: 899px)" srcset="images/samples/{name}-sp.webp" width="{w}" height="{h}">{shot(name, alt, eager=eager)}</picture>'


def fig(cls, body, label=""):
    """見本の枠。label は読み上げ用の説明。架空の会社であることは、絵ごとに書かず、ページの終わりに1行だけ書く（web_short.py の sv_next）"""
    return f'<figure class="{cls}"{f" role={chr(34)}group{chr(34)} aria-label={chr(34)}見本：{e(label)}{chr(34)}" if label else ""}>{body}</figure>'


def sec(sid, title, body, cls="", text=""):
    lead = f'<p class="sv-lead">{e(text)}</p>' if text else ""
    return f"""    <section class="sv-sec{" " + cls if cls else ""}" id="{sid}">
      <div class="container reveal"><h2 class="sv-h">{lines_html(title)}</h2>{lead}
        {body}
      </div>
    </section>"""


def sv_plate(sid, title, body, name, alt, w, h, pos="50% 50%", cls=""):
    """画面いっぱいの写真に、白い札を重ねる節（design-patterns.md「参考：jectone.jp」）。札で言うことは1つ。支援先・当社の写真と読める説明は付けない"""
    return f"""    <section class="sv-plate{" " + cls if cls else ""}" id="{sid}" style="--pos: {pos}">
      {photo(name, alt=alt, width=w, height=h)}
      <div class="container reveal"><div class="sv-plate__card"><h2 class="sv-h">{lines_html(title)}</h2>{body}</div></div>
    </section>"""


def src_line(key, note=""):
    return proof_src(note or WEB_SURVEY[key]["note"], [survey_source(key)])


def br(text):
    return "<br>".join(e(x) for x in text.split("|"))


# ---------------------------------------------------------------- ホームページ制作
def website_hero():
    return fig("sc-sites", shot("nokiba-top-pc", "工務店のトップページ。縁側の写真に「古い家を、これからも住める家に。」の見出し", eager=True)
               + shot("hirune-top-sp", "喫茶店のトップページ。窓ぎわの朝食の写真と、品書き", 780, 1240, True)
               + shot("hoshimizu-top-sp", "修理会社のトップページ。「お湯が出ない。直せます。」の見出しと電話番号", 780, 1240, True))


def rebuild_fig():
    """古いページ（奥）と、つくり直したページ（手前）"""
    return f"""<figure class="sc-redo">{shot("t-website", "2009年で更新が止まった、古いホームページの見本", cls="sc-redo__old")}
          {shot("nokiba-top-pc", "つくり直したあとのページの見本")}</figure>"""


def website_plans(d):
    """3つのプランを、積み上がる量で比べる。どのプランも下から同じ段で始まる"""
    base = ["6つのページ", "問い合わせフォーム", "月1回、当社で差し替え"]
    more = [[], ["お知らせを自社でも更新", "ヒアリングで文章をつくる", "目的別のフォーム"], ["予約・ネット販売・|外国語・会員ページから|必要なもの"]]
    cols = ""
    for i, p in enumerate(d["plans"]):
        make, care, tail = first_year(p)
        blocks = [(t, k) for k in range(i, -1, -1) for t in (more[k] if k else base)]
        stack = "".join(f'<li class="is-{k}">{lines_html(t)}</li>' for t, k in blocks)
        cols += f"""<li><ul class="sc-plans__stack">{stack}</ul>
            <h3>{e(p["name"])}{"<span>おすすめ</span>" if p.get("rec") else ""}</h3>
            <p class="wfee__price">{"".join(price_num(*x) for x in p["price"])}</p>
            <p class="sc-plans__year">1年目の合計 <b>{make + care}</b>万円{tail}</p>
            <p class="sc-plans__fit">{e(p["fit"])}</p><p class="sc-plans__fix">修正は{e(dict(p["spec"])["修正"])}</p></li>"""
    c = dict(d["common"])
    o = next(m for m in WEB_MENU["recruit"]["menus"] if m["id"] == "site")
    return f"""    <section class="sv-sec sv-sec--soft" id="price">
      <div class="container reveal">
        <div class="sv-price__top"><div><h2 class="sv-h">{lines_html(d["plans_title"])}</h2>{sv_terms()}</div><div>{ask_btn("website")}</div></div>
        <ol class="sc-plans">{cols}</ol>
        <p class="sv-price__note">基本の内容の料金です。ほかに足したいことがあれば、別にお見積もりします。撮影、ドメイン代などの実費も、別にかかります。</p>
        {sv_more("毎月の保守・運用と、お願いすること", [("保守・運用に含むもの", e(SITE_CARE)), ("お願いすること", e(c["お願いすること"])), ("別に見積もるもの", e(c["別に見積もるもの"])), ("含まないもの", menu_links(c["含まないもの"], "website")), ("1年目の合計", "制作費と、保守・運用12か月分を足した金額です。")])}
        <a href="{o["href"]}" class="sc-other"><b>採用ホームページは、別のプランです</b><span class="wfee__price">{"".join(price_num(*x) for x in o["price"])}</span>{ARROW}</a>
      </div>
    </section>"""


def website_own(d):
    _, _, _, href, img, alt = WEB_WORKS[0]
    return f"""    <section class="sv-sec sc-site" id="own">
      <div class="container reveal"><h2 class="sv-h">{lines_html("このサイトも、|社内でつくりました。")}</h2><a href="{href}"><img src="images/{img}" alt="{e(alt)}" width="960" height="560" loading="lazy" decoding="async"></a></div>
    </section>"""


# ---------------------------------------------------------------- Googleマップ対策
def map_hero():
    return fig("sc-map", f"""{shot("m-town", "港町の地図。海の近くに、喫茶店の印がある", eager=True, cls="sc-map__bg")}
            <div class="sc-map__card"><p>整える前</p>{shot("m-before", "写真も営業時間もない、店の情報")}</div>
            <div class="sc-map__card is-after"><p>整えたあと</p>{shot("m-after", "写真・説明・営業時間・定休日・駐車場までそろった、店の情報", eager=True)}</div>""", "地図に出る店の情報の、整える前とあと")


def map_look(d):
    """主役は当社がすること。お客様が確かめる割合は、選んだ理由として小さく添える"""
    does = [("口コミの内容", "返信文の|下書き", "月1回、まとめてお届け"), ("写真", "写真を|選ぶ", "お持ちの写真から、10枚ほど"), ("営業時間", "営業時間を|直す", "住所・電話・説明文も一緒に")]
    cols = "".join(f'<li><h3>{lines_html(t)}</h3><p>{e(x)}</p><p class="sc-look__n" style="--v: {survey_value("map", k)}%"><span>{e(k)}を見る人</span><b>{survey_value("map", k):g}</b>%</p></li>' for k, t, x in does)
    return sec("data", "お客様が地図で見る所を、|代わりに整えます。", f'<ol class="sc-look">{cols}</ol>{src_line("map")}', "sv-sec--soft")


def map_reply(d):
    return f"""    <section class="sc-reply" id="does">
      {pic("u-cafe-counter", "木のカウンターに置いた、泡で葉の模様を描いたコーヒー", "20% 50%")}
      <div class="reveal"><h2 class="sv-h">{lines_html("口コミの返事を、|一緒に考えます。")}</h2>
        {fig("sc-paper", shot("m-reply", "待ち時間が長かったという口コミと、お店からの返信文の下書き"))}
        <p>内容を確かめてから、お店が返信します。口コミを買うことはしません。</p></div>
    </section>"""


# ---------------------------------------------------------------- SEO対策・記事づくり
def seo_hero():
    return fig("sc-article", shot("d-article", "「古い家の冬は、なぜ寒い？」という記事のページ。写真、分かること、本文が並ぶ", eager=True) + shot("d-serp-seo", "「古い家 寒い 対策」と検索して、その記事が出たところ", eager=True), "検索された言葉と、その答えになる記事")


def seo_own(d):
    slugs = ["akiya-minpaku-suitability", "minpaku-180days-rule", "airdna-revenue-simulation"]
    links = "".join(f'<li><a href="media/{a["slug"]}.html">{e(re.sub(r"<[^>]+>", "", a["title"]))}{ARROW}</a></li>' for a in (ARTICLE_BY_SLUG[s] for s in slugs if s in ARTICLE_BY_SLUG))
    return f"""    <section class="sc-wall" id="own">
      <a href="media.html"><img src="images/works/akiyado-wall.webp" alt="アキヤドで公開している記事の表紙を並べたところ" width="1920" height="630" loading="lazy" decoding="async"></a>
      <div class="container reveal"><p class="sc-wall__n">約<b>{len(ARTICLES) // 10 * 10}</b>本</p>
        <h2 class="sv-h">{lines_html("自社のメディアも、|記事で育てています。")}</h2>
        <div><p>空き家と民泊のメディア「アキヤド」。調べて書き、古くなった情報は直しています。</p><ul>{links}</ul></div></div>
    </section>"""


# ---------------------------------------------------------------- SNS広告
def sns_ads_hero():
    return fig("sc-ad", f"""{shot("d-ad", "庭の見える居間の写真に「雨の日も、庭を眺めて過ごせる平屋。」と書いた、完成見学会の広告", eager=True, cls="is-phone")}
            <ul class="sc-ad__who"><li>みどり浜市と、隣の2市</li><li>30〜49歳</li><li>見学会の3週間前から</li></ul>""", "完成見学会の広告と、見せる相手")


def ages_fig():
    """整体院：車で30分以内・35〜65歳に絞った"""
    return range_fig("m-clinic", "広告を見せる範囲を、整体院から車で30分以内に絞った地図", [("場所", "車で30分以内"), ("年齢", "35〜65歳")])


def reel_fig():
    """見学会：家事のしやすさと収納を見せる、15秒の縦の動画（写真は見本）。手前と奥に2台重ねる"""
    back = '<img src="images/photos/w/b-sea-view-living-800.webp" alt="" width="800" height="450" loading="lazy" decoding="async" style="object-position: 34% 50%">'
    front = '<img src="images/photos/w/b-kitchen-breakfast-800.webp" alt="" width="800" height="450" loading="lazy" decoding="async" style="object-position: 78% 50%">'
    return f'<figure class="sc-reel" role="group" aria-label="広告に使った、15秒の縦の動画の見本"><div><span>{back}</span><span class="is-front">{front}<i aria-hidden="true"></i></span></div><p><b>15</b>秒の動画で、家事のしやすさと、収納の広さを見せました</p><figcaption>写真は見本です</figcaption></figure>'


def reach_svg(kind):
    """届ける相手の範囲：SNS広告は、まだ知らない人へ。SNS運用は、アカウントを見てくれる人へ"""
    a, b = ("on", "off") if kind == "sns-ads" else ("off", "on")
    return f"""<svg class="sc-reach" viewBox="0 0 480 264" aria-hidden="true"><ellipse cx="240" cy="132" rx="236" ry="128" class="{a}"/><ellipse cx="240" cy="164" rx="138" ry="82" class="{b}"/>
          <text x="240" y="60" class="t-{a}">まだ知らない人</text><text x="240" y="142" class="t-on">見てくれる人</text><rect x="194" y="166" width="92" height="46" rx="23" class="me"/><text x="240" y="198" class="t-me">御社</text></svg>"""


def sns_vs(key):
    return vs_two([("sns-ads", "まだつながりの|ない人に、|広告で知らせる", reach_svg("sns-ads")), ("sns", "見てくれる人に、|様子を|伝え続ける", reach_svg("sns"))], key)


def vs_two(items, key):
    menus = {m["id"]: m for m in WEB_MENU["marketing"]["menus"]}
    cell = lambda m, x, s: (f'<li class="is-own"><p>{e(menus[m]["name"])}</p><b>{lines_html(x)}</b>{s}</li>' if m == key else
                            f'<li><p><a href="{menus[m]["href"]}">{e(menus[m]["name"])}{ARROW}</a></p><b>{lines_html(x)}</b>{s}</li>')
    return f'<ul class="sv-vs">{"".join(cell(*x) for x in items)}</ul>'


# ---------------------------------------------------------------- SNS運用
def sns_hero():
    return fig("sc-feed", shot("d-feed", "茶房のアカウント。庭や縁側の写真と、お休みや見ごろを知らせる言葉の投稿が9枚並ぶ", eager=True, cls="is-phone"), "投稿9枚")


def sns_relay(d, foot):
    steps = [("お店", "写真を送る", f'<div class="sc-relay__ph">{pic("autumn-garden", "紅葉した庭と池")}</div><p class="sc-relay__say">もみじが赤くなりました。2時ごろがきれいです。</p>'),
             ("当社", "画像と文章をつくる", '<p class="sc-relay__doc">一番よく見えるのは、午後2時ごろです。<br>23日は祝日ですが、開けています。</p>'),
             ("お店", "内容を確かめる", '<p class="sc-relay__say">23日だけ、16時に閉めます。</p>'),
             ("当社", "投稿する", '<p class="sc-relay__doc">一番よく見えるのは、午後2時ごろです。<br>23日は祝日ですが、開けています。<mark>この日は16時に閉めます。</mark></p>')]
    items = "".join(f'<li class="{"is-we" if w == "当社" else ""}"><p>{w}</p><h3>{e(t)}</h3>{x}</li>' for w, t, x in steps)
    return sec("flow", d["does_title"], fig("sc-relay", f"<ol>{items}</ol>", "投稿1本ができるまで") + foot)


def sns_calendar(d):
    """2027年11月（1日は月曜）の、週2回の投稿"""
    return sec("calendar", "週に2回、|投稿が続きます。", fig("sc-board", shot2("d-cal", "11月の投稿の予定表。8回分の写真、題、時刻と、予約ずみ・確認中・写真待ちの状態が並ぶ")), "sv-sec--soft", "季節や行事に合わせて、年間の予定を先につくります。")


# ---------------------------------------------------------------- 戦略・ブランドづくり
def strategy_hero():
    return fig("sc-board is-hero", shot2("p-sum", "計画書の1枚目。誰に、何を、どう届けるか、半年後の目標、1月から6月までにすること、かかる金額をまとめている", True))


def strategy_meet(d):
    """予算の決まり：結果を見る前に、増やす線と止める線を決める"""
    rows = [("かけてよい額を決める", "契約1件で残る利益から、広告にかけてよい上限を出します。上限がないと、売上は増えても利益が減ります。"),
            ("小さく試す", "地域や商品を絞って始めます。確かめることは、1回に1つ。何が効いたのかが分かるようにします。"),
            ("増やすか、止める", "先に決めた線で判断します。広告がなくても来ていたお客様は、効果に数えません。")]
    li = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in rows)
    fig2 = sheet_fig("lines", "計画書の「増やす線と止める線」のページの見本。工事1件にかけてよい額と、増やす・直して続ける・止めるの条件をまとめている")
    return sec("does", "増やす線と、|止める線を、|先に決めます。", f'<ol class="th-arrow">{li}</ol>{fig2}', "sv-case is-light th-paper", "結果が出てから考えると、使ったお金が惜しくなり、やめられません。月1回の打ち合わせでは、始める前に決めた線と、今の数字を比べます。")


def strategy_keep(d):
    return sec("keep", "計画書は、|手元に残ります。", f"""<div class="sc-keep">{sv_pic("strategy")}<ul><li>自社で進める</li><li>今の会社に頼む</li><li>当社に頼む</li></ul></div>""", text="今頼んでいる会社を、替える必要はありません。")


# ---------------------------------------------------------------- 採用戦略・計画づくり
def recruit_plan_hero():
    return fig("sc-board is-hero", shot2("d-back", "11月に来てほしい人を決めてから、4月1日の入社をはさみ、6月に受け入れ方を見直すまでの工程表", True))


def recruit_plan_start(d):
    return sv_plate("start", "4月の入社なら、|募集の準備は|11月に始めます。", "<p>求人を出す前に、来てほしい人を決め、求人票とホームページを用意します。</p>", "u-calendar-pins", "日付に赤い画びょうを留めたカレンダー", 1920, 1281, "50% 60%")


def recruit_plan_budget(d):
    """棒は金額の割合どおり。金額は棒の外に書く"""
    def bar(t, total, items):
        return (f'<li><p>{e(t)}<span>{money(total)}</span></p><div class="sv-split" aria-hidden="true">{"".join(f"""<i style="flex: {v} 1 0"></i>""" for _, _, v in items)}</div>'
                f'<ul class="sv-split__key">{"".join(f"<li>{e(n)} <b>{e(x)}</b></li>" for n, x, _ in items)}</ul></li>')
    first = [("採用ホームページ", "10万円", 10)]
    month = [("広告費", "10万円", 10), ("手数料", "3万円", 3), ("採用ホームページの管理", "5,000円", 0.5)]
    return sec("budget", "募集の時期と方法、|予算まで決めます。", fig("sc-budget", f'<ul>{bar("はじめに", "10万円", first)}{bar("広告を出す月", "13万5,000円", month)}</ul>', "予算の計画"))


# ---------------------------------------------------------------- 採用ホームページ
def recruit_site_hero():
    return fig("sc-phones", shot("minamo-top-sp", "トップページ。廊下の写真に「また来たよ、と言われる宿で働く。」の見出しと、応募するのボタン", 780, 1520, True) + shot("minamo-work-sp", "仕事紹介のページ。客室係の一日を、13時から順に紹介している", 780, 1520, True))


def divide_fig():
    """会社のページの中の小さな採用欄（奥）と、採用専用のホームページ（手前）"""
    return f"""<figure class="sc-redo">{shot("d-company", "会社のホームページの見本。採用情報は、一番下の小さなリンクだけ", cls="sc-redo__old")}
          {shot("minamo-top-pc", "採用専用のホームページの見本")}</figure>"""


# ---------------------------------------------------------------- 求人広告・SNS採用広告
def recruit_ads_hero():
    return fig("sc-job", shot("d-ad-job", "客室の写真に「昼から、夜まで。客室係を募集。」と書いた、SNSの広告", eager=True, cls="is-phone") + shot("d-jobsite", "求人サイトに載せた、旅館の客室係の求人", eager=True), "同じ募集を、SNSと求人サイトに出したところ")


def ad_cost_bars(rows, on="介護"):
    """職種ごとの広告費。濃い色は、下の計算で例にする1つだけ（on）。数字は棒の先に書く"""
    full = max(v for _, v in WEB_AD_COST)
    return f'<ol class="sc-cost">{"".join(f"""<li{" class=is-on" if n == on else ""} style="--v: {v / full:.3f}"><span>{e(n)}</span><p>約<b>{v}</b>万円</p></li>""" for n, v in rows)}</ol>'


AD_COST_TITLE = "応募1件の広告費は、|約1万円から|約8万円まで。"
AD_COST_LEAD = "応募1件あたりの広告費を、職種ごとに比べました。当社が支援した、InstagramとFacebookの採用広告の実績です。"
AD_COST_NOTE = """<ul class="sc-cost__note"><li>当社の手数料は含みません。</li><li>「アルバイト」とある職種のほかは、中途採用の実績です。</li><li>職種ごとに4社以上の実績を集めた、真ん中の値です。地域や時期、求人の内容によって変わり、応募の数をお約束するものではありません。</li></ul>"""


def recruit_ads_cost(d):
    return sec("cost", AD_COST_TITLE, f"""{ad_cost_bars(WEB_AD_COST)}
        <div class="sc-cost__foot"><div class="sc-calc"><p>例えば、介護職</p><p>広告費<b>20</b>万円</p><p>応募<b>4</b>件ほど</p></div>{AD_COST_NOTE}</div>""", "sv-case sc-dark", AD_COST_LEAD)


def recruit_ads_age(d):
    body = "<dl><div><dt>求人サイト</dt><dd>今、仕事を探している人へ</dd></div><div><dt>Instagram・Facebook</dt><dd>まだ、探していない人へ</dd></div></dl><p>どちらに出すかは、職種と時期を伺って決めます。</p>"
    return sv_plate("data", "来てほしい人に合わせて、|出す場所を選びます。", body, "b-forest-living-friends", "日の入る部屋で、思い思いに話す4人", 1536, 1024, "50% 45%")


# ---------------------------------------------------------------- 採用代行
def recruit_rpo_hero():
    return fig("sc-board is-hero", shot2("d-week", "1週間の予定表。当社が応募のお礼、日程の調整、声かけ、質問への返事、求人の見直しをし、御社は面接と採用の判断だけをする", True))


def recruit_rpo_sheet(d):
    day = [("8:30", "お迎え"), ("10:00", "入浴"), ("12:00", "昼食・休憩"), ("14:00", "体操"), ("16:00", "お見送り")]
    clock = f'<ol class="sc-diff__day">{"".join(f"<li><b>{t}</b>{e(x)}</li>" for t, x in day)}</ol>'
    rows = [("介護業務全般をお任せします", "お年寄り20人ほどの、日中の暮らしを手伝います", "人数で書く"), ("シフト制（応相談）", clock, "時刻で書く"),
            ("経験者優遇", "仕事の経験は問いません", "条件をはっきり書く。経験の条件は、経営者に確かめて直しました"), ("アットホームな職場です", "子どもの行事で休む日は、互いに代わります", "できごとで書く")]
    items = "".join(f'<li><p class="is-was">{e(a)}</p><div>{b if b.startswith("<") else f"<p>{e(b)}</p>"}<span>{e(c)}</span></div></li>' for a, b, c in rows)
    return sec("sheet", "求人票は、現場の方にも|お話を伺って書きます。", fig("sc-diff", f'<p class="sc-diff__h"><span>直す前</span><span>直したあと</span></p><ol class="sc-diff__rows">{items}</ol>'), "sv-sec--soft")


def recruit_rpo_reply(d):
    c = d["claim"]["sub"]
    _, v, _ = c["proof"][0]
    return f"""    <section class="sv-sec sv-case sc-dark" id="does">
      <div class="container reveal sc-letter"><div><h2 class="sv-h">{lines_html("返事が遅くて、|辞退する人もいます。")}</h2>
        <p class="sc-letter__n"><b>{v}</b>％</p><p class="sc-cap">選考の途中で辞退した人のうち、会社の返事がない・遅いことを理由に挙げた人</p><p class="sc-letter__do">最初のお礼と日程の連絡を、当社が代わりに送ります。</p>{src_line("decline")}</div>
        {fig("sc-paper", shot("d-mail", "応募へのお礼と、面接の候補の日を2つ書いたメール"))}</div>
    </section>"""
