# -*- coding: utf-8 -*-
# build.py の一部：アキヤド：基礎から学ぶ（learn.html）。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する
# （ほかの部分の関数・定数はそのまま使える。import は不要）。

# ---------------------------------------------------------------- アキヤド：基礎から学ぶ（記事を、コースと章の順に並べて体系的に学べるようにする）
MEDIA_COURSES = [
    dict(key="why-akiya", en="Course 01", title="なぜ今、空き家の活用なのか", lead="空き家の今と、放置したときの負担、制度の変化。活かし方を比べて、家族で決めるまで。",
         chapters=[("放置のリスクと制度の変化", "空家法の改正、相続登記の義務化、持ち続ける費用。", ["akiya-law-kanri-fuzen", "akiya-holding-costs", "akiya-inherited-house-to-inn"]),
                   ("活かし方を比べる", "売る・貸す・宿にするの違いと、契約や税の基本。", ["akiya-utilization-options", "akiya-lease-types", "akiya-demolish-or-renovate", "akiya-3000man-deduction", "akiya-bank-guide"]),
                   ("家族で決める", "相続した実家を、家族でどう決めるか。", ["inherited-house-family-talk"])]),
    dict(key="why-minpaku", en="Course 02", title="なぜ民泊・小さな宿なのか", lead="空き家の活かし方のなかで、宿が選ばれる理由。旅の変化と、向いている家、収益の考え方。",
         chapters=[("空き家と宿の相性", "住まいとして貸しにくい家が、宿として選ばれる理由。", ["why-minpaku-for-akiya"]),
                   ("旅の変化と需要", "訪日客の動向、地方への分散、長期滞在の広がりと迎え方。", ["japan-tourism-market-data", "long-stay-travel-demand"]),
                   ("古い家・地方だからこその価値", "古民家の魅力と、観光地でなくても宿になる理由。", ["shizuoka-yaizu-akiya-inn"]),
                   ("向いている家を見極める", "立地・建物・法令・運営のチェックと、中古と新築の違い。", ["akiya-minpaku-suitability", "new-build-vs-used-house-inn"]),
                   ("収益の考え方", "指標の読み方、収益の試算、賃貸と比べた投資としての見方、税金、運営の事例。", ["minpaku-keiei-senryaku", "inn-kpi-basics", "minpaku-break-even", "airdna-revenue-simulation", "minpaku-investment-yield", "minpaku-baikyaku", "minpaku-setsuzei", "case-rental-house-inn-first-year"])]),
    dict(key="challenges", en="Course 03", title="民泊の課題と、乗り越え方", lead="「民泊は大変」と言われる理由と、実際の乗り越え方。手続き、お金、運営、集客まで。",
         chapters=[("よく聞く課題を知る", "手続き・近隣・運営・季節・費用の5つの課題。", ["minpaku-hard-truth"]),
                   ("制度と手続き", "民泊と旅館業の違い、開業までの流れ、会社員の副業の確認、消防、保険、やめるときの届出。", ["minpaku-vs-ryokan-law", "minpaku-start-steps", "minpaku-180days-rule", "kaishain-minpaku-fukugyo", "minpaku-chintai-start", "kani-shukusho-kyoka-guide", "minpaku-fire-safety", "minpaku-hoken", "minpaku-haigyo-todoke"]),
                   ("お金と改修", "開業資金、補助金、改修の進め方、宿泊税、固定資産税。", ["inn-startup-funding", "small-inn-subsidies", "kominka-renovation-points", "remote-renovation-tips", "accommodation-tax", "minpaku-kotei-shisanzei"]),
                   ("運営の課題", "近隣との関係、ハウスガイド、備品、清掃と清掃代行の費用、スタッフの集め方、閑散期、遠方からの運営、会わないチェックイン、津波注意報のとき、AI の使い方、予約管理ソフトを入れる時期。", ["minpaku-neighbor-rules", "minpaku-house-guide", "minpaku-bihin-priority", "cleaning-linen-operations", "minpaku-seisou-daikou-souba", "minpaku-staff-atsumekata", "minpaku-off-season", "minpaku-remote-operation", "minpaku-mujin-checkin", "tsunami-advisory-guest-response", "minpaku-ai-katsuyou", "minpaku-pms"]),
                   ("集客と評価", "予約サイトの使い方、予約ページ、自社のホームページ、Googleマップ、料金設定、レビュー、ゲストの質問と好評のデータ。", ["minpaku-shukyaku-first-steps", "ota-vs-direct-booking", "listing-photo-tips", "minpaku-google-map", "minpaku-ryokin-kimekata", "guest-review-tips", "minpaku-guest-question-report", "minpaku-homepage-ai"]),
                   ("オーナーの事例", "民泊オーナーへの取材。費用、収支、うまくいかなかったこと。", CASE_SLUGS)]),
    dict(key="akiyado", en="Course 04", title="アキヤドが支援できること", lead="買取・借り上げ・開業と運営の支援。任せる相手の選び方と、相談から開業までの流れ。",
         chapters=[("アキヤドができること", "3つのプランと、相談すると分かること。", ["akiyado-what-we-do"]),
                   ("任せ方を選ぶ", "相談先・委託先の選び方と、管理業者の役割。", ["minpaku-management-company"]),
                   ("相談から開業まで", "初回の相談で聞かれること、準備しておくもの。", ["akiyado-consultation-flow"])]),
]


def media_learn_page():
    """基礎から学ぶ。読み手は、空き家と民泊を順に知りたい初心者。表紙 → 4つのコースの目次（ガイドの Step の目次と同じ形）→
    コース（PC は左にコースの見出しを追いかけ、右に章と記事の行）。2つ目のコースのあとに、相談の帯を1回"""
    toc = "".join(f"""<li><a href="#{c["key"]}" class="gtoc__item"><span class="gtoc__no">{e(c["en"])}</span><span class="gtoc__title">{lines_html(c["title"])}</span><span class="gtoc__count">全{len(c["chapters"])}章</span></a></li>""" for c in MEDIA_COURSES)
    courses = []
    for c in MEDIA_COURSES:
        chs = []
        for i, (t, d, slugs) in enumerate(c["chapters"], 1):
            links = "".join(f'<li data-date="{ARTICLE_BY_SLUG[sl]["date"]}"><a href="media/{sl}.html" class="lchap__link" title="{e(ARTICLE_BY_SLUG[sl]["title"])}">'
                            f'<span class="lchap__name">{list_name_html(ARTICLE_BY_SLUG[sl])}</span><span class="lchap__go" aria-hidden="true">{ARROW}</span></a></li>' for sl in slugs)
            chs.append(f"""            <li class="lchap reveal"{' id="cases"' if slugs is CASE_SLUGS else ""}>
              <p class="lchap__no">第{i}章</p>
              <h3 class="lchap__title">{e(t)}</h3>
              <p class="lchap__text">{e(d)}</p>
              <ul class="lchap__list"{' data-fold-sp="3" data-fold-text="残りの{n}本を見る ＋"' if len(slugs) > 4 and slugs is not CASE_SLUGS else ""}>{links}</ul>
            </li>""")
        courses.append(f"""        <section class="lcourse" id="{c["key"]}" aria-labelledby="course-{c["key"]}">
          <div class="lcourse__head reveal">
            <p class="lcourse__en">{e(c["en"])}</p>
            <h2 class="lcourse__title" id="course-{c["key"]}">{e(c["title"])}</h2>
            <p class="lcourse__lead">{e(c["lead"])}</p>
          </div>
          <ol class="lchaps">
{chr(10).join(chs)}
          </ol>
        </section>""")
    crumbs = media_crumbs([("アキヤド", "media.html"), ("基礎から学ぶ", "")])
    body = f"""{media_hero("空き家と民泊を、|ゼロから体系的に学ぶ", "なぜ空き家を活かすのか、なぜ宿なのか、どんな課題があるのか、アキヤドに何を任せられるのか。4つのコースに、学ぶ順番で記事を並べました。", crumbs, search_form("search.html"))}

    <nav class="ltoc-wrap" aria-label="コース">
      <div class="container"><ol class="gtoc gtoc--{len(MEDIA_COURSES)} reveal">{toc}</ol></div>
    </nav>

    <section class="section msec lcourses">
      <div class="container">
{chr(10).join(courses[:2])}
        <div class="msv-band reveal">
          <p class="msv-band__text">読んで具体的に考えたくなったら、アキヤドにご相談ください。<br class="pc-only">ご相談・資料のお届けは無料です。</p>
          <div class="msv-band__btns">
            <a href="contact.html?from=akiyado-learn" class="mbtn" data-cta="media-learn">無料で相談する {ARROW}</a>
            {plan_doc_link("learn")}
          </div>
        </div>
{chr(10).join(courses[2:])}
      </div>
    </section>

{media_cta()}"""
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"},
        {"@type": "ListItem", "position": 2, "name": "基礎から学ぶ"}]}]
    page("media/learn.html", "空き家と民泊をゼロから学ぶ｜アキヤド",
         "なぜ今、空き家の活用なのか。なぜ民泊・小さな宿なのか。民泊の課題と乗り越え方。アキヤドが支援できること。4つのコースで、空き家と民泊を体系的に学べます。",
         body, current="media", jsonld=ld, mnav="learn")
