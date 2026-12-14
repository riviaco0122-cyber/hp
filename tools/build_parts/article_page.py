# -*- coding: utf-8 -*-
# build.py の一部：アキヤド：記事ページの組み立て（出典の欄を含む）。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する
# （ほかの部分の関数・定数はそのまま使える。import は不要）。


# 相談の案内の2つ目のボタン（相談はまだ早い読み手への低い一歩）。物件を持つ・探す読み手の記事（売る・貸す・物件・開業・お金）は
# 「民泊できる？1分診断」へ、集客・採用など運営中の読み手の記事は資料請求へ（戦略 2026-12-05。docs/seo/strategy-2026-12.md 9章）
_CHECK_TOPICS = {"sell", "lend", "house", "start", "money"}


def _second_cta(a, cta, cls="mlink"):
    """相談の次の、軽い一歩（診断か資料）。相談のボタンより軽く見せるため、文字のリンクにする（相談の案内はボタン1つ。方針の1枚の物差し）"""
    if a["services"][0] not in ("marketing", "recruit") and _CHECK_TOPICS & set(a["topics"]):
        return f'<a href="media/minpaku-check.html" class="{cls}" data-cta="{cta}-check">1分で物件を診断 {ARROW}</a>'
    return f'<a href="contact.html?category=document&amp;from=akiyado-article" class="{cls}" data-cta="{cta}-doc">資料をもらう（無料） {ARROW}</a>'

def source_li(s):
    """参考資料の1行。末尾に URL があれば、その資料名をリンクにする（URL は画面に出さない）。"""
    m = re.match(r"^(.*?)\s*(https?://\S+)$", s)
    if not m:
        return f"<li>{e(s)}</li>"
    return f'<li><a href="{e(m.group(2))}" target="_blank" rel="noopener noreferrer">{e(m.group(1))}</a></li>'


def first_sentence_end(text):
    """一文目の終わり（「。」の直後の位置）。かっこ（）「」の中の「。」では切らない。見つからなければ 0"""
    depth = 0
    for i, ch in enumerate(text):
        if ch in "（「『(":
            depth += 1
        elif ch in "）」』)":
            depth = max(depth - 1, 0)
        elif ch == "。" and depth == 0:
            return i + 1
    return 0


def _kp_grams(s):
    s = re.sub(r"[、。「」『』（）()・：:？！?!\s,.%％0-9０-９]", "", s)
    return collections.Counter(s[i:i + 2] for i in range(len(s) - 1))


def keypoint_sections(a):
    """「この記事のポイント」の各項目が、どの節の答えかを推定する（なければ None）。
    要点と節（見出し＋本文）の2文字の重なりを、ほかの節にもある言葉ほど軽く、見出しにある言葉ほど重く数え、
    いちばん重なる節に対応づける（すべての要点をリンクにする。人の指摘 2026-11-13）。ずれる所は記事データの kp_sections で直す。
    「まとめ」の節とよくある質問は対象外。記事データに kp_sections=[節のid か None, …] があれば、それを使う"""
    if a.get("kp_sections"):
        return list(a["kp_sections"]) + [None] * (len(a["keypoints"]) - len(a["kp_sections"]))
    secs = [(sid, h, re.sub(r"<[^>]+>|\s", "", b)) for sid, h, b in a["sections"] if not h.startswith("まとめ") and sid != "faq"]
    sg = [_kp_grams(h + b) for _sid, h, b in secs]
    df = collections.Counter(g for c in sg for g in set(c))
    out = []
    for k in a["keypoints"]:
        kg = _kp_grams(k)
        sc = sorted(((sum((1 + 2 * (g in _kp_grams(h))) / df[g] for g in kg if g in c), sid)
                     for (sid, h, _b), c in zip(secs, sg)), reverse=True)
        # 迷うとき（1位と2位が近い）も、いちばん近い節に付ける（すべての要点をリンクにする。人の指摘 2026-11-13）。
        # ずれるときは、記事データの kp_sections で指定する
        out.append(sc[0][1] if sc and sc[0][0] > 0 else None)
    return out


# 宿の実数の枠を出すテーマ（お金・開業・運営）。本文が下田の宿の話をしている記事にだけ出す（記事データに項目を足さず、本文から決める）
_RECORD_TOPICS = {"money", "start", "operate"}
_RECORD_SOURCE = "case-rental-house-inn-first-year"


def has_record_box(a):
    """記事の最初の画面に「下田の宿の実数」の枠を出すか（docs/design-guide.md 9章「記事ページ」）。記事データに項目は足さず、テーマと本文から決める"""
    if a["slug"] == _RECORD_SOURCE or a["category"] not in _RECORD_TOPICS:
        return False
    # 下田の宿の話をしている節が、枠の数字（稼働率・初期投資の回収）にも触れている記事だけ（数字が本文の話と結びつくものに限る）
    return any(("下田の宿" in b or "NODE Shimoda" in b) and ("稼働率" in b or "回収" in b) for _sid, _h, b in a["sections"])


def record_box(a):
    """下田の宿の実数（アキヤドのトップの運営記録の帯と同じ数字・同じ注記）。答えのすぐ下に置く証拠の枠"""
    if not has_record_box(a):
        return ""
    facts = "".join(f'<div class="arecord__fact"><dt>{e(label)}</dt><dd class="arecord__num"><small>{e(pre)}</small>{num}<small>{e(unit)}</small></dd></div>'
                    for pre, num, unit, label in MRECORD_FACTS[:2])
    return f"""
              <aside class="arecord" aria-label="下田で運営する私たちの宿の実数">
                <p class="arecord__label">下田で運営する私たちの宿の実数</p>
                <dl class="arecord__facts">{facts}</dl>
                <p class="arecord__src">{MRECORD_SRC}</p>
                <a href="media/{_RECORD_SOURCE}.html" class="arecord__link">この宿の運営事例を読む {ARROW}</a>
              </aside>"""


def split_answer(text):
    """リードを「答え（最初の2文）」と残りに分ける。答えは見出しのすぐ下、残りは本文の冒頭に置く（記事の最初の画面の物差し。design-system.md 方針の1枚）"""
    n1 = first_sentence_end(text)
    n2 = n1 and first_sentence_end(text[n1:])
    end = n1 + n2 if n2 else len(text)
    return text[:end].strip(), text[end:].strip()


def title_html(title):
    """記事の題。「｜」の後ろは副題として小さく添える（題の文字は変えない。「｜」は読み上げと検索のために見えない形で残す）"""
    if "｜" not in title:
        return e(title)
    main, sub = title.split("｜", 1)
    return f'{e(main)}<span class="article__subtitle"><span class="visually-hidden">｜</span>{e(sub)}</span>'


def article_page(a):
    names = dict(SERVICES)
    toc = "".join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h, _ in a["sections"])
    kp_to = keypoint_sections(a)
    def kp_item(i, k):
        # 最初の一文を太字の要点、残りを補足（小さく・淡く）にして、短く見せる。
        # 答えが載っている節があれば、要点の文そのものをその節へのリンクにする（「○章で詳しく」の行を足さず、縦に長くしない。人の方針 2026-11-13）
        n = first_sentence_end(k)
        main_text, sub = (k[:n], k[n:].strip()) if n and k[n:].strip() else (k, "")
        main = f'<span class="kp__main">{e(main_text)}</span>'
        if kp_to[i]:
            main = f'<a class="kp__link" href="#{kp_to[i]}">{main}</a>'
        return f'<li>{main}' + (f'<span class="kp__sub">{e(sub)}</span>' if sub else "") + '</li>'
    keypoints = "".join(kp_item(i, k) for i, k in enumerate(a["keypoints"]))
    def lead_sentence(html):
        """節の最初の段落（<p>）の一文目を強調する。2文以上あり、一文目にタグを含まない段落だけ。"""
        m = re.match(r"(\s*<p>)([^<]+)", html)
        n = first_sentence_end(m.group(2)) if m else 0
        if not n or not html[m.start(2) + n:].lstrip()[:1] or html[m.start(2) + n:][:1] in ("<", " ", "\n"):
            return html
        return html[:m.end(1)] + f'<span class="lead-s">{m.group(2)[:n]}</span>' + html[m.start(2) + n:]
    def calc_lists(html):
        """式が並ぶ箇条書き（÷・×・= を含む項目だけの <ul>）に calc クラスを付けて、式として見せる"""
        def sub(m):
            items = re.findall(r"<li>(.*?)</li>", m.group(2), re.S)
            if items and all(re.search(r"[÷×=＝]", x) for x in items):
                return f'<ul class="calc"{m.group(1)}>{m.group(2)}</ul>'
            return m.group(0)
        return re.sub(r"<ul([^>]*)>(.*?)</ul>", lambda m: sub(m) if 'class=' not in m.group(1) else m.group(0), html, flags=re.S)
    def auto_stack_tables(html):
        """スマホで1列目が細く縦に伸びる表を、見やすい形に変える（人の方針 2026-10-12。比べる表は design-guide 6章）。
        見出し行があり、1列目の文字が長い（12字超）か、ほかのマスが長い（24字超）表が対象。
        - 2列の表（項目と内容）：文字が長いときだけ、1行ずつのカード（table--stack）に積み替える。項目名がカードの見出しになるので、ラベルは付けない
        - 3列の表で、2列目からが文のもの：項目ごとに積み上げ（table--stack）、各マスに列の名前のラベル（data-label）を付ける
        - 4列以上の表と、数字を比べる表：1列目を止めて左右にスライドする表（table--wide）にする
          （短い表もスマホで潰れないように。表が画面に収まるときは、js/main.js がスライドの案内を隠す）"""
        def conv(m):
            t = m.group(0)
            heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
            rows = re.findall(r"<tr>(.*?)</tr>", t.split("</thead>")[-1], re.S) if "</thead>" in t else []
            if len(heads) < 2 or not rows:
                return t
            parsed = [re.findall(r"<td([^>]*)>(.*?)</td>", r, re.S) for r in rows]
            if any(len(c) != len(heads) for c in parsed):
                return t
            first = max(len(re.sub(r"<[^>]+>", "", c[0][1]).strip()) for c in parsed)
            other = max(len(re.sub(r"<[^>]+>", "", x[1]).strip()) for c in parsed for x in c[1:])
            # 3列で、2列目からが文（数字だけではない）の表は、項目ごとに積み上げる（スマホで3列目が画面の外に出て読まれないため。
            # 列の名前を小さなラベルとして各マスに付ける。デザイン部の講評 2026-12-06）。4列以上と、数字を比べる表は、左右にスライドする
            numeric = all(re.search(r"\d", re.sub(r"<[^>]+>", "", x[1])) and len(re.sub(r"<[^>]+>", "", x[1]).strip()) <= 12 for c in parsed for x in c[1:])
            if len(heads) == 3 and not numeric:
                def lab(r):
                    cells = re.findall(r"<td([^>]*)>(.*?)</td>", r, re.S)
                    return "".join(f'<td{a}>{v}</td>' if i == 0 or "data-label" in a else f'<td{a} data-label="{e(heads[i])}">{v}</td>' for i, (a, v) in enumerate(cells))
                body = re.sub(r"<tr>(.*?)</tr>", lambda r: f"<tr>{lab(r.group(1))}</tr>", t.split("</thead>")[-1], flags=re.S)
                t = t.split("</thead>")[0] + "</thead>" + body
                return '<div class="table-scroll table-scroll--stack"><table class="table table--stack">' + t[len('<table class="table">'):] + "</div>"
            if len(heads) >= 3:
                return ('<p class="table-hint" aria-hidden="true">表は左右にスライドできます →</p>'
                        '<div class="table-scroll table-scroll--wide"><table class="table table--wide">' + t[len('<table class="table">'):] + "</div>")
            if first <= 12 and other <= 24:
                return t
            return '<div class="table-scroll table-scroll--stack"><table class="table table--stack">' + t[len('<table class="table">'):] + "</div>"
        return re.sub(r'<table class="table">.*?</table>', conv, html, flags=re.S)
    def label_cards(html):
        """「<strong>見出し</strong>：説明」だけが2〜6個並ぶ箇条書きを、カード型の図（fig-cards）にする（人の指摘 2026-11-27：
        文字ばかりで読むのがしんどい）。順番のある <ol> は番号つきの手順カードにする。中身の言葉は変えない"""
        def conv(m):
            tag, body = m.group(1), m.group(2)
            items = re.findall(r"<li>(.*?)</li>", body, flags=re.S)
            parts = [re.match(r"\s*<strong>([^<]{1,24})</strong>\s*[：:]\s*(.*)", x, flags=re.S) for x in items]
            if not (2 <= len(items) <= 6) or not all(parts):
                return m.group(0)
            lis = "".join(f'<li><p class="fig-cards__name">{q.group(1)}</p><p class="fig-cards__text">{q.group(2).strip()}</p></li>' for q in parts)
            steps = " fig-cards--steps" if tag == "ol" else ""
            return f'<{tag} class="fig-cards fig-cards--{len(items)}{steps}">{lis}</{tag}>'
        return re.sub(r"<(ul|ol)>((?:(?!</\1>).)*)</\1>", conv, html, flags=re.S)
    def thin_strong(html):
        """強調（黄色のマーカー＝太字）を絞る（playbook 13-4。人の指摘 2026-12-12 で「1節に1つ」から改めた）。段落（<p>）の中の太字は、
        1つの段落に1つ・1つの節に3つまで残し、あとは外す（引きすぎると、どこが大事か分からなくなる）。箇条書きの項目名・表・注意枠の見出しの太字は、構造なので残す。"""
        kept = [0]
        def p_fix(m):
            inner = m.group(2)
            if "<strong>" not in inner:
                return m.group(0)
            if kept[0] < 3:
                kept[0] += 1
                if inner.count("<strong>") <= 1:
                    return m.group(0)
                head, _, rest = inner.partition("</strong>")
                rest = rest.replace("<strong>", "").replace("</strong>", "")
                return m.group(1) + head + "</strong>" + rest + "</p>"
            inner = inner.replace("<strong>", "").replace("</strong>", "")
            return m.group(1) + inner + "</p>"
        html = re.sub(r"(<p(?: [^>]*)?>)(.*?)</p>", p_fix, html, flags=re.S)
        return html if kept[0] else mark_answer(html)
    # 前置き（読み手の気持ち・場面の説明）に多い言い方。これを含む文は「答え」ではないので、印を付けない
    LEAD_IN = ("？", "?", "そんなとき", "そう期待", "迷って", "迷う", "でしょうか", "かもしれません", "と思う", "ありませんか", "ではないか",
               "もともと", "概要です", "まとめました", "紹介します", "見ていきます", "そのまま確認")
    def mark_answer(html):
        """節の中に太字が1つもないときは、節の最初の「答え」の一文を太字（黄色の蛍光ペン）にする（人の依頼 2026-11-26。
        記事は各節を答えから書く決まり（playbook 3章）なので、最初の段落の最初の文が答えになる。前置きの文は飛ばし、
        次の文を使う。リンクなどのタグが文の途中で切れる文、短すぎる文には付けない）"""
        for m in re.finditer(r"<p>(.*?)</p>", html, flags=re.S):
            inner, pos = m.group(1), 0
            for s in re.finditer(r"[^。]*?。(?![）」』])", inner):
                sent = s.group(0)
                text = re.sub(r"<[^>]+>", "", sent).strip()
                ok = (len(text) >= 14 and not any(w in text for w in LEAD_IN) and text.endswith(("す。", "た。", "ん。"))  # 「〜楽になる。」のような心の声は答えではない
                      and len(re.findall(r"<[a-z]", sent)) == len(re.findall(r"</[a-z]", sent)))
                if ok:
                    a, b = s.start() + (len(sent) - len(sent.lstrip())), s.end()
                    new = inner[:a] + "<strong>" + inner[a:b] + "</strong>" + inner[b:]
                    return html[:m.start(1)] + new + html[m.end(1):]
                pos += 1
                if pos >= 2:  # 最初の段落の2文までに答えがなければ、次の段落を見る
                    break
            # 2つ目の段落まで見て見つからなければ、印を付けない（無理に付けると前置きに色が付く）
            if m.start() > 0 and html[:m.start()].count("<p>") >= 1:
                return html
        return html
    def talk_lists(html):
        """会話の吹き出しの直後の箇条書きは、話している人の言葉の続きとして吹き出しの中に入れる"""
        return re.sub(r'(<div class="talk__body">(?:(?!</div>).)*?)</div></div>\s*(<(ul|ol)>.*?</\3>)',
                      lambda m: m.group(1) + m.group(2).replace(f"<{m.group(3)}>", f'<{m.group(3)} class="talk__list">', 1) + "</div></div>", html, flags=re.S)
    def talk_questions(html):
        """聞き手の質問（<p class="talk__q">）を、アキヤドのマークを顔にした「編集部」の吹き出しにして、対話の形で見せる"""
        return re.sub(r'<p class="talk__q">(.*?)</p>',
                      lambda m: f'<div class="talk talk--q"><span class="talk__img talk__img--logo">{AKIYADO_MARK}</span><div class="talk__body"><p class="talk__name">編集部</p><p>{m.group(1)}</p></div></div>',
                      html, flags=re.S)
    def label_lists(html):
        """表の1列目の項目名が、3つ以上を「・」でつないだ長いもの（9文字以上）なら、1つずつ改行した箇条書きにする
        （「鍵・／チェックイン／・防犯」のように「・」が行頭・行末に残って見えるため。人の指摘 2026-11-06）"""
        def sub(m):
            items = m.group(2).split("・")
            if len(items) < 3 or len(m.group(2)) < 9 or "（" in m.group(2) or not all(items):
                return m.group(0)
            return m.group(1) + "<br>".join("・" + x for x in items) + m.group(3)
        return re.sub(r"(<tr>\s*<td(?:\s[^>]*)?>)([^<]+)(</td>)", sub, html)
    def tables(html):
        html = talk_questions(talk_lists(html))
        html = calc_lists(label_lists(html))
        # 表を包む（<div class="table-scroll…">）のはここだけにし、閉じタグは自分で開けた包みの分だけ足す。
        # 記事データ側で手書きした包みは外して作り直す（表の直後の </div> は包みの閉じタグとして一緒に外す）
        # （以前はすべての </table> に </div> を足していたため、手書きの包みと重なって本文の枠が途中で閉じ、
        #   スマホで本文が画面の端に張り付いた。2026-12-10 の採点で見つかった。seo_check で検出する）
        html = re.sub(r'<div class="table-scroll[^"]*">\s*(<table class="table[^"]*">.*?</table>)(?:</div>)?', r"\1", html, flags=re.S)
        html = auto_stack_tables(html)
        def wrap(m):
            if m.group(1):  # auto_stack_tables が包んだもの
                return m.group(0)
            mod = re.search(r"table--(stack|wide)", m.group(2))
            return f'<div class="table-scroll{" table-scroll--" + mod.group(1) if mod else ""}">{m.group(2)}</div>'
        html = re.sub(r'(<div class="table-scroll[^"]*">)?(<table class="table[^"]*">.*?</table>)', wrap, html, flags=re.S)
        # 数字のマス（改行しない）は、かっこ書きが4字まで（「（推計）」など）。長い注記つきのマスは改行できるようにする
        # （iPhone の Safari は改行しないマスを1行のまま隣のマスへはみ出させる。「約30%（開業前の準備期間を含む）」で起きた。人の指摘 2026-11-15）
        html = re.sub(r"<td>((?:約|―|—)?[0-9０-９.,]+(?:%|倍|か月)?(?:（[^<]{0,4}）)?)</td>", r'<td class="num">\1</td>', html)
        # 数字のカードの並び（.stats）は、カードの数に合った列数の枠にする（3列の枠に2つだけ入れると右に空きが出る。人の指摘 2026-12-11）
        def stats_cols(m):
            n = len(re.findall(r'<div class="stat[ "]', m.group(2)))
            cls = m.group(1)
            if n in (1, 2) and "stats--" not in cls:
                cls = cls.replace('class="stats"', f'class="stats stats--{n}"')
            return cls + m.group(2)
        return re.sub(r'(<div class="stats"[^>]*>)(.*?\n</div>)', stats_cols, html, flags=re.S)
    def card_headings(html):
        """カルーセル／比較カードの見出し（<p class="carousel__title"|"compare__head">）を本物の見出しにする。
        節内の先行する h3 の下なら h4、そうでなければ h3（見た目は CSS で <p> 時代と同じに固定）。"""
        out, pos, level = [], 0, 3
        for m in re.finditer(r'<h3[ >]|<p class="(?:carousel__title|compare__head)">(.*?)</p>', html, re.S):
            out.append(html[pos:m.start()])
            if m.group(0).startswith("<h3"):
                level = 4
                out.append(m.group(0))
            else:
                cls = re.match(r'<p class="([^"]+)"', m.group(0)).group(1)
                out.append(f'<h{level} class="{cls}">{m.group(1)}</h{level}>')
            pos = m.end()
        out.append(html[pos:])
        return "".join(out)
    secs = [(x, y, insert_figure(a["slug"], x, card_headings(tables(thin_strong(label_cards(z)))), a.get("figure"))) for x, y, z in a["sections"]]
    # 記事の途中の相談の案内は、本文のなかほど（節の半分を読んだところ）に置く。読み始める前（ポイントの直後）に出すと、
    # まだ何も読んでいない人に相談を迫る形になるため。スマホは画面下の固定ボタンがあるので、途中は1か所だけ
    mid = max(1, len(secs) // 2)
    def sec_html(sid, h, html):
        return f"""        <section class="article__section" id="{sid}">
          <h2>{e(h)}</h2>
{lead_sentence(html.strip())}
        </section>"""
    sections = "\n".join(sec_html(*x) for x in secs[:mid])
    sections_after = "\n".join(sec_html(*x) for x in secs[mid:])
    sources = "".join(source_li(s) for s in a["sources"])
    svc = a["services"][0]
    svc_links = "".join(
        f'<li><a href="service-{k}.html">{e(names[k])} {ARROW}</a></li>' for k in a["services"]
    )
    # 同じカテゴリ・同じ関連サービスの記事を優先
    related = sorted(
        (x for x in ARTICLES if x["slug"] != a["slug"]),
        key=lambda x: (x["category"] != a["category"], not set(x["services"]) & set(a["services"])),
    )
    # 事例（オーナー取材）を、近いテーマのものから1本、先頭に出す
    if not a["slug"].startswith("case-owner-"):
        _ct = {"money": "case-owner-subsidy-akiya", "operate": "case-owner-pricing-mistake", "start": "case-owner-licensed-akiya",
               "house": "case-owner-diy-cottage", "sell": "case-owner-diy-cottage", "lend": "case-owner-fishing-port", "trend": "case-owner-fishing-port"}
        _c = ARTICLE_BY_SLUG.get(_ct.get((a.get("topics") or ["start"])[0], "case-owner-licensed-akiya"))
        if _c:
            related = [_c] + [x for x in related if x["slug"] != _c["slug"]]
    # 記事データの related（本文から外した案内の行き先。人の指摘 2026-11-14：本文の「詳しくは〜」は1節1本・1記事5本まで）を先頭に並べる。
    # 本文の案内を減らしても、記事どうしのつながり（読み手の次の一歩・検索エンジンの巡回）は「あわせて読みたい」で残す
    _rel = [ARTICLE_BY_SLUG[s_] for s_ in a.get("related", []) if s_ in ARTICLE_BY_SLUG and s_ != a["slug"]]
    if _rel:
        related = _rel + [x for x in related if x["slug"] not in {r["slug"] for r in _rel}]
    from urllib.parse import quote
    share_url = quote(f"{SITE}/media/{a['slug']}.html", safe="")
    share_text = quote(f"{a['title']}｜アキヤド", safe="")
    for_links = "".join(f'<li><a href="media/guide-{x["key"]}.html">{e(x["title"])}</a></li>' for x in guides_of(a["slug"]))
    for_html = f'<div class="article__for"><span>こんな方に</span><ul>{for_links}</ul></div>' if for_links else ""
    g = guide_of(a["slug"])
    cv_text = inline_cta_parts(a, g)[0]
    guide_box = ""
    if g:
        idx = g["slugs"].index(a["slug"])
        def _gb_item(n_, s_):
            x = ARTICLE_BY_SLUG[s_]
            inner = (f'<span class="guide-box__no">{n_:02d}</span>'
                     f'<span class="guide-box__text"><span class="guide-box__name">{e(list_name(x))}</span>'
                     f'<span class="guide-box__blurb">{e(x["blurb"])}</span></span>')
            if s_ == a["slug"]:
                return (f'<li data-date="{x["date"]}" aria-current="page"><span class="guide-box__item">{inner}'
                        f'<span class="guide-box__here">この記事</span></span></li>')
            return (f'<li data-date="{x["date"]}"><a href="media/{s_}.html" class="guide-box__item" title="{e(x["title"])}">{inner}'
                    f'<span class="guide-box__go" aria-hidden="true">›</span></a></li>')
        lis = "".join(_gb_item(n_, s_) for n_, s_ in enumerate(g["slugs"], 1))
        guide_box = f"""
        <nav class="guide-box" aria-label="この記事を含むガイド">
          <p class="guide-box__label">この記事を含むガイド</p>
          <a href="media/guide-{g["key"]}.html" class="guide-box__title">{e(g["title"])}</a>
          <ol class="guide-box__list">{lis}</ol>
          <a href="media/guide-{g["key"]}.html" class="guide-box__all">ガイドを全部見る {ARROW}</a>
        </nav>
"""
    answer, lead_rest = split_answer(a.get("lead") or a["description"])
    toc_rows = (1 if lead_rest else 0) + 2 + len(secs) + 1  # PC の右の目次が並ぶ範囲（リードの残り・ポイント・目次・本文の節・相談の案内・よくある質問）。CSS の --toc-rows
    sup = SUPERVISOR
    body = f"""    <article class="article" data-publish="{a["date"]}">
      <header class="article__header">
        <div class="container container--article">
          {media_crumbs([("アキヤド", "media.html"), (MEDIA_CAT_NAMES[a["category"]], f"media/category-{a['category']}.html")]).strip()}
          <div class="article__head{" article__head--record" if has_record_box(a) else ""}">
              <div class="article__cats">{"・".join(f'<a href="media/category-{t}.html" class="article__cat">{e(MEDIA_CAT_NAMES[t])}</a>' for t in a["topics"])}</div>
              <h1 class="article__title">{title_html(a["title"])}</h1>
              <p class="article__answer">{lines_html(answer)}</p>{record_box(a)}
              <div class="article__byline">
                <a href="#credit" class="article__face" aria-hidden="true" tabindex="-1"><img src="images/{sup["photo"]}" alt="" width="600" height="600" decoding="async"></a>
                <p class="article__by"><span>監修：<a href="#credit">{e(sup["name"])}</a></span><span>執筆：アキヤド編集部</span></p>
              </div>
              <p class="article__meta">
                <span>公開日 <time datetime="{a["date"]}">{fmt_date(a["date"])}</time></span>
                <span>更新日 <time datetime="{a["updated"]}">{fmt_date(a["updated"])}</time></span>
                <span>読了目安 約{read_minutes(a)}分</span>
              </p>
              {for_html}
          </div>
        </div>
      </header>

      <div class="container container--article article__body" style="--toc-rows: {toc_rows}">
{f'        <p class="article__lead">{lines_html(lead_rest)}</p>' + chr(10) if lead_rest else ""}
        <section class="keypoints" aria-labelledby="keypoints-title">
          <h2 id="keypoints-title" class="keypoints__title">この記事で分かること</h2>
          <ul>{keypoints}</ul>
        </section>

        <a class="to-toc" href="#toc" hidden>目次に戻る<span aria-hidden="true"> ↑</span></a>
        <nav class="toc" id="toc" aria-label="目次">
          <details class="toc__details">
            <summary class="toc__title">目次<span class="toc__count">全{len(a["sections"]) + 1}章</span></summary>
            <ol>{toc}<li><a href="#faq">よくある質問</a></li></ol>
          </details>
        </nav>

{sections}

        <aside class="inline-cta">
          <p class="inline-cta__text">{e(cv_text)}</p>
          <div class="inline-cta__actions">
            <a href="contact.html?category={a["services"][0]}&amp;from=akiyado" class="mbtn" data-cta="media-inline">無料で相談する {ARROW}</a>
            {_second_cta(a, "media-inline")}
          </div>
        </aside>

{sections_after}

        <section class="article__section" id="faq">
          <h2>よくある質問</h2>
          <div class="faq">
{faq_html(a["faq"])}
          </div>
        </section>

{note_story() if a["slug"] in NOTE_STORY_ARTICLES else ""}        <section class="sources">
          <details class="sources__fold">
            <summary class="sources__title">参考資料（{len(a["sources"])}件）</summary>
            <ul>{sources}</ul>
            <p class="sources__note">※ 本記事の数値・制度は公開日時点で公表されている資料にもとづきます。最新の情報は各機関の発表をご確認ください。</p>
          </details>
        </section>

        <section class="credit" id="credit" aria-label="この記事の監修者と執筆者" data-nosnippet>
          <div class="credit__row">
            <figure class="credit__photo"><img src="images/{sup["photo"]}" alt="{e(sup["name"])}の写真" width="600" height="600" loading="lazy" decoding="async"></figure>
            <div class="credit__body">
              <p class="credit__label">この記事の監修者</p>
              <p class="credit__name">{e(sup["name"])}<span class="credit__role">{e(sup["role"])}</span></p>
              <p class="credit__text">{e(sup["bio"])}</p>
              <div class="credit__links">
                <a href="about.html#founders" class="credit__more">プロフィールを見る {ARROW}</a>
                <ul>{"".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in sup["links"])}</ul>
              </div>
            </div>
          </div>
          <div class="credit__row">
            <span class="credit__photo credit__photo--mark">{AKIYADO_MARK}</span>
            <div class="credit__body">
              <p class="credit__label">この記事を書いた人</p>
              <p class="credit__name">アキヤド編集部</p>
              <p class="credit__text">合同会社RIVIA&amp;CO.のメディア編集部。空き家の再生から宿泊施設の運営・開業支援、WEB集客・採用支援まで、自ら宿を運営する当事者の視点で、地域の価値を活かすための情報をお届けします。調べもの・下書き・点検には AI を使い、公開する前に人が内容を確かめています（<a href="media/company.html#how">記事の作り方</a>）。</p>
              <p class="credit__text">実績：「NODE Shimoda」（静岡県下田市）を開業・運営。アキヤドの運営チームが関わる3物件では、ゲストの質問408件とレビュー79件を分析して記事にまとめています（2026年）。</p>
            </div>
          </div>
        </section>

        <div class="share">
          <p class="share__label">この記事をシェアする</p>
          <ul class="share__list">
            <li><a href="https://twitter.com/intent/tweet?url={share_url}&amp;text={share_text}" target="_blank" rel="noopener">X</a></li>
            <li><a href="https://social-plugins.line.me/lineit/share?url={share_url}" target="_blank" rel="noopener">LINE</a></li>
            <li><a href="https://www.facebook.com/sharer/sharer.php?u={share_url}" target="_blank" rel="noopener">Facebook</a></li>
            <li><button type="button" class="share__copy" data-url="{SITE}/media/{a["slug"]}.html">リンクをコピー</button></li>
          </ul>
        </div>

        <aside class="article-cta">
          <p class="mcta__title">{media_cta_title("marketing" if svc in ("marketing", "recruit") else "")}</p>
          {MCTA_POINTS}
          <div class="article-cta__actions">
            <a href="contact.html?category={svc}&amp;from=akiyado" class="mbtn" data-cta="media-article-bottom">無料で相談する {ARROW}</a>
            {_second_cta(a, "media-article-bottom")}
          </div>
          <div class="article-cta__svc">
            <p class="article-cta__title">この記事に関連するサービス</p>
            <ul class="article-cta__links">{svc_links}</ul>
          </div>
        </aside>
{guide_box}
      </div>
    </article>

    <section class="section arel">
      <div class="container container--article">
        {msec_head("あわせて読みたい記事")}
        <div class="media-grid media-grid--scroll" data-limit="3">
{chr(10).join(article_card(x) for x in related)}
        </div>
      </div>
    </section>"""

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": a["description"],
            "datePublished": a["date"],
            "dateModified": a["updated"],
            "image": (f"{SITE}/{eyecatch_path(a)}" if has_eyecatch(a) else f"{SITE}/images/ogp.jpg"),
            "mainEntityOfPage": f"{SITE}/media/{a['slug']}.html",
            "author": {"@type": "Organization", "name": "アキヤド編集部（合同会社RIVIA&CO.）", "url": f"{SITE}/about.html", "parentOrganization": {"@id": ORG_ID}},
            "contributor": {"@type": "Person", "@id": person_id(SUPERVISOR["key"]), "name": SUPERVISOR["name"], "jobTitle": "合同会社RIVIA&CO. 代表社員（監修）", "url": f"{SITE}/about.html#founders", "sameAs": [u for _, u in SUPERVISOR["links"]]},
            "publisher": org_ref(),
            "articleSection": MEDIA_CAT_NAMES[a["category"]],
            "inLanguage": "ja",
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "TOP", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "アキヤド", "item": f"{SITE}/media.html"},
                {"@type": "ListItem", "position": 3, "name": MEDIA_CAT_NAMES[a["category"]], "item": f"{SITE}/media/category-{a['category']}.html"},
                {"@type": "ListItem", "position": 4, "name": a["title"]},
            ],
        },
    ]
    page(f"media/{a['slug']}.html", a["title"], a["description"], body, current="media", jsonld=ld, cv_category=a["services"][0],
         og_type="article", og_image=(eyecatch_path(a) if has_eyecatch(a) else f"images/photos/{ARTICLE_PHOTOS[a['slug']][0]}.jpg"))
