# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のページ（こんなメニューがある、の一覧）。中身とメニュー一覧の描画。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。
#
# 詳しい内容は、メニューごとのページに置く（web_detail.py）。ページができたら、メニューに href を足すとリンク先が切り替わる。
# 料金の決まり（人の決定 2026-12-23）：ホームページは機能で分けた3プラン（5万円・10万円・20万円〜）、採用ホームページは別のプラン（10万円）。
# そのほかは相場を見て決めた案。広告の手数料20%・相談 月5万円〜・採用代行 月20万円〜は以前から掲載している金額。
# 金額を変えるときは、ここと web_detail.py を直す（組み合わせ例の合計も手で合わせる）。

WEB_PRICE_NOTE = "金額は税別です。広告費・ドメイン代・撮影費などの実費は別にかかります。作業の前に見積もりをお出しし、ご了承なしに費用が増えることはありません。"
WEB_CONTRACT_NOTE = "毎月の料金がかかるメニューは、1か月から契約できます。"  # 人の決定 2026-12-23。解約の申し出の期限・違約金は決まるまで書かない

# worries: (悩みの言葉, 行き先のメニューの id)
# menus: 先頭は、何をするかを決める上流の相談。一覧の頭に大きく1件で置く（人の決定 2026-12-23。title・text・photo を持つ）。
#        残りが個別のメニュー。price は (前置き, 数字, 単位) の並び。href のあるメニューは専用ページへ、ないメニューは does を1行で見せてお問い合わせへつなぐ。
#        out（含まないもの）と fit（向いている会社）は一覧には出さない。専用ページをつくるときの資料
WEB_MENU = {
    "marketing": dict(
        title="頼めることと、料金",
        worries=[
            ("何から始めるか分からない", "strategy"),
            ("ホームページがない・古い", "website"),
            ("地図で検索しても出てこない", "map"),
            ("検索しても見つけてもらえない", "seo"),
            ("すぐに問い合わせを増やしたい", "search-ads"),
            ("まだ知らない人に知ってほしい", "sns-ads"),
            ("SNSが続かない", "sns"),
        ],
        menus=[
            dict(id="strategy", name="戦略・ブランドづくり",
                 title="何から始めるか、|一緒に決めます",
                 text="同じ予算でも、地図から始めたほうがよい会社と、広告から始めたほうがよい会社があります。来てほしいお客様と会社の強みを整理して、手を付ける順番を決めます。",
                 photo=("b-two-talk-sea-window", "窓辺のテーブルで、向かい合って話す二人"),
                 price=[("相談", "月5", "万円〜")],
                 does=["強みと、来てほしいお客様の整理", "手を付ける順番と予算の計画", "月1回の打ち合わせと改善の提案"],
                 out="制作や広告運用の作業", fit="いろいろ試したが、何が効いているか分からない会社"),
            dict(id="website", name="ホームページ制作", catch="会社の顔になるページをつくり、公開後も管理します。",
                 price=[("新規制作", "5", "万円〜"), ("保守・運用", "月5,000", "円〜")], href="service-website.html"),
            dict(id="map", name="Googleマップ対策", catch="近くで探している人に、地図で見つけてもらいます。",
                 price=[("初期設定", "3", "万円"), ("運用", "月1", "万円〜")],
                 does=["営業時間・写真・説明文の整備", "お知らせの投稿", "口コミへの返信文の下書き"],
                 out="口コミの投稿を依頼・購入すること", fit="飲食店、小売店、宿、工務店など、地域のお客様が多い会社"),
            dict(id="seo", name="SEO対策・記事づくり", catch="検索で見つかるページを、毎月増やします。",
                 price=[("運用", "月5", "万円〜")],
                 does=["お客様が検索する言葉の調査", "記事を月1本制作", "今あるページの改善"],
                 out="検索順位の保証", fit="広告だけに頼らず、長く問い合わせを得たい会社"),
            dict(id="search-ads", name="検索広告", catch="今まさに探している人に、検索結果で見つけてもらいます。",
                 price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")],
                 does=["広告の設定", "広告文の作成", "毎月の結果の報告と見直し"],
                 out="広告費（媒体に支払う実費）", fit="早く問い合わせや予約を増やしたい会社"),
            dict(id="sns-ads", name="SNS広告", catch="まだ知らない地域の人に、写真や動画で知ってもらいます。",
                 price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-sns-ads.html"),
            dict(id="sns", name="SNS運用", catch="投稿の企画から作成まで、続けられる形で代行します。",
                 price=[("運用", "月10", "万円〜")],
                 does=["投稿の企画と年間の予定づくり", "画像・文章の作成と投稿", "毎月の結果の報告"],
                 out="現地での撮影、フォロワー数の保証", fit="見せたい商品や現場はあるのに、発信の手が足りない会社"),
        ],
        # sets: (名前, 向いている会社, 内訳, はじめに, 毎月, 添え書き)
        sets_title="予算に合わせた組み合わせ例",
        sets=[
            dict(name="まず見つかるようにする", for_="ホームページも地図の情報も整っていない", items=["ホームページ制作（基本プラン）", "Googleマップ対策"],
                 first="8万円", monthly="1万5,000円", note=""),
            dict(name="問い合わせを育てる", for_="長く続く集客の土台がほしい", items=["ホームページ制作（基本プラン）", "Googleマップ対策", "SEO対策・記事づくり"],
                 first="8万円", monthly="6万5,000円", note=""),
            dict(name="早く問い合わせを増やす", for_="繁忙期や新サービスに間に合わせたい", items=["ホームページ制作（基本プラン）", "検索広告"],
                 first="5万円", monthly="13万5,000円", note="広告費10万円を含む"),
        ],
    ),
    "recruit": dict(
        title="頼めることと、料金",
        worries=[
            ("採用の進め方から見直したい", "plan"),
            ("会社のことが応募者に伝わらない", "site"),
            ("求人を出しても応募が来ない", "copy"),
            ("もっと多くの人に求人を届けたい", "jobads"),
            ("応募者とのやり取りに手が回らない", "rpo"),
        ],
        menus=[
            dict(id="plan", name="採用戦略・計画づくり",
                 title="誰に来てほしいか、|から決めます",
                 text="給与や休日だけで比べられると、条件のよい会社に負けてしまいます。どんな人に来てほしいか、その人にとって何が魅力かを整理して、募集の方法を選びます。",
                 photo=("b-three-talk-sea", "窓辺のテーブルを囲んで話す三人"),
                 price=[("相談", "月5", "万円〜")],
                 does=["採りたい人と、自社で働く魅力の整理", "募集の時期・方法・予算の計画", "月1回の打ち合わせと改善の提案"],
                 out="原稿制作や広告運用の作業", fit="採用しても続かない、毎年同じ悩みがある会社"),
            dict(id="site", name="採用ホームページ制作", catch="働く人に選ばれるための、採用専用のホームページをつくります。",
                 price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")], href="service-recruit-site.html"),
            dict(id="copy", name="求人原稿の作成", catch="応募する人が知りたい順に、求人票を書き直します。",
                 price=[("1職種", "3", "万円〜")],
                 does=["経営者・現場への聞き取り", "求人の題と本文の作成", "写真の選び方の助言"],
                 out="求人媒体の掲載費", fit="求人を出しているのに、応募が少ない会社"),
            dict(id="jobads", name="求人広告・SNS採用広告", catch="求人サイトやInstagramで、働きたい人に届けます。",
                 price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")],
                 does=["求人広告・SNS広告の設定", "広告文・画像の制作", "応募数と費用の報告、見直し"],
                 out="広告費（媒体に支払う実費）", fit="応募の数を増やしたい会社"),
            dict(id="rpo", name="採用代行", catch="専任の担当者が、採用の実務を引き受けます。",
                 price=[("担当1名", "月20", "万円〜")],
                 does=["広告運用・スカウト", "応募者への連絡", "面接の日程調整"],
                 out="面接と採用の決定、広告費と手数料", fit="採用担当者がいない、手が回らない会社"),
        ],
        sets_title="予算に合わせた組み合わせ例",
        sets=[
            dict(name="まず伝わるようにする", for_="求人票だけで募集している", items=["採用ホームページ制作", "求人原稿の作成（1職種）"],
                 first="13万円", monthly="5,000円", note=""),
            dict(name="応募を増やす", for_="募集を急いでいる", items=["採用ホームページ制作", "求人原稿の作成（1職種）", "求人広告・SNS採用広告"],
                 first="13万円", monthly="13万5,000円", note="広告費10万円を含む"),
            dict(name="採用の実務を任せる", for_="採用担当者がいない", items=["採用代行", "求人広告・SNS採用広告"],
                 first="0円", monthly="33万円〜", note="広告費10万円を含む"),
        ],
    ),
}


# ---------------------------------------------------------------- 描画：集客・採用のページ

_PRICE_FIRST = {"新規制作", "初期設定", "1職種"}  # はじめに1回だけかかる費用の前置き。ほかは毎月かかる費用


def price_num(pre, num, unit):
    """金額：数字だけを大きく、前置き（月・広告費の）と単位は小さく。縦に並べたとき数字の右端がそろうよう、3つの列に分ける"""
    head, digits = re.match(r"(\D*)(.*)", num).groups()
    return (f'<span class="wprice"><span class="wprice__label">{e(pre)}</span><span class="wprice__val"><span class="wprice__pre">{e(head)}</span>'
            f'<b class="wprice__num">{e(digits)}</b><span class="wprice__unit">{e(unit)}</span></span></span>')


def money(text):
    """「1万5,000円」のような金額：数字だけを大きくする"""
    return re.sub(r"\d[\d,]*", lambda m: f"<b>{m.group(0)}</b>", e(text))


def menu_href(key, m):
    return m.get("href") or f"contact.html?category={key}"


def web_menu_row(key, m):
    def cell(cls, items):
        body = "".join(price_num(*p) for p in items) or '<span class="wmenu__none" aria-hidden="true">—</span>'
        return f'<span class="wmenu__price wmenu__price--{cls}">{body}</span>'
    first = [p for p in m["price"] if p[0] in _PRICE_FIRST]
    monthly = [p for p in m["price"] if p[0] not in _PRICE_FIRST]
    does = "" if m.get("href") else f'<span class="wmenu__does">{e("／".join(m["does"]))}</span>'
    return f"""          <li id="menu-{m["id"]}"><a href="{menu_href(key, m)}" class="wmenu__row{"" if first else " wmenu__row--monthly"}">
            <span class="wmenu__head"><b class="wmenu__name">{e(m["name"])}</b><span class="wmenu__catch">{e(m["catch"])}</span>{does}</span>
            {cell("first", first)}
            {cell("monthly", monthly)}
            <span class="wmenu__go">{"詳しく見る" if m.get("href") else "相談する"} {ARROW}</span>
          </a></li>"""


def web_menu_top(key, m):
    """上流の相談：一覧の頭に、横いっぱいの1件で置く。スマホは写真を出さず、次のメニューの頭まで続けて見えるようにする
    （写真はブランドの写真。当社の実績・お客様として見せない）"""
    ph, alt = m["photo"]
    return f"""        <a href="{menu_href(key, m)}" class="wtop" id="menu-{m["id"]}">
          <span class="wtop__ph">{photo(ph, alt=alt, width=1536, height=1024, sizes="460px")}</span>
          <span class="wtop__body">
            <b class="wtop__name">{e(m["name"])}</b>
            <span class="wtop__title">{lines_html(m["title"])}</span>
            <span class="wtop__text">{e(m["text"])}</span>
            <span class="wmenu__does">{e("／".join(m["does"]))}</span>
            <span class="wtop__foot"><span class="wfee__price">{"".join(price_num(*p) for p in m["price"])}</span><span class="wmenu__go">{"詳しく見る" if m.get("href") else "相談する"} {ARROW}</span></span>
          </span>
        </a>"""


def link_rows(items):
    """線で区切ったリンクの行：(リンク先, 大きい言葉, 小さい言葉)"""
    rows = "\n".join(f'          <li><a href="{h}" class="wworry__item"><span class="wworry__text">{e(t)}</span><span class="wworry__to">{e(x)}</span>{ARROW}</a></li>' for h, t, x in items)
    return f'        <ul class="wworry__list reveal">\n{rows}\n        </ul>'


def web_menu_sections(key):
    d = WEB_MENU[key]
    menus = {m["id"]: m for m in d["menus"]}
    rows = "\n".join(web_menu_row(key, m) for m in d["menus"][1:])
    sets = "\n".join(f"""          <li class="wset">
            <p class="wset__for">{e(s["for_"])}</p>
            <h3 class="wset__name">{e(s["name"])}</h3>
            <ul class="wset__items">{"".join(f"<li>{e(x)}</li>" for x in s["items"])}</ul>
            <dl class="wset__price">
              <div><dt>はじめに</dt><dd>{money(s["first"])}</dd></div>
              <div><dt>毎月</dt><dd>{money(s["monthly"])}</dd></div>
            </dl>
            <p class="wset__note">{e(s["note"])}</p>
          </li>""" for s in d["sets"])
    return f"""    <section class="section section--soft" id="worries">
      <div class="container wworry">
        <div class="section-head reveal">
          <span class="eyebrow">Find</span>
          <h2 class="section-title">{lines_html("お困りごとから|選ぶ")}</h2>
        </div>
{link_rows([(f"#menu-{i}", w, menus[i]["name"]) for w, i in d["worries"]])}
      </div>
    </section>

    <section class="section" id="menu">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Menu &amp; Price</span>
          <h2 class="section-title">{lines_html(d["title"].replace("、", "、|"))}</h2>
          <p class="wmenu__contract">{e(WEB_CONTRACT_NOTE)}</p>
        </div>
{web_menu_top(key, d["menus"][0])}
        <h3 class="wmenu__sub">{lines_html("やることが決まっている方は、|1つから頼めます")}</h3>
        <div class="wmenu__cols" aria-hidden="true"><span>メニュー</span><span>はじめに</span><span>毎月</span></div>
        <ul class="wmenu">
{rows}
        </ul>
        <p class="wmenu__foot">{e(WEB_PRICE_NOTE)}</p>
      </div>
    </section>

    <section class="section section--soft" id="sets">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Examples</span>
          <h2 class="section-title">{e(d["sets_title"])}</h2>
          <p class="section-lead">金額は税別です。</p>
        </div>
        <ol class="wsets reveal">
{sets}
        </ol>
      </div>
    </section>"""
