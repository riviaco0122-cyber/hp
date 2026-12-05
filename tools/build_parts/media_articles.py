# -*- coding: utf-8 -*-
# build.py の一部：アキヤド：記事データの読み込みと、写真・アイキャッチ・記事カード・ヘッダー・フッター・相談の案内。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する
# （ほかの部分の関数・定数はそのまま使える。import は不要）。

# ---------------------------------------------------------------- media (articles)
# 読者が「何をしたいか」で探せるテーマ。1つの記事が複数のテーマに入る（先頭が主なテーマ）
MEDIA_CATEGORIES = [
    ("sell", "売る・手放す"),
    ("lend", "貸す・任せる"),
    ("house", "物件・改修"),
    ("start", "開業・手続き"),
    ("money", "お金・税金"),
    ("operate", "集客・運営"),
    ("trend", "観光と地域"),
]
# 以前のカテゴリのURLから、近いテーマへ転送する（vercel.json）
OLD_CATEGORY_REDIRECTS = {"akiya": "house", "market": "trend", "chiho": "trend", "kaigyo": "start", "keiei": "operate"}

from articles_base import ARTICLES_BASE  # 初期の記事（記事データは tools/articles_*.py）
ARTICLES = list(ARTICLES_BASE)


MEDIA_CAT_NAMES = dict(MEDIA_CATEGORIES)
ARTICLE_BY_SLUG = {a["slug"]: a for a in ARTICLES}


def fmt_date(d):
    return d.replace("-", ".")


def read_minutes(a):
    import re as _re
    text = _re.sub(r"<[^>]+>", "", "".join(h for _, _, h in a["sections"]))
    return max(3, round(len(text) / 500))


# 予約公開の記事（2026-11-01 から1日おきに公開。公開日前は一覧に出さない。記事ページは転送せずそのまま表示）
from articles_sched1 import ARTICLES_SCHED1
from articles_sched2 import ARTICLES_SCHED2
from articles_case import ARTICLES_CASE
from articles_series1 import ARTICLES_SERIES1
from articles_series2 import ARTICLES_SERIES2
from articles_series3 import ARTICLES_SERIES3
from articles_auto import ARTICLES_AUTO  # AI社員チームが追加する記事
from articles_interviews import ARTICLES_INTERVIEWS  # 民泊オーナーへの取材をもとにした事例（人から受け取った一次情報）
for _a in ARTICLES_SCHED1 + ARTICLES_SCHED2 + ARTICLES_CASE + ARTICLES_SERIES1 + ARTICLES_SERIES2 + ARTICLES_SERIES3 + ARTICLES_AUTO + ARTICLES_INTERVIEWS:
    _a.setdefault("tone", "sand")
    _a.setdefault("updated", _a["date"])
    ARTICLES.append(_a)
# 削除した記事（2026-10-14 人の依頼。読み手の必要度が低い・専門的すぎる記事）。旧URLは vercel.json で近い記事へ 301
DELETED_ARTICLES = {
    "akiya-rate-and-inn": "why-akiya-utilization-now",
    "akiya-regional-revitalization": "why-akiya-utilization-now",
    "inbound-regional-dispersion": "long-stay-travel-demand",
    "tourism-labor-shortage": "cleaning-linen-operations",
    "kankei-jinko-and-inns": "why-minpaku-for-akiya",
    "akiya-local-resource": "why-akiya-utilization-now",
    "inn-local-economy": "why-minpaku-for-akiya",
    "akiya-data-9-million": "why-akiya-utilization-now",
    "kominka-stay-value": "kominka-renovation-points",
    "minpaku-partner-choose": "minpaku-management-company",
    # 2026-10-22 人の依頼。事例は増え続けるため、項目をそろえて比べる一覧記事は持たない（事例はアキヤドのトップの「民泊オーナーの事例」に自動で並ぶ）。旧URLは /media.html へ 301
    "minpaku-case-list": "",
}
ARTICLES = [_a for _a in ARTICLES if _a["slug"] not in DELETED_ARTICLES]
# 民泊オーナーへの取材事例（slug が case-owner- で始まる記事）。新しい順に自動で並ぶので、事例を足しても一覧の手直しは要らない
CASE_SLUGS = [_a["slug"] for _a in sorted(ARTICLES, key=lambda x: x["date"], reverse=True) if _a["slug"].startswith("case-owner-")]
from case_mixins import MIXINS  # 取材事例・内部リンクの差し込み（節の末尾へ）
for _a in ARTICLES:
    _mx = MIXINS.get(_a["slug"])
    if _mx:
        _secs = []
        for _sid, _h, _body in _a["sections"]:
            _secs.append((_sid, _h, _body + "\n" + _mx[_sid] if _sid in _mx else _body))
        _a["sections"] = _secs
from article_blurbs import BLURBS  # 一覧カードの「小さな補足」
for _a in ARTICLES:
    # 一覧用の表示名（short の改行を除く）と補足。補足は記事データの blurb > article_blurbs.py > title の「｜」以降
    _a["blurb"] = _a.get("blurb") or BLURBS.get(_a["slug"]) or (_a["title"].split("｜", 1)[1] if "｜" in _a["title"] else "")
ARTICLE_TOPICS = {
    "akiya-inherited-house-to-inn": ["sell", "lend", "money"],
    "akiya-3000man-deduction": ["sell", "money"],
    "akiya-bank-guide": ["house", "sell"],
    "akiya-lease-types": ["lend"],
    "minpaku-management-company": ["lend", "start"],
    "kominka-renovation-points": ["house"],
    "shizuoka-yaizu-akiya-inn": ["house", "trend"],
    "new-build-vs-used-house-inn": ["start", "house", "money"],
    "minpaku-vs-ryokan-law": ["start"],
    "minpaku-start-steps": ["start"],
    "minpaku-fire-safety": ["start"],
    "small-inn-subsidies": ["money", "start"],
    "inn-startup-funding": ["money", "start"],
    "minpaku-investment-yield": ["money"],
    "accommodation-tax": ["money", "trend"],
    "case-rental-house-inn-first-year": ["operate", "money"],
    "airdna-revenue-simulation": ["operate", "money"],
    "inn-kpi-basics": ["operate"],
    "ota-vs-direct-booking": ["operate"],
    "listing-photo-tips": ["operate"],
    "cleaning-linen-operations": ["operate"],
    "guest-review-tips": ["operate"],
    "japan-tourism-market-data": ["trend"],
    "long-stay-travel-demand": ["trend"],
    "inbound-regional-dispersion": ["trend"],
    "inn-local-economy": ["trend"],
    "akiya-regional-revitalization": ["trend"],
    "tourism-labor-shortage": ["trend"],
    "kankei-jinko-and-inns": ["trend"],
}
for _a in ARTICLES:
    _a["topics"] = ARTICLE_TOPICS.get(_a["slug"]) or _a["topics"]
    _a["category"] = _a["topics"][0]
ARTICLE_BY_SLUG = {a["slug"]: a for a in ARTICLES}


ARTICLE_PHOTOS = {
    # 記事ごとに別の写真を使う（同じ写真を2つの記事に使わない）
    "akiya-inherited-house-to-inn": ("old-town-street", "古い町家が並ぶ路地"),
    "japan-tourism-market-data": ("fuji-lake", "湖と富士山の風景"),
    "akiya-regional-revitalization": ("rural-station", "田園と山に囲まれた地方の駅と町並み"),
    "minpaku-vs-ryokan-law": ("temple-bridge", "緑に囲まれた寺院と朱色の橋"),
    "airdna-revenue-simulation": ("koi-pond", "鯉の泳ぐ池"),
    "small-inn-subsidies": ("u-filling-forms", "机で書類に記入する様子"),
    "new-build-vs-used-house-inn": ("thatched-house", "田園に佇む茅葺きの古民家"),
    "shizuoka-yaizu-akiya-inn": ("town-railway", "住宅街を抜ける線路と町並み"),
    "minpaku-start-steps": ("u-lit-tatami", "明かりのともる畳の部屋"),
    "akiya-bank-guide": ("green-hills", "緑の丘が連なる山あいの風景"),
    "inn-kpi-basics": ("pillow", "整えられた寝具と枕"),
    "long-stay-travel-demand": ("scene-stay", "縁側の向こうに山と町並みを望む和室"),
    "minpaku-fire-safety": ("u-fire-extinguisher", "壁に掛けられた消火器"),
    "ota-vs-direct-booking": ("fuji-rapeseed", "菜の花畑と富士山"),
    "kominka-renovation-points": ("irori-room", "囲炉裏のある古民家の座敷"),
    "inn-local-economy": ("scene-walk", "灯りのともる夜の路地"),
    "cleaning-linen-operations": ("u-futon-room", "布団の敷かれた和室"),
    "inbound-regional-dispersion": ("fuji-train", "富士山を背に走る列車"),
    "minpaku-management-company": ("gassho-village", "合掌造りの家と山並み"),
    "akiya-lease-types": ("window-garden", "和室の窓から望む庭"),
    "listing-photo-tips": ("u-camera-tripod", "部屋に三脚を立てて写真を撮る準備"),
    "tourism-labor-shortage": ("terraced-fields", "海を望む棚田と茅葺きの小屋"),
    "inn-startup-funding": ("fuji-lupin", "花畑の向こうに望む富士山"),
    "guest-review-tips": ("u-tea-room", "床の間のある和室"),
    "accommodation-tax": ("oshino-mill", "茅葺きの水車小屋と富士山"),
    "akiya-3000man-deduction": ("cherry-river", "川沿いの桜並木"),
    "kankei-jinko-and-inns": ("shrine-path", "木々に囲まれた参道"),
    "minpaku-investment-yield": ("mountain-dawn", "朝の光に照らされた山並み"),
    "case-rental-house-inn-first-year": ("own-sofa-room", "ソファとテーブルをそろえた宿のリビング"),
}
# 体系的に学ぶシリーズの記事は、記事データに写真（photo）と図解（figure）を持つ
for _a in ARTICLES:
    if "photo" in _a:
        ARTICLE_PHOTOS[_a["slug"]] = _a["photo"]


WEBP_WIDTHS = (800,)


def webp_variants(name):
    """写真の軽量版（WebP・幅800）を images/photos/w/ に作る。元の写真はそのまま残す"""
    from PIL import Image
    out_dir = os.path.join(OUT, "images", "photos", "w")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(OUT, "images", "photos", f"{name}.jpg")
    im = Image.open(src)
    ow = im.size[0]
    dst = os.path.join(out_dir, f"{name}-800.webp")
    if not (os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)):
        rgb = im.convert("RGB")
        tw = min(800, ow)
        rgb.resize((tw, round(im.size[1] * tw / ow)), Image.LANCZOS).save(dst, "WEBP", quality=76, method=6)
    return ow


def webp_full(name):
    """写真の原寸の WebP（幅も高さも元のまま）を images/photos/w/ に作り、その URL を返す。
    画面いっぱいに出す表紙の写真用（幅800の軽量版では粗く見える）。見た目を変えずに JPEG の約半分以下になる
    （人の方針 2026-12-03：画質が変わらないなら軽くしてよい）。元の写真はそのまま残す"""
    from PIL import Image
    src = os.path.join(OUT, "images", "photos", f"{name}.jpg")
    rel = f"images/photos/w/{name}-full.webp"
    dst = os.path.join(OUT, rel)
    if not (os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        Image.open(src).convert("RGB").save(dst, "WEBP", quality=74, method=6)
    return rel


def webp_cover(name, width, box=None, tag=""):
    """表紙（画面いっぱいの写真）用の WebP を images/photos/w/ に作り、(URL, 幅, 高さ) を返す。
    box=(左, 上, 右, 下) は元の写真に対する割合での切り取り（縦長のスマホ画面に、横長の写真の一部を原寸のまま出すとき。
    文字の読める札・ラベルを外すときにも使う）。width より小さい写真は拡大しない（スマホで粗くしない。人の指摘 2026-12-04）。
    元の写真はそのまま残す（再圧縮しない）"""
    from PIL import Image
    src = os.path.join(OUT, "images", "photos", f"{name}.jpg")
    rel = f"images/photos/w/{name}-{tag or width}.webp"
    dst = os.path.join(OUT, rel)
    im = Image.open(src)
    if box:
        W, H = im.size
        im = im.crop((round(box[0] * W), round(box[1] * H), round(box[2] * W), round(box[3] * H)))
    tw = min(width, im.size[0])
    th = round(im.size[1] * tw / im.size[0])
    if not (os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        # 粒子（ノイズ）をごく弱くならしてから書き出す（画面での見た目はほぼ同じで、2〜3割軽くなる。最初の画面の表示を遅くしない）
        from PIL import ImageFilter
        im.convert("RGB").resize((tw, th), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4)).save(dst, "WEBP", quality=66, method=6)
    return rel, tw, th


def cover_picture(pc, sp, alt="", pos="50% 50%", sp_box=None, cls="hero__bg"):
    """表紙の写真1枚（PC は横長、スマホは縦長の写真を出し分ける。どちらも原寸以下で、拡大しない）。最初の画面なので遅延読み込みにしない"""
    pc_url, pw, ph = webp_cover(pc, 1920)
    sp_url = webp_cover(sp, 1080, box=sp_box, tag="sp" if sp_box else "")[0]
    return (f'<picture><source media="(max-width: 899px)" srcset="{sp_url}">'
            f'<img class="{cls}" src="{pc_url}" alt="{e(alt)}" width="{pw}" height="{ph}" style="--pos:{pos}" fetchpriority="high" decoding="async"></picture>')


def photo(name, cls="", alt="", width=1600, height=1000, sizes="100vw", lazy=True, priority=False):
    """写真を表示する。スマホなど小さい表示では軽量版（WebP・幅800）、大きい表示では元の写真を、ブラウザが自動で選ぶ"""
    ow = webp_variants(name)
    attrs = ' loading="lazy"' if lazy else ""
    attrs += ' fetchpriority="high"' if priority else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="images/photos/{name}.jpg" srcset="images/photos/w/{name}-800.webp 800w, images/photos/{name}.jpg {ow}w" '
            f'sizes="{sizes}" alt="{e(alt)}" width="{width}" height="{height}"{attrs} decoding="async">')


def eyecatch_path(a):
    """アイキャッチの URL。画像は30日キャッシュされるので、中身が変わったら版番号も変わるようにする"""
    rel = f"images/eyecatch/{a['slug']}.jpg"
    return f"{rel}?v={asset_version(rel)}"


EYECATCH_WEBP_WIDTHS = (800, 1200)


def eyecatch_srcset(a):
    """アイキャッチの軽い版（WebP・幅800と1200）を images/eyecatch/w/ に作り、srcset を返す。
    記事トップの写真は、JPEG（平均約100KB）より WebP（幅1200で約50KB・幅800で約28KB）のほうが速く出る（人の指摘 2026-11-16）。
    元の JPEG は OGP（SNS で共有したときの画像）にそのまま使う"""
    from PIL import Image
    src = os.path.join(OUT, "images", "eyecatch", f"{a['slug']}.jpg")
    out_dir = os.path.join(OUT, "images", "eyecatch", "w")
    os.makedirs(out_dir, exist_ok=True)
    parts = []
    for w in EYECATCH_WEBP_WIDTHS:
        rel = f"images/eyecatch/w/{a['slug']}-{w}.webp"
        dst = os.path.join(OUT, rel)
        if not (os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)):
            im = Image.open(src).convert("RGB")
            im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS).save(dst, "WEBP", quality=80, method=6)
        parts.append(f"{rel}?v={asset_version(rel)} {w}w")
    return ", ".join(parts)


def has_eyecatch(a):
    """tools/eyecatch.py で作ったアイキャッチ（記事トップ・OGP用）があるか"""
    return os.path.exists(os.path.join(OUT, "images", "eyecatch", a["slug"] + ".jpg"))


def thumb(a, size=""):
    """記事のサムネイル（写真）。カードは軽量版、記事トップは原寸を使う"""
    name, alt = ARTICLE_PHOTOS[a["slug"]]
    if size == "hero":
        if has_eyecatch(a):
            return f"""<figure class="article__photo article__photo--eyecatch"><img src="{eyecatch_path(a)}" srcset="{eyecatch_srcset(a)}" sizes="(max-width: 899px) 100vw, 800px" alt="{e(a["short"].replace(chr(10), ""))}" width="1200" height="630" fetchpriority="high"></figure>"""
        return f"""<figure class="article__photo">{photo(name, alt=alt, width=1600, height=700, sizes="(max-width: 899px) 100vw, 800px", lazy=False, priority=True)}</figure>"""
    return f"""<div class="thumb thumb--photo">
              {photo(name, width=720, height=450, sizes="(max-width: 899px) 90vw, 400px")}
            </div>"""


def card_tags(a):
    """記事カードのタグ：誰向けか（状況）とテーマ。ぱっと見で何の記事か分かるようにする"""
    who = [f'<span class="ctag ctag--who">{e(g["label"])}</span>' for g in guides_of(a["slug"])]
    topics = [f'<span class="ctag">{e(MEDIA_CAT_NAMES[t])}</span>' for t in a["topics"]]
    return f'<span class="ctags">{"".join((who[:1] + topics)[:2])}</span>'


def list_name(a):
    """一覧カードの表示名（短い。1〜2行）。元の title は変えない"""
    # 2行に分けた短い名前は、1行目が名詞（漢字・カタカナ・英数字）で終わるときだけ「｜」でつなぐ（「〜の取り方広さ…」のように
    # 名詞が続けて読めてしまうため）。助詞・動詞など（ひらがな）や句読点で終わるときは、1つの文なのでそのまま続ける
    lines = [l.strip() for l in a["short"].split("\n") if l.strip()]
    out = lines[0] if lines else ""
    for l in lines[1:]:
        out += l if re.search(r"[ぁ-ゖ。、！？」』）]$", out) else "｜" + l
    return out


def list_name_html(a):
    """一覧の表示名を、短い名前の行（short の1行）ごとの折り返さないかたまりにする。狭い列でも、行の途中（＝語の途中）では折れず、
    入る限りは前の行に詰める（「見回|りの金額」「残して直す|か」にしない。design-guide 3章）。かたまりの区切り方は list_name と同じ"""
    segs = []
    for l in (x.strip() for x in a["short"].split("\n") if x.strip()):
        if segs and not re.search(r"[ぁ-ゖ。、！？」』）]$", segs[-1]):
            segs[-1] += "｜"
        segs.append(l)
    return "".join(f'<span class="nobr">{e(x)}</span>' for x in segs)


def article_card(a, extra_class=""):
    return f"""          <a href="media/{a["slug"]}.html" class="media-card reveal{extra_class}" data-category="{a["category"]}" data-date="{a["date"]}">
            {thumb(a)}
            <div class="media-card__body">
              {card_tags(a)}
              <h3 class="media-card__title">{e("".join(l.strip() for l in a["short"].split(chr(10))))}</h3>
              <time class="media-card__date" datetime="{a["date"]}">{fmt_date(a["date"])}</time>
            </div>
          </a>"""


def media_section(articles, eyebrow="Media", title="関連する記事", lead="", more=True, limit=3, keep_order=False):
    if keep_order is False:
        articles = sorted(articles, key=lambda a: a["date"], reverse=True)
    cards = "\n".join(article_card(a) for a in articles)
    more_html = f'\n        <div class="media-more reveal"><a href="media.html" class="btn btn--ghost">記事一覧を見る {ARROW}</a></div>' if more else ""
    lead_html = f'\n          <p class="section-lead">{e(lead)}</p>' if lead else ""
    return f"""    <section class="section">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">{e(eyebrow)}</span>
          <h2 class="section-title">{e(title)}</h2>{lead_html}
        </div>
        <div class="media-grid media-grid--scroll" data-limit="{limit}">
{cards}
        </div>{more_html}
      </div>
    </section>"""


# メディアの骨格：カテゴリ（一覧ページ）と、目的別のガイド（記事を読む順に並べた特集）
MEDIA_CAT_INFO = {
    "sell": ("Sell", "相続した家を手放すときの流れ、売るときの税金の特例、放置したときのリスク。売るかどうか迷っている段階から読める記事をまとめています。"),
    "lend": ("Lease", "家を貸すときの契約の種類、借り上げ、管理会社への委託。家を手放さずに、毎月の収入に変えるための選択肢をまとめています。"),
    "house": ("House", "空き家バンクでの探し方、宿に向く物件と場所の見極め、古い家の改修。建物と場所選びで失敗しないための知識をまとめています。"),
    "start": ("Start", "民泊と旅館業の違い、届出の流れ、消防設備。小さな宿を開業するまでに必要な手続きを、つまずきやすい点とあわせてまとめています。"),
    "money": ("Money", "開業資金の用意の仕方、補助金、税金、利回り。小さな宿や空き家活用を始める前に押さえておきたい、お金の話をまとめています。"),
    "operate": ("Operation", "稼働率と客室単価、予約サイトの使い方、清掃、レビュー。開業したあとに宿の売上と評判を育てる、運営の知識をまとめています。"),
    "trend": ("Trend", "訪日客の動向、長期滞在の広がり、関係人口。観光と地域の変化を公的なデータをもとに読み解き、地方の小さな宿の可能性を考えます。"),
}
# テーマ一覧ページの title。検索結果ではタイトルしか見られないことが多いので、何の話か（民泊・空き家・宿）を前に置く
MEDIA_CAT_TITLE = {
    "sell": "空き家を売る・手放すときの記事一覧｜アキヤド",
    "lend": "空き家を貸す・管理を任せるときの記事一覧｜アキヤド",
    "house": "民泊・宿にする物件選びと改修の記事一覧｜アキヤド",
    "start": "民泊・小さな宿の開業と手続きの記事一覧｜アキヤド",
    "money": "民泊・空き家活用のお金と税金の記事一覧｜アキヤド",
    "operate": "民泊・宿の集客と運営の記事一覧｜アキヤド",
    "trend": "民泊・宿から見る観光と地域の記事一覧｜アキヤド",
}
# 読者の状況（ペルソナ）別のガイド。悩みが生まれる順に「段階」を分け、記事を並べる
MEDIA_GUIDES = [
    # 4つのガイドは「宿を誰が運営するか」で分ける（人の方針 2026-11-01。重なり・漏れのない分け方）。
    # 運営しない持ち主＝手放す（sell）／任せる（use）、自分で運営する人＝はじめる（side）／伸ばす（run）。プラン（買取・借り上げ・開業運営・WEB集客）と1対1
    dict(key="sell", label="空き家を手放したい", title="空き家を手放したい方へ", service="operation", photo="u-mountain-house", photo_alt="山あいの斜面に建つ、瓦屋根の古い家（イメージ）",
         who="相続した実家や使っていない家を、売ることも含めて手放したい方",
         worries=["放っておくとどうなる？", "売るときの税金は？", "売る前に比べる道は？"],
         lead="相続した実家や、使っていない家を手放したい。そう考えたときに知っておきたいことを、悩みが生まれる順に並べました。",
         stages=[
             ("放っておくと、どうなる？", "維持費と税金、空き家をめぐる制度の変化、家族での話し合い。", ["akiya-holding-costs", "akiya-law-kanri-fuzen", "souzoku-touki-gimuka", "akiya-inherited-house-to-inn", "inherited-house-family-talk"]),
             ("売る前に、ほかの道と比べる", "売る・壊す・貸す・宿にする。手取りと、家が残るかを比べて判断します。", ["akiya-utilization-options", "akiya-demolish-or-renovate", "akiya-lease-types", "why-akiya-utilization-now"]),
             ("売るときのお金と相談先", "売却の税金の特例と、空き家バンク、買取の相談。", ["akiya-3000man-deduction", "akiya-bank-guide", "akiyado-what-we-do"]),
         ]),
    dict(key="use", label="空き家を任せたい", title="空き家を任せたい方へ", service="operation", photo="b-chair-sunlit-forest", photo_alt="木漏れ日の入る部屋の椅子と、森の窓",
         who="家は手放さず、自分では運営せずに、貸す・任せる形で活かしたい方",
         worries=["古い家でも宿に向く？", "貸す？借り上げ？何が違う？", "賃貸と宿、収入はどう違う？"],
         lead="思い出のある家は残したい。でも、自分で宿を運営するのは難しい。貸す・任せる形で活かす道を、比べ方から順番に。",
         stages=[
             ("家を残して活かす道を知る", "住まいとして貸しにくい家が、宿として選ばれる理由。", ["why-minpaku-for-akiya", "why-akiya-utilization-now", "akiya-utilization-options", "inherited-house-family-talk"]),
             ("宿に向く家か、確かめる", "立地・建物・法令で、宿に向くかを見るところ。", ["akiya-minpaku-suitability", "shizuoka-yaizu-akiya-inn", "kominka-renovation-points"]),
             ("貸し方と収入を比べる", "普通の賃貸・定期借家・借り上げの違いと、収入の比べ方、相談の流れ。", ["akiya-lease-types", "minpaku-vs-rental-income", "akiyado-what-we-do", "akiyado-consultation-flow"]),
         ]),
    dict(key="side", label="宿をはじめたい", title="宿をはじめたい方へ", service="management", photo="b-kitchen-breakfast", photo_alt="朝の台所で朝食を用意する二人",
         who="持ち家でも借りた家でも、副業でも本業でも、自分で民泊や小さな宿を始めたい方",
         worries=["本当に始めて大丈夫？", "資金はいくら必要？", "許可や準備は何から？"],
         lead="自分で民泊や小さな宿を始めたい。始めるかどうかの判断から、物件とお金、家の整え方、許可と開業、先に始めた人の事例までを順番に。",
         stages=[
             ("始めるかどうかを決める", "民泊の大変なところ、市場の見方、副業で始めるときの注意、年180日の決まり。", ["minpaku-hard-truth", "japan-tourism-market-data", "long-stay-travel-demand", "kaishain-minpaku-fukugyo", "minpaku-180days-rule", "minpaku-investment-yield"]),
             ("物件とお金を準備する", "物件の探し方、収益と赤字にならない線、資金の集め方と補助金。", ["akiya-bank-guide", "minpaku-chintai-start", "akiya-minpaku-suitability", "airdna-revenue-simulation", "minpaku-break-even", "inn-startup-funding", "small-inn-subsidies"]),
             ("家を整える", "改修の進め方、消防設備、備品と設備。", ["kominka-renovation-points", "remote-renovation-tips", "new-build-vs-used-house-inn", "minpaku-fire-safety", "minpaku-bihin-priority", "long-stay-guest-equipment"]),
             ("許可を取り、開業する", "民泊新法か旅館業か、管理の体制、案内の準備、最初の集客。", ["minpaku-start-steps", "minpaku-vs-ryokan-law", "kani-shukusho-kyoka-guide", "minpaku-management-company", "minpaku-house-guide", "minpaku-shukyaku-first-steps"]),
             ("先に始めた人に学ぶ", "空き家や借りた家で宿を始めた人の、費用・収支・つまずき。", ["case-rental-house-inn-first-year", "case-owner-subsidy-akiya", "case-owner-diy-cottage", "case-owner-fishing-port", "case-owner-rental-side-business", "case-owner-licensed-akiya", "case-owner-setouchi-cycling", "case-owner-castle-town-nagaya", "case-owner-satoyama-airdna"]),
         ]),
    # すでに宿を運営している方向け。集客・採用の記事の受け皿（記事データに guides=[("run", 2)] のように書く）
    dict(key="run", label="宿の運営を伸ばしたい", title="宿の運営を伸ばしたい方へ", service="marketing", photo="b-three-talk-sea", photo_alt="海の見える食卓で語り合う人たち",
         who="すでに民泊や小さな宿を運営していて、予約や人手に悩んでいる方",
         worries=["予約がなかなか増えない", "予約サイトの手数料が重い", "清掃や運営の人手が足りない"],
         lead="民泊や小さな宿を運営していて、予約や人手に悩んでいる。数字の見方から、予約の増やし方、人手と運営の整え方までを順番に。",
         stages=[
             ("数字で今を知る", "稼働率・客室単価の読み方、赤字にならない線、宿泊税。", ["inn-kpi-basics", "minpaku-break-even", "accommodation-tax"]),
             ("予約を増やす", "予約サイトと自社予約の使い分け、掲載ページ、レビュー、料金、閑散期。", ["ota-vs-direct-booking", "listing-photo-tips", "guest-review-tips", "case-owner-pricing-mistake", "minpaku-off-season", "minpaku-shukyaku-first-steps"]),
             ("人手と運営を整える", "清掃の仕組み、離れた場所からの運営、近隣との関係、任せる先、ゲストへの案内。", ["cleaning-linen-operations", "minpaku-seisou-kojin-kakunin", "minpaku-remote-operation", "minpaku-neighbor-rules", "minpaku-management-company", "minpaku-house-guide"]),
         ]),
]
# 記事は今後も増える前提。記事データに guides=[("sell", 2)]（ガイドのkey, Stepの番号）と書けば、
# そのガイドの該当Stepの末尾に自動で並ぶ（ここのリストを書き換えなくてよい）
for _a in ARTICLES:
    for _key, _step in _a.get("guides", []):
        _st = next(g for g in MEDIA_GUIDES if g["key"] == _key)["stages"][_step - 1][2]
        if _a["slug"] not in _st:
            _st.append(_a["slug"])
for _g in MEDIA_GUIDES:
    _g["slugs"] = list(dict.fromkeys(x for _, _, xs in _g["stages"] for x in xs))
MEDIA_GUIDE_FOR_CAT = {"sell": "sell", "lend": "use", "house": "side", "start": "side", "money": "side", "operate": "run", "trend": "side"}
# よくある悩みから記事へ（読者の言葉で書く）
MEDIA_QUESTIONS = [
    ("sell", "相続した実家、放置するとどうなる？", "akiya-inherited-house-to-inn"),
    ("sell", "空き家を売ったら、税金はどれくらいかかる？", "akiya-3000man-deduction"),
    ("use", "観光地ではない場所の空き家でも、宿になる？", "shizuoka-yaizu-akiya-inn"),
    ("use", "家を貸すなら、どんな契約がいい？", "akiya-lease-types"),
    ("side", "民泊をはじめるには、何から？", "minpaku-start-steps"),
    ("side", "古い家を宿にするなら、どこを直すべき？", "kominka-renovation-points"),
    ("side", "民泊と旅館業、どちらで始めればいい？", "minpaku-vs-ryokan-law"),
    ("side", "本業があっても、宿の運営はできる？", "minpaku-management-company"),
    ("side", "開業資金は、どう用意する？", "inn-startup-funding"),
    ("side", "実際、初期投資はどれくらいで回収できる？", "case-rental-house-inn-first-year"),
    ("side", "宿の収益は、どれくらい見込める？", "airdna-revenue-simulation"),
]
MEDIA_LEAD = "空き家を手放したい、任せたい。自分で宿をはじめたい、伸ばしたい。その悩みに、宿を運営する私たちが順を追ってお答えします。"


# 記事の途中に置く相談の案内（読者の状況＝ガイドごとに言葉を変える）
CV_MESSAGES = {
    "sell": "売るか、活かすか。物件の状況をうかがい、いちばん負担の少ない方法を無料でご提案します。",
    "use": "その家、宿として活かせるか。現地と周辺の宿を調べ、収支の見込みを無料で試算します。",
    "side": "物件選び、許可、収支の見通し。民泊を始める前の疑問に、アキヤドが無料でお答えします。",
    "run": "予約の伸ばし方、人手の確保。アキヤドの運営会社RIVIA&CO.が、運営中の宿の悩みに無料でお答えします。",
    "": "空き家の売却・活用、民泊の開業について、アキヤドが無料でご相談に乗ります。",
}


# 集客・採用の記事は、相談の案内をコーポレートの支援事業に向ける（ガイドより優先）
CV_SERVICE = {
    "marketing": ("予約サイト、掲載ページ、自社予約。アキヤドの運営会社RIVIA&CO.が、宿の集客の見直しに無料でお答えします。", "service-marketing.html"),
    "recruit": ("清掃や運営の人手、求人の出し方。アキヤドの運営会社RIVIA&CO.が、宿の採用の悩みに無料でお答えします。", "service-recruit.html"),
}
# ガイドごとの「サービスとプランを見る」の行き先（アキヤドのサービスがないガイド）
GUIDE_PLAN_PAGE = {"run": "service-marketing.html"}


def inline_cta_parts(a, g):
    """記事の途中に置く相談の案内の、文言と「サービスとプランを見る」の行き先"""
    if a["services"][0] in CV_SERVICE:
        return CV_SERVICE[a["services"][0]]
    k = g["key"] if g else ""
    href = GUIDE_PLAN_PAGE.get(k) or f'media/{MEDIA_SERVICE_BY_KEY[k or "use"]["slug"]}.html'
    return CV_MESSAGES.get(k, CV_MESSAGES[""]), href


def guide_of(slug):
    return next((g for g in MEDIA_GUIDES if slug in g["slugs"]), None)


def guides_of(slug):
    return [g for g in MEDIA_GUIDES if slug in g["slugs"]]


# アキヤドのマーク（2026-12-05 第3段：RIVIA&CO. のマークと同じ形。森の緑の角丸の四角・白い円・屋根に、明朝の「ア」）。
# アキヤドは RIVIA&CO. のメディア（endorsed brand）なので、会社のマークの「R」を「ア」に替えた兄弟の形にする（docs/brand/design-system.md 1章）。
# それまでのヤドカリと家の絵（2026-10-22）はやめた（社長の指摘 2026-12-05：会社とメディアが別のブランドに見える）
AKIYADO_MARK = ('<svg class="amark" viewBox="0 0 64 64" aria-hidden="true">'
                '<rect width="64" height="64" rx="12" fill="#1a472a"/>'
                '<circle cx="32" cy="32" r="24.9" fill="none" stroke="#fff" stroke-width="2.2"/>'
                '<path d="M21.6 21.6 32 14.84l10.4 6.76" fill="none" stroke="#fff" stroke-width="3.52" stroke-linecap="round" stroke-linejoin="round"/>'
                '<text x="32" y="43.6" text-anchor="middle" font-family="\'Noto Serif JP\',\'Yu Mincho\',\'Hiragino Mincho ProN\',serif" font-size="21" fill="#fff">ア</text></svg>')


def media_logo(cls="mlogo"):
    """アキヤドの名札（lockup）。会社と同じ「マーク＋明朝の字間の名前」に、運営する会社の名前（by RIVIA&CO.）を添える。
    何のメディアか（空き家と民泊のメディア）は、PC のフッター・表紙で添える"""
    return (f'<span class="{cls}">{AKIYADO_MARK}<span class="{cls}__name"><span class="{cls}__ja" translate="no">アキヤド</span>'
            f'<span class="{cls}__by" lang="en">by RIVIA&amp;CO.</span></span><span class="{cls}__sub">空き家と民泊のメディア</span></span>')


def media_header(current=""):
    return f"""  <header class="header header--media">
    <div class="container mheader__inner">
      <a href="media.html" class="mheader__logo">{media_logo()}</a>
      {media_tabs(current)}
      <div class="mheader__right">
      <a href="media/search.html" class="mheader__search" aria-label="記事をさがす"{' aria-current="page"' if current == "search" else ""}><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="m15.5 15.5 5 5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg></a>
      <a href="contact.html?category=document&amp;from=akiyado-header" class="mheader__cta mheader__cta--sub" data-cta="media-header-doc">資料請求</a>
      <a href="contact.html?from=akiyado" class="mheader__cta" data-cta="media-header">無料相談</a>
      <button type="button" class="mmenu-btn" aria-label="メニューを開く" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
      </div>
    </div>
{media_nav(current)}
  </header>"""


def media_footer():
    # 会社のフッターと同じ形（brand_footer）。下の段で「RIVIA&CO. のメディア」であることを、会社のロゴとともに示す
    cols = [("状況から読む", [(f'media/guide-{g["key"]}.html', e(g["title"]), "") for g in MEDIA_GUIDES]),
            ("テーマから探す", [(f"media/category-{k}.html", e(n), "") for k, n in MEDIA_CATEGORIES]),
            ("アキヤドについて", [
                ("media/learn.html", "基礎から学ぶ", ""), ("media/search.html", "記事をさがす", ""), ("media/plans.html", "アキヤドのプラン", ""),
                ("media/company.html", "運営者情報", ""),
                (NOTE_STORY_URL, "代表・片井の体験記（note）", ' target="_blank" rel="noopener" data-cta="note-story-footer"'),
                ("contact.html", "ご相談・お問い合わせ", ""),
                ("/noki", '海外向けの英語メディア <span lang="en">Noki</span>', ' hreflang="en"')])]
    return brand_footer(
        brand=f'<a href="media.html" class="footer__mlogo">{media_logo()}</a>',
        copy="空き家を売る。活かす。民泊をはじめる。",
        cta=f'<a href="contact.html?from=akiyado-footer" class="footer__cta" data-cta="media-footer">無料で相談する {ARROW}</a>',
        cols=cols,
        bottom=('<a href="index.html" class="footer__corp"><img src="images/logo/logo-white.svg" alt="RIVIA&amp;CO." width="325" height="64" loading="lazy">'
                '<span>アキヤドは、合同会社RIVIA&amp;CO.が運営するメディアです</span></a>'),
        mark="Akiyado")


MEDIA_CTA_TEXT = {
    "": ('空き家のこと、<br class="sp-only">まずは気軽にご相談ください。',
         '売るか、活かすか、民泊にするか。まだ決めていない段階でも大丈夫です。<br class="pc-only">宿を運営する私たちが、物件の状況に合わせてお答えします。'),
    "marketing": ('宿の集客や人手のこと、<br class="sp-only">まずは気軽にご相談ください。',
                  '予約が伸びない、手数料が重い、人が足りない。原因がはっきりしない段階でも大丈夫です。<br class="pc-only">宿を運営する私たちが、いまの状況に合わせてお答えします。'),
}


CHECK_URL = "media/minpaku-check.html"


def check_promo(cta):
    """1分診断（media/minpaku-check.html）への案内。相談・資料請求より軽い一歩として、まだ決めていない読み手に置く
    （docs/brand/design-system.md 0章）。主なボタンの朱は相談・資料請求だけに使うので、ここは線のボタン。
    計測は data-cta="check-<置き場所>"（cta_click）。診断の結果から、合うプランの相談へつながる"""
    return f"""        <aside class="mcheck reveal" aria-label="民泊できる？1分診断">
          <div class="mcheck__head"><p class="mcheck__en">Check</p><p class="mcheck__title">{lines_html("空き家で民泊できる？|1分診断")}</p></div>
          <p class="mcheck__lead">6つの質問で、宿として営業できそうかと売上の目安、自分で宿にする・任せる・売るのどれが合いそうかがわかります。名前・連絡先の入力はいりません。</p>
          <a href="{CHECK_URL}" class="mbtn mbtn--sub mcheck__btn" data-cta="check-{cta}">診断する {ARROW}</a>
        </aside>"""


def media_cta_title(category=""):
    """相談の案内の見出し（アキヤドのトップの相談ブロックと、記事の最後の相談の案内で同じ言葉・同じ形にする）。
    中央揃えの見出しの行末の句読点を半分の幅に詰める（スマホでだけ行末になる「、」は .pe--sp。design-guide 3章）"""
    title = MEDIA_CTA_TEXT.get(category, MEDIA_CTA_TEXT[""])[0]
    title = re.sub(r'(.)、<br class="sp-only">', lambda m: pe(m.group(1) + "、", "pe pe--c pe--sp") + '<br class="sp-only">', title)
    return re.sub(r'(.)。$', lambda m: pe(m.group(1) + "。", "pe pe--c"), title)


def media_cta(category="operation"):
    """アキヤドの相談ブロック。気軽さ（無料・全国・営業なし）を先に伝える。
    2026-12-05 第3段：会社のホームページの「写真の1枚」と同じ文法で、宿の夜の焚き火の写真に白い明朝の言葉を重ねる（社長提供の写真・第3弾。人は写らない）"""
    title, lead = media_cta_title(category), MEDIA_CTA_TEXT.get(category, MEDIA_CTA_TEXT[""])[1]
    return f"""    <section class="section mcta">
      {photo("b-ember-night", cls="mcta__bg", alt="", width=1667, height=2500, sizes="100vw")}
      <div class="container">
        <div class="mcta__box reveal">
          <p class="mcta__en">Consultation</p>
          <h2 class="mcta__title">{title}</h2>
          <p class="mcta__lead">{lead}</p>
          <ul class="mcta__points"><li>相談・お見積りは無料</li><li>全国対応・オンライン可</li><li>しつこい営業はしません</li></ul>
          <div class="mcta__btns">
            <a href="contact.html?category={category}&amp;from=akiyado" class="mbtn" data-cta="media-bottom">無料で相談する {ARROW}</a>
            {plan_doc_link("bottom")}
          </div>
          <p class="mcta__plans"><a href="media/plans.html">アキヤドのプランを見る {ARROW}</a></p>
          <p class="mcta__note">運営：合同会社RIVIA&amp;CO.（宿泊施設の運営・空き家再生）</p>
        </div>
      </div>
    </section>"""
