#!/usr/bin/env python3
"""記事の機械採点（100点満点のうち40点分）と、必須条件（ゲート）の判定。品質管理部が使う。

採点基準の全体（機械40点＋品質管理部60点、合格90点以上）は docs/seo/playbook.md 5章。

使い方:
  python3 tools/article_score.py --slug <slug>                   # 記事データ（tools/articles_*.py）の1記事（推奨）。
                                                                 # build 済みの pages/media/<slug>.html を採点し、記事データと違えば止める
  python3 tools/article_score.py pages/media/<slug>.html         # build 済みの記事 HTML
  python3 tools/article_score.py docs/seo/drafts/<slug>.md      # 原稿（執筆担当の Markdown・旧形式）
  オプション: --keyword "主キーワード"（省略時は原稿の keyword: か構成案から読む） --json

原稿（Markdown）の決まった形は .claude/agents/writer.md を参照。
終了コード: ゲート違反があれば 2、なければ 0。

判定の要点:
  - 重大NGは、直後（最初の「。」か改行まで・最大16字）に否定（〜わけではない、〜ません など）があれば除く。
    また、その文が「か？」「か?」で終わる質問（FAQ の「必ず儲かりますか？」など）も除く。
  - NG・表記ゆれは、h2 見出しも対象。かぎかっこ「」『』の中と、引用（Markdown の > 行・HTML の <blockquote>）は対象外。
  - 参考資料（原稿）は「- 資料名（発行元・公表年）URL」の形。URL と4桁の年の両方がある行だけ数える。
    HTML の既存記事は URL がなくても数え、根拠欄に「URLなし」と出す。公的機関は go.jp・lg.jp などのドメインか、
    省庁・自治体の正式名称で判定する。
  - 回帰テスト: python3 tools/tests/test_article_score.py（ケースは tools/tests/score_cases.json）
"""
import argparse
import html as htmllib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---- ルール（docs/brand/ng.md・glossary.md から機械判定できるものを抜き出したもの） ----
# 重大な NG（1件でもゲート違反＝不合格）: 誇大・保証・断定
# 直後（「。」・改行まで、最大16字）に否定があるものは除く（NEGATION を参照）。
_P100 = r"[1１][0０][0０]\s?[%％]"
NG_SEVERE = [
    r"必ず(儲|稼|成功|採択|もらえ|許可が(下り|取れ))", r"確実に(儲|稼|成功)",
    r"絶対(に)?(儲|稼|成功|安全|大丈夫|失敗し(ない|ません))",
    r"(利回り|収益|家賃|元本).{0,8}保証", r"満室保証",
    r"[NnＮｎ][OoＯｏ][.．]?\s?[1１](?![0-9０-９])|ナンバーワン|日本一|日本初|国内初|業界初|業界No",
    r"(誰|だれ)でも(簡単|すぐ)", r"手間(ゼロ|なし|いらず)", r"リスク(ゼロ|なし|は(ありません|ない))",
    _P100 + r"\s?の?(安全|成功|稼働|満室)", r"(稼働率?|満室率?|満室)\s?(は|が|も)?\s?" + _P100,
    r"最安", r"唯一", r"自己資金(は|が)?\s?(ゼロ|[0０]\s?円|なし)", r"不労所得", r"放って(おいて|置いて)も",
    r"掘り出し物|掘出物", r"格安物件",
    r"(届出|許可)(は|が|も)?\s?(不要|いりません|要りません|必要ありません|必要ない)",
]
# 否定の判定: マッチの直後から最初の「。」（または改行）までの、最大16字の中だけを見る
NEGATION = r"わけではな|とは限ら|ではありませ|ではな[いく]|ません|ない|にくい|難しい|誤解"
NEG_WINDOW = 16
# 軽い NG（1件ごとに減点）: あおり・言葉づかい
NG_MINOR = [
    r"今すぐ(行動|始め)", r"知らないと(損|大変)", r"手遅れ(です|になります|になる前に)", r"放置すると(必ず|確実に)",
    r"激安|爆益|最強|神(宿|物件)", r"弊社", r"！",
    # AI が書いたような文章（playbook 5-3f）と、調査の裏側の説明（5-3e）
    r"いかがでし(たか|ょうか)", r"参考になれば幸い", r"ぜひ参考にして", r"(言|い)えるでしょう", r"ではないでしょうか",
    r"見逃せません", r"重要なポイントです", r"結論から言うと", r"することが(大切|重要)です",
    r"接続できず", r"本文を読めて", r"本文を取得", r"本文未照合", r"確認できませんでした", r"確認できていません",
]
# 遠回しな言い方（禁止。見つけたら軽微なNGとして減点する。voice.md 1章「引き算で書く」・人の指摘 2026-11-20／2026-12-11）
ROUNDABOUT = [
    # 前置き・念押し・つなぎの決まり文句
    r"と考えると分かりやすい|ざっと押さえ|あくまで目安|おもしろいことに|しておくと安心です|初めて聞く名前でも",
    r"方も(?:いる|多い|少なくない)(?:かもしれません|と思います|でしょう)|方は多いと思います|意外かもしれませんが|参考になるかもしれません",
    # 言い切らずに包む
    r"というのが私たちの(?:考え|方針|実感|学び)です|と私たちは(?:考えて|見て|感じて)います|と私たちは受け取りました",
    r"ということです。|というわけです|(?<!という)わけです。|ことになります|ことになるでしょう|という形にな|と言えます|といえます|と言えるでしょう",
]
TEXT_RUN_MAX = 1000  # 図・表・箇条書き・カード・折りたたみを挟まずに続けてよい本文の字数（playbook 15章・人の指摘 2026-12-11）
_VISUAL = (r'<(?:table|figure|svg|ul|ol|details|img|blockquote)\b'
           r'|<div class="(?:fig|stats|stat\b|carousel|compare|steps|calc|bars|chart|talk|timeline|cards|callout|flow|check)[^"]*"')


def text_runs(html):
    """図・表・箇条書き・カードなどを挟まずに続く段落（<p>）の字数の並び"""
    return [sum(len(strip_tags(p)) for p in re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", chunk, re.S))
            for chunk in re.split(_VISUAL, html)]


# 表記ゆれ（使わない表記 → 統一表記）
GLOSSARY = [
    (r"ヶ月|カ月|ヵ月", "か月"), (r"下さい", "ください"), (r"出来(る|ます|ない)", "できる"),
    (r"様々", "さまざま"), (r"たとえば", "例えば"), (r"問合せ|問合わせ", "問い合わせ"),
    (r"％", "%（半角）"), (r"Web\s?サイト", "ウェブサイト"), (r"二拠点生活", "二地域居住"),
    (r"町並み|街並み", "まちなみ"), (r"宿泊単価", "客室単価"), (r"(?<!ひとつ)ひとつ(?!ひとつ|ずつ)", "一つ"),
    (r"(?<!を)わか(る|ら|り|れ)", "分かる"),
]
# 参考資料: 公的機関の判定（URL のドメイン、または省庁・自治体の正式名称）
PUBLIC_DOMAIN = r"https?://(?:[\w-]+\.)*(?:go\.jp|lg\.jp|e-gov\.go\.jp|(?:pref|city|town|vill)\.[\w.-]+\.jp)(?:[/:?#]|$)"
_PREFS = ("北海道|青森県|岩手県|宮城県|秋田県|山形県|福島県|茨城県|栃木県|群馬県|埼玉県|千葉県|東京都|神奈川県|新潟県|富山県|"
          "石川県|福井県|山梨県|長野県|岐阜県|静岡県|愛知県|三重県|滋賀県|京都府|大阪府|兵庫県|奈良県|和歌山県|鳥取県|島根県|"
          "岡山県|広島県|山口県|徳島県|香川県|愛媛県|高知県|福岡県|佐賀県|長崎県|熊本県|大分県|宮崎県|鹿児島県|沖縄県")
PUBLIC_NAME = (
    r"国土交通省|観光庁|厚生労働省|総務省|国税庁|消防庁|内閣府|内閣官房|法務省|財務省|経済産業省|中小企業庁|文化庁|"
    r"農林水産省|環境省|金融庁|デジタル庁|気象庁|文部科学省|外務省|復興庁|スポーツ庁|林野庁|水産庁|消費者庁|"
    r"出入国在留管理庁|資源エネルギー庁|国立社会保障・人口問題研究所|日本政府観光局|JNTO|e-Gov|法務局|"
    # 観光系大手企業の集計データ（人の了承 2026-10-12）
    r"JTB(?:総合研究所)?|HIS|エイチ・アイ・エス|じゃらんリサーチセンター|日本旅行|近畿日本ツーリスト|楽天トラベル|"
    # 都道府県（直後が「の」のもの＝「〇〇県の不動産会社」などは除く）
    r"(?:" + _PREFS + r")(?:庁)?(?!の)"
    # 市区町村は、役所・役場・公式サイト・担当課の形のときだけ
    r"|[一-龥ァ-ヶ]{1,6}[市区町村]\s?(?:役所|役場|公式|ホームページ|ウェブサイト|[一-龥]{1,8}課)"
)
URL_RE = r"https?://\S+"
YEAR_RE = r"(?<![0-9])(19|20)[0-9]{2}(?![0-9])"
# 見出しの形: 疑問・定義・結論・まとめ／比較・やり方の型
HEADING_FORM = r"[？?]$|とは|(です|ます|ましょう|よう|べき)$|まとめ|違い|方法|手順|選び方|ポイント|[るうくすつむぶぐいたな]$"  # 末尾が動詞・形容詞の結論の形（「見せ方は変わる」「理由がある」）も数える（writing-master 5章。2026-12-11）


def remove_quotes(s):
    """かぎかっこ「」『』の中を除く（レビュー原文などの引用を書き換えさせないため）。入れ子にも対応。"""
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"「[^「」\n]*」|『[^『』\n]*』", "「」", s)
    return s


def is_public(src):
    return bool(re.search(PUBLIC_DOMAIN, src) or re.search(PUBLIC_NAME, src))


# 疑問文の判定: マッチの直後から、文の終わり（。！？!?・改行）までを見て、「か？」「か?」で終わる文は質問として除く
QUESTION_WINDOW = 40


def is_question(text, end):
    """text[end:] から始まる文の残りが「…か？」で終わるか（例: FAQ の「民泊のほうが必ず儲かりますか？」）"""
    m = re.match(r"[^。！!？?\n]{0,%d}([。！!？?\n]|$)" % QUESTION_WINDOW, text[end:])
    return bool(m and m.group(1) in ("？", "?") and m.group(0)[:-1].endswith("か"))


def find_severe(text):
    hits = []
    for p in NG_SEVERE:
        for m in re.finditer(p, text):
            after = re.split(r"[。\n]", text[m.end():m.end() + NEG_WINDOW], maxsplit=1)[0]
            if re.search(NEGATION, after):  # 「必ず採択されるわけではありません」などの否定は除く
                continue
            if is_question(text, m.end()):  # 「必ず儲かりますか？」などの質問は除く
                continue
            hits.append(m.group(0))
    return hits


def strip_tags(s):
    s = re.sub(r"<(script|style)\b.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return htmllib.unescape(s)


def parse_html(text):
    d = {}
    m = re.search(r'<h1[^>]*class="article__title"[^>]*>(.*?)</h1>', text, re.S)
    d["title"] = strip_tags(m.group(1)).strip() if m else ""
    m = re.search(r'<meta name="description" content="([^"]*)"', text)
    d["description"] = htmllib.unescape(m.group(1)) if m else ""
    m = re.search(r'<section class="keypoints".*?</section>', text, re.S)
    d["keypoints"] = [strip_tags(x).strip() for x in re.findall(r"<li>(.*?)</li>", m.group(0), re.S)] if m else []
    secs = re.findall(r'<section class="article__section" id="([^"]*)">(.*?)</section>', text, re.S)
    body_secs = [(i, s) for i, s in secs if i != "faq"]
    d["h2"] = [strip_tags(h).strip() for _, s in body_secs for h in re.findall(r"<h2[^>]*>(.*?)</h2>", s, re.S)]
    d["sec_lens"] = [len(strip_tags(re.sub(r"<h2[^>]*>.*?</h2>", "", s, flags=re.S)).strip()) for _, s in body_secs]
    d["para_sents"] = para_sents("".join(s for _, s in body_secs))
    d["unknown"] = unknown_names([s for _, s in body_secs])
    body = "".join(s for _, s in body_secs)
    lead = re.search(r'<p class="article__lead">(.*?)</p>', text, re.S)
    d["body_text"] = (strip_tags(lead.group(1)) if lead else "") + "\n" + strip_tags(body)
    d["text_runs"] = text_runs(body)
    # NG・表記ゆれの判定用: <blockquote>（引用）を除いた本文
    unq = re.sub(r"<blockquote\b.*?</blockquote>", "\n", body, flags=re.S)
    d["check_text"] = (strip_tags(lead.group(1)) if lead else "") + "\n" + strip_tags(unq)
    d["format"] = "html"
    d["faq"] = [strip_tags(re.sub(r'<span class="faq__mark">.*?</span>', "", q)).strip()  # 「Q」の印は除く
                for q in re.findall(r'<summary class="faq__q">(.*?)</summary>', text, re.S)]
    d["faq_text"] = strip_tags(" ".join(re.findall(r'<div class="faq__a">(.*?)</div>', text, re.S)))
    faq_ld = re.search(r'"@type": "FAQPage", "mainEntity": (\[.*?\])\}</script>', text, re.S)
    d["faq_ld"] = len(json.loads(faq_ld.group(1))) if faq_ld else 0
    m = re.search(r'<section class="sources">.*?</section>', text, re.S)
    # リンクの href（資料名がリンクになっている参考資料）も、URL ありと数える
    d["sources"] = [(strip_tags(x).strip() + " " + " ".join(htmllib.unescape(u) for u in re.findall(r'href="(https?://[^"]+)"', x))).strip() for x in re.findall(r"<li>(.*?)</li>", m.group(0), re.S)] if m else []
    links = re.findall(r'href="([^"]+)"', body)
    rel = re.search(r'(?:<span class="eyebrow">|<p class="msec__en">)Related<.*?</section>', text, re.S)  # 記事の最後の「あわせて読みたい」
    links += re.findall(r'href="([^"]+)"', rel.group(0)) if rel else []
    d["article_links"] = sorted({l for l in links if re.search(r"media/[a-z0-9-]+\.html", l) and "category-" not in l and "guide-" not in l})
    cta = re.search(r'<aside class="article-cta">.*?</aside>', text, re.S)
    d["service_links"] = sorted(set(re.findall(r'href="[^"]*(service-[a-z]+\.html)', body + (cta.group(0) if cta else ""))))
    d["keyword"] = ""
    return d


def parse_md(text):
    d = {"keyword": ""}
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", fm.group(1), re.M)) if fm else {}
    body = text[fm.end():] if fm else text
    d["title"] = meta.get("title", "").strip()
    d["description"] = meta.get("description", "").strip()
    d["keyword"] = meta.get("keyword", "").strip()
    parts = re.split(r"(?m)^## ", body)
    sec = {p.split("\n", 1)[0].strip(): (p.split("\n", 1)[1] if "\n" in p else "") for p in parts[1:]}
    kp = next((v for k, v in sec.items() if "ポイント" in k and "この記事" in k), "")
    d["keypoints"] = [x.strip() for x in re.findall(r"(?m)^[-*]\s+(.*)$", kp)]
    fixed = ("この記事のポイント", "よくある質問", "参考資料")
    body_keys = [k for k in sec if not any(f in k for f in fixed)]
    d["h2"] = body_keys
    # 本文には h2 見出しも含める（見出しの NG・表記ゆれも判定するため）
    d["body_text"] = parts[0] + "\n" + "\n".join(k + "\n" + sec[k] for k in body_keys)
    # NG・表記ゆれの判定用: Markdown の引用（> で始まる行）を除いた本文
    d["check_text"] = "\n".join(l for l in d["body_text"].split("\n") if not l.lstrip().startswith(">"))
    d["format"] = "md"
    faq = next((v for k, v in sec.items() if "よくある質問" in k), "")
    d["faq"] = re.findall(r"(?m)^### (?:Q[.:：]?\s*)?(.*)$", faq)
    d["faq_ld"] = len(d["faq"])
    d["faq_text"] = faq
    src = next((v for k, v in sec.items() if "参考資料" in k), "")
    d["sources"] = [x.strip() for x in re.findall(r"(?m)^[-*]\s+(.*)$", src)]
    links = re.findall(r"\]\(([^)]+)\)", d["body_text"])
    d["article_links"] = sorted({l for l in links if re.search(r"media/[a-z0-9-]+\.html", l)})
    d["service_links"] = sorted({m for l in re.findall(r"\]\(([^)]+)\)", body) for m in re.findall(r"service-[a-z]+\.html", l)})
    return d


def load_article(slug):
    """tools/build.py の記事データ（ARTICLES。tools/articles_*.py も含む）から1記事を取り出す。
    build.py を読み込むだけで、ページは作らない（要 pip install beautifulsoup4 pillow）"""
    sys.path.insert(0, str(ROOT / "tools"))
    import build  # noqa: E402  build.py は __main__ でないときはページを書き出さない
    a = build.ARTICLE_BY_SLUG.get(slug)
    if a is None:
        raise SystemExit(f"記事データに slug={slug} がない（tools/articles_*.py・tools/build.py の ARTICLES を確認）")
    return a


def parse_article(a):
    """記事データ（dict）→ 採点用のデータ。parse_html と同じ形にする（HTML を作らずに採点できる）。
    本文は記事データの sections の HTML、リード文は description（記事ページと同じ）"""
    secs = [(sid, h, body) for sid, h, body in a["sections"]]
    body_html = "".join(f"<h2>{htmllib.escape(h)}</h2>{body}" for _, h, body in secs)
    d = {"title": a["title"], "description": a["description"], "keypoints": list(a["keypoints"]),
         "h2": [h for _, h, _ in secs],
         "sec_lens": [len(strip_tags(body).strip()) for _, _, body in secs],
         "para_sents": para_sents("".join(body for _, _, body in secs)),
         "long_paras": long_paras("".join(_split_paras(body) for _, _, body in secs))}
    d["body_text"] = (a.get("lead") or a["description"]) + "\n" + strip_tags(body_html)
    d["text_runs"] = text_runs(body_html)
    unq = re.sub(r"<blockquote\b.*?</blockquote>", "\n", body_html, flags=re.S)
    d["check_text"] = (a.get("lead") or a["description"]) + "\n" + strip_tags(unq)
    d["format"] = "html"  # 参考資料は HTML の記事と同じ数え方（URL なしも数え、根拠欄に明記）
    d["faq"] = [q for q, _ in a["faq"]]
    d["faq_text"] = strip_tags(" ".join(ans for _, ans in a["faq"]))
    d["faq_ld"] = len(a["faq"])  # 構造化データ FAQPage は同じ faq から作られる
    d["sources"] = list(a["sources"])
    links = re.findall(r'href="([^"]+)"', body_html) + [f"media/{x}.html" for x in a.get("related", [])]
    d["article_links"] = sorted({l for l in links if re.search(r"media/[a-z0-9-]+\.html", l) and "category-" not in l and "guide-" not in l})
    # 記事末尾の「この記事に関連するサービス」は services から作られる
    d["service_links"] = sorted(set(re.findall(r'href="[^"]*(service-[a-z]+\.html)', body_html)) | {f"service-{k}.html" for k in a["services"]})
    d["keyword"] = a.get("keyword", "")
    return d


def stale_fields(data, html):
    """記事データから作った採点用データと、HTML から読んだものの食い違い（build のし忘れの検出）"""
    # 参考資料の URL は HTML では &amp; になるので、文字参照を戻してから比べる
    norm = lambda x: re.sub(r"\s+", "", htmllib.unescape(x))
    out = []
    for key, label in (("title", "title"), ("description", "説明文"), ("keypoints", "この記事のポイント"),
                       ("h2", "見出し"), ("faq", "よくある質問"), ("sources", "参考資料")):
        dv, hv = data[key], html[key]
        if isinstance(dv, list):
            same = [norm(x) for x in dv] == [norm(x) for x in hv]
        else:
            same = norm(dv) == norm(hv)
        if not same:
            out.append(label)
    return out


def md_plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`>#|]", "", s)
    return s


# 日本語として自然か（参考。点数には入れず、見つけた箇所を知らせる。voice.md 2-7）。誤検出もあるので、最後は読んで判断する
JA_STYLE = [
    ("「の」の3連続", r"(?<![こそあど])の[^。、！？「」（）\s]{1,8}?(?<![こそあど])の[^。、！？「」（）\s]{1,8}?(?<![こそあど])の"),
    ("直訳調（公式資料・英語の言い回しを持ち込んでいる。普段の言葉で言い直す。voice.md 2-7・人の指摘 2026-11-20）", r"のための仕組み|イメージとしては|という形です|区分に入|見立てです|効き目のある"),
    ("AI の決まり文句・決まった前置き（読み手の場面・問い・答えから入る。voice.md 0章・人の方針 2026-12-08）", r"非常に重要な|押さえておく必要があ|理解しておくこと(?:が|は)(?:大切|重要)|多くの方が気になる|について(?:詳しく)?(?:解説|説明)します|見ていきましょう|最後に(?:、)?まとめ|とは何でしょうか|のが答えです"),
    ("回りくどい言い方", r"することができ|することが可能|ことが可能です|を行(?:う|います|いましょう)|という形で|における|に関して|させていただ|と言えます|ことが重要です|ことが大切になります"),
    ("重ね言葉", r"まず最初に|一番最初|最後の最後|あらかじめ予約|返事を返|被害を被|後で後悔|必ず必要|過半数を超|今現在|約[0-9０-９,.万億]+[^。、]{0,4}(?:ほど|程度|前後|くらい|ぐらい)|製造メーカー|違和感を感じ|元旦の朝"),
    ("話し言葉の接続詞（書き言葉に）", r"(?:^|[。>])(?:だから|でも|なので|だけど)(?=[、ぁ-んァ-ン一-龯])"),
    ("話し言葉の「要る」（「必要」「かかる」に。voice.md 1章・人の指摘 2026-12-11）", r"要(?:る|り|ら)"),
    ("人物の見えない呼び方（実例の主役なら、年齢・きっかけなど本人が話した事実を添えて紹介する。一言の紹介ならそのままでよい。voice.md 2-4c・人の指摘 2026-12-23）", r"(?:この|その|ある|[都道府県市区町村]の)(?:運営者|事業者|オーナー)(?:は|が|の|に|も|、)"),
    ("ら抜き言葉", r"(?:見|来|寝|着|居|出)れ(?:る|ます|ない|ません)"),
    ("二重否定", r"ないことはない|なくはない|ないわけではない|なくもない"),
    ("行き先が抜けている（どこへ？）", r"(?<![にへ])(?<!現地)(?<!宿)(?:行かなく|行く必要|行けなく|通わなく|来なくても|戻らなく)"),
    # 何を指すか読み手が推測しないと分からない言葉（文脈で具体的に言えているか、人が読んで確かめる。editorial-engine.md 3-1・3-3・4-2・人の共有 2026-12-12）
    ("中身の見えにくい言葉（何が・誰に・何ができないのかを具体的に書く。editorial-engine.md 3〜4章）", r"引っかかり|選ばれる理由|接点を(?:つく|作|持)|価値を(?:可視化|届け|伝え)|魅力を届け|世界観を(?:伝え|届け|発信)|考え方(?:まで|が)伝わら|つながる場所|で作る得|使う得|持つ得"),
    ("全角の英数字（半角にする）", r"[０-９Ａ-Ｚａ-ｚ]"),
    ("半角の！？（）（全角にする）", r"(?<=[ぁ-んァ-ン一-龯])[!?()]|[()](?=[ぁ-んァ-ン一-龯])"),
    ("AI の定型の言い回し（場面・理由で言い直す。docs/seo/content-engine.md 4章・人の方針 2026-12-10）", r"いかがでしたでしょうか|ここで重要なのは|を押さえておきましょう|という点に注意が必要です|まずは[^。]{0,12}を理解しましょう"),
]


KANA_WORDS = re.compile(
    r"まね(?=され|し|でき)|だれ(?=[がもかにをとのでへ])|いちばん|(?<=[をがはも])そろ(?=[えいっうわ])|ごみ|たとえば|あいさつ|しくみ|ほめ(?=[るらて])|"
    r"いろいろ|とくに|もとづ[いくき]|片づ[けい]|裏づけ|くり返|やりとり|はじめての|くわし[いく]|もうか[るらっ]|いま(?=の[^とう]|は[、。])|うのみ")


def ja_style(text):
    """日本語として不自然になりやすい書き方を探す。[(種類, 前後の文字)]"""
    hits = []
    text_ = re.sub(r"\(([一二三四五六七八九十]+)\)", r"（\1）", text)  # 法令の項番号「(五)項」は数えない
    for name, pat in JA_STYLE:
        for m in re.finditer(pat, text_):
            hits.append((name, text_[max(0, m.start() - 6):m.end() + 4].replace("\n", " ")))
    for m in KANA_WORDS.finditer(text):  # 普通は漢字・カタカナで書く語（voice.md 2-3・人の指摘 2026-12-24）
        hits.append(("普通は漢字・カタカナで書く言葉がひらがな（voice.md 2-3）", text[max(0, m.start() - 6):m.end() + 4].replace("\n", " ")))
    sents = [x.strip() for x in re.split(r"(?<=[。！？])|\n", text) if len(x.strip()) >= 5]
    for x in sents:
        # 「一方で」は2つを並べて比べる言葉。注意点や意外な結果を足す所には合わない（voice.md 1章・人の指摘 2026-12-24）
        if re.match(r"一方で?、.*(?:とは限|限りがあ|危うさ|赤字|届か|制約)", x):
            hits.append(("「一方で」で注意点や意外な結果を足している（「ただ、」「それなのに、」に）", x[:30] + "…"))
        if x.count("、") >= 5:  # 並べ挙げ（「A、B、C」）もあるので、5つ以上のときだけ
            hits.append(("読点が多い（1文に5つ以上。並べ挙げは「・」か箇条書きに、それ以外は文を分ける）", x[:30] + "…"))
        if x.endswith("。") and len(re.findall(r"[0-9.]+(?:[%％倍]|ポイント)", x)) >= 3:  # 頭の中で比べさせない（playbook 15-3・人の指摘 2026-12-24）
            hits.append(("比べる数字が1文に3つ以上（グラフか表にして、本文は読み取れることを書く）", x[:30] + "…"))
        if x.count("が、") >= 2:
            hits.append(("「〜が、」が1文に2回（文を分ける）", x[:30] + "…"))
    # 文頭の接続の言葉を機械的に足していないか（つながりが分かれば省く。docs/seo/content-engine.md 4章・人の方針 2026-12-10）
    conj = [x for x in sents if re.match(r"(?:また|さらに|なお|一方で|そのため|つまり)、", x)]
    if len(conj) >= 6:
        hits.append(("文頭の「また・さらに・なお・一方で・そのため・つまり」が多い（6文以上。つながりが分かれば省く）", f"{len(conj)}文"))
    for i in range(len(sents) - 2):  # 同じ文末が3文続く（「〜します。〜します。〜します。」）
        ends = {re.sub(r"[。！？]$", "", x)[-4:] for x in sents[i:i + 3]}
        if len(ends) == 1 and sents[i].endswith("。"):
            hits.append(("同じ文末が3文続く", "…" + sents[i + 2][-12:]))
    # 特定の市の案内を、例だと添えずに主語として並べる（その市に住む人向けの記事と誤解される。voice.md 2-7・人の指摘 2026-11-14）
    cities = [c for c in re.findall(r"([一-龥]{1,4}[市町村])(?:は|が|では|の案内)", text_)
              if c not in ("市区町村", "市町村", "区市町村", "各市", "同市", "市町")]
    if len(cities) >= 6 and not re.search(r"たとえば|例えば|を例に|例として|一例|[都道府県]内では|[都道府県]内の", text_):
        hits.append(("特定の市を、例だと添えずに主語として並べている（「たとえば」「〜を例に」と添え、読み手の地域での確かめ方も書く）", "、".join(sorted(set(cities)))[:30]))
    # 規則を伝える文が3つ続く（ガイドブックを訳したように硬くなる。場面か「自分の宿ではどうなるか」を挟む。voice.md 1章・人の指摘 2026-11-20）
    rule_end = re.compile(r"(書かれています|とあります|とされています|決まりです|決まりがあります|禁止されています|禁止です|案内しています|求められます|必要があります)。$")
    for i in range(len(sents) - 2):
        if all(rule_end.search(x) for x in sents[i:i + 3]):
            hits.append(("規則を伝える文が3つ続く（前に場面を置くか、3つ目を「自分の宿ではどうなるか」に変える）", sents[i][:30] + "…"))
    # 出典の名前と時点だけの※注を本文に置く（説明書のように読める。出典は記事の最後の参考資料にまとめる。voice.md 1章・人の指摘 2026-11-20）
    for m in re.finditer(r"※\s*[^\n。「」]{0,30}「[^」\n]{0,60}」[^\n]*", text_):
        hits.append(("出典の名前と時点の※注が本文にある（出典は参考資料にまとめ、本文から外す）", m.group(0)[:30] + "…"))
    # 数字の読み方の断りを本文の段落で説明する（答えより断りが目立つ。図・表の下の※注にまとめる。voice.md 1章・人の指摘 2026-12-04）
    for line in text_.split("\n"):
        s = line.strip()
        if s.startswith("※"):
            continue
        if re.match(r"(この|なお、この|ただし、この)(約?[0-9０-９.,]+[%％件]|数字|割合|数|件数|集計)(は|には)", s) and re.search(r"ではありません|ではない|出ていません|分かりません", s):
            hits.append(("数字の読み方の断りが本文の段落にある（図・表の下の※注にまとめる）", s[:30] + "…"))
    # AI 特有の冗長表現（docs/seo/writing-master.md 3-4。人の方針 2026-12-08）
    for pat in (r"非常に重要(なポイント|です)", r"大きなポイントとなります", r"重要な要素の一つです", r"押さえておく必要があります",
                r"理解しておくことが(大切|重要)です", r"と言えるでしょう", r"が求められます", r"ではないでしょうか", r"することが可能です",
                r"多くの方が気になる", r"いかがでしたでしょうか", r"ここまで解説してきました", r"以上のことから分かるように", r"これらを踏まえると",
                r"今回は[^。\n]{1,20}について解説します", r"をご存じでしょうか", r"近年、[^。\n]{1,20}が注目されています", r"にはさまざまなメリットがあります", r"を意識しましょう"):
        for m in re.finditer(pat, text_):
            hits.append(("AI 特有の強調・まとめの表現（writing-master 5章。言い切るか、具体に置き換える）", text_[max(0, m.start() - 12):m.end()]))
    # 不自然な定型導入の繰り返し（同 3-2。1回は許し、2回以上で出す）
    intro_pats = (r"とは何でしょうか", r"まずは[^。\n]{1,20}について解説します", r"ここでは[^。\n]{1,20}について詳しく見ていきましょう",
                  r"それでは、?[^。\n]{0,20}(について解説します|詳しく見ていきましょう)", r"次に、[^。\n]{1,20}について説明します", r"最後に、まとめます")
    intro = [m.group(0) for pat in intro_pats for m in re.finditer(pat, text_)]
    # 決まった言い回しの多用（writing-master 5章「決まった言い回しの多用」。同じ型を3回以上使うと均一な AI らしさが出る）
    for pat, name in ((r"ここで重要なのが", "ここで重要なのが"), (r"ポイントは", "ポイントは"), (r"(^|。|\n)つまり、", "つまり、"), (r"(^|。|\n)このように、", "このように、")):
        k = len(re.findall(pat, text_))
        if k >= 3:
            hits.append(("決まった言い回しの多用（writing-master 5章。言い方を変えるか、消す）", f"「{name}」{k}回"))
    if len(intro) >= 2:
        hits.append(("定型の導入が繰り返されている（writing-master 5章。前の話を受けて、次の話に進む理由を書く）", "／".join(x[:20] for x in intro[:4])))
    # つなぎのためだけの文（読み手に何も渡さない。前の節の結論・次の節の答えにつながりを持たせる。voice.md 1章・人の指摘 2026-12-10）
    for x in re.split(r"(?<=[。？])", text_):
        x = x.strip()
        if len(x) <= 40 and re.match(r"(ここまで|ここからは|次は|次に、|続いて|最後に|最後は|まずは|では、|それでは|もう一つ、|もうひとつ、)", x) and (
                re.search(r"(見ていきます|見ていきましょう|見てみます|紹介します|説明します|整理します|まとめます|比べます|の話です|の話でした)。$", x)
                or re.fullmatch(r"(次は|最後は|もう一つ、)[^。]{0,22}(です|あります)。", x) or re.fullmatch(r"では、[^。]{0,30}(でしょう|のでしょう|のか)[。？]", x)):
            hits.append(("つなぎだけの文（消して、つながりは前の節の結論か次の節の答えに持たせる）", x))
    # 税金のしくみを説明しているのに、「人によって変わる」前提がない（一般的なしくみが、読み手に当てはまる答えに読める。
    # 税の説明を始める節の頭に tools/figures.py の tax_premise() を置く。voice.md 2-6・人の指摘 2026-12-07）
    tax_words = ("所得税", "住民税", "法人税", "控除", "減価償却", "損益通算", "譲渡所得", "雑所得", "事業所得", "不動産所得", "確定申告", "経費にでき")
    n_tax = sum(text_.count(w) for w in tax_words)
    if n_tax >= 6 and "税金は、人によって変わります" not in text_:
        hits.append(("税金のしくみの説明に「人によって変わる」前提がない（税の節の頭に tax_premise() を置く）", f"税の語 {n_tax} か所"))
    return hits


def para_sents(html):
    """本文の段落（<p>）の文だけを取り出す（表・箇条書き・図・注記は除く）。言い直しの点検用"""
    out = []
    for p in re.findall(r"<p(?![^>]*class=\"(?:table-note|fig__|carousel|callout__label|stat))[^>]*>(.*?)</p>", html, re.S):
        for x in re.split(r"(?<=[。！？])", strip_tags(p)):
            x = x.strip()
            if len(x) >= 18:
                out.append(x)
    return out


def _grams(x, n=3):
    x = re.sub(r"[、。「」（）()\s・]", "", x)
    return {x[i:i + n] for i in range(len(x) - n + 1)}


PARA_LIMIT = 120  # 自動で分けたあとの1段落の字数の上限（目安は100字＝スマホで5行ほど。話がちぎれる所は120字までまとめる。docs/design-guide.md 3章「段落はスマホで5行まで」。人の指摘 2026-12-17）


def _split_paras(html):
    """ページを作るときと同じく、長い段落を文の切れ目で分けた HTML（build の split_paras）"""
    import build  # noqa: E402
    return build.split_paras(html)


def long_paras(html):
    """文の切れ目で分けても PARA_LIMIT 字を超える段落（1文が長すぎる・改行で並べた段落）。文を2つに分けて書き直す"""
    out = []
    for m in re.finditer(r"<p>((?:(?!</?p[ >]).)*?)</p>", html, flags=re.S):
        t = strip_tags(m.group(1)).strip()
        if len(t) > PARA_LIMIT:
            out.append(("1段落が長い（文を2つに分ける。スマホで6行まで）", f"{len(t)}字「{t[:24]}…」"))
    return out


def unknown_names(sections):
    """章の中で最初に出る「Aさん」「下田の宿」に、誰・どこの宿かの紹介がない所（docs/seo/writing-master.md 10章の①。人の指摘 2026-12-24）。
    その人を1本まるごと紹介する記事（10回以上出る・本人の発言「Aさん「…」」がある）と、
    直前に説明が付く所（「別荘を週末のDIYで直したBさん」）は数えない"""
    texts = [strip_tags(re.sub(r"<(figure|table|h2)\b.*?</\1>", "", s, flags=re.S)) for s in sections]
    whole, hits = "".join(texts), []
    for t in texts:
        for name in sorted(set(re.findall(r"[A-H]さん", t))):
            i = t.index(name)
            if whole.count(name) < 10 and name + "「" not in whole and t[max(0, i - 1):i] not in ("た", "る") and not re.search(r"取材|オーナー|会社員|夫婦|経営者|営む", t[max(0, i - 60):i]):
                hits.append(("章の最初に出る人の紹介がない（「取材した民泊オーナーのAさん」のように）", t[max(0, i - 12):i + 16].replace("\n", " ")))
        i = t.find("下田の宿")
        if i >= 0 and not re.search(r"私たち|創業メンバー|RIVIA|アキヤド|当社", t[:i]):
            hits.append(("章の最初に出る宿の紹介がない（「私たちが下田市で運営する宿」のように）", t[max(0, i - 12):i + 16].replace("\n", " ")))
    return hits


def repeat_style(d):
    """同じ内容の言い直し（docs/seo/writing-master.md「同じ説明の繰り返し」。人の指摘 2026-12-10）。
    本文の段落の文どうしで、3文字の並びが6割以上重なる組を出す。文字数の上限は設けない（編集の基準は文字数ではなく読み手にとっての価値）"""
    S = d.get("para_sents", [])
    G = [_grams(x) for x in S]
    hits = []
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            a, b = G[i], G[j]
            if a and b and len(a & b) / min(len(a), len(b)) >= 0.6:
                hits.append(("同じ内容の言い直し（どちらかを消すか、1つにまとめる）", f"「{S[i][:24]}…」と「{S[j][:24]}…」"))
    return hits[:8]


# AI が作りがちなタイトルの型（docs/seo/editorial-engine.md 19章）。使ってはいけないのではなく「型に頼っていないか」を見直すきっかけ（点数外の参考）
TITLE_CLICHES = [r"徹底解説", r"完全ガイド", r"のすべて", r"で失敗しないために", r"知っておきたい[0-9０-９一二三四五六七八九十]+つのポイント",
                 r"を成功させる方法", r"基礎知識と注意点", r"メリット・デメリット", r"とは[？?].*仕組みから解説"]


def title_cliches(title):
    return [f"タイトルの定型（editorial-engine 19章）：{m.group(0)}" for p in TITLE_CLICHES for m in re.finditer(p, title)]


def score(d):
    items, gates = [], []

    def add(name, got, mx, note):
        items.append({"項目": name, "得点": max(0, min(mx, got)), "満点": mx, "根拠": note})

    title, kw = d["title"], d["keyword"]
    tl = len(title)
    add("title の長さ（40字以内）", 2 if 0 < tl <= 40 else (1 if tl <= 45 else 0), 2, f"{tl}字")
    head = kw.split()[0] if kw else ""
    pos = title.find(head) if head else -1
    add("主キーワードが title の前半（20字以内）にある", 3 if 0 <= pos <= 20 else 0, 3,
        f"キーワード「{head or '未指定'}」の位置 {pos if pos >= 0 else 'なし'}")
    dl = len(d["description"])
    add("meta description（50〜140字）", 3 if 50 <= dl <= 140 else (1 if 40 <= dl <= 160 else 0), 3, f"{dl}字")
    kp = len(d["keypoints"])
    # 各項目の最初の一文（太字で出る）は短く（45字以内）。長い項目は補足に回す（playbook 13-8）
    kp_long = [k for k in d["keypoints"] if len(re.split(r"。", k, 1)[0]) > 45]
    add("この記事のポイント（3〜5項目。各項目の最初の一文は45字以内）", max(0, (4 if 3 <= kp <= 5 else (2 if kp in (2, 6) else 0)) - (1 if kp_long else 0)), 4, f"{kp}項目、長い最初の一文 {len(kp_long)}件")
    h2 = d["h2"]
    form = sum(1 for h in h2 if re.search(HEADING_FORM, h))
    # 薄い節（本文250字未満）が4割を超えるときは減点（playbook 5-3h。薄い話は節に分けず、前後の節にまとめる）
    sl = d.get("sec_lens", [])
    thin = sum(1 for n in sl if n < 250)
    thin_ok = not sl or thin / len(sl) <= 0.4
    hp = 2 if 4 <= len(h2) <= 8 else (1 if 3 <= len(h2) <= 10 else 0)
    add("見出し h2 の数（4〜8個）と、薄い節（250字未満）が4割以下", hp if thin_ok else 0, 2, f"{len(h2)}個、薄い節 {thin}/{len(sl)}")
    ratio = form / len(h2) if h2 else 0
    add("見出しが疑問・結論の形（60%以上）", 2 if ratio >= 0.6 else (1 if ratio >= 0.4 else 0), 2, f"{form}/{len(h2)}")
    fq = len(d["faq"])
    ok_ld = d["faq_ld"] == fq
    add("よくある質問（3問以上・構造化データと一致）", (2 if fq >= 3 else 0) + (2 if ok_ld and fq else 0), 4,
        f"{fq}問／構造化データ {d['faq_ld']}問")
    src = d["sources"]
    if d.get("format") == "html":
        # 既存の HTML 記事は参考資料に URL がないものが多いので、URL なしでも数える（根拠欄に明記）
        counted = src
        no_url = sum(1 for s in src if not re.search(URL_RE, s))
        extra = f"・URLなし {no_url}件" if no_url else ""
    else:
        # 原稿: 「- 資料名（発行元・公表年）URL」。URL と4桁の年の両方がある行だけ数える
        counted = [s for s in src if re.search(URL_RE, s) and re.search(YEAR_RE, s)]
        skipped = len(src) - len(counted)
        extra = f"・URLか年がなく数えない行 {skipped}件" if skipped else ""
    pub = sum(1 for s in counted if is_public(s))
    add("参考資料（3件以上・公的機関か観光系大手企業を含む）", (3 if len(counted) >= 3 else len(counted)) + (2 if pub else 0), 5,
        f"{len(counted)}件（うち公的機関 {pub}件{extra}）")
    al, sl = d["article_links"], d["service_links"]
    add("他の記事へのつながり（本文の案内と「あわせて読みたい」で2本以上。本文の案内は1節1つ・1記事5つまで＝seo_check）", 2 if len(al) >= 2 else len(al), 2, f"{len(al)}本")
    add("関連サービスへのリンク（1本以上）", 2 if sl else 0, 2, ", ".join(sl) or "なし")

    text = d["body_text"]
    plain = md_plain(text)
    sents = [s.strip() for s in re.split(r"[。！？\n]", plain) if len(s.strip()) >= 5]
    avg = sum(map(len, sents)) / len(sents) if sents else 0
    long_ = sum(1 for s in sents if len(s) > 80)
    lr = long_ / len(sents) if sents else 0
    add("1文の平均（60字以下）", 2 if avg <= 60 else (1 if avg <= 70 else 0), 2, f"平均 {avg:.0f}字（{len(sents)}文）")
    add("80字を超える文（5%以下）", 2 if lr <= 0.05 else (1 if lr <= 0.10 else 0), 2, f"{long_}文（{lr*100:.0f}%）")

    # NG・表記ゆれの判定対象: 引用（> 行・<blockquote>）とかぎかっこ「」『』の中を除く
    check = md_plain(d.get("check_text", text))
    faq_plain = md_plain(d.get("faq_text", ""))
    full = remove_quotes("\n".join([title, d["description"], *d["keypoints"], check, *d["faq"], faq_plain]))
    severe = find_severe(full)
    minor = [m.group(0) for p in NG_MINOR for m in re.finditer(p, full)]
    minor += [f"遠回し「{m.group(0)}」" for p in ROUNDABOUT for m in re.finditer(p, full)]
    minor += [f"図や表なしで文章が{n}字続く" for n in d.get("text_runs", []) if n > TEXT_RUN_MAX]
    add("NG表現（軽微）なし", 4 - 2 * len(minor), 4, "、".join(minor) or "なし")
    if severe:
        gates.append("重大なNG表現（誇大・保証・断定）: " + "、".join(severe))
    gloss = []
    for p, right in GLOSSARY:
        for m in re.finditer(p, remove_quotes(check + "\n" + "\n".join(d["keypoints"] + d["faq"]) + "\n" + faq_plain)):
            gloss.append(f"{m.group(0)}→{right}")
    add("表記ゆれなし（glossary）", 3 - len(gloss), 3, "、".join(gloss[:8]) or "なし")

    # 出典の付いていない数値（ゲートではなく品質管理部への注意喚起）
    nums = re.findall(r"[0-9０-９][0-9,，.．]*\s?(?:%|万|億|円|件|人|泊|室|日|か月|年)", plain)
    total = sum(i["得点"] for i in items)
    # 本文の長さ（参考。点数外・目安なし）。文字数は問わない（主題を必要十分に説明できていればよい。
    # writing-master 3章10番。人の方針 2026-12-18）。採点で見比べるための数字として出すだけ
    body_len = len(re.sub(r"\s", "", plain))
    length_note = f"本文 約{body_len:,}字（目安なし。主題を必要十分に説明できているかで見る）"
    return {"機械採点": total, "機械満点": 40, "項目": items, "ゲート違反": gates, "本文の長さ（参考）": length_note,
            "数値の出現数": len(nums), "注意": "数値ごとの出典の確認は品質管理部（正確性・20点）が行う",
            "日本語の自然さ（参考）": title_cliches(title) + [f"{n}：{t}" for n, t in ja_style(full) + d.get("unknown", []) + repeat_style(d) + d.get("long_paras", [])]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--slug", default="", help="記事データ（tools/articles_*.py）の1記事を採点する（build 済みの HTML を使い、記事データとの食い違いを確かめる）")
    ap.add_argument("--keyword", default="")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.slug:
        # build 済みの HTML を採点する（図解・表の加工も含めて、読者が見る本文と同じになるため）。
        # 記事データと HTML の要素（title・説明・ポイント・見出し・FAQ・参考資料）を照らし合わせ、
        # 違っていれば build のし忘れとして止める
        p = ROOT / "pages" / "media" / f"{a.slug}.html"
        stem = a.slug
        art = load_article(a.slug)
        if not p.is_file():
            raise SystemExit(f"{p.relative_to(ROOT)} がない。先に python3 tools/build.py を実行する")
        d = parse_html(p.read_text(encoding="utf-8"))
        stale = stale_fields(parse_article(art), d)
        if stale:
            raise SystemExit(f"{p.relative_to(ROOT)} が記事データと違う（{'、'.join(stale)}）。先に python3 tools/build.py を実行する")
        d["keyword"] = art.get("keyword", "")  # 主キーワードは記事データの keyword を使う（HTML には出ないため）
    elif a.path:
        p = Path(a.path)
        text = p.read_text(encoding="utf-8")
        d = parse_html(text) if p.suffix == ".html" else parse_md(text)
        stem = p.stem
    else:
        ap.error("採点する原稿・HTML のパスか、--slug <slug> を指定する")
    if a.keyword:
        d["keyword"] = a.keyword
    if not d["keyword"]:
        brief = ROOT / "docs/seo/briefs" / f"{stem}.md"
        if brief.exists():
            m = re.search(r"(?m)^(?:[-*]\s*)?(?:\*\*)?(?:主キーワード|狙うキーワード|キーワード)(?:\*\*)?[:：]\s*(.+)$", brief.read_text(encoding="utf-8"))
            d["keyword"] = m.group(1).strip().strip("「」`") if m else ""
    if not d["keyword"]:  # キーワード表の「担当記事」から読む
        kw = ROOT / "docs/seo/keywords.md"
        if kw.exists():
            for line in kw.read_text(encoding="utf-8").splitlines():
                if f"media/{stem}.html" in line:
                    first = line.strip("|").split("|")[0]
                    d["keyword"] = re.split(r"[／（(]", first)[0].strip()
                    break
    r = score(d)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(f"# 機械採点: {r['機械採点']} / 40 点（{p}）\n")
        print("| 項目 | 得点 | 根拠 |\n|---|---|---|")
        for i in r["項目"]:
            print(f"| {i['項目']} | {i['得点']}/{i['満点']} | {i['根拠']} |")
        print(f"\nゲート違反: {'、'.join(r['ゲート違反']) or 'なし'}")
        print(f"数値の出現: {r['数値の出現数']} か所（すべて出典との照合が必要）")
        print(f"本文の長さ（参考・点数外）: {r['本文の長さ（参考）']}")
        js = r["日本語の自然さ（参考）"]
        print(f"\n日本語の自然さ（参考・点数外。voice.md 2-7）: {len(js)} 件" + ("" if js else "（なし）"))
        for x in js[:40]:
            print(f"- {x}")
    sys.exit(2 if r["ゲート違反"] else 0)


if __name__ == "__main__":
    main()
