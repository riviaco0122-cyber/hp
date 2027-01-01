# -*- coding: utf-8 -*-
# build.py の一部：サービスページの、読み物のように組む型（戦略・ブランド構築が手本。人の指摘 2026-12-26「のっぺりして見える」「作り込みがない」）。単独では動かない。
# web_detail.py の detail_page が、STORY のページをこの型で組む。見た目は css/service-story.css（.st- で始まる。このページだけで読む）。
#
# 決まり
#   ・最初に全体を見せる：支援の概要・必要な理由・このページの内容を、冒頭のすぐ次に小さくまとめる。課題の場所が分からない人でも、読む所を選べるようにする（人の指摘 2026-12-31「スクロールしないと全容が分からない」）
#   ・施策と作業には「なぜ必要か」を短く添える（NEED・web_ops.py の行う理由）。お客様の課題の原因は、1つに決めて書かない
#   ・同じ意味なら短い方にする。補足は、なくても判断できるなら置かない（人の指摘 2027-01-01「足し算ではなく引き算」）
#   ・節ごとに画面の組み方を変える：全面の写真 → 机の上の記録 → 余白だけの一文 → 3社の実績（web_casework.py） → 画面を占める図 → 閲覧枠 → 比べる3行 → 写真の帯 → 開く段階 → 工程表（web_casework.py）
#   ・1ページの約束は1つ。主役の図も1つ。細かい分析は、開く段階（st_steps）に入れる
#   ・動きは CSS だけ。js/main.js の .reveal が付ける .is-visible をきっかけにし、JS がないとき・動きを減らす設定では、はじめから全部見せる
#   ・事例は web_index.py の WEB_CASES の数字と文だけを使う。別のメニューの支援なら、どのメニューかを書いてリンクする


# 冒頭の右に置く、できあがるものの画面：（並べ方, [(見本の画像, 説明)], [媒体のロゴ]）。pair＝横長と縦長、docs＝書類2枚、trio＝縦長3枚
HERO = {
    "marketing": ("pair", [("t-inn-pc", "宿のホームページのトップページ"), ("x-g-kiki", "検索広告を開いた先の、料金のページ")], ["google-ads", "instagram", "tiktok", "line"]),
    "recruit": ("pair", [("s-r-top", "旅館の採用ホームページのトップページ"), ("g-j1", "求人の広告の画面")], ["instagram", "tiktok", "linkedin", "line"]),
    "strategy": ("docs", [("p-who", "集客戦略の計画書。優先する顧客の層を示すページ"), ("p-sum", "集客戦略の計画書の要約")], []),
    "website": ("pair", [("s-top", "工務店のトップページ。「古い家を、これからも住める家に。」の見出しと、障子から光の入る座敷の写真"), ("s-top-sp", "同じホームページのスマートフォンの画面")], []),
    "map": ("pair", [("m-dist", "地図に表示された店舗の位置"), ("x-m-sei", "地図で開いた店舗の情報")], []),
    "seo": ("pair", [("g-outline", "記事の構成案"), ("d-serp", "検索結果に表示された記事")], []),
    "search-ads": ("pair", [("a-kw", "検索広告の設計書。配信する語句と予算"), ("x-g-kiki", "検索広告を開いた先の、料金のページ")], ["google-ads", "microsoft"]),
    "sns-ads": ("trio", [("x-a-mame", "珈琲豆の通販のSNS広告"), ("x-a-kashi", "菓子教室のSNS広告"), ("x-a-ie", "住宅の見学会のSNS広告")], ["instagram", "facebook", "tiktok", "youtube", "line"]),
    "sns": ("trio", [("g-t1", "ショート動画の画面"), ("g-t2", "ショート動画の画面"), ("g-t3", "ショート動画の画面")], ["instagram", "tiktok", "youtube"]),
    "recruit-plan": ("docs", [("h-who", "採用計画書。対象とする人材を示すページ"), ("h-sum", "採用計画書の要約")], []),
    "recruit-site": ("pair", [("s-r-top", "旅館の採用ホームページのトップページ。「また来たよ」と言われる宿で働く、の見出しと、廊下・客室の写真"), ("s-r-top-sp", "同じホームページのスマートフォンの画面")], []),
    "recruit-rpo": ("docs", [("d-week", "採用業務の1週間の予定表"), ("h-report", "採用代行の月次報告書")], []),
}


def media_icons(names):
    return "".join(f'<img src="images/media/{g}.svg" alt="" width="28" height="28" loading="lazy" decoding="async">' for g in names)


def hero_scene(key):
    """冒頭の右の絵：できあがるものの画面を重ねて置く（人の指示 2027-01-01「HelloBoss Social Plus を模す」）"""
    kind, shots, icons = HERO[key]
    ic = f'<p class="hs__ic" aria-hidden="true">{media_icons(icons)}</p>' if icons else ""
    return f'<div class="st-hero__fig"><div class="hs is-{kind}">{"".join(shot(n, a, eager=True) for n, a in shots)}{ic}</div></div>'


def st_hero(key, fig="", term="税別・最低1か月"):
    """冒頭：左に約束を1つ、右にできあがるものの画面（fig を渡せば、その絵）。文字の面と絵の面は重ねない"""
    d, s = WEB_DETAIL[key], STORY[key]
    pname = dict(SERVICES)[d["parent"]]
    price = [d["plans"][0]["price"][0][:2] + ("万円〜",)] if "plans" in d else d["price"]
    sep = '<span class="crumbs__sep" aria-hidden="true">/</span>'
    return f"""    <section class="st-hero" id="hero">
      {fig or hero_scene(key)}
      <div class="container">
        <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a>{sep}<a href="service-{d["parent"]}.html">{e(pname)}</a>{sep}<span aria-current="page">{e(d["name"])}</span></nav>
        <h1><span class="st-hero__label">{e(d["name"])}</span><span class="st-hero__copy">{lines_html(d["message"])}</span></h1>
        <div class="st-hero__foot"><p class="st-hero__lead">{lines_html(s["lead"])}</p>
          <div class="st-hero__fee"><p class="wfee__price">{"".join(price_num(*p) for p in price)}</p><p>{e(term)}</p></div>
          <div class="whero__btn">{ask_btn(key)}</div></div>
      </div>
    </section>"""


def st_sum(title, rows):
    """支援の概要：冒頭のすぐ次に、結論と、何を・何のために・いくらでを1つの表で伝える。ここだけ読んでも検討できるようにする（人の共有 2026-12-26）。rows は [(項目, 中身, 補足)]"""
    li = "".join(f"<div><dt>{e(t)}</dt><dd><b>{lines_html(b)}</b>{f'<span>{e(x)}</span>' if x else ''}</dd></div>" for t, b, x in rows)
    return f"""    <section class="st-sum" id="summary">
      <div class="container reveal"><h2 class="st-h">{lines_html(title)}</h2><dl>{li}</dl></div>
      @@TOC@@
    </section>"""


def brand_logo(name, label):
    """SNS・広告の媒体のロゴ（images/media/）。形も色も変えず、名前と並べる。扱うと人が確認した媒体だけに使う"""
    return f'<span class="blogo"><img src="images/media/{name}.svg" alt="" width="28" height="28" loading="lazy" decoding="async">{lines_html(label)}</span>'


# 節の名前：id → 見出しの上に付ける、その節の役割。英語にすると、何の節か伝わらない（人の指摘 2027-01-01「ISSUEの英語の意味がわからないと、失敗例と気付きづらい」）。見出しだけで役割が分かる節（よくあるご質問など）には付けない
SEC_NAMES = {
    "summary": "支援の概要", "gap": "支援の考え方", "pains": "よくある失敗例", "decide": "問い合わせの決め手", "trade": "業種ごとの設計", "case": "支援実績", "plan": "最初に決めること", "docs": "お渡しする資料", "how": "進め方", "ops": "作業内容と理由",
    "scope": "業務の分担", "why": "支援体制", "ways": "依頼方法の比較", "price": "料金", "flow": "ご契約の流れ", "ask": "無料相談", "reason": "選ばれる理由", "blueprint": "トップページの設計", "market": "採用市場の現状",
    "rank": "表示順位の仕組み", "pages": "標準のページ", "order": "検索語句の選び方", "cpa": "広告費の上限", "test": "広告の比較", "judge": "見る人の4つの判断", "topic": "題材の選び方", "media": "SNSの選び方", "boards": "媒体と配信方法", "cut": "見せ方の設計",
    "nine": "人材の9分類", "path": "ページの役割", "real": "書き方の違い", "cost": "採用予算の計算", "reply": "返信の早さ", "week": "1週間の業務", "find": "よくある課題", "road": "原因の調べ方", "team": "代表の経験",
}
TOC_SKIP = {"summary", "free", "ask"}  # 「このページの内容」に出さない節
TOC_ONLY = {"faq": "よくあるご質問"}  # 見出しと同じ言葉なので、「このページの内容」にだけ出す


# 表のせまい欄に入りきらない長い語の、折ってよい位置
_CELL_WORDS = ("ホーム|ページ", "リターゲ|ティング", "営業|時間", "折込|チラシ", "サイト|改修", "されなく|なる", "ご契約|期間中")
_CELL_SKIP = re.compile(r"st-cs|og-see__v|is-on|hi-log")  # 欄の中を grid・flex で組む表は、そのまま


def fine_tables(html):
    """表のせまい欄で、言葉の途中で改行しない（「契約前の確／認」。人の指摘 2027-01-01）。文節の切れ目に <wbr> を入れ、css/service-story.css の keep-all と組にする"""
    def text(m):
        if not m.group(0).strip():
            return m.group(0)
        x = _phrase_html(unescape(m.group(0)))
        x = re.sub(r"(?<=[一-龯ァ-ヴー])([のを])(?=[一-龯ァ-ヴー][^<]{1,})", r"\1<wbr>", x)  # 「面接の|実施率」
        for w in _CELL_WORDS:
            x = x.replace(w.replace("|", ""), w.replace("|", "<wbr>"))
        return x
    return re.sub(r"<table.*?</table>", lambda t: t.group(0) if _CELL_SKIP.search(t.group(0)) else re.sub(r"(?<=>)[^<>]+(?=<)", text, t.group(0), flags=re.S), html, flags=re.S)


def name_sections(html, names={}):
    """節の最初の見出しに、節の役割を小さく付ける（見た目は CSS の ::before）。names は、そのページだけの呼び名"""
    def one(m):
        label = names.get(m.group(2), SEC_NAMES.get(m.group(2)))
        return f'{m.group(1)}{m.group(3)}<h2 data-label="{label}"' if label else m.group(0)
    return re.sub(r'(<section [^>]*id="([a-z-]+)"[^>]*>)((?:(?!<section |<h2).)*)<h2', one, fine_tables(html), flags=re.S)


def st_toc(html, names={}):
    """このページの内容：冒頭のすぐ次に置く小さな目次。どこに何があるかを、スクロールせずに分かるようにする"""
    label = {**SEC_NAMES, **TOC_ONLY, **names}
    li = "".join(f'<li><a href="#{i}">{label[i]}</a></li>' for i in re.findall(r'<section [^>]*id="([a-z-]+)"', html) if i in label and i not in TOC_SKIP)
    return f'<nav class="container st-toc" aria-label="このページの内容"><p>このページの内容</p><ul>{li}</ul></nav>'


def st_sheet(name, months, rows, last):
    """お客様側の記録の表：増えていく作業と、変わらない結果"""
    n = len(months)
    tr = "".join(f'<tr><th scope="row">{lines_html(t)}</th>{"<td></td>" * a}{"".join(f"""<td class="is-on" style="--i: {i}">実施済み</td>""" for i in range(a, n))}</tr>' for t, a in rows)
    result = "".join(f"<td>{v}<small>件</small></td>" for v in last[1])
    return f"""<div class="st-sheet st-play reveal"><p class="st-sheet__bar">{e(name)}</p>
          <div class="tbl-x" tabindex="0" role="region" aria-label="{e(name)}"><table><thead><tr><th scope="col">施策</th>{"".join(f'<th scope="col">{e(m)}</th>' for m in months)}</tr></thead>
          <tbody>{tr}<tr class="is-last"><th scope="row">{e(last[0])}</th>{result}</tr></tbody></table></div></div>"""


def st_issue(title, fig, pains, end="", bad=""):
    """自分のことか：よくある失敗例の記録や画面（fig）を大きく置き、どこが失敗なのかを図のすぐ上に一文で示し（bad）、（起きていること, 当社が行うこと）の2列の表につなぐ。原因は書かない。1つに決めて書くと、当てはまらないお客様がいる（人の指摘 2027-01-01）。end は、余白だけの画面に置く締めの一文（1ページに1つまで。なくてよい）"""
    heads = ("起きていること", "当社が行うこと")
    li = "".join(f'<tr><th scope="row">{lines_html(p)}</th><td><p>{lines_html(a)}</p></td></tr>' for p, a in pains)
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    say = f'<p class="st-say reveal">{lines_html(end)}</p>' if end else ""
    return f"""    <section class="st-desk{"" if end else " is-tight"}" id="pains">
      <div class="container">
        <h2 class="st-h reveal">{lines_html(title)}</h2>
        {f'<div class="st-bad"><p><b>失敗例</b><span>{lines_html(bad)}</span></p>{fig}</div>' if bad else fig}
        <table class="st-pains reveal"><thead><tr>{th}</tr></thead><tbody>{li}</tbody></table>
        <p class="st-pains__any reveal">{lines_html("当てはまる状況がない場合も、|無料でご相談いただけます。")}</p>
      </div>
      {say}
    </section>"""


def st_figure(sid, label, title, lead, body):
    """主役の図：1ページに1つだけ。画面の幅いっぱいを使い、スクロールで組み上がる"""
    return f"""    <section class="st-main" id="{sid}">
      <div class="st-main__head reveal"><h2 class="st-h">{lines_html(title)}</h2><p>{e(lead)}</p></div>
      <div class="st-main__fig st-play reveal"><p class="st-main__cap">{e(label)}</p>{body}</div>
    </section>"""


_ICON = '<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
ZOOM_ICON = _ICON.format('<circle cx="8.5" cy="8.5" r="5.5"/><path d="M13 13l4.5 4.5M8.5 6v5M6 8.5h5"/>')
DL_ICON = _ICON.format('<path d="M10 2.5v10M6 9l4 4 4-4M3 17h14"/>')


# 1冊にまとめた書類（tools/samples/books.js の8冊。tools/samples/pdf.js が PDF を作る）。先頭に見せるページ名 → 冊の名前
BOOK_OF = {"p-sum": "strategy", "h-sum": "hire", "a-kw": "search", "a-splan": "snsad", "a-jplan": "jobad", "g-words": "seo", "g-diag": "sns", "h-job": "rpo"}


def book_pdf(pages):
    """見本の書類の PDF と、そのページ数。書類の8冊は文字を選べる PDF、ホームページの画面は画像を1つにまとめる"""
    if pages[0][2] in BOOK_OF:
        src = open(os.path.join(OUT, "tools/samples/books.js"), encoding="utf-8").read()
        book = json.loads(src[src.index("var BOOKS = ") + 12:].rstrip().rstrip(";"))[BOOK_OF[pages[0][2]]]
        return f'images/samples/{book["file"]}.pdf', len(book["pages"])
    import hashlib
    from PIL import Image
    src = [os.path.join(OUT, "images/samples", f"{n}.webp") for _, _, n, _ in pages]
    mark = hashlib.md5(b"".join(open(p, "rb").read() for p in src)).hexdigest()
    path = f"images/samples/{pages[0][2]}-all.pdf"
    out = os.path.join(OUT, path)
    if not (os.path.exists(out) and mark.encode() in open(out, "rb").read()):
        ims = [Image.open(p).convert("RGB") for p in src]
        ims = [i.resize((1600, round(i.height * 1600 / i.width)), Image.LANCZOS) if i.width > 1600 else i for i in ims]
        ims[0].save(out, save_all=True, append_images=ims[1:], quality=82, resolution=150)
        with open(out, "ab") as f:
            f.write(b"\n%" + mark.encode() + b"\n")
    return path, len(pages)


def st_book(sid, pages, small=False):
    """計画書の閲覧枠：題と説明を読んでから、紙の束の1枚目を大きく見る。pages は [(名前, 説明, 画像, 画像の説明)]。
    切り替えはラジオボタンと CSS だけ。狭い画面では、紙を横に送って読む（名前-sp の画像があれば、それを出す）。
    押せること・保存できることは、書類のすぐ上のボタンで伝える（人の指摘 2027-01-01）。保存は、全部のページを1つにした PDF。小さい枠（small）は拡大だけ"""
    tabs = "".join(f'<label><input type="radio" name="book-{sid}"{"" if i else " checked"}><span>{e(t)}</span></label>' for i, (t, *_) in enumerate(pages)) if len(pages) > 1 else ""
    tall = lambda n: os.path.exists(os.path.join(OUT, "images/samples", n + "-sp.webp"))
    pdf, n_pages = ("", 0) if small or not pages else book_pdf(pages)
    save = f'<a class="is-save" href="{pdf}" download="RIVIA_@@NAME@@_サンプル.pdf">{DL_ICON}サンプルを保存<small>PDF・全{n_pages}ページ</small></a>' if pdf else ""
    act = lambda n: f'<span class="st-book__act"><a href="images/samples/{n}.webp" target="_blank" rel="noopener">{ZOOM_ICON}拡大して見る</a>{save}</span>'
    site = lambda n: n.startswith("s-")  # ホームページの見本は、パソコンとスマートフォンの画面を組で見せる
    view = lambda n, alt: shot_duo(n, n + "-sp", alt) if site(n) else (shot2 if tall(n) else shot)(n, alt)
    li = "".join(f'<figure><figcaption><span>{f"<b>{e(t)}</b>" if tabs else ""}{e(x)}</span>{act(n)}{"" if tall(n) else "<small>横にスクロールしてご覧ください</small>"}</figcaption><div class="st-page"><a href="images/samples/{n}.webp" target="_blank" rel="noopener">{view(n, alt)}</a></div></figure>' for t, x, n, alt in pages)
    head = f'<fieldset class="st-book__tabs"><legend class="visually-hidden">見るページ</legend><div>{tabs}</div></fieldset>' if tabs else ""
    return f'<div class="st-book{" is-small" if small else ""}">{head}<div class="st-book__pages">{li}</div></div>'


def st_plan(title, lead, points, sub, note, pages):
    """計画書：先に、業種や会社によって設計がどう変わるかを見せ、それが残る資料を続ける。points は web_cases.py の部品か、（論点の問い, 判断の基準, 確定する内容）の組"""
    li = "".join(f'<li><p class="st-judge__no">論点{i}</p><h3>{lines_html(q)}</h3><dl><dt>判断の基準</dt><dd>{lines_html(a)}</dd><dt>確定する内容</dt><dd><b>{lines_html(b)}</b></dd></dl></li>' for i, (q, a, b) in enumerate([] if isinstance(points, str) else points, 1))
    lead_in = points if isinstance(points, str) else f'<ol class="st-judge reveal">{li}</ol>'
    return f"""    <section class="st-plan" id="plan">
      <div class="container"><div class="st-plan__head reveal"><h2 class="st-h">{lines_html(title)}</h2><p>{lines_html(lead)}</p></div>
        {lead_in}
        <div class="st-plan__doc reveal">{f"<h3>{e(sub)}</h3>" if sub else ""}<p>{e(note)}</p>{st_book("plan", pages)}</div></div>
    </section>"""


# 代表の支援経験（人が確認ずみ 2026-12-26。docs/brand/experience.md）。会社の支援社数ではないので、「代表の経験」と必ず添える
WHY_NUMS = {"web": ("100", "集客支援の経験", "代表社員 石原 佑真の、これまでの経歴を通じた累計です。"),
            "recruit": ("200", "採用支援の経験", "代表社員2名の累計です。|両名とも、リクルートでの勤務経験があります。")}
WHY_REASONS = [("地域の実情に即した|計画", "静岡を拠点に、商圏と人員体制に合う計画を策定します。"),
               ("最新の知見を|実務に反映", "都市部で使われる手法を、貴社の規模に合わせて導入します。")]
# AIの活用は、コンサルのメニュー（戦略・採用計画）だけに書く（人の確認 2026-12-26「AIの活用はものによる。コンサルメニューには入れて良い」）
WHY_AI = ("AI活用の|推進", "効果を見込める業務から、段階的にご提案します。")


def st_why(key, title="集客と採用の|支援経験をもとに、|実行できる計画を|策定します。", reasons=WHY_REASONS, sid="why", people=()):
    """なぜ当社か：地方の風景（社長提供の写真。場所は確かめるまで書かない）の空に見出しを置き、代表の経験の数字2つ・理由3つを続ける。経歴は一覧のページだけに出す（people）。集客のページは集客の数字が先、採用のページは採用が先"""
    first = key if key in WEB_MENU else WEB_DETAIL[key]["parent"]
    reasons = reasons + ([WHY_AI] if key in ("strategy", "recruit-plan") else [])
    nums = "".join(f'<li><p class="st-why__num"><b>{n}</b>社以上</p><h3>{e(t)}</h3><p>{lines_html(x)}</p></li>' for n, t, x in (WHY_NUMS[k] for k in sorted(WHY_NUMS, key=lambda k: k != first)))
    people = "".join(f"<li><h3>代表社員 {e(n)}</h3><p>{e(t)}</p></li>" for n, t in people)
    people = f'<ul class="st-people">{people}</ul>' if people else ""
    return f"""    <section class="st-why" id="{sid}">
      <div class="st-why__ph">{photo("terraced-fields", alt="海へ続く谷の棚田と、かやぶきの小屋", width=1620, height=1080, big_webp=True)}<div class="container"><h2 class="st-h">{lines_html(title)}</h2></div></div>
      <div class="container">
        <ul class="st-why__nums reveal">{nums}</ul>
        <ul class="st-why__reasons reveal">{"".join(f"<li><h3>{lines_html(t)}</h3><p>{e(x)}</p></li>" for t, x in reasons)}</ul>
        <div class="st-why__who reveal">{people}<a href="about.html" class="wmore">代表の紹介 {ARROW}</a></div>
      </div>
    </section>"""


def st_ways(title, lead, heads, rows):
    """依頼方法の比較表（人の指摘 2026-12-26「比較表の方がパッとわかりやすい」）。heads の先頭が当社。狭い画面では項目の列を固定して横に送る。ほかを下げる言い方はしない。中身の先頭の ○・△ は判定の印になる。○ は印だけを出し、△ だけ理由を添える（人の指摘 2027-01-01「文字が多すぎる」）。全部の列に同じ軸を当て、当社にも △ を付ける"""
    kind = {"○": "yes", "△": "part"}
    mark = lambda x, own: f'<i class="is-{kind[x[0]]}">{x[0]}</i>{"" if x[0] == "○" and not own else lines_html(x[1:])}' if x[0] in kind else lines_html(x)
    th = "".join(f'<th scope="col"{" class=is-own" if i == 0 else ""}>{lines_html(h)}</th>' for i, h in enumerate(heads))
    tr = "".join(f'<tr><th scope="row">{e(n)}</th>{"".join(f"""<td{" class=is-own" if i == 0 else ""}>{mark(x, i == 0)}</td>""" for i, x in enumerate(xs))}</tr>' for n, *xs in rows)
    return f"""    <section class="st-ways" id="ways">
      <div class="container reveal"><h2 class="sv-h">{lines_html(title)}</h2><p>{e(lead)}</p>
        <div class="tbl-x" tabindex="0" role="region" aria-label="依頼方法の比較"><table><thead><tr><td></td>{th}</tr></thead><tbody>{tr}</tbody></table></div><p class="st-ways__note"><span>○ 標準で対応</span><span>△ 貴社での対応、または別途費用が必要</span></p></div>
    </section>"""


def st_steps(title, lead, steps, cards="", sub="策定の手順"):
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
        <h3 class="st-flow__sub">{e(sub)}</h3>
        <div class="st-steps reveal">{li}
        </div></div>
    </section>"""


def story_order(secs, key):
    """節の並び。全ページを、問題の解き方の順に通す（人の指示 2027-01-01「構成自体を変えないといけないなら、変えてね」）：
    概要 → 起きている問題 → 目標との差・課題・誰に何をどう（st_gap） → そのページの設計の中身 → 実績 → 作業 → 体制 → 比較"""
    by = {re.search(r'<section [^>]*id="([a-z-]+)"', x).group(1) if 'id="' in x[:200] else f"x{i}": x for i, x in enumerate(secs)}
    by["gap"] = st_gap(key)
    first = ["hero", "summary", "market", "pains", "judge"] + (["boards"] if "market" in by else []) + ["gap"]
    last = ["case", "ops", "why", "ways"]
    keys = [k for k in first if k in by] + [k for k in by if k not in first + last] + [k for k in last if k in by]
    return [by[k] for k in sorted(keys, key=lambda k: k != "hero")]


def story_sections(key):
    """この型のページの中身。冒頭からほかのサービスまで"""
    d = WEB_DETAIL[key]
    menus = {m["id"]: m for m in WEB_MENU[d["parent"]]["menus"]}
    css = "".join(f'\n    <link rel="stylesheet" href="css/{n}.css?v={asset_version(f"css/{n}.css")}">' for n in ("service-story", *STORY[key].get("css", ())))
    more = f'<a href="service-{d["parent"]}.html#menu" class="wmore">サービス一覧 {ARROW}</a>'
    tail = [sv_price(key), st_process(**STORY[key]["flow"]), sv_band(key, d["cta"]), sv_faq(d["faq"]), sv_next([(menus[i]["href"], menus[i]["name"], [i]) for i in d["next"]], more)]
    names = STORY[key].get("names", {})
    secs = STORY[key]["secs"](key)
    body = name_sections((chr(10) * 2).join(story_order(secs, key) + tail), names)
    return f"""{sv_css()}{css}
    <div class="st">
{body.replace("@@TOC@@", st_toc(body, names)).replace("@@NAME@@", WEB_DETAIL[key]["name"].replace("・", ""))}
    </div>"""
