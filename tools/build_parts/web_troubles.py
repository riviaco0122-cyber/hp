# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページの「悩みと答え」の節の絵（web_short.py が使う）。単独では動かない。見た目は css/service-depth.css。
#
# 決まり（docs/service-pages/design-patterns.md 5章、docs/design-guide.md）
#   ・お客様の目の前にある物（画面・紙・やり取り）を、影のある1枚として、人物の手前に1枚重ねる。困っているのがどんな人かは、人物の切り抜き（images/illust/svc-w-*.webp）で見せる。建物の絵は使わない
#   ・会社・店・人はすべて架空で「見本」と書く。成果の数字は書かない。同じ画面を2つのページで使わない

TROUBLES = {
    # キー: (何の見本か, 画面・書類の説明)。画像は images/samples/t-キー.webp（tools/samples/trouble.html）
    "search-ads": ("架空の検索結果", "「給湯器 交換 みどり浜市」の検索結果。広告は3件ともほかの会社で、自社が出ていない"),
    "website": ("架空の会社の、古いページ", "2009年から更新していない、木工所のホームページ"),
    "map": ("架空の店の情報", "喫茶店の口コミの一覧。待ち時間や定休日への質問に、返信がない"),
    "seo": ("架空の会社のお知らせ", "休業のお知らせばかりで、2年前に止まったお知らせの一覧"),
    "sns-ads": ("架空の工務店の予約表", "見学会の予約表。12組の枠のうち、予約は1組だけ"),
    "sns": ("架空の店のSNS", "最後の投稿が3か月前で止まった、茶房のアカウント"),
    "strategy": ("架空の見積書", "ホームページ制作の見積書。合計は税込で107万8,000円"),
    "recruit-plan": ("架空の会社の勤務表", "3月の勤務表。1人分が「未定」で、毎日1人足りない"),
    "recruit-site": ("架空の求人サイト", "「接客」の求人の一覧。時給も文面も同じ求人が並んでいる"),
    "recruit-copy": ("架空の会社の入力画面", "求人の作成画面。仕事の内容の欄が、0文字のまま"),
    "recruit-ads": ("架空の会社の、求人管理の画面", "掲載から21日たっても、応募が0件の求人の管理画面"),
    "recruit-rpo": ("架空の応募者とのやり取り", "応募者から3通届いて、一度も返信していないやり取り"),
}


# 人物の切り抜きの大きさ。絵柄はアキヤドのトップと同じ（輪郭線のない面の絵。docs/photo-credits.md）
#   w- 困っている人（悩みの節）／g- うまくいった場面（相談の帯）／c-・r- 戦略の分析の図
PEOPLE = {'c-carpenter': (288, 553), 'c-couple': (398, 546), 'c-customers': (473, 560), 'c-other': (271, 545), 'c-planners': (466, 560), 'c-strategists': (427, 560), 'g-map': (339, 405), 'g-marketing': (1149, 600), 'g-recruit-ads': (429, 481), 'g-recruit-copy': (455, 506), 'g-recruit-plan': (394, 407), 'g-recruit-rpo': (465, 504), 'g-recruit-site': (222, 381), 'g-recruit': (1080, 600), 'g-search-ads': (275, 397), 'g-seo': (379, 402), 'g-sns-ads': (450, 397), 'g-sns': (203, 379), 'g-strategy': (354, 560), 'g-website': (298, 403), 'r-other': (201, 560), 'r-pair': (403, 560), 'r-seeker': (225, 560), 'w-map': (284, 560), 'w-recruit-ads': (395, 560), 'w-recruit-copy': (329, 560), 'w-recruit-plan': (274, 560), 'w-recruit-rpo': (286, 560), 'w-recruit-site': (272, 560), 'w-search-ads': (244, 560), 'w-seo': (267, 560), 'w-sns-ads': (243, 560), 'w-sns': (290, 560), 'w-strategy': (280, 560), 'w-website': (267, 560)}


def person(name, cls=""):
    w, h = PEOPLE[name]
    return f'<img class="svc-p{" " + cls if cls else ""}" src="images/illust/svc-{name}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">'


def sv_trouble(key):
    who, alt = TROUBLES[key]
    return fig(f"sv-tr sv-tr--{key}", f'<div class="tr-set">{person("w-" + key)}{shot("t-" + key, alt)}</div>', who)
