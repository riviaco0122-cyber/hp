# アキヤドのトップ（2026-12-14 第2版 A・伸びている同業のトップの構造を取り入れた形。docs/design-refs/growing-tops-2026-12-14.md）。
# トップに来る人は少なく、集客は記事が担う。トップの仕事は ①最初の画面で、4つの状況のどれかの入口へ振り分ける
# ②宿を運営する当事者の実数で信じてもらう ③軽い入口（1分診断）と事例・新しい記事を見せて、相談へ進ませる、の3つ。
# 並び：表紙（写真1枚・一言・4つの入口）／宿の実数の帯／1分診断／事例／新しい記事／相談。見た目は方針の1枚（docs/brand/design-system.md）。

# 当事者の記録：数字は全部、私たちが運営する下田の宿のもの。どの宿の・いつの数字かを、数字の下に必ず書く
# （イメージ写真の宿の数字に見せない。写真はこの宿の実物だけを使う）
# 数字ごとの細かい条件は事例の記事に任せ、ここは数字と一言だけにする（スマホで文字を詰めない。人の指摘 2026-12-13）。
# 条件のうち、数字の読み違いを防ぐのに要るもの（時点・改修工事を除く）だけを、下の1行にまとめて残す
MRECORD_FACTS = [
    ("約", "53", "%", "1年目の稼働率"),
    ("約", "14", "か月", "初期投資をほぼ回収"),
    ("数か月に", "1", "回ほど", "現地に行く頻度"),
]
MRECORD_SRC = "数字はこの宿の運営記録（2026年9月時点。回収期間は改修工事を除く）。収益を保証するものではありません。"

def msec_head(title, more=""):
    """節の見出し（全部の節で同じ形：見出し、右に「一覧へ」。英字のラベルは付けない。方針の1枚の原則3）"""
    return f'<div class="msec__head reveal"><div><h2 class="msec__title">{e(title)}</h2></div>{more}</div>'


def media_tabs(current=""):
    """PC のヘッダーの1段に並ぶ文字のナビ（会社のヘッダーと同じ文法）。読者の4つの状況（ガイド）だけを並べる。
    記事検索はヘッダーの右の虫めがね、プラン・学ぶ・事例は右上のメニュー（と各ページの相談の案内・フッター）に入れる"""
    items = [(g["key"], f"media/guide-{g['key']}.html", g["label"]) for g in MEDIA_GUIDES]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{href}"{cur if k == current else ""}>{e(n)}</a></li>' for k, href, n in items)
    return f"""<nav class="mtabs" aria-label="アキヤドのガイド"><ul class="mtabs__list">{lis}</ul></nav>"""


def media_nav(current=""):
    """右上のメニューボタン（3本線）で開くメニュー。ガイドを先に、学ぶ・事例・検索・プランを後に置く（トップへはロゴから戻る）"""
    items = [(g["key"], f"media/guide-{g['key']}.html", g["label"]) for g in MEDIA_GUIDES] + \
            [("check", CHECK_URL, "民泊できる？1分診断"), ("learn", "media/learn.html", "基礎から学ぶ"), ("cases", "media.html#cases", "事例から探す"), ("search", "media/search.html", "記事をさがす"), ("plans", "media/plans.html", "アキヤドのプラン")]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{href}"{cur if k == current else ""}>{e(n)}</a></li>' for k, href, n in items)
    # 相談・資料請求のボタンも入れる
    return f"""    <nav class="mnav" id="mnav" aria-label="アキヤドのメニュー">
      <div class="container"><ul class="mnav__list">{lis}</ul>
        <div class="mnav__ctas">
          <a href="contact.html?from=akiyado-menu" class="mbtn" data-cta="media-menu">無料で相談する {ARROW}</a>
          <a href="contact.html?category=document&amp;from=akiyado-menu" class="mbtn mbtn--sub" data-cta="media-menu-doc">資料をもらう（無料） {ARROW}</a>
          <a href="index.html" class="mnav__corp">運営会社：合同会社RIVIA&amp;CO.</a>
        </div>
      </div>
    </nav>"""


SUPERVISOR = dict(
    key="ishihara", name="石原 佑真", role="合同会社RIVIA&CO. 代表社員", photo="founder-ishihara.jpg",
    links=next(f["profiles"] for f in FOUNDERS if f["key"] == "ishihara"),
    bio="株式会社リクルートの新規事業開発室で事業の立ち上げを経験し、その後ベンチャー企業で新規事業の創出と組織の拡大を牽引。RIVIA&CO.を共同創業し、空き家の再生と宿の運営・開業支援に携わる。",
)
# 初めての方が使いそうな言葉を先に並べる
MEDIA_SEARCH_WORDS = ["相続", "固定資産税", "売却", "貸す", "民泊", "開業資金", "補助金", "改修"]


def search_form(action, value=""):
    """記事検索のフォーム（結果は media/search.html に表示）"""
    return f"""
        <form class="msearch reveal" action="{action}" method="get" role="search">
          <label class="visually-hidden" for="msearch-q">記事をキーワードでさがす</label>
          <input class="msearch__input" id="msearch-q" type="search" name="q" value="{e(value)}" placeholder="キーワード（例：相続、補助金）" autocomplete="off">
          <button class="msearch__btn" type="submit">検索</button>
        </form>"""


def media_hero(en, title, lead, crumbs="", search="", photo_name="", photo_alt="", aside="", photo_pos=""):
    """アキヤドのページの表紙（記事ページ・トップと同じ型：小さな英字 → 大きな見出し → リード）。写真がないページの PC は、左に見出し・右にリードと検索。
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
            <div class="mhead__main"><p class="mhead__en reveal">{e(en)}</p>
            <h1 class="mhead__title reveal" data-delay="1">{lines_html(title)}</h1></div>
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
                        thumb=ARTICLE_PHOTOS[a["slug"]][0], desc=a["description"],
                        key=_re.sub(r"\s+", " ", key), text=_re.sub(r"\s+", " ", text)))
    with open(os.path.join(OUT, "js", "media-index.js"), "w", encoding="utf-8") as f:
        f.write("// アキヤドの記事検索用の索引（build で自動生成。手で編集しない）\nwindow.MEDIA_INDEX = " + json.dumps(idx, ensure_ascii=False) + ";\n")
    chips = "".join(f'<li><a href="media/search.html?q={_quote(w)}">{e(w)}</a></li>' for w in MEDIA_SEARCH_WORDS)
    crumbs = media_crumbs([("アキヤド", "media.html"), ("記事をさがす", "")])
    body = f"""{media_hero("Search", "記事をさがす", "キーワードで、アキヤドの記事をさがせます。", crumbs, search_form("search.html"))}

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


def mcase_item(a, lead=False, text=True):
    """事例の1本。lead=True は大きな写真と要約つきの1本（特集）、それ以外は小さな写真の一覧の1行。
    text=False は要約の文を出さない（アキヤドのトップ。文字を減らす。人の指摘 2026-12-06）"""
    name, alt = ARTICLE_PHOTOS[a["slug"]]
    title = e("".join(l.strip() for l in a["short"].split("\n")))
    cat = f'<span class="mcase__cat">{e(MEDIA_CAT_NAMES[a["category"]])}</span>'
    date = f'<time class="mcase__date" datetime="{a["date"]}">{fmt_date(a["date"])}</time>'
    if lead:
        return f"""<a href="media/{a["slug"]}.html" class="mcase mcase--lead reveal">
          <span class="mcase__photo">{photo(name, alt=alt, width=1200, height=900, sizes="(max-width: 899px) 100vw, 680px")}</span>
          <span class="mcase__body">{cat}<span class="mcase__title">{title}</span>{f'<span class="mcase__text">{e(a["description"])}</span>' if text else ""}{date}</span>
        </a>"""
    return f"""<li data-date="{a["date"]}"><a href="media/{a["slug"]}.html" class="mcase">
            <span class="mcase__photo">{photo(name, alt="", width=360, height=270, sizes="120px")}</span>
            <span class="mcase__body">{cat}<span class="mcase__title">{title}</span>{date}</span>
          </a></li>"""


def media_index_page():
    ordered = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)

    # 1. 表紙：写真1枚と一言、その下に4つの状況の入口（名前＋だれ向けか）。スマホでも入口の4つが最初の画面に入る量にする。
    #    入口はボタンや枠にせず、行の間の細い線と余白で並べる（文字だけの一覧。design-guide 0章）
    entries = "\n".join(f"""          <li><a href="media/guide-{g["key"]}.html" class="mentry__item" data-cta="media-fv-guide">
            <span class="mentry__label">{e(g["label"])}</span><span class="mentry__who">{e(g["who"])}</span><span class="mentry__go" aria-hidden="true">{ARROW}</span></a></li>""" for g in MEDIA_GUIDES)
    # 2. 宿の実数：実物の写真と、大きな数字。数字ごとに、どの宿の・いつの数字かを添える（記事の「宿の実数」の枠と同じ数字）
    facts = "\n".join(f"""            <div class="mrecord__fact"><dt>{e(label)}</dt><dd class="mrecord__num"><small class="mrecord__pre">{e(pre)}</small><span class="mrecord__n">{num}</span><small class="mrecord__unit">{e(unit)}</small></dd></div>"""
                      for pre, num, unit, label in MRECORD_FACTS)
    # 4. 事例：私たちの宿の運営事例を先頭に、民泊オーナーへの取材を新しい順に（写真は付けない文字の一覧。写真は表紙と宿の実数の2枚だけ）
    shimoda = ARTICLE_BY_SLUG["case-rental-house-inn-first-year"]
    cases = sorted([shimoda] + [ARTICLE_BY_SLUG[sl] for sl in CASE_SLUGS], key=lambda a: a["date"], reverse=True)[:5]  # 新しい順に5件。残りは「事例をすべて見る」（基礎から学ぶの「オーナーの事例」の章）
    # 5. 新しい記事：公開日を迎えた記事の先頭から（公開前の記事は js/main.js が隠す）。スマホは5本、残りはボタンで開く
    def text_row(a, cls):
        return f"""          <li data-date="{a["date"]}"><a href="media/{a["slug"]}.html" class="{cls}">
            <span class="{cls}__cat">{e(MEDIA_CAT_NAMES[a["category"]])}</span><span class="{cls}__title">{e(a["title"])}</span><time class="{cls}__date" datetime="{a["date"]}">{fmt_date(a["date"])}</time></a></li>"""
    case_rows = "\n".join(text_row(a, "mrow") for a in cases)
    news_rows = "\n".join(text_row(a, "mrow") for a in ordered[:10])
    body = f"""    <section class="mcover" aria-labelledby="mcover-title">
      <figure class="mcover__photo">{cover_picture("u-thatched-valley", "u-thatched-valley", alt="棚田のそばに建つ茅葺きの家と、山の森（イメージ）", pos="50% 58%", cls="mcover__img")}</figure>
      <div class="container mcover__inner">
        <div class="mcover__text">
          <p class="mcover__eyebrow">空き家と民泊のメディア「アキヤド」</p>
          <h1 class="mcover__title" id="mcover-title">{lines_html(["空き家を売る。活かす。", "民泊をはじめる。"])}</h1>
          <p class="mcover__sub">{lines_html("宿を運営する私たちが、|空き家と民泊の悩みに、|実際の数字で|お答えします。")}</p>
        </div>
        <nav class="mentry" aria-label="ご自身の状況から読む"><ul class="mentry__list">
{entries}
        </ul></nav>
      </div>
    </section>

    <section class="section section--dark msec mrecord" id="record">
      <div class="container mrecord__grid">
        <figure class="mrecord__photo reveal">
          <img src="images/photos/node-shimoda.avif" alt="NODE Shimoda のリビング。白い壁と木の床に、ソファとローテーブル" width="1440" height="960" loading="lazy" decoding="async">
          <figcaption>私たちの宿「NODE Shimoda」（静岡県下田市）</figcaption>
        </figure>
        <div class="mrecord__body">
          <div class="msec__head reveal"><div><h2 class="msec__title">{lines_html("宿を運営する当事者が、|書いています。")}</h2></div></div>
          <dl class="mrecord__facts reveal">
{facts}
          </dl>
          <p class="mrecord__src">{MRECORD_SRC}</p>
          <a href="media/{shimoda["slug"]}.html" class="mrecord__link">この宿の運営事例を読む {ARROW}</a>
        </div>
      </div>
    </section>

    <section class="section section--soft msec mcheck-sec" aria-label="1分診断">
      <div class="container">
{check_promo("media-top", lead=CHECK_LEAD_SHORT, plain=True)}
      </div>
    </section>

    <section class="section msec" id="cases">
      <div class="container mlist__grid">
        {msec_head("民泊オーナーに聞いた事例")}
        <div>
          <ul class="mrows reveal">
{case_rows}
          </ul>
          <a href="media/learn.html#challenges" class="mlink mrows__more">事例をすべて見る {ARROW}</a>
        </div>
      </div>
    </section>

    <section class="section section--soft msec" id="all">
      <div class="container mlist__grid">
        <div>
          {msec_head("新しい記事")}
          <a href="media/search.html" class="msec__more mlist__more">記事をさがす {ARROW}</a>
        </div>
        <div>
          <ul class="mrows reveal" data-fold-sp="5" data-fold-text="ほかの記事も見る（{{n}}件）">
{news_rows}
          </ul>
          <div id="themes" class="ttags-wrap reveal"><p class="ttags__label">テーマから探す</p>{theme_tags()}</div>
        </div>
      </div>
    </section>

{media_cta(soft=False)}"""

    ld = [{
        # アキヤドは rivia-co.com の中のメディア。WebSite（サイト名の宣言）はトップだけに置き、ここではサイトの一部として伝える
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "アキヤド",
        "alternateName": "空き家と民泊のメディア アキヤド",
        "url": f"{SITE}/media.html",
        "inLanguage": "ja",
        "isPartOf": {"@id": WEBSITE_ID},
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
    """テーマ別の一覧。読み手は、テーマで記事を探す人。表紙（テーマ名と検索）→ ほかのテーマ → はじめての方へのガイド（1行）→ 記事の格子"""
    ordered = sorted((a for a in ARTICLES if k in a["topics"]), key=lambda a: a["date"], reverse=True)
    cards = "\n".join(article_card(a) for a in ordered)
    g = next((x for x in MEDIA_GUIDES if x["key"] == MEDIA_GUIDE_FOR_CAT.get(k)), None)
    guide_html = f"""
        <a href="media/guide-{g["key"]}.html" class="mguide-row reveal">
          <span class="mguide-row__label">はじめての方は、ガイドから</span>
          <span class="mguide-row__title">{e(g["title"])}</span><span class="mguide-row__go">{ARROW}</span>
        </a>""" if g else ""
    crumbs = media_crumbs([("アキヤド", "media.html"), (n, "")])
    body = f"""{media_hero(MEDIA_CAT_INFO[k][0], n, MEDIA_CAT_INFO[k][1], crumbs, search_form("search.html"))}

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
        ]}]
    page(f"media/category-{k}.html", MEDIA_CAT_TITLE[k], MEDIA_CAT_INFO[k][1], body, current="media", jsonld=ld, mnav="themes")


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
    guide_cases = f"""    <section class="section section--soft msec mcases" id="cases">
      <div class="container">
        {msec_head("近い事例を読む")}
        <p class="msec__lead">実際に民泊を運営しているオーナーへの取材です。</p>
        <div class="mcases__grid{" mcases__grid--solo" if len(gcases) == 1 else ""}">
        {mcase_item(gcases[0], lead=True)}{f"""
        <ul class="mcases__list reveal">
{chr(10).join(mcase_item(a) for a in gcases[1:])}
        </ul>""" if len(gcases) > 1 else ""}
        </div>
      </div>
    </section>""" if gcases else ""
    # よくある悩み（読者の言葉の問い）。2026-12-14 にアキヤドのトップから、状況ごとにこのガイドへ移した（事例の生成りの節のあと、白い地に置く）
    qs = [(q, slug) for k, q, slug in MEDIA_QUESTIONS if k == g["key"] and slug in ARTICLE_BY_SLUG]
    guide_qs = f"""    <section class="section msec" id="questions">
      <div class="container mlist__grid">
        {msec_head("よくある悩みから探す")}
        <ul class="mq reveal" data-fold-sp="5">
{chr(10).join(f"""          <li data-date="{ARTICLE_BY_SLUG[slug]["date"]}"><a href="media/{slug}.html" class="mq__item"><span class="mq__q">{e(q)}</span><span class="mq__arrow">{ARROW}</span></a></li>""" for q, slug in qs)}
        </ul>
      </div>
    </section>""" if qs else ""
    body = f"""{media_hero("Guide", MEDIA_INTRO_WHO[g["key"]], g["lead"], crumbs, photo_name=g["photo"], photo_alt=g["photo_alt"], aside=aside, photo_pos=g.get("photo_pos", ""))}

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

{guide_qs}

{media_cta(g["service"])}"""
    ld = [{
        "@context": "https://schema.org", "@type": "ItemList", "name": g["title"],
        "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{SITE}/media/{s_}.html"} for i, s_ in enumerate(g["slugs"], 1)],
    }]
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"}, {"@type": "ListItem", "position": 2, "name": g["title"], "item": f"{SITE}/media/guide-{g['key']}.html"}]})
    page(f"media/guide-{g['key']}.html", f"{g['title']}｜アキヤド", g["lead"], body, current="media", jsonld=ld, mnav=g["key"])
