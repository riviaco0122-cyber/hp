# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援の一覧のページ（service-marketing.html・service-recruit.html）。単独では動かない。
#
# 1つの話でページを貫く：お客様（応募者）は、知ってから連絡するまでの道のどこかで離れている。離れている場所が違えば、打つ手も違う。
# だから、場所を見つけてからお金を使う。冒頭 → 道の図（悩み・根拠・効くメニュー） → 順番と、どこから直すかの相談 → 料金 → 始め方の例 → 頼む前の不安 → 自社の宿。
# メニューと料金・始め方の例のデータは web_menu.py。
#
# 数字は、その場面の主張（claim）を支えるものだけを、主張のすぐ下に置く。支える調査がない場面には置かない。
#   proof: (名前, 値, 単位)。値は web_charts.py の確定データから chart_value() で取る（二重に書かない）。棒の長さは、％なら100%、それ以外は最大の値を満杯にする
#   src: 出典。調査の対象と時期は note に書く


def chart_value(key, name, i=0):
    """web_charts.py のグラフから、項目の値を1つ取り出す"""
    return dict(WEB_CHARTS[key][i]["rows"])[name]


def chart_source(key, i=0):
    return WEB_CHARTS[key][i]["source"]


WEB_INDEX = {
    "marketing": dict(
        message="お客様が離れている|場所を見つけて、|そこから直します。",
        lead="ホームページ、地図、検索、広告、SNS。全部をやる必要はありません。どこでお客様を逃しているかを一緒に確かめ、効くところから手を付けます。",
        photo=("u-cycle-shopfront", "自転車が1台止まっている、のれんの掛かった町の店", 1920, 1655, "50% 100%"),
        facts=[("1", "つから", "必要なものだけ|頼めます"), ("1", "か月から", "毎月の契約が|できます"), ("5", "万円から", "ホームページを|つくれます（税別）")],
        road_title="お客様は、|どこで離れていますか",
        road_lead="はじめて知ってから連絡するまでに、お客様は4つの場面を通ります。離れている場面が違えば、打つ手も違います。",
        road_leave="離れていくお客様",
        road=[
            dict(name="知る", act="まだ御社を知らない人の目に、名前や写真が入ります。",
                 worry="紹介と常連だけで、|新しいお客様が増えない。",
                 claim="知らない人と出会える場所は、テレビよりスマートフォンの中にあります。",
                 proof=[("スマートフォンを見る時間", 332, "分"), ("テレビを見る時間", 229, "分")],
                 note="12〜69歳の1日あたり。2026年6月の調査。",
                 src=[("博報堂 メディア環境研究所「メディア定点/ex 2026」", "https://mekanken.com/data/9193/")],
                 menus=["sns-ads", "sns"]),
            dict(name="探す", act="必要になった人が、検索や地図で探します。",
                 worry="検索しても地図でも、|ほかの会社が先に出てくる。",
                 claim="20代から50代の8割以上が、検索を使っています。出てこない会社は、候補に入りにくくなります。",
                 proof=[("検索を使う30代", chart_value("seo", "30代"), "％")],
                 note="20〜50代で、いちばん低い年代の割合。インターネットを使う人のうち。2025年8月末の調査。",
                 src=[chart_source("seo")],
                 menus=["map", "seo", "search-ads"]),
            dict(name="確かめる", act="頼んでよい相手かどうかを、調べて比べます。", first="当社が最初に確かめる場所",
                 worry="見てはもらえるのに、|選ばれない。",
                 claim="ホームページや口コミを見てから店を選ぶ人が、多くいます。",
                 proof=[("店のホームページを見る人", chart_value("website", "店のホームページ"), "％"), ("地図で口コミの内容を読む人", chart_value("map", "口コミの内容"), "％")],
                 note="上は気になる飲食店を調べるとき（2026年1月）、下は地図で店を選ぶとき（2026年5月）。どちらも複数回答で、最も多い答え。",
                 src=[chart_source("website"), chart_source("map")],
                 menus=["website", "map"]),
            dict(name="連絡する", act="電話やフォームで、問い合わせや予約をします。",
                 worry="問い合わせの|前で止まっている。",
                 claim="連絡先が見つけにくい、入力する項目が多い。最後の小さな手間が、連絡を止めていることもあります。",
                 menus=["website", "strategy"]),
        ],
        order_title="順番を間違えると、|費用が無駄になります",
        order_text="広告で人を集めても、開いたホームページで何の会社か分からなければ、お客様は帰ってしまいます。広告費だけがかかります。だから、先に受け皿を整えます。",
        order=[("広告から始めると", ["広告を出す", "ページを|開く", "何の会社か|分からない", "帰る"]),
               ("受け皿から始めると", ["ページを|整える", "広告を出す", "中身を見て|比べられる", "連絡できる"])],
        ask="どこから直すか|分からない方へ",
        own_title="私たちも、宿の集客を|自分たちでしています",
        own_text="静岡県下田市の宿で、運営と集客を担っています。頼む側と同じ立場で、何に費用をかけるかを一緒に考えます。",
        cta="どこで離れているか、一緒に確かめます。",
    ),
    "recruit": dict(
        message="応募が来ない|理由を見つけて、|そこから直します。",
        lead="採用ホームページ、求人原稿、広告、応募者への連絡。全部をやる必要はありません。どこで応募者が離れているかを一緒に確かめ、効くところから手を付けます。",
        photo=("b-three-talk-sea", "窓辺のテーブルを囲んで話す三人", 1536, 1024, "50% 50%"),
        facts=[("1", "つから", "必要なものだけ|頼めます"), ("1", "か月から", "毎月の契約が|できます"), ("10", "万円で", "採用ホームページを|つくれます（税別）")],
        road_title="応募者は、|どこで離れていますか",
        road_lead="求人を知ってから入社するまでに、応募者は4つの場面を通ります。離れている場面が違えば、打つ手も違います。",
        road_leave="離れていく応募者",
        road=[
            dict(name="知る", act="働きたい人の目に、求人が入ります。",
                 worry="求人を出しても、|見られていない。",
                 claim="採りたい人の年代によって、求人を届ける場所は変わります。",
                 proof=[("求人広告で見つけた20代", 29.4, "％"), ("求人広告で見つけた60代以上", 14.1, "％")],
                 note="転職で中小企業に入った人が、仕事を見つけた方法。2023年の調査。",
                 src=[chart_source("recruit-ads")],
                 menus=["jobads"]),
            dict(name="調べる", act="求人票の次に、会社のことを調べます。",
                 worry="求人票だけで、|会社のことが|伝わっていない。",
                 claim="応募する前に、会社のホームページを見て確かめる人が多くいます。",
                 proof=[("会社のホームページや採用サイトを見る人", chart_value("recruit-site", "見る"), "％")],
                 note="アルバイトを探す人のうち。2024年7〜8月の調査。",
                 src=[chart_source("recruit-site", 1)],
                 menus=["site"]),
            dict(name="決める", act="自分に合いそうかを考え、応募するかを決めます。", first="当社が最初に確かめる場所",
                 worry="見られているのに、|応募がない。",
                 claim="ためらう理由の1位は給与です。ただ、職場や仕事が分からないことも、応募を止めています。",
                 proof=[("給与が低い", chart_value("recruit-copy", "給与が低い"), "％"), ("雰囲気が分かりにくい", chart_value("recruit-copy", "雰囲気が分かりにくい"), "％"), ("仕事内容が分かりにくい", chart_value("recruit-copy", "仕事内容が分かりにくい"), "％")],
                 note="応募をためらう理由（複数回答）。2025年に転職した20〜50代の正社員に聞いた調査。",
                 src=[chart_source("recruit-copy")],
                 menus=["copy"]),
            dict(name="面接・入社", act="会社と連絡を取り、面接を受けて入社します。",
                 worry="応募が来ても、|途中でいなくなる。",
                 claim="応募のあとも、会社は比べられています。返事の遅さが、辞退の理由になることもあります。",
                 proof=[("選考の途中で辞退した会社がある人", chart_value("recruit-rpo", "辞退した会社がある", 1), "％")],
                 note="辞退した人の14.4%は、返事がない・遅いことを理由に挙げています。2025年に転職した20〜50代の正社員に聞いた調査。",
                 src=[chart_source("recruit-rpo", 1)],
                 menus=["rpo"]),
        ],
        order_title="広告を増やす前に、|見直す所があります",
        order_text="広告で求人を見る人が増えても、仕事の中身や職場の様子が分からなければ、応募には進みません。広告費だけがかかります。だから、先に求人の中身を整えます。",
        order=[("広告から始めると", ["広告を増やす", "求人を見る", "仕事の中身が|分からない", "応募しない"]),
               ("求人の中身から始めると", ["求人を整える", "広告を出す", "自分に合うか|考えられる", "応募できる"])],
        ask="どこから直すか|分からない方へ",
        own_title="私たちも、地方で|宿を運営しています",
        own_text="静岡県下田市の宿で、運営と集客を担っています。地方で事業をする会社と同じ立場で、採用の進め方を一緒に考えます。",
        cta="どこで離れているか、一緒に確かめます。",
    ),
}

# 頼む前の不安に答える3つ（集客・採用で共通。条件は web_menu.py・web_detail.py に書いた範囲を超えない）
WEB_EASE = [
    ("まず1か月だけ、|頼めます", "毎月の料金がかかるメニューは、1か月から契約できます。続けるかどうかは、様子を見て決めてください。"),
    ("知らないうちに|費用は増えません", "作業の前に見積もりをお出しします。ご了承なしに費用が増えることはありません。"),
    ("やめるときは、|データをお渡しします", "ホームページの管理を解約するときは、ページのデータをお渡しします。公開の維持と更新は、そこで終わります。"),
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
        full = 100 if st["proof"][0][2] == "％" else max(v for _, v, _ in st["proof"])
        bars = "".join(f'<li><span class="wproof__name">{e(n)}</span><span class="wproof__val"><b>{v}</b>{e(u)}</span><span class="wproof__bar" style="--v: {v / full:.3f}"></span></li>' for n, v, u in st["proof"])
        src = "、".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in st["src"])
        proof = f'\n              <ul class="wproof">{bars}</ul>\n              <p class="wproof__src">{e(st["note"])}<span>出典：{src}</span></p>'
    links = "".join(f'<li><a href="#menu-{k}"><b>{e(menus[k]["name"])}</b><span>{e(price_short(menus[k]))}</span></a></li>' for k in st["menus"])
    first = f'<span class="wroad__first">{e(st["first"])}</span>' if "first" in st else ""
    return f"""          <li class="wroad__stage{" wroad__stage--first" if first else ""}" style="--h: {_ROAD_H[i]}px; --w: {32 - i * 7}px">
            <h3 class="wroad__name"><a href="#menu-{st["menus"][0]}">{e(st["name"])}<span class="visually-hidden">場面に効くメニューと料金へ</span></a></h3>
            <p class="wroad__act">{first}{e(st["act"])}</p>
            <p class="wroad__worry">{lines_html("「" + st["worry"].rstrip("。") + "」")}</p>
            <div class="wroad__why">
              <p class="wroad__claim">{e(st["claim"])}</p>{proof}
            </div>
            <div class="wroad__menus"><p class="wroad__sub">効くメニュー</p><ul>{links}</ul></div>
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
        </div>
        <span class="wintro__ph" style="--pos: {pos}">{photo(ph, alt=alt, width=w, height=h, sizes="(max-width: 899px) 100vw, 56vw", lazy=False, priority=True)}</span>
      </div>
      <div class="container"><ul class="wfacts">{facts}</ul></div>
    </section>"""


def web_order(key):
    d, m = WEB_INDEX[key], WEB_MENU[key]["menus"][0]
    ph, alt, w, h = m["photo"]
    rows = "\n".join(f"""          <li class="worder__row{"" if i else " worder__row--ng"}">
            <h3 class="worder__label">{e(t)}</h3>
            <ol class="worder__steps">{"".join(f"<li>{lines_html(x)}</li>" for x in steps)}</ol>
          </li>""" for i, (t, steps) in enumerate(d["order"]))
    return f"""    <section class="section section--dark worder" id="order">
      <div class="container">
        <div class="worder__grid">
          <div class="reveal">
            <h2 class="worder__title">{lines_html(d["order_title"])}</h2>
            <p class="worder__text">{e(d["order_text"])}</p>
          </div>
          <ul class="worder__list reveal">
{rows}
          </ul>
        </div>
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


def stage_track(stages, road):
    """道のどの場面に効くか：上の図を小さくした4つの帯（効く場面だけ濃く塗る）と、場面の名前"""
    segs = "".join(f'<i class="{"is-on" if st["name"] in stages else ""}"></i>' for st in road)
    names = "すべての場面" if len(stages) == len(road) else "・<br>".join(e(x) for x in stages)
    return f'<span class="wmenu__stage"><span class="wtrack" aria-hidden="true">{segs}</span><span>{names}</span></span>'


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
    return f"""    <section class="section" id="menu">
      <div class="container wprices">
        <div class="wprices__head reveal">
          <h2 class="wprices__title">{"メニューと料金"}</h2>
          <p class="wmenu__contract">1つから頼めます。{e(WEB_CONTRACT_NOTE)}</p>
          <p class="wmenu__contract">緑の帯は、上の図のどの場面に効くかを表しています。</p>
          <p class="wmenu__foot">{e(WEB_PRICE_NOTE)}</p>
        </div>
        <div>
          <div class="wmenu__cols" aria-hidden="true"><span>効く場面</span><span>メニュー</span><span>はじめに</span><span>毎月</span></div>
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
    return f"""    <section class="section section--soft" id="sets">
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


def web_ease(key):
    d = WEB_INDEX[key]
    items = "\n".join(f'          <li><h3 class="wease__title">{lines_html(t)}</h3><p>{e(x)}</p></li>' for t, x in WEB_EASE)
    return f"""    <section class="section" id="ease">
      <div class="container">
        <h2 class="wease__copy reveal">{lines_html("小さく始めて、|合わなければ|やめられます")}</h2>
        <ul class="wease reveal">
{items}
        </ul>
      </div>
    </section>

    <section class="section" id="project">
      <div class="container">
        <div class="wown__head reveal">
          <h2 class="wprices__title">{lines_html(d["own_title"])}</h2>
          <p>{e(d["own_text"])}</p>
        </div>
{project_card(compact=True)}
        <p class="wown__note">評価は、宿に泊まった方によるものです。集客・採用の支援の成果を示すものではありません。</p>
      </div>
    </section>"""


def web_index_sections(key, name, flow):
    """一覧のページの、見出しから自社の宿まで。flow はご相談からの流れの節（services.py。相談から下も、ほかのサービスのページと共通）"""
    d = WEB_INDEX[key]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    stages = "\n".join(road_stage(i, st, menus) for i, st in enumerate(d["road"]))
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
        <div class="wroad__ask whero__btn"><p>{lines_html("どの場面か分からないときは、|そのままお聞かせください。")}</p><a href="contact.html?category={key}" class="btn">無料で相談する {ARROW}</a></div>
      </div>
    </section>

{web_order(key)}

{web_prices(key)}

{web_sets(key)}

{flow}

{web_ease(key)}"""
