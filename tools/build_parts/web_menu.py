# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のメニューと料金のデータと、一覧（web_index.py）と詳しいページ（web_detail.py）で共通の部品。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。
#
# 詳しい内容は、メニューごとのページに置く（web_detail.py・web_detail_menus.py）。どのメニューも href で専用ページへつなぐ。
# 料金の決まり（人の決定 2026-12-23）：ホームページは機能で分けた3プラン（5万円・10万円・20万円〜）、採用ホームページは別のプラン（10万円）。
# そのほかは相場を見て決めた案。広告の手数料20%・計画と打ち合わせ 月5万円〜・採用代行 月20万円〜は以前から掲載している金額。
# 金額を変えるときは、ここと web_detail.py・web_detail_menus.py を直す（組み合わせ例の合計も手で合わせる）。

WEB_PRICE_PROMISE = "作業の前に見積もりをお出しします。ご了承なしに費用が増えることはありません。"
WEB_PRICE_NOTE = "金額は税別です。広告費・ドメイン代・撮影費などの実費は別にかかります。" + WEB_PRICE_PROMISE
WEB_CONTRACT_NOTE = "毎月の料金がかかるメニューは、1か月から契約できます。解約は、やめたい日の1週間前までにお知らせください。"  # 人の決定 2026-12-23・12-24。違約金は決まるまで書かない

# 相談のボタンと、お問い合わせのページの見出しに使う名前（「〜を無料で相談する」「〜のご相談」）
WEB_ASK_NAMES = {
    "marketing": "集客", "strategy": "集客の計画", "website": "ホームページ", "map": "Googleマップ", "seo": "SEO対策", "search-ads": "検索広告", "sns-ads": "SNS広告", "sns": "SNS運用",
    "recruit": "採用", "recruit-plan": "採用の計画", "recruit-site": "採用ホームページ", "recruit-copy": "求人原稿", "recruit-ads": "求人広告", "recruit-rpo": "採用代行",
}

# menus: 先頭は、何をするかを決める上流の相談。残りが個別のメニュー。
#        price は (前置き, 数字, 単位) の並び。href は専用ページ。
#        一覧に出す一言は web_short.py の WEB_SHORT の menu に書く
# sets: 始め方の例。items は (場面, メニュー)
WEB_MENU = {
    "marketing": dict(
        menus=[
            dict(id="strategy", name="戦略・ブランドづくり", price=[("計画と打ち合わせ", "月5", "万円〜")],
                 href="service-strategy.html"),
            dict(id="website", name="ホームページ制作", price=[("新規制作", "5", "万円〜"), ("保守・運用", "月5,000", "円〜")], href="service-website.html"),
            dict(id="map", name="Googleマップ対策", price=[("初期設定", "3", "万円"), ("運用", "月1", "万円〜")], href="service-map.html"),
            dict(id="seo", name="SEO対策・記事づくり", price=[("運用", "月5", "万円〜")], href="service-seo.html"),
            dict(id="search-ads", name="検索広告", price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-search-ads.html"),
            dict(id="sns-ads", name="SNS広告", price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-sns-ads.html"),
            dict(id="sns", name="SNS運用", price=[("運用", "月10", "万円〜")], href="service-sns.html"),
        ],
        sets=[
            dict(name="まず見つかるようにする",
                 items=[("探す", "Googleマップ対策"), ("確かめる", "ホームページ制作（基本プラン）")],
                 first="8万円", monthly="1万5,000円", note=""),
            dict(name="検索から見つけてもらう",
                 items=[("探す", "Googleマップ対策"), ("探す", "SEO対策・記事づくり"), ("確かめる", "ホームページ制作（基本プラン）")],
                 first="8万円", monthly="6万5,000円", note=""),
            dict(name="広告で早く見つけてもらう",
                 items=[("探す", "検索広告"), ("確かめる", "ホームページ制作（基本プラン）")],
                 first="5万円", monthly="13万5,000円", note="広告費10万円を含む"),
        ],
    ),
    "recruit": dict(
        menus=[
            dict(id="plan", name="採用戦略・計画づくり", price=[("計画と打ち合わせ", "月5", "万円〜")],
                 href="service-recruit-plan.html"),
            dict(id="site", name="採用ホームページ制作", price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")], href="service-recruit-site.html"),
            dict(id="copy", name="求人原稿の作成", price=[("1職種", "3", "万円〜")], href="service-recruit-copy.html"),
            dict(id="jobads", name="求人広告・SNS採用広告", price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")], href="service-recruit-ads.html"),
            dict(id="rpo", name="採用代行", price=[("担当1名", "月20", "万円〜")], href="service-recruit-rpo.html"),
        ],
        sets=[
            dict(name="まず伝わるようにする",
                 items=[("調べる", "採用ホームページ制作"), ("決める", "求人原稿の作成（1職種）")],
                 first="13万円", monthly="5,000円", note=""),
            dict(name="応募を増やす",
                 items=[("知る", "求人広告・SNS採用広告"), ("調べる", "採用ホームページ制作"), ("決める", "求人原稿の作成（1職種）")],
                 first="13万円", monthly="13万5,000円", note="広告費10万円を含む"),
            dict(name="採用の実務を任せる",
                 items=[("知る", "求人広告・SNS採用広告"), ("面接・入社", "採用代行")],
                 first="0円", monthly="33万円〜", note="採用代行20万円と、別にかかる広告費10万円・手数料3万円"),
        ],
    ),
}


# ---------------------------------------------------------------- 共通の部品


def price_num(pre, num, unit):
    """金額：数字だけを大きく、前置き（月・広告費の）と単位は小さく。縦に並べたとき数字の右端がそろうよう、3つの列に分ける"""
    head, digits = re.match(r"(\D*)(.*)", num).groups()
    return (f'<span class="wprice"><span class="wprice__label">{e(pre)}</span><span class="wprice__val"><span class="wprice__pre">{e(head)}</span>'
            f'<b class="wprice__num">{e(digits)}</b><span class="wprice__unit">{e(unit)}</span></span></span>')


def money(text):
    """「1万5,000円」のような金額：数字だけを大きくする"""
    return re.sub(r"\d[\d,]*", lambda m: f"<b>{m.group(0)}</b>", e(text))


def proof_src(note, src, attrs=""):
    """数字のすぐ下に置く、だれに・いつ聞いた調査かと、出典。省かない"""
    links = "、".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in src)
    return f'<p class="wproof__src"{attrs}>{_keep_numbers(note, whole=True)}</p><details class="wproof__more"><summary>出典</summary><p>{links}</p></details>'


def ask_href(key):
    """相談の入口の行き先。menu は、お問い合わせのページの見出しと書き出しを、押したボタンに合わせるための印（js/main.js）"""
    parent = key if key in WEB_MENU else WEB_DETAIL[key]["parent"]
    return f"contact.html?category={parent}" + ("" if key == parent else f"&amp;menu={key}")


def ask_btn(key, cls=""):
    """相談のボタン。何の相談かが、ボタンだけで分かるようにする"""
    return f'<a href="{ask_href(key)}" class="btn{cls}">{e(WEB_ASK_NAMES[key])}を無料で相談する {ARROW}</a>'


def ask_row(key, text):
    """読んで納得した所に置く相談の入口（一覧と詳しいページで共通）：左に一文、右にボタン"""
    return f'<div class="wask whero__btn"><p>{lines_html(text)}</p>{ask_btn(key)}</div>'
