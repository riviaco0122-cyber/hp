# アキヤドのトップ（基本設計と経緯は docs/design-refs/akiyado-redesign-2026-12-24.md、決まりは docs/design-guide.md 9章）。
# 並び：最初の画面（言葉とボタン・右端まで届く写真・写真の下端に重ねた検索の帯）→ まず読む5本 → 注目の事例 → 状況から選ぶ → 基礎から学ぶ → 新着 → 比べて読む → 当事者 → 相談。
# 見た目の質感の決まりは docs/design-guide.md 9章（生成り・白・深い緑の地、大きな写真、写真に重ねる白い面）。CSS は css/media-top.css
# トップだけの見た目は css/media-top.css。ヘッダー・下の帯・カードの骨組みなどの共通の部品は css/style.css

# 当事者の記録：数字は全部、私たちが運営する下田の宿のもの。どの宿の・いつの数字かを、数字の下に必ず書く
# （イメージ写真の宿の数字に見せない。写真はこの宿の実物だけを使う）
# 数字ごとの細かい条件は事例の記事に任せ、ここは数字と一言だけにする（スマホで文字を詰めない。人の指摘 2026-12-13）。
# 条件のうち、数字の読み違いを防ぐのに要るもの（時点・改修工事を除く）だけを、下の1行にまとめて残す
MRECORD_FACTS = [
    ("約", "53", "%", "1年目の稼働率"),
    ("約", "14", "か月", "初期投資をほぼ回収"),
    ("数か月に", "1", "回ほど", "現地に行く頻度"),
    ("★", "4.88", "", "Airbnb の評価（51件）"),
]
MRECORD_SRC = "※ 2026年9月時点（評価は当社サイトの掲載時点）。回収期間は改修工事を除く。収益を保証するものではありません。"


def msec_head(title, more=""):
    """節の見出し（全部の節で同じ形：見出し、右に「一覧へ」。英字のラベルは付けない）。title の「|」は折ってよい位置"""
    return f'<div class="msec__head"><h2 class="msec__title">{lines_html(title)}</h2>{more}</div>'


def msec_more(href, label):
    return f'<a href="{href}" class="msec__more">{e(label)} {ARROW}</a>'


def media_menu():
    """メニュー（ヘッダー・スマホのメニュー・フッターで共通）：読み手の用事で分ける [(用事, [(URL, 名前, いまのページの目印)])]"""
    return [
        ("状況から選ぶ", [(f"media/guide-{g['key']}.html", g["label"], g["key"]) for g in MEDIA_GUIDES]),
        ("調べる", [("media/search.html", "記事をさがす", "search"), ("media/learn.html", "基礎から学ぶ", "learn"), ("media.html#cases", "事例", "cases")]),
        ("確かめる", [(CHECK_URL, "民泊できる？1分診断", "check"), (TOOL_URL["yado"], "宿の伸びしろ診断", "yado")]),
        ("頼む", [("media/plans.html", "プラン・料金", "plans"), ("media/company.html", "運営者情報", "company")]),
    ]


def mmenu_items(links, current, cls=""):
    c = f' class="{cls}"' if cls else ""
    return "".join(f"""<li><a href="{h}"{c}{' aria-current="page"' if k == current else ""}>{e(n)}</a></li>""" for h, n, k in links)


def media_tabs(current=""):
    """PC のヘッダーの1段に並ぶナビ。「状況から選ぶ」だけは、押すと4つのガイドが開く"""
    guides = media_menu()[0][1]
    items = [("media/search.html", "記事をさがす", "search"), ("media.html#cases", "事例", "cases"), (CHECK_URL, "無料診断", "check"), ("media/plans.html", "プラン・料金", "plans")]
    on = ' aria-current="true"' if current in [k for _, _, k in guides] else ""
    return f"""<nav class="mtabs" aria-label="アキヤドのメニュー"><ul class="mtabs__list">
        <li class="mtabs__drop"><button type="button" class="mtabs__link" aria-expanded="false" aria-controls="mtabs-guides"{on}>状況から選ぶ<span class="mtabs__caret" aria-hidden="true"></span></button>
          <ul class="mtabs__menu" id="mtabs-guides">{mmenu_items(guides, current)}</ul></li>{mmenu_items(items, current, "mtabs__link")}</ul></nav>"""


def media_nav(current=""):
    """右上のメニューボタン（3本線。PC のナビが入らない幅だけ）で開くメニュー"""
    groups = "".join(f'<div class="mnav__group"><p class="mnav__label">{e(label)}</p><ul class="mnav__list">{mmenu_items(links, current)}</ul></div>' for label, links in media_menu())
    return f"""    <nav class="mnav" id="mnav" aria-label="アキヤドのすべてのメニュー">
      <div class="container">{groups}
        <div class="mnav__ctas">
          <a href="contact.html?from=akiyado-menu" class="mbtn" data-cta="media-menu">無料で相談する</a>
          <a href="contact.html?category=document&amp;from=akiyado-menu" class="mbtn mbtn--sub" data-cta="media-menu-doc">資料をもらう</a>
        </div>
        <a href="index.html" class="mnav__corp">運営会社：合同会社RIVIA&amp;CO.</a>
      </div>
    </nav>"""


# スマホの下の帯のアイコン（線だけ・同じ太さ）
MBAR_ICONS = {
    "top": '<path d="M4 11 12 4.5l8 6.5M6.5 9.5v10h11v-10"/>',
    "guide": '<path d="M4 6h10M4 12h16M4 18h7"/><circle cx="17" cy="6" r="2"/><circle cx="14" cy="18" r="2"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>',
    "check": '<path d="M6 4.5h12v15H6zM9 11.5l2 2 4-4.5"/>',
    "talk": '<path d="M4.5 5.5h15V16h-8l-4 3.5V16h-3z"/>',
}


def media_bar(current="", cv_category="operation"):
    """スマホの下の帯：ホーム・状況・さがす・診断・相談（どのページでも、調べる・確かめる・頼むへ1回で行ける）。朱は相談だけ"""
    items = [("top", "media.html", "ホーム", current == "top", "bar-home"), ("guide", "media.html#questions", "状況", current in [g["key"] for g in MEDIA_GUIDES], "bar-guide"),
             ("search", "media/search.html", "さがす", current == "search", "bar-search"), ("check", CHECK_URL, "診断", current in ("check", "yado"), "check-bar"),
             ("talk", f"contact.html?category={cv_category}&amp;from=akiyado", "相談", False, "media-fixed")]
    svg = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    lis = "".join(f"""<li><a href="{h}" class="mbar__item mbar__item--{k}" data-cta="{cta}"{' aria-current="page"' if on else ""}>{svg}{MBAR_ICONS[k]}</svg>{n}</a></li>""" for k, h, n, on, cta in items)
    return f'  <nav class="mbar" aria-label="よく使うメニュー"><ul>{lis}</ul></nav>'


SUPERVISOR = dict(
    key="ishihara", name="石原 佑真", role="合同会社RIVIA&CO. 代表社員", photo="founder-ishihara.jpg",
    links=next(f["profiles"] for f in FOUNDERS if f["key"] == "ishihara"),
    bio="株式会社リクルートの新規事業開発室で事業の立ち上げを経験し、その後ベンチャー企業で新規事業の創出と組織の拡大を牽引。RIVIA&CO.を共同創業し、空き家の再生と宿の運営・開業支援に携わる。",
    # 記事の最後の監修者の欄は短い紹介にする（全記事に毎回出るため。長い紹介は運営者情報のページ。人の指摘 2026-12-17）
    bio_short="リクルートの新規事業開発室とベンチャー企業で、事業の立ち上げを経験。RIVIA&CO.を共同創業し、空き家の再生と宿の運営・開業支援に携わる。",
)
# 初めての方が使いそうな言葉を先に並べる
MEDIA_SEARCH_WORDS = ["相続", "固定資産税", "売却", "貸す", "民泊", "開業資金", "補助金", "改修"]


def search_form(uid="msearch-q"):
    """記事検索のフォーム（結果は media/search.html に表示）。同じページに2つ置くときは uid を変える"""
    return f"""<form class="msearch" action="media/search.html" method="get" role="search">
          <label class="visually-hidden" for="{uid}">記事をキーワードでさがす</label>
          <input class="msearch__input" id="{uid}" type="search" name="q" placeholder="例：相続、補助金" autocomplete="off">
          <button class="msearch__btn" type="submit">検索</button>
        </form>"""


def search_words(words):
    return "".join(f'<li><a href="media/search.html?q={_quote(w)}">{e(w)}</a></li>' for w in words)


def media_hero(title, lead, crumbs="", search="", photo_name="", photo_alt="", aside="", photo_pos=""):
    """アキヤドのページの表紙（全ページ同じ型：大きな見出し → リード。英字のラベルは置かない）。写真がないページの PC は、左に見出し・右にリードと検索。
    title は「|」で折ってよい位置を決める（lines_html。語の途中で折らない）。photo_name があれば、PC は右に写真、スマホは見出しの下に端までの写真。
    aside は見出しの下に置く短い補足（ガイドの「こんな悩みに答えます」など）"""
    img = photo_name and photo(photo_name, alt=photo_alt, width=1600, height=1067, sizes="(max-width: 899px) 100vw, 560px", lazy=False, priority=True)
    if img and photo_pos:  # 切り取っても写真の主役が切れない位置（例 "50% 66%"。縦長の写真で、主役が真ん中にないとき）
        img = img.replace("<img ", f'<img style="object-position:{photo_pos}" ', 1)
    figure = (f'\n          <figure class="mhead__photo reveal" data-delay="2">{img}</figure>'
              if photo_name else "")
    return f"""    <section class="mhead{" mhead--photo" if photo_name else ""}">
      <div class="container">{crumbs}
        <div class="mhead__grid">
          <div class="mhead__text">
            <div class="mhead__main"><h1 class="mhead__title reveal" data-delay="1">{lines_html(title)}</h1></div>
            <div class="mhead__side"><p class="mhead__lead reveal" data-delay="2">{lines_html(lead)}</p>{aside}{search}</div>
          </div>{figure}
        </div>
      </div>
    </section>"""


def media_search_page():
    """記事検索。全記事の索引（js/media-index.js）をブラウザで絞り込む。公開日前の記事は出さない"""
    import re as _re
    idx = []
    for a in sorted(ARTICLES, key=lambda x: x["date"], reverse=True):
        key = " ".join([a["title"], a["description"], " ".join(a["keypoints"]),
                        " ".join(h for _, h, _ in a["sections"]), " ".join(q for q, _ in a["faq"]),
                        " ".join(MEDIA_CAT_NAMES[t] for t in a["topics"])])
        text = _re.sub(r"<[^>]+>", "", " ".join(h for _, _, h in a["sections"]) + " " + " ".join(ans for _, ans in a["faq"]))
        idx.append(dict(slug=a["slug"], title=a["title"], cat=MEDIA_CAT_NAMES[a["category"]], date=a["date"],
                        cover=_re.sub(r"\n\s*", "", cover(a)).replace("images/", "../../images/"), desc=a["description"],
                        key=_re.sub(r"\s+", " ", key), text=_re.sub(r"\s+", " ", text)))
    with open(os.path.join(OUT, "js", "media-index.js"), "w", encoding="utf-8") as f:
        f.write("// アキヤドの記事検索用の索引（build で自動生成。手で編集しない）\nwindow.MEDIA_INDEX = " + json.dumps(idx, ensure_ascii=False) + ";\n")
    chips = search_words(MEDIA_SEARCH_WORDS)
    crumbs = media_crumbs([("アキヤド", "media.html"), ("記事をさがす", "")])
    body = f"""{media_hero("記事をさがす", "キーワードで、アキヤドの記事をさがせます。", crumbs, search_form())}

    <section class="section msec msec--first">
      <div class="container">
        <div class="msearch-words"><p class="msearch-words__label">キーワードの例</p><ul>{chips}</ul></div>
        <h2 class="visually-hidden">検索結果</h2>
        <p class="msearch-status" aria-live="polite"></p>
        <div class="media-grid" id="search-results"></div>
        <p class="msearch-more" hidden><button type="button" class="btn btn--ghost"></button></p>
        <div class="msearch-empty" hidden>
          <p>ぴったりの記事が見つかりませんでした。別のキーワードで試すか、状況に合ったガイドから読んでみてください。具体的なご相談には、アキヤドが無料でお答えします。</p>
          <ul>{"".join(f'<li><a href="media/guide-{g["key"]}.html">{e(g["title"])} {ARROW}</a></li>' for g in MEDIA_GUIDES)}</ul>
        </div>
        <div class="msearch-weak" hidden>
          <h3 class="msearch-weak__title"></h3>
          <ul class="msearch-weak__list"></ul>
        </div>
      </div>
    </section>
    <script src="js/media-index.js"></script>

{media_cta()}"""
    page("media/search.html", "記事をさがす｜アキヤド", "アキヤドの記事をキーワードでさがせます。", body, current="media", noindex=True, mnav="search")


def media_crumbs(items):
    """パンくず（最後は現在のページ）"""
    parts = [f'<a href="{h}">{e(n)}</a>' if h else f'<span aria-current="page">{e(n)}</span>' for n, h in items]
    sep = '<span class="crumbs__sep">/</span>'
    return f'\n        <nav class="crumbs" aria-label="パンくずリスト">{sep.join(parts)}</nav>'


# 最初の画面の「まず読む」：編集部が選んだ5本（4つの状況から1本ずつと、補助金。先頭が大きいカード）。数字の順位ではないので「人気」とは書かない
MTOP_PICKS = ["akiya-minpaku-suitability", "akiya-law-kanri-fuzen", "kaishain-minpaku-fukugyo", "small-inn-subsidies", "minpaku-remote-operation"]
# 「まず読む」だけの写真（記事の写真が手元・書類・スマホのときに、並べて色と明るさがそろう家と暮らしの写真に差し替える。記事ページの写真は変えない）。
# b- の写真はイメージなので、私たちの宿とは書かない（docs/photo-credits.md）
MTOP_PHOTOS = {
    "akiya-minpaku-suitability": ("b-rain-garden-living", ""),
    "kaishain-minpaku-fukugyo": ("b-dusk-talk-kitchen", ""),
    "small-inn-subsidies": ("u-old-house-hall", ""),
    "minpaku-remote-operation": ("b-sea-view-living", ""),
}
# 「注目の事例」に出す5本（先頭が大きい写真）。家と町の写真がそろう組み合わせを編集部が選ぶ（パソコンや工具の写真の事例は一覧で読める）
MCASE_PICKS = ["case-owner-satoyama-airdna", "case-owner-castle-town-nagaya", "case-owner-setouchi-cycling", "case-owner-licensed-akiya", "case-owner-fishing-port"]
MSIT_READS = 3  # 状況ごとに見せる記事の数（4つの状況で同じ数にして、切り替えても高さを変えない）


def msit_reads(g):
    """その状況の人の「よくある悩み」の記事 [(記事, 題名の代わりに出す読者の言葉)]。MEDIA_QUESTIONS を先に、足りない分はガイドの
    各 Step の1本目から足す。最初の画面で出した記事と、公開日前の記事は選ばない"""
    out = {slug: q for k, q, slug in MEDIA_QUESTIONS if k == g["key"]}
    for i in range(max(len(xs) for _, _, xs in g["stages"])):
        for _, _, xs in g["stages"]:
            if i < len(xs):
                out.setdefault(xs[i], "")
    return [(ARTICLE_BY_SLUG[s], q) for s, q in out.items() if s not in MTOP_PICKS and ARTICLE_BY_SLUG[s]["date"] <= BUILD_DATE][:MSIT_READS]


def msit_panel(g, on):
    """状況の切り替えの中身：悩みの記事3本 ＋ その状況に合うガイド・診断・プランの1行。JS がないときは4つとも縦に並び、全部読める"""
    k = g["key"]
    if k in MEDIA_SERVICE_BY_KEY:
        sv = MEDIA_SERVICE_BY_KEY[k]
        tool, tool_name, plan, plan_name = "minpaku", "空き家で民泊できる？1分診断", f"media/{sv['slug']}.html", sv["name"]
    else:
        tool, tool_name, plan, plan_name = "yado", "運営中の宿の伸びしろ診断", GUIDE_PLAN_PAGE[k], dict(SERVICES)[g["service"]]
    cards = "\n".join(article_card(a, title=q, tone=i + 1) for i, (a, q) in enumerate(msit_reads(g)))
    return f"""          <div class="msit__panel{" is-on" if on else ""}" id="sit-{k}" role="tabpanel" aria-labelledby="sit-tab-{k}">
            <h3 class="msit__who">{e(g["who"])}</h3>
            <div class="msit__reads">
{cards}
            </div>
            <div class="msit__next">
              <a href="media/guide-{k}.html" class="msit__link" data-cta="media-fv-guide"><small>順番に読むガイド（全{len(g["slugs"])}本）</small><span>{e(g["title"])}</span>{ARROW}</a>
              <a href="{TOOL_URL[tool]}" class="msit__link" data-cta="check-media-{k}"><small>診断で確かめる</small><span>{e(tool_name)}</span>{ARROW}</a>
              <a href="{plan}" class="msit__link"><small>私たちに頼む</small><span>{e(plan_name)}</span>{ARROW}</a>
            </div>
          </div>"""


# 「比べて読む」：3つの道 ×（手間・はじめの費用・収入）だけを、短い一言で。中身は診断の結果の表（media_check.py の CHECK_WAYS）と同じ意味にし、あちらを変えたらここも見直す。
# 記号・凡例・おすすめの印は付けない（どれか1つを勧めない）。(道の名前, 手間, はじめの費用, 収入, 記事, 面の上に立つ人の絵, 頼めるプランの key)
MWAYS = [
    ("売る", "書類の用意", "査定は無料", "代金を一括で", "akiya-demolish-or-renovate", "key", "sell"),
    ("任せる", "ほぼなし", "ほぼなし", "毎月の家賃", "akiya-lease-types", "rest", "use"),
    ("自分で宿にする", "清掃と接客", "自分で用意", "季節で変わる", "minpaku-start-steps", "linen", "side"),
]

MWAY_ILL_W = {"key": 418, "rest": 391, "linen": 300}  # 絵の幅（高さは全部 686。人の大きさをそろえる）


def media_ways():
    """3つの道を、白い列3つで並べる。スマホでも横に送らず、3列のまま見比べる"""
    return "\n".join(f"""          <li class="mway">
            <img class="mway__ill" src="images/illust/top-{ill}.webp" alt="" width="{MWAY_ILL_W[ill]}" height="686" loading="lazy" decoding="async">
            <h3 class="mway__name">{name.replace("自分で", '自分で<wbr>')}</h3>
            <dl>{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in zip(("手間", "はじめの費用", "収入"), vals))}</dl>
            <a href="media/{slug}.html" class="mbtn mbtn--sub" title="{e(ARTICLE_BY_SLUG[slug]["title"])}">記事を読む<span class="visually-hidden">（{name}）</span></a>
            <a href="media/{MEDIA_SERVICE_BY_KEY[key]["slug"]}.html" class="mway__plan" data-cta="media-way-{key}">プランを見る<span class="visually-hidden">（{e(MEDIA_SERVICE_BY_KEY[key]["name"])}）</span></a>
          </li>""" for name, *vals, slug, ill, key in MWAYS)


# 「アキヤドに頼めること」：3つのプランのページへの入口。(プランの key, 写真, ひとこと)。ひとことは MEDIA_SERVICE_CARDS の内容の言い換えだけにする
MSVC = [
    ("sell", "u-empty-tatami-garden", "売却代金を、一括で受け取る"),
    ("use", "irori-room", "家は持ったまま、毎月の家賃に"),
    ("side", "scene-stay", "開業準備から、運営まで"),
]


def media_service_cards():
    """プランへの入口。写真の下の端に白い面を重ねた大きなカード3つ（スマホは写真を左に置いた1行ずつ。横に送らず3つとも見える）。
    見出しに「アキヤド」があるので、カードの名前では省く"""
    out = []
    for key, pic, line in MSVC:
        sv = MEDIA_SERVICE_BY_KEY[key]
        out.append(f"""          <li><a href="media/{sv["slug"]}.html" class="msvc__card" data-cta="media-top-plan-{key}">
            <span class="msvc__photo">{photo(pic, alt="", width=800, height=600, sizes="(max-width: 899px) 50vw, 400px")}</span>
            <span class="msvc__body"><small>{e(sv["eyebrow"])}</small><b>{e(sv["name"].removeprefix("アキヤド"))}</b><span class="msvc__line">{e(line)}</span>{ARROW}</span>
          </a></li>""")
    return "\n".join(out)


MFV_PHOTO, MFV_SP_BOX = "u-washitsu-shoji-2x", (0.22, 0.0, 0.62, 1.0)  # 最初の画面の写真と、スマホで見せる縦長の範囲（左・上・右・下の割合）


def mfv_picture():
    """最初の画面いっぱいの写真。高精細な画面でも粗くならないよう、PC は幅3200、スマホは縦長に切り取って幅1300まで用意する"""
    pc = [webp_cover(MFV_PHOTO, w, fine=True) for w in (1600, 2400, 3200)]
    sp = [webp_cover(MFV_PHOTO, w, box=MFV_SP_BOX, tag=f"sp-{w}", fine=True) for w in (900, 1300)]
    srcset = lambda xs: ", ".join(f"{u} {w}w" for u, w, _ in xs)
    return (f'<picture><source media="(max-width: 899px)" srcset="{srcset(sp)}" sizes="max(100vw, 70vh)">'
            f'<img src="{pc[0][0]}" srcset="{srcset(pc)}" sizes="max(100vw, 150vh)" alt="障子から朝の光が差す、畳の部屋" '
            f'width="{pc[0][1]}" height="{pc[0][2]}" fetchpriority="high" decoding="async"></picture>')


# 基礎から学ぶの4枚のカードの右下に立つ人（絵の名前・幅・高さ）
MCOURSE_ILLS = {"why-akiya": ("family", 208, 355), "why-minpaku": ("travel", 268, 397), "challenges": ("think", 110, 389), "akiyado": ("plan", 238, 409)}


def mcourse_ill(key):
    name, w, h = MCOURSE_ILLS[key]
    return f'<img class="mcourse__ill" src="images/illust/top-{name}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">'


def media_index_page():
    ordered = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
    picks = [ARTICLE_BY_SLUG[s] for s in MTOP_PICKS]
    # 2. 状況から選ぶ（切り替え）
    tabs = "\n".join(f"""            <button type="button" role="tab" class="msit__tab{"" if i else " is-on"}" id="sit-tab-{g["key"]}" aria-controls="sit-{g["key"]}" aria-selected="{"false" if i else "true"}"{' tabindex="-1"' if i else ""}>{"".join(f'<span class="nobr">{e(x)}</span>' for x in re.split(r"(?<=[をの])", g["label"], maxsplit=1))}</button>""" for i, g in enumerate(MEDIA_GUIDES))
    panels = "\n".join(msit_panel(g, i == 0) for i, g in enumerate(MEDIA_GUIDES))
    # 3. 基礎から学ぶ：4コース。本数は公開済みの記事を数えて出す
    live = lambda slugs: [x for x in dict.fromkeys(slugs) if ARTICLE_BY_SLUG[x]["date"] <= BUILD_DATE]
    course_items = "\n".join(f"""            <li><a href="media/learn.html#{c["key"]}" class="mcourse">
              <h3 class="mcourse__title">{lines_html(re.sub(r"(、|・|アキヤドが)", r"\1|", c["title"]))}</h3>
              <p class="mcourse__count"><b>{len(live([x for _, _, xs in c["chapters"] for x in xs]))}</b>本<span>全{len(c["chapters"])}章</span></p>
              {mcourse_ill(c["key"])}
            </a></li>""" for c in MEDIA_COURSES)
    # 4. 新着：日付を出すのはこの節だけ。先頭の4本だけを写真のカードで出し、続きはボタンで開く
    cards = [article_card(a) for a in ordered]
    # 当事者：この宿の実物の写真に、数字3つ（どの宿の・いつの数字かの1行つき）の面を重ねる。監修者は1行だけ
    facts = "\n".join(f"""              <div class="mrecord__fact"><dt>{e(label)}</dt><dd class="mrecord__num"><small>{e(pre)}</small>{num}{f"<small>{e(unit)}</small>" if unit else ""}</dd></div>"""
                      for pre, num, unit, label in MRECORD_FACTS)
    # 注目の事例（閲覧数の順ではないので、人気・順位の言葉と番号は付けない）：編集部が選んだ大きい1本と小さい4本。最初の画面の記事とは重ねない。
    # 全部の事例は「基礎から学ぶ」の事例の章にある
    all_cases = live(CASE_SLUGS)
    case_picks = [article_card(ARTICLE_BY_SLUG[x], kind="" if i else "lead", tone=i + 1) for i, x in enumerate(x for x in MCASE_PICKS if x in all_cases and x not in MTOP_PICKS)]
    shimoda = ARTICLE_BY_SLUG["case-rental-house-inn-first-year"]
    photo_founder = f'<img src="images/{SUPERVISOR["photo"]}" alt="" width="144" height="144" loading="lazy" decoding="async">'
    body = f"""    <link rel="stylesheet" href="css/media-top.css?v={asset_version("css/media-top.css")}">
    <section class="mfv">
      <figure class="mfv__photo">{mfv_picture()}</figure>
      <div class="container mfv__body">
        <h1 class="mfv__title"><span>空き家を<wbr>売る。<wbr>活かす。</span><span>民泊をはじめる。</span></h1>
        <div class="mfv__row">
          <p class="mfv__lead">{lines_html("宿を運営する私たちが、空き家と民泊の悩みに、|実際の数字でお答えします。")}</p>
          <div class="mfv__btns">
            <a href="contact.html?category=operation&amp;from=akiyado-fv" class="mbtn" data-cta="media-fv">無料で相談する</a>
            <a href="media/minpaku-check.html" class="mbtn mbtn--sub" data-cta="media-fv-check">無料診断する</a>
          </div>
        </div>
        <div class="mfv__ask">
          <p class="mfv__ask-title">{lines_html("空き家と民泊のこと、|何を知りたいですか？")}</p>
          {search_form("mfv-search")}
        </div>
      </div>
    </section>

    <section class="msec mread">
      <div class="container">
        {msec_head("まず読む")}
        <div class="mread__list">
{chr(10).join(article_card(a, pic=MTOP_PHOTOS.get(a["slug"]), tone=i) for i, a in enumerate(picks))}
        </div>
      </div>
    </section>

    <section class="mfeat" id="cases">
      <div class="container">
        {msec_head("注目の事例", msec_more("media/learn.html#cases", f"事例をすべて見る（全{len(all_cases)}本）"))}
        <div class="mfeat__grid">
{case_picks[0]}
          <div class="mfeat__more">
{chr(10).join(case_picks[1:])}
          </div>
        </div>
      </div>
    </section>

    <section class="msec msvc" id="plans">
      <div class="container">
        {msec_head("アキヤドに頼めること", msec_more("media/plans.html", "3つのプランを比べる"))}
        <ul class="msvc__list">
{media_service_cards()}
        </ul>
      </div>
    </section>

    <section class="msec msit-sec" id="questions">
      <div class="container">
        {msec_head("ご自身の状況から選ぶ")}
        <div class="msit" data-tabs>
          <div class="msit__tabs" role="tablist" aria-label="ご自身の状況">
{tabs}
          </div>
{panels}
        </div>
      </div>
    </section>

    <section class="msec mlearn" id="learn">
      <div class="container">
        {msec_head("基礎から学ぶ", msec_more("media/learn.html", "コースの一覧へ"))}
        <ul class="mcourses">
{course_items}
        </ul>
      </div>
    </section>

    <section class="msec mnew-sec" id="all">
      <div class="container">
        {msec_head("新着記事", msec_more("media/search.html", "記事をさがす"))}
        <div id="themes">{theme_tags("all")}</div>
        <div class="media-grid media-grid--4 mnew" id="media-list" data-page-size="4" data-page-step="8" data-page-size-sp="2">
{chr(10).join(cards)}
        </div>
        <div class="media-more"><button type="button" class="media-more__btn" hidden>もっと記事を見てみる ＋</button></div>
      </div>
    </section>

    <section class="msec mcompare" id="services">
      <div class="container">
        {msec_head("空き家の3つの道を、|比べて読む")}
        <ul class="mways">
{media_ways()}
        </ul>
        <p class="mways__note">※ 収益を保証するものではありません。</p>
        <a href="{CHECK_URL}" class="mstart__btn" data-cta="check-media-compare">どれが向くか、無料で診断する</a>
      </div>
    </section>

    <section class="msec mrecord" id="record">
      <div class="container">
        {msec_head("宿を運営する当事者が、|書いています")}
        <div class="mrecord__stage">
          <img class="mrecord__photo" src="images/photos/node-shimoda.avif" alt="NODE Shimoda のリビング。白い壁と木の床に、ソファとローテーブル" width="1440" height="960" loading="lazy" decoding="async">
          <div class="mrecord__card">
            <p class="mrecord__name">私たちの宿 NODE Shimoda（静岡県下田市）</p>
            <dl class="mrecord__facts">
{facts}
            </dl>
            <p class="mrecord__src">{MRECORD_SRC}</p>
          </div>
        </div>
        <div class="mrecord__foot">
          <p class="mrecord__sup">{photo_founder}<span><small>記事の監修</small><b>{e(SUPERVISOR["name"])}</b><small>{e(SUPERVISOR["role"])}</small></span></p>
          <div class="mrecord__links">
            <a href="media/{shimoda['slug']}.html" class="mbtn mbtn--sub">この宿の運営事例を読む</a>
            <a href="media/company.html" class="mbtn mbtn--sub">運営者情報</a>
          </div>
        </div>
      </div>
    </section>

{media_cta(plans=True)}"""

    ld = [{
        # アキヤドは rivia-co.com の中のメディア。WebSite（サイト名の宣言）はトップだけに置き、ここではサイトの一部として伝える
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "アキヤド",
        "alternateName": "空き家と民泊のメディア アキヤド",
        "url": f"{SITE}/media.html",
        "inLanguage": "ja",
        "isPartOf": {"@id": WEBSITE_ID},
        "about": brand_entity(),
        "publisher": org_ref(),
        "hasPart": [{"@type": "Article", "headline": a["title"], "url": f"{SITE}/media/{a['slug']}.html"} for a in ordered],
    }, {
        # アキヤドの主なページ（検索結果のサイトリンクの候補になるページを、名前つきで伝える）
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "アキヤドのメニュー",
        "itemListElement": [{"@type": "SiteNavigationElement", "position": i, "name": n, "url": f"{SITE}/{u}"} for i, (n, u) in enumerate([
            ("空き家を手放したい方へ", "media/guide-sell.html"), ("空き家を任せたい方へ", "media/guide-use.html"),
            ("宿をはじめたい方へ", "media/guide-side.html"), ("宿の運営を伸ばしたい方へ", "media/guide-run.html"), ("アキヤドのプラン", "media/plans.html"),
            ("ゼロから体系的に学ぶ", "media/learn.html"), ("無料相談・お問い合わせ", "media/contact.html"),
            ("運営者情報", "media/company.html")], 1)],
    }]
    page("media.html", "アキヤド｜空き家の売却・活用と、副業ではじめる民泊のメディア", "空き家を手放したい方、任せたい方、自分で民泊や小さな宿をはじめたい方、運営を伸ばしたい方に向けて、宿を運営する合同会社RIVIA&CO.が悩みに沿って解説するメディアです。", body, current="media", jsonld=ld, mnav="top")


def theme_tags(current=None, all_href="media.html#all"):
    def tag(href, label, on):
        return f'<li><a href="{href}" class="ttag is-current" aria-current="page">{label}</a></li>' if on else f'<li><a href="{href}" class="ttag">{label}</a></li>'
    items = [tag(all_href, "すべて", current == "all")] + [tag(f"media/category-{k}.html", e(n), current == k) for k, n in MEDIA_CATEGORIES]
    return f'<nav class="ttags" aria-label="テーマから探す"><ul>{"".join(items)}</ul></nav>'


def media_category_page(k, n):
    """テーマ別の一覧。読み手は、テーマで記事を探す人。表紙（テーマ名と検索）→ ほかのテーマ → 初めての方へのガイド（1行）→ 記事の格子"""
    ordered = sorted((a for a in ARTICLES if k in a["topics"]), key=lambda a: a["date"], reverse=True)
    cards = "\n".join(article_card(a) for a in ordered)
    g = next((x for x in MEDIA_GUIDES if x["key"] == MEDIA_GUIDE_FOR_CAT.get(k)), None)
    guide_html = f"""
        <a href="media/guide-{g["key"]}.html" class="mguide-row reveal">
          <span class="mguide-row__label">初めての方は、ガイドから</span>
          <span class="mguide-row__title">{e(g["title"])}</span><span class="mguide-row__go">{ARROW}</span>
        </a>""" if g else ""
    crumbs = media_crumbs([("アキヤド", "media.html"), (n, "")])
    body = f"""{media_hero(n, MEDIA_CAT_INFO[k], crumbs, search_form())}

    <section class="section msec msec--first">
      <div class="container">
        <div class="mthemes reveal"><p class="mthemes__label">テーマ</p>{theme_tags(k)}</div>{guide_html}
        <h2 class="visually-hidden">{e(n)}の記事</h2>
        <div class="media-grid" id="media-list" data-page-size="12">
{cards}
        </div>
        <p class="media-empty" hidden>このカテゴリの記事は準備中です。</p>
        <div class="media-more"><button type="button" class="media-more__btn" hidden>もっと記事を見てみる ＋</button></div>
      </div>
    </section>

{media_cta()}"""
    ld = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "TOP", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "アキヤド", "item": f"{SITE}/media.html"},
            {"@type": "ListItem", "position": 3, "name": n},
        ]}, {
        # テーマの一覧に載せている記事（公開日を迎えたものだけ）を、名前つきで伝える
        "@context": "https://schema.org", "@type": "CollectionPage", "name": n, "description": MEDIA_CAT_INFO[k],
        "url": f"{SITE}/media/category-{k}.html", "inLanguage": "ja", "isPartOf": {"@id": WEBSITE_ID},
        "mainEntity": {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": a["title"], "url": f"{SITE}/media/{a['slug']}.html"}
            for i, a in enumerate((a for a in ordered if a["date"] <= BUILD_DATE), 1)]}}]
    page(f"media/category-{k}.html", MEDIA_CAT_TITLE[k], MEDIA_CAT_INFO[k], body, current="media", jsonld=ld, mnav="themes")


def media_guide_page(g):
    """状況別のガイド。読み手は、自分の状況に近いガイドを選んだ初心者。悩みが生まれる順に、Step ごとに記事を読み進める。
    表紙（写真・こんな悩みに答えます）→ Step の目次 → Step（PC は左に Step の見出しを追いかけ、右に記事の行）→ 近い事例 → 相談"""
    stages, toc, no = [], [], 0
    for si, (label, desc, slugs) in enumerate(g["stages"], 1):
        items = []
        for slug in slugs:
            no += 1
            a = ARTICLE_BY_SLUG[slug]
            pn = ARTICLE_PHOTOS[slug][0]
            items.append(f"""            <li class="gitem" data-date="{a["date"]}">
              <a href="media/{slug}.html" class="gitem__link" title="{e(a["title"])}">
                <span class="gitem__no">{no:02d}</span>
                <span class="gitem__photo">{photo(pn, alt="", width=720, height=450, sizes="120px")}</span>
                <span class="gitem__body"><span class="gitem__title">{list_name_html(a)}</span><span class="gitem__meta">{e(MEDIA_CAT_NAMES[a["category"]])} ・ 約{read_minutes(a)}分</span></span>
                <span class="gitem__go" aria-hidden="true">{ARROW}</span>
              </a>
            </li>""")
        toc.append(f"""<li><a href="#step-{si}" class="gtoc__item"><span class="gtoc__no">Step {si:02d}</span><span class="gtoc__title">{e(label)}</span><span class="gtoc__count">{len(slugs)}本</span></a></li>""")
        stages.append(f"""        <section class="gstage" id="step-{si}">
          <div class="gstage__head reveal"><div class="gstage__no"><span class="gstage__step">Step</span><span class="gstage__num">{si:02d}</span></div><h2 class="gstage__title">{e(label)}</h2><p class="gstage__desc">{e(desc)}</p></div>
          <div class="gstage__list reveal"><ol class="gsteps" data-fold="3">
{chr(10).join(items)}
          </ol></div>
        </section>""")
    crumbs = media_crumbs([("アキヤド", "media.html"), (g["title"], "")])
    worries = "".join(f"<li>{e(w)}</li>" for w in g["worries"])
    aside = f"""
            <div class="gworries reveal" data-delay="2"><p class="gworries__label">こんな悩みに答えます</p><ul>{worries}</ul></div>"""
    _gc = {"use": ["case-owner-diy-cottage", "case-owner-subsidy-akiya", "case-owner-fishing-port", "case-owner-licensed-akiya"],
           "side": ["case-owner-pricing-mistake", "case-owner-rental-side-business", "case-owner-licensed-akiya", "case-owner-subsidy-akiya"],
           "sell": ["case-owner-diy-cottage"],
           "run": ["case-owner-pricing-mistake", "case-owner-rental-side-business"]}.get(g["key"], [])
    gcases = [ARTICLE_BY_SLUG[x] for x in _gc if x in ARTICLE_BY_SLUG]
    guide_cases = f"""    <section class="section section--soft msec" id="cases">
      <div class="container">
        {msec_head("近い事例を読む")}
        <p class="msec__lead">実際に民泊を運営しているオーナーへの取材です。</p>
        <div class="media-grid">
{chr(10).join(article_card(a) for a in gcases)}
        </div>
      </div>
    </section>""" if gcases else ""
    body = f"""{media_hero(MEDIA_INTRO_WHO[g["key"]], g["lead"], crumbs, photo_name=g["photo"], photo_alt=g["photo_alt"], aside=aside, photo_pos=g.get("photo_pos", ""))}

    <nav class="gtoc-wrap" aria-label="このガイドの Step">
      <div class="container"><ol class="gtoc gtoc--{len(toc)} reveal">{"".join(toc)}</ol></div>
    </nav>

    <section class="section msec gstages">
      <div class="container">
{chr(10).join(stages)}
{check_promo("guide-" + g["key"], "yado" if g["key"] == "run" else "minpaku")}
      </div>
    </section>

{guide_cases}

{media_cta(g["service"])}"""
    ld = [{
        "@context": "https://schema.org", "@type": "ItemList", "name": g["title"],
        "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{SITE}/media/{s_}.html"} for i, s_ in enumerate(g["slugs"], 1)],
    }]
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"}, {"@type": "ListItem", "position": 2, "name": g["title"], "item": f"{SITE}/media/guide-{g['key']}.html"}]})
    page(f"media/guide-{g['key']}.html", f"{g['title']}｜アキヤド", g["lead"], body, current="media", jsonld=ld, mnav=g["key"])
