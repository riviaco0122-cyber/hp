# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページで、当社の考え方を見せる図（顧客の9分類・分析の型・WHO/WHAT/HOW）。単独では動かない。見た目は css/service.css
#
# 決まり（docs/service-pages/briefs.md「内容の作り方」。人の指摘 2026-12-25「内容自体が浅い。スクラップ&ビルド」）
#   ・作業の名前を並べない。「なぜ起きるか → どこで見分けるか → 何から直すか」を書く
#   ・原因は「よくある原因」として書き、読む人の会社を決めつけない。成果の数字や割合を作らない
#   ・料金に含まない作業を、当社がすることとして書かない


def seg9(cols, tops, first, cells, note, axis):
    """相手を9つに分けた図。図には名前と番号だけを置き、解説は下の文章で読ませる（人の指示 2026-12-26）。横＝今の関係、縦＝これからの気持ち。
    cols は左から4つの関係、cells は (上の段, 下の段)、axis は横の軸の名前。番号は、いちばん右上（手がかりになる人）を1にする"""
    n = len(cols)
    br2 = lambda t: "".join(f"<span>{e(x)}</span>" for x in t.split("|"))
    num = lambda i, r: (n - 1 - i) * 2 + r + 1
    head = "".join(f'<th scope="col">{br2(c)}</th>' for c in [first[0]] + cols)
    cell = lambda i, r: f'<td class="{"is-key" if num(i, r) == 1 else "is-up" if r == 0 else "is-low"}">{num(i, r)}</td>'
    up, low = ("".join(cell(i, r) for i in range(n)) for r in (0, 1))
    fig = (f'<div class="sg-map"><table><thead><tr><td></td>{head}</tr></thead><tbody><tr><th scope="row">{br2(tops[0])}</th><td rowspan="2" class="is-first">{n * 2 + 1}</td>{up}</tr>'
           f'<tr><th scope="row">{br2(tops[1])}</th>{low}</tr></tbody></table><p aria-hidden="true"><span>{e(axis)}</span></p></div>')
    chip = lambda k: f'<b{" class=is-key" if k == 1 else ""}>{k}</b>'
    li = "".join(f'<li><h4>{br2(cols[i])}</h4>' + "".join(f'<p>{chip(num(i, r))}<span><strong>{e(tops[r].replace("|", ""))}</strong>{e(cells[i][r])}</span></p>' for r in (0, 1)) + "</li>" for i in reversed(range(n)))
    li += f'<li><h4>{br2(first[0])}</h4><p>{chip(n * 2 + 1)}<span>{e(first[1])}</span></p></li>'
    return f'<figure class="sg">{fig}<ul class="sg-read">{li}</ul><figcaption>{e(note)}</figcaption></figure>'


def mini_figs(items):
    """分析の型を、小さな図とその下の解説で並べる。図の中には名前だけを置く。items は (図, 手法, 説明, 読み方[(名前, 1文)])"""
    li = "".join(f'<li>{fig}<h3>{e(n)}</h3><p>{e(x)}</p>' + (f'<dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in ds)}</dl>' if ds else "") + "</li>" for fig, n, x, ds in items)
    return f'<ul class="mf mf--{len(items)}">{li}</ul>'


def mini_svg(name):
    """小さな図の絵。正面を向けたまま、面の光と影、重なりで質感を出す。斜めの立体にすると縦横の関係が読みにくい（人の指示 2026-12-26「3Dを目的にしない」）。
    濃い面（is-a）は、いちばん先に見る所だけ。色は css の mf-*"""
    gid = lambda k: f"mf-{name}-{k}"
    grad = lambda k, a, b: f'<linearGradient id="{gid(k)}" x1="0" y1="0" x2=".7" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    defs = ("<defs>" + grad("a", "#2c6143", "#143a24") + grad("b", "#dce8d9", "#b9ccb8") + grad("c", "#ffffff", "#e6ebe7") + grad("r", "#cf5a31", "#a03716")
            + f'<filter id="{gid("s")}" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="1" stdDeviation="1" flood-color="#3a3420" flood-opacity=".18"/><feDropShadow dx="0" dy="7" stdDeviation="8" flood-color="#3a3420" flood-opacity=".17"/></filter>'
            + f'<marker id="{gid("m")}" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L6 4L1 7" class="is-l"/></marker></defs>')
    paint = lambda k: f'fill="url(#{gid(k)})" filter="url(#{gid("s")})"'

    def t(x, y, s, c="", size=16):
        return f'<text x="{x}" y="{y}" class="{c}" font-size="{size}">{e(s)}</text>'

    def box(x, y, bw, bh, s, k="c", size=16):
        return f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3" {paint(k)}/>' + t(x + bw / 2, y + bh / 2 + size * 0.36, s, "on-a" if k == "a" else "", size)

    disc = lambda x, y, r, k, c="": f'<circle cx="{x}" cy="{y}" r="{r}" {paint(k)}{f" class={chr(34)}{c}{chr(34)}" if c else ""}/>'
    arrow = lambda x1, y1, x2, y2: f'<path d="M{x1} {y1}L{x2} {y2}" class="is-l" marker-end="url(#{gid("m")})"/>'
    if name == "pest":
        g = "".join(f'<rect x="{x}" y="{y}" width="158" height="102" rx="3" {paint("c")}/>' for x in (18, 184) for y in (14, 124))
        g += t(90, 48, "政治・規制") + t(278, 48, "経済") + t(82, 200, "社会") + t(278, 200, "技術") + disc(180, 120, 47, "a") + t(180, 126, "貴社", "on-a", 17)
    elif name == "force":
        g = box(118, 92, 124, 58, "業界内の競争", "a") + box(122, 10, 116, 44, "新規参入") + box(122, 188, 116, 44, "代替品") + box(10, 99, 78, 44, "売り手") + box(272, 99, 78, 44, "買い手")
        g += arrow(180, 60, 180, 84) + arrow(180, 182, 180, 158) + arrow(92, 121, 111, 121) + arrow(268, 121, 249, 121)
    elif name == "c3":
        # 三角形の頂点に顧客・自社・競合、中央に選ばれる理由（人の指摘 2026-12-26「3C分析は基本三角形で示す」）
        g = '<path d="M180 48 76 190H284Z" class="is-l"/>' + disc(180, 46, 40, "b") + disc(76, 188, 40, "a") + disc(284, 188, 40, "c") + disc(180, 138, 27, "r")
        g += t(180, 52, "顧客") + t(76, 194, "自社", "on-a") + t(284, 194, "競合")
    elif name == "swot":
        g = t(142, 17, "機会", "is-t", 15) + t(284, 17, "脅威", "is-t", 15) + t(34, 85, "強み", "is-t", 15) + t(34, 189, "弱み", "is-t", 15)
        g += box(76, 134, 132, 92, "弱点補強", "b", 18) + box(218, 134, 132, 92, "縮小・撤退", "c", 18) + box(218, 30, 132, 92, "差別化", "b", 18) + box(76, 30, 132, 92, "積極展開", "a", 20)
    elif name == "chain":
        # 帯の高さ＝顧客が認識する価値の大きさ
        steps = (("調達", 44, "c"), ("製造", 148, "a"), ("物流", 56, "c"), ("販売", 72, "c"), ("保守", 128, "b"))
        g = "".join(f'<rect x="{12 + i * 68}" y="{196 - h}" width="60" height="{h}" rx="3" {paint(k)}/>' + t(42 + i * 68, 222, s, "", 15) for i, (s, h, k) in enumerate(steps))
        g += '<path d="M6 196H354" class="is-l"/>' + t(180, 24, "顧客が認識する価値", "is-t", 15)
    else:  # profit：仕事ごとの採算
        g = '<path d="M46 14V202H350" class="is-l"/><path d="M198 22V194M54 108H342" class="is-g"/>'
        g += disc(116, 62, 41, "b") + disc(110, 156, 32, "c") + disc(272, 156, 36, "c") + disc(274, 62, 47, "a")
        g += t(116, 67, "価格改定", "", 15) + t(110, 161, "撤退", "", 15) + t(272, 161, "改善", "", 15) + t(274, 68, "注力", "on-a", 18)
        g += t(198, 226, "利益率", "is-t", 15) + '<text transform="translate(28 108) rotate(-90)" class="is-t" font-size="15">顧客満足度</text>'
    return f'<svg viewBox="0 0 360 240" aria-hidden="true">{defs}{g}</svg>'


def method_svg(name):
    """分析手法の一覧に置く、字のない小さな図。面は is-b（淡い）・is-g（深緑）・is-r（朱。結論の1か所だけ）。--i の順に現れ、最後の形で止まる（css/service-think.css の .mt）"""
    r = lambda x, y, w, h, k="b", i=0: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" class="is-{k}" style="--i:{i}"/>'
    c = lambda x, y, d, k="b", i=0: f'<circle cx="{x}" cy="{y}" r="{d}" class="is-{k}" style="--i:{i}"/>'
    p = lambda d, i=0, k="l": f'<path d="{d}" class="is-{k}" style="--i:{i}"/>'
    g = {
        "tree": p("M52 60H74M74 30V90M74 30H88M74 90H88", 1) + p("M124 30H138M138 14V46M138 14H150M138 46H150M124 90H138M138 74V106M138 74H150M138 106H150", 2) + r(14, 48, 38, 24, "g") + r(88, 20, 36, 20, "b", 1) + r(88, 80, 36, 20, "b", 1) + r(150, 6, 36, 16, "b", 2) + r(150, 38, 36, 16, "r", 4) + r(150, 66, 36, 16, "b", 2) + r(150, 98, 36, 16, "b", 2),
        "pest": r(26, 10, 70, 46, "b", 0) + r(104, 10, 70, 46, "b", 1) + r(26, 64, 70, 46, "b", 2) + r(104, 64, 70, 46, "r", 4) + c(100, 60, 21, "g"),
        "force": p("M100 26V40M100 94V80M46 60H66M154 60H134M96 36l4 4 4-4M96 84l4-4 4 4M62 56l4 4-4 4M138 56l-4 4 4 4", 2) + r(74, 4, 52, 20, "b", 1) + r(74, 96, 52, 20, "b", 1) + r(8, 48, 36, 24, "b", 1) + r(156, 48, 36, 24, "r", 4) + r(70, 44, 60, 32, "g"),
        "c3": p("M100 20 40 98H160Z", 1) + c(100, 22, 18, "g") + c(42, 96, 18, "b", 1) + c(158, 96, 18, "b", 2) + c(100, 72, 15, "r", 4),
        "swot": r(24, 8, 73, 50, "r", 4) + r(103, 8, 73, 50, "b", 1) + r(24, 64, 73, 50, "b", 2) + r(103, 64, 73, 50, "b", 3),
        "chain": "".join(f'<rect x="{18 + i * 34}" y="{104 - h}" width="24" height="{h}" rx="2" class="is-{k} is-up" style="--i:{i}"/>' for i, (h, k) in enumerate(((28, "b"), (88, "r"), (38, "b"), (50, "b"), (68, "g")))) + p("M10 104H190"),
        "seg": r(16, 18, 30, 84, "b") + "".join(r(52 + i * 34, 18 + j * 44, 28, 40, "r" if (i, j) == (0, 0) else "g" if (i, j) == (3, 0) else "b", 4 if (i, j) == (0, 0) else i) for i in range(4) for j in (0, 1)),
        "stp": "".join(c(24 + i * 25, 30 + j * 30, 8, "r" if (i, j) == (3, 1) else "g" if i in (2, 3, 4) else "b", 4 if (i, j) == (3, 1) else 2 if i in (2, 3, 4) else 0) for i in range(7) for j in range(3)),
        "p4": "".join(p(f"M80 {20 + j * 27}H120", j + 1) + r(20, 10 + j * 27, 60, 20, "g") + r(120, 10 + j * 27, 60, 20, "r" if j == 1 else "b", 4 if j == 1 else j) for j in range(4)),
        "path": "".join(p(f"M{12 + i * 36} {20 + i * 7}h26l10 {40 - i * 7}-10 {40 - i * 7}h-26l10-{40 - i * 7}z", 4 if i == 2 else i, "r" if i == 2 else "g" if i == 4 else "b") for i in range(5)),
    }[name]
    return f'<svg viewBox="0 0 200 120" aria-hidden="true">{g}</svg>'


def method_cards(items):
    """分析手法の一覧：番号・小さな図・段階・名前・2行までの説明を、同じ形の札でそろえる（人の共有した画面 2026-12-26 の組み立てを参考にした）。items は (図, 段階, 名前, 説明)"""
    li = "".join(f"<li><i>{n}</i>{method_svg(g)}<p>{e(k)}</p><h3>{lines_html(t)}</h3><p>{e(x)}</p></li>" for n, (g, k, t, x) in enumerate(items, 1))
    return f'<ol class="mt st-play reveal">{li}</ol>'


def whw(rows, heads=(("WHO", "誰に"), ("", "伺うこと"), ("WHAT", "何を伝えるか"), ("HOW", "どう届けるか"))):
    """WHO・WHAT・HOW の表：相手が変われば、伝えることも、届け方も変わる"""
    th = "".join(f'<th scope="col">{f"<b>{a}</b>" if a else ""}<span>{e(b)}</span></th>' for a, b in heads)
    tr = "".join(f'<tr><th scope="row">{e(r[0])}</th>{"".join(f"""<td data-h="{(h[0] + " " + h[1]).strip()}">{menu_links(x, "") if i == len(heads) - 2 else e(x)}</td>""" for i, (h, x) in enumerate(zip(heads[1:], r[1:])))}</tr>' for r in rows)
    return f'<table class="th-whw"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def src_bars(title, unit, rows, on, src, gap=""):
    """根拠の数字の図：結論を題にし、何の数字か・単位を添える。濃い色は on の1本だけ、差は括弧でつないで書く（gap。棒が2本のとき）"""
    full = max(v for _, v in rows)
    li = "".join(f'<div class="th-bar{" is-on" if i == on else ""}"><dt>{e(a)}</dt><dd style="--v: {v / full:.3f}">{v:g}</dd></div>' for i, (a, v) in enumerate(rows))
    return f'<div class="th-src{" has-gap" if gap else ""}"><div><h3>{lines_html(title)}</h3><p>{e(unit)}</p></div><div class="th-src__fig"><dl>{li}</dl>{f"""<p class="th-src__gap">{e(gap)}</p>""" if gap else ""}</div>{src}</div>'


# ---------------------------------------------------------------- 戦略・採用戦略
SEG_NOTE = "相手を9つに分けて1人の声を深く聞く考え方は、西口一希『たった一人の分析から事業は成長する 実践 顧客起点マーケティング』（翔泳社）を参考にしています。"


def strategy_who():
    return seg9(["認知・|未利用", "離反|顧客", "一般|顧客", "ロイヤル|顧客"], ["利用|意向|あり", "利用|意向|なし"],
                ("未認知", "課題が生じた際の、情報収集の経路を調査します。"),
                [("利用をためらう要因を特定し、解消します。", "貴社を選ぶ理由が、伝わっていない層です。"),
                 ("再利用の契機を提供します。", "不満による離反か、接点の不足かを見極めます。"),
                 ("対応可能なサービスの認知を広げます。", "競合との違いが、伝わっていない層です。"),
                 ("選定理由を調査し、訴求の軸とします。", "利便性や習慣による利用が中心で、競合の参入時に離反しやすい層です。")], SEG_NOTE, "右に進むほど、関係性が深い")


BCG_STAY = ("ボストン コンサルティング グループ「New Year, New Job? How Employers Can Retain Staff」（2024年1月）", "https://www.bcg.com/publications/2024/how-to-retain-staff")


# ---------------------------------------------------------------- ホームページ・採用ホームページ
RJP_SRC = ("リクルートマネジメントソリューションズ「Realistic Job Previewがキャリア入社者の組織適応に与える効果について」（2025年12月）", "https://www.recruit-ms.co.jp/research/thesis/0000000264/")


# ---------------------------------------------------------------- 広告・検索・地図・SNS
MAP_SRC = ("Google ビジネス プロフィール ヘルプ「Google のローカル検索結果のランキングを改善するヒント」", "https://support.google.com/business/answer/7091?hl=ja")


# ---------------------------------------------------------------- 求人広告・採用代行
