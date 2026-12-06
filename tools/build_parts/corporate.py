# -*- coding: utf-8 -*-
# build.py の一部：コーポレート：トップ・会社概要・採用・お問い合わせ・プライバシー・送信完了のページ。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する
# （ほかの部分の関数・定数はそのまま使える。import は不要）。

# ---------------------------------------------------------------- メディア（アキヤド・Noki）の紹介
# ホームページでは、2つのメディアを1つの節に並べる（人の参考 2026-11-28：同じ長い形を2回くり返さない）。
# Noki は tools/okaeri/ が /noki に作る。入り口（状況別のページ）は「|」の位置で折る（lines_html）。
# 入り口は「だれ向けか」の1行だけにする（中身の説明は各ページに任せる。言葉は1節1メッセージ：docs/brand/design-system.md 7章）
NOKI_INTRO = [("/noki/stay.html", "ゆっくり|旅したい方へ"),
              ("/noki/live.html", "日本で|暮らしたい方へ"),
              ("/noki/own.html", "日本で|家を持ちたい方へ")]


def media_col(key):
    """メディア1つぶんの列（画面の見本・名前・ひとこと・状況別の入り口・ボタン）。説明の文は置かない（名前の横の一言で足りる）"""
    if key == "akiyado":
        href, en = "media.html", ""
        logo = f'<a href="{href}" class="tlogo-link" aria-label="アキヤド（空き家と民泊のメディア）">{media_logo("tlogo")}</a>'
        copy = "空き家を売る。活かす。<br>民泊をはじめる。"
        img, name, btn = "media", "アキヤド", "アキヤドを見る"
        rows = [(f"media/guide-{g['key']}.html", MEDIA_INTRO_WHO[g["key"]]) for g in MEDIA_GUIDES]
    else:
        href, en = "/noki", ' hreflang="en"'
        logo = f'<a href="{href}" class="tlogo" hreflang="en" aria-label="Noki（海外の方向けの英語メディア）"><img class="tlogo__mark" src="/noki/assets/favicon.svg" alt="" width="40" height="40"><span class="tlogo__ja" translate="no" lang="en">Noki</span></a><span class="tlogo__sub">海外の方向けの英語メディア</span>'
        copy = "日本を旅する。暮らす。<br>家を持つ。"
        img, name, btn = "noki", "Noki", "Noki を見る（英語）"
        rows = NOKI_INTRO
    entries = "".join(
        f'<li><a href="{u}" class="mcol__entry"{en}><span class="mcol__who">{lines_html(w)}</span>{ARROW}</a></li>'
        for u, w in rows)
    return f"""          <div class="mcol reveal">
            <a href="{href}" class="mcol__shots" aria-label="{btn}"{en} tabindex="-1">
              <span class="mcol__pc"><img src="images/{img}-preview-pc.webp?v={asset_version(f"images/{img}-preview-pc.webp")}" alt="{name} のトップページ（パソコン表示）" width="1440" height="900" loading="lazy" decoding="async"></span>
              <span class="mcol__sp"><img src="images/{img}-preview-sp.webp?v={asset_version(f"images/{img}-preview-sp.webp")}" alt="{name} のトップページ（スマホ表示）" width="520" height="1040" loading="lazy" decoding="async"></span>
            </a>
            <h3 class="mcol__name">{logo}</h3>
            <p class="mcol__copy">{copy}</p>
            <ul class="mcol__entries">{entries}</ul>
            <a href="{href}" class="btn btn--ghost mcol__btn"{en}>{btn} {ARROW}</a>
          </div>"""


def media_pair():
    return f"""    <section class="section medias">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Media</span>
          <h2 class="section-title">私たちのメディア</h2>
        </div>
        <div class="medias__grid">
{media_col("akiyado")}
{media_col("noki")}
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------- index
def service_groups_html():
    """事業内容のページの一覧（2026-12-03 作り直し。design-guide 10章）。軸ごとに、写真1枚と届ける価値を左に、
    事業を番号つきの行（目次）で右に並べる。ホームページの「1事業＝大きな写真1枚」とは形を変え、名前と説明を読ませる。
    スマホは写真を端まで出し、その下に行を並べる"""
    names = dict(SERVICES)
    num = 0
    groups_html = []
    for g in GROUPS:
        v = TOP_VALUES[g["key"]]
        rows = []
        for k in g["services"]:
            num += 1
            rows.append(f"""            <li><a href="service-{k}.html" class="sidx__item">
              <span class="sidx__num" aria-hidden="true">{num:02d}</span>
              <div class="sidx__body"><p class="sidx__catch">{e(SERVICE_CATCH[k])}</p><h3 class="sidx__name">{e(names[k])}</h3><p class="sidx__text">{lines_html(SERVICE_INTRO[k][1])}</p></div>
              {ARROW}
            </a></li>""")
        groups_html.append(f"""        <div class="sidx reveal">
          <div class="sidx__head">
            <span class="sidx__ph">{photo(v["photo"], alt="", width=v["w"], height=v["h"], sizes="(max-width: 899px) 100vw, 440px")}</span>
            <p class="sidx__group"><span class="eyebrow">{e(v["en"])}</span>{e(g["name"])}</p>
            <p class="sidx__value">{v["value"]}</p>
          </div>
          <ol class="sidx__list">
{chr(10).join(rows)}
          </ol>
        </div>""")
    return "\n".join(groups_html)


# ホームページの事業紹介：1事業＝大きな写真1枚と名前（人の参考 2026-11-28：NOT A HOTEL の一覧）。写真は Unsplash（docs/photo-credits.md）。
# (写真, 説明, 名前の折ってよい位置「|」。スマホの2列で「協／業」のように語の途中で折らない)
# 事業内容のページ（services.html）は service_groups_html() の形のまま
BIZ_PHOTOS = {
    "operation": ("u-old-house-hall", "庭に面した古い木造の家の縁側", "空き家|再生事業"),
    "management": ("u-room-key", "宿の部屋の鍵を手に持つ", "開業・運営|支援事業"),
    "partnership": ("u-floorplan-drawing", "建物の間取り図を描く手元", "不動産事業者様|との協業"),
    "marketing": ("u-room-shooting", "撮影用の三脚とライトを置いた客室", "WEB集客|支援事業"),
    "recruit": ("u-documents-review", "机の上で書類を一緒に確かめる二人の手元", "WEB採用|支援事業"),
}


def biz_html():
    names = dict(SERVICES)
    num = 0
    out = []
    for g in GROUPS:
        v = TOP_VALUES[g["key"]]
        items = []
        for k in g["services"]:
            num += 1
            ph, alt, brk = BIZ_PHOTOS[k]
            assert brk.replace("|", "") == names[k], k  # 折る位置の目印だけで、名前は変えない
            # スマホは3件の組の先頭だけ全幅、ほかは2列。PC は3列か2列（表示の幅を伝え、スマホで重い元の写真を読ませない）
            sp = "100vw" if len(g["services"]) == 3 and not items else "50vw"
            pc = "400px" if len(g["services"]) == 3 else "600px"
            items.append(f"""            <li><a href="service-{k}.html" class="biz__item">
              <span class="biz__ph">{photo(ph, alt=alt, width=1600, height=1067, sizes=f"(max-width: 899px) {sp}, {pc}")}</span>
              <span class="biz__catch"><span class="biz__num">{num:02d}</span>{e(SERVICE_CATCH[k])}</span>
              <div class="biz__row"><h3 class="biz__name">{lines_html(brk)}</h3>{ARROW}</div>
            </a></li>""")
        out.append(f"""        <div class="biz reveal">
          <div class="biz__head">
            <p class="biz__group"><span>{e(v["en"])}</span>{e(g["name"])}</p>
            <p class="biz__value">{v["value"]}</p>
          </div>
          <ul class="biz__list biz__list--{len(items)}">
{chr(10).join(items)}
          </ul>
        </div>""")
    return "\n".join(out)


def project_feature():
    """運営実績：画面の幅いっぱいの宿の写真に、名前と評価を重ねる（人の参考 2026-11-28：NOT A HOTEL の「1節1写真」）"""
    return f"""    <section class="pj" id="project">
      <div class="pj__photo"><img src="images/photos/node-shimoda.avif" alt="NODE Shimoda のリビング" width="1600" height="1067" loading="lazy" decoding="async"></div>
      <div class="container">
        <div class="pj__card reveal">
          <span class="eyebrow">Project</span>
          <h2 class="section-title">運営実績</h2>
          <a href="https://nodeshimoda.com/" class="pj__link" target="_blank" rel="noopener">
{project_body()}
          </a>
        </div>
      </div>
    </section>"""


# 会社サイトの主要ページ（ヘッダーのメニューと同じ並び・同じ名前）。トップで SiteNavigationElement として伝える
CORP_NAV = [("私たちについて", "about.html"), ("事業内容", "services.html"), ("アキヤド", "media.html"),
            ("採用情報", "careers.html"), ("お問い合わせ", "contact.html")]
CORP_NAV_LD = {"@context": "https://schema.org", "@type": "ItemList", "name": "RIVIA&CO.のメニュー",
               "itemListElement": [{"@type": "SiteNavigationElement", "position": i, "name": n, "url": f"{SITE}/{u}"}
                                   for i, (n, u) in enumerate(CORP_NAV, 1)]}


# 流れる写真の帯（ホームページ。人の参考 2026-11-28：SANU の「ゆっくり横に流れる写真集」。メディアより会社の雰囲気を伝える場所に置く）。宿で過ごす時間・地方の暮らし。
# 写真はすべて Unsplash（docs/photo-credits.md）。キャプションは付けない（公式サイトの写真なので「イメージ」と書かない。人の指摘 2026-11-28）。
# 並びは「縦長1枚」「2枚の重ね」を交互にして、大小のリズムを作る
REEL = [
    [("b-woman-tea-garden", "庭を眺めてお茶を飲む人")],
    [("b-coast-walk-evening", "夕方の磯を歩く人の後ろ姿"), ("b-dusk-talk-kitchen", "夕暮れの食卓で話す二人")],
    [("b-fuji-rapeseed-umbrella", "富士山と菜の花畑")],
    [("b-breakfast-table-forest", "森に面した食卓の朝ごはん"), ("u-gassho-paddy", "田んぼの奥に並ぶ合掌造りの家")],
    [("b-ginkgo-leaves", "秋の黄色いイチョウの葉")],
    [("b-bed-reading-window", "窓辺のベッドで本を読む人"), ("b-red-spider-lily", "暗い森を背にした彼岸花")],
    [("u-lakeside-sakura", "湖沿いの桜並木の道")],
    [("u-thatched-sky", "青空の下の茅葺きの家と田んぼ"), ("b-marshmallow-campfire", "焚き火でマシュマロを焼く手元")],
    [("u-slope-to-sea", "海へ下る坂道の町並み"), ("b-forest-room-tea", "森に面した部屋で、お茶を手にくつろぐ人")],
]


def reel_set(hidden=False):
    """流れる写真の帯の1組（ループのため、同じ組を2つ並べる。2つ目は読み上げない）"""
    cols = []
    for col in REEL:
        imgs = "".join(f'<span class="reel__ph">{photo(n, alt="" if hidden else a, width=800, height=533, sizes="(max-width: 899px) 190px, 340px")}</span>' for n, a in col)
        cols.append(f'<div class="reel__col{" reel__col--tall" if len(col) == 1 else ""}">{imgs}</div>')
    return f'<div class="reel__set"{" aria-hidden=\"true\"" if hidden else ""}>{"".join(cols)}</div>'


# 上下に流れる写真の帯（ホームページの最後の相談の節。2列を逆向きに、ゆっくり流す）。出典は docs/photo-credits.md
# 緑に面した部屋で過ごす人（ブランドの写真 b-）と、森・里を歩く人（Unsplash）を交互に。建物より「そこで過ごす時間」
STREAM = [
    [("b-morning-tea-engawa", "朝、庭を眺めてお茶を飲む人"), ("u-woods-path", "木漏れ日の小道を歩く人"), ("b-forest-window-rest", "森の窓辺の椅子でくつろぐ人"), ("b-woman-tea-sea", "海の見える縁側で、お茶を飲む人")],
    [("u-thatched-field", "田畑の奥に建つ茅葺きの家"), ("b-forest-sofa-tea", "木漏れ日の居間のソファで、お茶を飲む人"), ("b-two-talk-sea-window", "海の見える窓辺で話す二人")],
]


def stream_html():
    """上下に流れる写真の帯。ループのため、各列に同じ組を2つ並べる（2つ目は読み上げない）"""
    cols = []
    for i, col in enumerate(STREAM):
        def one(hidden):
            imgs = "".join(f'<span class="stream__ph">{photo(n, alt="" if hidden else a, width=800, height=1000, sizes="(max-width: 899px) 50vw, 330px")}</span>' for n, a in col)
            return f'<div class="stream__set"{" aria-hidden=\"true\"" if hidden else ""}>{imgs}</div>'
        cols.append(f'<div class="stream__col{" stream__col--rev" if i else ""}"><div class="stream__track">{one(False)}{one(True)}</div></div>')
    return f'        <div class="stream" role="group" aria-label="地方の暮らしと、宿のまわりの写真">{"".join(cols)}</div>'


# 写真の1枚（ホームページの中ほど。人の参考 2026-11-28：SANU の「写真に短い言葉を重ねた大きな1枚」）。
# 言葉は私たちについての「ビジョン」をそのまま短くしたもの（新しい主張を足さない）。写真はブランドの写真（b-。実際の宿ではない）。
# 2026-12-05 第3段：宿の夜の焚き火（社長提供の写真・第3弾）。言葉は左下の闇の上、火は中央に残す（pos）。人の写らない写真
STILL = dict(photo="b-bonfire-forest-night", alt="夜の森の焚き火", pos="50% 72%", en="Vision",
             lines=["暮らすように旅する", "滞在を、全国のまちへ。"])
# ホームページの最後の相談の一言（OPEN_MSG の前半だけ。ボタンが「ご相談はこちらから」なので、呼びかけの文は重ねない）
TOP_CTA_MSG = OPEN_MSG.split("。")[0] + "。"


def still_html():
    """画面の幅いっぱいの写真1枚に、白い2行の言葉だけを重ねる（説明・ボタンは置かない。前後の節との息つぎ）"""
    lines = "".join(f'<span class="ln"><span>{e(x)}</span></span>' for x in STILL["lines"])
    return f"""    <section class="still" aria-label="{e("".join(STILL["lines"]))}">
      {photo(STILL["photo"], cls="still__img", alt=STILL["alt"], width=1448, height=2172, sizes="100vw").replace("<img ", f'<img style="object-position:{STILL["pos"]}" ', 1)}
      <div class="container still__inner reveal">
        <p class="eyebrow still__en">{STILL["en"]}</p>
        <p class="still__copy">{lines}</p>
      </div>
    </section>"""


def careers_entry():
    """採用の入り口（ページの最後、お知らせの右）。写真1枚と1行の呼びかけ。写真はブランドの写真（b-）"""
    return f"""        <a href="careers.html" class="careers reveal" data-delay="1">
          <span class="careers__ph">{photo("b-forest-living-friends", alt="森に面した居間で語り合う人たち", width=1536, height=1024, sizes="(max-width: 899px) 100vw, 560px")}</span>
          <span class="eyebrow careers__en">Careers</span>
          <span class="careers__row"><span class="careers__title">仲間を募集中です。</span>{ARROW}</span>
          <span class="careers__note">年齢・経験は問いません</span>
        </a>"""


def cycle_html(indent="          "):
    """地域の経済循環の図（空き家を宿に → 旅行者が訪れる → まちで食べて買う → また訪れる）。ホームページと私たちについてで共通"""
    arrows = "".join(
        f'<path d="M1.5 0-1.2-1.3v2.6z" transform="translate({50 + 36 * math.cos(math.radians(d)):.2f} {50 + 36 * math.sin(math.radians(d)):.2f}) rotate({d + 90})"/>'
        for d in (-45, 45, 135, 225))
    nodes = "\n".join(
        f"""{indent}    <li class="cycle__node cycle__node--{i}"><span class="cycle__en">{i:02d} {e(en)}</span><span class="cycle__t"><span>{e(a)}</span><span>{e(b)}</span></span></li>"""
        for i, (en, a, b) in enumerate(TOP_CYCLE, 1))
    return f"""{indent}<div class="cycle reveal" data-delay="1" role="img" aria-label="空き家を宿に再生し、旅行者がまちを訪れ、まちで食べて買い、ファンになって再び訪れる。その収益で次の空き家を再生する、地域の経済循環">
{indent}  <svg class="cycle__ring" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="36"/>{arrows}</svg>
{indent}  <span class="cycle__orbit" aria-hidden="true"><i></i></span>
{indent}  <p class="cycle__center" aria-hidden="true"><span class="cycle__center-en">Local cycle</span><span>地域に、</span><span>循環をつくる</span></p>
{indent}  <ol class="cycle__nodes" aria-hidden="true">
{nodes}
{indent}  </ol>
{indent}  <p class="cycle__loop" aria-hidden="true">次の空き家へ</p>
{indent}</div>"""


def index_page():
    vsteps = "\n".join(
        f"""          <li class="vision__step reveal" data-delay="{i - 1}">
            <span class="vision__num">{i:02d}</span>
            <span class="vision__en">{e(en)}</span>
            <h3 class="vision__title">{e(t)}</h3>
            <p class="vision__text">{e(d)}</p>
          </li>"""
        for i, (t, en, d) in enumerate(VISION["steps"], 1)
    )
    vout = "".join(f'<li><span>{e(a)}</span>{e(b)}</li>' for a, b in VISION["outcomes"])
    # TOPはAboutと内容を重ねず、コンセプトと「地域の経済循環」の図だけを見せる
    vision = f"""    <section class="section vision" id="vision">
      <div class="container">
        <div class="vision__grid">
          <div class="vision__body">
            <div class="reveal">
              <span class="eyebrow">Concept</span>
              <h2 class="vision__copy">{e(TOP_CONCEPT["copy"]).replace("、", "、<br>", 1)}</h2>
            </div>
            <p class="vision__lead reveal" data-delay="1">{lines_html(TOP_CONCEPT["lead"])}</p>
          </div>
{cycle_html()}
          <p class="vision__more reveal" data-delay="2"><a href="about.html">ミッション・ビジョン・バリューを見る {ARROW}</a></p>
        </div>
      </div>
    </section>"""
    reasons = "\n".join(
        f"""          <li class="why reveal" data-delay="{(i - 1) % 2}">
            <p class="why__head"><span class="why__num">{i:02d}</span><span class="why__en">{en}</span></p>
            <h3 class="why__title">{e(t)}</h3>
            <ul class="why__tags">{"".join(f"<li>{e(x)}</li>" for x in tags)}</ul>
          </li>"""
        for i, (en, t, tags) in enumerate(REASONS, 1)
    )
    # 表紙の写真：四季を1枚ずつめくる。PC とスマホで別の写真（または切り取り）を出し分ける（<picture>）。
    # 1枚目だけ最初に読み、2枚目以降はページを読み終えてから js/main.js が読む（data-src・data-srcset）
    def slide(i, en, ja, pc, pos, sp, box):
        pc_url, pw, ph = webp_cover(pc, 1920)
        sp_url, _, _ = webp_cover(sp, 1080, box=box, tag="sp" if box else "")
        a = "src" if i == 0 else "data-src"
        b = "srcset" if i == 0 else "data-srcset"
        return (f'        <picture><source media="(max-width: 899px)" {b}="{sp_url}">'
                f'<img class="hero__bg{" is-active is-first" if i == 0 else ""}" {a}="{pc_url}" alt="" width="{pw}" height="{ph}" style="--pos:{pos}" data-season="{en}" data-season-ja="{ja}"'
                + (' fetchpriority="high"' if i == 0 else '') + ' decoding="async"></picture>')
    slides = "\n".join(slide(i, *s_) for i, s_ in enumerate(HERO_SLIDES))
    first_en, first_ja = HERO_SLIDES[0][0], HERO_SLIDES[0][1]
    entry_items = [("operation", "空き家を活かしたい・売りたい", "個人のお客様"), ("management", "民泊を始めたい・任せたい", "個人・法人のお客様"),
                   ("partnership", "物件を民泊用に売りたい", "不動産会社様"), ("marketing", "集客・採用を伸ばしたい", "宿・地方の企業様")]
    entries = "".join(f'<li><a href="service-{k}.html" class="entry__item"><span class="entry__who">{e(w)}</span><span class="entry__what">{e(t)}</span>{ARROW}</a></li>' for k, t, w in entry_items)
    body = f"""    <section class="hero hero--photo hero--x">
      <div class="hero__slides" aria-hidden="true">
{slides}
      </div>
      <div class="container hero__inner">
        <h1 class="hero__title hero__title--x reveal"><span class="ln"><span>地域に眠る価値を、</span></span><span class="ln"><span>日本の<em>活力</em>に。</span></span></h1>
        <p class="hero__sub reveal" data-delay="2">空き家・遊休不動産を宿に再生し、<br class="sp-only">開業から運営・集客までを担います。</p>
        <div class="hero__actions reveal" data-delay="3">
          <a href="#service" class="btn">事業紹介を見る {ARROW}</a>
          <a href="about.html" class="btn btn--ghost btn--on-photo">私たちについて</a>
        </div>
      </div>
      <div class="container hero__foot" aria-hidden="true">
        <div class="hero__count"><span class="hero__count-n">01</span><i><b></b></i><span>{len(HERO_SLIDES):02d}</span></div>
        <p class="hero__season"><span class="hero__season-en">{first_en}</span><span class="hero__season-ja">{first_ja}</span></p>
      </div>
    </section>

    <nav class="entry" aria-label="ご相談の内容から選ぶ">
      <div class="container entry__inner">
        <p class="entry__label">ご相談の内容から選ぶ</p>
        <ul class="entry__list">{entries}</ul>
        <p class="entry__check"><span>どれが合うか迷ったら <a href="{CHECK_URL}" data-cta="check-top">空き家で民泊できる？1分診断（6問・約1分）{ARROW}</a></span><span>不動産会社様は <a href="{TOOL_URL["property"]}" data-cta="check-top-partner">その物件、宿に向く？物件診断{ARROW}</a></span></p>
      </div>
    </nav>

{vision}

    <section class="reel" aria-label="空き家の宿と、地方の暮らしの写真">
      <div class="reel__view" tabindex="0">
        <div class="reel__track">{reel_set()}{reel_set(hidden=True)}</div>
      </div>
    </section>

    <section class="section biz-sec" id="service">
      <div class="container">
        <div class="section-head section-head--split reveal">
          <div>
            <span class="eyebrow">Service</span>
            <h2 class="section-title">事業紹介</h2>
          </div>
          <a href="services.html" class="more-link">事業内容の一覧を見る {ARROW}</a>
        </div>
{biz_html()}
      </div>
    </section>

{still_html()}

    <section class="section section--soft reasons-sec">
      <div class="container">
        <div class="why-grid">
          <div class="why-intro reveal">
            <span class="eyebrow">Why RIVIA</span>
            <h2 class="section-title">RIVIAが<br>選ばれる理由</h2>
            <p class="section-lead">{e(REASONS_LEAD)}</p>
            <a href="about.html#founders" class="why-founders">
              <span class="why-founders__faces"><img src="images/founder-ishihara.jpg" alt="" width="96" height="96" loading="lazy" decoding="async"><img src="images/founder-katai.jpg" alt="" width="96" height="96" loading="lazy" decoding="async"></span>
              <span class="why-founders__txt"><b>創業者 石原・片井</b><span>経歴を見る</span></span>
            </a>
          </div>
          <ol class="why-list">
{reasons}
          </ol>
        </div>
      </div>
    </section>

{project_feature()}

{media_pair()}

{cta(text=TOP_CTA_MSG, stream=stream_html())}

    <section class="section info">
      <div class="container info__grid">
        <div class="info__news reveal">
          <h2 class="info__title"><span class="eyebrow">News &amp; Topics</span>お知らせ</h2>
          <ul class="news__list">
            <li class="news__item">
              <time class="news__date" datetime="2026-09-01">2026.09.01</time>
              <span class="tag">News</span>
              <p class="news__title">合同会社RIVIA&amp;CO.を設立いたしました。</p>
            </li>
          </ul>
        </div>
{careers_entry()}
      </div>
    </section>"""
    org_ld = org_entity()
    page("index.html", "", "地域に眠る価値を、日本の活力に。空き家の再生や民泊の開業・運営から、集客・採用、まちづくりまでを担う合同会社RIVIA&CO.のコーポレートサイトです。", body, jsonld=[org_ld, {"@context": "https://schema.org", "@type": "WebSite", "@id": WEBSITE_ID, "name": "RIVIA&CO.", "alternateName": ["合同会社RIVIA&CO.", "リビアアンドコー"], "url": f"{SITE}/", "inLanguage": "ja", "publisher": {"@id": ORG_ID}}, CORP_NAV_LD])


# ---------------------------------------------------------------- about
# 地図の検索語（本店所在地）
from urllib.parse import quote as _quote
MAP_Q = _quote("東京都足立区青井6-8-8")


def company_profile():
    """会社概要（コーポレートの私たちについてと、アキヤドの運営会社ページで共通）"""
    return [
        ("商号", "合同会社RIVIA&amp;CO. (RIVIA&amp;CO. LLC)"),
        ("設立", "2026年9月1日"),
        ("資本金", "1,000,000円"),
        ("代表社員", "片井 進太 ／ 石原 佑真"),
        ("本店所在地", "〒121-0012<br>東京都足立区青井六丁目8番8号 Grand Maison青井201"),
        ("事業内容", "".join(
            f'<span class="profile__group">{e(g["name"])}</span>' + "<br>".join("・" + e(dict(SERVICES)[k]) for k in g["services"])
            for g in GROUPS)),
    ]


# 創業者（about.html の Founders と、構造化データの Person で共通。事実はここに書いてある内容だけ）
# profiles: 本人が公開しているプロフィール（構造化データの sameAs と、記事の監修者欄のリンク。人の了承 2026-11-07）
FOUNDERS = [
    dict(key="ishihara", name="石原 佑真", en="Yuma Ishihara", role="代表社員 ／ 共同創業者", origin="大阪府出身", photo="founder-ishihara.jpg", photo_type="photo",
         bio="新卒でリクルートに入り、新規事業開発室でゼロイチの立ち上げを経験。その後、HR Techとサイバーセキュリティのベンチャーで新規事業と組織の拡大を牽引。RIVIA&CO.を共同創業。",
         career=[("株式会社リクルート", "新規事業開発室にて、ゼロイチの事業立ち上げを経験"),
                 ("HR Techベンチャー", "新規事業の創出と組織拡大を牽引"),
                 ("サイバーセキュリティベンチャー", "新規事業の創出と組織拡大を牽引"),
                 ("合同会社RIVIA&CO.", "共同創業")],
         strengths=["新規事業開発", "事業グロース", "組織拡大", "テクノロジー領域の知見"],
         profiles=[("YOUTRUST", "https://youtrust.jp/users/yumayade__2210"), ("LinkedIn", "https://www.linkedin.com/in/%E4%BD%91%E7%9C%9F-%E7%9F%B3%E5%8E%9F-7a4bb929b"),
                   ("Wantedly", "https://www.wantedly.com/id/tasuku_ishihara_g")]),
    dict(key="katai", name="片井 進太", en="Shinta Katai", role="代表社員 ／ 共同創業者", origin="静岡県出身", photo="founder-katai.jpg", photo_type="illust",
         bio="新卒で静岡県庁に入庁し、行政の立場で地域課題に向き合う。その後、大手メーカー、リクルート、HR Techベンチャーを経て、位置情報データベンチャーに参画。複数企業の経営に携わりつつ、RIVIA&CO.を共同創業。",
         career=[("静岡県庁", "行政の視点から地域課題に向き合う"),
                 ("大手メーカー", ""),
                 ("株式会社リクルート", ""),
                 ("HR Techベンチャー", ""),
                 ("位置情報データベンチャー", "位置情報データを活用した事業に参画"),
                 ("合同会社RIVIA&CO.", "共同創業。現在、複数企業の経営にも携わる")],
         strengths=["官民両方の視点", "多角的な業界知見", "データ分析", "企業経営"],
         profiles=[("note", "https://note.com/calm_quokka8545")]),
]


# 構造化データの @id（Organization・Person は about.html で定義し、ほかのページからは @id で参照する）
ORG_ID = f"{SITE}/about.html#organization"
# サイト名の宣言（WebSite）はトップだけに置き、ほかのページは @id で参照する（同じドメインに名前の違う WebSite を置かない）
WEBSITE_ID = f"{SITE}/#website"


def person_id(key):
    return f"{SITE}/about.html#{key}"


def org_ref():
    """ほかのページから会社を参照するときの Organization（@id ＋ 名前・ロゴ。Article の publisher にも使う）"""
    return {"@type": "Organization", "@id": ORG_ID, "name": "合同会社RIVIA&CO.", "url": f"{SITE}/",
            "logo": {"@type": "ImageObject", "url": f"{SITE}/images/logo/logo.png"}}


def founder_person(f):
    """創業者の Person（about.html で定義する本体）。sameAs は本人の公開プロフィール（AI・検索に同じ人物だと伝える）"""
    return {
        "@type": "Person",
        "@id": person_id(f["key"]),
        "name": f["name"],
        "alternateName": f["en"],
        "jobTitle": ["代表社員", "共同創業者"],
        "description": f["bio"],
        "knowsAbout": f["strengths"],
        "worksFor": {"@id": ORG_ID},
        "image": f"{SITE}/images/{f['photo']}",
        "url": f"{SITE}/about.html#founders",
        "sameAs": [u for _, u in f.get("profiles", [])],
    }


def org_entity(full_founders=False):
    """会社の Organization 本体。about.html では創業者の Person を中に入れ、トップでは @id で参照する"""
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": ORG_ID,
        "name": "合同会社RIVIA&CO.",
        "alternateName": "RIVIA&CO. LLC",
        "url": f"{SITE}/",
        "logo": f"{SITE}/images/logo/logo.png",
        "foundingDate": "2026-09-01",
        "founder": [founder_person(f) if full_founders else {"@type": "Person", "@id": person_id(f["key"]), "name": f["name"]}
                    for f in FOUNDERS],
        "address": {
            "@type": "PostalAddress",
            "postalCode": "121-0012",
            "addressRegion": "東京都",
            "addressLocality": "足立区",
            "streetAddress": "青井六丁目8番8号 Grand Maison青井201",
            "addressCountry": "JP",
        },
    }


def about_page():
    founders = FOUNDERS
    fhtml = "\n".join(
        f"""          <article class="founder reveal" data-delay="{i}">
            <div class="founder__head">
              <figure class="founder__photo founder__photo--{f["photo_type"]}"><img src="images/{f["photo"]}" alt="{e(f["name"])}の写真" width="600" height="600" loading="lazy" decoding="async"></figure>
              <div>
                <p class="founder__role">{e(f["role"])}</p>
                <h3 class="founder__name">{e(f["name"])}</h3>
                <p class="founder__en">{e(f["en"])}<span class="founder__origin">{e(f["origin"])}</span></p>
              </div>
            </div>
            <p class="founder__bio">{e(f["bio"])}</p>
            <details class="founder__block spfold" open><summary>経歴を見る</summary>
              <span class="founder__label">経歴</span>
              <ol class="founder__career">
{chr(10).join(f'                <li><strong>{e(c)}</strong>{("<span>" + e(d) + "</span>") if d else ""}</li>' for c, d in f["career"])}
              </ol>
            </details>
            <div class="founder__block">
              <span class="founder__label">強み</span>
              <ul class="founder__tags">{"".join(f"<li>{e(t)}</li>" for t in f["strengths"])}</ul>
            </div>
{sns_html(f)}          </article>"""
        for i, f in enumerate(founders)
    )
    profile = company_profile()
    phtml = "\n".join(f'          <div class="profile__row"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in profile)
    prose = "\n".join(
        '          <div class="about-para reveal">' + "".join(f'<p class="about-line" style="--i:{j}">{e(l)}</p>' for j, l in enumerate(para)) + "</div>"
        for para in MISSION_PROSE)
    pillars = "\n".join(
        f"""          <li class="reveal" data-delay="{i - 1}"><span class="about-pillar__num">{i:02d}</span><span class="about-pillar__en">{e(en)}</span><h3>{e(t)}</h3><p class="about-pillar__text">{e(d)}</p></li>"""
        for i, (t, en, d) in enumerate(VISION["steps"], 1))
    values = "\n".join(
        f"""          <li class="reveal" data-delay="{(i - 1) % 2}"><span class="about-value__num">{i:02d}</span><div><h3>{e(t)}</h3><p class="about-value__text">{e(d)}</p></div></li>"""
        for i, (t, d) in enumerate(VALUES, 1))
    import japan_map
    # ミッション・ビジョン・バリューは中央揃えの大きな英字＋見出しの形（人の指摘 2026-12-05：作り直す前の方が見やすかった）。ビジョンは濃い緑の地
    body = f"""    <section class="page-hero page-hero--map">
      <div class="container about-hero">
        <div class="about-hero__text">
          <p class="eyebrow page-hero__en reveal">About Us</p>
          <h1 class="page-hero__ja reveal" data-delay="1">私たちについて</h1>
          <p class="about-hero__lead reveal" data-delay="2">東京と静岡を拠点に、<br>全国のまちづくり・地方創生へ。</p>
        </div>
        <div class="jmap reveal" data-delay="1">
          <img class="jmap__dots" src="images/about/japan-dots.svg" alt="" width="{japan_map.W}" height="{japan_map.H}" fetchpriority="high" decoding="async">
          {japan_map.overlay_svg()}
        </div>
      </div>
    </section>

    <section class="section about-sec">
      <div class="container container--narrow">
        <p class="about-big reveal" aria-hidden="true">Mission</p>
        <h2 class="about-copy reveal">{e(MISSION["copy"]).replace("、", "、<br>", 1).replace("日本の活力", "日本の<em>活力</em>", 1)}</h2>
        <div class="about-prose">
{prose}
        </div>
        <div class="about-cycle">
{cycle_html("          ")}
        </div>
      </div>
    </section>

    <section class="section about-sec about-sec--dark">
      <div class="container">
        <p class="about-big reveal" aria-hidden="true">Vision</p>
        <h2 class="about-copy reveal">{e(VISION["copy"]).replace("滞在を、", "滞在を、<br>", 1).replace("全国のまち", "<em>全国のまち</em>", 1)}</h2>
        <p class="about-note reveal">{e(VISION["lead"])}</p>
        <ol class="about-pillars reveal">
{pillars}
        </ol>
        <ul class="vision__outcomes about-outcomes reveal">{"".join(f'<li><span>{e(x)}</span>{e(y)}</li>' for x, y in VISION["outcomes"])}</ul>
      </div>
    </section>

    <section class="section about-sec">
      <div class="container">
        <p class="about-big reveal" aria-hidden="true">Values</p>
        <h2 class="about-copy reveal">私たちが大切にすること</h2>
        <ul class="about-values">
{values}
        </ul>
      </div>
    </section>

    <section class="section section--soft" id="founders">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Founders</span>
          <h2 class="section-title">創業者</h2>
        </div>
        <div class="founders">
{fhtml}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Company Profile</span>
          <h2 class="section-title">会社概要</h2>
        </div>
        <div class="company">
          <dl class="profile reveal">
{phtml}
          </dl>
          <div class="company__map reveal" data-delay="1">
            <p class="company__map-label">本店所在地</p>
            <div class="map">
              <iframe src="https://www.google.com/maps?q={MAP_Q}&amp;output=embed" title="合同会社RIVIA&amp;CO. 本店所在地の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
            </div>
            <a href="https://www.google.com/maps/search/?api=1&amp;query={MAP_Q}" class="company__map-link" target="_blank" rel="noopener">Googleマップで開く {ARROW}</a>
          </div>
        </div>
      </div>
    </section>

{cta()}"""
    ld = [org_entity(full_founders=True),
          {"@context": "https://schema.org", "@type": "AboutPage", "name": "私たちについて・会社概要", "url": f"{SITE}/about.html",
           "about": {"@id": ORG_ID}, "mainEntity": {"@id": ORG_ID}}]
    page("about.html", "私たちについて・会社概要", "合同会社RIVIA&CO.のミッション・ビジョン・バリュー、創業者紹介、会社概要です。空き家の再生と宿の運営を担う会社の考え方を紹介します。", body, current="about", jsonld=ld)


# ---------------------------------------------------------------- forms
UPLOAD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v4h16v-4"/></svg>'


def file_box(name, title, hint, accept, attrs="", cls="", indent="            "):
    """ファイルの添付欄（点線の枠。選んだファイル名は js/main.js が file__name に出す）。全フォームで共通"""
    i = indent
    return f"""{i}<label class="file{(" " + cls) if cls else ""}">
{i}  <input type="file" name="{name}" accept="{accept}"{(" " + attrs) if attrs else ""}>
{i}  {UPLOAD}
{i}  <span class="file__title">{title}</span>
{i}  <span class="file__name" data-default="{hint}">{hint}</span>
{i}</label>"""


# メールマガジンの受け取りの同意（任意・初期状態はチェックなし＝特定電子メール法のオプトイン）。
# 値は tools/forms/Code.gs がスプレッドシートの「メルマガ」列に記録する（配信そのものは今後、配信サービスにつなぐ）
NEWSLETTER_LABEL = "RIVIA&amp;CO.からのお知らせ（空き家活用・民泊のメールマガジン）を受け取る"
NEWSLETTER_NOTE = "いつでも配信停止できます。"


def consent(id_, newsletter=False):
    news = f"""
            <div class="form__optin">
              <label class="check" for="{id_}-news">
                <input type="checkbox" id="{id_}-news" name="newsletter" value="希望する">
                <span>{NEWSLETTER_LABEL} <span class="opt">任意</span></span>
              </label>
              <p class="form__optin-note">{NEWSLETTER_NOTE}</p>
            </div>""" if newsletter else ""
    return f"""          <div class="form__consent">
            <label class="check" for="{id_}">
              <input type="checkbox" id="{id_}" name="privacy_agree" value="同意する" required>
              <span><a href="privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>に同意する <span class="req">必須</span></span>
            </label>{news}
          </div>"""


def careers_page():
    def career_file(name, title):
        return file_box(name, title, "クリックまたはドラッグ&amp;ドロップでファイルを選択", ".pdf,.doc,.docx,.xls,.xlsx,.jpg,.jpeg,.png", attrs="required")

    # PC は左に見出し（追いかける）、右にフォーム。スマホは見出しの下にフォーム（お問い合わせと同じ形。design-guide 10章）
    body = f"""    <section class="cpage">
      <div class="container cpage__grid">
        <div class="cpage__head">
          <p class="eyebrow page-hero__en reveal">Careers</p>
          <h1 class="page-hero__ja reveal" data-delay="1">採用情報</h1>
          <p class="page-hero__lead reveal" data-delay="2">一緒に働く仲間を募集しています。<br>年齢・経験は問いません。お気軽にご連絡ください。</p>
        </div>
        <div class="cpage__body">
          <h2 class="cpage__title reveal"><span class="eyebrow">Entry</span>エントリーフォーム</h2>
        <form class="form form--steps reveal" action="https://script.google.com/macros/s/AKfycbx-SeTX9iRu6f45DUkCBj28vYeyQZnXH-958CJ6XYU0y7Ie1Pn1hDV1ahcyxWaBX3Uc/exec" method="POST" enctype="multipart/form-data" data-thanks="thanks.html?form=careers">
          <input type="text" name="_hp" class="hp-field" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore aria-hidden="true">
          <input type="hidden" name="_subject" value="【RIVIA&amp;CO.】採用エントリー">
          <div class="form__field">
            <label for="c-name">お名前 <span class="req">必須</span></label>
            <input type="text" id="c-name" name="name" placeholder="名字 名前" autocomplete="name" required>
          </div>
          <div class="form__field">
            <label for="c-email">Email <span class="req">必須</span></label>
            <input type="email" id="c-email" name="email" placeholder="Email@address" autocomplete="email" required>
          </div>
          <div class="form__field">
            <label for="c-detail">詳細 <span class="req">必須</span></label>
            <textarea id="c-detail" name="detail" placeholder="志望動機や希望年収、思っていることを教えてください。" required></textarea>
          </div>
          <fieldset class="form__field form__fieldset">
            <legend class="form__legend">添付ファイル <span class="req">必須</span></legend>
            <p class="form__notes form__notes--above">職務経歴書・履歴書を添付してください。</p>
            <div class="files">
{career_file("resume", "職務経歴書")}
{career_file("cv", "履歴書")}
            </div>
          </fieldset>
{consent("c-agree")}
          <div class="form__submit"><button type="submit" class="btn btn--lg">送信する {ARROW}</button></div>
        </form>
        </div>
      </div>
    </section>"""
    page("careers.html", "採用情報", "合同会社RIVIA&CO.の採用情報です。年齢・経験は問いません。空き家の再生や宿の運営に、一緒に関わる仲間を募集しています。", body, current="careers")


def contact_page():
    # 「サービス資料の請求」の値は tools/forms/Code.gs の DOC_REQUEST_VALUES（資料の自動添付の判定）と一致させる
    short = {"operation": "空き家再生", "management": "開業・運営支援", "partnership": "不動産協業",
             "marketing": "WEB集客", "recruit": "WEB採用"}
    # ご相談カテゴリ：まずお客様の立場（個人／法人）を選び、その立場の「〜したい」から選ぶ（ナビと同じ NAV_INTENTS）
    names = dict(SERVICES)
    who_keys = ["personal", "corporate"]
    tabs = "".join(
        f'<button type="button" class="catpick__tab" role="tab" data-who="{who_keys[i]}" aria-selected="{"true" if i == 0 else "false"}">'
        f'<span class="catpick__tab-en">{"Personal" if i == 0 else "Business"}</span>{e(aud)}</button>'
        for i, (aud, _its) in enumerate(NAV_INTENTS))
    # 物件をどうするか決まっていない相談がいちばん多いので、どちらの立場にも先頭に置く（値は「物件の相談」）
    property_card = {"personal": ("持っている物件について相談したい", "売る・貸す・宿にする、どれが良いかから一緒に考えます"),
                     "corporate": ("保有物件について相談したい", "活かし方・売り方・運営の任せ方から一緒に考えます")}
    def card(value, key, intent, sub, extra=""):
        return (f'<label class="catpick__card{extra}"><input type="radio" name="category" value="{value}" data-key="{key}">'
                f'<span class="catpick__body"><span class="catpick__intent">{e(intent)}</span><span class="catpick__svc">{e(sub)}</span></span>'
                f'<span class="catpick__check" aria-hidden="true"></span></label>')
    panels = "\n".join(
        f'            <div class="catpick__panel" role="tabpanel" data-who="{who_keys[i]}" aria-label="{e(aud)}">'
        + card("物件の相談", "property", *property_card[who_keys[i]], extra=" catpick__card--wide")
        + "".join(card(short[k], k, t, names[k]) for k, t in its)
        + "</div>"
        for i, (aud, its) in enumerate(NAV_INTENTS))
    more = (card("サービス資料の請求", "document", "まずは資料がほしい", "サービス資料をメールでお送りします", extra=" catpick__card--sub")
            + card("その他", "other", "その他のご相談", "取材・ご提案・そのほかのお問い合わせ", extra=" catpick__card--sub"))
    catpick = f"""          <fieldset class="form__field form__fieldset catpick">
            <legend class="form__legend">ご相談カテゴリ <span class="opt">任意</span></legend>
            <p class="form__notes form__notes--above">あてはまるものを選ぶと、お問い合わせ内容に書き出しが入ります。</p>
            <div class="catpick__tabs" role="tablist" aria-label="お客様の立場">{tabs}</div>
{panels}
            <p class="catpick__more-label">ほかのご用件</p>
            <div class="catpick__more">{more}</div>
          </fieldset>"""
    # PC は左に見出しと安心材料（追いかける）、右にフォーム。最初の画面からフォームが見える形（design-guide 10章）
    body = f"""    <section class="cpage">
      <div class="container cpage__grid">
        <div class="cpage__head">
          <p class="eyebrow page-hero__en reveal">Contact</p>
          <h1 class="page-hero__ja reveal" data-delay="1">お問い合わせ</h1>
          <p class="page-hero__lead reveal" data-delay="2">観光地でなくても、収益物件になり得ます。<br>お気軽にお問い合わせください。</p>
          <ul class="assure reveal" data-delay="2">
            <li>ご相談・お見積りは無料</li>
            <li>無理な営業は一切なし</li>
            <li>2営業日以内にご連絡</li>
          </ul>
          <p class="page-hero__area reveal" data-delay="3"><span>対応エリア</span>全国からご相談可（運営を伴うものは、現地の体制を確かめてからお受けします）</p>
        </div>
        <div class="cpage__body">
        <form class="form form--steps reveal" action="https://script.google.com/macros/s/AKfycbx-SeTX9iRu6f45DUkCBj28vYeyQZnXH-958CJ6XYU0y7Ie1Pn1hDV1ahcyxWaBX3Uc/exec" method="POST" enctype="multipart/form-data" data-thanks="thanks.html?form=contact">
          <input type="text" name="_hp" class="hp-field" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore aria-hidden="true">
          <input type="hidden" name="_subject" value="【RIVIA&amp;CO.】Webサイトからのお問い合わせ">
          <input type="hidden" name="流入元" id="from-field" value="">
          <div class="form__step">
            <p class="form__step-head"><span>01</span>ご相談の内容</p>
{catpick}
          </div>
          <div class="form__step">
            <p class="form__step-head"><span>02</span>ご連絡先</p>
            <div class="form__grid">
          <div class="form__field">
            <label for="name">お名前 <span class="req">必須</span></label>
            <input type="text" id="name" name="name" placeholder="山田 太郎" autocomplete="name" required>
          </div>
          <div class="form__field">
            <label for="company">会社名・施設名 <span class="opt">任意</span></label>
            <input type="text" id="company" name="company" placeholder="個人の方は空欄で構いません" autocomplete="organization">
          </div>
          <div class="form__field">
            <label for="tel">電話番号 <span class="opt">任意</span></label>
            <input type="tel" id="tel" name="tel" placeholder="090-1234-5678" autocomplete="tel" inputmode="tel" pattern="[0-9０-９+\\-－ー\\(\\)（） ]{{10,}}" title="電話番号を数字で入力してください（例：090-1234-5678）">
            <p class="form__help">お電話でのご連絡をご希望の場合は、ご記入ください。</p>
          </div>
          <div class="form__field">
            <label for="email">メールアドレス <span class="req">必須</span></label>
            <input type="email" id="email" name="email" placeholder="your@email.com" autocomplete="email" required>
          </div>
            </div>
          </div>
          <div class="form__step">
            <p class="form__step-head"><span>03</span>くわしく教えてください</p>
          <div class="form__field">
            <label for="message">お問い合わせ内容 <span class="req">必須</span></label>
            <textarea id="message" name="message" placeholder="ご相談内容をご記入ください。まだ考えがまとまっていない段階でも構いません。" required></textarea>
          </div>
          <fieldset class="form__field form__fieldset">
            <legend class="form__legend">添付ファイル <span class="opt">任意</span></legend>
            <p class="form__notes form__notes--above">物件の資料・写真・図面などがあれば添付してください。PDF・画像・Word・Excelなど、合計10MBまでを目安にお送りください。</p>
{file_box("attachment", "ファイルを添付する", "クリックまたはドラッグ&amp;ドロップでファイルを選択（複数可）", ".pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.jpg,.jpeg,.png,.heic", attrs="multiple")}
          </fieldset>
          </div>
{consent("agree", newsletter=True)}
          <div class="form__notes">
            <p>※無理な営業や電話勧誘は一切いたしません。</p>
            <p>※ご入力いただいた情報は厳重に管理し、お問い合わせ対応以外には使用いたしません。</p>
          </div>
          <div class="form__submit"><button type="submit" class="btn btn--lg">送信する {ARROW}</button></div>
        </form>
{memo_script("message")}
        </div>
      </div>
    </section>

{flow_section(soft=False)}"""
    page("contact.html", "お問い合わせ", "合同会社RIVIA&CO.へのお問い合わせはこちらから。ご相談は無料です。2営業日以内に担当者よりご連絡いたします。", body, current="contact")


# ---------------------------------------------------------------- privacy
PRIVACY = [
    ("個人情報の取得", "当社は、お問い合わせフォームおよび採用エントリーフォームを通じて、氏名、会社名・施設名、電話番号、メールアドレス、お問い合わせ内容、職務経歴書・履歴書その他ご本人が入力・送付された情報を、適正な手段により取得します。"),
    ("利用目的", "取得した個人情報は、次の目的の範囲内で利用します。<br>（1）お問い合わせ・ご相談への回答およびご連絡<br>（2）当社サービスのご提案、お見積り、契約の締結・履行<br>（3）採用選考および採用に関するご連絡<br>（4）上記に付随する業務"),
    ("第三者提供", "当社は、法令に基づく場合を除き、ご本人の同意を得ることなく個人情報を第三者に提供しません。"),
    ("業務の委託", "当社は、利用目的の達成に必要な範囲で、フォーム送信サービス等の外部事業者に個人情報の取扱いを委託することがあります。この場合、委託先に対して必要かつ適切な監督を行います。"),
    ("アクセス解析ツールについて", "当社ウェブサイトでは、利用状況の把握とサイト改善のため、Google LLC が提供するアクセス解析ツール「Google アナリティクス」を利用しています。Google アナリティクスは Cookie を使用して、個人を特定しない形でトラフィックデータを収集します。この機能は、ブラウザの設定で Cookie を無効にすることで拒否できます。詳しくは <a href=\"https://marketingplatform.google.com/about/analytics/terms/jp/\" target=\"_blank\" rel=\"noopener\">Google アナリティクス利用規約</a> および <a href=\"https://policies.google.com/technologies/partner-sites?hl=ja\" target=\"_blank\" rel=\"noopener\">Google のポリシーと規約</a> をご覧ください。"),
    ("安全管理措置", "当社は、個人情報の漏えい、滅失またはき損の防止その他の安全管理のために、必要かつ適切な措置を講じます。"),
    ("開示・訂正・利用停止等", "ご本人から個人情報の開示、訂正、追加、削除、利用停止等のご請求があった場合は、ご本人であることを確認のうえ、法令に従い遅滞なく対応します。"),
    ("お問い合わせ窓口", "個人情報の取扱いに関するお問い合わせは、<a href=\"contact.html\">お問い合わせフォーム</a>よりご連絡ください。<br>合同会社RIVIA&amp;CO.<br>〒121-0012 東京都足立区青井六丁目8番8号 Grand Maison青井201"),
    ("改定", "当社は、必要に応じて本ポリシーを改定することがあります。改定後の内容は、本ページに掲載した時点から効力を生じるものとします。"),
]


def privacy_page():
    items = "\n".join(
        f"""          <section class="policy__item">
            <h2>{i}. {e(t)}</h2>
            <p>{b}</p>
          </section>"""
        for i, (t, b) in enumerate(PRIVACY, 1)
    )
    body = f"""{page_head("Privacy Policy", "プライバシーポリシー")}

    <section class="section">
      <div class="container container--narrow">
        <!-- 本ポリシーは一般的なひな形です。公開前に内容をご確認ください。 -->
        <p class="policy__intro">合同会社RIVIA&amp;CO.（以下「当社」）は、お客様の個人情報を適切に取り扱うことが社会的責務であると考え、個人情報の保護に関する法律その他の関係法令を遵守し、以下のとおり個人情報を取り扱います。</p>
        <div class="policy">
{items}
        </div>
        <p class="policy__date">制定日：2026年9月1日</p>
      </div>
    </section>"""
    page("privacy.html", "プライバシーポリシー", "合同会社RIVIA&CO.のプライバシーポリシー（個人情報の取扱いについて）です。お問い合わせなどで取得する個人情報の扱いを定めています。", body)

def thanks_page():
    """フォーム送信後の完了ページ。GA4 では generate_lead イベントを「キーイベント（コンバージョン）」に設定して計測する"""
    body = f"""{page_head("Thank you", "送信が完了しました", cls="page-hero--center")}

    <section class="section">
      <div class="container container--narrow thanks">
        <p class="thanks__lead reveal">送信いただき、ありがとうございます。<br>内容を確認のうえ、2営業日以内に担当者よりご連絡いたします。</p>
        <p class="thanks__note reveal">連絡が届かない場合は、迷惑メールフォルダもご確認ください。</p>
        <div class="thanks__actions reveal">
          <a href="index.html" class="btn">トップページへ戻る {ARROW}</a>
          <a href="media.html" class="btn btn--ghost">アキヤドを読む</a>
        </div>
      </div>
    </section>
    <span hidden data-lead-form="contact"></span>"""
    page("thanks.html", "送信完了", "お問い合わせを受け付けました。", body, noindex=True)
