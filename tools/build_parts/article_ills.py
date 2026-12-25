# -*- coding: utf-8 -*-
# build.py の一部：記事の共通の部品に立つ人の絵（文字が続く記事の緩衝材）。どの場面を立たせるかは、記事の内容に合わせて決める。
# 単独では動かない（build.py が読み込む）。記事を足したら BY_SLUG に1行足す。

# 場面: (幅, 高さ, 何の場面か)。ファイルは images/illust/top-<場面>.webp
ARTICLE_ILLS = {
    "key": (418, 686, "鍵を渡す"),
    "rest": (391, 686, "夫婦が話す"),
    "linen": (300, 686, "リネンを運ぶ"),
    "plan": (238, 409, "大工と図面を見る"),
    "calc": (140, 403, "電卓で計算する"),
    "papers": (259, 401, "書類を渡す"),
    "laptop": (155, 387, "パソコンで調べる"),
    "travel": (268, 397, "旅行者が地図を見る"),
    "think": (110, 389, "年配の人が考える"),
    "broom": (168, 355, "ほうきで掃く"),
    "camera": (89, 344, "写真を撮る"),
    "welcome": (281, 339, "ゲストを迎える"),
    "family": (208, 355, "きょうだいで話す"),
    "phone": (122, 362, "電話をかける"),
    "deal": (246, 363, "握手をする"),
    "people": (1240, 647, "相談を受ける6人"),
}

# 記事: 「この記事のポイント」に立つ場面 「よくある質問」に立つ場面
ILLS_BY_SLUG = {
    "accommodation-tax": "calc travel",
    "airdna-revenue-simulation": "laptop calc",
    "akiya-3000man-deduction": "family calc",
    "akiya-bank-guide": "papers key",
    "akiya-demolish-or-renovate": "plan think",
    "akiya-holding-costs": "calc think",
    "akiya-inherited-house-to-inn": "family key",
    "akiya-law-kanri-fuzen": "think papers",
    "akiya-lease-types": "deal papers",
    "akiya-minpaku-suitability": "think plan",
    "akiya-utilization-options": "rest think",
    "akiyado-consultation-flow": "phone deal",
    "akiyado-what-we-do": "deal key",
    "case-owner-castle-town-nagaya": "plan travel",
    "case-owner-diy-cottage": "plan rest",
    "case-owner-fishing-port": "deal calc",
    "case-owner-licensed-akiya": "papers welcome",
    "case-owner-pricing-mistake": "calc think",
    "case-owner-rental-side-business": "laptop phone",
    "case-owner-satoyama-airdna": "laptop travel",
    "case-owner-setouchi-cycling": "travel welcome",
    "case-owner-subsidy-akiya": "calc papers",
    "case-rental-house-inn-first-year": "calc linen",
    "cleaning-linen-operations": "broom camera",
    "guest-review-tips": "welcome linen",
    "inherited-house-family-talk": "family papers",
    "inn-kpi-basics": "calc laptop",
    "inn-startup-funding": "calc deal",
    "japan-tourism-market-data": "travel laptop",
    "kaishain-minpaku-fukugyo": "phone calc",
    "kani-shukusho-kyoka-guide": "papers plan",
    "kominka-renovation-points": "plan rest",
    "listing-photo-tips": "camera travel",
    "long-stay-travel-demand": "travel laptop",
    "minpaku-180days-rule": "papers think",
    "minpaku-ai-katsuyou": "laptop phone",
    "minpaku-baikyaku": "deal calc",
    "minpaku-bihin-priority": "linen calc",
    "minpaku-break-even": "calc laptop",
    "minpaku-chintai-start": "papers key",
    "minpaku-fire-safety": "plan papers",
    "minpaku-google-map": "travel laptop",
    "minpaku-guest-question-report": "welcome phone",
    "minpaku-haigyo-todoke": "papers phone",
    "minpaku-hard-truth": "think broom",
    "minpaku-hoken": "papers think",
    "minpaku-homepage-ai": "laptop camera",
    "minpaku-house-guide": "welcome laptop",
    "minpaku-investment-yield": "calc key",
    "minpaku-keiei-senryaku": "think calc",
    "minpaku-kotei-shisanzei": "calc papers",
    "minpaku-management-company": "phone deal",
    "minpaku-mujin-checkin": "travel phone",
    "minpaku-neighbor-rules": "rest phone",
    "minpaku-off-season": "think travel",
    "minpaku-pms": "laptop think",
    "minpaku-remote-operation": "phone broom",
    "minpaku-ryokin-kimekata": "calc travel",
    "minpaku-seisou-daikou-souba": "broom calc",
    "minpaku-setsuzei": "calc papers",
    "minpaku-shukyaku-first-steps": "think camera",
    "minpaku-staff-atsumekata": "deal broom",
    "minpaku-start-steps": "papers plan",
    "minpaku-vs-ryokan-law": "papers think",
    "new-build-vs-used-house-inn": "plan calc",
    "ota-vs-direct-booking": "laptop calc",
    "remote-renovation-tips": "phone plan",
    "shizuoka-yaizu-akiya-inn": "rest plan",
    "small-inn-subsidies": "papers calc",
    "tsunami-advisory-guest-response": "phone welcome",
    "why-minpaku-for-akiya": "travel key",
}

# 表にない新しい記事は、先頭のテーマから選ぶ
ILLS_BY_TOPIC = {
    "sell": "key papers", "lend": "deal rest", "house": "plan think", "start": "papers laptop",
    "money": "calc papers", "operate": "welcome linen", "trend": "travel laptop",
}


def ill(name, place):
    """人の絵1枚。面や線の上の縁に立たせる（枠に入れない）。飾りなので alt は空"""
    w, h, _ = ARTICLE_ILLS[name]
    return f'<img class="aill aill--{place}" src="images/illust/top-{name}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">'


def ill_names(a):
    """その記事の（ポイント, よくある質問）に立つ場面"""
    return (ILLS_BY_SLUG.get(a["slug"]) or ILLS_BY_TOPIC[a["topics"][0]]).split()
