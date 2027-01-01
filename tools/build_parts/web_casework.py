# -*- coding: utf-8 -*-
# build.py の一部：読み物のように組む型（web_story.py）の、事例と、ご支援の流れ。単独では動かない。見た目は css/service-story.css（.st-cs・.st-proc）。
#   ・事例：1社1行の表。会社・課題・見直した内容・成果を、開かずに1画面で見比べる
#   ・流れ：段階を列、貴社・当社・受け取るものを行にした工程表。契約の前と後を面で分ける

# 事例の一覧に出す中身。社名の代わりの業種・数字は web_index.py の WEB_CASES が元で、ここには課題と見直した内容の要約だけを置く。
# now・was は数えたものの名前。was が WEB_CASES と違うものを数えているときは num に前の数字を渡し、矢印でつながない。voice は何文目の声か
CASE_BRIEF = {
    "seitai": dict(menu="sns-ads", was="広告前の新規予約", now="3か月後の新規予約", issue="近隣に競合が増え、口コミとチラシの反応が減少", did="関心と来訪のデータで広告を配信し、初めての方向けのページとLINE予約を整備", voice=0),
    "kengakukai": dict(menu="sns-ads", was="広告前の見学会予約", now="6か月後の見学会予約", issue="フリーペーパーと折込チラシが、子育て世代に届きにくい", did="家事のしやすさと収納を伝える15秒の動画を配信し、予約フォームの項目を削減", voice=0),
    "koumuten": dict(menu="search-ads", was="以前の問い合わせ", now="6か月後の見積もり依頼", num=("月", "3", "件"), issue="配信地域が広すぎて、問い合わせ1件に5万円の広告費", did="車で40分以内の商圏に絞り、来訪者に再配信。施工事例を地域と悩みごとに整理", voice=1),
    "reform": dict(menu="website", was="以前の問い合わせ", now="作り直した後の問い合わせ", issue="15年ほど前のホームページを、部分的に直しながら使用", did="全面的に作り直し、検索から見つけてもらうための計画も策定"),
    "ryokan": dict(menu="recruit-site", was="以前の直接応募", now="制作した後の直接応募", issue="会社のホームページに、採用情報を簡単に載せているだけ", did="採用専用のホームページを、会社のホームページとは別に制作"),
}


def case_row(key, link=True):
    """事例の1行。link=True なら、そのサービスのページへつなぐ"""
    x, c = CASE_BRIEF[key], WEB_CASES[key]
    voice = next((v for k, v in c["rows"] if "声" in k), "") if not link else ""
    return dict(who=c["who"], menu=x["menu"], link=link, issue=x["issue"], did=x["did"], was=(x["was"], x.get("num") or c["num"][0][1:]), now=(x["now"], c["num"][-1][1:]),
                diff="num" in x, voice="「" + voice.strip("「」").split("」「")[x["voice"]] + "」" if voice else "")


def st_case(title, lead, cases, note, heads=("会社", "課題", "見直した内容", "成果")):
    """支援の実績：1社を1行にし、開かずに全部を1画面で見比べる表（人の指摘 2026-12-31「事例もめちゃくちゃ見にくい」：開く操作・大きな数字・図をやめ、視線を左から右へ1回動かせば読めるようにする）。
    cases は case_row() か、同じ項目の dict。狭い画面では、1社を1枚の札に組み替える"""
    num = lambda cls, x: f'<span class="{cls}"><small>{e(x[0])}</small><span>{e(x[1][0])}<b>{e(x[1][1])}</b>{e(x[1][2])}</span></span>'
    items = ""
    for x in cases:
        name = e(next(m["name"] for g in WEB_MENU.values() for m in g["menus"] if m["href"] == f"service-{x['menu']}.html"))
        menu = f'<a href="service-{x["menu"]}.html">{name}{ARROW}</a>' if x["link"] else ""
        items += f"""
          <tr><th scope="row"><b>{lines_html(x["who"].replace("（", "|（"))}</b>{menu}</th><td data-h="{heads[1]}">{e(x["issue"])}</td><td data-h="{heads[2]}">{e(x["did"])}</td>
            <td class="st-cs__num{" is-diff" if x["diff"] else ""}">{num("is-was", x["was"])}{num("is-now", x["now"])}</td></tr>"""
        if x["voice"]:
            items += f"""
          <tr class="is-voice"><td colspan="4"><small>担当者の声</small>{e(x["voice"])}</td></tr>"""
    return f"""    <section class="st-case" id="case">
      <div class="container">
        <div class="st-case__head reveal"><h2 class="st-h">{lines_html(title)}</h2><p>{lines_html(lead)}</p></div>
        <table class="st-cs reveal"><thead><tr>{"".join(f'<th scope="col">{h}</th>' for h in heads)}</tr></thead><tbody>{items}
        </tbody></table>
        <p class="st-case__note">{e(note)}</p>
      </div>
    </section>"""


def st_process(title, lead, phases):
    """ご支援の流れ：工程表。phases は [dict(name=契約の前か後か, fee=費用, note=補足, steps=[(段階, 貴社, 当社, 受け取るもの)], terms=[(条件, 中身)])] で、1つ目が契約前、2つ目が契約後。note と terms はなくてもよい。
    狭い画面では、段階ごとの縦の工程表に組み替える"""
    rows = ("貴社", "当社", "受け取るもの")
    n, groups = 0, ""
    for p, cls in zip(phases, ("is-pre", "is-post")):
        li = ""
        for t, *cells in p["steps"]:
            n += 1
            dl = "".join(f'<div class="is-{k}{"" if v else " is-none"}"><dt>{r}</dt><dd>{f"<b>{lines_html(v)}</b>" if k == "get" and v else lines_html(v) if v else "―"}</dd></div>' for k, r, v in zip(("you", "we", "get"), rows, cells))
            li += f'<li><h4><b>{n}</b><span>{lines_html(t)}</span></h4><dl>{dl}</dl></li>'
        note = f'<small>{e(p["note"])}</small>' if p.get("note") else ""
        terms = "".join(f"<div><dt>{e(t)}</dt><dd>{lines_html(x)}</dd></div>" for t, x in p.get("terms", []))
        groups += f'<div class="st-proc__phase {cls}" style="--n: {len(p["steps"])}">{note}<h3><span>{e(p["name"])}</span><b>{e(p["fee"])}</b></h3><ol start="{n - len(p["steps"]) + 1}">{li}</ol>{f"""<dl class="st-proc__terms">{terms}</dl>""" if terms else ""}</div>'
    # 狭い画面では縦に並ぶので、1本の線でつなぎ、契約前と契約後の間に区切りの言葉を置く（人の指摘 2026-12-26「契約前と後が繋がってるの分かりづらい」）
    groups = groups.replace('<div class="st-proc__phase is-post"', '<p class="st-proc__join">内容にご納得いただけたら、ご契約</p><div class="st-proc__phase is-post"')
    side = "".join(f"<span>{r}</span>" for r in rows)
    return f"""    <section class="st-procs" id="flow">
      <div class="container"><div class="st-procs__head reveal"><h2 class="st-h">{lines_html(title)}</h2>{f"<p>{lines_html(lead)}</p>" if lead else ""}</div>
        <div class="st-proc reveal" style="--n: {n}"><p class="st-proc__side" aria-hidden="true">{side}</p>{groups}</div></div>
    </section>"""
