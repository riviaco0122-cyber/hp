# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のページの絵（web_short.py が使う）。単独では動かない。
#
# 言葉で説明していたことを、見れば分かる絵に置き換える（docs/service-pages/scoring.md 1-3c）。
#   ・sv_pic(名前)：お客様が見る画面、届くもの、作業の場面。隣に必ず名前があるので、読み上げには出さない
#   ・店と会社はすべて架空の見本。成果の数字は描かない
# 色は css/service.css の .sv-pic で決める（k=生成り g=濃い緑 l=薄い緑 w=白 i=墨 s=朱 m=薄い灰）。

def _r(x, y, w, h, c, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{f" rx={chr(34)}{r}{chr(34)}" if r else ""} class="{c}"/>'


def _img(src, x, y, w, h, vw, vh, crop=None):
    """画像を枠に切り取って置く。crop＝元の画像のうち見せる範囲（x y 幅 高さ）"""
    box = crop or (0, 0, vw, vh)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{" ".join(map(str, box))}" preserveAspectRatio="xMidYMin slice"><image href="images/samples/{src}.webp" width="{vw}" height="{vh}"/></svg>'


def _phone(x, y, w, h, inner):
    return _r(x, y, w, h, "i", 16) + f'<svg x="{x + 6}" y="{y + 10}" width="{w - 12}" height="{h - 10}" viewBox="0 0 {w - 12} {h - 10}">{inner}</svg>'


def _pin(x, y, k, c, dot="w"):
    return f'<path transform="translate({x} {y}) scale({k})" class="{c}" d="M0,0 C-4,-9 -12,-14 -12,-23 A12,12 0 1 1 12,-23 C12,-14 4,-9 0,0 Z"/><circle cx="{x}" cy="{y - 23 * k}" r="{4.5 * k}" class="{dot}"/>'


def _lens(x, y, k=1):
    return f'<g class="ln" transform="translate({x} {y}) scale({k})"><circle r="6"/><path d="M4.5,4.5 L10,10"/></g>'


def _streets(w, h):
    return (f'<rect width="{w}" height="{h}" class="map"/><path class="rv" d="M-10,{h * .2} C{w * .3},{h * .1} {w * .32},{h * .55} {w * .62},{h * .5} S{w * .9},{h * .8} {w + 10},{h * .74}"/>'
            f'<path class="rd" d="M{w * .18},-5 V{h + 5} M-5,{h * .72} L{w + 5},{h * .38} M{w * .72},-5 L{w * .58},{h + 5} M-5,{h * .34} H{w + 5}"/>')


_CAFE = ("hirune-top-sp", 780, 1240)


def _pics():
    feed = (_r(0, 0, 138, 250, "w") + '<circle cx="16" cy="20" r="8" class="s"/>' + _r(30, 13, 50, 5, "i") + _r(30, 23, 30, 4, "m")
            + _img(_CAFE[0], 0, 38, 138, 150, 780, 1240, (30, 30, 720, 780)) + _r(0, 188, 138, 26, "g") + '<text x="12" y="206" class="t tw">お店を見る</text>')
    near = (_streets(138, 250) + _pin(30, 78, .8, "mm") + _pin(112, 66, .8, "mm") + _pin(76, 148, 1.5, "s")
            + _r(10, 12, 118, 24, "w", 12) + _lens(24, 22, .7) + '<text x="38" y="29" class="t">喫茶 近く</text>' + _r(8, 168, 122, 72, "w", 5)
            + _img(_CAFE[0], 14, 174, 40, 40, 780, 1240, (60, 200, 640, 640)) + '<text x="62" y="190" class="t">ひるね舟</text>' + _r(62, 198, 52, 5, "m"))
    site = _img(_CAFE[0], 0, 0, 138, 250, 780, 1240)
    call = (_r(0, 0, 138, 250, "k") + '<text x="69" y="44" class="t c">ひるね舟</text>' + '<circle cx="69" cy="104" r="34" class="g"/>'
            '<path class="tel" transform="translate(51 86)" d="M8,2 L13,1 L17,11 L12,15 C14,20 17,23 22,25 L26,20 L35,24 L34,30 C33,34 29,36 24,35 C12,32 3,22 1,11 C0,6 3,3 8,2 Z"/>'
            + _r(16, 164, 106, 32, "s", 16) + '<text x="69" y="185" class="t tw c">予約する</text>')
    doc = lambda x, y, n, w: "".join(_r(x, y + i * 13, w - (i == n - 1) * w * .4, 5, "m") for i in range(n))
    card = lambda y, c, t="": _r(56, y, 208, 58, "w") + (f'<text x="70" y="{y + 25}" class="t ts">広告</text>' + _r(104, y + 16, 60, 6, "m") + _r(70, y + 34, 140, 9, "bl") if c else _r(70, y + 16, 60, 5, "m") + _r(70, y + 32, 120, 7, "m"))
    inn = lambda x, y, w, h, crop=(0, 120, 780, 780): _img("minamo-top-sp", x, y, w, h, 780, 1520, crop)
    win = lambda x, y, w, h, inner: _r(x, y, w, h, "w", 4) + _r(x, y, w, 14, "mm", 4) + inner
    week = [(0, 0, 1, "g"), (0, 2, 1, "g"), (1, 1, 1, "g"), (1, 3, 1, "s"), (2, 0, 2, "g"), (3, 2, 2, "s"), (4, 0, 1, "g"), (4, 3, 1, "g")]
    return {
        # お客様の4つの場面（知る・探す・確かめる・連絡する）。場面ごとに形を変える
        "know": ("l", _phone(85, 30, 150, 260, feed)),
        "find": ("k", _streets(320, 260) + _pin(66, 118, 1.3, "mm") + _pin(262, 112, 1.3, "mm") + _pin(230, 226, 1.1, "mm") + _pin(150, 204, 2.8, "s") + _r(24, 22, 272, 42, "w", 21) + _lens(50, 42, 1.1) + '<text x="70" y="50" class="t tb">近くの喫茶店</text>'),
        "check": ("g", win(20, 40, 134, 188, _img(_CAFE[0], 20, 54, 134, 174, 780, 1240, (0, 0, 780, 1013))) + win(166, 40, 134, 188, _r(178, 68, 110, 60, "m") + _r(178, 140, 80, 8, "m") + _r(178, 156, 110, 5, "m") + _r(178, 168, 96, 5, "m") + _r(178, 180, 60, 5, "m"))
                  + '<circle cx="140" cy="216" r="22" class="s"/><path class="ck" d="M130,216 l8,8 l13,-16"/>'),
        "call": ("s", '<path class="tel" transform="translate(62 62) scale(3.7)" d="M8,2 L13,1 L17,11 L12,15 C14,20 17,23 22,25 L26,20 L35,24 L34,30 C33,34 29,36 24,35 C12,32 3,22 1,11 C0,6 3,3 8,2 Z"/><path class="wv" d="M188,74 a44,44 0 0 1 44,44 M188,48 a70,70 0 0 1 70,70 M188,22 a96,96 0 0 1 96,96"/>'),
        # 応募者の4つの場面（知る・調べる・決める・面接と入社）
        "j-know": ("l", _phone(85, 30, 150, 260, inn(0, 0, 138, 168) + _r(0, 168, 138, 82, "w") + '<text x="12" y="190" class="t ts">客室係を募集</text>' + _r(12, 200, 96, 5, "m") + _r(12, 214, 114, 24, "g") + '<text x="69" y="230" class="t tw c">仕事を見る</text>')),
        "j-check": ("g", _r(26, 38, 268, 172, "i", 8) + _img("minamo-top-pc", 34, 46, 252, 156, 1440, 900) + '<path class="i" d="M4,210 H316 L304,224 H16 Z"/>' + _r(4, 210, 312, 5, "mm")),
        "j-decide": ("k", '<g transform="rotate(-5 110 130)">' + _r(46, 34, 128, 180, "w") + doc(62, 56, 9, 96) + '</g><g transform="rotate(4 210 140)">' + _r(146, 46, 134, 190, "w") + inn(158, 58, 110, 70) + _r(158, 140, 90, 9, "i") + doc(158, 160, 4, 110) + '</g><circle cx="270" cy="214" r="24" class="s"/><path class="ck" d="M259,214 l9,9 l14,-18"/>'),
        "j-meet": ("s", _r(20, 178, 280, 10, "w") + _r(60, 188, 10, 82, "w") + _r(250, 188, 10, 82, "w") + "".join(f'<circle cx="{x}" cy="86" r="27" class="{c}"/><path class="{c}" d="M{x - 44},178 v-22 a44,40 0 0 1 88,0 v22 Z"/>' for x, c in ((88, "g"), (232, "k"))) + _r(142, 158, 36, 20, "k")),
        # 届くもの
        "strategy": ("k", _r(44, 30, 232, 200, "w") + "".join(_r(66 + i * 34, 52, 20, 5, "m") for i in range(6)) + _r(66, 78, 70, 24, "g") + _r(100, 114, 154, 24, "lg") + _r(168, 150, 86, 24, "s") + _r(66, 192, 90, 7, "i") + _r(66, 206, 60, 5, "m")),
        "website": ("l", _r(34, 34, 252, 180, "i", 8) + _img("nokiba-top-card", 42, 42, 236, 158, 1200, 800) + '<path class="i" d="M12,214 H308 L296,226 H24 Z"/>'),
        "map": ("k", _streets(320, 260) + _pin(78, 92, 1.2, "mm") + _pin(246, 84, 1.2, "mm") + _pin(164, 160, 2.6, "s") + _r(60, 182, 200, 56, "w", 5) + _r(76, 200, 90, 8, "i") + _r(76, 216, 130, 5, "m")),
        "seo": ("g", _r(74, 26, 172, 240, "w") + _r(92, 48, 136, 10, "i") + _r(92, 64, 90, 10, "i") + _img("hirune-top-pc", 92, 88, 136, 76, 1440, 900, (40, 40, 1000, 560)) + doc(92, 180, 6, 136)),
        "search-ads": ("k", _r(40, 28, 240, 40, "w", 20) + _lens(66, 46, 1.1) + '<text x="86" y="54" class="t tb">給湯器 お湯が出ない</text>' + _r(50, 82, 220, 70, "s") + card(88, True) + card(166, False) + card(232, False)),
        "sns-ads": ("l", _phone(88, 24, 144, 260, _img("minamo-top-sp", 0, 0, 132, 250, 780, 1520, (0, 120, 540, 780)) + '<circle cx="66" cy="98" r="24" class="w"/><path class="s" d="M58,85 L80,98 L58,111 Z"/>' + _r(0, 196, 132, 30, "g") + '<text x="66" y="216" class="t tw c">見学会のご案内</text>')),
        "sns": ("k", "".join(_r(58 + i % 3 * 70, 28 + i // 3 * 70, 64, 64, c) for i, c in enumerate(["g", "", "lg", "", "s", "", "lg", "", "g"]) if c)
                + _img(_CAFE[0], 128, 28, 64, 64, 780, 1240, (60, 560, 400, 400)) + _img(_CAFE[0], 58, 98, 64, 64, 780, 1240, (60, 200, 400, 400)) + _img("nokiba-top-card", 198, 98, 64, 64, 1200, 800, (500, 0, 500, 500)) + _img("minamo-top-sp", 128, 168, 64, 64, 780, 1520, (380, 900, 400, 400))),
        # 採用のメニューで届くもの
        "plan": ("k", "".join(_r(34 + i * 44, 34, 34, 5, "mm") for i in range(6)) + _r(34, 58, 78, 30, "lg") + _r(78, 98, 78, 30, "lg") + _r(122, 138, 122, 30, "g") + _pin(271, 212, 2.2, "s") + '<path class="ul" d="M250,196 H40 m0,0 l14,-9 m-14,9 l14,9"/>' + '<text x="271" y="238" class="t tb c">入社</text>'),
        "site": ("g", _phone(38, 30, 118, 250, inn(0, 0, 106, 240, (0, 0, 780, 1520))) + _phone(172, 56, 118, 250, _img("minamo-work-sp", 0, 0, 106, 240, 780, 1520))),
        "copy": ("l", _r(66, 22, 188, 250, "w") + _r(84, 42, 120, 9, "m") + '<path class="ul" d="M80,46 h130"/><text x="84" y="80" class="t tb">16時半に</text><text x="84" y="104" class="t tb">終わります</text>' + _r(84, 122, 152, 60, "k") + "".join(_r(96 + i * 28, 136, 20, 32, "g" if i < 4 else "of") for i in range(5)) + doc(84, 204, 5, 152) + '<g transform="translate(60 40)"><path class="pen" d="M176,150 L246,54 L268,70 L198,166 L172,176 Z"/><path class="i" d="M174,163 L172,176 L185,171 Z"/></g>'),
        "jobads": ("k", _phone(28, 34, 126, 250, inn(0, 0, 114, 150) + _r(0, 150, 114, 90, "w") + '<text x="10" y="172" class="t">客室係を募集</text>' + _r(10, 184, 94, 24, "g")) + "".join(_r(172, 40 + i * 70, 122, 58, "w" if i != 1 else "s") + _r(184, 54 + i * 70, 74, 8, "i" if i != 1 else "w") + _r(184, 72 + i * 70, 96, 5, "m") for i in range(3))),
        "rpo": ("w", "".join(_r(20 + d * 57, 20, 51, 10, "mm") for d in range(5)) + "".join(_r(20 + d * 57, 38 + h * 52, 51, n * 52 - 6, c, 2) for d, h, n, c in week) + "".join(_r(20 + d * 57, 38 + h * 52, 51, 46, "k", 2) for d in range(5) for h in range(4) if not any(d == a and h in range(b, b + n) for a, b, n, _ in week))),
        # SEO・計画の作業
        "ask": ("k", _r(40, 40, 240, 44, "w", 22) + _lens(66, 60, 1.1) + '<text x="88" y="69" class="t tb">古い家 寒い</text>' + "".join(_r(62, 100 + i * 42, 196, 32, "w") + _r(76, 112 + i * 42, w, 8, "m") for i, w in enumerate((150, 110, 134)))),
        "fix": ("l", '<g transform="rotate(-6 110 130)">' + _r(44, 40, 134, 176, "of") + doc(60, 62, 9, 100) + "</g>" + _r(142, 56, 142, 186, "w") + _r(158, 74, 100, 10, "i") + _img("nokiba-top-card", 158, 94, 110, 66, 1200, 800) + doc(158, 174, 4, 110) + '<path class="ul" d="M154,90 h112"/>'),
        "who": ("g", "".join(f'<circle cx="{40 + i % 6 * 48}" cy="{52 + i // 6 * 78}" r="14" class="{c}"/><path class="{c}" d="M{18 + i % 6 * 48},{98 + i // 6 * 78} v-8 a22,20 0 0 1 44,0 v8 Z"/>' for i in range(18) for c in ["s" if i in (8, 9) else "mm"])),
        "meet": ("k", _r(56, 30, 208, 206, "w") + _r(56, 30, 208, 36, "g") + "".join(_r(72 + i % 6 * 30, 82 + i // 6 * 36, 22, 26, "s" if i == 14 else "k") for i in range(24))),
        "write-plan": ("l", _r(40, 60, 170, 170, "w") + doc(60, 84, 8, 130) + _r(120, 30, 164, 74, "s", 6) + '<path class="s" d="M150,100 l-10,26 l34,-26 Z"/><text x="202" y="63" class="t tb tw c">選ばれる</text><text x="202" y="87" class="t tb tw c">理由</text>'),
        "write-job": ("l", _r(40, 60, 170, 170, "w") + doc(60, 84, 8, 130) + _r(120, 30, 164, 74, "s", 6) + '<path class="s" d="M150,100 l-10,26 l34,-26 Z"/><text x="202" y="63" class="t tb tw c">働く</text><text x="202" y="87" class="t tb tw c">魅力</text>'),
        # 投稿・求人・応募者への連絡の作業
        "fix-sns": ("l", '<g transform="rotate(-7 100 130)">' + _r(28, 50, 130, 150, "w") + _img("nokiba-top-card", 38, 60, 110, 110, 1200, 800, (500, 0, 500, 500)) + "</g>" + _r(166, 34, 126, 196, "w") + _img("nokiba-top-card", 166, 34, 126, 126, 1200, 800, (560, 60, 380, 380)) + _r(180, 174, 96, 8, "i") + doc(180, 192, 2, 96) + '<path class="ul" d="M150,216 q10,20 30,8"/>'),
        "hear": ("g", "".join(f'<circle cx="{x}" cy="150" r="30" class="{c}"/><path class="{c}" d="M{x - 50},262 v-24 a50,46 0 0 1 100,0 v24 Z"/>' for x, c in ((82, "lg"), (238, "k"))) + _r(24, 34, 124, 66, "w", 8) + '<path class="w" d="M72,98 l10,18 l10,-18 Z"/>' + doc(40, 54, 3, 92) + _r(172, 34, 124, 66, "w", 8) + '<path class="w" d="M228,98 l10,18 l10,-18 Z"/>' + doc(188, 54, 3, 92)),
        "choose": ("k", "".join(_img("minamo-top-sp", 34 + i * 88, 74, 76, 100, 780, 1520, c) for i, c in enumerate(((0, 160, 420, 560), (380, 860, 380, 380), (250, 1396, 94, 124)))) + '<rect x="118" y="70" width="84" height="108" class="fr"/><circle cx="202" cy="70" r="17" class="s"/><path class="ck" d="M194,70 l6,6 l10,-12"/>'),
        "post": ("l", _r(38, 40, 104, 150, "w") + _r(54, 58, 60, 8, "i") + doc(54, 78, 7, 72) + '<path class="ul" d="M150,116 h38 m0,0 l-12,-9 m12,9 l-12,9"/>' + "".join(_r(200, 34 + i * 66, 92, 52, c, 4) + f'<text x="246" y="{65 + i * 66}" class="t ts c{" tw" if c != "w" else ""}">{t}</text>' for i, (t, c) in enumerate((("求人サイト", "g"), ("ハローワーク", "w"), ("自社のページ", "g"))))),
        "j-write": ("g", _r(82, 24, 156, 236, "w") + inn(82, 24, 156, 140) + _r(82, 116, 156, 48, "s") + '<text x="160" y="146" class="t tb tw c">昼から、夜まで</text>' + doc(98, 182, 3, 124) + _r(98, 224, 124, 22, "g")),
        "scout": ("l", "".join(_r(30 + i % 3 * 92, 36 + i // 3 * 100, 78, 86, "w" if i != 4 else "s", 4) + f'<circle cx="{69 + i % 3 * 92}" cy="{66 + i // 3 * 100}" r="13" class="{"lg" if i != 4 else "w"}"/>' + _r(46 + i % 3 * 92, 90 + i // 3 * 100, 46, 6, "m") + _r(46 + i % 3 * 92, 102 + i // 3 * 100, 32, 6, "m") for i in range(6))),
        "reply": ("k", _r(30, 38, 176, 62, "w", 10) + doc(48, 58, 2, 136) + _r(102, 118, 190, 100, "g", 10) + '<text x="122" y="148" class="t ts tw">ご応募ありがとう</text><text x="122" y="168" class="t ts tw">ございます</text>' + _r(122, 184, 120, 5, "lg") + _r(122, 196, 84, 5, "lg")),
        # 検索広告の作業
        "pick": ("k", "".join(_r(50, 34 + i * 68, 220, 50, "w" if on else "of", 25) + f'<text x="112" y="{65 + i * 68}" class="t tb{"" if on else " to"}">{t}</text>' + (f'<circle cx="80" cy="{59 + i * 68}" r="13" class="g"/><path class="ck" d="M74,{59 + i * 68} l5,5 l8,-10"/>' if on else f'<path class="xx" d="M74,{53 + i * 68} l12,12 m0,-12 l-12,12"/>') for i, (t, on) in enumerate([("給湯器 修理", 1), ("給湯器 中古", 0), ("水漏れ 修理", 1)]))),
        "write": ("g", _r(48, 46, 224, 168, "w") + '<text x="66" y="78" class="t ts">広告</text>' + '<text x="66" y="112" class="t tl">お湯が出ない</text><text x="66" y="150" class="t tl">ときの修理</text>' + _r(66, 176, 90, 6, "m") + _r(66, 190, 60, 6, "m")
                  + '<path class="ul" d="M66,121 q34,6 68,0 t68,0"/><g transform="translate(34 28)"><path class="pen" d="M176,150 L262,34 L284,50 L198,166 L172,176 Z"/><path class="i" d="M174,163 L172,176 L185,171 Z"/></g>'),
        "set": ("l", _streets(320, 260) + '<circle cx="160" cy="116" r="82" class="rg"/>' + _pin(160, 128, 1.6, "s") + _r(54, 212, 212, 34, "w", 17) + _r(76, 227, 168, 4, "m") + _r(76, 227, 96, 4, "g") + '<circle cx="172" cy="229" r="10" class="g"/>'),
        "report": ("k", _r(58, 26, 204, 246, "w") + _r(80, 48, 80, 9, "i") + "".join(_r(80 + i * 28, 160 - h, 18, h, c) for i, (h, c) in enumerate([(34, "lg"), (52, "lg"), (46, "lg"), (70, "lg"), (62, "lg"), (82, "g")])) + _r(80, 160, 160, 2, "i") + doc(80, 180, 4, 160) + '<path class="ul" d="M80,238 q20,5 40,0 t40,0"/>'),
    }


def sv_pic(name):
    """絵。o- で始まる名前は立体の物（images/illust/object-*.webp。作り方は docs/design-guide.md）、ほかは画面・紙の重なり"""
    if name.startswith("o-"):
        return f'<span class="sv-pic sv-obj"><img src="images/illust/object-{name[2:]}.webp" alt="" width="640" height="640" loading="lazy" decoding="async"></span>'
    bg, inner = SV_PIC[name]
    return f'<svg class="sv-pic" viewBox="0 0 320 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="320" height="260" class="{bg}"/>{inner}</svg>'


SV_PIC = _pics()


def sv_nums(c):
    """支援の前と後：言葉と大きな数字。前と後の両方が決まった数のときだけ、差が見える2本の棒を添える（数を点や印の個数で見せない。design-guide.md 2章）"""
    num = lambda t: re.sub(r"[^0-9]+", lambda m: f"<small>{m.group(0)}</small>", e(t))
    one = lambda x, cls: f'<div class="{cls}"><dt>{lines_html(x[0])}</dt><dd>{e(x[1])}<b>{num(x[2])}</b>{e(x[3])}</dd></div>'
    vals = [x[2] for x in c["num"]]
    cls = ("" if re.search(r"\d", vals[-1]) else " is-word") + (" is-some" if "数" in vals[-1] else "")
    out = f'<dl class="wcase__nums{cls}">{"".join(one(x, k) for x, k in zip(c["num"], ("is-before", "is-after") if len(vals) > 1 else ("is-after is-only",)))}</dl>'
    if len(vals) > 1 and all(v.isdigit() and int(v) for v in vals):
        out += f'<p class="sv-gain" aria-hidden="true"><span>前</span><i style="--w: {int(vals[0]) / int(vals[1]) * 100:.1f}%"></i><span>後</span><i style="--w: 100%"></i></p>'
    return out


def sv_area():
    """広告を出す地域を、広い範囲から車で40分以内の市町村に絞った図。地図の形は実在しない"""
    import random
    rnd, cx, cy, s = random.Random(7), 7, 6, 100
    pt = {(i, j): (i * s - 60 + rnd.randint(-26, 26), j * s - 50 + rnd.randint(-26, 26)) for i in range(cx + 2) for j in range(cy + 2)}
    near = {(3, 2), (4, 2), (3, 3), (4, 3), (2, 3), (3, 4), (2, 2), (4, 4)}
    out = hot = ""
    for i in range(cx + 1):
        for j in range(cy + 1):
            d = "M" + " L".join(f"{x},{y}" for x, y in (pt[i, j], pt[i + 1, j], pt[i + 1, j + 1], pt[i, j + 1])) + " Z"
            if (i, j) in near:
                hot += f'<path d="{d}"/>'
            else:
                out += f'<path d="{d}"/>'
    x, y = pt[4, 3]
    return f"""<figure class="sv-area"><svg viewBox="0 0 640 500" preserveAspectRatio="xMidYMid slice" role="img" aria-label="広告を出す地域の図。前は広い範囲の市町村すべて、今は会社から車で40分以内の市町村だけ">
          <g class="sv-area__out">{out}</g><g class="sv-area__hot">{hot}</g>
          {_pin(x, y, 1.7, "w", "s")}
          <text x="{x + 30}" y="{y - 22}" class="is-in">会社</text><text x="{x - 118}" y="{y + 66}" class="is-big">車で40分以内</text></svg>
          <p>前に広告を出した範囲</p><figcaption>地図の形はイメージ</figcaption></figure>"""


def sv_curves(kind):
    """検索広告は出している間だけ。SEO は時間がかかり、増え方に幅がある（1本の線にすると、必ず増えると読めるため、帯で描く）"""
    note = '<text x="40" y="26" class="nt">しくみのイメージ</text>'
    if kind == "search-ads":
        body = '<path class="ar" d="M40,200 L62,84 H330 V200 Z"/><path class="cv" d="M40,200 L62,84 H330 V200 H440"/><path class="mk" d="M330,60 V210"/><text x="330" y="50" class="c">出すのをやめる</text>'
    else:
        body = ('<path class="ar" d="M40,199 H190 C260,196 300,120 440,84 V186 C340,190 260,196 190,200 H40 Z"/><path class="cv is-dash" d="M190,199 C270,192 320,150 440,136"/><path class="cv" d="M40,199 H190"/>'
                '<text x="115" y="182" class="c">数か月</text><text x="300" y="66" class="c">増え方は、会社によって違います</text>')
    return f'<svg class="sv-curve" viewBox="0 0 480 240" role="img" aria-label="{"検索広告は、費用をかけている間だけ出る" if kind == "search-ads" else "SEOは見つかるまで数か月かかり、増え方は会社によって違う"}。しくみのイメージ">{body}{note}<path class="ax" d="M40,200 H450"/><text x="450" y="228" class="r">時間</text></svg>'


def sv_month():
    """1か月の暦：やめたい日と、その1週間前"""
    cells = ""
    for d in range(30):
        x, y, c = 20 + d % 7 * 78, 20 + d // 7 * 78, "k"
        c = "g" if d == 22 else "s" if d == 29 else "l" if 22 < d < 29 else "k"
        cells += _r(x, y, 68, 68, c)
    return f"""<svg class="sv-pic sv-month" viewBox="20 20 536 390" role="img" aria-label="1か月の暦。やめたい日の1週間前までに知らせる">{cells}
          <text x="132" y="296" class="t tb tw c">連絡</text><text x="132" y="374" class="t tb tw c">終了</text>
          <path class="dim" d="M210,366 H560"/><text x="210" y="396" class="t tb">契約は1か月から</text></svg>"""
