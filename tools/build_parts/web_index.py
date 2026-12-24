# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援の一覧のページ（service-marketing.html・service-recruit.html）。単独では動かない。
#
# 1つの話でページを貫く：お客様（応募者）は、知ってから連絡するまでの道のどこかで離れている。離れている場所が違えば、打つ手も違う。
# だから、場所を見つけてからお金を使う。冒頭 → 道の図（悩み・根拠・効くメニュー） → 順番と、どこから直すかの相談 → 料金 → 始め方の例 → 頼む前の不安 → 自社の宿。
# メニューと料金・始め方の例のデータは web_menu.py。
#
# 数字は、その場面の主張（claim）を支えるものだけを、主張のすぐ下に置く。支える調査がない場面には置かない。
#   proof: (名前, 値, 単位)。値は web_survey.py の確定データから survey_value() で取る（二重に書かない）。棒の長さは、％なら100%、それ以外は最大の値を満杯にする
#   src: 出典。調査の対象と時期は note に書く


WEB_INDEX = {
    "marketing": dict(
        message="問い合わせが|増えない理由を|見つけて直します。",
        lead="ホームページ、地図、検索、広告、SNS。すべてをやる必要はありません。お客様がどこで離れているかを一緒に確かめ、必要なところから始めます。",
        photo=("u-cycle-shopfront", "自転車が1台止まっている、のれんの掛かった町の店", 1920, 1655, "50% 100%"),
        facts=[("1", "つから", "必要なものだけ|頼めます"), ("1", "か月から", "契約|できます"), ("5", "万円から", "ホームページを|つくれます（税別）")],
        road_title="お客様は、|どこで離れていますか",
        road_lead="はじめて知ってから連絡するまでに、お客様は4つの場面を通ります。離れている場面が違えば、打つ手も違います。",
        road_leave="離れていくお客様",
        road=[
            dict(name="知る", act="まだ御社を知らない人が、名前や写真を目にします。",
                 worry="紹介と常連だけで、|新しいお客様が増えない。",
                 claim="いまは、テレビよりスマートフォンを見る時間のほうが長くなっています。知ってもらうきっかけも、スマートフォンでつくれます。",
                 proof=[("スマートフォンを見る時間", 332, "分"), ("テレビを見る時間", 229, "分")],
                 note="12〜69歳の1日あたり。2026年6月の調査。",
                 src=[("博報堂 メディア環境研究所「メディア定点/ex 2026」", "https://mekanken.com/data/9193/")],
                 menus=["sns-ads", "sns"]),
            dict(name="探す", act="必要になった人が、検索や地図で探します。",
                 worry="検索しても地図でも、|ほかの会社が先に出てくる。",
                 claim="20代から50代の8割以上が、検索を使っています。検索で出てこない会社は、候補に入りにくくなります。",
                 proof=[("検索を使う30代", survey_value("seo", "30代"), "％")],
                 note="20〜50代で、いちばん低い年代の割合。インターネットを使う人のうち。2025年8月末の調査。",
                 src=[survey_source("seo")],
                 menus=["map", "seo", "search-ads"]),
            dict(name="確かめる", act="頼んでよい相手かどうかを、調べて比べます。", first="当社が最初に確かめるところ",
                 worry="見てはもらえるのに、|選ばれない。",
                 claim="ホームページや口コミを見てから店を選ぶ人が多くいます。",
                 proof=[("店のホームページを見る人", survey_value("website", "店のホームページ"), "％"), ("地図で口コミの内容を読む人", survey_value("map", "口コミの内容"), "％")],
                 note="上は気になる飲食店を調べるとき（2026年1月）、下は地図で店を選ぶとき（2026年5月）。どちらも複数回答で、最も多い答え。",
                 src=[survey_source("website"), survey_source("map")],
                 menus=["website", "map"]),
            dict(name="連絡する", act="電話やフォームで、問い合わせや予約をします。",
                 worry="問い合わせの|前で止まっている。",
                 claim="連絡先が見つけにくかったり、入力する項目が多かったりすると、連絡する前にやめてしまう人もいます。",
                 menus=["website", "strategy"]),
        ],
        order_title="広告を出す前に、|整えておく所があります",
        order_text="広告を見てホームページを開いても、何の会社か分からなければ、お客様は離れてしまいます。それでも広告費はかかります。そのため、先にホームページを整えます。",
        order=[("広告から始めると", ["広告を出す", "ページを|開く", "何の会社か|分からない", "帰る"]),
               ("ホームページから始めると", ["ページを|整える", "広告を出す", "中身を見て|比べられる", "連絡できる"])],
        ask="何から始めるか|迷っている方へ",
        own_title="自分たちの集客も、|自分たちでつくっています",
        own_text="つくって終わりではなく、公開したあとも直し続けています。どんなものができるかは、実物で確かめてください。",
        cta="問い合わせが増えない理由を、一緒に確かめます。",
    ),
    "recruit": dict(
        message="応募が来ない|理由を|見つけて直します。",
        lead="採用ホームページ、求人原稿、広告、応募者への連絡。すべてをやる必要はありません。仕事を探す人がどこで離れているかを一緒に確かめ、必要なところから始めます。",
        photo=("b-three-talk-sea", "窓辺のテーブルを囲んで話す三人", 1536, 1024, "30% 50%"),
        facts=[("1", "つから", "必要なものだけ|頼めます"), ("1", "か月から", "契約|できます"), ("10", "万円で", "採用ホームページを|つくれます（税別）")],
        road_title="応募者は、|どこで離れていますか",
        road_lead="求人を知ってから入社するまでに、応募者は4つの場面を通ります。離れている場面が違えば、打つ手も違います。",
        road_leave="離れていく応募者",
        road=[
            dict(name="知る", act="仕事を探している人が、求人を目にします。",
                 worry="求人を出しても、|見られていない。",
                 claim="どこで仕事を見つけるかは、年代によって違います。採りたい人に合わせて、求人を出す場所を選びます。",
                 proof=[("求人広告で見つけた20代", survey_value("recruit-ads", "20代"), "％"), ("求人広告で見つけた60代以上", survey_value("recruit-ads", "60代以上"), "％")],
                 note="転職で中小企業に入った人が、仕事を見つけた方法。2023年の調査。",
                 src=[survey_source("recruit-ads")],
                 menus=["jobads"]),
            dict(name="調べる", act="求人票を見たあとに、会社のことを調べます。",
                 worry="求人票だけで、|会社のことが|伝わっていない。",
                 claim="応募する前に、会社のホームページを見て確かめる人が多くいます。",
                 proof=[("会社のホームページや採用サイトを見る人", survey_value("recruit-site", "見る"), "％")],
                 note="アルバイトを探す人のうち。2024年7〜8月の調査。",
                 src=[survey_source("recruit-site")],
                 menus=["site"]),
            dict(name="決める", act="自分に合いそうかを考え、応募するかを決めます。", first="当社が最初に確かめるところ",
                 worry="見られているのに、|応募がない。",
                 claim="応募をためらう理由でいちばん多いのは、給与の低さです。ただ、職場の雰囲気や仕事の中身が分からないために、ためらう人もいます。",
                 proof=[("給与が低い", survey_value("recruit-copy", "給与が低い"), "％"), ("雰囲気が分かりにくい", survey_value("recruit-copy", "雰囲気が分かりにくい"), "％"), ("仕事内容が分かりにくい", survey_value("recruit-copy", "仕事内容が分かりにくい"), "％")],
                 note="応募をためらう理由（複数回答）。2025年に転職した20〜50代の正社員に聞いた調査。",
                 src=[survey_source("recruit-copy")],
                 menus=["copy"]),
            dict(name="面接・入社", act="会社と連絡を取り、面接を受けて入社します。",
                 worry="応募が来ても、|途中で辞退される。",
                 claim="応募した人は、ほかの会社とも比べています。返事が遅いために、辞退する人もいます。",
                 proof=[("選考の途中で辞退した会社がある人", survey_value("decline", "辞退した会社がある"), "％")],
                 note="辞退した人の14.4%は、返事がない・遅いことを理由に挙げています。2025年に転職した20〜50代の正社員に聞いた調査。",
                 src=[survey_source("decline")],
                 menus=["rpo"]),
        ],
        order_title="広告を増やす前に、|見直す所があります",
        order_text="広告で求人を見る人が増えても、仕事の中身や職場の様子が分からなければ、応募は増えにくいものです。それでも広告費はかかります。そのため、先に求人の中身を整えます。",
        order=[("広告から始めると", ["広告を増やす", "求人を見る", "仕事の中身が|分からない", "応募しない"]),
               ("求人の中身から始めると", ["求人を整える", "広告を出す", "自分に合うか|考えられる", "応募できる"])],
        ask="何から始めるか|迷っている方へ",
        own_title="代表は2人とも、|リクルートで|働いていました",
        own_text="そのあと、人事向けのサービスをつくる会社でも経験を積みました。いまは、InstagramなどのSNSを使った採用広告の配信を、宿泊業以外の会社でも支援しています。",
        cta="応募が来ない理由を、一緒に確かめます。",
    ),
}

# 頼む前の不安に答える3つ（集客・採用で共通。条件は web_menu.py・web_detail.py に書いた範囲を超えない）
WEB_EASE = [
    ("まずは1か月から|頼めます", "毎月の料金がかかるメニューは、1か月から契約できます。続けるかどうかは、様子を見て決めてください。解約は、やめたい日の1週間前までにお知らせください。"),
    ("知らないうちに|費用が増えることは|ありません", "作業の前に見積もりをお出しします。金額が変わるときは、先にご相談します。"),
    ("やめるときは、|データをお渡しします", "ホームページの管理を解約するときは、ページのデータをお渡しします。当社での公開と更新は、そこで終わります。"),
]

# 相談の約束（お問い合わせのページの「ご相談の流れ」と同じ内容）
WEB_ASK_NOTE = "ご相談とお見積りは無料です。2営業日以内にご連絡します。"
WEB_ASK_TEXT = "今の状況をお聞きして、進め方とお見積りをお出しします。ご契約までに費用はかかりません。"

# 自社でつくっているもの（集客）と、代表の2人（採用）。事実は会社概要・experience.md の確認済みの範囲
WEB_WORKS = [
    ("ホームページ制作", "いま見ている、このサイト", "文章もデザインも社内でつくり、社内で直しています。", "index.html", "works/site.webp", "RIVIA&CO.のホームページの最初の画面"),
    ("SEO対策・記事づくり", "アキヤド", "空き家と民泊の記事を、約{n}本公開しています。調べて書き、古くなった情報は直しています。", "media.html", "works/akiyado.webp", "空き家と民泊のメディア「アキヤド」の最初の画面"),
    ("宿の運営・集客", "NODE Shimoda", "静岡県下田市の貸切の宿です。運営と集客を担っています。", "index.html#project", "photos/w/own-shimoda-living-800.webp", "NODE Shimodaの居間"),
]
WEB_PEOPLE = [
    ("founder-ishihara.jpg", "石原 佑真", "リクルートの新規事業開発室で、事業の立ち上げを経験。その後、人事のサービスをつくる会社などで、新規事業と組織の拡大に携わりました。"),
    ("founder-katai.jpg", "片井 進太", "静岡県庁、メーカー、リクルート、人事のサービスをつくる会社を経験。地域の課題とデータの分析に携わってきました。"),
]

# 道の図（PC）：左の画面の端から入る緑の流れが、場面ごとに細くなり、離れる人が朱の流れで下へ落ちる。太さはイメージ（割合ではない）
_ROAD_H = [136, 104, 76, 52, 38]


def road_svg():
    w, top = 300, _ROAD_H
    band = f"M-1,0 H1168 L1200,{top[4] / 2} L1168,{top[4]} H{3 * w + 150}" + "".join(
        f" V{top[i]} H{(i - 1) * w + 150 if i else -1}" for i in range(3, -1, -1)) + " Z"
    leave = ""
    for i in range(4):
        x, a, b = i * w + 149, top[i + 1], top[i]
        t = b - a
        leave += f'<path d="M{x},{a} C{x + 76},{a} {x + 106},{a + 40} {x + 106},{a + 124} H{x + 106 - t} C{x + 106 - t},{a + 64} {x + 58},{b} {x},{b} Z"/>'
    return (f'<svg class="wroad__svg" viewBox="0 0 1200 240" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="wroad-leave" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="var(--c-shu)"/><stop offset="1" stop-color="var(--c-shu)" stop-opacity="0"/></linearGradient></defs><path class="wroad__band" d="{band}"/><g class="wroad__leave">{leave}</g></svg>')


def price_short(m):
    """道の図に添える短い料金（正式な料金は、下の一覧）"""
    if m["price"][0][2] == "%":
        (_, num, unit), (_, low, low_unit) = m["price"]
        return f"{num}{unit}（最低 {low}{low_unit}）"
    return "＋".join(n + u for _, n, u in m["price"])


def road_stage(i, st, menus):
    proof = ""
    if "proof" in st:
        proof = f'\n              {proof_bars(st["proof"])}\n              {proof_src(st["note"], st["src"])}'
    links = "".join(f'<li><a href="#menu-{k}"><b>{e(menus[k]["name"])}</b><span>{e(price_short(menus[k]))}</span></a></li>' for k in st["menus"])
    first = f'<span class="wroad__first">{e(st["first"])}</span>' if "first" in st else ""
    return f"""          <li class="wroad__stage{" wroad__stage--first" if first else ""}" style="--h: {_ROAD_H[i]}px; --w: {32 - i * 7}px">
            <h3 class="wroad__name"><a href="#menu-{st["menus"][0]}">{e(st["name"])}<span class="visually-hidden">場面に合うメニューと料金へ</span></a></h3>
            <p class="wroad__act">{first}{e(st["act"])}</p>
            <p class="wroad__worry">{lines_html("「" + st["worry"].rstrip("。") + "」")}</p>
            <div class="wroad__why">
              <p class="wroad__claim">{e(st["claim"])}</p>{proof}
            </div>
            <div class="wroad__menus"><p class="wroad__sub">合うメニュー</p><ul>{links}</ul></div>
          </li>"""


def web_hero(key, name):
    d = WEB_INDEX[key]
    ph, alt, w, h, pos = d["photo"]
    facts = "".join(f'<li><p class="wfacts__num"><b>{e(n)}</b>{e(u)}</p><p>{lines_html(t)}</p></li>' for n, u, t in d["facts"])
    return f"""    <section class="wintro">
      <div class="container wintro__grid">
        <div class="wintro__text">
          <h1><span class="whero__label reveal">{e(name)}</span>
            <span class="wintro__copy reveal" data-delay="1">{lines_html(d["message"])}</span></h1>
          <p class="wintro__lead reveal" data-delay="1">{e(d["lead"])}</p>
          <div class="whero__btn wintro__btn"><a href="contact.html?category={key}" class="btn">無料で相談する {ARROW}</a><a href="#menu" class="wmore">料金を見る</a></div>
          <p class="wintro__note">{e(WEB_ASK_NOTE)}</p>
        </div>
        <span class="wintro__ph" style="--pos: {pos}">{photo(ph, alt=alt, width=w, height=h, sizes="(max-width: 899px) 100vw, 56vw", lazy=False, priority=True)}</span>
      </div>
      <div class="container"><ul class="wfacts">{facts}</ul></div>
    </section>"""


def order_grid(key, title, text):
    """順番の比べ方：左に言いたいこと、右に2通りの順番。濃い緑の地に置く（戦略・ブランドづくりの詳しいページでも使う）"""
    rows = "\n".join(f"""          <li class="worder__row{"" if i else " worder__row--ng"}">
            <h3 class="worder__label">{e(t)}</h3>
            <ol class="worder__steps">{"".join(f"<li>{lines_html(x)}</li>" for x in steps)}</ol>
          </li>""" for i, (t, steps) in enumerate(WEB_INDEX[key]["order"]))
    return f"""        <div class="worder__grid">
          <div class="reveal">
            <h2 class="worder__title">{lines_html(title)}</h2>
            <p class="worder__text">{e(text)}</p>
          </div>
          <ul class="worder__list reveal">
{rows}
          </ul>
        </div>"""


def web_order(key):
    d, m = WEB_INDEX[key], WEB_MENU[key]["menus"][0]
    ph, alt, w, h = m["photo"]
    return f"""    <section class="section section--dark worder" id="order">
      <div class="container">
{order_grid(key, d["order_title"], d["order_text"])}
        <a href="{m["href"]}" class="wtop reveal">
          <span class="wtop__ph">{photo(ph, alt=alt, width=w, height=h, sizes="(max-width: 899px) 100vw, 480px")}</span>
          <span class="wtop__body">
            <span class="wtop__for">{e(d["ask"].replace("|", ""))}</span>
            <b class="wtop__title">{lines_html(m["title"])}</b>
            <span class="wtop__text">{e(m["text"])}</span>
            <span class="wtop__does">{"".join(f"<span>{e(x)}</span>" for x in m["does"])}</span>
            <span class="wtop__foot"><span class="wtop__name">{e(m["name"])}</span><span class="wfee__price">{"".join(price_num("", *p[1:]) for p in m["price"])}</span><span class="wmenu__go">詳しく見る {ARROW}</span></span>
          </span>
        </a>
      </div>
    </section>"""


def track_html(stages, road):
    """道の図を小さくした4つの帯（効く場面だけ濃く塗る）"""
    return '<span class="wtrack" aria-hidden="true">' + "".join(f'<i class="{"is-on" if st["name"] in stages else ""}"></i>' for st in road) + "</span>"


def stage_track(stages, road):
    """道のどの場面に効くか：小さな帯と、場面の名前"""
    names = "すべての場面" if len(stages) == len(road) else "・<br>".join(e(x) for x in stages)
    return f'<span class="wmenu__stage">{track_html(stages, road)}<span>{names}</span></span>'


def web_menu_row(m, road):
    """1つのメニュー：効く場面・名前・お客様の言葉・やること・料金。どのメニューも同じ並び"""
    def cell(cls, items):
        body = "".join(price_num(*p) for p in items) or '<span class="wmenu__none" aria-hidden="true">—</span>'
        return f'<span class="wmenu__price wmenu__price--{cls}">{body}</span>'
    first = [p for p in m["price"] if p[0] in _PRICE_FIRST]
    monthly = [p for p in m["price"] if p[0] not in _PRICE_FIRST]
    return f"""          <li id="menu-{m["id"]}"><a href="{m["href"]}" class="wmenu__row">
            {stage_track(m["stages"], road)}
            <span class="wmenu__head"><b class="wmenu__name">{e(m["name"])}</b><span class="wmenu__voice">「{e(m["voice"])}」</span><span class="wmenu__scope">{e(m["scope"])}</span></span>
            {cell("first", first)}
            {cell("monthly", monthly)}
            <span class="wmenu__go"><span class="visually-hidden">{e(m["name"])}を</span>詳しく見る {ARROW}</span>
          </a></li>"""


def web_prices(key):
    rows = "\n".join(web_menu_row(m, WEB_INDEX[key]["road"]) for m in WEB_MENU[key]["menus"])
    return f"""    <section class="section section--soft" id="menu">
      <div class="container wprices">
        <div class="wprices__head reveal">
          <h2 class="wprices__title">{"メニューと料金"}</h2>
          <p class="wmenu__contract">1つから頼めます。{e(WEB_CONTRACT_NOTE)}</p>
          <p class="wmenu__contract">緑の帯は、上の図のどの場面に役立つかを表しています。</p>
          <p class="wmenu__foot">{e(WEB_PRICE_NOTE)}</p>
        </div>
        <div>
          <div class="wmenu__cols" aria-hidden="true"><span>役立つ場面</span><span>メニュー</span><span>はじめに</span><span>毎月</span></div>
          <ul class="wmenu">
{rows}
          </ul>
        </div>
      </div>
    </section>"""


def web_sets(key):
    rows = "\n".join(f"""          <li class="wset">
            <div class="wset__head"><p class="wset__for">{e(s["for_"])}</p><h3 class="wset__name">{e(s["name"])}</h3><p class="wset__why">{e(s["why"])}</p></div>
            <dl class="wset__items">{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in s["items"])}</dl>
            <dl class="wset__price">
              <div><dt>はじめに</dt><dd>{money(s["first"])}</dd></div>
              <div><dt>毎月</dt><dd>{money(s["monthly"])}</dd>{f'<dd class="wset__note">{e(s["note"])}</dd>' if s["note"] else ""}</div>
            </dl>
          </li>""" for s in WEB_MENU[key]["sets"])
    return f"""    <section class="section" id="sets">
      <div class="container">
        <div class="wsets__head reveal">
          <h2 class="wprices__title">始め方の例</h2>
          <p>1つから始めて、あとから足すこともできます。金額は税別です。</p>
        </div>
        <ol class="wsets reveal">
{rows}
        </ol>
      </div>
    </section>"""


def web_ease():
    items = "\n".join(f'          <li><h3 class="wease__title">{lines_html(t)}</h3><p>{e(x)}</p></li>' for t, x in WEB_EASE)
    return f"""    <section class="section" id="ease">
      <div class="container">
        <h2 class="wease__copy reveal">{lines_html("小さく始めて、|合わなければ|やめられます")}</h2>
        <ul class="wease reveal">
{items}
        </ul>
      </div>
    </section>"""


def web_own(key):
    """信頼の材料：集客は自社でつくっている実物、採用は代表の2人の経歴と支援の範囲"""
    d = WEB_INDEX[key]
    if key == "marketing":
        items = "\n".join(f"""          <li><a href="{href}" class="wwork">
            <img src="images/{img}" alt="{e(alt)}" width="960" height="527" loading="lazy" decoding="async">
            <span class="wwork__kind">{e(kind)}</span><b class="wwork__name">{e(n)}</b><span class="wwork__text">{e(t.replace("{n}", str(len(ARTICLES) // 10 * 10)))}</span>
          </a></li>""" for kind, n, t, href, img, alt in WEB_WORKS)
        body = f'<ul class="wworks reveal">\n{items}\n        </ul>'
    else:
        items = "\n".join(f"""          <li><img src="images/{img}" alt="{e(n)}の写真" width="600" height="600" loading="lazy" decoding="async">
            <div><p class="wperson__role">代表社員</p><h3 class="wperson__name">{e(n)}</h3><p>{e(t)}</p></div></li>""" for img, n, t in WEB_PEOPLE)
        body = f'<ul class="wpeople reveal">\n{items}\n        </ul>'
    return f"""    <section class="section" id="project">
      <div class="container">
        <div class="wown__head reveal">
          <h2 class="wprices__title">{lines_html(d["own_title"])}</h2>
          <p>{e(d["own_text"])}</p>
        </div>
        {body}
      </div>
    </section>"""



# お客様の支援事例（人の確認 2026-12-24。業界だけを出し、会社名は出さない。中身は docs/brand/experience.md の範囲）
WEB_CASES = {
    "reform": dict(
        who="リフォーム会社", title="毎月数件だった問い合わせが、|10数件に増えました",
        rows=[("依頼の前", "15年ほど前につくったホームページを、少しずつ直しながら使っていました。"),
              ("当社がしたこと", "ホームページをすべてつくり直し、検索から見つけてもらうための計画も一緒に考えました。"),
              ("そのあと", "ホームページを見た方からの直接の問い合わせが、毎月10数件ほど来るようになりました。")]),
    "koumuten": dict(
        who="地方の工務店（住宅リフォーム）", title="月3件だった見積もりの依頼が、|9件に増えました",
        rows=[("依頼の前", "紹介と月30万円の折込チラシでお客様を集めていましたが、チラシへの反応は年々減っていました。Web広告も試したものの、配信する地域が広すぎて、依頼は月3件でした。1件あたり5万円の広告費がかかっていました。"),
              ("当社がしたこと", "検索広告を出す地域を、車で40分以内の市町村に絞りました。施工事例は、地域と悩みごとに整理しました。スマートフォンの画面の下には、電話とLINEで相談できるボタンを置きました。"),
              ("6か月後", "見積もりの依頼が、月平均9件になりました。"),
              ("担当者の声", "「正直、この地域でネットから問い合わせが来るとは半信半疑でした。」「チラシの予算を減らしても安定した集客ができるようになりました。」")]),
    "seitai": dict(
        who="地方の整体院", title="月6件だった初めての予約が、|24件に増えました",
        rows=[("依頼の前", "口コミとチラシの投函で新しいお客様を集めていましたが、近くに競合が増え、反応が減っていました。予約サイトにも載せていたものの、価格の比べ合いになり、初めての予約は月6件ほどでした。"),
              ("当社がしたこと", "車で30分以内に住む35〜65歳の方に絞り、Instagramに広告を出しました。初めての方向けのページをつくり、LINEで空き状況の確認と予約ができるようにしました。"),
              ("3か月後", "初めての予約が、月平均24件になりました。"),
              ("担当者の声", "「SNSは若い人向けだと思っていましたが、実際には40代〜60代の方もInstagramを見て来院してくださり驚きました。」")]),
    "kengakukai": dict(
        who="地方の工務店（注文住宅）", title="月4組だった見学会の予約が、|15組に増えました",
        rows=[("依頼の前", "毎月の完成見学会を、フリーペーパーと新聞の折込チラシ（月25万円）で案内していました。子育て世代にチラシが届きにくくなり、予約は月4組ほどに減っていました。"),
              ("当社がしたこと", "市内と隣の市に住む28〜45歳の方に、InstagramとFacebookで広告を出しました。広告には、家事のしやすさや収納の広さを紹介する15秒の動画を使いました。予約フォームは、入力する項目を減らしました。"),
              ("6か月後", "見学会の予約が、月平均15組になりました。"),
              ("担当者の声", "「チラシの予算を減らしたにもかかわらず、毎月安定して子育て世代のご家族が予約してくださるようになりました。」")]),
    "ryokan": dict(
        who="旅館", title="ゼロだった直接の応募が、|毎月来るようになりました",
        rows=[("依頼の前", "会社のホームページに、採用情報を簡単に載せているだけでした。直接の応募はありませんでした。"),
              ("当社がしたこと", "採用専用のホームページを、会社のホームページとは別につくりました。"),
              ("そのあと", "求人サイトなどを通さない直接の応募が、毎月来るようになりました。"),
              ("応募した方の声", "会社の雰囲気や、どんな人が働いているのかが分かる。選考の準備がしやすく、入社後の食い違いも防げる。こうした声をいただき、応募したあとの意欲も高まりました。")]),
}


# 集客の一覧で題だけを添える例と、詳しく載せたページ
WEB_MORE_CASES = [("koumuten", "service-search-ads.html"), ("seitai", "service-sns-ads.html"), ("kengakukai", "service-sns-ads.html")]


def web_case(ids, dark=False, more=()):
    """ids の例を詳しく載せる。more は（id, 詳しく載せたページ）の並びで、題だけを添えてつなぐ"""
    def grid(n, cid):
        c = WEB_CASES[cid]
        rows = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["rows"])
        return f"""      <div class="container wcase__grid reveal">
        <div>
          <p class="wcase__who">支援した会社の例：{e(c["who"])}</p>
          <h2 class="wcase__title">{lines_html(c["title"])}</h2>
        </div>
        <div>
          <dl class="wcase__rows">{rows}</dl>{note if n == len(ids) - 1 else ""}
        </div>
      </div>"""
    note = '\n          <p class="wcase__note">結果は、業種や地域、時期によって変わります。</p>'
    grids = "\n".join(grid(n, cid) for n, cid in enumerate(ids))
    links = "".join(f'<li><a href="{href}#case"><span class="wcase__who">{e(WEB_CASES[c]["who"])}</span><b>{lines_html(WEB_CASES[c]["title"])}</b><span class="wmore">詳しく見る {ARROW}</span></a></li>' for c, href in more)
    others = f'\n      <div class="container"><ul class="wcase__more reveal">{links}</ul></div>' if more else ""
    return f"""    <section class="section {"section--dark wcase--dark" if dark else "section--soft"} wcase" id="case">
{grids}{others}
    </section>"""


# SNS採用広告の、応募1件あたりの広告費（万円）。当社が支援した配信の数字を、職種ごとに会社単位の真ん中の値（中央値）にしたもの。
# 4社以上ある職種だけ。会社名・1社だけの数字は出さない（人の確認 2026-12-24）。出どころの記録は docs/brand/experience.md
WEB_AD_COST = [
    ("店舗スタッフ（アルバイト）", 1.0), ("事務", 3.1), ("店舗スタッフ", 3.6), ("倉庫・製造", 3.7), ("介護", 4.3),
    ("営業", 4.7), ("看護", 4.9), ("ドライバー", 5.5), ("エンジニア", 6.0), ("施工管理", 7.8),
]


def web_ad_cost():
    full = max(v for _, v in WEB_AD_COST)
    items = "".join(f'<li><span class="wproof__name">{e(n)}</span><span class="wproof__val">約<b>{v}</b>万円</span><span class="wproof__bar" style="--v: {v / full:.3f}"></span></li>' for n, v in WEB_AD_COST)
    return f"""    <section class="section" id="cost">
      <div class="container">
        <div class="wown__head reveal">
          <h2 class="wprices__title">{lines_html("応募1件に、|広告費はいくらかかるか")}</h2>
          <p>当社が支援してきたSNS採用広告の数字を、職種ごとにまとめました。たとえば介護職なら、広告費20万円に対して、応募4件ほどが目安です。</p>
        </div>
        <ul class="wproof wcost reveal">{items}</ul>
        <p class="wproof__src wcost__note">InstagramとFacebookの広告の実績をもとにした目安です。職種ごとに4社以上の数字を集め、真ん中の値を載せています。「アルバイト」と書いていない職種は、中途採用です。広告費だけの金額で、当社の手数料は別にかかります。地域や時期、求人の内容によって変わり、応募の数をお約束するものではありません。</p>
      </div>
    </section>"""


def web_index_sections(key, name, flow):
    """一覧のページの、見出しから自社の宿まで。flow はご相談からの流れの節（services.py。相談から下も、ほかのサービスのページと共通）"""
    d = WEB_INDEX[key]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    stages = "\n".join(road_stage(i, st, menus) for i, st in enumerate(d["road"]))
    cost = "\n\n" + web_ad_cost() if key == "recruit" else ""
    return f"""{web_hero(key, name)}

    <section class="section section--soft wroad" id="road">
      <div class="container">
        <div class="wroad__head reveal">
          <h2 class="section-title">{lines_html(d["road_title"])}</h2>
          <p class="wroad__lead">{e(d["road_lead"])}</p>
        </div>
        <div class="wroad__fig">
          {road_svg()}
          <p class="wroad__key">{e(d["road_leave"])}<small>（太さはイメージ）</small></p>
          <ol class="wroad__list">
{stages}
          </ol>
        </div>
        {ask_row(key, "どの場面か分からなくても、|ご相談いただけます。")}
      </div>
    </section>

{web_order(key)}

{web_case(["ryokan"]) if key == "recruit" else web_case(["reform"], more=WEB_MORE_CASES)}

{web_own(key)}{cost}

{web_prices(key)}

{web_sets(key)}

{flow}

{web_ease()}"""
