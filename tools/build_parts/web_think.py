# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページで、当社の考え方（原因の見分け方・相手の決め方・直す順番）を見せる節。単独では動かない。見た目は css/service-think.css
#
# 決まり（docs/service-pages/briefs.md「内容の作り方」。人の指摘 2026-12-25「内容自体が浅い。スクラップ&ビルド」）
#   ・作業の名前を並べない。「なぜ起きるか → どこで見分けるか → 何から直すか」を書く
#   ・原因は「よくある原因」として書き、読む人の会社を決めつけない。成果の数字や割合を作らない
#   ・料金に含まない作業を、当社がすることとして書かない


def _th(items):
    return "".join(f"<th scope=\"col\">{e(x)}</th>" for x in items)


def diag(sid, title, lead, heads, rows, cls="sv-case sc-dark", foot=""):
    """上から順に狭くなる帯（段階）と、段階ごとの説明2つ。rows は (段階, 見るもの, 説明1, 説明2)。上から順に確かめる、という読み方をさせる"""
    n = len(rows)
    li = "".join(f'<tr><th scope="row"><span class="th-step" style="--w: {100 - i * 46 / (n - 1):.0f}%"><b>{e(a)}</b><small>{e(b)}</small></span></th>'
                 f'<td data-h="{e(heads[1])}">{e(c)}</td><td data-h="{e(heads[2])}" class="is-do">{menu_links(x, "")}</td></tr>' for i, (a, b, c, x) in enumerate(rows))
    return sec(sid, title, f'<table class="th-diag"><thead><tr>{_th(heads)}</tr></thead><tbody>{li}</tbody></table>{foot}', cls, lead)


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


def pages_q(sid, title, lead, items, foot, src=""):
    """6つのページが、見る人のどの疑問に答えるか。items は (画面の名前, 幅, 高さ, ページの名前, 疑問, 載せること)"""
    li = "".join(f'<li>{shot(img, f"「{t}」のページの見本", w, h)}<div><p>{e(t)}</p><h3>{lines_html("「" + q + "」")}</h3><p>{e(x)}</p></div></li>' for img, w, h, t, q, x in items)
    return sec(sid, title, f'{src}<ol class="th-pages">{li}</ol>{foot}', "", lead)


# ---------------------------------------------------------------- 戦略・採用戦略
SEG_NOTE = "相手を9つに分けて1人の声を深く聞く考え方は、西口一希『たった一人の分析から事業は成長する 実践 顧客起点マーケティング』（翔泳社）を参考にしています。"


def strategy_who():
    return seg9(["認知・|未利用", "離反|顧客", "一般|顧客", "ロイヤル|顧客"], ["利用|意向|あり", "利用|意向|なし"],
                ("未認知", "課題が生じた際の、情報収集の経路を調査します。"),
                [("利用をためらう要因を特定し、解消します。", "貴社を選ぶ理由が、伝わっていない層です。"),
                 ("再利用の契機を提供します。", "不満による離反か、接点の不足かを見極めます。"),
                 ("対応可能なサービスの認知を広げます。", "競合との違いが、伝わっていない層です。"),
                 ("選定理由を調査し、訴求の軸とします。", "利便性や習慣による利用が中心で、競合の参入時に離反しやすい層です。")], SEG_NOTE, "右に進むほど、関係性が深い")


def recruit_who():
    return seg9(["知って|いるが、|応募して|いない", "辞めた人", "入って|間もない|人", "長く|働く人"], ["ここで|働きたい", "ほか|でもよい"],
                ("会社を|知らない", "仕事を探し始める前に、知ってもらう方法を考えます。"),
                [("何が不安で、応募を迷うのか。", "この会社で働く理由が、届いていません。"),
                 ("事情が変われば、また一緒に働けます。", "辞めた本当の理由を伺い、職場を見直します。"),
                 ("入る前の期待と、合っていたことを伺います。", "聞いていた話との違いに、早く気づきます。"),
                 ("続けている理由が、求人で伝える魅力になります。", "声がかかれば移ります。先に話を聞きます。")], SEG_NOTE, "右へ行くほど、関係が深い")


def recruit_plan_need(d):
    """採用の前に、事業から必要な仕事を決める。採る以外の埋め方も並べて比べる"""
    rows = [("新しく採る", "毎日あり、これから増える仕事", "一人前になるまで、誰が教えるか"),
            ("今いる人に任せる", "やってみたい人がいる仕事", "その人の今の仕事を、誰が引き継ぐか"),
            ("外に頼む", "忙しい時期だけの仕事、専門の仕事", "やり方が、社内に残らなくてもよいか"),
            ("減らす、やめる", "なくなっても、お客様が困らない仕事", "長年の習慣で続けていないか")]
    tr = "".join(f'<tr><th scope="row">{e(a)}</th><td data-h="向いている仕事">{e(b)}</td><td data-h="決める前に確かめること">{e(c)}</td></tr>' for a, b, c in rows)
    body = f"""<div class="th-issue"><table class="th-whw"><thead><tr><th scope="col"><span>足りない手の埋め方</span></th><th scope="col"><span>向いている仕事</span></th><th scope="col"><span>決める前に確かめること</span></th></tr></thead><tbody>{tr}</tbody></table>
          {sheet_fig("need", "計画書の「足りない時間」のページの見本。1日の必要な人数と今いる人数を1時間ごとに比べ、15時から20時が足りないことを示している")}</div>"""
    return sec("need", "求人を出す前に、|足りない仕事を|見つけます。", body, "sv-sec--soft", "辞めた人の代わりを同じ条件で募集すると、同じ理由でまた辞めることがあります。1年後の事業から逆算して、どの仕事が、いつ、どれだけ足りないかを先に決めます。")


BCG_STAY = ("ボストン コンサルティング グループ「New Year, New Job? How Employers Can Retain Staff」（2024年1月）", "https://www.bcg.com/publications/2024/how-to-retain-staff")


def recruit_plan_stay(d):
    """定着：条件は土台、続ける理由は別。入社したあとに聞くことまで決める"""
    two = [("土台になる条件", "足りないと、選ばれない", ["給与と手当", "休みと、働く時間", "雇用の安定", "仕事に使う道具"]), ("続ける理由", "条件だけでは、生まれない", ["仕事を認めてもらえる", "公平に扱われる", "上司に相談できる", "できる仕事が増えていく"])]
    li = "".join(f'<li{" class=is-on" if i else ""}><h3>{e(a)}</h3><p>{e(b)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></li>' for i, (a, b, xs) in enumerate(two))
    ask = [("1週間", "聞いていた仕事と、違うことはあったか"), ("1か月", "困ったとき、誰に聞いているか"), ("3か月", "ここで続けるために、足りないものは何か")]
    al = "".join(f"<li><h4>{e(a)}</h4><p>{e(b)}</p></li>" for a, b in ask)
    src = src_bars("上司に満足している人ほど、|離職は少ない", "離職の起こりやすさ（とても不満な人を100とする）", [("とても不満", 100), ("とても満足", 28)], 1, proof_src("8か国の働く人、11,000人の調査をもとにした分析。", [BCG_STAY]), gap="72%少ない")
    body = f'{src}<ul class="th-two th-base">{li}</ul><div class="sa-lack"><h3>入社したあとに、|<br>聞くこと</h3><ul>{al}</ul></div>'.replace("|", "")
    return sec("stay", "長く働く理由は、|条件の先に|あります。", body, "", "給与や休みを良くしても、人が辞め続けることがあります。条件は会社を選ぶときの土台で、続ける理由は、入社したあとの毎日の中で決まるからです。")


def recruit_plan_who(d):
    return sec("who", "募集の前に、|今いる人の話を|聞きます。", recruit_who(), "sv-case is-light th-paper", "年齢や経験で「どんな人がほしいか」を決めても、その人が御社を選ぶ理由は出てきません。会社との関係と気持ちで9つに分け、長く働いている人と、辞めた人の声から始めます。")


def recruit_plan_whw(d):
    rows = [("今、仕事を探している人", "何と比べ、何が決め手になるか", "給与や休みに加えて、任せる仕事と、教わり方", "求人広告、採用ホームページ"),
            ("まだ探していない人", "今の仕事の、どこに迷いがあるか", "働く人の様子と、会社が目指していること", "SNSの広告、社員からの紹介"),
            ("前に働いていた人", "辞めたあと、事情は変わったか", "変わったことと、今頼みたい仕事", "電話や手紙で、直接の連絡"),
            ("入社が決まった人", "働き始める前の、心配ごとは何か", "初日の予定と、困ったときに聞ける人", "入社の前の連絡、最初の3か月の面談")]
    return sec("sort", "相手ごとに、|伝えることを|変えます。", whw(rows), "sv-sec--soft", "全員に同じ求人票を見せても、響く所は人によって違います。誰から始めるかを決め、伝えることと方法を組み合わせます。")


def recruit_plan_numbers(d):
    rows = [("求人を見る", "見られた回数", "職種名が、探す人の使う言葉と違う", "職種名と、求人を出す場所"),
            ("応募する", "応募の数", "仕事の中身や、一緒に働く人が見えない", "求人票と、採用ホームページ"),
            ("面接に来る", "面接に来た割合", "返事が遅い。日程が合わない", "返事の早さと、面接の時間帯"),
            ("入社する", "内定を受けた割合", "決め手が、条件のほかに伝わっていない", "面接で伝えることと、入社までの連絡"),
            ("働き続ける", "3か月後・1年後に働いている人", "聞いていた仕事と、実際が違う", "求人の書き方と、受け入れ方")]
    return diag("numbers", "人数は、|後ろから数えます。", "「何人応募が来たか」ではなく「1年後に何人働いているか」から逆算します。止まっている段階が分かれば、求人広告にお金を足す前に、直す所が決まります。", ["段階と、見る数字", "よくある原因", "先に見直すこと"], rows)


# ---------------------------------------------------------------- ホームページ・採用ホームページ
def website_design(d):
    q = [("自分の困りごとを、|頼める会社か", "誰の、どんな困りごとを引き受けるのか。最初の画面で分かるようにします。"),
         ("何を、いくらで|頼めるのか", "頼める範囲と料金の目安、頼んだあとの流れ。"),
         ("どんな人が|やっているのか", "代表の考えと経歴、会社の歩み。"),
         ("相談したら、|どうなるのか", "返事が来るまでの目安と、相談で聞くこと。"),
         ("こんなことを|聞いてもよいか", "断るとき、急ぐとき、遠いとき。電話では聞きにくいことに答えます。"),
         ("連絡先を|書いても安心か", "個人情報を何に使い、どう守るか。")]
    keys = ["top", "service", "company", "contact", "faq", "privacy"]
    items = [(f"nokiba-{k}-card", 1200, 800, t, a, x) for k, (t, _), (a, x) in zip(keys, d["pages"], q)]
    foot = sv_more("6つのページに載せるもの", [(t, e(x)) for t, x in d["pages"]]) + sv_more(d["spec_title"], [(t.replace("|", ""), e(x)) for t, x in d["spec"]])
    return pages_q("pages", "頼む前の疑問に、|1ページずつ|答えます。", "会社が言いたいことではなく、頼む人が確かめたいことの順に組み立てます。どのプランにも、この6つのページが入ります。", items, foot)


def recruit_site_first(d):
    steps = [("話を聞く", "長く働いている方が、なぜ入社し、なぜ続けているのかを伺います。経営者が思う魅力と違うこともあります。"),
             ("来てほしい人を決める", "活躍している方に共通する、仕事の選び方を見つけます。経験や年齢より先に、ここを決めます。"),
             ("伝えることを選ぶ", "その人の決め手になる事実を選びます。「風通しがよい」ではなく、昨日あった出来事で書きます。")]
    li = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in steps)
    return sec("first", "デザインの前に、|誰に来てほしいかを|決めます。", f'<ol class="th-arrow">{li}</ol>', "sv-sec--soft", "きれいなページで応募が増えても、会社に合わない人ばかりなら、採用は進みません。つくる前の話し合いで、ページの中身が決まります。")


def recruit_site_design(d):
    q = [("自分に関係のある|会社か", "どんな人と、何を目指しているのか。"),
         ("自分にできるか。|力が付くか", "任せる仕事の範囲と、覚えていく順番。大変なところも書きます。"),
         ("どんな人と|働くのか", "入社した理由と、続けている理由。"),
         ("条件は|合っているか", "給与の決まり方、休み、選考の流れ。「応相談」で済ませません。"),
         ("面接では|聞きにくいこと", "残業、休みの取り方、入社してすぐの過ごし方。"),
         ("応募したら、|どうなるのか", "いつ、誰から、どんな連絡が来るか。")]
    keys = ["top", "work", "people", "terms", "faq", "form"]
    items = [(f"minamo-{k}-card", 1000, 760, t, a, x) for k, (t, *_), (a, x) in zip(keys, d["pages"], q)]
    foot = sv_more("6つのページに載せるもの", [(t, e(x)) for t, x, *_ in d["pages"]]) + sv_more(d["spec_title"], [(t.replace("|", ""), e(x)) for t, x in d["spec"]])
    when = [("応募を考えるとき", survey_value("recruit-site", "応募を考えるとき")), ("面接の準備", survey_value("recruit-site", "面接の準備をするとき")), ("採用の決定後", survey_value("recruit-site", "採用が決まったあと"))]
    src = src_bars("最も見られるのは、|応募を考えるとき", "会社のホームページや採用サイトを見る時期（複数回答、%）", when, 0, src_line("recruit-site", f"アルバイトを探す人に聞いた、2024年7〜8月の調査。割合は、会社のホームページや採用サイトを見る人（{survey_value('recruit-site', '見る')}%）のうち。"))
    return pages_q("pages", "応募を決めるまでの疑問に、|1ページずつ|答えます。", "求人票を見た人は、応募の前に会社のページを確かめます。そこで見つからなかった答えは、不安のまま残ります。", items, foot, src)


RJP_SRC = ("リクルートマネジメントソリューションズ「Realistic Job Previewがキャリア入社者の組織適応に与える効果について」（2025年12月）", "https://www.recruit-ms.co.jp/research/thesis/0000000264/")


def recruit_site_real(d):
    body = f"""<p>良いことだけを読んで入社した人は、大変なことを、働き始めてから知ることになります。忙しい時期や、慣れるまでに苦労することも、先に伝えます。</p><p>入社前に仕事の実際を伝えると、期待とのずれが減り、職場になじみやすくなることが、研究でも報告されています。</p>{proof_src("", [RJP_SRC])}"""
    return sv_plate("real", "大変なことも、|載せます。", body, "b-two-talk-sea-window", "窓ぎわの机で、向かい合って話す二人", 1536, 1024, "50% 35%", "is-r")


# ---------------------------------------------------------------- 広告・検索・地図・SNS
def search_numbers(d):
    rows = [("広告が出る", "表示された回数", "地域や言葉を絞りすぎている。予算が昼に切れている", "地域、時間、1日の予算"),
            ("押される", "押された割合", "検索した困りごとと、広告文が合っていない", "広告文の1行目"),
            ("問い合わせる", "問い合わせた割合", "広告で言ったことが、開いたページにない", "ページの最初の画面と、連絡の方法"),
            ("契約になる", "契約になった割合", "頼みたい仕事と違う相談が来ている", "広告を出す言葉と、出さない言葉")]
    return diag("numbers", "広告費を足す前に、|止まっている所を|探します。", "問い合わせが少ない理由は、1つではありません。上から順に数字を見て、最初に止まっている所から直します。", ["段階と、見る数字", "よくある原因", "先に直すこと"], rows, "sv-sec--soft th-paper")


def seo_intent(d):
    rows = [("今、頼みたい", "依頼に一番近い", "雨漏り 修理 みどり浜市", "サービスのページを直す"),
            ("比べている", "見積もりを取る前", "屋根 葺き替え 費用", "料金と、選び方の記事"),
            ("直し方を知りたい", "自分で直せるか迷う", "雨漏り 原因 調べ方", "原因の見分け方の記事"),
            ("まだ困っていない", "依頼までは遠い", "屋根 何年 もつ", "あとから書く")]
    return diag("words", "依頼に近い言葉から、|順に書きます。", "検索する人が多い言葉ほど、依頼からは遠いことがあります。読まれる数だけを追うと、記事は増えても問い合わせは増えません。", ["検索する人の気持ち", "検索の例", "つくるもの"], rows, "sv-sec--soft th-paper is-first")


def seo_only(d):
    xs = [("調べれば分かること", "ほかの記事にもある説明。AIの答えだけで足りてしまいます。", False), ("御社しか知らないこと", "現場で見た原因、断った工事と理由、お客様が迷った所。お話を伺って、ここを書きます。", True)]
    return sec("only", "御社にしか|書けないことを、|伺います。", f'<ul class="th-two">{"".join(f"""<li{" class=is-on" if on else ""}><h3>{e(a)}</h3><p>{e(b)}</p></li>""" for a, b, on in xs)}</ul>')


MAP_SRC = ("Google ビジネス プロフィール ヘルプ「Google のローカル検索結果のランキングを改善するヒント」", "https://support.google.com/business/answer/7091?hl=ja")


def map_rank(d):
    xs = [("距離", "探している場所からの近さ", "変えられません", "だから「どこでも1番」とは、お約束しません。", False),
          ("関連性", "探している言葉と、店の情報が合っているか", "変えられます", "業種、サービス、説明文を、お客様が使う言葉でそろえます。", True),
          ("知名度", "口コミやホームページから、広く知られているか", "時間をかけて変えます", "口コミへの返信を続け、ホームページの住所や時間とも食い違いをなくします。", True)]
    li = "".join(f'<li{" class=is-on" if on else ""}><h3>{e(a)}</h3><p>{e(b)}</p><b>{e(c)}</b><p>{e(x)}</p></li>' for a, b, c, x, on in xs)
    return sec("rank", "地図に出る順番は、|3つで決まります。", f'<ol class="th-three">{li}</ol>{proof_src("Googleの説明をもとに、当社がすることを書き足しました。", [MAP_SRC])}', "", "変えられないことにお金を使わず、変えられることから整えます。")


def sns_ads_angles(d):
    xs = [("過ごし方を見せる", "平日の夜を、|部屋食で。", "62% 70%", "休みの過ごし方を探している人へ"), ("不安を消す", "お子さんと、|気がねなく。", "20% 60%", "行きたいが、迷っている人へ"), ("きっかけを伝える", "窓の紅葉は、|11月の終わりまで。", "90% 20%", "いつか行きたい、と思っている人へ")]
    li = "".join(f'<li><div class="th-ad">{pic("u-ryokan-table", "座卓と座椅子のある和室" if not i else "", pos)}<p>{br(copy)}</p></div><h3>{e(t)}</h3><p>{e(who)}</p></li>' for i, (t, copy, pos, who) in enumerate(xs))
    return sec("does", "同じ写真でも、|伝えることを変えて|比べます。", f'<ol class="th-ads">{li}</ol>', "sv-case sc-dark", "どの言葉で手が止まるかは、出してみるまで分かりません。切り口を変えて何通りかつくり、反応のよいものに予算を寄せます。")


def sns_ads_numbers(d):
    rows = [("目に入る", "同じ人に出た回数", "同じ画像を、同じ人に何度も見せている", "画像の入れ替えと、見せる範囲"),
            ("手が止まる", "押された割合", "誰に向けた話か、最初に伝わらない", "最初の1枚と、1行目"),
            ("予約する", "予約した割合", "広告を見たあと、次にすることが分からない", "開くページと、予約の方法")]
    return diag("numbers", "「いいね」の数では、|決めません。", "反応が多い広告と、予約につながる広告は、同じとは限りません。予約や問い合わせまで数えて、続ける広告を決めます。", ["段階と、見る数字", "よくある原因", "先に直すこと"], rows, "sv-sec--soft th-paper")


def sns_pillars(d):
    xs = [("autumn-garden", "紅葉した庭と池", "知ってもらう", "季節の景色、町の行事", "初めて見た人の数"), ("u-cafe-counter", "カウンターに置いたコーヒー", "信じてもらう", "仕込みの様子、素材を選ぶ理由", "保存された数"),
          ("u-ryokan-table", "座卓と座椅子のある和室", "選んでもらう", "お品書き、料金、席の様子", "プロフィールを開いた数"), ("u-cycle-shopfront", "のれんの掛かった町の店", "来てもらう", "お休み、見ごろ、予約の空き", "道順や予約が押された数")]
    li = "".join(f'<li>{pic(p, alt)}<h3>{e(t)}</h3><p>{e(x)}</p><p class="th-see"><span>見る数字</span>{e(n)}</p></li>' for p, alt, t, x, n in xs)
    return sec("pillars", "投稿には、|4つの役割があります。", f'<ol class="th-pillars">{li}</ol>', "sv-sec--soft", "お知らせだけが続くと、見る人は離れます。知ってから来店するまでの順に役割を分け、足りないものを補います。")


# ---------------------------------------------------------------- 求人広告・採用代行
def recruit_ads_numbers(d):
    rows = [("見られる", "表示された回数", "職種名が、仕事を探す人の使う言葉と違う", "職種名と、出す場所"),
            ("開かれる", "開かれた割合", "一覧に並んだとき、ほかの求人と同じに見える", "題と、最初の画像"),
            ("応募する", "応募した割合", "仕事の中身や、教わり方が分からない", "広告文と、開くページ"),
            ("面接に来る", "面接に来た割合", "良いことだけが書かれ、期待とずれている", "大変なところと、必要な条件の書き方")]
    return diag("numbers", "広告費を足すのは、|最後です。", "応募が来ないとき、先に予算を増やすと、同じ理由で離れる人が増えるだけです。求人の中身、応募の入り口、予算の順に直します。", ["段階と、見る数字", "よくある原因", "先に直すこと"], rows, "sv-sec--soft th-paper")


def recruit_rpo_scope(d):
    rows = [("募集の準備", "求人票を書き、求人を管理する", "仕事の話をする"), ("声をかける", "合いそうな人を探し、スカウトを送る", "会いたい人を選ぶ"), ("応募への返事", "お礼、質問への返事、日程の調整", "面接できる時間を知らせる"),
            ("面接と判断", "", "面接をして、採用を決める"), ("採用のあと", "入社の日までの、質問への返事", "迎える準備をする"), ("振り返り", "段階ごとの人数と、辞退の理由を報告する", "次に変えることを決める")]
    tr = "".join(f'<tr><th scope="row">{e(a)}</th><td data-h="当社">{e(b) if b else "—"}</td><td data-h="御社" class="is-you">{e(c)}</td></tr>' for a, b, c in rows)
    return sec("data", "面接と判断のほかは、|当社が引き受けます。", f'<table class="th-scope"><thead><tr>{_th(["段階", "当社", "御社"])}</tr></thead><tbody>{tr}</tbody></table>', "", "一部だけでも頼めます。文面と返事の決まりは、始める前に一緒に決めます。")


def recruit_rpo_numbers(d):
    rows = [("スカウトを送る", "返事が来た割合", "全員に、同じ文面を送っている", "その人の経歴の、どこを見たかを書く"),
            ("応募が来る", "面接に進んだ割合", "求人票と、現場の仕事が違っている", "現場の方に伺い、求人票を書き直す"),
            ("面接をする", "面接に来た割合", "返事が遅く、ほかの会社が先に決まる", "返事の早さと、候補の日の出し方"),
            ("採用を伝える", "入社した割合", "面接のあと、連絡が途切れている", "入社の日までの、連絡の回数と中身")]
    return diag("numbers", "作業を代わるだけでは、|採用は変わりません。", "どの段階で、何人が、なぜ離れたか。理由を残して報告し、求人票と連絡の仕方を毎月直します。", ["段階と、見る数字", "よくある原因", "当社が直すこと"], rows)
