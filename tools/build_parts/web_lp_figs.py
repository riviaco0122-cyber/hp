# -*- coding: utf-8 -*-
# build.py の一部：集客・採用のページの図とグラフ（分析手法・年代別の利用率・広告と記事の違い・広告の費用・採用の分担）。単独では動かない。見た目は css/service-lp.css の「図とグラフ」
#
# 決まり（人の指示 2027-01-02「必要なところは全部排除せず、適切に入れて」）
#   ・図は、お客様の判断（何が違うか・いくらかかるか・どこまで任せられるか）を助けるときだけ置く。当社の作業の手順は図にしない
#   ・調査の数字には出典、仕組みだけを示す図には、その旨を添える


METHOD_FIG = {"ロジックツリー": "tree", "PEST分析": "pest", "5フォース分析": "force", "3C分析": "c3", "SWOT分析": "swot", "バリューチェーン分析": "chain", "顧客の9分類": "seg", "働く人の9分類": "seg", "STP分析": "stp", "4P・4C分析": "p4", "AIDMA・AISAS・SIPS": "path"}


def method_svg(name):
    """分析手法の小さな図（文字なし）。面は is-b（淡い）・is-g（深緑）・is-r（朱。結論の1か所だけ）"""
    r = lambda x, y, w, h, k="b", i=0: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" class="is-{k}"/>'
    c = lambda x, y, d, k="b", i=0: f'<circle cx="{x}" cy="{y}" r="{d}" class="is-{k}"/>'
    p = lambda d, i=0, k="l": f'<path d="{d}" class="is-{k}"/>'
    g = {
        "tree": p("M52 60H74M74 30V90M74 30H88M74 90H88", 1) + p("M124 30H138M138 14V46M138 14H150M138 46H150M124 90H138M138 74V106M138 74H150M138 106H150", 2) + r(14, 48, 38, 24, "g") + r(88, 20, 36, 20, "b", 1) + r(88, 80, 36, 20, "b", 1) + r(150, 6, 36, 16, "b", 2) + r(150, 38, 36, 16, "r", 4) + r(150, 66, 36, 16, "b", 2) + r(150, 98, 36, 16, "b", 2),
        "pest": r(26, 10, 70, 46, "b", 0) + r(104, 10, 70, 46, "b", 1) + r(26, 64, 70, 46, "b", 2) + r(104, 64, 70, 46, "r", 4) + c(100, 60, 21, "g"),
        "force": p("M100 26V40M100 94V80M46 60H66M154 60H134M96 36l4 4 4-4M96 84l4-4 4 4M62 56l4 4-4 4M138 56l-4 4 4 4", 2) + r(74, 4, 52, 20, "b", 1) + r(74, 96, 52, 20, "b", 1) + r(8, 48, 36, 24, "b", 1) + r(156, 48, 36, 24, "r", 4) + r(70, 44, 60, 32, "g"),
        "c3": p("M100 20 40 98H160Z", 1) + c(100, 22, 18, "g") + c(42, 96, 18, "b", 1) + c(158, 96, 18, "b", 2) + c(100, 72, 15, "r", 4),
        "swot": r(24, 8, 73, 50, "r", 4) + r(103, 8, 73, 50, "b", 1) + r(24, 64, 73, 50, "b", 2) + r(103, 64, 73, 50, "b", 3),
        "chain": "".join(f'<rect x="{18 + i * 34}" y="{104 - h}" width="24" height="{h}" rx="2" class="is-{k}"/>' for i, (h, k) in enumerate(((28, "b"), (88, "r"), (38, "b"), (50, "b"), (68, "g")))) + p("M10 104H190"),
        "seg": r(16, 18, 30, 84, "b") + "".join(r(52 + i * 34, 18 + j * 44, 28, 40, "r" if (i, j) == (0, 0) else "g" if (i, j) == (3, 0) else "b", 4 if (i, j) == (0, 0) else i) for i in range(4) for j in (0, 1)),
        "stp": "".join(c(24 + i * 25, 30 + j * 30, 8, "r" if (i, j) == (3, 1) else "g" if i in (2, 3, 4) else "b", 4 if (i, j) == (3, 1) else 2 if i in (2, 3, 4) else 0) for i in range(7) for j in range(3)),
        "p4": "".join(p(f"M80 {20 + j * 27}H120", j + 1) + r(20, 10 + j * 27, 60, 20, "g") + r(120, 10 + j * 27, 60, 20, "r" if j == 1 else "b", 4 if j == 1 else j) for j in range(4)),
        "path": "".join(p(f"M{12 + i * 36} {20 + i * 7}h26l10 {40 - i * 7}-10 {40 - i * 7}h-26l10-{40 - i * 7}z", 4 if i == 2 else i, "r" if i == 2 else "g" if i == 4 else "b") for i in range(5)),
    }[name]
    return f'<svg viewBox="0 0 200 120" aria-hidden="true">{g}</svg>'


def lp_methods(title, groups):
    """コンサルの2ページ：10の分析手法を、手法ごとの小さな図と、何を明らかにするかの一言で並べる"""
    items = [(t, n, x) for t, ms in groups for n, x in ms]
    li = "".join(f"<li>{method_svg(METHOD_FIG[n])}<p>{e(t)}</p><h3>{wb_dot(n)}</h3><p>{wb_dot(x) if "・" in x else e(x)}</p></li>" for t, n, x in items)
    return f"""    <section class="lp-sec lp-methods" id="methods">
      <div class="container">{lp_head("methods", title)}<ol class="reveal">{li}</ol></div>
    </section>"""


def wb_dot(t):
    """手法の名前と説明：「・」の後ろと「バリューチェーン」の切れ目だけで折り返す"""
    return e(t).replace("・", "・<wbr>").replace("バリューチェーン", "バリュー<wbr>チェーン")


# 年代別の利用率（%）。総務省の調査の10代〜70代（原典は 2026-12-23 に確認）
SNS_USE = [("youtube", "YouTube", (95.0, 96.3, 94.0, 91.6, 84.9, 72.6, 48.5)), ("instagram", "Instagram", (69.3, 82.6, 76.6, 67.1, 54.4, 36.1, 15.8)), ("tiktok", "TikTok", (67.9, 61.5, 44.7, 42.6, 32.2, 21.2, 11.1))]


def fig_sns_age():
    """SNS運用：届けたい顧客の年代に、どのSNSが届くか。色の濃さ＝利用率"""
    def row(i, n, vs):
        return f'<tr><th scope="row">{media_icons([i])}<span>{n}</span></th>' + "".join(f'<td style="--v:{v:.0f}%"{" class=is-hi" if v >= 50 else ""}>{int(v + 0.5)}</td>' for v in vs) + "</tr>"
    ages = "".join(f'<th scope="col">{a}<small>代</small></th>' for a in range(10, 80, 10))
    return f"""<div class="lp-age reveal"><h3>{lines_html("顧客の年代に合わせて、|使うSNSを選びます。")}</h3><table><caption>年代別のSNSの利用率（%）</caption><thead><tr><td></td>{ages}</tr></thead><tbody>{"".join(row(*r) for r in SNS_USE)}</tbody></table>
          {proof_src("利用していると答えた人の割合です。", [("総務省情報通信政策研究所「令和7年度 情報通信メディアの利用時間と情報行動に関する調査」", "https://www.soumu.go.jp/main_content/001079136.pdf")])}</div>"""


def fig_seo():
    """SEO：広告は止めると入口がなくなり、記事は積み重なって残る。仕組みだけの図なので、目盛りと数字は付けない"""
    bars = lambda vs: "".join(f'<i{" class=is-off" if not v else ""} style="--h:{v or 62}%"></i>' for v in vs)
    row = lambda c, t, x, vs, tag: f'<li class="{c}"><h3>{t}</h3><p>{x}</p><div aria-hidden="true">{bars(vs)}<span>{tag}</span></div></li>'
    return f"""<div class="lp-stock"><p>検索から見つかる入口の数</p><ul>{row("is-ad", "広告", "停止すると、入口がなくなる", (62, 62, 62, 62, 0, 0, 0, 0), "停止")}{row("is-seo", "記事", "公開した分だけ、残り続ける", (12, 24, 36, 48, 60, 72, 84, 96), "")}</ul><p>仕組みを示した図です。表示される順位や件数を保証するものではありません。</p></div>"""


def fig_ad_fee():
    """広告の料金：広告費と手数料（20%・最低3万円）を足した、1か月の合計"""
    rows = [(a, max(3, a * 0.2)) for a in (10, 20, 30)]
    top = max(a + f for a, f in rows)
    li = "".join(f'<li><span>広告費{a}万円の場合</span><div style="--w:{(a + f) / top * 100:.1f}%"><i style="flex:{a}">{a}万円</i><i style="flex:{f:g}">{f:g}</i></div><b>{a + f:g}<small>万円</small></b></li>' for a, f in rows)
    return f"""<div class="lp-sum reveal"><h3>1か月の費用の合計</h3><p><span>広告費</span><span>当社の手数料（万円）</span></p><ol>{li}</ol></div>"""


def fig_share():
    """採用代行：応募から採用までのうち、どこを当社が担当し、どこが貴社に残るか"""
    us, you = ["求人票の作成", "スカウト", "応募者への連絡", "面接の日程調整"], ["面接", "採用の決定"]
    box = lambda c, t, xs: f'<div class="{c}"><h3>{t}</h3><ol>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ol></div>'
    return f"""<div class="lp-share reveal">{box("is-us", "当社が担当", us)}{box("is-you", "貴社が担当", you)}</div>"""
