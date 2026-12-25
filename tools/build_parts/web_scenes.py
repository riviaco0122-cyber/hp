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


def shot(name, alt, w=1440, h=900, eager=False, cls=""):
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="images/samples/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" {"fetchpriority" if eager else "loading"}="{"high" if eager else "lazy"}" decoding="async">'


def fig(cls, body, what="架空の会社", label=""):
    """見本の枠。label は読み上げ用の説明"""
    return f'<figure class="{cls}"{f" role={chr(34)}group{chr(34)} aria-label={chr(34)}見本：{e(label)}{chr(34)}" if label else ""}>{body}<figcaption>見本（{e(what)}）</figcaption></figure>'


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


def gantt(heads, rows):
    """順番の表。rows は (すること, 始まりの列, 終わりの列, 添え書き)"""
    body = "".join(f'<li style="--a: {a}; --b: {b}"><b>{e(t)}</b><span>{e(x)}</span></li>' for t, a, b, x in rows)
    return f'<div class="sc-gantt" style="--n: {len(heads)}"><p>{"".join(f"<i>{e(h)}</i>" for h in heads)}</p><ol>{body}</ol></div>'


# ---------------------------------------------------------------- ホームページ制作
def website_hero():
    return fig("sc-sites", shot("nokiba-top-pc", "工務店のトップページ。縁側の写真に「古い家を、これからも住める家に。」の見出し", eager=True)
               + shot("hirune-top-sp", "喫茶店のトップページ。窓ぎわの朝食の写真と営業時間", 780, 1240, True)
               + shot("hoshimizu-top-sp", "修理会社のトップページ。「お湯が出ない。それ、直せます。」の見出しと電話番号", 780, 1240, True))


def rebuild_fig():
    """古いページ（奥）と、つくり直したページ（手前）"""
    return f"""<figure class="sc-redo"><div class="sc-redo__old"><p class="tr-bar"><i></i><i></i><i></i></p><p class="tr-old">ようこそ！<small>最終更新 2009年</small></p><p class="tr-cols"><span class="tr-img"></span><span class="tr-img"></span></p></div>
          {shot("nokiba-top-pc", "つくり直したあとのページの見本")}<figcaption>画面は見本です（架空の会社）</figcaption></figure>"""


def website_pages(d):
    keys = ["top", "service", "company", "contact", "faq", "privacy"]
    items = "".join(f'<li>{shot("nokiba-" + k + "-card", f"見本の「{t}」のページ", 1200, 800)}<b>{e(t)}</b></li>' for k, (t, _) in zip(keys, d["pages"]))
    return sec("pages", d["pages_title"], fig("sc-pages", f"<ol>{items}</ol>", "架空の工務店")
               + sv_more("6つのページに載せるもの", [(t, e(x)) for t, x in d["pages"]]) + sv_more(d["spec_title"], [(t.replace("|", ""), e(x)) for t, x in d["spec"]]))


def website_plans(d):
    """3つのプランを、積み上がる量で比べる。どのプランも下から同じ段で始まる"""
    base = ["6つのページ", "問い合わせフォーム", "月1回、当社で差し替え"]
    more = [[], ["お知らせを自社でも更新", "聞き取りで文章をつくる", "目的別のフォーム"], ["予約・ネット販売・|外国語・会員ページから|必要なもの"]]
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
    blank = "".join(f"<div><dt>{t}</dt><dd>登録なし</dd></div>" for t in ("営業時間", "定休日", "説明文"))
    full = "".join(f"<div><dt>{t}</dt><dd>{x}</dd></div>" for t, x in (("営業時間", "7:30〜17:00"), ("定休日", "木曜")))
    streets = f'<svg viewBox="0 0 640 720" preserveAspectRatio="xMidYMid slice" aria-hidden="true" class="sv-pic">{_streets(640, 720)}{_pin(150, 250, 1.6, "mm")}{_pin(560, 420, 1.6, "mm")}{_pin(440, 150, 2.2, "s")}</svg>'
    return fig("sc-map", f"""{streets}
            <div class="sc-map__card"><p>整える前</p><i>写真なし</i><b>ひるね舟</b><dl>{blank}</dl></div>
            <div class="sc-map__card is-after"><p>整えたあと</p><div>{pic("b-breakfast-table-forest", "朝ごはんの並んだ机")}{pic("b-woman-tea-sea", "窓ぎわの席でお茶を飲む人", "40% 50%")}</div><b>ひるね舟</b><dl>{full}</dl></div>""", "架空の喫茶店", "地図に出る店の情報の、整える前とあと")


def map_look(d):
    """主役は当社がすること。お客様が確かめる割合は、選んだ理由として小さく添える"""
    does = [("口コミの内容", "返信文の|下書き", "月1回、まとめてお届け"), ("写真", "写真を|選ぶ", "お持ちの写真から、10枚ほど"), ("営業時間", "営業時間を|直す", "住所・電話・説明文も一緒に")]
    cols = "".join(f'<li><h3>{lines_html(t)}</h3><p>{e(x)}</p><p class="sc-look__n" style="--v: {survey_value("map", k)}%"><span>{e(k)}を見る人</span><b>{survey_value("map", k):g}</b>%</p></li>' for k, t, x in does)
    return sec("data", "お客様が地図で見る所を、|代わりに整えます。", f'<ol class="sc-look">{cols}</ol>{src_line("map")}', "sv-sec--soft")


def map_reply(d):
    return f"""    <section class="sc-reply" id="does">
      {pic("u-cafe-counter", "木のカウンターに置いた、泡で葉の模様を描いたコーヒー", "20% 50%")}
      <div class="reveal"><h2 class="sv-h">{lines_html("口コミの返事を、|一緒に考えます。")}</h2>
        {fig("sc-talk", '<blockquote><b>お客様の口コミ</b>朝ごはんがおいしかったです。日曜の9時は混んでいて、少し待ちました。</blockquote><blockquote class="is-us"><b>返信文の下書き</b>お待たせしてしまい、申し訳ありませんでした。8時ごろまでは、比較的すぐにご案内できます。</blockquote>', "架空の喫茶店")}
        <p>内容を確かめてから、お店が返信します。口コミを買うことはしません。</p></div>
    </section>"""


# ---------------------------------------------------------------- SEO対策・記事づくり
def seo_hero():
    heads = ["窓とすきまから、熱が逃げる", "最初に直すのは、居間の窓", "工事の前に、床下を見る"]
    return fig("sc-article", f"""<p class="sv-find__q">古い家 寒い 対策</p>
            <div class="sc-article__page"><p class="sc-article__t">古い家の冬は、<br>なぜ寒い？</p>{pic("b-forest-sofa-tea", "窓辺でお茶を飲む人", "70% 50%")}<ol>{"".join(f"<li>{e(t)}<i></i><i></i></li>" for t in heads)}</ol></div>""", "架空の工務店", "検索された言葉と、その答えになる記事")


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
    return fig("sc-ad", f"""<div class="sc-ad__phone"><p><b>のき葉工務店</b>広告</p>{pic("b-rain-garden-living", "庭の見える居間", "30% 50%")}<span class="sc-ad__say">雨の日も、<br>庭を眺めて<br>過ごせる平屋。</span><p class="sc-ad__go">見学を予約する</p></div>
            <ul class="sc-ad__who"><li>みどり浜市と、隣の2市</li><li>30〜49歳</li><li>見学会の3週間前から</li></ul>""", "架空の工務店", "完成見学会の広告と、見せる相手")


def ages_fig():
    """整体院：車で30分以内・35〜65歳に絞った"""
    x = lambda a: 60 + (a - 10) * 7.4
    marks = "".join(f'<path class="tk" d="M{x(a):.0f},440 v12"/><text x="{x(a):.0f}" y="486" class="c">{a}</text>' for a in range(10, 81, 10))
    return f"""<figure class="sc-ages"><svg viewBox="0 0 640 520" role="img" aria-label="広告を見せる相手の図。車で30分以内に住む、35歳から65歳の人">
          <circle cx="320" cy="180" r="178" class="r1"/><circle cx="320" cy="180" r="146" class="r2"/>{_pin(320, 164, 1.8, "w", "s")}
          <text x="320" y="232" class="is-big c">車で30分以内</text>
          <path class="ax" d="M{x(10):.0f},440 H{x(80):.0f}"/><path class="on" d="M{x(35):.0f},440 H{x(65):.0f}"/><text x="{x(50):.0f}" y="416" class="is-big c">35〜65歳</text>{marks}</svg></figure>"""


def reel_fig():
    """見学会：家事のしやすさと収納を見せる、15秒の縦の動画（写真は見本）。手前と奥に2台重ねる"""
    back = '<img src="images/photos/w/b-sea-view-living-800.webp" alt="" width="800" height="450" loading="lazy" decoding="async" style="object-position: 34% 50%">'
    front = '<img src="images/photos/w/b-kitchen-breakfast-800.webp" alt="" width="800" height="450" loading="lazy" decoding="async" style="object-position: 78% 50%">'
    return f'<figure class="sc-reel" role="group" aria-label="広告に使った、15秒の縦の動画の見本"><div><span>{back}</span><span class="is-front">{front}<i aria-hidden="true"></i></span></div><p><b>15</b>秒の動画で、家事のしやすさと、収納の広さを見せました</p><figcaption>写真は見本です</figcaption></figure>'


def sns_ads_make(d):
    return sec("does", "いただいた写真から、|広告をつくります。", fig("sc-make", f"""<div>{pic("u-ryokan-table", "座卓と座椅子のある和室")}<b>いただいた写真</b></div>
            <div class="is-ad">{pic("u-ryokan-table", "", "62% 70%")}<span>平日の夜を、<br>部屋食で。</span><b>できた広告</b></div>""", "架空の宿"), "sv-case sc-dark", "座卓に目が行くように切り取り、言葉は2行だけにしました。")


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
    tiles = [pic("b-woman-tea-garden", "庭の見える席", "45% 50%"), '<p class="t is-g"><span>十一月の<br>お休み</span></p>', pic("autumn-garden", "紅葉した庭と池"),
             pic("b-dusk-engawa-house", "夕方の縁側"), pic("b-rain-window-dining", "窓辺の席"), '<p class="t"><span>寒い日は、<br>ほうじ茶を<br>濃いめに。</span></p>',
             '<p class="t is-s"><span>もみじは、<br>今が<br>見ごろです</span></p>', pic("u-hearth-window", "囲炉裏と障子"), pic("b-ginkgo-leaves", "いちょうの落ち葉")]
    return fig("sc-feed", f'<ul>{"".join(f"<li>{x}</li>" for x in tiles)}</ul>', "架空の茶房", "投稿9枚")


def sns_relay(d, foot):
    steps = [("お店", "写真を送る", f'<div class="sc-relay__ph">{pic("autumn-garden", "紅葉した庭と池")}</div><p class="sc-relay__say">もみじが赤くなりました。2時ごろがきれいです。</p>'),
             ("当社", "画像と文章をつくる", '<p class="sc-relay__doc">一番よく見えるのは、午後2時ごろです。<br>23日は祝日ですが、開けています。</p>'),
             ("お店", "内容を確かめる", '<p class="sc-relay__say">23日だけ、16時に閉めます。</p>'),
             ("当社", "投稿する", '<p class="sc-relay__doc">一番よく見えるのは、午後2時ごろです。<br>23日は祝日ですが、開けています。<mark>この日は16時に閉めます。</mark></p>')]
    items = "".join(f'<li class="{"is-we" if w == "当社" else ""}"><p>{w}</p><h3>{e(t)}</h3>{x}</li>' for w, t, x in steps)
    return sec("flow", d["does_title"], fig("sc-relay", f"<ol>{items}</ol>", "架空の茶房", "投稿1本ができるまで") + foot)


def sns_phone_photo(d):
    return sv_plate("photo", "撮るのは、|スマホで足ります。", "<p>特別な機材は必要ありません。お店で撮った写真を、そのまま送ってください。</p>", "u-phone-travel", "スマホで海辺の町の写真を撮る人の手", 1920, 1281, "50% 45%")


def sns_calendar(d):
    """2027年11月（1日は月曜）の、週2回の投稿"""
    ph = {2: "autumn-garden", 9: "b-rain-window-dining", 13: "u-hearth-window", 16: "b-ginkgo-leaves", 24: "b-woman-tea-garden", 28: "b-dusk-engawa-house"}
    word = {5: "お休み", 20: "見ごろ"}
    cells = "".join(f'<li class="{"is-ph" if n in ph else "is-w" if n in word else ""}">{pic(ph[n]) if n in ph else f"<b>{word[n]}</b>" if n in word else ""}<i>{n}</i></li>' for n in range(1, 31))
    return sec("calendar", "週に2回、|投稿が続きます。", fig("sc-cal", f'<ul aria-hidden="true">{"".join(f"<li>{w}</li>" for w in "月火水木金土日")}</ul><ol>{cells}</ol>', "架空の茶房の11月", "1か月の投稿の予定"), "sv-sec--soft", "季節や行事に合わせて、年間の予定を先につくります。")


# ---------------------------------------------------------------- 戦略・ブランドづくり
def strategy_hero():
    return fig("sc-plan", f"""<p class="sc-plan__t">のき葉工務店　集客の計画</p>
            <dl class="sc-plan__two"><div><dt>来てほしいお客様</dt><dd>築30年を超えた木の家に住む、50〜60代のご夫婦</dd></div><div><dt>選ばれている理由</dt><dd>見積もりの前に、床下まで見る</dd></div></dl>
            {gantt(["1月", "2月", "3月", "4月", "5月", "6月"], [("ホームページ", 1, 2, "つくり直す"), ("地図の情報", 2, 6, "整えて、続ける"), ("検索広告", 4, 6, "雨の季節の前に")])}
            <dl class="sc-plan__fee"><div><dt>はじめに</dt><dd>{money("13万円")}<small>ホームページ10万＋地図3万</small></dd></div><div><dt>4月から毎月</dt><dd>{money("14万5,000円")}<small>広告と手数料13万＋地図1万＋<wbr>保守5,000円</small></dd></div><div class="is-no"><dt>今はしない</dt><dd>SNSの投稿</dd></div></dl>""",
               "架空の工務店。計画と打ち合わせの料金は別です", "集客の計画書")


# 戦略を練るときに使う分析（人の確認 2026-12-25「この記事の一覧にあることは基本全部やる」）。
# 架空の会社の中身は入れず、戦略を組み立てる手順として見せる（人の指摘 2026-12-25「事例ベースではチープに見える。専門家的に見せよう」）
def strategy_flow(d):
    phases = [("環境を|調べる", [("PEST分析", "世の中の変化"), ("5フォース分析", "業界の競争"), ("3C分析", "顧客・自社・競合")], "追い風と、向かい風"),
              ("強みを|見極める", [("SWOT分析", "強みと弱み、機会と脅威"), ("バリューチェーン分析", "価値を生む仕事")], "伸ばす強みと、直す課題"),
              ("狙いを|定める", [("STP分析", "市場の分け方と、立ち位置")], "来てほしいお客様"),
              ("施策に|落とす", [("4P・4C分析", "商品・価格・場所・伝え方"), ("AIDMA・AISAS・SIPS", "買うまでの動き")], "順番と、予算")]
    li = "".join(f'<li><h3><b>{i}</b><span>{lines_html(t)}</span></h3><dl>{"".join(f"<div><dt>{e(n)}</dt><dd>{e(x)}</dd></div>" for n, x in ms)}</dl><p><span>決まること</span>{e(out)}</p></li>' for i, (t, ms, out) in enumerate(phases, 1))
    return sec("flow4", "戦略は、|4つの段階で|組み立てます。", f'<div class="sc-flow">{person("c-strategists")}<ol>{li}</ol><p class="sc-flow__base"><b>ロジックツリー・MECE</b>どの段階でも、漏れと重なりを確かめます。</p></div>', "sv-case")


def three_c(lead, title, sides):
    """3C：人物の立つ3つの円。お客様（働く人）と自社の円が重なる所が、選ばれる理由。sides は (絵, 名前, 英語, 調べること) を、相手・自社・競合の順で"""
    lens = '<svg class="c3-win" viewBox="0 0 110 291" aria-hidden="true"><path d="M55,0 A220,220 0 0 1 55,291 A220,220 0 0 1 55,0 Z"/></svg><b class="c3-word">選ばれる理由</b>'
    li = "".join(f'<li class="is-{c}"><div class="c3-disc">{person(p)}{lens if c == "you" else ""}</div><div><h3>{e(t)}<small>{en}</small></h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div></li>' for c, (p, t, en, xs) in zip(("you", "own", "other"), sides))
    return sec("three", title, f'<ol class="sc-c3">{li}</ol>', "sv-sec--soft", lead)


def strategy_three(d):
    return three_c("3C分析：お客様が望み、競合にはなく、御社にできること。3つを調べて探します。", "選ばれる理由を、|見つけます。",
                   [("c-customers", "市場・顧客", "Customer", ["市場の大きさと伸び", "困りごとと、望むこと", "比べ方と、決め手"]),
                    ("c-carpenter", "自社", "Company", ["強みと弱み", "選ばれてきた理由", "使える人手と予算"]),
                    ("c-other", "競合", "Competitor", ["商品と価格", "集客の方法", "お客様からの評判"])])


def recruit_plan_three(d):
    return three_c("3C分析：働く人が望み、ほかの求人にはなく、御社にあること。3つを調べて探します。", "選ばれる理由を、|見つけます。",
                   [("r-seeker", "働く人", "Candidate", ["仕事を選ぶ決め手", "今の仕事への不満", "求人の探し方"]),
                    ("r-pair", "自社", "Company", ["仕事と職場の魅力", "給与・休み・制度", "長く働く人の理由"]),
                    ("r-other", "ほかの求人", "Competitor", ["給与と休み", "仕事の見せ方", "働いた人の評判"])])


def strategy_four(d):
    """4P×4C：会社の側とお客様の側に人物を向かい合わせ、4つの組をあいだの問いで結ぶ"""
    rows = [("製品", "Product", "何を、|どんな価値として届けるか", "得られる価値", "Customer Value"), ("価格", "Price", "いくらなら、|納得して選ばれるか", "かかる負担", "Cost"),
            ("流通", "Place", "どこでなら、|手に取りやすいか", "買いやすさ", "Convenience"), ("販促", "Promotion", "何を使って、|どう伝えるか", "対話", "Communication")]
    li = "".join(f'<li><h3>{e(a)}<small>{en}</small></h3><p>{lines_html(q)}</p><h3>{e(b)}<small>{en2}</small></h3></li>' for a, en, q, b, en2 in rows)
    head = f'<div class="p4-head"><p><span><b>4P</b>会社から見る</span>{person("c-planners")}</p><p><span><b>4C</b>お客様から見る</span>{person("c-couple")}</p></div>'
    return sec("four", "売り方を、|両側から決めます。", f'<div class="sc-p4">{head}<ol>{li}</ol></div>', "", "4P・4C分析：会社の都合だけで決めず、お客様の側からも同じことを確かめます。")


def strategy_fork(d):
    return sec("data", d["claim"]["title"] + "。", f"""<div class="sc-fork"><p>御社のホームページで、<br>何の会社か伝わりますか？</p>
          <div><b>はい</b>{sv_pic("search-ads")}<h3>広告から始める</h3><span>伝わるなら、見る人を増やします。</span></div>
          <div><b>いいえ</b>{sv_pic("website")}<h3>先に、ページを整える</h3><span>広告は、そのあとに出します。</span></div></div>""", "sv-case sc-dark")


def strategy_meet(d):
    memo = fig("sc-memo", '<dl><div><dt>分かったこと</dt><dd>電話の多くが、床下の写真の話だった</dd></div><div><dt>変えること</dt><dd>その写真を、一番上へ移す</dd></div></dl>', "架空の工務店の、4月の打ち合わせ")
    return sv_plate("does", "月に1回、|見直します。", memo, "b-three-talk-sea", "窓の明るい部屋で、机を囲んで話す3人", 1536, 1024, "50% 40%", "is-r")


def strategy_keep(d):
    return sec("keep", "計画書は、|手元に残ります。", f"""<div class="sc-keep">{sv_pic("strategy")}<ul><li>自社で進める</li><li>今の会社に頼む</li><li>当社に頼む</li></ul></div>""", text="今頼んでいる会社を、替える必要はありません。")


# ---------------------------------------------------------------- 採用戦略・計画づくり
def recruit_plan_hero():
    return fig("sc-back", f"""<p class="sc-back__goal"><b>4月</b>入社</p>
            {gantt(["11月", "12月", "1月", "2月", "3月"], [("募集と面接", 4, 5, "広告を出す"), ("採用ホームページ", 2, 3, "つくる・公開"), ("求人原稿と写真", 2, 2, ""), ("採りたい人を決める", 1, 1, "")])}
            <p class="sc-back__say">入社の日から、さかのぼって決める</p>""", "架空の旅館", "入社の日から逆に数えた、募集の予定")


def recruit_plan_sort(d):
    trays = [("必要なこと", ["土日のどちらかに出られる", "車で30分以内に住んでいる"], ""), ("なくてもよいこと", ["接客の経験", "着物の着付け"], "is-off"), ("働く魅力", ["受け持ちは3部屋まで", "いつも2人1組で回る"], "is-on")]
    return sec("does", "誰に来てほしいかを、|先に決めます。", fig("sc-sort", "".join(f'<div class="{c}"><p>{e(t)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for t, xs, c in trays), "架空の旅館の、客室係の募集"), "sv-sec--soft")


def recruit_plan_start(d):
    return sv_plate("start", "4月の入社なら、|11月に始めます。", "<p>求人を出す前に、採りたい人を決め、原稿とホームページを用意します。</p><p class=\"sc-cap\">上の見本に合わせた場合</p>", "u-calendar-pins", "日付に赤い画びょうを留めたカレンダー", 1920, 1281, "50% 60%")


def recruit_plan_budget(d):
    """棒は金額の割合どおり。金額は棒の外に書く"""
    def bar(t, total, items):
        return (f'<li><p>{e(t)}<span>{money(total)}</span></p><div class="sv-split" aria-hidden="true">{"".join(f"""<i style="flex: {v} 1 0"></i>""" for _, _, v in items)}</div>'
                f'<ul class="sv-split__key">{"".join(f"<li>{e(n)} <b>{e(x)}</b></li>" for n, x, _ in items)}</ul></li>')
    first = [("採用ホームページ", "10万円", 10), ("求人原稿", "3万円", 3)]
    month = [("広告費", "10万円", 10), ("手数料", "3万円", 3), ("採用ホームページの管理", "5,000円", 0.5)]
    return sec("budget", "時期と方法と、|予算まで決めます。", fig("sc-budget", f'<ul>{bar("はじめに", "13万円", first)}{bar("広告を出す月", "13万5,000円", month)}</ul>', "架空の旅館。計画と打ち合わせの料金は別です", "予算の計画"))


# ---------------------------------------------------------------- 採用ホームページ
def recruit_site_hero():
    return fig("sc-phones", shot("minamo-top-sp", "トップページ。廊下の写真に「また来たよ、と言われる宿で働く。」の見出しと、応募するのボタン", 780, 1520, True) + shot("minamo-work-sp", "仕事紹介のページ。客室係の一日を、13時から順に紹介している", 780, 1520, True), "架空の旅館")


def divide_fig():
    """会社のページの中の小さな採用欄（奥）と、採用専用のホームページ（手前）"""
    return f"""<figure class="sc-redo"><div class="sc-redo__old"><p class="tr-bar"><i></i><i></i><i></i></p><p class="sc-redo__co">会社のホームページ</p><p class="tr-cols"><span class="tr-img"></span><span class="tr-img"></span></p><p class="tr-no">採用情報</p></div>
          {shot("minamo-top-pc", "採用専用のホームページの見本")}<figcaption>画面は見本です（架空の旅館）</figcaption></figure>"""


def recruit_site_day(d):
    return f"""    <section class="sc-day" id="does">
      <div class="container reveal"><h2 class="sv-h">{lines_html("働く一日が、|そのまま見えるように。")}</h2></div>
      {fig("sc-day__fig", '<picture><source media="(max-width: 899px)" srcset="images/samples/minamo-work-sp.webp" width="780" height="1520">' + shot("minamo-work-pc", "仕事紹介のページ。客室係の一日を、時刻と写真で紹介している", 1440, 1040) + "</picture>", "架空の旅館の、仕事紹介のページ")}
    </section>"""


def recruit_site_when(d):
    body = f'<p>アルバイトを探す人の{survey_value("recruit-site", "見る")}%が、会社のホームページや採用サイトを見ています。求人票の次に見る場所を、当社がつくります。</p>{src_line("recruit-site", "アルバイトを探す人に聞いた、2024年7〜8月の調査。")}'
    return sv_plate("data", d["claim"]["title"] + "。", body, "b-two-talk-sea-window", "窓ぎわの机で、向かい合って話す二人", 1536, 1024, "50% 35%", "is-r")


def recruit_site_pages(d):
    names = dict(zip([t for t, *_ in d["pages"]], ("top", "work", "people", "terms", "faq", "form")))
    items = "".join(f'<li>{shot(f"minamo-{names[t]}-card", "", 1000, 760)}<b>{e(t)}</b></li>' for t, *_ in d["pages"])
    return sec("pages", d["pages_title"], fig("sc-six", f"<ol>{items}</ol>", "架空の旅館") + sv_more("6つのページに載せるもの", [(t, e(x)) for t, x, *_ in d["pages"]]) + sv_more(d["spec_title"], [(t.replace("|", ""), e(x)) for t, x in d["spec"]]), "", d["pages_lead"])


# ---------------------------------------------------------------- 求人原稿
COPY_BEFORE = "介護スタッフ募集！アットホームな職場です"
COPY_AFTER = "デイサービスの介護職｜|日勤のみ・|16時半に終わります"


def recruit_copy_hero():
    return fig("sc-sheets", f'<div><p>直す前</p><b>{e(COPY_BEFORE)}</b><i></i><i></i><i></i><i></i></div><div class="is-after"><p>直したあと</p><b>{lines_html(COPY_AFTER)}</b><span>時給1,250円〜（変えていません）</span></div>', "架空の介護施設", "求人の題の、直す前とあと")


def recruit_copy_diff(d):
    day = [("8:30", "お迎え"), ("10:00", "入浴"), ("12:00", "昼食・休憩"), ("14:00", "体操"), ("16:00", "お見送り")]
    clock = f'<ol class="sc-diff__day">{"".join(f"<li><b>{t}</b>{e(x)}</li>" for t, x in day)}</ol>'
    rows = [("介護業務全般をお任せします", "お年寄り20人ほどの、日中の暮らしを手伝います", "人数で書く"), ("シフト制（応相談）", clock, "時刻で書く"),
            ("経験者優遇", "仕事の経験は問いません", "条件をはっきり書く。経験の条件は、経営者に確かめて直しました"), ("アットホームな職場です", "子どもの行事で休む日は、互いに代わります", "できごとで書く")]
    items = "".join(f'<li><p class="is-was">{e(a)}</p><div>{b if b.startswith("<") else f"<p>{e(b)}</p>"}<span>{e(c)}</span></div></li>' for a, b, c in rows)
    return sec("sample", "同じ仕事、同じ時給で、|ここまで変わります。", fig("sc-diff", f'<p class="sc-diff__h"><span>直す前</span><span>直したあと</span></p><ol class="sc-diff__rows">{items}</ol>', "架空の介護施設の求人票"), "sv-sec--soft")


def recruit_copy_hear(d):
    return f"""    <section class="sc-hear" id="does">
      {pic("u-notebook-writing", "話を聞きながら、ノートに書き取る手元", "40% 50%")}
      <div class="reveal"><h2 class="sv-h">{lines_html("書く前に、|現場の方にも伺います。")}</h2><p class="sv-lead">社内では当たり前で、求人票に書かれていないことを見つけます。</p>
        {fig("sc-talk", '<blockquote><b>経営者</b>経験がなくても、来てほしい。</blockquote><blockquote class="is-us"><b>現場の方</b>行事の日は、みんなで代わります。</blockquote>', "架空の介護施設")}</div>
    </section>"""


def recruit_copy_why(d):
    c = d["claim"]
    rows = sorted([(t, v, i == 0) for i, (_, xs) in enumerate(c["groups"]) for t, v, *_ in xs], key=lambda x: -x[1])
    bars = "".join(f'<li class="{"is-on" if on else ""}" style="--v: {v / 40:.3f}"><span>{e(t)}</span><i></i><b>{v}<small>％</small></b></li>' for t, v, on in rows)
    return sec("data", c["title"] + "。", f'<p class="sc-key"><b>求人票の書き方で直せる</b><span>条件そのもの</span></p><ol class="sc-why">{bars}</ol>{src_line("recruit-copy")}', "sv-case sc-dark", "給与を変えずに直せる2つを、当社が書き直します。")


# ---------------------------------------------------------------- 求人広告・SNS採用広告
def recruit_ads_hero():
    return fig("sc-job", f"""<div class="sc-ad__phone"><p><b>旅館 みなも坂</b>広告</p>{pic("u-futon-room", "布団と椅子のある客室", "50% 50%")}<span class="sc-ad__say">昼から、夜まで。<br>客室係を募集。</span><p class="sc-ad__go">仕事を見る</p></div>
            <div class="sc-job__site"><p>求人サイト</p><b>旅館の客室係｜<br>昼から夜の勤務</b><dl><div><dt>時給</dt><dd>1,250円〜</dd></div><div><dt>経験</dt><dd>なくても応募できます</dd></div></dl></div>""", "架空の旅館", "同じ募集を、SNSと求人サイトに出したところ")


def ad_cost_bars(rows):
    full = max(v for _, v in WEB_AD_COST)
    return f'<ol class="sc-cost">{"".join(f"""<li class="{"is-low" if v / full < .3 else ""}" style="--v: {v / full:.3f}"><span>{e(n)}</span><p>約<b>{v}</b>万円</p></li>""" for n, v in rows)}</ol>'


AD_COST_LEAD = "当社が支援した、InstagramとFacebookの採用広告の実績から"
AD_COST_NOTE = "職種ごとに4社以上の実績を集め、真ん中の値を載せています。「アルバイト」と書いていない職種は、中途採用です。手数料は別にかかります。地域や時期、求人の内容によって変わり、応募の数をお約束するものではありません。"


def recruit_ads_cost(d):
    return sec("cost", "応募1件に、|広告費はいくらかかるか。", f"""{ad_cost_bars(WEB_AD_COST)}
        <div class="sc-cost__foot"><div class="sc-calc"><p>例えば、介護職</p><p>広告費<b>20</b>万円</p><p>応募<b>4</b>件ほど</p></div><p class="sc-cap">{e(AD_COST_NOTE)}</p></div>""", "sv-case sc-dark", AD_COST_LEAD)


def recruit_ads_age(d):
    body = "<dl><div><dt>求人サイト</dt><dd>今、仕事を探している人へ</dd></div><div><dt>Instagram・Facebook</dt><dd>まだ、探していない人へ</dd></div></dl><p>どちらに出すかは、職種と時期を伺って決めます。</p>"
    return sv_plate("data", "採りたい人に合わせて、|出す場所を選びます。", body, "b-forest-living-friends", "日の入る部屋で、思い思いに話す4人", 1536, 1024, "50% 45%")


# ---------------------------------------------------------------- 採用代行
def recruit_rpo_hero():
    """1週間の予定表：当社と御社の受け持ちを、色の面で分ける"""
    we = [(1, 1, 1, "応募の|お礼"), (1, 2, 1, "日程の|調整"), (2, 1, 2, "声かけ"), (3, 1, 1, "質問に|返事"), (3, 2, 1, "求人の|見直し"), (4, 1, 1, "面接の|案内"), (4, 2, 1, "応募の|お礼"), (5, 1, 2, "日程の|調整")]
    you = [(3, "14時に|面接"), (5, "採用を|決める")]
    cells = "".join(f'<li class="is-we" style="grid-column: {a + 1}; grid-row: {b + 1} / span {n}"><span>{br(t)}</span></li>' for a, b, n, t in we) + "".join(f'<li class="is-you" style="grid-column: {a + 1}; grid-row: 4"><span>{br(t)}</span></li>' for a, t in you)
    days = "".join(f'<li class="is-day" style="grid-column: {i + 2}; grid-row: 1">{w}</li>' for i, w in enumerate("月火水木金"))
    return fig("sc-week", f'<ol>{days}<li class="is-who is-we" style="grid-area: 2 / 1 / span 2">当社</li><li class="is-who is-you" style="grid-area: 4 / 1">御社</li>{cells}</ol>', "架空の旅館の、ある1週間", "1週間の予定表。当社と御社の受け持ち")


def recruit_rpo_days(d):
    items = "".join(f'<li class="{"is-we" if who == "当社" else "is-you"}"><span>{e(when)}</span><p>{who}</p><em>{e(x)}</em></li>' for when, who, x in d["claim"]["band"])
    return sec("data", "面接と判断のほかは、|当社が連絡します。", f'<ol class="sc-days">{items}</ol>')


def recruit_rpo_rule(d):
    return sv_plate("rule", "文面と決まりを、|先に一緒に決めます。", "<ul><li>応募のお礼</li><li>質問への返事</li><li>面接の案内</li></ul><p>御社らしい言葉にそろえてから、連絡を始めます。</p>", "u-two-papers", "書類を見ながら相談する、2人の手元", 2000, 1100, "60% 50%")


def recruit_rpo_reply(d):
    c = d["claim"]["sub"]
    _, v, _ = c["proof"][0]
    return f"""    <section class="sv-sec sv-case sc-dark" id="does">
      <div class="container reveal sc-letter"><div><h2 class="sv-h">{lines_html("返事が遅くて、|辞退する人もいます。")}</h2>
        <p class="sc-letter__n"><b>{v}</b>％</p><p class="sc-cap">選考の途中で辞退した人のうち、会社の返事がない・遅いことを理由に挙げた人</p><p class="sc-letter__do">最初のお礼と日程の連絡を、当社が代わりに送ります。</p>{src_line("decline")}</div>
        {fig("sc-letter__fig", "<p>ご応募ありがとうございます</p><span>Aさま</span><span>一度お会いして、仕事の様子をお話ししたいと思っています。来週のご都合のよい日を、2つほど教えていただけますか。</span><span>面接は30分ほどです。</span>", "架空の旅館の、最初の返事")}</div>
    </section>"""
