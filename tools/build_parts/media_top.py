# アキヤドのトップ（2026-11-28 3回目の作り直し。企画は docs/design-guide.md 9章）。
# 読み手は空き家・民泊の初心者。ページの仕事は ①3秒で「何のメディアか」と「自分はどこから読むか」を決めてもらう
# ②「宿を運営する当事者」が書いていると信じてもらう ③あとは事例・学ぶ・新着・相談へ流す、の3つ。
# 節は役割ごとに形を変える：表紙（写真＋目次）／当事者の記録（濃い帯・実物の写真・大きな数字）／事例（大きな1本＋一覧）／
# はじめての方へ（学ぶと悩みの2つの目次）／新着（カードの格子はここだけ）／3つの道（サービスの比較）／相談。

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
# 3つの道（サービス）：道の名前と、何の見込みを出すか。MEDIA_SERVICES と同じ順番（買取・借り上げ・開業運営）
MWAYS = {"sell": ("売る", "売却額の目安"), "use": ("借り上げ", "家を残して収入"), "side": ("自分で運営", "宿の収支見込み")}
# 道ごとの一言（各プランのいちばんの違い。文字を減らしても、どれが自分に合うかがわかるように残す。人の指摘 2026-12-06）
MWAY_TEXT = {"sell": "一般の仲介では値段がつきにくい家も、ご相談いただけます。", "use": "改修から運営まで任せて、家賃を受け取れます。",
             "side": "物件選びから開業後の集客まで、任せたい範囲を支援します。"}


def msec_head(en, title, more=""):
    """節の見出し（全部の節で同じ形：小さな英字＋見出し、右に「一覧へ」）"""
    return f'<div class="msec__head reveal"><div><p class="msec__en">{e(en)}</p><h2 class="msec__title">{e(title)}</h2></div>{more}</div>'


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
    # 記事の最後の監修者の欄は短い紹介にする（全記事に毎回出るため。長い紹介は運営者情報のページ。人の指摘 2026-12-17）
    bio_short="リクルートの新規事業開発室とベンチャー企業で、事業の立ち上げを経験。RIVIA&CO.を共同創業し、空き家の再生と宿の運営・開業支援に携わる。",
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
    cards = "\n".join(article_card(a) for a in ordered)
    more = lambda href, label: f'<a href="{href}" class="msec__more">{e(label)} {ARROW}</a>'

    # 1. 表紙：会社のホームページと同じ表紙（画面いっぱいの写真・白い明朝の大きな言葉・朱のボタン。.hero--x）。
    #    すぐ下に「ご自身の状況から読む」の4つの入口（1件＝写真1枚＋名前＋だれ向けか。写真は行き先のガイドの表紙と同じ）
    index = "\n".join(f"""          <li class="reveal" data-delay="{i - 1}"><a href="media/guide-{g["key"]}.html" class="mindex__item" data-cta="media-fv-guide">
            <span class="mindex__ph">{photo(g["photo"], alt="", width=800, height=533, sizes="(max-width: 899px) 112px, 300px")}</span>
            <span class="mindex__no" aria-hidden="true">{i:02d}</span><span class="mindex__label">{e(g["label"])}</span><span class="mindex__go">{ARROW}</span></a></li>""" for i, g in enumerate(MEDIA_GUIDES, 1))
    # 2. 当事者の記録：実物の写真と、大きな数字。数字ごとに、どの宿の・いつの数字かを添える
    facts = "\n".join(f"""            <div class="mrecord__fact"><dt>{e(label)}</dt><dd class="mrecord__num"><small class="mrecord__pre">{e(pre)}</small><span class="mrecord__n">{num}</span><small class="mrecord__unit">{e(unit)}</small></dd></div>"""
                      for pre, num, unit, label in MRECORD_FACTS)
    # 3. 事例：いちばん新しい1本を大きく、残りは小さな写真の一覧（スマホは先頭の4件、残りはボタンで開く）
    cases = [ARTICLE_BY_SLUG[sl] for sl in CASE_SLUGS]
    case_rest = "\n".join(mcase_item(a) for a in cases[1:])
    # 4. はじめての方へ：体系的に学ぶコースと、よくある悩み（どちらも目次の形）
    courses = "".join(f"""<li class="reveal"><a href="media/learn.html#{c["key"]}" class="mcourse">
            <span class="mcourse__no" aria-hidden="true">{i:02d}</span><span class="mcourse__title">{e(c["title"])}</span>
            <span class="mcourse__count">全{len(c["chapters"])}章</span></a></li>""" for i, c in enumerate(MEDIA_COURSES, 1))
    labels = {g["key"]: g["label"] for g in MEDIA_GUIDES}
    questions = "\n".join(f"""          <li data-date="{ARTICLE_BY_SLUG[slug]["date"]}"><a href="media/{slug}.html" class="mq__item">
            <span class="mq__who">{e(labels[k])}</span><span class="mq__q">{e(q)}</span><span class="mq__arrow">{ARROW}</span></a></li>""" for k, q, slug in MEDIA_QUESTIONS)
    # 5. 3つの道：売る・借り上げ・自分で運営を、同じ物差しで横に並べる（カードの写真は使わない。比べる表の形）
    ways = "".join(f"""<li class="reveal" data-delay="{i}"><a href="media/{sv["slug"]}.html" class="mway">
          <span class="mway__no" aria-hidden="true">{i + 1:02d}</span><span class="mway__word">{e(MWAYS[sv["key"]][0])}</span><span class="mway__what">{e(MWAYS[sv["key"]][1])}</span>
          <span class="mway__name">{e(sv["name"])}</span>
          <span class="mway__text">{e(MWAY_TEXT[sv["key"]])}</span><span class="mway__more">詳しく見る {ARROW}</span></a></li>""" for i, sv in enumerate(MEDIA_SERVICES))
    shimoda = ARTICLE_BY_SLUG["case-rental-house-inn-first-year"]
    body = f"""    <section class="hero hero--photo hero--x hero--media">
      <div class="hero__slides">{cover_picture("u-thatched-terraces", "u-thatched-terraces", alt="棚田の奥に建つ茅葺きの家と、山の森（イメージ）", pos="50% 62%", pc_zoom="1.42 0% 62%", sp_box=(0.345, 0, 0.635, 1))}</div>
      <div class="container hero__inner">
        <p class="hero__eyebrow reveal">空き家と民泊のメディア「アキヤド」</p>
        <h1 class="hero__title hero__title--x reveal"><span class="ln"><span>空き家を</span></span><span class="ln"><span>売る。<em>活かす。</em></span></span><span class="ln"><span>民泊をはじめる。</span></span></h1>
        <p class="hero__sub reveal" data-delay="2">{lines_html("宿を運営する私たちが、空き家と民泊の悩みに、|実際の数字でお答えします。")}</p>
        <div class="hero__actions reveal" data-delay="3">
          <a href="contact.html?category=operation&amp;from=akiyado-fv" class="btn" data-cta="media-fv">無料で相談する {ARROW}</a>
          <a href="contact.html?category=document&amp;from=akiyado-fv" class="btn btn--ghost btn--on-photo" data-cta="media-fv-doc">資料をダウンロード</a>
        </div>
      </div>
    </section>

    <section class="section mindex-sec" aria-labelledby="mindex-title">
      <div class="container">
        <div class="msec__head reveal"><div><p class="msec__en">Guide</p><h2 class="msec__title" id="mindex-title">ご自身の状況から読む</h2></div></div>
        <nav aria-label="ご自身の状況から読む"><ol class="mindex__list">
{index}
        </ol></nav>
{check_promo("media-top", lead=CHECK_LEAD_SHORT)}
      </div>
    </section>

    <section class="section section--dark msec mrecord" id="record">
      <div class="container mrecord__grid">
        <figure class="mrecord__photo reveal">
          <img src="images/photos/node-shimoda.avif" alt="NODE Shimoda のリビング。白い壁と木の床に、ソファとローテーブル" width="1440" height="960" loading="lazy" decoding="async">
          <figcaption>私たちの宿「NODE Shimoda」（静岡県下田市）</figcaption>
        </figure>
        <div class="mrecord__body">
          <div class="msec__head reveal"><div><p class="msec__en">Our record</p><h2 class="msec__title">{lines_html("宿を運営する当事者が、|書いています。")}</h2></div></div>
          <dl class="mrecord__facts reveal">
{facts}
          </dl>
          <p class="mrecord__src">{MRECORD_SRC}</p>
          <a href="media/{shimoda["slug"]}.html" class="mrecord__link">この宿の運営事例を読む {ARROW}</a>
        </div>
      </div>
    </section>

    <section class="section msec mcases" id="cases">
      <div class="container">
        {msec_head("Cases", "民泊オーナーに聞いた事例")}
        <div class="mcases__grid">
        {mcase_item(cases[0], lead=True, text=False)}
        <ul class="mcases__list reveal" data-fold-sp="4">
{case_rest}
        </ul>
        </div>
      </div>
    </section>

    <section class="section section--soft msec mstart" id="learn">
      <div class="container mstart__grid">
        <div class="mstart__col">
          {msec_head("Learn", "ゼロから体系的に学ぶ", more("media/learn.html", "コースの一覧へ"))}
          <ol class="mcourses">{courses}</ol>
        </div>
        <div class="mstart__col" id="questions">
          {msec_head("Questions", "よくある悩みから探す")}
          <ul class="mq reveal" data-fold-sp="5">
{questions}
          </ul>
        </div>
      </div>
    </section>

    <section class="section msec mways-sec" id="services">
      <div class="container">
        {msec_head("Services", "アキヤドのサービス", more("media/plans.html", "プランの条件を見る"))}
        <ol class="mways">{ways}</ol>
        <p class="mways__note reveal">※ 収益を保証するものではありません。<br><a href="media/akiyado-consultation-flow.html">相談から開業までの流れ {ARROW}</a></p>
      </div>
    </section>

    <section class="section section--soft msec" id="all">
      <div class="container">
        {msec_head("Latest", "新着記事")}
        {search_form("media/search.html").replace('placeholder="キーワード（例：相続、補助金）"', 'placeholder="キーワードで記事をさがす"')}
        <div id="themes" class="ttags-wrap reveal"><p class="ttags__label">テーマから探す</p>{theme_tags("all")}</div>
        <div class="media-grid" id="media-list" data-page-size="9" data-page-size-sp="5">
{cards}
        </div>
        <div class="media-more"><button type="button" class="media-more__btn" hidden>もっと記事を見てみる ＋</button></div>
      </div>
    </section>

{media_cta()}"""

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
        ]}, {
        # テーマの一覧に載せている記事（公開日を迎えたものだけ）を、名前つきで伝える
        "@context": "https://schema.org", "@type": "CollectionPage", "name": n, "description": MEDIA_CAT_INFO[k][1],
        "url": f"{SITE}/media/category-{k}.html", "inLanguage": "ja", "isPartOf": {"@id": WEBSITE_ID},
        "mainEntity": {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": a["title"], "url": f"{SITE}/media/{a['slug']}.html"}
            for i, a in enumerate((a for a in ordered if a["date"] <= BUILD_DATE), 1)]}}]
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
        {msec_head("Cases", "近い事例を読む")}
        <p class="msec__lead">実際に民泊を運営しているオーナーへの取材です。</p>
        <div class="mcases__grid{" mcases__grid--solo" if len(gcases) == 1 else ""}">
        {mcase_item(gcases[0], lead=True)}{f"""
        <ul class="mcases__list reveal">
{chr(10).join(mcase_item(a) for a in gcases[1:])}
        </ul>""" if len(gcases) > 1 else ""}
        </div>
      </div>
    </section>""" if gcases else ""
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

{media_cta(g["service"])}"""
    ld = [{
        "@context": "https://schema.org", "@type": "ItemList", "name": g["title"],
        "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{SITE}/media/{s_}.html"} for i, s_ in enumerate(g["slugs"], 1)],
    }]
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"}, {"@type": "ListItem", "position": 2, "name": g["title"], "item": f"{SITE}/media/guide-{g['key']}.html"}]})
    page(f"media/guide-{g['key']}.html", f"{g['title']}｜アキヤド", g["lead"], body, current="media", jsonld=ld, mnav=g["key"])
