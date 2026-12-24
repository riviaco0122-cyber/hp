# -*- coding: utf-8 -*-
# build.py の一部：コーポレート：しくみの図・対応エリア・かんたんフォームと、サービス一覧・サービスごとのページ。
# 単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する
# （ほかの部分の関数・定数はそのまま使える。import は不要）。

# ---------------------------------------------------------------- しくみ（左から右へ流れるシンプルな図）
# nodes: (アイコン, 名前, 役割)  links: (契約の種類, 右へ流れるもの, 左へ戻るもの)
FLOWS = {
    "operation": dict(
        nodes=[("key", "オーナー様", "空き家の所有者"), ("sparkle", "RIVIA", "改修・宿の運営"), ("users", "ゲスト", "宿泊者")],
        links=[("賃貸借契約 または 売却", "物件を貸す・売る", "家賃・売却代金"), ("宿泊予約", "暮らすように旅する滞在", "宿泊料金")],
        note="改修費はRIVIAが負担することも可能です",
    ),
    "management": dict(
        nodes=[("key", "オーナー様", "投資家・不動産会社"), ("sparkle", "RIVIA", "開業準備・運営"), ("users", "ゲスト", "宿泊者")],
        links=[("運営委託契約", "開業・運営を委託", "売上を分配（手数料を差し引き）"), ("宿泊予約", "集客・おもてなし", "宿泊料金")],
        note="物件の取得・改修はオーナー様のご負担です（共同出資も可能）",
    ),
    "partnership": dict(
        nodes=[("house", "不動産会社様", "物件の販売"), ("users", "投資家様", "物件の購入・保有"), ("sparkle", "RIVIA", "開業準備・運営")],
        links=[("売買契約", "民泊向きの物件を販売", "売買代金"), ("運営委託契約", "購入後の運営を委託", "家賃・収益をお返し")],
        note="販売しにくかった物件も、民泊としての利回りを示すことで売れる商品になります",
    ),
}


def flow_html(key):
    f = FLOWS[key]
    parts = []
    for i, (ic, title, role) in enumerate(f["nodes"]):
        if i:
            pill, fwd, back = f["links"][i - 1]
            parts.append(f"""<div class="sflow__link">
              <span class="sflow__pill">{e(pill)}</span>
              <span class="sflow__fwd">{e(fwd)}</span>
              {f'<span class="sflow__back">{e(back)}</span>' if back else ''}
            </div>""")
        rivia = " sflow__node--rivia" if title == "RIVIA" else ""
        parts.append(f"""<div class="sflow__node{rivia}">
              <p class="sflow__title">{e(title)}</p>
              <p class="sflow__role">{e(role)}</p>
            </div>""")
    return f"""<div class="sflow">
            {"".join(parts)}
          </div>
          <p class="sflow__note">{e(f["note"])}</p>"""


# ---------------------------------------------------------------- 協業スキーム（三角形の図）
TRIANGLES = {
    "partnership": dict(
        title="協業のしくみ",
        lead="RIVIAが物件を見極め、不動産会社様が投資家様へご案内し、購入後はRIVIAが運営を担います。",
        nodes=dict(
            top=("PARTNER", "RIVIA", "物件の選定・開業・運営", ["保有物件から民泊に適した物件を選定", "利回りを算出し、販売用の資料を用意", "購入後の開業準備と日々の運営"], "rivia"),
            left=("REAL ESTATE", "不動産会社様", "投資家様へのご案内・販売", ["説明会・メールマガジンで投資家様へご案内", "物件の販売"], "owner"),
            right=("INVESTOR", "投資家様", "物件の購入・保有", ["物件を購入し、運営をRIVIAへ", "家賃・収益を受け取る"], "investor"),
        ),
        edges=[
            ("left", [("① 民泊に適した物件の選定・利回りの算出", "fwd")], False),
            ("bottom", [("② 説明会・メールマガジンでご案内し、販売", "fwd")], False),
            ("right", [("③ 運営をRIVIAへ", "fwd"), ("④ 家賃・収益をお返し", "rev")], False),
        ],
        note="※ 投資家様向けの説明会は、ご要望に応じてRIVIAも登壇・実施します。",
        summary="不動産会社様・投資家様・RIVIAの三者それぞれにメリットのある協業です。",
    ),
}


def triangle_section(key):
    if key not in TRIANGLES:
        return ""
    t = TRIANGLES[key]
    return f"""    <section class="section section--soft" id="scheme">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Scheme</span>
          <h2 class="section-title">{e(t["title"])}</h2>
          <p class="section-lead">{e(t["lead"])}</p>
        </div>
        <div class="scheme reveal">
          {flow_html(key) if key in FLOWS else tri_html(t["nodes"], t["edges"])}
        </div>
        <p class="plans__note">{e(t["note"])}</p>
        <p class="scheme__summary reveal">{e(t["summary"])}</p>
      </div>
    </section>

"""


# 対応エリア（相談は全国から。運営を伴うものは現地の体制を確かめてから。具体的な地域名は出さない）
AREA_NOTE = {
    "webmarketing": "オンライン対応",
}


def area_text(key):
    g = next(g["key"] for g in GROUPS if key in g["services"])
    note = AREA_NOTE.get(g)
    if note:
        return f'全国可・{e(note)}'
    # 宿の運営を伴う事業は、清掃・鍵・緊急時の現地対応が要るので、全国一律の約束にしない（2026-12-05 の外部の指摘を受けて）
    return '全国からご相談可（運営を伴うものは、現地の清掃・対応の体制を確かめてからお受けします）'


def quick_form(key, name):
    """かんたんな相談フォーム（名前とメールだけで送れる。アキヤドのサービス紹介ページで使う）"""
    return f"""        <form class="qform reveal" data-delay="2" action="https://script.google.com/macros/s/AKfycbx-SeTX9iRu6f45DUkCBj28vYeyQZnXH-958CJ6XYU0y7Ie1Pn1hDV1ahcyxWaBX3Uc/exec" method="POST" enctype="multipart/form-data" data-thanks="thanks.html?form=contact">
          <p class="qform__title">{e(name)}の無料相談</p>
          <p class="qform__lead">まだ検討中の段階でも大丈夫です。2営業日以内にご連絡します。</p>
          <input type="text" name="_hp" class="hp-field" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore aria-hidden="true">
          <input type="hidden" name="_subject" value="【RIVIA&amp;CO.】{e(name)}のご相談（サービスページ）">
          <input type="hidden" name="ご相談カテゴリ" value="{e(name)}">
          <input type="hidden" name="流入元" value="サービスページ：{e(name)}">
          <label class="qform__field"><span>お名前 <em>必須</em></span><input type="text" name="name" placeholder="山田 太郎" autocomplete="name" required></label>
          <label class="qform__field"><span>メールアドレス <em>必須</em></span><input type="email" name="email" placeholder="your@email.com" autocomplete="email" required></label>
          <label class="qform__field"><span>ご相談内容 <small>任意</small></span><textarea name="message" rows="3" placeholder="物件の場所や、気になっていることなど"></textarea></label>
          <div class="qform__field qform__file"><span>ファイル <small>任意・物件の写真や図面など</small></span>
{file_box("attachment", "ファイルを添付する", "写真・図面など（複数可・合計10MBまで）", "image/*,.pdf,.doc,.docx,.xls,.xlsx", attrs="multiple", cls="file--compact", indent="            ")}
          </div>
          <button type="submit" class="btn qform__submit">無料で相談する {ARROW}</button>
          <p class="qform__note">送信により<a href="privacy.html">プライバシーポリシー</a>に同意したものとします。しつこい営業はしません。</p>
        </form>"""


# 不動産会社様が物件の情報を送る専用の入口（協業のページの中。2026-12-06 社長の判断「進めて」）。
# 送り先は、ほかのフォームと同じ Google Apps Script（tools/forms/Code.gs は変えない）。不動産会社からの物件情報だと分かるよう、
# 件名（_subject）とご相談カテゴリに書く。項目は最小限（所在地は市区町村まで・種類・広さ・状態・相談したいこと）。
# 物件の宿向き診断（media/property-check.html）から来たときは、診断の答え（?memo=）と項目（?p_place= など）を先に入れておく
PSEND_TYPES = ["一戸建て", "マンション・アパートの1室", "一棟の建物（アパート・ビル・店舗など）", "土地", "その他"]
PSEND_AREAS = ["約60㎡まで", "約60〜150㎡", "約150〜200㎡", "約200㎡より広い", "わからない"]
PSEND_STATES = ["今すぐ使える", "掃除や小さな修理が必要", "雨もり・傾きなど、大きな修理が必要", "わからない"]
PSEND_ASKS = ["宿に向くかを見てほしい", "利回りを出してほしい", "投資家様への販売を一緒に考えたい", "購入後の運営を任せたい"]


def property_send_section():
    def sel(id_, name, label, options):
        opts = "".join(f'<option value="{e(o)}">{e(o)}</option>' for o in options)
        return f"""          <div class="form__field">
            <label for="{id_}">{label} <span class="opt">任意</span></label>
            <div class="select"><select id="{id_}" name="{name}"><option value="" selected>選択してください</option>{opts}</select></div>
          </div>"""
    asks = "".join(f'<label class="check"><input type="checkbox" name="ご相談の内容" value="{e(a)}"><span>{e(a)}</span></label>' for a in PSEND_ASKS)
    # 診断から来たときに、項目を先に選んでおく（選択肢の言葉の先頭が同じものを選ぶ）
    prefill = """
            var pick = function (id, v) { var s = document.getElementById(id); if (!s || !v) return; for (var i = 0; i < s.options.length; i++) if (s.options[i].value && s.options[i].value.indexOf(v) === 0) { s.selectedIndex = i; return; } };
            var place = document.getElementById('p-place');
            if (q && place && q.get('p_place') && !place.value) place.value = q.get('p_place');
            if (q) { pick('p-type', q.get('p_type')); pick('p-area', q.get('p_area')); pick('p-state', q.get('p_state')); }"""
    return f"""    <section class="cpage psend" id="send">
      <div class="container cpage__grid">
        <div class="cpage__head">
          <p class="eyebrow reveal">Send a property</p>
          <h2 class="psend__title reveal" data-delay="1">{lines_html("宿に活かせる物件を、|ご紹介ください。")}</h2>
          <p class="psend__lead reveal" data-delay="2">図面・写真などの資料を添付してお送りいただけます。わかる範囲の項目だけで大丈夫です。</p>
          <ul class="assure reveal" data-delay="2">
            <li>ご紹介・ご相談は無料</li>
            <li>2営業日以内にご連絡</li>
            <li>宿に向くかを、利回りとあわせてお返しします</li>
          </ul>
          <p class="psend__check reveal" data-delay="3">送る前に確かめたいときは <a href="{TOOL_URL["property"]}" data-cta="check-partnership">物件の宿向き診断（14問・約3分）{ARROW}</a></p>
        </div>
        <div class="cpage__body">
        <form class="form form--steps reveal" action="https://script.google.com/macros/s/AKfycbx-SeTX9iRu6f45DUkCBj28vYeyQZnXH-958CJ6XYU0y7Ie1Pn1hDV1ahcyxWaBX3Uc/exec" method="POST" enctype="multipart/form-data" data-thanks="thanks.html?form=contact">
          <input type="text" name="_hp" class="hp-field" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore aria-hidden="true">
          <input type="hidden" name="_subject" value="【RIVIA&amp;CO.】不動産会社様からの物件情報">
          <input type="hidden" name="ご相談カテゴリ" value="不動産協業（物件情報の送信）">
          <input type="hidden" name="流入元" id="from-field" value="">
          <div class="form__step">
            <p class="form__step-head"><span>01</span>物件について</p>
            <div class="form__grid">
          <div class="form__field form__field--wide">
            <label for="p-place">物件の所在地 <span class="req">必須</span></label>
            <input type="text" id="p-place" name="物件の所在地" placeholder="例：静岡県下田市（市区町村まで）" required>
          </div>
{sel("p-type", "物件の種類", "物件の種類", PSEND_TYPES)}
{sel("p-area", "広さ", "延べ床面積", PSEND_AREAS)}
{sel("p-state", "物件の状態", "建物の状態", PSEND_STATES)}
            </div>
          </div>
          <div class="form__step">
            <p class="form__step-head"><span>02</span>ご相談の内容</p>
          <fieldset class="form__field form__fieldset">
            <legend class="form__legend">相談したいこと <span class="opt">複数選択可</span></legend>
            <div class="psend__checks">{asks}</div>
          </fieldset>
          <div class="form__field">
            <label for="p-message">くわしく <span class="opt">任意</span></label>
            <textarea id="p-message" name="message" rows="4" placeholder="販売の状況や、気になっていることなど"></textarea>
          </div>
          <fieldset class="form__field form__fieldset">
            <legend class="form__legend">図面・写真 <span class="opt">任意</span></legend>
{file_box("attachment", "ファイルを添付する", "図面・写真・販売資料など（複数可・合計10MBまで）", ".pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.jpg,.jpeg,.png,.heic", attrs="multiple", cls="file--compact")}
          </fieldset>
          </div>
          <div class="form__step">
            <p class="form__step-head"><span>03</span>ご連絡先</p>
            <div class="form__grid">
          <div class="form__field">
            <label for="p-company">会社名 <span class="req">必須</span></label>
            <input type="text" id="p-company" name="company" placeholder="株式会社〇〇不動産" autocomplete="organization" required>
          </div>
          <div class="form__field">
            <label for="p-name">ご担当者のお名前 <span class="req">必須</span></label>
            <input type="text" id="p-name" name="name" placeholder="山田 太郎" autocomplete="name" required>
          </div>
          <div class="form__field">
            <label for="p-email">メールアドレス <span class="req">必須</span></label>
            <input type="email" id="p-email" name="email" placeholder="your@email.com" autocomplete="email" required>
          </div>
          <div class="form__field">
            <label for="p-tel">電話番号 <span class="opt">任意</span></label>
            <input type="tel" id="p-tel" name="tel" placeholder="03-1234-5678" autocomplete="tel" inputmode="tel" pattern="[0-9０-９+\\-－ー\\(\\)（） ]{{10,}}" title="電話番号を数字で入力してください（例：03-1234-5678）">
          </div>
            </div>
          </div>
{consent("p-agree")}
          <div class="form__submit"><button type="submit" class="btn btn--lg">物件の情報を送る {ARROW}</button></div>
          <p class="form__notes psend__notes">フォームで送りにくい場合は、<a href="contact.html?category=partnership">お問い合わせ</a>からご連絡ください。</p>
        </form>
{memo_script("p-message", prefill)}
        </div>
      </div>
    </section>"""


def services_page():
    """事業内容の一覧ページ。メニューの「事業内容」と同じ名前の1ページを置き、5つの事業をその下の階層として見せる"""
    body = f"""{page_head("Service", "事業内容", '<span class="pc-only">宿泊施設の運営・開業と、WEBマーケティング支援。<br>2つの軸で、5つの事業を行っています。</span><span class="sp-only">宿の運営・開業と、WEBマーケティング支援。2つの軸で、5つの事業を行っています。</span>')}

    <section class="section">
      <div class="container">
{service_groups_html()}
      </div>
    </section>

{flow_section()}

{cta(text=OPEN_MSG)}"""
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "事業内容", "url": f"{SITE}/services.html",
           "isPartOf": {"@id": f"{SITE}/#website"},
           "mainEntity": {"@type": "ItemList", "itemListElement": [
               {"@type": "ListItem", "position": i, "name": n, "url": f"{SITE}/service-{k}.html"} for i, (k, n) in enumerate(SERVICES, 1)]}}]
    page("services.html", "事業内容",
         "合同会社RIVIA&CO.の事業内容です。空き家再生、宿泊施設の開業・運営支援、不動産事業者様との協業、WEB集客支援、WEB採用支援の5つの事業を紹介します。",
         body, current="services", jsonld=ld)


def issues_section(key):
    """こんなお悩みはありませんか？（空き家再生・開業支援・協業のページ）"""
    d = SERVICE_DATA[key]
    # 個人のお客様向けのサービスは「経営」ではなく、暮らしの言葉で見せる
    personal = key in dict((a["key"], [k for _, ks in a["groups"] for k in ks]) for a in NAV_AUDIENCES)["personal"]
    lbl = (dict(label="お悩み", scene="よくあるお声", kpi="変わること") if personal else
           dict(label="経営課題", scene="現場で起きていること", kpi="改善する経営指標"))
    issues = []
    for i, it in enumerate(d["issues"], 1):
        solve = "".join(f'<li><span class="issue__step-num">{n}</span><p>{e(p)}</p></li>' for n, p in enumerate(it["solve"], 1))
        kpi = "".join(f"<li>{e(k)}</li>" for k in it["kpi"])
        # 1件＝線で区切った1行（PC：悩み｜お声｜打ち手。スマホ：横にスワイプする白い面）。箱・影・顔のアイコンは使わない（design-guide 10章）
        issues.append(f"""          <article class="issue reveal">
            <header class="issue__head">
              <p class="issue__meta"><span class="issue__num">{i:02d}</span><span class="issue__label">{lbl["label"]}</span></p>
              <h3 class="issue__title">{lines_html(it["title"])}</h3>
            </header>
            <div class="issue__scene">
              <p class="issue__sub">{lbl["scene"]}</p>
              <p class="issue__voice">{e(it["voice"])}</p>
            </div>
            <div class="issue__answer">
              <p class="issue__sub issue__sub--accent">RIVIAの打ち手</p>
              <ol class="issue__steps">{solve}</ol>
              <div class="issue__kpi"><p class="issue__sub">{lbl["kpi"]}</p><ul>{kpi}</ul></div>
            </div>
          </article>""")
    return f"""    <section class="section section--soft" id="{key}-issues">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Issues &amp; Solutions</span>
          <h2 class="section-title">こんなお悩みはありませんか？</h2>
          <p class="section-lead">{e(d["issues_lead"])}</p>
        </div>
        <p class="issues__hint" aria-hidden="true">全{len(d["issues"])}件・横にスワイプで続きへ →</p>
        <div class="issues">
{chr(10).join(issues)}
        </div>
      </div>
    </section>"""


def project_section():
    return f"""    <section class="section" id="project">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Project</span>
          <h2 class="section-title">RIVIAの運営実績</h2>
        </div>
{project_card(compact=True)}
      </div>
    </section>
"""


def service_hero(key, name):
    """見出し：左に名前と事実、右に写真3枚のコラージュ"""
    d = SERVICE_DATA[key]
    shots = SERVICE_COLLAGE[key]
    collage = "".join(
        photo(n, cls=f"svc-hero__ph svc-hero__ph--{i}", width=w, height=h, sizes=("(max-width: 899px) 64vw, 420px" if i == 0 else "(max-width: 899px) 36vw, 240px"),
              lazy=False, priority=(i == 0)).replace("<img ", f'<img style="object-position:{pos}" ', 1)
        for i, (n, w, h, pos) in enumerate(shots))
    no = [k for k, _ in SERVICES].index(key) + 1
    return f"""    <section class="svc-hero">
      <div class="container svc-hero__grid">
        <div class="svc-hero__photos reveal" aria-hidden="true">{collage}<p class="svc-hero__v">{e(SERVICE_VERTICAL[key])}</p></div>
        <div class="svc-hero__text">
          <p class="eyebrow svc-hero__no reveal">Service {no:02d}</p>
          <h1 class="svc-hero__name reveal" data-delay="1">{" ".join(f'<span class="nw">{e(w)}</span>' for w in name.split(" "))}</h1>
          <p class="svc-hero__lead reveal" data-delay="1">{lines_html(d["overview"])}</p>
          <dl class="svc-hero__facts reveal" data-delay="2">
            <div><dt>こんな方へ</dt><dd>{e(PERSONAS[key])}</dd></div>
            <div><dt>対応エリア</dt><dd>{area_text(key)}</dd></div>
          </dl>
        </div>
      </div>
    </section>

"""


def service_extra(key, web):
    """FAQ の後ろに置く補助の案内。集客・採用は業種を問わないページなので、宿の記事は並べない（宿の方には診断だけを案内する）"""
    if web:
        return corp_tool_band("yado", "service-marketing") if key == "marketing" else ""
    articles = [a for a in ARTICLES if key in a["services"]]
    if not articles:
        return ""
    return media_section(articles, eyebrow="Media", title="関連する記事", lead="このサービスに関連するテーマを、「アキヤド」で詳しく解説しています。")


def service_page(key, name):
    d = SERVICE_DATA[key]

    web = key in WEB_MENU  # 集客・採用は、見出しから自社の宿までが別の組み立て（web_index.py）
    d_flow = "ご相談からの流れ" if web else "ご支援の流れ（一例）"

    steps = "\n".join(
        f"""          <li class="timeline__step reveal" data-delay="{i - 1}">
            <span class="timeline__num">STEP {i:02d}{f'<span class="timeline__for timeline__for--{"inv" if "投資家" in st[3] else "re"}">{e(st[3])}</span>' if len(st) > 3 else ""}</span>
            <h3 class="timeline__title">{e(st[0])}</h3>
            <span class="timeline__term">{e(st[1])}</span>
            <p class="timeline__desc">{e(st[2])}</p>
          </li>"""
        for i, st in enumerate(d["steps"], 1)
    )

    names = dict(SERVICES)
    related_groups = []
    for g in GROUPS:
        cards = "\n".join(
            f"""            <a href="service-{k}.html" class="related__card reveal">
              <span class="related__worry">{e(PERSONAS[k])}</span>
              <span class="related__name">{e(names[k])}</span>{ARROW}
            </a>"""
            for k in g["services"] if k != key and (not web or k in WEB_MENU)  # 集客・採用からは、もう片方だけを案内する（宿の事業はフッターから）
        )
        if not cards:
            continue
        own = key in g["services"]
        label = g["name"]
        related_groups.append((not own, f"""        <div class="related-group">
          <p class="group-label"><span>{e(g["en"])}</span>{e(label)}</p>
          <div class="related">
{cards}
          </div>
        </div>"""))
    # 同じ領域を先に表示
    related_groups.sort(key=lambda t: t[0])
    related = "\n".join(h for _, h in related_groups)

    flow = f"""    <section class="section{" section--soft" if web else ""}" id="flow">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Process</span>
          <h2 class="section-title">{d_flow}</h2>
          <p class="section-lead">{lines_html("見積もりを確かめていただいてから、作業に入ります。内容や期間は、メニューや状況によって変わります。" if web else "内容や期間は、プランや状況によって変わります。")}</p>
        </div>
        <ol class="timeline">
{steps}
        </ol>
      </div>
    </section>"""
    body = f"""{web_index_sections(key, name, flow) if web else service_hero(key, name) + issues_section(key)}{"" if web else chr(10) * 2 + flow}

{plans_section(key)}{triangle_section(key)}{"" if web else project_section()}
{property_send_section() if key == "partnership" else cta(key, title=WEB_INDEX[key]["cta"], text=WEB_ASK_TEXT, btn="無料で相談する") if web else cta(key, text=OPEN_MSG if key in GROUPS[0]["services"] else "")}

    <section class="section" id="faq">
      <div class="container container--narrow">
        <div class="section-head section-head--center reveal">
          <span class="eyebrow">FAQ</span>
          <h2 class="section-title">よくあるご質問</h2>
        </div>
        <div class="faq reveal">
{faq_html(d["faq"])}
        </div>
      </div>
    </section>

{service_extra(key, web)}

    <section class="section section--soft">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Other Services</span>
          <h2 class="section-title">そのほかのサービス</h2>
        </div>
{related}
      </div>
    </section>"""

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]
        ],
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "name": "事業内容", "item": f"{SITE}/services.html"}, {"@type": "ListItem", "name": name}]}
    page(f"service-{key}.html", name, d["description"], body, current=key, jsonld=[service_ld(name, d["description"], f"{SITE}/service-{key}.html"), faq_ld, crumbs])
