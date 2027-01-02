# -*- coding: utf-8 -*-
"""アキヤドの記事に入れる図解（記号のアイコンは使わず、番号と文字と線で見せる）。文字だけの記事を、ひと目で分かるようにする。
図はすべてHTMLとSVGで描く（画像生成と違い、日本語が崩れず、色と線の太さをサイトに揃えられる）。"""
import re
from html import escape as e

# 線のアイコン（24×24、線の太さ1.6）。色はCSSの currentColor
ICON = {
    "house": '<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 8-8"/><path d="m16 7 2 2"/><path d="m14 9 2 2"/>',
    "yen": '<path d="m7 4 5 7 5-7"/><path d="M12 11v9"/><path d="M8 13h8"/><path d="M8 16.5h8"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 12h6"/><path d="M9 16h6"/>',
    "tool": '<path d="M14.5 5.5a4 4 0 0 0-5 5L4 16l4 4 5.5-5.5a4 4 0 0 0 5-5l-2.5 2.5-3-3z"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2c2.3.2 4 1.8 4.5 4.8"/>',
    "map": '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "chart": '<path d="M4 20V4"/><path d="M4 20h16"/><path d="M8 16v-4"/><path d="M12 16V8"/><path d="M16 16v-6"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16"/><path d="M9 3v4"/><path d="M15 3v4"/>',
    "check": '<circle cx="12" cy="12" r="8.5"/><path d="m8.5 12.2 2.4 2.4 4.6-4.8"/>',
    "fire": '<path d="M12 21c-3.6 0-6-2.4-6-5.6 0-3.4 2.6-5 3.4-8.4 1.8 1.2 2.6 2.8 2.6 4.4 1-.6 1.6-1.8 1.8-3 1.6 1.6 4.2 4 4.2 7 0 3.2-2.4 5.6-6 5.6z"/>',
    "bed": '<path d="M3 18V7"/><path d="M3 14h18v4"/><path d="M21 14v-2.5A2.5 2.5 0 0 0 18.5 9H11v5"/><circle cx="7" cy="11" r="1.8"/>',
    "sparkle": '<path d="M12 3.5 13.8 10l6.7 2-6.7 2L12 20.5 10.2 14l-6.7-2 6.7-2z"/>',
    "camera": '<path d="M4 8h3.5L9 5.5h6L16.5 8H20v11H4z"/><circle cx="12" cy="13.5" r="3.3"/>',
    "plane": '<path d="M3 13.5 21 6l-5 14-3.5-5.5z"/><path d="m12.5 14.5 8.5-8.5"/>',
    "leaf": '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19 13 11"/>',
    "store": '<path d="M4 9.5 5.5 4.5h13L20 9.5"/><path d="M4 9.5c0 1.5 1.3 2.5 2.7 2.5s2.6-1 2.6-2.5c0 1.5 1.2 2.5 2.7 2.5s2.7-1 2.7-2.5c0 1.5 1.2 2.5 2.6 2.5S20 11 20 9.5"/><path d="M5.5 12v8h13v-8"/>',
    "handshake": '<path d="m3 12 4-4 4 2 2-1.5 4 .5 4 3"/><path d="m7 15 3 3a1.4 1.4 0 0 0 2-2"/><path d="m11 17 1.5 1.5a1.4 1.4 0 0 0 2-2l-1.5-1.5"/><path d="m14 16 1 1a1.4 1.4 0 0 0 2-2l-4-4"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17"/><path d="M12 3.5c2.4 2.4 3.5 5.2 3.5 8.5s-1.1 6.1-3.5 8.5c-2.4-2.4-3.5-5.2-3.5-8.5s1.1-6.1 3.5-8.5z"/>',
    "shield": '<path d="M12 3.5 19 6v5.5c0 4.5-3 7.8-7 9-4-1.2-7-4.5-7-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "bubble": '<path d="M4.5 5.5h15v10h-8L7 19.5v-4H4.5z"/>',
    "route": '<circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8 18h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7"/>',
    "train": '<rect x="6" y="3.5" width="12" height="13" rx="3"/><path d="M6 11h12"/><path d="m8 20 1.5-3.5"/><path d="m16 20-1.5-3.5"/>',
    "box": '<path d="M4 7.5 12 4l8 3.5v9L12 20l-8-3.5z"/><path d="m4 7.5 8 3.5 8-3.5"/><path d="M12 11v9"/>',
    "heart": '<path d="M12 19.5s-7.5-4.4-7.5-10A4.2 4.2 0 0 1 12 7a4.2 4.2 0 0 1 7.5 2.5c0 5.6-7.5 10-7.5 10z"/>',
}


def icon(name):
    return f'<svg class="fig-icon" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


def _figure(kind, title, inner, note=""):
    """題名は「結論｜何を測ったか」と書くと、結論を題名に、測ったものを下の小さい行に分けて見せる"""
    title, _, measure = title.partition("｜")
    note_html = f'\n            <figcaption class="fig__note">{e(note)}</figcaption>' if note else ""
    return f"""          <figure class="fig fig--{kind}">
            <p class="fig__title">{e(title)}</p>{f'<p class="fig__measure">{e(measure)}</p>' if measure else ""}
{inner}{note_html}
          </figure>"""


def compare(title, cols, note=""):
    """比べる：列ごとに、アイコン・見出し・要点を並べる。cols = [(icon, 見出し, 一言, [要点])]
    3列以上はスマホで横スワイプになるので、「n / 全体」と「横にスワイプ」の案内を付ける（1枚目だけで全部だと思われないように）"""
    n = len(cols)
    swipe = n >= 3
    items = "\n".join(
        f"""              <div class="fig-col{' fig-col--accent' if i == n - 1 and accent else ''}">
{f'                <p class="fig-col__count">{i + 1} / {n}</p>' + chr(10) if swipe else ''}                <p class="fig-col__name">{e(name)}</p>
                <p class="fig-col__sub">{e(sub)}</p>
                <ul class="fig-col__list">{''.join(f'<li>{e(p)}</li>' for p in points)}</ul>
              </div>"""
        for i, (ic, name, sub, points, *rest) in enumerate(cols) for accent in [bool(rest and rest[0])])
    hint = f'            <p class="fig-cols__hint">全{n}枚・横にスワイプで続きへ →</p>\n' if swipe else ""
    return _figure("compare", title, f'{hint}            <div class="fig-cols fig-cols--{n} fig-cols--align">\n{items}\n            </div>', note)


def flow(title, steps, note=""):
    """順番：アイコン・番号・見出し・一言を、矢印でつなぐ。steps = [(icon, 見出し, 一言)]"""
    items = "\n".join(
        f"""              <li class="fig-step"><span class="fig-step__no">{i:02d}</span>"""
        f"""<p class="fig-step__name">{e(name)}</p>{f'<p class="fig-step__sub">{e(sub)}</p>' if sub else ''}</li>"""
        for i, (ic, name, sub) in enumerate(steps, 1))
    return _figure("flow", title, f'            <ol class="fig-steps fig-steps--{len(steps)}">\n{items}\n            </ol>', note)


def cycle(title, center, nodes, note=""):
    """めぐる：4つの段階を円でつなぐ。nodes = [(icon, 見出し)]（4つ）"""
    items = "".join(f'<li class="fig-cyc__node fig-cyc__node--{i}"><span class="fig-cyc__no">{i:02d}</span><span>{e(n)}</span></li>'
                    for i, (ic, n) in enumerate(nodes, 1))
    arrows = "".join(f'<path d="M1.6 0-1.2-1.4v2.8z" transform="translate({x} {y}) rotate({r})"/>'
                     for x, y, r in [(75.5, 24.5, 45), (75.5, 75.5, 135), (24.5, 75.5, 225), (24.5, 24.5, 315)])
    inner = f"""            <div class="fig-cyc">
              <svg class="fig-cyc__ring" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="36"/>{arrows}</svg>
              <p class="fig-cyc__center">{e(center)}</p>
              <ol class="fig-cyc__nodes">{items}</ol>
            </div>"""
    return _figure("cycle", title, inner, note)


def formula(title, terms, result=None, note=""):
    """式：terms = [(見出し, 一言), "×", ...]。result = (見出し, 一言) を左辺に置く"""
    parts = []
    if result:
        parts.append(f'<span class="fig-term fig-term--result"><b>{e(result[0])}</b><small>{e(result[1])}</small></span><span class="fig-op">＝</span>')
    for t in terms:
        if t == "（":  # かっこの中はひとまとまり（fig-group）にして、スマホでも横に並べて計算の順番を見せる
            parts.append('<span class="fig-group"><span class="fig-op">（</span>')
        elif t == "）":
            parts.append('<span class="fig-op">）</span></span>')
        elif isinstance(t, str):
            parts.append(f'<span class="fig-op">{e(t)}</span>')
        else:
            parts.append(f'<span class="fig-term"><b>{e(t[0])}</b><small>{e(t[1])}</small></span>')
    return _figure("formula", title, f'            <div class="fig-formula">{"".join(parts)}</div>', note)


# 内訳（ひとつの全体を分けた図）の色：大きい順に濃い緑から薄い緑へ。「その他」は灰色（色だけに頼らず、一覧に名前と値を必ず並べる）
SHARE_COLORS = ["#24573a", "#3f7d56", "#6a9e7b", "#97bfa3", "#bfd8c6", "#dcebe0"]
SHARE_OTHER = "#c4c9c5"


def bars(title, items, note="", unit="%", top=1, mark=None, approx=None, whole=None, texts=None):
    """割合・件数：items = [(項目, 値, 一言)]。上位 top 個を濃い色で強調する（mark に項目名の一覧を渡すと、その項目だけを強調する）。
    unit が % のときは「約◯%」、それ以外（件など）は「◯件」と値をそのまま出す（approx=False で、% でも「約」を付けない）。
    ひとつの全体の内訳（% の合計がほぼ100、または whole=True）は、1本の帯（内訳バー）＋色見本つきの一覧で見せる
    （棒を項目ごとに並べるより、全体のうちどこが大きいかがひと目で分かり、スマホで縦に長くならない）
    texts = {項目名: 値の代わりに出す文字}（「6分の1」のように、数字のままでは伝わらない値のとき）"""
    if approx is None:
        approx = unit == "%"
    total = sum(v for _, v, _ in items)
    if whole is None:
        whole = unit == "%" and 95 <= total <= 105 and len(items) >= 2
    val = lambda v: f"{'約' if approx else ''}{v}{unit}"
    if whole:
        return _share(title, items, note, val, total, mark)
    biggest = max(v for _, v, _ in items)
    cut = sorted((v for _, v, _ in items), reverse=True)[min(top, len(items)) - 1]
    rows = "\n".join(
        f"""              <li class="fig-bar{' is-top' if (l in mark if mark else v >= cut) else ''}"><span class="fig-bar__label">{e(l)}</span>"""
        f"""<span class="fig-bar__track"><span class="fig-bar__fill" style="width:{v / biggest * 100:.0f}%"></span></span>"""
        f"""<span class="fig-bar__value">{e((texts or {}).get(l) or val(v))}</span>{f'<span class="fig-bar__sub">{e(s)}</span>' if s else ''}</li>"""
        for l, v, s in items)
    return _figure("bars", title, f'            <ul class="fig-bars">\n{rows}\n            </ul>', note)


def _share(title, items, note, val, total, mark):
    """内訳バー：全体を1本の帯に分け、大きい部分には割合を帯の中に書く。下の一覧（色見本・名前・値）が凡例と数字の表を兼ねる"""
    colors, k = [], 0
    for l, v, s in items:
        if l == "その他" or (mark and l not in mark):
            colors.append(SHARE_OTHER if l == "その他" else SHARE_COLORS[min(len(SHARE_COLORS) - 1, 2 + k)]); k += l != "その他"
        else:
            colors.append(SHARE_COLORS[0 if mark else min(k, len(SHARE_COLORS) - 1)]); k += not mark
    pct = [v / total * 100 for _, v, _ in items]
    segs = "".join(
        f'<span class="fig-share__seg{" is-dark" if c in SHARE_COLORS[:2] else ""}" style="flex-grow:{p:.1f};background:{c}">'
        f'{f"{p:.0f}%" if p >= 12 else ""}</span>' for p, c in zip(pct, colors))
    rows = "\n".join(
        f"""              <li class="fig-share__row"><span class="fig-share__sw" style="background:{c}"></span><span class="fig-share__label">{e(l)}</span>"""
        f"""<span class="fig-share__value">{val(v)}</span>{f'<span class="fig-share__sub">{e(s)}</span>' if s else ''}</li>"""
        for (l, v, s), c in zip(items, colors))
    label = "、".join(f"{l} {val(v)}" for l, v, _ in items)
    inner = (f'            <div class="fig-share" role="img" aria-label="{e(label)}">{segs}</div>\n'
             f'            <ul class="fig-share__list">\n{rows}\n            </ul>')
    return _figure("share", title, inner, note)


def columns(title, items, note="", unit="%", mark=(), ref=None, legend=""):
    """推移：時間の順に縦の棒を並べる（月ごとの稼働率など。順位や大小は bars を使う）。items = [(時期, 値, 値の文字 または "")]
    mark = 濃い色にする時期。ref = (値, 名前) で、平均などの基準の点線を引く。legend = 濃い色が何かの説明"""
    biggest = max(v for _, v, _ in items)
    cols = "\n".join(
        f"""              <li class="fig-cc__col{' is-top' if l in mark else ''}"><span class="fig-cc__plot"><span class="fig-cc__value" style="bottom:{v / biggest * 100:.1f}%">{e(t) if t else f"{v}{unit}"}</span>"""
        f"""<span class="fig-cc__fill" style="height:{v / biggest * 100:.1f}%"></span></span><span class="fig-cc__label">{e(l)}</span></li>"""
        for l, v, t in items)
    keys = (f'<li><span class="fig-key__sw" style="background:{SHARE_COLORS[0]}"></span>{e(legend)}</li>' if legend else "") + (
        f'<li><span class="fig-key__line"></span>{e(ref[1])}</li>' if ref else "")
    line = f'<span class="fig-cc__ref" style="--ref:{ref[0] / biggest:.4f}" aria-hidden="true"></span>' if ref else ""
    inner = (f'            <ul class="fig-key">{keys}</ul>\n' if keys else "") + (
        f'            <div class="fig-cc">{line}<ul class="fig-cc__cols fig-cc__cols--{len(items)}">\n{cols}\n            </ul></div>')
    return _figure("columns", title, inner, note)


def stacks(title, series, rows, note="", unit="万円", colors=None):
    """合計と中身を並べて比べる：横の積み上げ棒。series = [系列の名前]、rows = [(行の名前, [系列ごとの値], 右端の文字)]。
    棒の長さは合計に比例する。系列が1つのときは、同じ色の区切りを並べる（泊数のまとまりなど）"""
    one = len(series) == 1
    colors = colors or {1: ["#97bfa3"], 2: ["#bfd8c6", "#24573a"]}.get(len(series), ["#24573a", "#6a9e7b", "#bfd8c6"])
    biggest = max(sum(vs) for _, vs, _ in rows)
    def seg(i, v):
        c = colors[0 if one else i]
        return (f'<span class="fig-stack__seg{" is-dark" if c in SHARE_COLORS[:2] else ""}" style="flex-grow:{v};background:{c}">'
                f'{f"{v}{unit if one else str()}" if v / biggest >= 0.07 else ""}</span>')
    body = "\n".join(
        f"""              <li class="fig-stack__row"><span class="fig-stack__label">{e(l)}</span><span class="fig-stack__value">{e(t)}</span>"""
        f"""<span class="fig-stack__track"><span class="fig-stack__bar" style="width:{sum(vs) / biggest * 100:.1f}%" role="img" aria-label="{e("、".join(f"{series[0 if one else i]}{v}{unit}" for i, v in enumerate(vs) if v))}">"""
        f"""{"".join(seg(i, v) for i, v in enumerate(vs) if v)}</span></span></li>"""
        for l, vs, t in rows)
    keys = "" if one else '            <ul class="fig-key">' + "".join(
        f'<li><span class="fig-key__sw" style="background:{c}"></span>{e(n)}</li>' for n, c in zip(series, colors)) + (
        f'<li class="fig-key__unit">単位：{e(unit)}</li></ul>\n')
    return _figure("stacks", title, f'{keys}            <ul class="fig-stack">\n{body}\n            </ul>', note)


def waterfall(title, items, note="", unit="万円", mark=()):
    """階段図：はじめの額から順に足し引きして、最後の額になるまでを見せる（売上から費用を引いて手元に残る額、費用を積んだ合計など）。
    割合だけを見せるなら bars の内訳バー。items = [(項目, 増減, 値の文字, 一言)]。増減が None の行は、そこまでの合計（はじめの額は最初の行の増減に書く）。
    スマホで項目名が切れないよう横向きに並べる。mark = 濃い緑にする増減の項目（はじめの額と合計は、いつも濃い緑）"""
    run, rows = 0, []
    for i, (l, d, t, s) in enumerate(items):
        base = (i == 0 and items[-1][1] is None and any(x[1] is not None and x[1] < 0 for x in items)) or d is None
        lo, hi = (0, run if d is None else d) if base else (min(run, run + d), max(run, run + d))
        run = run if d is None else run + d
        rows.append((l, t, s, lo, hi, run, base))
    top = max(r[4] for r in rows)
    body = "\n".join(
        f"""              <li class="fig-wf__row{' is-total' if base else ' is-top' if l in mark else ''}"><span class="fig-wf__label">{e(l)}</span>"""
        f"""<span class="fig-wf__track"><span class="fig-wf__bar" style="left:{lo / top * 100:.1f}%;width:{(hi - lo) / top * 100:.1f}%"></span>"""
        f"""{f'<span class="fig-wf__link" style="left:{end / top * 100:.1f}%"></span>' if k < len(rows) - 1 and not s else ''}</span>"""
        f"""<span class="fig-wf__value">{e(t)}{f'<small>{e(unit)}</small>' if unit else ''}</span>{f'<span class="fig-wf__sub">{e(s)}</span>' if s else ''}</li>"""
        for k, (l, t, s, lo, hi, end, base) in enumerate(rows))
    return _figure("waterfall", title, f'            <ol class="fig-wf">\n{body}\n            </ol>', note)


def gantt(title, total, rows, note="", unit="か月目"):
    """工程表：どの作業に、いつからどれだけかかるか。rows = [(作業, 始まり（0から）, 長さ, 期間の文字, 一言)]"""
    axis = "".join(f'<span>{i}<small>{e(unit)}</small></span>' for i in range(1, total + 1))
    body = "\n".join(
        f"""              <li class="fig-gantt__row"><p class="fig-gantt__name">{e(n)}</p>{f'<p class="fig-gantt__sub">{e(sub)}</p>' if sub else ''}"""
        f"""<span class="fig-gantt__track"><span class="fig-gantt__bar" style="left:{st / total * 100:.2f}%;width:{ln / total * 100:.2f}%">{e(t)}</span></span></li>"""
        for n, st, ln, t, sub in rows)
    return _figure("gantt", title, f'            <div class="fig-gantt" style="--n:{total}"><div class="fig-gantt__axis" aria-hidden="true">{axis}</div>\n            <ol class="fig-gantt__rows">\n{body}\n            </ol></div>', note)


def before_after(title, names, rows, note=""):
    """前と後：単位の違う数字を、項目ごとに2本の棒で比べる（1つの軸に混ぜない）。names = (前, 後)、rows = [(項目, (前の値, 文字), (後の値, 文字))]"""
    body = "\n".join(
        f"""              <li class="fig-ba__item"><p class="fig-ba__name">{e(n)}</p>""" + "".join(
            f"""<span class="fig-ba__row{' is-top' if k else ''}"><span class="fig-ba__track"><span class="fig-ba__fill" style="width:{v / max(a[0], b[0]) * 100:.0f}%"></span></span><span class="fig-ba__value"><span class="visually-hidden">{e(names[k])}：</span>{e(t)}</span></span>"""
            for k, (v, t) in enumerate((a, b))) + "</li>" for n, a, b in rows)
    keys = "".join(f'<li><span class="fig-key__sw" style="background:{c}"></span>{e(n)}</li>' for n, c in zip(names, ("#a9c7b2", "#2e6b47")))
    return _figure("ba", title, f'            <ul class="fig-key">{keys}</ul>\n            <ul class="fig-ba">\n{body}\n            </ul>', note)


PERSON = '<svg viewBox="0 0 16 20" aria-hidden="true"><circle cx="8" cy="5" r="4"/><path d="M1 20c0-6 3-9 7-9s7 3 7 9z"/></svg>'


def rooms(title, cases, note=""):
    """部屋割りの比較：何人が何室に分かれるかを、部屋の枠と人の印で見せる。
    cases = [(見出し, [(宿の名前, [部屋ごとの人数], 金額などの一言（「／」で改行）, 強調するか)])]"""
    def option(name, split, sub, accent):
        boxes = "".join(f'<span class="fig-room" style="--p:{n}">{PERSON * n}</span>' for n in split)
        return (f'<div class="fig-rooms__opt{" is-top" if accent else ""}"><p class="fig-rooms__name">{e(name)}</p>'
                f'<div class="fig-rooms__plan" role="img" aria-label="{e("・".join(f"{n}人" for n in split))}で{len(split)}室">{boxes}</div><p class="fig-rooms__sub">{"<br>".join(e(s) for s in sub.split("／"))}</p></div>')
    body = "\n".join(f'              <li><p class="fig-rooms__case">{e(h)}</p><div class="fig-rooms__opts">{"".join(option(*o) for o in opts)}</div></li>'
                     for h, opts in cases)
    return _figure("rooms", title, f'            <ul class="fig-rooms">\n{body}\n            </ul>', note)


def tax_premise(factors, ask="税理士か税務署"):
    """税金の前提の注記（voice.md 2-6・人の指摘 2026-12-07）。税の説明を始める節の頭に1つだけ置く。
    factors = 何によって変わるか（例: "所得の種類やほかの収入、個人か会社か"）。短く1文で（長い断り書きにしない）。
    ask = 確かめる先。所得税の話なら既定の「税理士か税務署」、固定資産税なら「税理士か、市区町村の固定資産税の担当」（人の指摘 2026-12-14：記事が扱わない税の窓口まで書かない）"""
    return f"""<div class="callout callout--note">
<p class="callout__label">税金は、人によって変わります</p>
<p>{e(factors)}で、使える決まりや税額は変わります。ここで書くのは一般的な仕組みなので、自分の場合は{e(ask)}に確かめてください。</p>
</div>
"""


def points(title, items, note=""):
    """要点の一覧：アイコンつきのカードを並べる。items = [(icon, 見出し, 一言)]"""
    cards = "\n".join(
        f"""              <li class="fig-point"><span class="fig-point__no">{i:02d}</span><p class="fig-point__name">{e(n)}</p><p class="fig-point__sub">{e(s)}</p></li>"""
        for i, (ic, n, s) in enumerate(items, 1))
    return _figure("points", title, f'            <ul class="fig-points fig-points--{len(items)}">\n{cards}\n            </ul>', note)


def model(title, name, alt, pins, note="", ratio="3 / 2"):
    """解説模型：Figma で作った模型の画像（images/illust/<name>.webp と -768.webp。文字なし）に番号の印を重ね、下に番号つきの説明を並べる。
    文字は画像に入れず HTML に書く（検索・AI・読み上げに読めるように）。pins = [(x%, y%, 名前, 一言)]（x・y はイラスト上の位置）"""
    marks = "".join(f'<span class="fig-model__pin" style="left:{x}%;top:{y}%" aria-hidden="true">{i}</span>'
                    for i, (x, y, *_r) in enumerate(pins, 1))
    rows = "\n".join(f'              <li class="fig-model__item"><span class="fig-model__no">{i}</span><span class="fig-model__name">{e(n)}</span>'
                     f'<span class="fig-model__sub">{e(sub)}</span></li>' for i, (_x, _y, n, sub) in enumerate(pins, 1))
    inner = (f'            <div class="fig-model__stage" style="aspect-ratio:{ratio}"><img src="/images/illust/{name}.webp" srcset="/images/illust/{name}-768.webp 768w, /images/illust/{name}.webp 1536w" sizes="(max-width: 899px) 100vw, 560px" width="1536" height="1024" alt="{e(alt)}" loading="lazy" decoding="async">{marks}</div>\n'
             f'            <ol class="fig-model__list">\n{rows}\n            </ol>')
    return _figure("model", title, inner, note)


# 記事ごとの図：slug → (入れる節のid, 図)
ARTICLE_FIGURES = {
    "minpaku-vs-ryokan-law": ("compare", compare("民泊新法と旅館業（簡易宿所）の違い", [
        ("house", "民泊新法", "住宅宿泊事業法", ["届出で始められる", "営業は年180日まで", "住宅のまま使える"]),
        ("bed", "旅館業（簡易宿所）", "旅館業法", ["許可が必要", "営業日数の上限なし", "用途や設備の基準を満たす"]),
    ], "※ 自治体の条例で、区域や営業日がさらに制限されることがあります。")),
    "airdna-revenue-simulation": ("formula", formula("収益シミュレーションの基本式", [
        ("販売できる日数", "年間の営業日"), "×", ("稼働率", "埋まった日の割合"), "×", ("客室単価", "1泊あたりの料金"),
    ], result=("売上", "1年間"))),
    "shizuoka-yaizu-akiya-inn": ("check", points("宿にできるかを見極める5つのチェック", [
        ("users", "誰が泊まるか", "企業・学校・病院・イベントなど、泊まる理由"),
        ("train", "アクセス", "駅やインターからの距離、駐車場"),
        ("house", "建物の状態", "雨漏り・シロアリ・水回りの傷み"),
        ("doc", "制度と条例", "旅館業か民泊新法か、区域や営業日の制限"),
        ("chart", "収支の見通し", "悲観的な想定でも赤字にならないか"),
    ])),
    "akiya-bank-guide": ("what", flow("空き家バンクの仕組み", [
        ("house", "所有者が登録", "自治体に物件の情報を届け出る"),
        ("globe", "自治体が掲載", "ホームページなどで紹介する"),
        ("search", "利用希望者が問い合わせ", "気になる物件を見学する"),
        ("handshake", "交渉・契約", "当事者どうし、または不動産会社を通じて"),
    ])),
    "inn-kpi-basics": ("three", formula("宿の売上を読み解く3つの指標", [
        ("稼働率", "販売できる日のうち、埋まった割合"), "×", ("客室単価（ADR）", "1泊あたりの平均料金"),
    ], result=("RevPAR", "販売できる1日あたりの売上"), note="稼働率だけ、単価だけではなく、両方をかけたRevPARで売上の効率を見ます。")),
    "minpaku-fire-safety": ("process", flow("開業までの消防の手続き", [
        ("doc", "事前相談", "図面を持って消防署へ"),
        ("tool", "設備の工事", "資格者に依頼して設置"),
        ("check", "検査・通知書", "消防法令適合通知書の交付"),
        ("key", "届出・許可申請", "通知書を添えて申請"),
    ])),
    "kominka-renovation-points": ("concept", compare("改修の前に決める「残すもの」と「変えるもの」", [
        ("leaf", "残すもの", "時間が生む魅力", ["太い梁や柱、吹き抜け", "土間・縁側・囲炉裏", "格子戸・欄間などの建具", "庭や周辺の景色"]),
        ("tool", "変えるもの", "快適さと安全", ["浴室・トイレ・キッチン", "断熱・隙間風対策", "照明・コンセント・Wi-Fi", "耐震性・防火性"], True),
    ])),
    "cleaning-linen-operations": ("system", points("清掃の品質を安定させる3つの仕組み", [
        ("check", "チェックリスト", "掃除する場所と確認項目を、順番どおりに"),
        ("camera", "写真で報告", "決めた位置から撮って、離れていても確認"),
        ("sparkle", "見本の写真", "完成形を示して、誰がやっても同じ仕上がりに"),
    ])),
    "minpaku-management-company": ("tasks", points("住宅宿泊管理業者が担う主な業務", [
        ("users", "宿泊者への対応", "本人確認・名簿・利用ルールの説明"),
        ("bubble", "周辺への配慮", "騒音・ゴミなどの苦情への対応"),
        ("sparkle", "衛生管理", "清掃・換気・リネンの交換"),
        ("shield", "安全管理", "非常用照明・避難経路・設備の点検"),
        ("clock", "緊急時の対応", "トラブルや事故の際に駆けつける"),
    ])),
    "inn-startup-funding": ("sources", compare("開業資金の、主な用意の仕方", [
        ("yen", "自己資金", "計画の土台", ["多いほど返済の負担が軽い", "融資の審査でも重視される"]),
        ("handshake", "融資", "日本政策金融公庫・地域の金融機関", ["創業向けの制度がある", "自治体の制度融資も"]),
        ("doc", "補助金・助成金", "条件に合えば上乗せ", ["多くは後払い", "採択されるとは限らない"]),
    ])),
    "accommodation-tax": ("what", flow("宿泊税の仕組み", [
        ("users", "宿泊者が支払う", "宿泊料金とあわせて"),
        ("bed", "宿が預かる", "宿が受け取って記録する（特別徴収）"),
        ("doc", "自治体に納める", "定められた期限までに申告・納付"),
        ("map", "観光に使われる", "受け入れ環境の整備や観光振興に"),
    ])),
    "minpaku-investment-yield": ("yield", formula("宿の利回りは「運営費を引いて」見る", [
        "（", ("売上", "宿泊料金の合計"), "−", ("運営費", "手数料・清掃・光熱費など"), "）", "÷", ("投資額", "取得費・改修費など"),
    ], result=("実質利回り", "1年間"), note="宿は賃貸より運営費が大きいため、売上だけで見ると利回りを高く見誤ります。")),
    "case-rental-house-inn-first-year": ("invest", bars("初期投資の内訳（全体を100としたとき）", [
        ("家電", 44, "エアコン・冷蔵庫・洗濯機・ガス衣類乾燥機など"), ("家具", 15, ""), ("電気工事", 13, ""), ("寝具", 9, ""),
        ("写真・ロゴ・看板", 6, ""), ("鍵・チェックイン・防犯", 5, ""), ("その他", 8, "キッチン用品・リネン・消防用品など"),
    ])),
}


# 解説模型（Figma で作ったイラスト。playbook 15-4）：slug → (入れる節のid, 図)
MODELS = {
    "minpaku-start-steps": ("house", model("宿にした空き家で、先に確かめる場所", "inn-house-model",
        "2階建ての古い木造の家を宿にした模型。1階に台所・木の浴槽の浴室・玄関と消火器、2階に布団を敷いた和室がある", [
        (34, 59, "台所", "届出に必要な4つの設備（台所・浴室・便所・洗面）の1つ"),
        (47, 68, "浴室", "便所・洗面とあわせて、使える状態かを確かめる"),
        (50, 40, "客室", "どの消防設備が必要かは、図面を持って消防署に相談して決める"),
        (64, 76, "消火器", "消防署の指導に合わせて置く"),
        (68, 64, "玄関の鍵", "鍵の受け渡しを誰が担当するかを決めておく"),
    ], "※ イラストはイメージです。必要な設備は、物件と自治体の条件で変わります。")),
    "akiya-holding-costs": ("tax", model("空き家を持っているだけで、毎年かかるもの", "akiya-upkeep",
        "雨戸を閉めた平屋の空き家の模型。庭に草が伸び、作業着の人が見回りをしている。外壁に電気のメーターがある", [
        (52, 23, "土地と建物", "固定資産税：住んでいなくても、毎年かかる"),
        (68, 45, "建物", "火災保険：建物の状態と補償の範囲で変わる"),
        (42, 73, "庭", "草刈り：機械での草刈りは1時間1,379円からの例（処分費は別）"),
        (29, 49, "見回り", "1回3,000円、月1回で年36,000円の例"),
        (53, 51, "電気・水道", "契約を続ける間は、基本料金がかかる"),
    ], "※ イラストはイメージです。金額は本文の例で、地域や業者で変わります。")),
    "cleaning-linen-operations": ("linen", model("小さな宿の清掃とリネンの回し方", "cleaning-turnover",
        "宿の寝室の模型。清掃する人がシーツを整え、部屋の奥に洗濯機と乾燥機、棚にたたんだタオル、三脚にスマートフォンがある", [
        (60, 29, "洗濯機と乾燥機", "まず宿で洗う形から始めれば十分"),
        (69, 36, "たたんだリネン", "干したりしまったりする場所が必要"),
        (35, 54, "清掃する人", "手順書の基準で仕上げる"),
        (61, 51, "写真で報告", "清掃後の写真で、離れていても仕上がりを確かめる"),
    ], "※ イラストはイメージです。")),
}


# 文字ばかりで読みにくい記事に足した図（人の指摘 2026-11-27）。本文にある数字・言葉だけで作る。slug → [(節のid, 図)]
MORE_FIGURES = {
    "akiya-bank-guide": [("what", bars("全国の空き家 約900万戸の内訳（2023年）", [
        ("賃貸用", 444, ""),
        ("売りにも貸しにも出ていない", 386, ""),
        ("別荘などの二次的住宅", 38, ""),
        ("売却用", 33, ""),
    ], "出典：総務省「令和5年住宅・土地統計調査」", unit="万戸", approx=True, whole=True, mark=["売りにも貸しにも出ていない"]))],
    "shizuoka-yaizu-akiya-inn": [("area", bars("空き家率の比較（2023年）", [
        ("静岡県", 16.7, ""), ("静岡市", 15.2, ""), ("全国", 13.8, ""), ("焼津市", 12.6, ""),
    ], "出典：総務省「令和5年住宅・土地統計調査」", approx=False, mark=["焼津市"]))],
    "small-inn-subsidies": [("case", points("下田の宿の初期費用 約650万円のまかない方", [
        ("", "公庫の融資", "200万円"),
        ("", "自治体の補助金", "50万円"),
        ("", "残り", "自己資金"),
    ], "※ 初期費用は、改修工事 約410万円と家具・家電・備品 約240万円の合計です。"))],
    "guest-review-tips": [("result", flow("開業直後の料金の決め方（私たちの宿）", [
        ("", "開業直後", "安めの料金で、先に高評価を集める"),
        ("", "高評価が5件ほどたまったら", "少しずつ料金を上げる"),
    ]))],
    "listing-photo-tips": [("photo", flow("予約ページの写真は、この順に並べる", [
        ("", "宿の魅力が一番伝わる写真", "外観・印象的な空間"),
        ("", "過ごす時間が長い場所", "リビング・居間"),
        ("", "寝室", "ベッドの数や配置が分かるように"),
        ("", "水回り", "キッチン・浴室・トイレ"),
        ("", "周辺", "景色・近くの店・自然"),
    ]))],
    "ota-vs-direct-booking": [("fee", formula("手数料の割合は、毎月この式で記録する", [
        ("予約サイトの手数料", "その月の合計"), "÷", ("売上", "その月の合計"),
    ], result=("手数料の割合", "私たちの宿は14%から15%へ")))],
}


# 記事データの中の目印 <!--fig:名前--> の位置に入れる図（人の依頼 2026-12-23：文字ばかりの記事に、直感で分かるグラフを）。
# 表と同じ数字を図にするときは、記事データの表を目印に置き換える（同じ中身を2回見せない）。数字は本文にあるものだけ
def _funding(total, items, note=""):
    """事例の初期費用のまかない方（自己資金・補助金・融資）"""
    return bars(f"初期費用 約{total}万円のまかない方", items, note, unit="万円", approx=False, whole=True)


_OCC_YEAR1 = [("8月", 58, ""), ("9月", 60, ""), ("10月", 52, ""), ("11月", 33, ""), ("12月", 71, ""), ("1月", 39, ""), ("2月", 57, ""), ("3月", 61, "")]
_LOAN = "日本政策金融公庫の創業融資"
MARKED_FIGURES = {
    "occ-low": columns("月ごとの稼働率（下田の宿・1年目）", _OCC_YEAR1, mark=["11月", "1月"], ref=(53, "1年目の平均 約53%"), legend="大きく落ちた月"),
    "occ-year1": columns("月ごとの稼働率（下田の宿・1年目）", _OCC_YEAR1, mark=["12月", "11月"], ref=(53, "1年目の平均 約53%"), legend="最も高い月と低い月"),
    "occ-red": columns("月ごとの稼働率（下田の宿・1年目・開業月の7月を除く）", _OCC_YEAR1, "※ 1年目は単価が上がっていく時期で、試運転3か月とは期間が揃わないため、厳密には比べられません。",
                       mark=["1月"], ref=(53, "1年目の平均 約53%"), legend="赤字になった月"),
    "opcost": bars("下田の宿の運営費 月18万円の内訳", [
        ("予約サイトの手数料など", 8, ""), ("家賃", 5, "予約がない月も変わらずかかる"), ("光熱水費・Wi-Fi・消耗品など", 3, ""), ("清掃の委託", 2, ""),
    ], "※ 開業から3か月の試運転期間の、1か月あたりの額です。", unit="万円", approx=False, whole=True),
    "licensed-cost": bars("初期費用 約400万円の内訳", [
        ("建物の改修", 220, "水回り・内装"), ("家具・家電・備品", 70, "寝具・キッチン用品を含む"), ("消防設備", 60, "自動火災報知設備・誘導灯など"),
        ("図面作成・許可申請", 25, "各種書類・手続き"), ("開業準備", 25, "写真撮影・掲載準備・運転資金"),
    ], unit="万円", approx=True, whole=True),
    "licensed-season": stacks("冬に手元に残る額は、夏の5分の1｜月商に占める純利益（季節の比較）", ["費用と返済", "純利益"], [
        ("閑散期（冬）", [22, 8], "月商 約30万円"), ("平均", [30, 25], "月商 約55万円"), ("繁忙期（夏・連休）", [40, 40], "月商 約80万円"),
    ]),
    "licensed-gantt": gantt("相談から営業開始までの約6か月", 6, [
        ("事前相談", 0, 1, "約1か月", "保健所・消防署・建築の窓口に、改修の前に相談する"),
        ("図面作成と改修の設計", 1, 1, "約1か月", "相談で分かった基準に合わせて設計する"),
        ("改修と消防設備の工事", 2, 3, "約3か月", ""),
        ("消防署の検査、保健所への申請と施設検査", 5, 1, "約1か月", "許可が出て、営業を開始する"),
    ]),
    "diy-profit": bars("月商 約55万円の行き先（1か月）", [
        ("純利益", 35, ""), ("ランニングコスト", 20, "光熱費・固定資産税・清掃の委託費・OTA（予約サイト）の手数料など"),
    ], unit="万円", approx=True, whole=True),
    "fund-subsidy": _funding(450, [(_LOAN, 200, "返済は月約3.5万円"), ("補助金（市の空き家活用・地域活性化補助金）", 150, "制度は「改修費の半額（上限200万円）」"), ("自己資金", 100, "貯金から出せる限界の額")]),
    "fund-rental": _funding(200, [(_LOAN, 150, ""), ("自己資金", 50, "")]),
    "fund-castle": _funding(450, [(_LOAN, 300, "返済は月約5.5万円"), ("自己資金", 150, "")]),
    "fund-fishing": _funding(500, [("日本政策金融公庫の融資", 400, "返済は月約7万円"), ("自己資金", 100, "")], "※ 初期費用は工事費用の合計です。"),
    "fund-setouchi": _funding(400, [(_LOAN, 300, "返済は月約5万円"), ("自己資金", 100, "")]),
    "fund-satoyama": _funding(350, [(_LOAN, 250, "返済は月約4万円"), ("自己資金", 100, "")], "※ 大部分を、水回りの全面改修に使っています。"),
    "fishing-plan": flow("一番人気の「漁港直結・ローカル体験プラン」", [
        ("", "朝5時、漁港で競りを見学", "宿の目の前"), ("", "獲れたての刺身を買う", ""), ("", "宿の縁側で朝酒を楽しむ", ""),
    ]),
    "pricing-ba": before_after("立て直しの前と後の数字", ("値下げ直後", "開業3か月目"), [
        ("稼働率", (92, "92%"), (58, "58%")), ("1泊の料金", (9800, "9,800円"), (18500, "18,500円")),
        ("清掃の回数（月）", (25, "25回以上"), (7, "7回前後")), ("1日あたりの売上（RevPAR）", (9000, "約9,000円"), (10700, "約10,700円")),
    ], "※ RevPAR は、1泊の料金と稼働率を掛けた編集部の計算です。"),
    "inbound-spend": columns("訪日客が日本で使ったお金", [
        ("2019年", 4.8, "4.8兆円"), ("2023年", 5.3, "5.3兆円"), ("2024年", 8.1, "8.1兆円"), ("2025年", 9.5, "9.5兆円"),
    ], "※ 2020〜2022年は載せていません。", mark=["2025年"], legend="過去最高"),
    "inbound-region": bars("訪日客が泊まった先（延べ宿泊・2025年）", [("三大都市圏", 66, ""), ("地方部", 34, "静岡県など、三大都市圏の8都府県以外")], approx=False, mark=["地方部"]),
    "local-want-went": before_after("地方の観光地に「行きたい」と「行った」", ("行きたい", "行ったことがある"), [
        ("日本に来たのが1回の人", (94, "94%"), (69, "69%")), ("2〜5回の人", (96, "96%"), (83, "83%")), ("6回以上の人", (99, "99%"), (92, "92%")),
    ], "※ 韓国・中国・台湾・香港に住む人への2025年7月の調査です。「行った」は2015年以降の経験です。"),
    "who-travels": bars("国内の宿泊旅行は、誰と？（2025年度・上位6つ）", [
        ("夫婦2人", 26.0, ""), ("ひとり旅", 18.5, ""), ("友人", 12.2, ""), ("小学生以下の子ども連れ", 10.9, ""), ("成人した子どもとの旅行", 8.7, ""), ("恋人", 7.9, ""),
    ], "※ 濃い色は、寝室が1つで足りる旅行です（合計で約52%）。ホテルや旅館に泊まる旅行も含みます。", approx=False, whole=False, mark=["夫婦2人", "ひとり旅", "恋人"]),
    "summer-nights": bars("日本人の夏の国内旅行は、何泊？（2026年）", [("1泊2日", 39.0, ""), ("2泊3日", 32.7, ""), ("3泊4日", 15.6, ""), ("4泊以上", 12.7, "")],
                          "※ 4泊以上は、100%からほかの3つを引いた編集部の計算です。", approx=False, whole=True, mark=["1泊2日", "2泊3日"]),
    "offseason-age": bars("オフシーズンに旅行する計画がある人", [
        ("ベビーブーム世代", 63, "61歳以上"), ("X世代", 48, "45〜60歳"), ("ミレニアル世代", 41, "29〜44歳"), ("Z世代", 36, "18〜28歳"),
    ], "※ 世界の値です。35の国と地域の旅行者に、2026年1月に聞いた調査です。", approx=False, whole=False),
    "fund-cases": stacks("取材した8つの事例の、初期費用とまかない方", ["自己資金", "補助金", "公庫の融資"], [
        ("Bさんご夫婦（別荘をDIY）", [80, 0, 0], "約80万円"), ("Eさん（賃貸マンション）", [50, 0, 150], "約200万円"), ("Iさんご夫婦（農家住宅）", [100, 0, 250], "約350万円"),
        ("Fさん（相続した家）", [150, 0, 250], "約400万円"), ("Gさんご夫婦（空き店舗）", [100, 0, 300], "約400万円"), ("Cさん（古民家）", [100, 150, 200], "約450万円"),
        ("Hさんご夫婦（木造長屋）", [150, 0, 300], "約450万円"), ("Dさんご夫婦（元・仕出し屋）", [100, 0, 400], "約500万円"),
    ]),
    "land-tax": bars("土地の税を計算するもとの金額（土地の評価額を1としたとき）", [
        ("200㎡以下の部分", 1 / 6, "家が建つ土地"), ("200㎡を超える部分", 1 / 3, "家が建つ土地"), ("更地", 1, ""),
    ], "※ 固定資産税の課税標準の比較です。税額そのものの倍率ではありません。", unit="", approx=False, whole=False, mark=["更地"],
        texts={"200㎡以下の部分": "1/6", "200㎡を超える部分": "1/3", "更地": "1"}),
    "ota-price": bars("月の売上40万円の宿で、増える売上と浮く手数料", [
        ("増える売上", 4, "客室単価が1割上がったとき"), ("浮く手数料", 1.2, "売上の2割が自社予約に替わったとき"),
    ], "※ 手数料率15%で計算した仮の例です。自社予約にかかる決済の手数料などは引いていません。", unit="万円", approx=False, whole=False),
    "hoken-days": bars("月に12泊の予約が入る宿の、30日", [("空いている日", 18, "日本ホスト保険は使えない"), ("ゲストが泊まる日", 12, "")], unit="日", approx=False, whole=True, mark=["空いている日"]),
    "clean-find": flow("清掃を頼める人の見つけ方", [
        ("", "地域の人と顔見知りになる", "人柄が分かる"), ("", "1回だけ頼んで一緒に働く", "スキマバイトを使う"), ("", "合う人に続けて頼む", "規約を確かめてから"),
    ]),
    "stay-9": stacks("同じ9泊でも、清掃とチェックインの回数が違う", ["予約"], [("3泊の予約が3件", [3, 3, 3], "清掃3回・チェックイン3回"), ("9泊の予約が1件", [9], "清掃1回・チェックイン1回")], unit="泊"),
    "yield-300": waterfall("仮の計算では、手元に残るのは売上の3分の1｜1年の売上300万円から引かれるもの", [
        ("1年の売上", 300, "300", ""), ("運営費", -180, "−180", "清掃・予約サイトの手数料・光熱費など"), ("税・保険・修繕の積み立て", -20, "−20", ""), ("手元に残る額", None, "100", ""),
    ]),
    "licensed-average": waterfall("いちばん大きく引かれるのは、清掃費｜1か月の平均で見た、月商から純利益まで", [
        ("月商", 55, "約55", ""), ("清掃費", -10, "−10", ""), ("予約サイトの手数料", -8, "−8", ""), ("光熱・通信費", -4, "−4", ""),
        ("消耗品・リネン", -3, "−3", ""), ("公庫の返済", -3, "−3", ""), ("固定資産税・保険", -2, "−2", ""), ("純利益", None, "約25", ""),
    ], "※ 公庫の返済と固定資産税・保険（中間の濃さの緑）は、月商が下がっても額が変わらない費用です。金額はすべておおよその額で、取材時点（2025年12月）の本人の申告です。", mark=["公庫の返済", "固定資産税・保険"]),
    "price-floor": waterfall("下限の半分以上は、毎月かかる費用｜1泊の下限 約9,500円の中身（試算）", [
        ("泊まるたびにかかる費用", 3000, "3,000", "仮の数字：清掃5,000円÷平均2泊＋リネン500円"),
        ("毎月かかる費用（1泊分）", 5128, "約5,128", "私たちの宿：月8万円÷月15.6泊"),
        ("予約サイトの手数料", 1323, "約1,323", "私たちの宿：1年目の手数料率 約14%"), ("1泊の下限", None, "約9,451", ""),
    ], "※ リネンの500円は、洗濯などの費用です。月8万円は、家賃5万円と光熱水費・Wi-Fi・消耗品3万円の合計です。月15.6泊は、試運転期間の稼働率 約52%から計算しました。", unit="円"),
    "discount-trap": stacks("売上54万円から、手数料と清掃費を引いて残る額（仮の数字）", ["手数料", "清掃", "残る額"], [
        ("3万円×18泊", [7.6, 9, 37.4], "清掃18回"), ("2万円×27泊", [7.6, 13.5, 32.9], "清掃27回"),
    ], "※ 0.1万円未満は四捨五入しています。家賃・光熱費・備品などは含みません。仮の数字による試算で、実際の運営データではありません。", colors=["#dcebe0", "#97bfa3", "#24573a"]),
    "sell-labor": stacks("年80万円の手間代を引くと、売値は600万円から360万円に｜手間代を引く前の利益が200万円の宿を、3年分の利益で売る計算（仮の数字）", ["人に頼む費用", "残る利益"], [
        ("自分の手間をただで数える", [0, 200], "売値 600万円"), ("人に頼む費用を引く", [80, 120], "売値 360万円"),
    ], "※ 金額は説明のための仮定です。手間代を引く計算は、買い手の立場で考えた試算で、墨田区の宿を売った本人の説明ではありません。"),
    "used-tax": points("改修費の額と、中古の税の扱い", [
        ("", "買った値段の50%以下", "簡便法で年数を短くできる場合がある"), ("", "買った値段の50%を超える", "簡便法は使えない"), ("", "再取得価額の50%を超える", "新築と同じ法定耐用年数になる"),
    ]),
    "days-180": bars("届出の民泊で営業できる日数（1年）", [("営業できる日（上限）", 180, "1年の約49%"), ("営業できない日", 185, "")], unit="日", approx=False, whole=True, mark=["営業できる日（上限）"]),
    "mujin-flow": flow("会わないチェックインの順番", [("", "名簿の内容を集める", "誰が泊まるかを記録する"), ("", "全員の本人確認をする", "宿に置いた機器で"), ("", "鍵を渡す", "確認が済んでから")]),
    "remote-visit": compare("現地に行く仕事と、遠くからできる仕事", [
        ("", "現地に行く", "要所だけ", ["物件の下見", "撤去の作業", "工事後の確認"]),
        ("", "遠くから進める", "写真とビデオ通話で", ["補助金の確認", "見積もり依頼", "進み具合の確認"]),
    ]),
    "kominka-extra": flow("下田の宿で、改修費が膨らんだ流れ", [
        ("", "3社から見積もりを取る", ""), ("", "一番低い会社に頼む", ""), ("", "支払い後に追加請求が届く", "想定外の費用"), ("", "一部だけ払う", "合計は他社の見積もりと大差なし"),
    ]),
}
_MARK = re.compile(r"<!--fig:([a-z0-9-]+)-->")


def insert_figure(slug, sid, html, own=None):
    """節の最初の段落のあとに図を入れる（段落がなければ見出しの直後）。own は記事データが持つ図。
    ARTICLE_FIGURES・MODELS（解説模型）・MORE_FIGURES（文字の多い記事に足した図）から、この節の図を入れる"""
    cands = [own or ARTICLE_FIGURES.get(slug), MODELS.get(slug)] + list(MORE_FIGURES.get(slug, []))
    for fig in cands:
        if fig and fig[0] == sid:
            html = _insert_one(html, fig[1])
    return _MARK.sub(lambda m: MARKED_FIGURES[m.group(1)], html)


def _insert_one(html, fig):
    if html.lstrip().startswith('<div class="callout'):
        # 冒頭が「結論」の枠なら、枠の中ではなく枠の次に図を置く（結論の文を先に読ませる）
        j = html.find("</div>")
        if j >= 0:
            return html[:j + 6] + "\n" + fig + "\n" + html[j + 6:]
    i = html.find("</p>")
    return (html[:i + 4] + "\n" + fig + "\n" + html[i + 4:]) if i >= 0 else fig + "\n" + html
