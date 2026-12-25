# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページの「悩みと答え」の節の絵（web_short.py が使う）。単独では動かない。見た目は css/service-depth.css。
#
# 決まり（docs/service-pages/design-patterns.md 5章、docs/design-guide.md）
#   ・お客様の目の前にある物（画面・紙・やり取り）を、影のある板として2枚重ねる。人物や建物の絵は使わない
#   ・会社・店・人はすべて架空で「見本」と書く。成果の数字は書かない。同じ画面を2つのページで使わない

def _ln(*w):
    """文字の代わりの線。w は幅（%）"""
    return "".join(f'<i class="tr-ln" style="width: {x}%"></i>' for x in w)


def _troubles():
    est = lambda t: f'<b class="tr-t">{t}</b><p class="tr-s">お見積書</p>{_ln(100, 100, 72)}'
    talk = lambda day, t: f'<p class="tr-s">{day}</p><p class="tr-say">{t}</p>'
    shift = "".join("<tr><th></th>" + "".join(f'<td{" class=" + chr(34) + "on" + chr(34) if (r * 3 + c * 2) % 5 < 3 else ""}></td>' for c in range(6)) + "</tr>" for r in range(3))
    return {
        # キー: (手前の板, 奥の板, 何の見本か, 読み上げ用の説明)
        "search-ads": (f'<p class="tr-q">給湯器 交換</p><ul class="tr-list">{"".join(f"<li><b>広告</b>{_ln(x, 60)}</li>" for x in (88, 74, 92))}</ul><p class="tr-no">御社は出ていません</p>',
                       f'<b class="tr-t">広告費のご請求</b>{_ln(100, 100, 64, 100, 80)}', "架空の会社の検索結果", "広告費の請求書と、自社が出ていない検索結果"),
        "website": (f'<p class="tr-bar"><i></i><i></i><i></i></p><p class="tr-old">ようこそ！<small>最終更新 2009年</small></p><div class="tr-cols"><div>{_ln(90, 90, 90, 90, 90)}</div><div><i class="tr-img"></i>{_ln(100, 100, 70)}</div></div>',
                    f'<p class="tr-old">ようこそ！</p><div class="tr-tiny">{_ln(*[100, 92, 100, 84] * 5)}</div>', "架空の会社の、古いページ", "古いホームページ。スマホでは文字が小さくて読めない"),
        "map": (f'<b class="tr-t">口コミ</b><ul class="tr-list tr-list--face">{"".join(f"<li>{_ln(x, y)}<span>返信なし</span></li>" for x, y in ((96, 60), (80, 90), (92, 44)))}</ul>',
                f'<i class="tr-img"></i><p class="tr-s">写真なし</p>{_ln(80, 50)}', "架空の店の情報", "写真がなく、口コミに返信していない店の情報"),
        "seo": (f'<b class="tr-t">お知らせ</b><ul class="tr-list">{"".join(f"<li><span>{t}</span>{_ln(x)}</li>" for t, x in (("2年前", 86), ("3年前", 70), ("4年前", 92)))}</ul>',
                f'<p class="tr-in">題名を入力<i></i></p>{_ln(0)}', "架空の会社のお知らせ", "2年前で止まったお知らせと、書きかけの記事"),
        "sns-ads": (f'<b class="tr-t">見学会のご予約</b><ul class="tr-list tr-list--time">{"".join(f"<li><b>{t}</b><span>空き</span></li>" for t in ("10:00", "11:00", "13:00", "14:00"))}</ul>',
                    f'{shot("nokiba-top-card", "", 1200, 800)}{_ln(100, 82, 60)}', "架空の工務店の予約表", "見学会のチラシと、空きばかりの予約表"),
        "sns": (f'<p class="tr-me"><i></i><span>最後の投稿<b>3か月前</b></span></p><ul class="tr-grid">{"".join(f"<li{c}></li>" for c in (" class=is-a", " class=is-b", " class=is-c", "", "", "", "", "", ""))}</ul>',
                f'<b class="tr-t">投稿の下書き</b>{_ln(64, 0)}', "架空の店のSNS", "3か月前で投稿が止まったSNSと、書きかけの下書き"),
        "strategy": (est("ホームページ"), f'{est("チラシ")}</div><div class="tr-c">{est("広告")}', "架空の見積書", "ホームページ・広告・チラシの、3枚の見積書"),
        "recruit-plan": (f'<b class="tr-t">来月の勤務表</b><table class="tr-shift">{shift}<tr class="is-no"><th></th><td colspan="6">入る人がいません</td></tr></table>',
                         f'<p class="tr-v">退職願</p>', "架空の会社の勤務表", "退職願と、1人分が空いた勤務表"),
        "recruit-site": (f'<b class="tr-t">求人の一覧</b><ul class="tr-list">{"".join("<li><b>接客スタッフ</b><span>時給1,250円〜</span></li>" for _ in range(3))}</ul>',
                         f'<b class="tr-t">求人票</b>{_ln(100, 100, 100, 60, 100, 40)}', "架空の求人サイト", "同じ内容の求人が並ぶ一覧と、求人票"),
        "recruit-copy": (f'<b class="tr-t">仕事の内容</b><p class="tr-area"><i></i></p><p class="tr-s">0 / 1,000文字</p>',
                         f'<b class="tr-t">求人の下書き</b>{_ln(100, 76, 0)}', "架空の会社の入力画面", "何も書けていない、仕事の内容の入力欄"),
        "recruit-ads": (f'<b class="tr-t">今週の応募</b><p class="tr-zero"><b>0</b>件</p><svg viewBox="0 0 300 60" aria-hidden="true"><path d="M0,58 H300 M0,30 H300 M0,2 H300"/><path class="v" d="M4,56 H296"/></svg>',
                        f'<p class="tr-s">掲載中</p><b class="tr-t">客室係</b>{_ln(100, 82, 100, 40)}', "架空の会社の、求人管理の画面", "掲載中の求人と、応募が0件の管理画面"),
        "recruit-rpo": (talk("9月2日", "面接の日は、いつになりますか？") + talk("9月5日", "ご連絡をお待ちしています。") + '<p class="tr-no">返信していません</p>',
                        f'<p class="tr-v">あとで<br>返信</p>', "架空の応募者とのやり取り", "応募者への返信が、3日止まったやり取り"),
    }


def sv_trouble(key):
    a, b, who, label = TROUBLES[key]
    return fig(f"sv-tr sv-tr--{key}", f'<div class="tr-b">{b}</div><div class="tr-a">{a}</div>', who, label)


TROUBLES = _troubles()
