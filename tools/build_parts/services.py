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


# 協業の流れ（不動産会社向けの「物件の宿向き診断」で、結果のあとに順番で見せる。media_tools.py）
TRIANGLES = {
    "partnership": dict(
        edges=[
            ("left", [("① 民泊に適した物件の選定・利回りの算出", "fwd")], False),
            ("bottom", [("② 説明会・メールマガジンでご案内し、販売", "fwd")], False),
            ("right", [("③ 運営をRIVIAへ", "fwd"), ("④ 家賃・収益をお返し", "rev")], False),
        ]),
}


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
            var pick = function (id, v) { var s = document.getElementById(id); if (!s || !v) return; for (var i = 0; i !== s.options.length; i++) if (s.options[i].value && s.options[i].value.indexOf(v) === 0) { s.selectedIndex = i; return; } };
            var place = document.getElementById('p-place');
            if (q && place && q.get('p_place') && !place.value) place.value = q.get('p_place');
            if (q) { pick('p-type', q.get('p_type')); pick('p-area', q.get('p_area')); pick('p-state', q.get('p_state')); }"""
    return f"""    <section class="cpage psend" id="send">
      <div class="container cpage__grid">
        <div class="cpage__head">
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
            <label for="p-message">詳しく <span class="opt">任意</span></label>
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
            <input type="tel" id="p-tel" name="tel" placeholder="03-1234-5678" autocomplete="tel" inputmode="tel" pattern="[0-9０-９+＋\\-－ー−‐‑–—―\\(\\)（） 　]{{10,}}" title="電話番号を数字で入力してください（例：03-1234-5678）">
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
    """事業内容の一覧ページ。メニューの「事業内容」と同じ名前の1ページを置き、4つの事業をその下の階層として見せる"""
    body = f"""{page_head("Service", "事業内容", '<span class="pc-only">宿泊施設の運営・開業と、WEBマーケティング支援。<br>2つの軸で、4つの事業を行っています。</span><span class="sp-only">宿の運営・開業と、WEBマーケティング支援。2つの軸で、4つの事業を行っています。</span>')}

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
         "合同会社RIVIA&CO.の事業内容です。空き家再生、宿泊施設の開業・運営支援、WEB集客支援、WEB採用支援の4つの事業を紹介します。",
         body, current="services", jsonld=ld)


# 集客のよくあるご質問のあとに置く、宿の方への案内（業種を問わないページなので、宿の記事は並べない）
def web_yado():
    return f'<div class="container wyado"><p>宿を運営している方には、<a href="{TOOL_URL["yado"]}" data-cta="check-service-marketing">運営中の宿の伸びしろ診断</a>もあります。</p></div>'


def service_page(key, name):
    d = SERVICE_DATA[key]
    body = index_story_sections(key, name, d["faq"], web_yado() if key == "marketing" else "") if key in WEB_MENU else estate_body(key, name)
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]
        ],
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "name": t, **({"item": f"{SITE}/{u}"} if u else {})} for t, u in
        [("事業内容", "services.html")] + ([(SERVICE_NAMES[SUB_SERVICES[key][0]], f"service-{SUB_SERVICES[key][0]}.html")] if key in SUB_SERVICES else []) + [(name, "")]]}
    page(f"service-{key}.html", name, d["description"], body, current=key, jsonld=[service_ld(name, d["description"], f"{SITE}/service-{key}.html"), faq_ld, crumbs])
