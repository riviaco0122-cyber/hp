# -*- coding: utf-8 -*-
# build.py の一部：サービスページの、読み物のように組む型（戦略・ブランド構築が手本。人の指摘 2026-12-26「のっぺりして見える」「作り込みがない」）。単独では動かない。
# web_short.py の short_detail_sections が、STORY にキーがあるページをこの型で組む。見た目は css/service-story.css（.st- で始まる。このページだけで読む）。
#
# 決まり
#   ・節ごとに画面の組み方を変える：全面の写真 → 机の上の記録 → 余白だけの一文 → 巨大な数字 → 画面を占める図 → 閲覧枠 → 比べる3行 → 写真の帯 → 開く段階
#   ・1ページの約束は1つ。主役の図も1つ。細かい分析は、開く段階（st_steps）に入れる
#   ・動きは CSS だけ。js/main.js の .reveal が付ける .is-visible をきっかけにし、JS がないとき・動きを減らす設定では、はじめから全部見せる
#   ・事例は web_index.py の WEB_CASES の数字と文だけを使う。別のメニューの支援なら、どのメニューかを書いてリンクする


def st_hero(key, name, alt, w, h):
    """冒頭：画面いっぱいの写真に、約束を1つだけ重ねる"""
    d, s = WEB_DETAIL[key], STORY[key]
    pname = dict(SERVICES)[d["parent"]]
    sep = '<span class="crumbs__sep" aria-hidden="true">/</span>'
    return f"""    <section class="st-hero">
      {photo(name, cls="st-hero__ph", alt=alt, width=w, height=h, lazy=False, priority=True)}
      <div class="container">
        <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a>{sep}<a href="service-{d["parent"]}.html">{e(pname)}</a>{sep}<span aria-current="page">{e(d["name"])}</span></nav>
        <h1><span class="st-hero__label">{e(d["name"])}</span><span class="st-hero__copy">{lines_html(d["message"])}</span></h1>
        <div class="st-hero__foot"><p class="st-hero__lead">{lines_html(s["lead"])}<small>静岡を拠点に、地域企業の事業成長を支援しています。</small></p>
          <div class="st-hero__fee"><p class="wfee__price">{"".join(price_num(*p) for p in d["price"])}</p><p>税別・最低1か月</p></div>
          <div class="whero__btn">{ask_btn(key)}</div></div>
      </div>
    </section>"""


def st_sum(title, rows):
    """支援の概要：冒頭のすぐ次に、結論と、何を・何のために・いくらでを1つの表で伝える。ここだけ読んでも検討できるようにする（人の共有 2026-12-26）。rows は [(項目, 中身, 補足)]"""
    li = "".join(f"<div><dt>{e(t)}</dt><dd><b>{lines_html(b)}</b>{f'<span>{e(x)}</span>' if x else ''}</dd></div>" for t, b, x in rows)
    return f"""    <section class="st-sum" id="summary">
      <div class="container reveal"><div><p class="st-sum__label">支援の概要</p><h2 class="sv-h">{lines_html(title)}</h2></div><dl>{li}</dl></div>
    </section>"""


def st_trouble(title, name, months, rows, last, pains, end):
    """自分のことか：お客様側の記録の表を机の上に大きく置き、増えていく作業と、変わらない結果を見せる。pains は（課題, 主な要因, 打ち手）で、横に読むと話が通る3列の表。締めの一文は、余白だけの画面に置く"""
    n = len(months)
    tr = "".join(f'<tr><th scope="row">{lines_html(t)}</th>{"<td></td>" * a}{"".join(f"""<td class="is-on" style="--i: {i}">実施済み</td>""" for i in range(a, n))}</tr>' for t, a in rows)
    result = "".join(f"<td>{v}<small>件</small></td>" for v in last[1])
    heads = ("課題", "主な要因", "打ち手")
    li = "".join(f'<tr><th scope="row">{lines_html(p)}</th><td data-h="{heads[1]}"><p>{lines_html(why)}</p></td><td data-h="{heads[2]}"><p>{lines_html(a)}</p></td></tr>' for p, why, a in pains)
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    return f"""    <section class="st-desk" id="pains">
      <div class="container">
        <h2 class="st-h reveal">{lines_html(title)}</h2>
        <div class="st-sheet st-play reveal"><p class="st-sheet__bar">{e(name)}</p>
          <div class="tbl-x" tabindex="0" role="region" aria-label="{e(name)}"><table><thead><tr><th scope="col">施策</th>{"".join(f'<th scope="col">{e(m)}</th>' for m in months)}</tr></thead>
          <tbody>{tr}<tr class="is-last"><th scope="row">{e(last[0])}</th>{result}</tr></tbody></table></div></div>
        <table class="st-pains reveal"><thead><tr>{th}</tr></thead><tbody>{li}</tbody></table>
      </div>
      <p class="st-say reveal">{lines_html(end)}</p>
    </section>"""


def st_case(title, menu, big, sub):
    """なぜ信じられるか：結果の数字を、画面でいちばん大きな文字にする。big・sub は dict(id=WEB_CASES のキー, photo, alt, what=何の数字か, did=[(見出し, 中身)])。menu は、どのメニューの支援か（名前, 行き先）"""
    def nums(x):
        a, b = WEB_CASES[x["id"]]["num"]
        return (f'<dl class="st-num"><div><dt>{e(a[0])}</dt><dd>{e(a[1])}<b>{e(a[2])}</b>{e(a[3])}</dd></div>'
                f'<div class="is-after"><dt>{e(b[0])}</dt><dd><span>{e(b[1])}</span><b>{e(b[2])}</b><span>{e(b[3])}</span></dd></div></dl>')
    did = lambda x: f'<dl class="st-did">{"".join(f"<div><dt>{e(t)}</dt><dd>{lines_html(v)}</dd></div>" for t, v in x["did"])}</dl>'
    who = lambda x: f'<p class="st-case__who">{e(WEB_CASES[x["id"]]["who"])}<b>{e(x["what"])}</b></p>'
    voice = next(v for k, v in WEB_CASES[big["id"]]["rows"] if "声" in k)
    return f"""    <section class="st-case" id="case">
      <div class="st-case__ph">{photo(big["photo"], alt=big["alt"], width=1920, height=1282, sizes="(max-width: 899px) 100vw, 60vw")}</div>
      <div class="container">
        <div class="reveal"><h2 class="st-h">{lines_html(title)}</h2><p class="st-case__lead"><a href="{menu[1]}#case">{e(menu[0])}</a>でご支援した2社の実績です。</p></div>
        <div class="st-case__star st-play reveal">{who(big)}{nums(big)}</div>
        <div class="st-case__how reveal"><blockquote><p>{lines_html(voice.replace("40代〜60代の方も", "|40代〜60代の方も|").replace("、", "、|"))}</p><cite>担当者の声</cite></blockquote>{did(big)}</div>
      </div>
      <div class="container"><div class="st-case__sub reveal">{photo(sub["photo"], alt=sub["alt"], width=1536, height=1024, sizes="(max-width: 899px) 100vw, 40vw")}
        <div>{who(sub)}{nums(sub)}{did(sub)}</div></div>
        <p class="st-case__note">成果は、業種・地域・時期により異なります。写真はイメージです。</p></div>
    </section>"""


def st_figure(sid, label, title, lead, body):
    """主役の図：1ページに1つだけ。画面の幅いっぱいを使い、スクロールで組み上がる"""
    return f"""    <section class="st-main" id="{sid}">
      <div class="st-main__head reveal"><p>{e(label)}</p><h2 class="st-h">{lines_html(title)}</h2><p>{e(lead)}</p></div>
      <div class="st-main__fig st-play reveal">{body}</div>
    </section>"""


def st_book(sid, pages, small=False):
    """計画書の閲覧枠：題と説明を読んでから、紙の束の1枚目を大きく見る。pages は [(名前, 説明, 画像, 画像の説明)]。
    切り替えはラジオボタンと CSS だけ。狭い画面では、紙を横に送って読む（名前-sp の画像があれば、それを出す）"""
    tabs = "".join(f'<label><input type="radio" name="book-{sid}"{"" if i else " checked"}><span>{e(t)}</span></label>' for i, (t, *_) in enumerate(pages)) if len(pages) > 1 else ""
    tall = lambda n: os.path.exists(os.path.join(OUT, "images/samples", n + "-sp.webp"))
    li = "".join(f'<figure><figcaption>{f"<b>{e(t)}</b>" if tabs else ""}{e(x)}{"" if tall(n) else "<small>横にスクロールしてご覧ください</small>"}</figcaption><div class="st-page"><a href="images/samples/{n}.webp" target="_blank" rel="noopener">{(shot2 if tall(n) else shot)(n, alt)}</a></div></figure>' for t, x, n, alt in pages)
    head = f'<fieldset class="st-book__tabs"><legend class="visually-hidden">見るページ</legend><div>{tabs}</div></fieldset>' if tabs else ""
    return f'<div class="st-book{" is-small" if small else ""}">{head}<div class="st-book__pages">{li}</div></div>'


def st_plan(title, lead, points, sub, note, pages):
    """計画書：先に、経営の論点を3つ、判断の基準・確定する内容とあわせて見せ、それが残る計画書を続ける。points は（論点の問い, 判断の基準, 確定する内容）。手法の説明だけでは、頼む理由にならない（人の指摘 2026-12-26）"""
    li = "".join(f'<li><p class="st-judge__no">論点{i}</p><h3>{lines_html(q)}</h3><dl><dt>判断の基準</dt><dd>{lines_html(a)}</dd><dt>確定する内容</dt><dd><b>{lines_html(b)}</b></dd></dl></li>' for i, (q, a, b) in enumerate(points, 1))
    return f"""    <section class="st-plan" id="plan">
      <div class="container"><div class="st-plan__head reveal"><h2 class="st-h">{lines_html(title)}</h2><p>{e(lead)}</p></div>
        <ol class="st-judge reveal">{li}</ol>
        <div class="st-plan__doc reveal"><h3>{e(sub)}</h3><p>{e(note)}</p>{st_book("plan", pages)}</div></div>
    </section>"""


# 代表の支援経験（人が確認ずみ 2026-12-26。docs/brand/experience.md）。会社の支援社数ではないので、「代表の経験」と必ず添える
WHY_NUMS = {"web": ("100", "集客支援の経験", "代表社員 石原 佑真の累計です。"),
            "recruit": ("200", "採用支援の経験", "代表社員2名の累計です。|両名とも、リクルートでの勤務経験があります。")}
WHY_REASONS = [("地域の実情に即した|計画", "静岡を拠点に、地域産業の課題解決に取り組んできました。商圏や人員体制を踏まえ、実行可能な計画を策定します。"),
               ("最新の知見を|実務に反映", "都市部で活用されているマーケティング手法を、貴社の規模と体制に合わせて導入します。")]
# AIの活用は、コンサルのメニュー（戦略・採用計画）だけに書く（人の確認 2026-12-26「AIの活用はものによる。コンサルメニューには入れて良い」）
WHY_AI = ("AI活用の|推進", "導入経験がない場合も、効果を見込める業務から段階的な活用をご提案します。")


def st_why(key, title="集客と採用の|支援経験をもとに、|実行できる計画を|策定します。", reasons=WHY_REASONS):
    """なぜ当社か：地方の風景（社長提供の写真。場所は確かめるまで書かない）の空に見出しを置き、代表の経験の数字2つ・理由3つ・経歴を続ける。集客のページは集客の数字が先、採用のページは採用が先"""
    first = WEB_DETAIL[key]["parent"]
    reasons = reasons + ([WHY_AI] if key in ("strategy", "recruit-plan") else [])
    nums = "".join(f'<li><p class="st-why__num"><b>{n}</b>社以上</p><h3>{e(t)}</h3><p>{lines_html(x)}</p></li>' for n, t, x in (WHY_NUMS[k] for k in sorted(WHY_NUMS, key=lambda k: k != first)))
    people = "".join(f"<li><h3>代表社員 {e(n)}</h3><p>{e(t)}</p></li>" for n, t in WEB_DETAIL[key]["people"])
    return f"""    <section class="st-why" id="why">
      <div class="st-why__ph">{photo("terraced-fields", alt="海へ続く谷の棚田と、かやぶきの小屋", width=1620, height=1080)}<div class="container"><h2 class="st-h">{lines_html(title)}</h2></div></div>
      <div class="container">
        <ul class="st-why__nums reveal">{nums}</ul>
        <ul class="st-why__reasons reveal">{"".join(f"<li><h3>{lines_html(t)}</h3><p>{e(x)}</p></li>" for t, x in reasons)}</ul>
        <div class="st-why__who reveal"><ul class="st-people">{people}</ul><a href="about.html" class="wmore">代表の紹介 {ARROW}</a></div>
      </div>
    </section>"""


def st_ways(title, lead, heads, rows):
    """依頼方法の比較表（人の指摘 2026-12-26「比較表の方がパッとわかりやすい」）。heads の先頭が当社。狭い画面では項目の列を固定して横に送る。ほかを下げる言い方はしない。中身の先頭の ○・△ は判定の印になる。全部の列に同じ軸を当て、当社にも △ を付ける"""
    kind = {"○": "yes", "△": "part"}
    mark = lambda x: f'<i class="is-{kind[x[0]]}">{x[0]}</i>{lines_html(x[1:])}' if x[0] in kind else lines_html(x)
    th = "".join(f'<th scope="col"{" class=is-own" if i == 0 else ""}>{lines_html(h)}</th>' for i, h in enumerate(heads))
    tr = "".join(f'<tr><th scope="row">{e(n)}</th>{"".join(f"""<td{" class=is-own" if i == 0 else ""}>{mark(x)}</td>""" for i, x in enumerate(xs))}</tr>' for n, *xs in rows)
    return f"""    <section class="st-ways" id="ways">
      <div class="container reveal"><h2 class="sv-h">{lines_html(title)}</h2><p>{e(lead)}</p>
        <div class="tbl-x" tabindex="0" role="region" aria-label="依頼方法の比較"><table><thead><tr><td></td>{th}</tr></thead><tbody>{tr}</tbody></table></div><p class="st-ways__note"><span>○ 標準で対応</span><span>△ 貴社での対応、または別途費用が必要</span></p></div>
    </section>"""


def st_free(key, title, text, name, alt, w, h):
    """計画だけでも頼める：手元の写真の帯に、約束と相談の入口"""
    return f"""    <section class="st-free" id="free">
      <div class="st-free__band">{photo(name, alt=alt, width=w, height=h)}
        <div class="container reveal"><h2 class="st-h">{lines_html(title)}</h2><p>{e(text)}</p><div class="whero__btn">{ask_btn(key)}</div></div></div>
    </section>"""


def st_steps(title, lead, steps, cards=""):
    """詳しい進め方：一覧で全体を見せ、段階ごとの中身は開いて読む。steps は dict(id, no, title, out, body)。cards は、一覧の上に置く分析手法の札。no が数字の段階を大きく、前後の作業は小さく置く"""
    li = ""
    for x in steps:
        num = isinstance(x["no"], int)
        li += f"""
          <details class="st-step{"" if num else " is-side"}" id="{x["id"]}"><summary><b class="st-step__no">{x["no"] if num else e(x["no"])}</b><h3>{lines_html(x["title"])}</h3><p class="st-step__out"><small>決定事項</small>{e(x["out"])}</p><i aria-hidden="true"></i></summary>
            <div class="st-step__body">{x["body"]}</div></details>"""
    return f"""    <section class="st-flow" id="how">
      <div class="container"><div class="st-flow__head reveal"><div><h2 class="st-h">{lines_html(title)}</h2><p>{e(lead)}</p></div></div>
        {cards}
        <h3 class="st-flow__sub">策定の手順</h3>
        <div class="st-steps reveal">{li}
        </div></div>
    </section>"""


def story_sections(key):
    """この型のページの中身。冒頭からほかのサービスまで"""
    d = WEB_DETAIL[key]
    menus = {m["id"]: m for m in WEB_MENU[d["parent"]]["menus"]}
    css = f'\n    <link rel="stylesheet" href="css/service-story.css?v={asset_version("css/service-story.css")}">'
    more = f'<a href="service-{d["parent"]}.html#menu" class="wmore">サービス一覧 {ARROW}</a>'
    tail = [sv_price(key), sv_flow(key, people=False), sv_band(key, d["cta"]), sv_faq(d["faq"]), sv_next([(menus[i]["href"], menus[i]["name"], [i]) for i in d["next"]], more)]
    return f"""{sv_css()}{css}
    <div class="st">
{(chr(10) * 2).join(STORY[key]["secs"](key) + tail)}
    </div>"""
