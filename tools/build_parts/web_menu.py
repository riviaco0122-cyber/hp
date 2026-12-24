# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のメニューと料金のデータと、一覧（web_index.py）と詳しいページ（web_detail.py）で共通の部品。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。
#
# 詳しい内容は、メニューごとのページに置く（web_detail.py・web_detail_menus.py）。どのメニューも href で専用ページへつなぐ。
# 料金の決まり（人の決定 2026-12-23）：ホームページは機能で分けた3プラン（5万円・10万円・20万円〜）、採用ホームページは別のプラン（10万円）。
# そのほかは相場を見て決めた案。広告の手数料20%・相談 月5万円〜・採用代行 月20万円〜は以前から掲載している金額。
# 金額を変えるときは、ここと web_detail.py・web_detail_menus.py を直す（組み合わせ例の合計も手で合わせる）。

WEB_PRICE_NOTE = "金額は税別です。広告費・ドメイン代・撮影費などの実費は別にかかります。作業の前に見積もりをお出しします。ご了承なしに費用が増えることはありません。"
WEB_CONTRACT_NOTE = "毎月の料金がかかるメニューは、1か月から契約できます。解約は、やめたい日の1週間前までにお知らせください。"  # 人の決定 2026-12-23・12-24。違約金は決まるまで書かない

# menus: 先頭は、何をするかを決める上流の相談（「どこから直すか分からない方へ」の答え。title・text・photo・does を持つ）。残りが個別のメニュー。
#        price は (前置き, 数字, 単位) の並び。href は専用ページ。stages は、お客様・応募者の道（web_index.py の WEB_INDEX の road）のどの場面に効くか。
#        voice＝お客様の言葉の一文、scope＝やること（1〜2文。詳しいページの内容の範囲を超えない）。catch は詳しいページの「ほかのメニュー」に出す一言
# sets: 始め方の例。why はその組み合わせを選ぶ理由。items は (場面, メニュー)
WEB_MENU = {
    "marketing": dict(
        menus=[
            dict(id="strategy", stages=("知る", "探す", "確かめる", "連絡する"), name="戦略・ブランドづくり",
                 voice="いろいろ試したが、何が効いているか分からない",
                 scope="強みと来てほしいお客様を整理し、進める順番と予算を計画にまとめます。月1回の打ち合わせで見直します。",
                 title="何から始めるか、|一緒に決めます",
                 text="同じ予算でも、地図から始めたほうがよい会社と、広告から始めたほうがよい会社があります。来てほしいお客様と会社の強みを整理して、進める順番を決めます。",
                 photo=("b-two-talk-sea-window", "窓辺のテーブルで、向かい合って話す二人", 1536, 1024),
                 price=[("相談", "月5", "万円〜")],
                 does=["強みと、来てほしいお客様の整理", "進める順番と予算の計画", "月1回の打ち合わせと改善の提案"],
                 href="service-strategy.html"),
            dict(id="website", stages=("確かめる", "連絡する"), name="ホームページ制作", catch="会社の顔になるページをつくり、公開後も管理します。",
                 voice="ホームページがない。あっても、古いまま",
                 scope="会社の紹介や問い合わせフォームなど、6つのページをつくります。公開したあとの管理も引き受けます。",
                 price=[("新規制作", "5", "万円〜"), ("保守・運用", "月5,000", "円〜")], href="service-website.html"),
            dict(id="map", stages=("探す", "確かめる"), name="Googleマップ対策", catch="近くで探している人に、地図で見つけてもらいます。",
                 voice="地図に出る営業時間や写真が、古いまま",
                 scope="営業時間・写真・説明文を整えます。運用では、お知らせの投稿と、口コミへの返信文の下書きをします。",
                 price=[("初期設定", "3", "万円"), ("運用", "月1", "万円〜")], href="service-map.html"),
            dict(id="seo", stages=("探す",), name="SEO対策・記事づくり", catch="検索で見つかるページを、毎月増やします。",
                 voice="ホームページはあるが、検索から人が来ない",
                 scope="検索される言葉を調べて、記事を月1本つくります。今あるページも直し、毎月報告します。",
                 price=[("運用", "月5", "万円〜")], href="service-seo.html"),
            dict(id="search-ads", stages=("探す",), name="検索広告", catch="今まさに探している人に、検索結果で見つけてもらいます。",
                 voice="早く問い合わせや予約を増やしたい",
                 scope="広告を出す言葉と予算を決めて、広告文をつくり、配信します。毎月、使った金額と問い合わせの数を報告します。",
                 price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-search-ads.html"),
            dict(id="sns-ads", stages=("知る",), name="SNS広告", catch="まだ知らない地域の人に、写真や動画で知ってもらいます。",
                 voice="まだ会社や店を知らない人に、知らせたい",
                 scope="地域や年齢で届ける相手を絞り、画像と文章をつくって配信します。毎月、結果を報告します。",
                 price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-sns-ads.html"),
            dict(id="sns", stages=("知る",), name="SNS運用", catch="投稿の企画から作成まで、続けられる形で代行します。",
                 voice="アカウントをつくったが、投稿が止まっている",
                 scope="投稿の企画、画像と文章の作成、投稿まで引き受けます。毎月、反応を報告します。",
                 price=[("運用", "月10", "万円〜")], href="service-sns.html"),
        ],
        sets=[
            dict(name="まず見つかるようにする", for_="ホームページも地図の情報も整っていない", why="地図で見つけた人が、そのままホームページで中身を確かめられるようにします。",
                 items=[("探す", "Googleマップ対策"), ("確かめる", "ホームページ制作（基本プラン）")],
                 first="8万円", monthly="1万5,000円", note=""),
            dict(name="検索から見つけてもらう", for_="広告だけに頼りたくない", why="地図とホームページを整えたうえで、検索から来る入口になる記事を毎月足していきます。",
                 items=[("探す", "Googleマップ対策"), ("探す", "SEO対策・記事づくり"), ("確かめる", "ホームページ制作（基本プラン）")],
                 first="8万円", monthly="6万5,000円", note=""),
            dict(name="広告で早く見つけてもらう", for_="繁忙期や新サービスに間に合わせたい", why="記事が読まれるようになるのを待たず、いま探している人に広告を届けます。",
                 items=[("探す", "検索広告"), ("確かめる", "ホームページ制作（基本プラン）")],
                 first="5万円", monthly="13万5,000円", note="広告費10万円を含む"),
        ],
    ),
    "recruit": dict(
        menus=[
            dict(id="plan", stages=("知る", "調べる", "決める", "面接・入社"), name="採用戦略・計画づくり",
                 voice="求人にお金をかけているが、合っているか分からない",
                 scope="採りたい人と働く魅力を整理し、募集の時期・方法・予算を計画にまとめます。月1回の打ち合わせで見直します。",
                 title="どんな人に来てほしいか、|一緒に決めます",
                 text="給与や休日だけで比べられると、条件のよい会社にはかないません。来てほしい人と、その人が魅力に感じることを整理して、募集の方法を選びます。",
                 photo=("u-documents-review", "机の上で書類を一緒に確かめる二人の手元", 1600, 1067),
                 price=[("相談", "月5", "万円〜")],
                 does=["採りたい人と、自社で働く魅力の整理", "募集の時期・方法・予算の計画", "月1回の打ち合わせと改善の提案"],
                 href="service-recruit-plan.html"),
            dict(id="site", stages=("調べる",), name="採用ホームページ制作", catch="働く人に選ばれるための、採用専用のホームページをつくります。",
                 voice="求人票だけでは、会社のことが伝わらない",
                 scope="仕事の中身、職場の様子、募集要項、応募フォームなど、6つのページをつくります。公開したあとの管理も引き受けます。",
                 price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")], href="service-recruit-site.html"),
            dict(id="copy", stages=("決める",), name="求人原稿の作成", catch="応募する人が知りたい順に、求人票を書き直します。",
                 voice="何年も同じ求人票を使っている",
                 scope="経営者と現場の方にお話を伺い、求人の題名と本文を書き直します。求人サイトやハローワークで使える形でお渡しします。",
                 price=[("1職種", "3", "万円〜")], href="service-recruit-copy.html"),
            dict(id="jobads", stages=("知る",), name="求人広告・SNS採用広告", catch="求人サイトやInstagramで、働きたい人に届けます。",
                 voice="求人を出しているが、見られていない",
                 scope="職種と地域に合わせて出す場所を選び、広告文と画像をつくって配信します。毎月、応募の数と費用を報告します。",
                 price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-recruit-ads.html"),
            dict(id="rpo", stages=("面接・入社",), name="採用代行", catch="専任の担当者が、採用の実務を引き受けます。",
                 voice="応募が来ても、連絡が遅れてしまう",
                 scope="広告の運用やスカウト、応募者への連絡、面接の日程調整まで引き受けます。面接と採用の判断は、会社にお願いします。",
                 price=[("担当1名", "月20", "万円〜")], href="service-recruit-rpo.html"),
        ],
        sets=[
            dict(name="まず伝わるようにする", for_="求人票だけで募集している", why="求人を見た人に仕事と会社のことが伝わるよう、広告を出す前に整えます。",
                 items=[("調べる", "採用ホームページ制作"), ("決める", "求人原稿の作成（1職種）")],
                 first="13万円", monthly="5,000円", note=""),
            dict(name="応募を増やす", for_="募集を急いでいる", why="原稿とホームページを整えてから、広告で見る人を増やします。",
                 items=[("知る", "求人広告・SNS採用広告"), ("調べる", "採用ホームページ制作"), ("決める", "求人原稿の作成（1職種）")],
                 first="13万円", monthly="13万5,000円", note="広告費10万円を含む"),
            dict(name="採用の実務を任せる", for_="採用担当者がいない", why="求人を出すところから応募者への連絡まで、当社が引き受けます。",
                 items=[("知る", "求人広告・SNS採用広告"), ("面接・入社", "採用代行")],
                 first="0円", monthly="33万円〜", note="広告費10万円を含む"),
        ],
    ),
}


# ---------------------------------------------------------------- 共通の部品

_PRICE_FIRST = {"新規制作", "初期設定", "1職種"}  # はじめに1回だけかかる費用の前置き。ほかは毎月かかる費用


def price_num(pre, num, unit):
    """金額：数字だけを大きく、前置き（月・広告費の）と単位は小さく。縦に並べたとき数字の右端がそろうよう、3つの列に分ける"""
    head, digits = re.match(r"(\D*)(.*)", num).groups()
    return (f'<span class="wprice"><span class="wprice__label">{e(pre)}</span><span class="wprice__val"><span class="wprice__pre">{e(head)}</span>'
            f'<b class="wprice__num">{e(digits)}</b><span class="wprice__unit">{e(unit)}</span></span></span>')


def money(text):
    """「1万5,000円」のような金額：数字だけを大きくする"""
    return re.sub(r"\d[\d,]*", lambda m: f"<b>{m.group(0)}</b>", e(text))


def link_rows(items):
    """線で区切ったリンクの行：(リンク先, 大きい言葉, 小さい言葉)"""
    rows = "\n".join(f'          <li><a href="{h}" class="wworry__item"><span class="wworry__text">{e(t)}</span><span class="wworry__to">{e(x)}</span>{ARROW}</a></li>' for h, t, x in items)
    return f'        <ul class="wworry__list reveal">\n{rows}\n        </ul>'


def proof_bars(items, cls=""):
    """主張を支える数字：名前・値・細い棒。items は (名前, 値, 単位[, "sub"])。sub は比べる相手（薄い棒・小さい数字）。
    棒の長さは、％なら100%、それ以外は最大の値を満杯にする。朱は使わない（朱は相談だけ）"""
    full = 100 if items[0][2] == "％" else max(x[1] for x in items)
    sub = ' class="is-sub"'
    rows = "".join(f'<li{sub if x[3:] else ""}><span class="wproof__name">{e(x[0])}</span><span class="wproof__val"><b>{x[1]}</b>{e(x[2])}</span><span class="wproof__bar" style="--v: {x[1] / full:.3f}"></span></li>' for x in items)
    return f'<ul class="wproof{cls}">{rows}</ul>'


def proof_src(note, src, attrs=""):
    """数字のすぐ下に置く、だれに・いつ聞いた調査かと、出典。省かない"""
    links = "、".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in src)
    return f'<p class="wproof__src"{attrs}>{_keep_numbers(note, whole=True)}</p><details class="wproof__more"><summary>出典</summary><p>{links}</p></details>'


def ask_row(category, text):
    """読んで納得した所に置く相談の入口（一覧と詳しいページで共通）：左に一文、右にボタン"""
    return f'<div class="wask whero__btn"><p>{lines_html(text)}</p><a href="contact.html?category={category}" class="btn">無料で相談する {ARROW}</a></div>'
