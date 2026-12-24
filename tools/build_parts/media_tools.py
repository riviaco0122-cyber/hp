# -*- coding: utf-8 -*-
# build.py の一部：アキヤドの診断の2つ目・3つ目（2026-12-06 社長の判断「進めて」）。
#   - 宿の伸びしろ診断（media/yado-check.html）：運営中の方向け。仕様 docs/tools/yado-check.md。動きは js/yado-check.js
#   - 物件の宿向き診断（media/property-check.html）：不動産会社様向け。仕様 docs/tools/property-check.md。動きは js/property-check.js
# 質問の枠・数字の欄・見た目は、民泊できる？1分診断と共通（media_check.py の tool_*、js/tool-core.js、css/check.css）。
# 文言と数字はここ（Python）に置き、判定の計算は JS が行う。目安の数字は、出典のある統計（tools/data/）と、
# docs/brand/experience.md の「人が確認済み」の節の数字だけを使う。足りない数字は出さず、問いかけと考え方で示す。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。

YADO_SLUG = "yado-check"
PROP_SLUG = "property-check"
TOOL_URL = {"minpaku": CHECK_URL, "yado": f"media/{YADO_SLUG}.html", "property": f"media/{PROP_SLUG}.html"}

# ---------------------------------------------------------------- 宿の伸びしろ診断（運営中の方向け）
YADO_QUESTIONS = [
    [("place", "宿のある都道府県は？", "place", "select")],
    [("law", "宿の営業の形は？", "",
      [("ryokan", "旅館業の許可｜簡易宿所など。1年中営業できる"), ("minpaku", "民泊新法の届出｜営業は年180日まで"),
       ("other", "わからない・そのほか｜特区民泊など")])],
    [("occ", "直近1年の稼働率", "occ", ("num", "%", 0, 100, "0.1", "例：45")),
     ("adr", "1泊の平均の料金", "adr", ("num", "円", 1000, 1000000, "1", "例：18000")),
     ("rooms", "貸している部屋の数", "yrooms", ("num", "室", 1, 200, "1", "例：1"))],
    [("channel", "予約は、どこから入っていますか？", "",
      [("one90", "ほぼ1つの予約サイトから｜予約の9割以上"), ("one60", "1つの予約サイトが中心｜予約の6〜9割"),
       ("mix", "いくつかの予約サイトに分かれている"), ("direct", "自社のサイト・直接の予約が多い"), ("unknown", "わからない")])],
    [("review", "レビューの評価は、近くの宿と比べて？", "",
      [("high", "高い"), ("same", "同じくらい"), ("low", "低い"), ("few", "まだ数が少ない"), ("unknown", "わからない")])],
    [("pricing", "料金の決め方は？", "",
      [("fixed", "1年中ほぼ同じ"), ("season", "季節で変えている"), ("daily", "曜日やイベントで、日ごとに変えている")]),
     ("work", "清掃・ゲスト対応は？", "",
      [("self", "ほぼ自分でしている"), ("part", "一部を任せている"), ("out", "ほぼ任せている")])],
    [("goal", "一番伸ばしたいことは？", "",
      [("book", "予約を増やしたい"), ("price", "1泊の単価を上げたい"), ("effort", "運営の手間を減らしたい"), ("staff", "清掃などの人手を確保したい")])],
]
YADO_TITLES = {3: "今の数字を|教えてください", 6: "料金と、|運営の手間は？"}
YADO_HELP = {
    "place": "同じ県の宿の埋まり方（観光庁の統計）と比べます。",
    "yrooms": "一棟貸しなら1です。伸びしろを金額にするときに使います。",
    "occ": "1年（365日）のうち、泊まりが入った日の割合です。予約サイトの管理画面で確かめられます。",
    "adr": '1室（一棟貸しなら1棟）・1泊あたりの、清掃料を除いた平均です。見方は<a href="media/inn-kpi-basics.html" target="_blank" rel="noopener">宿の稼働率・客室単価の基本</a>で。',
}
# 伸びしろの5つ（仕様 yado-check.md 3章）。msg は伸びしろの大きさ（big 大・mid 中・small 小・unknown 測れない）ごとの一言。
# {pref}{kani}{all} は JS が県の数字に置きかえる。act は打ち手（下田の宿の確認済みのやり方は「私たちの宿では」と書く）。arts は読む記事
YADO_LEVERS = {
    "occ": dict(name="埋まり方", en="Occupancy",
                msg=dict(big="{pref}の簡易宿所の平均（{kani}%）より、埋まっていない日が多い状態です。",
                         mid="{pref}の簡易宿所の平均（{kani}%）は超えています。すべての宿の平均（{all}%）までは伸ばせます。",
                         small="{pref}のすべての宿の平均（{all}%）も超えて、よく埋まっています。",
                         cap="民泊新法の上限（年180日。稼働率でおよそ49%）に近く、日数ではもう伸ばしにくい状態です。",
                         unknown="稼働率がわかると、同じ県の宿と比べられます。"),
                act="予約サイトの掲載ページ（写真・説明・料金）を見直し、空きやすい月は、最低の泊数と長期滞在の割引で埋めます。",
                arts=["listing-photo-tips", "minpaku-off-season"]),
    "price": dict(name="料金", en="Price",
                  msg=dict(hi="よく埋まっているので、1泊の料金を上げる余地があります。",
                           fixed="料金が1年中ほぼ同じで、混む日の高い料金を取りこぼしているかもしれません。",
                           season="季節では変えています。曜日やイベントの日まで分けると、もう一段上げられます。",
                           ok="日ごとに料金を動かせています。",
                           low="まだ埋まり方の方が先です。料金は、埋まってから上げます。"),
                  act="私たちの宿では、週末・祝日・地域のイベントの日から上げ、開業したばかりのころは、高い評価が5件ほどたまってから段階的に上げました。",
                  arts=["minpaku-ryokin-kimekata", "case-owner-pricing-mistake"]),
    "channel": dict(name="予約の入口", en="Channels",
                    msg=dict(one90="予約のほとんどが1つのサイトからです。そのサイトの検索順位や手数料が変わると、売上がそのまま動きます。",
                             one60="1つのサイトが中心です。もう1つ入口があると、波をならせます。",
                             mix="入口が分かれていて、1つのサイトの変化に強い形です。",
                             direct="直接の予約が多く、手数料を抑えやすい形です。",
                             unknown="どのサイトから何件入っているかを、まず数えます。"),
                    note="私たちの下田の宿では、予約サイトの手数料などのシステム利用料が、月の運営費の4割ほど（18万円のうち8万円。開業から3か月の値）でした。",
                    act="予約サイトをもう1つ足すか、Googleマップや自社のページから直接予約できる入口をつくります。",
                    arts=["ota-vs-direct-booking", "minpaku-google-map"]),
    "review": dict(name="レビュー", en="Reviews",
                   msg=dict(low="近くの宿より評価が低いと、検索で選ばれにくくなります。",
                            few="レビューがまだ少ない時期です。最初の評価が、その後の予約を左右します。",
                            same="近くの宿と同じくらいです。もう一段上がると、料金も上げやすくなります。",
                            high="近くの宿より高い評価です。料金を上げる裏付けになります。",
                            unknown="近くの宿の評価と、一度比べてみます。"),
                   act="低い評価の理由を1つずつ直し、チェックインの前後の案内を整えます。レビューが少ないうちは、料金を抑えて評価を集めます。",
                   arts=["guest-review-tips", "minpaku-house-guide"]),
    "work": dict(name="運営の手間", en="Operations",
                 msg=dict(self="清掃やゲスト対応をほぼ自分でしていて、料金や集客を考える時間がとりにくい状態です。",
                          part="一部を任せています。手順を揃えると、任せる範囲を広げられます。",
                          out="運営を任せられています。空いた時間を、料金と集客に使えます。"),
                 act="清掃は手順書と写真の確認で地域の人に任せ、スマートロックと定型文で、現地に行く回数を減らします。私たちの下田の宿は、今は数か月に1回ほどしか現地に行きません。",
                 arts=["cleaning-linen-operations", "minpaku-remote-operation"]),
}
# 伸ばしたいこと → 先に見る伸びしろと、相談先（会社の事業。contact.html?category=）
YADO_GOALS = {
    "book": dict(first=["occ", "channel", "review"], svc="marketing"),
    "price": dict(first=["price", "review"], svc="marketing"),
    "effort": dict(first=["work"], svc="management"),
    "staff": dict(first=["work"], svc="recruit"),
}
YADO_FAQ = [
    ("稼働率や料金がわからなくても、診断できますか？",
     "できます。「わからない」を選ぶと、その数字を使わずに判定します。数字がわかると、同じ県の宿との比べと、1室あたりの売上の目安が出ます。"),
    ("比べる「県の平均」は、何の数字ですか？",
     "観光庁の宿泊旅行統計調査の、都道府県別の客室稼働率です。民泊や小さな宿に近い「簡易宿所」の平均と、ホテル・旅館を含むすべての宿の平均の2つと比べます。同じ県の中でも、場所や宿の大きさで大きく変わるため、目安としてご覧ください。"),
    ("診断のあと、どんな相談ができますか？",
     "予約の増やし方（予約サイトの掲載・自社予約）はWEB集客支援、清掃などの人手はWEB採用支援、運営そのものはお任せいただく開業・運営支援で、無料でご相談を承ります。診断の答えは、相談のフォームに入れてお渡しします。"),
]

# ---------------------------------------------------------------- 物件の宿向き診断（不動産会社様向け）
_zone = CHECK_QUESTIONS[2][0]
_hazard = CHECK_QUESTIONS[3][0]
_state = ("state", "建物の状態は？", "", [("ready", "今すぐ使える"), ("care", "掃除や小さな修理が必要"), ("major", "雨もり・傾きなど、大きな修理が必要")])
# 不動産会社様は物件のプロなので、宿にするときに効く所（耐震・検査済証・接道・排水・駐車場・価格）まで聞く（人の方針 2026-12-06）。
# 判定（AkiTool.site()）は1分診断と同じ答えだけで行い、ここで足した答えは「この物件で要確認」と送る情報に使う。
PROP_QUESTIONS = [
    [("place", "物件のある都道府県は？", "pplace", "select")],
    [("type", "物件の種類は？", "",
      [("house", "一戸建て"), ("condo", "マンション・アパートの1室"), ("bldg", "一棟の建物｜アパート・ビル・店舗など")]),
     ("rooms", "宿として貸す部屋の数は？", "prooms", ("num", "室", 1, 100, 1, "例：1"))],
    [_zone],
    [("area", "延べ床面積は？", "parea", [("lt60", "約60㎡まで"), ("m60", "約60〜150㎡"), ("m150", "約150〜200㎡"), ("gt200", "約200㎡より広い")]), _state],
    [("built", "建てた時期は？", "pbuilt", [("new", "1981年6月以降｜新耐震基準"), ("old", "1981年5月以前｜旧耐震基準"), ("unknown", "未確認")]),
     ("kensa", "検査済証は？", "pkensa", [("yes", "ある"), ("no", "ない"), ("unknown", "未確認")])],
    [("road", "接道は？", "proad", [("ok", "道路に2m以上接している｜建築基準法の道路"), ("ng", "接道に心配がある｜再建築不可など"), ("unknown", "未確認")]),
     ("sewer", "排水は？", "psewer", [("public", "公共下水"), ("septic", "浄化槽"), ("other", "くみ取り・その他")])],
    [("access", "駅や観光地からの距離は？", "", [("walk", "歩いて行ける"), ("car", "車で15分くらいまで"), ("far", "車で15分より遠い")]),
     ("parking", "駐車場は？", "", [("yes", "敷地内にある"), ("near", "近くに借りられる"), ("no", "ない")])],
    [_hazard],
    [("sales", "今の物件の状況は？", "",
      [("slow", "売り出しているが、動きが鈍い"), ("before", "これから売り出す"), ("held", "管理・保有している")]),
     ("price", "売り出し価格（予定）は？", "pprice", ("num", "万円", 10, 100000, 10, "例：1800"))],
]
PROP_TITLES = {2: "物件の種類と部屋の数は？", 4: "広さと状態は？", 5: "建物の書類は？", 6: "道路と排水は？", 7: "立地と駐車場は？", 9: "物件の状況と価格は？"}
PROP_HELP = dict(CHECK_HELP, pplace="県の宿の埋まり方（観光庁の統計）を添えます。",
                 parea="一戸建てなどを宿に用途変更するとき、200㎡を超えると建築確認の手続きが要ります。",
                 pbuilt="旧耐震の建物は、宿にする前に耐震の診断と補強を検討します。",
                 pkensa="用途変更の手続きでは、建てたときの検査済証があるかで、確かめる量が大きく変わります。",
                 proad="再建築と、工事のしやすさに関わります。",
                 psewer="浄化槽は、定員に合う大きさかを確かめます。",
                 prooms="丸ごと貸す一戸建てなら1、アパート一棟なら戸数です。",
                 pprice="入れると、表面利回りの目安を出します。")
# ご紹介のあとに RIVIA が確かめること（答えに合わせて、確かめる所に印を付ける）と、協業の流れ（plans.py の TRIANGLES と同じ言葉）
PROP_CHECKS = [
    ("zone", "用途地域", "営業できる制度が、これで決まります。"),
    ("city", "市町村の決まりと、保健所・消防への事前の相談", "営業の日数・場所と、消防の設備を確かめます。"),
    ("rules", "マンションの管理規約", "民泊が禁止されていないことが必要です。"),
    ("build", "耐震と、用途変更の手続き", "建てた時期・検査済証・広さから、宿にするための手続きと補強を確かめます。"),
    ("road", "接道と排水", "再建築の可否と、浄化槽の大きさを確かめます。"),
    ("repair", "改修の費用", "改修と、家具・備品の費用を見積もります。"),
    ("market", "周辺の宿の料金と予約の入り方", "価格と合わせて利回りを算出し、販売用の資料を用意します。"),
]
PROP_FAQ = [
    ("どんな物件を、紹介できますか？",
     "一戸建て・マンションの1室・一棟の建物を診断できます。観光地でなくても、収益物件になり得ます。土地だけの場合は、物件情報のフォームからご相談ください。"),
    ("診断の結果で「難しい」と出た物件は、相談できませんか？",
     "ご相談いただけます。用途地域や市町村の決まりは、現地と資料を確かめて判断します。宿にするのが難しい物件でも、ほかの活かし方を一緒に考えます。"),
    ("協業では、誰が何をしますか？",
     "RIVIAが物件を見極めて利回りを算出し、販売用の資料を用意します。不動産会社様が投資家様へご案内・販売し、購入後の開業準備と日々の運営をRIVIAが担います。"),
]


def tool_hero(title, lead, chips, crumb):
    crumbs = media_crumbs([("アキヤド", "media.html"), (crumb, "")])
    chip = "".join(f"<li>{e(c)}</li>" for c in chips)
    return f"""    <section class="mhead mchk-hero">
      <div class="container">{crumbs}
        <div class="mhead__grid">
          <h1 class="mhead__title mchk-hero__title">{lines_html(title)}</h1>
          <p class="mhead__lead mchk-hero__lead">{lead}</p>
          <ul class="mchk-hero__chips">{chip}</ul>
        </div>
      </div>
    </section>"""


def tool_doc(faq, disclaim):
    return f"""    <section class="mchk-doc">
      <div class="container mchk-doc__wrap">
        <h2 class="mchk-doc__title">よくある質問</h2>
        <div class="faq">
{faq_html(faq)}
        </div>
        <p class="mchk-doc__disclaim">{disclaim}</p>
      </div>
    </section>"""


def tool_ld(name, slug, faq):
    return [{"@context": "https://schema.org", "@type": "WebApplication", "name": name, "applicationCategory": "UtilitiesApplication",
             "operatingSystem": "Web", "url": f"{SITE}/media/{slug}.html", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}},
            {"@context": "https://schema.org", "@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "アキヤド", "item": f"{SITE}/media.html"},
                {"@type": "ListItem", "position": 2, "name": name}]}]


def _arts(slugs):
    return {s: dict(t=ARTICLE_BY_SLUG[s]["title"], d=ARTICLE_BY_SLUG[s]["date"]) for s in slugs if s in ARTICLE_BY_SLUG}


def yado_check_page():
    n = len(YADO_QUESTIONS)
    names = dict(SERVICES)
    order = [name for groups in YADO_QUESTIONS for name, _, _, _ in groups]
    short = dict(place="場所", law="営業の形", occ="直近1年の稼働率", adr="1泊の平均の料金", rooms="部屋の数", channel="予約の入口", review="レビュー",
                 pricing="料金の決め方", work="清掃・ゲスト対応", goal="伸ばしたいこと")
    data = dict(labels=tool_labels(YADO_QUESTIONS), order=order, short=short, levers=YADO_LEVERS, goals=YADO_GOALS,
                svc={k: dict(name=names[k], href=f"../service-{k}.html") for k in ("marketing", "recruit", "management")},
                contact="../contact.html", year=CHECK_LODGING["year"],
                arts=_arts([s for lv in YADO_LEVERS.values() for s in lv["arts"]]),
                occ={p: CHECK_LODGING["prefs"][p] for p in CHECK_PREFS + ["全国"]})
    body = f"""{tool_hero("運営中の宿の|伸びしろ診断", "今の稼働率・1泊の料金・予約の入り方・レビュー・運営の手間に答えると、伸びしろの大きい順に、次の打ち手がわかります。",
                ["全7問", "約2分", "名前・連絡先の入力なし"], "宿の伸びしろ診断")}

    <section class="mchk-sec">
      <div class="container">
        <div class="mchk" id="mchk">
{tool_panel(YADO_QUESTIONS, YADO_HELP, YADO_TITLES)}

          <div class="mchk__result" id="mchk-result" hidden>
            <div class="mchk-res__head">
              <h2 class="mchk-res__title" tabindex="-1"><span class="mchk-res__en">Result</span>診断の結果</h2>
              <button type="button" class="mchk__retry">はじめからやり直す</button>
            </div>

            <section class="mchk-card mchk-top mchk-top--yado" aria-label="結果のまとめ">
              <p class="mchk-top__meta" data-out="meta"></p>
              <p class="mchk-top__verdict" data-out="verdict"></p>
              <p class="mchk-top__note" data-out="verdictNote"></p>
              <div class="mtool-gain" data-out="gain"></div>
              <a class="mbtn mchk-top__cta" data-out="topCta" href="contact.html">この結果で無料相談する</a>
              <div class="mtool-cmp" data-out="cmp"></div>
              <p class="mchk-top__src" data-out="src"></p>
            </section>

            <section class="mtool-levers" aria-labelledby="mtool-levers-title">
              <p class="mchk-ways__en">Where to grow</p>
              <h3 class="mchk-ways__title" id="mtool-levers-title">伸びしろの大きい順</h3>
              <ul class="mtool-legend" aria-label="印の意味"><li><i class="mtool-meter is-big" aria-hidden="true"><b></b><b></b><b></b></i>伸びしろ 大</li><li><i class="mtool-meter is-mid" aria-hidden="true"><b></b><b></b><b></b></i>中</li><li><i class="mtool-meter is-small" aria-hidden="true"><b></b><b></b><b></b></i>小</li><li><i class="mtool-meter is-unknown" aria-hidden="true"><b></b><b></b><b></b></i>数字がなく測れない</li></ul>
              <ol class="mtool-lever-list" data-out="levers"></ol>
            </section>

            <section class="mchk-card mtool-money" aria-labelledby="mtool-up-title">
              <p class="mchk-ways__en">Simulation</p>
              <h3 class="mchk-ways__title" id="mtool-up-title">伸びしろを、年の売上にすると</h3>
              <div class="mtool-up" data-out="up"></div>
              <p class="mchk-plot__src" data-out="upSrc"></p>
            </section>

            <section class="mchk-card mtool-season" aria-labelledby="mtool-season-title">
              <h3 class="mchk-more__h" id="mtool-season-title" data-out="seasonTitle"></h3>
              <figure class="mchk-plot" data-out="season"></figure>
              <p class="mchk-plot__src" data-out="seasonSrc"></p>
            </section>

            <div class="mchk-next">
              <p class="mchk-next__lead" data-out="nextLead"></p>
              <a class="mbtn mbtn--sub" data-out="nextLink" href="contact.html">サービスを見る {ARROW}</a>
            </div>
          </div>
        </div>
      </div>
    </section>

{tool_doc(YADO_FAQ, "この診断は、答えをもとにした目安です。<strong>将来の売上や金額を保証・約束するものではありません。</strong>比べる数字は観光庁の統計の県の平均で、実際の埋まり方と料金は、場所・宿の大きさ・季節・運営によって大きく変わります。")}"""
    css, js = tool_assets("yado-check.js")
    body = css + body + "\n" + tool_data(data) + js
    page(f"media/{YADO_SLUG}.html", "運営中の宿の伸びしろ診断｜稼働率・料金・予約の入口を県の統計と比べる｜アキヤド",
         "今の稼働率・1泊の料金・予約の入り方・レビュー・運営の手間に答えると、同じ県の宿の稼働率（観光庁の統計）と比べて、伸びしろの大きい順に次の打ち手がわかります。名前・連絡先の入力はいりません。",
         body, current="media", jsonld=tool_ld("運営中の宿の伸びしろ診断", YADO_SLUG, YADO_FAQ), mnav="yado")


def property_check_page():
    order = [name for groups in PROP_QUESTIONS for name, _, _, _ in groups]
    short = dict(place="所在地", type="物件の種類", rooms="貸す部屋の数", zone="用途地域", area="延べ床面積", state="建物の状態", built="建てた時期", kensa="検査済証",
                 road="接道", sewer="排水", access="駅や観光地からの距離", parking="駐車場", hazard="災害の心配", sales="物件の状況", price="売り出し価格（予定）")
    flow = [txt for _, lines, _ in TRIANGLES["partnership"]["edges"] for txt, _ in lines]
    data = dict(labels=tool_labels(PROP_QUESTIONS), order=order, short=short, checks=PROP_CHECKS, flow=flow,
                send="../service-partnership.html", contact="../contact.html", year=CHECK_LODGING["year"],
                slowNote=FLOWS["partnership"]["note"], occAvg=CHECK_OCC_AVG, base=CHECK_BASE_PREF, adr=CHECK_ADR,
                margin=CHECK_MARGIN, cost=CHECK_START_COST, yields=[6, 8, 10, 12],
                occ={p: CHECK_LODGING["prefs"][p] for p in CHECK_PREFS + ["全国"]})
    body = f"""{tool_hero("その物件、宿に向く？|不動産会社様向け|物件診断", "用途地域・耐震・検査済証・接道など、物件資料でわかることに答えると、旅館業・民泊新法で営業できそうかと、ご紹介のあとに確かめる所がわかります。結果は、そのまま物件の情報として送れます。",
                ["全14問", "約3分", "名前・連絡先の入力なし"], "物件の宿向き診断")}

    <section class="mchk-sec">
      <div class="container">
        <div class="mchk" id="mchk">
{tool_panel(PROP_QUESTIONS, PROP_HELP, PROP_TITLES)}

          <div class="mchk__result" id="mchk-result" hidden>
            <div class="mchk-res__head">
              <h2 class="mchk-res__title" tabindex="-1"><span class="mchk-res__en">Result</span>診断の結果</h2>
              <button type="button" class="mchk__retry">はじめからやり直す</button>
            </div>

            <section class="mchk-card mchk-top mchk-top--prop" aria-label="結果のまとめ">
              <p class="mchk-top__meta" data-out="meta"></p>
              <p class="mchk-top__verdict" data-out="verdict"></p>
              <p class="mchk-top__note" data-out="verdictNote"></p>
              <dl class="mtool-kpi mtool-kpi--prop" data-out="kpi"></dl>
              <div class="mtool-ctas">
                <a class="mbtn mchk-top__cta" data-out="topCta" href="contact.html">この物件の情報を送る</a>
                <a class="mtool-sublink" data-out="subCta" href="contact.html">協業について相談する</a>
              </div>
              <div class="mtool-law">
                <ul class="mchk-law" data-out="law"></ul>
                <p class="mtool-stat" data-out="stat"></p>
              </div>
              <div class="mchk-top__foot"><p class="mchk-score" data-out="score"></p></div>
            </section>

            <section class="mchk-card mtool-money" data-out="moneySec" aria-labelledby="mtool-money-title">
              <p class="mchk-ways__en">Simulation</p>
              <h3 class="mchk-ways__title" id="mtool-money-title">売上と利回りの目安</h3>
              <form class="mtool-sim" onsubmit="return false" aria-label="前提を変えて計算する">
                <p class="mtool-sim__h">前提を変えて計算する</p>
                <label><span>1泊の料金（1室）</span><span class="mtool-sim__in"><input type="number" name="adr" min="3000" max="300000" step="1000" inputmode="numeric"><small>円</small></span></label>
                <label><span>貸す部屋の数</span><span class="mtool-sim__in"><input type="number" name="rooms" min="1" max="100" step="1" inputmode="numeric"><small>室</small></span></label>
                <label><span>売り出し価格</span><span class="mtool-sim__in"><input type="number" name="price" min="10" max="100000" step="10" inputmode="numeric" placeholder="未定"><small>万円</small></span></label>
              </form>
              <h4 class="mchk-more__h" data-out="monthTitle"></h4>
              <ul class="mchk-legend" aria-hidden="true">
                <li><i class="is-keep"></i>売上（うまく運営できた場合）</li><li><i class="is-line"></i>県の平均の埋まり方での売上</li>
              </ul>
              <figure class="mchk-plot" data-out="month"></figure>
              <p class="mchk-plot__src" data-out="monthSrc"></p>
              <h4 class="mchk-more__h mtool-money__h">利回りから見た、価格の目安</h4>
              <div class="mtool-yield" data-out="yield"></div>
              <p class="mchk-plot__src" data-out="yieldSrc"></p>
              <h4 class="mchk-more__h mtool-money__h" data-out="occTitle"></h4>
              <figure class="mchk-plot" data-out="occ"></figure>
              <p class="mchk-plot__src" data-out="occSrc"></p>
            </section>

            <section class="mtool-steps" aria-labelledby="mtool-steps-title">
              <p class="mchk-ways__en">After you send</p>
              <h3 class="mchk-ways__title" id="mtool-steps-title">{lines_html("ご紹介のあと、|RIVIAが確かめること")}</h3>
              <ul class="mtool-checks" data-out="checks"></ul>
              <ol class="mtool-flow" data-out="flow"></ol>
            </section>
          </div>
        </div>
      </div>
    </section>

{tool_doc(PROP_FAQ, "この診断は、答えをもとにした目安です。<strong>営業の許可や利回りを保証・約束するものではありません。</strong>営業できるかどうかは、保健所・市町村・消防への相談で決まります。利回りは、現地と周辺の宿を調べて算出します。")}"""
    css, js = tool_assets("property-check.js")
    body = css + body + "\n" + tool_data(data) + js
    page(f"media/{PROP_SLUG}.html", "不動産会社様向け 物件の宿向き診断｜旅館業・民泊新法で営業できるか｜アキヤド",
         "扱っている物件が宿に向くかを、用途地域・耐震・検査済証・接道・排水・価格など14問で確かめられます。旅館業・民泊新法で営業できそうかと、県の宿の稼働率（観光庁の統計）を出し、そのまま協業のご相談に送れます。",
         body, current="media", jsonld=tool_ld("不動産会社様向け 物件の宿向き診断", PROP_SLUG, PROP_FAQ))


def memo_script(field_id, extra=""):
    """診断から来たとき、診断の答え（?memo=）を詳細欄に先に入れておく（js/main.js より先に動き、書き方の例で上書きされない）。
    extra は、同じ場所で動かす追加の処理（JS。変数 q に URLSearchParams が入っている）"""
    return f"""        <script>
          (function () {{
            var q = window.URLSearchParams && new URLSearchParams(location.search), m = q && q.get('memo'), t = document.getElementById('{field_id}');
            if (m && t && !t.value) t.value = m.slice(0, 800) + '\\n\\n・聞いてみたいこと：';{extra}
          }})();
        </script>"""


def check_start(cta, uid):
    """1分診断の1問目（都道府県）を、その場で選んで始めるフォーム（トップの最初の画面・ガイド・プランのページ）。
    GET で診断のページの ?place= に渡し、js/check.js が1問目に答えた状態にして2問目から始める"""
    q = CHECK_QUESTIONS[0][0][1]
    return f"""<form class="mstart" action="{CHECK_URL}" method="get" data-cta="check-{cta}">
            <p class="mstart__q" id="{uid}">{e(q)}</p>
            {tool_select("place", uid).replace("<select ", "<select required ")}
            <button type="submit" class="mstart__btn">診断をはじめる</button>
            <p class="mstart__note">6問・約1分・名前の入力なし</p>
          </form>"""


def check_promo(cta, kind="minpaku"):
    """診断への案内。相談・資料請求より軽い一歩として置く（docs/brand/design-system.md 0章）。1分診断は1問目をその場で選べる。
    ボタンは緑（朱は相談・資料請求だけ）。計測は data-cta="check-<置き場所>"（cta_click）"""
    title, lead = TOOL_PROMO[kind]
    act = (check_start(cta, f"mstart-{cta}") if kind == "minpaku" else
           f'<a href="{TOOL_URL[kind]}" class="mstart__btn" data-cta="check-{cta}">診断をはじめる</a>')
    return f"""        <aside class="mcheck" aria-label="{e(title.replace("|", ""))}">
          <div><p class="mcheck__title">{lines_html(title)}</p>
          <p class="mcheck__lead">{lead}</p></div>
          {act}
        </aside>"""


def corp_tool_band(kind, cta):
    """会社のページに置く、診断への案内（会社の色と書体。線のボタン）"""
    title, lead = TOOL_PROMO[kind]
    return f"""    <section class="section ctool-sec">
      <div class="container">
        <aside class="ctool reveal" aria-label="{e(title.replace("|", ""))}">
          <div><p class="eyebrow">Check</p><p class="ctool__title">{lines_html(title)}</p></div>
          <p class="ctool__lead">{lead}</p>
          <a href="{TOOL_URL[kind]}" class="btn btn--ghost ctool__btn" data-cta="check-{cta}">診断する {ARROW}</a>
        </aside>
      </div>
    </section>

"""


TOOL_PROMO = {
    "minpaku": ("空き家で民泊できる？|1分診断", "6つの質問で、宿として営業できそうかと売上の目安、自分で宿にする・任せる・売るのどれが合いそうかがわかります。名前・連絡先の入力はいりません。"),
    "yado": ("運営中の宿の|伸びしろ診断", "稼働率・1泊の料金・予約の入口などに答えると、同じ県の宿と比べて、伸びしろの大きい順に次の打ち手がわかります。名前・連絡先の入力はいりません。"),
    "property": ("その物件、宿に向く？|物件診断", "扱っている物件が、旅館業・民泊新法で営業できそうかを、用途地域・耐震・接道など14問で確かめられます。結果は、そのまま物件の情報として送れます。"),
}
