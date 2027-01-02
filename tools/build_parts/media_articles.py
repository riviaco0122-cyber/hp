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
    "akiya-rate-and-inn": "akiya-utilization-options",
    "akiya-regional-revitalization": "akiya-utilization-options",
    "inbound-regional-dispersion": "long-stay-travel-demand",
    "tourism-labor-shortage": "cleaning-linen-operations",
    "kankei-jinko-and-inns": "why-minpaku-for-akiya",
    "akiya-local-resource": "akiya-utilization-options",
    "inn-local-economy": "why-minpaku-for-akiya",
    "akiya-data-9-million": "akiya-utilization-options",
    "kominka-stay-value": "kominka-renovation-points",
    "minpaku-partner-choose": "minpaku-management-company",
    # 2026-10-22 人の依頼。事例は増え続けるため、項目をそろえて比べる一覧記事は持たない（事例はアキヤドのトップの「民泊オーナーの事例」に自動で並ぶ）。旧URLは /media.html へ 301
    "minpaku-case-list": "",
    # 2026-12-08 人の方針「ニーズがない記事は削除してよい」。検索需要がなく、中身が近い記事と重なる4本。中身は移し先の記事に移した（docs/seo/intent-audit-2026-12.md E）
    "minpaku-vs-rental-income": "minpaku-investment-yield",
    "long-stay-guest-equipment": "long-stay-travel-demand",
    "why-akiya-utilization-now": "akiya-utilization-options",
    "minpaku-seisou-kojin-kakunin": "cleaning-linen-operations",
    "souzoku-touki-gimuka": "inherited-house-family-talk",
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
    "minpaku-vs-ryokan-law": ("u-two-houses", "細い路地をはさんで並ぶ2軒の日本の家"),
    "airdna-revenue-simulation": ("u-laptop-charts-woman", "ノートパソコンでグラフを見ながら計算する人"),
    "small-inn-subsidies": ("u-filling-forms", "机で書類に記入する様子"),
    "new-build-vs-used-house-inn": ("thatched-house", "田園に佇む茅葺きの古民家"),
    "shizuoka-yaizu-akiya-inn": ("town-railway", "住宅街を抜ける線路と町並み"),
    "minpaku-start-steps": ("u-lit-tatami", "明かりのともる畳の部屋"),
    "akiya-bank-guide": ("u-paddy-houses", "田んぼと山に囲まれた集落の家"),
    "inn-kpi-basics": ("pillow", "整えられた寝具と枕"),
    "long-stay-travel-demand": ("scene-stay", "縁側の向こうに山と町並みを望む和室"),
    "minpaku-fire-safety": ("u-fire-extinguisher", "壁に掛けられた消火器"),
    "ota-vs-direct-booking": ("u-laptop-window-bed", "窓辺のベッドの上で、写真の並ぶサイトを開いたノートパソコン"),
    "kominka-renovation-points": ("irori-room", "囲炉裏のある古民家の座敷"),
    "inn-local-economy": ("scene-walk", "灯りのともる夜の路地"),
    "cleaning-linen-operations": ("u-futon-room", "布団の敷かれた和室"),
    "inbound-regional-dispersion": ("fuji-train", "富士山を背に走る列車"),
    "minpaku-management-company": ("gassho-village", "合掌造りの家と山並み"),
    "akiya-lease-types": ("window-garden", "和室の窓から望む庭"),
    "listing-photo-tips": ("u-camera-tripod", "部屋に三脚を立てて写真を撮る準備"),
    "tourism-labor-shortage": ("terraced-fields", "海を望む棚田と茅葺きの小屋"),
    "inn-startup-funding": ("u-yen-coins", "一万円札の上に置いた硬貨"),
    "guest-review-tips": ("u-tea-room", "床の間のある和室"),
    "accommodation-tax": ("u-ryokan-corridor", "障子から光が入る、畳敷きの廊下"),
    "akiya-3000man-deduction": ("u-house-gate-pine", "門と松のある瓦屋根の日本の家（イメージ）"),
    "kankei-jinko-and-inns": ("shrine-path", "木々に囲まれた参道"),
    "minpaku-investment-yield": ("u-laptop-graph-pointing", "ノートパソコンのグラフをペンで指しながら確かめる手元"),
    "case-rental-house-inn-first-year": ("own-shimoda-living", "下田の宿「NODE Shimoda」のリビング。白い壁と木の床に、ソファとローテーブル"),
    # ここから下は、記事データ（articles_*.py）の photo より優先する（写真だけの差し替えは、この表に書く）
    "akiya-law-kanri-fuzen": ("u-ivy-old-house", "つたに覆われた古い木造の建物（イメージ）"),
    "akiya-holding-costs": ("u-roadside-house", "道路沿いに建つ瓦屋根の2階建ての家（イメージ）"),
    "akiya-demolish-or-renovate": ("u-rubble-red-house", "がれきの残る空き地と、その奥に建つ古い家（イメージ）"),
    "minpaku-mujin-checkin": ("u-door-keypad", "暗証番号を押して開ける金属のキーパッド"),
    "minpaku-haigyo-todoke": ("u-emptied-tatami", "家具のない、がらんとした畳の部屋"),
    "minpaku-guest-question-report": ("u-backpacker-fuji", "富士山に向かって歩く、リュックを背負った旅行者の後ろ姿"),
    "minpaku-homepage-ai": ("u-wireframe-laptop", "ホームページの下書きを映したノートパソコン"),
    "minpaku-pms": ("u-desk-calendar", "机の上に立てた1か月の予定表"),
    "akiya-utilization-options": ("u-farmhouse-forest", "杉林を背に建つ古い農家（イメージ）"),
    "akiyado-what-we-do": ("u-open-entrance", "庭木の向こうに、戸を開けた木造の家の玄関"),
    "case-owner-fishing-port": ("u-fishing-port-town", "漁船が並ぶ港と家並み（イメージ）"),
}
# 体系的に学ぶシリーズなどの記事は、記事データに写真（photo）と図解（figure）を持つ。上の表に書いた記事は、表の写真を使う
for _a in ARTICLES:
    if "photo" in _a:
        ARTICLE_PHOTOS.setdefault(_a["slug"], _a["photo"])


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


def webp_cover(name, width, box=None, tag="", fine=False):
    """表紙（画面いっぱいの写真）用の WebP を images/photos/w/ に作り、(URL, 幅, 高さ) を返す。
    box=(左, 上, 右, 下) は元の写真に対する割合での切り取り（縦長のスマホ画面に、横長の写真の一部を原寸のまま出すとき。
    文字の読める札・ラベルを外すときにも使う）。width より小さい写真は拡大しない（スマホで粗くしない。人の指摘 2026-12-04）。
    fine=True：写真が主役の最初の画面用。ならさずに高い品質で書き出す（人の指摘 2026-12-25「画質が超粗い」）。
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
        rgb = im.convert("RGB").resize((tw, th), Image.LANCZOS)
        if not fine:
            rgb = rgb.filter(ImageFilter.GaussianBlur(0.4))
        rgb.save(dst, "WEBP", quality=80 if fine else 66, method=6)
    return rel, tw, th


def sp_cover_srcset(sp, box=None):
    """スマホの表紙の写真の srcset（幅720と1080）。画面の細かさ（2倍・3倍）に合わせて、ブラウザが軽い方を選ぶ（スマホで画像が重くならないように）"""
    urls = {}
    for w in (720, 1080):
        url, tw, _ = webp_cover(sp, w, box=box, tag=(f"sp-{w}" if w != 1080 else "sp") if box else "")
        urls.setdefault(tw, url)  # 元の写真が720より狭いときは1つだけ
    return ", ".join(f"{u} {w}w" for w, u in sorted(urls.items()))


def cover_picture(pc, sp, alt="", pos="50% 50%", sp_box=None, cls="hero__bg", pc_zoom=""):
    """表紙の写真1枚（PC は横長、スマホは縦長の写真を出し分ける。どちらも原寸以下で、拡大しない）。最初の画面なので遅延読み込みにしない。
    pc_zoom="1.3 0% 62%"：PC で写真を少し寄せて、主役を文字のない側へずらす（倍率と寄せる基点。写真の主役を文字と重ねない。docs/design-guide.md 3章）"""
    pc_url, pw, ph = webp_cover(pc, 1920)
    sp_set = sp_cover_srcset(sp, sp_box)
    zoom = f";--zoom:{pc_zoom.split(' ', 1)[0]};--zoom-at:{pc_zoom.split(' ', 1)[1]}" if pc_zoom else ""
    return (f'<picture><source media="(max-width: 899px)" srcset="{sp_set}" sizes="100vw">'
            f'<img class="{cls}" src="{pc_url}" alt="{e(alt)}" width="{pw}" height="{ph}" style="--pos:{pos}{zoom}" fetchpriority="high" decoding="async"></picture>')


def photo(name, cls="", alt="", width=1600, height=1000, sizes="100vw", lazy=True, priority=False, big_webp=False):
    """写真を表示する。スマホなど小さい表示では軽量版（WebP・幅800）、大きい表示では元の写真を、ブラウザが自動で選ぶ"""
    ow = webp_variants(name)
    attrs = ' loading="lazy"' if lazy else ""
    attrs += ' fetchpriority="high"' if priority else ""
    c = f' class="{cls}"' if cls else ""
    big = f"images/photos/{name}.jpg {ow}w"
    if big_webp:  # 最初の画面の大きい写真：細かい画面のスマホでも、重い元の写真を読ませない
        big = ", ".join(f"{u} {w}w" for u, w, _ in (webp_cover(name, 1200), webp_cover(name, ow)))
    return (f'<img{c} src="images/photos/{name}.jpg" srcset="images/photos/w/{name}-800.webp 800w, {big}" '
            f'sizes="{sizes}" alt="{e(alt)}" width="{width}" height="{height}"{attrs} decoding="async">')


def eyecatch_path(a):
    """アイキャッチの URL。画像は30日キャッシュされるので、中身が変わったら版番号も変わるようにする"""
    rel = f"images/eyecatch/{a['slug']}.jpg"
    return f"{rel}?v={asset_version(rel)}"


def has_eyecatch(a):
    """tools/eyecatch.py で作ったアイキャッチ（記事トップ・OGP用）があるか"""
    return os.path.exists(os.path.join(OUT, "images", "eyecatch", a["slug"] + ".jpg"))


def thumb(a, size=""):
    """記事のサムネイル（写真）。カードは軽量版、記事トップは原寸を使う"""
    name, alt = ARTICLE_PHOTOS[a["slug"]]
    if size == "hero":
        # 記事の表紙は写真だけを出す。文字入りのアイキャッチは OGP と一覧にだけ使う（見出しのすぐ下に同じ言葉を2度出さない。デザイン部の講評 2026-12-06）
        img = photo(name, alt=alt, width=1600, height=700, sizes="(max-width: 899px) 100vw, 800px", lazy=False, priority=True)
    else:
        img = photo(name, width=720, height=450, sizes="(max-width: 899px) 40vw, 400px")
    if a.get("photo_pos"):  # 横長に切り取っても写真の主役が切れない位置（例 "50% 35%"。縦長の写真で、主役が真ん中にないとき。media_hero の photo_pos と同じ）
        img = img.replace("<img ", f'<img style="object-position:{a["photo_pos"]}" ', 1)
    if size == "hero":
        return f"""<figure class="article__photo">{img}</figure>"""
    return f"""<div class="thumb thumb--photo">
              {img}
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


def card_name(a):
    """カード・一覧の題名。短い名前の行（short の1行）ごとのかたまりにして、入りきらないときは行の途中（＝語の途中）でなく、かたまりの間で折る。
    1行に続くときは、名詞や「？」で終わる行の後ろだけ、半角の空きを入れて読み違えを防ぐ（「AI活用任せること」にしない）"""
    out = ""
    for l in (x.strip() for x in a["short"].split("\n") if x.strip()):
        out += (" " if re.search(r"[^ぁ-ゖ。、]</span>$", out) else "") + f'<span class="media-card__ln">{e(l)}</span>'
    return out


def article_card(a):
    """記事のカード。全ページで同じ1種類：写真 → 誰向けか（朱）・テーマ（灰）→ 題名（明朝）→ 日付。スマホの .media-grid では、写真を左に置いた行になる"""
    return f"""          <a href="media/{a["slug"]}.html" class="media-card" data-category="{a["category"]}" data-date="{a["date"]}">
            {thumb(a)}
            <div class="media-card__body">
              {card_tags(a)}
              <h3 class="media-card__title">{card_name(a)}</h3>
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
    "sell": "相続した家を手放すときの流れ、売るときの税金の特例、放置したときのリスク。売るかどうか迷っている段階から読める記事をまとめています。",
    "lend": "家を貸すときの契約の種類、借り上げ、管理会社への委託。家を手放さずに、毎月の収入に変えるための選択肢をまとめています。",
    "house": "空き家バンクでの探し方、宿に向く物件と場所の見極め、古い家の改修。建物と場所選びで失敗しないための知識をまとめています。",
    "start": "民泊と旅館業の違い、届出の流れ、消防設備。小さな宿を開業するまでに必要な手続きを、つまずきやすい点とあわせてまとめています。",
    "money": "開業資金の用意の仕方、補助金、税金、利回り。小さな宿や空き家活用を始める前に押さえておきたい、お金の話をまとめています。",
    "operate": "稼働率と客室単価、予約サイトの使い方、清掃、レビュー。開業したあとに宿の売上と評判を育てる、運営の知識をまとめています。",
    "trend": "訪日客の動向、長期滞在の広がり、関係人口。観光と地域の変化を公的なデータをもとに読み解き、地方の小さな宿の可能性を考えます。",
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
    dict(key="sell", label="空き家を手放したい", title="空き家を手放したい方へ", service="operation", photo="u-mountain-house", photo_pos="50% 64%", photo_alt="山あいの斜面に建つ、瓦屋根の古い家（イメージ）",
         who="相続した実家や使っていない家を、売ることも含めて手放したい方",
         worries=["放っておくとどうなる？", "売るときの税金は？", "売る前に比べる道は？"],
         lead="相続した実家や、使っていない家を手放したい。そう考えたときに知っておきたいことを、悩みが生まれる順に並べました。",
         stages=[
             ("放っておくと、どうなる？", "維持費と税金、空き家をめぐる制度の変化、家族での話し合い。", ["akiya-holding-costs", "akiya-law-kanri-fuzen", "akiya-inherited-house-to-inn", "inherited-house-family-talk"]),
             ("売る前に、ほかの道と比べる", "売る・壊す・貸す・宿にする。手取りと、家が残るかを比べて判断します。", ["akiya-utilization-options", "akiya-demolish-or-renovate", "akiya-lease-types"]),
             ("売るときのお金と相談先", "売却の税金の特例と、空き家バンク、買取の相談。", ["akiya-3000man-deduction", "akiya-bank-guide", "akiyado-what-we-do"]),
         ]),
    dict(key="use", label="空き家を任せたい", title="空き家を任せたい方へ", service="operation", photo="b-chair-sunlit-forest", photo_alt="木漏れ日の入る部屋の椅子と、森の窓",
         who="家は手放さず、自分では運営せずに、貸す・任せる形で活かしたい方",
         worries=["古い家でも宿に向く？", "貸す？借り上げ？何が違う？", "賃貸と宿、収入はどう違う？"],
         lead="思い出のある家は残したい。でも、自分で宿を運営するのは難しい。貸す・任せる形で活かす道を、比べ方から順番に。",
         stages=[
             ("家を残して活かす道を知る", "住まいとして貸しにくい家が、宿として選ばれる理由。", ["why-minpaku-for-akiya", "akiya-utilization-options", "inherited-house-family-talk"]),
             ("宿に向く家か、確かめる", "立地・建物・法令で、宿に向くかを見るところ。", ["akiya-minpaku-suitability", "shizuoka-yaizu-akiya-inn", "kominka-renovation-points"]),
             ("貸し方と収入を比べる", "普通の賃貸・定期借家・借り上げの違いと、収入の比べ方、相談の流れ。", ["akiya-lease-types", "minpaku-investment-yield", "akiyado-what-we-do", "akiyado-consultation-flow"]),
         ]),
    dict(key="side", label="宿をはじめたい", title="宿をはじめたい方へ", service="management", photo="b-kitchen-breakfast", photo_alt="朝の台所で朝食を用意する二人",
         who="持ち家でも借りた家でも、副業でも本業でも、自分で民泊や小さな宿を始めたい方",
         worries=["本当に始めて大丈夫？", "資金はいくら必要？", "許可や準備は何から？"],
         lead="自分で民泊や小さな宿を始めたい。始めるかどうかの判断から、物件とお金、家の整え方、許可と開業、先に始めた人の事例までを順番に。",
         stages=[
             ("始めるかどうかを決める", "民泊の大変なところ、市場の見方、副業で始めるときの注意、年180日の決まり。", ["minpaku-hard-truth", "japan-tourism-market-data", "long-stay-travel-demand", "kaishain-minpaku-fukugyo", "minpaku-180days-rule", "minpaku-investment-yield"]),
             ("物件とお金を準備する", "物件の探し方、収益と赤字にならない線、資金の集め方と補助金。", ["akiya-bank-guide", "minpaku-chintai-start", "akiya-minpaku-suitability", "airdna-revenue-simulation", "minpaku-break-even", "inn-startup-funding", "small-inn-subsidies"]),
             ("家を整える", "改修の進め方、消防設備、備品と設備。", ["kominka-renovation-points", "remote-renovation-tips", "new-build-vs-used-house-inn", "minpaku-fire-safety", "minpaku-bihin-priority"]),
             ("許可を取り、開業する", "民泊新法か旅館業か、管理の体制、案内の準備、最初の集客。", ["minpaku-start-steps", "minpaku-vs-ryokan-law", "kani-shukusho-kyoka-guide", "minpaku-hoken", "minpaku-management-company", "minpaku-house-guide", "minpaku-shukyaku-first-steps"]),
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
             ("人手と運営を整える", "清掃の仕組み、離れた場所からの運営、近隣との関係、任せる先、ゲストへの案内。", ["cleaning-linen-operations", "minpaku-remote-operation", "minpaku-neighbor-rules", "minpaku-management-company", "minpaku-house-guide"]),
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
    "sell": "売るか、活かすか。物件の状況を伺い、一番負担の少ない方法を無料でご提案します。",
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
# よく読まれる記事の相談の案内。記事を読んだ人が次に迷うことに合わせる（ガイド・事業ごとの言葉より優先。2027-01-02）
CV_BY_ARTICLE = {
    "minpaku-setsuzei": "節税になるかの前に、その物件で利益が出るか。買う前、始める前の収支を、アキヤドが無料で試算します。",
    "minpaku-ai-katsuyou": "宿の仕事のうち、どこから手間を減らせるか。自分たちも宿を運営するアキヤドが、無料で一緒に考えます。",
    "minpaku-homepage-ai": "宿のホームページで、誰に何を伝えるか。作る前でも、作り直すときでも、アキヤドの運営会社RIVIA&CO.が無料でご相談に乗ります。",
    "minpaku-seisou-daikou-souba": "清掃の回数を減らせるか、任せる人が見つかるか。いまの予約の入り方を伺い、無料で一緒に考えます。",
    "minpaku-pms": "予約サイトを増やしたい、管理の手間を減らしたい。いまの運営のやり方を伺い、無料で一緒に考えます。",
    "minpaku-keiei-senryaku": "その町で、誰に泊まってもらうか。物件の周辺の宿を調べ、収支の見込みを無料で試算します。",
    "minpaku-hoken": "保険のほかに、許可や届出、収支の見通しは大丈夫か。始める前の確認を、アキヤドが無料でお手伝いします。",
    "kominka-renovation-points": "どこまで直せば宿にできて、いくら残るか。物件と周辺の宿を調べ、収支の見込みを無料で試算します。",
}
# すでに宿を運営している人が読む記事。軽い一歩を「空き家で民泊できる？」でなく「宿の伸びしろ診断」にする
YADO_CHECK_ARTICLES = {"minpaku-ai-katsuyou", "minpaku-seisou-daikou-souba", "minpaku-pms"}
# ガイドごとの「サービスとプランを見る」の行き先（アキヤドのサービスがないガイド）
GUIDE_PLAN_PAGE = {"run": "service-marketing.html"}


def inline_cta_parts(a, g):
    """記事の途中に置く相談の案内の、文言と「サービスとプランを見る」の行き先"""
    own = CV_BY_ARTICLE.get(a["slug"])
    if a["services"][0] in CV_SERVICE:
        text, href = CV_SERVICE[a["services"][0]]
        return own or text, href
    k = g["key"] if g else ""
    href = GUIDE_PLAN_PAGE.get(k) or f'media/{MEDIA_SERVICE_BY_KEY[k or "use"]["slug"]}.html'
    # 記事の話題がガイドの言葉と合わないときは、記事データの cv_text で言い換える
    return own or a.get("cv_text") or CV_MESSAGES.get(k, CV_MESSAGES[""]), href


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
      <a href="contact.html?category=document&amp;from=akiyado-header" class="mheader__cta mheader__cta--sub" data-cta="media-header-doc">資料請求</a>
      <a href="contact.html?from=akiyado" class="mheader__cta" data-cta="media-header">無料相談</a>
      <button type="button" class="mmenu-btn" aria-label="メニューを開く" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
      </div>
    </div>
{media_nav(current)}
  </header>"""


def media_footer():
    # 会社のフッターと同じ形（brand_footer）。列はヘッダー・メニューと同じ用事（media_menu）に、テーマを足したもの
    menu = {label: [(h, e(n), "") for h, n, _ in links] for label, links in media_menu()}
    cols = [("状況から選ぶ", menu["状況から選ぶ"]),
            ("テーマから選ぶ", [(f"media/category-{k}.html", e(n), "") for k, n in MEDIA_CATEGORIES]),
            ("記事と診断", menu["調べる"] + menu["確かめる"]),
            ("プランと運営会社", menu["頼む"] + [
                ("contact.html", "ご相談・お問い合わせ", ""),
                (NOTE_STORY_URL, "代表の体験記（note）", ' target="_blank" rel="noopener" data-cta="note-story-footer"')])]
    return brand_footer(
        brand=f'<a href="media.html" class="footer__mlogo">{media_logo()}</a>',
        copy="空き家を売る。活かす。民泊をはじめる。",
        cta=f'<a href="contact.html?from=akiyado-footer" class="footer__cta" data-cta="media-footer">無料で相談する {ARROW}</a>',
        cols=cols,
        bottom=('<a href="index.html" class="footer__corp"><img src="images/logo/logo-white.svg" alt="RIVIA&amp;CO." width="325" height="64" loading="lazy">'
                '<span>アキヤドは、合同会社RIVIA&amp;CO.が運営するメディアです</span></a>'))


MEDIA_CTA_TEXT = {
    "": ('空き家のこと、<br class="sp-only">まずは気軽にご相談ください。',
         '売るか、活かすか、民泊にするか。<br>決める前の段階から、お答えします。'),
    "marketing": ('宿の集客や人手のこと、<br class="sp-only">まずは気軽にご相談ください。',
                  '予約・手数料・人手のこと。<br>原因がわからない段階から、お答えします。'),
}


CHECK_URL = "media/minpaku-check.html"
# 相談の安心材料（相談の節と記事の最後の案内で共通）。1行に収まる短い言葉にして、点で並べる（線で区切らない。人の指摘 2026-12-13）
MCTA_POINTS = '<ul class="mcta__points"><li>相談無料</li><li>全国対応</li><li>営業はしません</li></ul>'


# 診断への案内 check_promo() は media_tools.py（3つの診断で共通）


def media_cta_title(category=""):
    """相談の案内の見出し（アキヤドのトップの相談ブロックと、記事の最後の相談の案内で同じ言葉・同じ形にする）。
    中央揃えの見出しの行末の句読点を半分の幅に詰める（スマホでだけ行末になる「、」は .pe--sp。design-guide 3章）"""
    title = MEDIA_CTA_TEXT.get(category, MEDIA_CTA_TEXT[""])[0]
    title = re.sub(r'(.)、<br class="sp-only">', lambda m: pe(m.group(1) + "、", "pe pe--c pe--sp") + '<br class="sp-only">', title)
    return re.sub(r'(.)。$', lambda m: pe(m.group(1) + "。", "pe pe--c"), title)


def media_cta(category="operation", plans=False):
    """アキヤドの相談の節（トップと、記事以外のページの最後）。左に言葉とボタン、右に「ご相談のあとの流れ」（PLAN_FLOW の手順の名前だけ）。
    宿の集客・採用の相談（MEDIA_CTA_TEXT にある分野）は手順が違うので、流れを出さない。
    plans はトップだけの形：説明の文を省き、流れの面の奥に立つ人たちのイラストと、プランの条件と流れの記事へのリンクを足す（3つのプランへは「状況から選ぶ」から行ける）"""
    title, lead = media_cta_title(category), MEDIA_CTA_TEXT.get(category, MEDIA_CTA_TEXT[""])[1]
    pic = '<img class="mcta__ill" src="images/illust/top-people.webp" alt="" width="1240" height="647" loading="lazy" decoding="async">' if plans else ""
    flow = "" if category in MEDIA_CTA_TEXT else f"""
        <div class="mcta__flow">{pic}<p class="mcta__label">ご相談のあとの流れ</p>
          <ol>{"".join(f"<li>{e(n)}</li>" for n, _ in PLAN_FLOW)}</ol></div>"""
    lead_p = "" if plans else f"""
          <p class="mcta__lead">{lead}</p>"""
    plan_row = f"""
          <div class="mcta__plans">{msec_more("media/plans.html", "プランの条件を見る")}{msec_more("media/akiyado-consultation-flow.html", "相談から開業までの流れ")}</div>""" if plans else ""
    return f"""    <section class="mcta" aria-label="ご相談">
      <div class="container mcta__grid{"" if flow else " mcta__grid--solo"}">
        <div class="mcta__box">
          <h2 class="mcta__title">{title}</h2>{lead_p}
          {MCTA_POINTS}
          <div class="mcta__btns">
            <a href="contact.html?category={category}&amp;from=akiyado" class="mbtn" data-cta="media-bottom">無料で相談する {ARROW}</a>
            {plan_doc_link("bottom")}
          </div>{plan_row}
        </div>{flow}
      </div>
    </section>"""
