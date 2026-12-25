# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のページの絵（web_short.py が使う）。単独では動かない。
#
# 言葉で説明していたことを、見れば分かる絵に置き換える（docs/service-pages/scoring.md 1-3c）。灰色の線や四角で画面・書類の代わりにしない。tools/samples/ の見本を撮った画像を使う。
#   ・sv_pic(名前)：お客様が見る画面、届くもの、作業の場面。隣に必ず名前があるので、読み上げには出さない
#   ・店と会社はすべて架空の見本。成果の数字は描かない
# 色は css/service.css の .sv-pic で決める（k=生成り g=濃い緑 l=薄い緑 s=朱）。

def _r(x, y, w, h, c, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{f" rx={chr(34)}{r}{chr(34)}" if r else ""} class="{c}"/>'


def _pin(x, y, k, c, dot="w"):
    return f'<path transform="translate({x} {y}) scale({k})" class="{c}" d="M0,0 C-4,-9 -12,-14 -12,-23 A12,12 0 1 1 12,-23 C12,-14 4,-9 0,0 Z"/><circle cx="{x}" cy="{y - 23 * k}" r="{4.5 * k}" class="{dot}"/>'


# 名前: (見本の画像, 置き方, 切り取る位置)。置き方は is-f＝面いっぱい（写真・地図・画面）、is-s＝縦長の画面、is-d＝横長の書類や画面
SV_PIC = {
    # お客様の場面（知る・探す・確かめる）と、応募者の場面（知る・調べる・決める）
    "know": ("d-feed", "is-s", ""), "find": ("m-town", "is-f", "82% 60%"), "check": ("hirune-top-sp", "is-s", ""),
    "j-know": ("d-ad-job", "is-s", ""), "j-check": ("minamo-top-pc", "is-d", ""), "j-decide": ("minamo-work-sp", "is-s", ""),
    # 集客のメニューで届くもの
    "strategy": ("p-sum", "is-d", ""), "website": ("nokiba-top-pc", "is-d", ""), "map": ("m-after", "is-s", ""), "seo": ("d-article", "is-s", ""),
    "search-ads": ("d-serp", "is-s", ""), "sns-ads": ("d-ad", "is-s", ""), "sns": ("d-feed", "is-f", "50% 78%"),
    # 採用のメニューで届くもの
    "plan": ("d-back", "is-d", ""), "site": ("minamo-top-sp", "is-s", ""), "copy": ("d-job-after", "is-s", ""), "jobads": ("d-jobsite", "is-s", ""), "rpo": ("d-week", "is-d", ""),
}


def sv_pic(name):
    """小さな絵。隣に必ず名前があるので、読み上げには出さない。o- で始まる名前は立体の物（images/illust/object-*.webp。作り方は docs/design-guide.md）、ほかは見本の画面・書類そのもの"""
    if name.startswith("o-"):
        return f'<span class="sv-pic sv-obj"><img src="images/illust/object-{name[2:]}.webp" alt="" width="640" height="640" loading="lazy" decoding="async"></span>'
    src, how, pos = SV_PIC[name]
    w, h = sample_size(src)
    return f'<span class="sv-pic {how}"><img src="images/samples/{src}.webp" alt="" width="{w}" height="{h}"{f" style={chr(34)}object-position: {pos}{chr(34)}" if pos else ""} loading="lazy" decoding="async"></span>'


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


def range_fig(name, alt, rows):
    """広告を見せる範囲：架空の町の地図に、配信の設定の札を重ねる"""
    dl = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in rows)
    return f'<figure class="sv-area">{shot(name, alt)}<div class="sv-area__set"><p>広告の設定</p><dl>{dl}</dl></div><figcaption>地図は架空の町です</figcaption></figure>'


def sv_area():
    return range_fig("m-wide", "広告を出す範囲を、会社から車で40分以内の市町村に絞った地図", [("前", "広い範囲の市町村すべて"), ("今", "会社から車で40分以内")])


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
        cells += _r(x, y, 68, 68, c, 3) + f'<text x="{x + 9}" y="{y + 20}" class="t ts{" tw" if c in "gs" else ""}">{d + 1}</text>'
    return f"""<svg class="sv-pic sv-month" viewBox="20 20 536 390" role="img" aria-label="1か月の暦。やめたい日の1週間前までに知らせる">{cells}
          <text x="132" y="296" class="t tb tw c">連絡</text><text x="132" y="374" class="t tb tw c">終了</text>
          <path class="dim" d="M210,366 H560"/><text x="210" y="396" class="t tb">契約は1か月から</text></svg>"""
