# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページの「悩みと答え」の節の絵（web_short.py が使う）。単独では動かない。見た目は css/service-depth.css。
#
# 決まり（docs/service-pages/design-patterns.md 5章、docs/design-guide.md）
#   ・お客様の目の前にある物（画面・紙・やり取り）を、影のある板として、人物の手前に1枚重ねる。困っているのがどんな人かは、人物の切り抜き（images/illust/svc-w-*.webp）で見せる。建物の絵は使わない
#   ・会社・店・人はすべて架空で「見本」と書く。成果の数字は書かない。同じ画面を2つのページで使わない

def _ln(*w):
    """文字の代わりの線。w は幅（%）"""
    return "".join(f'<i class="tr-ln" style="width: {x}%"></i>' for x in w)


def _troubles():
    est = lambda t: f'<b class="tr-t">{t}</b><p class="tr-s">お見積書</p>{_ln(100, 100, 72)}'
    talk = lambda day, t: f'<p class="tr-s">{day}</p><p class="tr-say">{t}</p>'
    shift = "".join("<tr><th></th>" + "".join(f'<td{" class=" + chr(34) + "on" + chr(34) if (r * 3 + c * 2) % 5 < 3 else ""}></td>' for c in range(6)) + "</tr>" for r in range(3))
    return {
        # キー: (手前の板, 何の見本か, 読み上げ用の説明)
        "search-ads": (f'<p class="tr-q">給湯器 交換</p><ul class="tr-list">{"".join(f"<li><b>広告</b>{_ln(x, 60)}</li>" for x in (88, 74, 92))}</ul><p class="tr-no">御社は出ていません</p>', "架空の会社の検索結果", "自社が出ていない検索結果と、電話を待つ設備会社の人"),
        "website": (f'<p class="tr-bar"><i></i><i></i><i></i></p><p class="tr-old">ようこそ！<small>最終更新 2009年</small></p><div class="tr-cols"><div>{_ln(90, 90, 90, 90, 90)}</div><div><i class="tr-img"></i>{_ln(100, 100, 70)}</div></div>', "架空の会社の、古いページ", "2009年から更新していないホームページと、それを見て困る工房の人"),
        "map": (f'<b class="tr-t">口コミ</b><ul class="tr-list tr-list--face">{"".join(f"<li>{_ln(x, y)}<span>返信なし</span></li>" for x, y in ((96, 60), (80, 90), (92, 44)))}</ul>', "架空の店の情報", "返信していない口コミと、スマホを見て困る喫茶店の人"),
        "seo": (f'<b class="tr-t">お知らせ</b><ul class="tr-list">{"".join(f"<li><span>{t}</span>{_ln(x)}</li>" for t, x in (("2年前", 86), ("3年前", 70), ("4年前", 92)))}</ul>', "架空の会社のお知らせ", "2年前で止まったお知らせと、書くことに迷う人"),
        "sns-ads": (f'<b class="tr-t">見学会のご予約</b><ul class="tr-list tr-list--time">{"".join(f"<li><b>{t}</b><span>空き</span></li>" for t in ("10:00", "11:00", "13:00", "14:00"))}</ul>', "架空の工務店の予約表", "空きばかりの見学会の予約表と、来る人を待つ担当者"),
        "sns": (f'<p class="tr-me"><i></i><span>最後の投稿<b>3か月前</b></span></p><ul class="tr-grid">{"".join(f"<li{c}></li>" for c in (" class=is-a", " class=is-b", " class=is-c", "", "", "", "", "", ""))}</ul>', "架空の店のSNS", "3か月前で投稿が止まったSNSと、写真を選べずにいる人"),
        "strategy": (est("ホームページ"), "架空の見積書", "ホームページの見積書を前に考える、工務店の代表"),
        "recruit-plan": (f'<b class="tr-t">来月の勤務表</b><table class="tr-shift">{shift}<tr class="is-no"><th></th><td colspan="6">入る人がいません</td></tr></table>', "架空の会社の勤務表", "1人分が空いた勤務表と、たたんだ前掛けを見る店主"),
        "recruit-site": (f'<b class="tr-t">求人の一覧</b><ul class="tr-list">{"".join("<li><b>接客スタッフ</b><span>時給1,250円〜</span></li>" for _ in range(3))}</ul>', "架空の求人サイト", "同じ内容の求人が並ぶ一覧と、違いが分からず迷う人"),
        "recruit-copy": (f'<b class="tr-t">仕事の内容</b><p class="tr-area"><i></i></p><p class="tr-s">0 / 1,000文字</p>', "架空の会社の入力画面", "何も書けていない仕事の内容の入力欄と、悩む施設長"),
        "recruit-ads": (f'<b class="tr-t">今週の応募</b><p class="tr-zero"><b>0</b>件</p><svg viewBox="0 0 300 60" aria-hidden="true"><path d="M0,58 H300 M0,30 H300 M0,2 H300"/><path class="v" d="M4,56 H296"/></svg>', "架空の会社の、求人管理の画面", "応募が0件の管理画面と、肩を落とす工場長"),
        "recruit-rpo": (talk("9月2日", "面接の日は、いつになりますか？") + talk("9月5日", "ご連絡をお待ちしています。") + '<p class="tr-no">返信していません</p>', "架空の応募者とのやり取り", "応募者への返信が3日止まったやり取りと、手がふさがった担当者"),
    }


# 人物の切り抜きの大きさ。絵柄はアキヤドのトップと同じ（輪郭線のない面の絵。docs/photo-credits.md）
#   w- 困っている人（悩みの節）／g- うまくいった場面（相談の帯）／c-・r- 戦略の分析の図
PEOPLE = {'c-carpenter': (288, 553), 'c-couple': (398, 546), 'c-customers': (473, 560), 'c-other': (271, 545), 'c-planners': (466, 560), 'c-strategists': (427, 560), 'g-map': (339, 405), 'g-marketing': (1149, 600), 'g-recruit-ads': (429, 481), 'g-recruit-copy': (455, 506), 'g-recruit-plan': (394, 407), 'g-recruit-rpo': (465, 504), 'g-recruit-site': (222, 381), 'g-recruit': (1080, 600), 'g-search-ads': (275, 397), 'g-seo': (379, 402), 'g-sns-ads': (450, 397), 'g-sns': (203, 379), 'g-strategy': (354, 560), 'g-website': (298, 403), 'r-other': (201, 560), 'r-pair': (403, 560), 'r-seeker': (225, 560), 'w-map': (284, 560), 'w-recruit-ads': (395, 560), 'w-recruit-copy': (329, 560), 'w-recruit-plan': (274, 560), 'w-recruit-rpo': (286, 560), 'w-recruit-site': (272, 560), 'w-search-ads': (244, 560), 'w-seo': (267, 560), 'w-sns-ads': (243, 560), 'w-sns': (290, 560), 'w-strategy': (280, 560), 'w-website': (267, 560)}


def person(name, cls=""):
    w, h = PEOPLE[name]
    return f'<img class="svc-p{" " + cls if cls else ""}" src="images/illust/svc-{name}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">'


def sv_trouble(key):
    a, who, label = TROUBLES[key]
    return fig(f"sv-tr sv-tr--{key}", f'<div class="tr-set">{person("w-" + key)}<div class="tr-a">{a}</div></div>', who, label)


TROUBLES = _troubles()
