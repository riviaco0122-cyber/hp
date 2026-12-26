# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のページの絵（web_short.py が使う）。単独では動かない。
#
# 言葉で説明していたことを、見れば分かる絵に置き換える（docs/service-pages/scoring.md 1-3c）。灰色の線や四角で画面・書類の代わりにしない。tools/samples/ の見本を撮った画像を使う。
#   ・sv_pic(名前)：お客様が見る画面、届くもの、作業の場面。隣に必ず名前があるので、読み上げには出さない
#   ・店と会社はすべて架空の見本。成果の数字は描かない
# 色は css/service.css の .sv-pic で決める（k=生成り g=濃い緑 l=薄い緑 s=朱）。

# 名前: (見本の画像, 置き方, 切り取る位置)。置き方は is-f＝面いっぱい（写真・地図・画面）、is-s＝縦長の画面、is-d＝横長の書類や画面
SV_PIC = {
    # お客様の場面（知る・探す・確かめる）と、応募者の場面（知る・調べる・決める）
    "know": ("d-feed", "is-s", ""), "find": ("m-town", "is-f", "82% 60%"), "check": ("hirune-top-sp", "is-s", ""),
    "j-know": ("d-jobs", "is-s", ""), "j-decide": ("d-job-before", "is-s", ""),
    # 集客のメニューで届くもの
    "strategy": ("p-sum", "is-d", ""), "website": ("nokiba-top-pc", "is-d", ""), "map": ("m-after", "is-s", ""), "seo": ("d-article", "is-s", ""),
    "search-ads": ("d-serp", "is-s", ""), "sns-ads": ("d-ad", "is-s", ""), "sns": ("d-feed", "is-f", "50% 78%"),
    # 採用のメニューで届くもの
    "plan": ("h-sum", "is-d", ""), "site": ("minamo-top-sp", "is-s", ""), "jobads": ("d-jobsite", "is-s", ""), "rpo": ("d-week", "is-d", ""),
}


def sv_pic(name):
    """小さな絵。隣に必ず名前があるので、読み上げには出さない。o- で始まる名前は立体の物（images/illust/object-*.webp。作り方は docs/design-guide.md）、ほかは見本の画面・書類そのもの"""
    if name.startswith("o-"):
        return f'<span class="sv-pic sv-obj"><img src="images/illust/object-{name[2:]}.webp" alt="" width="640" height="640" loading="lazy" decoding="async"></span>'
    src, how, pos = SV_PIC[name]
    w, h = sample_size(src)
    return f'<span class="sv-pic {how}"><img src="images/samples/{src}.webp" alt="" width="{w}" height="{h}"{f" style={chr(34)}object-position: {pos}{chr(34)}" if pos else ""} loading="lazy" decoding="async"></span>'


