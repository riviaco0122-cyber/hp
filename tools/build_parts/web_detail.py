# -*- coding: utf-8 -*-
# build.py の一部：WEB集客・WEB採用の、メニューごとの詳しいページ（service-<キー>.html）の中身と描画。
# ホームページ・採用ホームページ・SNS広告のほかの9つの中身は web_detail_menus.py にある。単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。
#
# ページを足すとき：WEB_DETAIL にデータを足し、web_menu.py の同じメニューに href を足す。書いた項目の節だけが出る。
#   どのページも：parent（親の事業）・name・message・lead・description・photo・price・ask・cta・steps・faq
#   claim＝調査の数字で支える主張（1つ）。数字は web_survey.py から取る。支える数字がなければ書かない
#   見出し・節の並び・図や見本は web_short.py の WEB_SHORT と web_scenes.py に書く（文を足す前に、絵・写真・数字で見せられないかを考える）
#   広告・運用のページ：fit／unfit・does・examples（広告費ごとの例）／ホームページのページ：pages・spec・plans または included
#   does がなく fit があるページは、任せる中身と流れを1つの節にまとめる（steps の3つ目に、その段階ですることを書く）
#   nav（やりたいこと）を書くと、ヘッダーのメニュー・フッター・事業内容の一覧にも出る
# 料金は web_menu.py と同じ金額にする（手数料は広告費の20%・最低 月3万円、税別、1か月から）。

# ホームページのつくりと設定（会社のホームページ・採用ホームページで共通。人の決定 2026-12-23）
def site_spec(entry, form, fixes):
    return [
        ("デザイン", "整えた型をもとに、貴社に合わせて色・写真・見せ方を調整"),
        ("対応する端末", "パソコン、スマートフォン、タブレット"),
        ("問い合わせの方法", entry),
        ("フォーム", form),
        ("検索の基本設定", "ページの題と説明文、見出しの整理、正規URLの指定など"),
        ("安全と公開の設定", "通信の暗号化（SSL）、サイトマップ、robots.txt など"),
        ("アクセス解析", "Googleアナリティクスとサーチコンソールの初期設定"),
        ("公開前の確認", "主な端末とブラウザでの表示、リンク、フォームの動作"),
        ("修正", fixes),
    ]


SITE_CARE = "公開の維持、不具合の対応、文章や写真の差し替え（月1回、30分まで）。"
# 解約は1週間前までの申し出（人の決定 2026-12-24）。違約金・日割りは、決まるまで書かない
SITE_FAQ_CONTRACT = [
    ("解約した場合、ホームページはどうなりますか？", "ページのデータをお渡しし、当社による公開の維持と更新を終了します。別のサーバーへの移転をご希望の場合は、別途お見積もりします。"),
]


_AD_PRICE = [("手数料", "広告費の20", "%"), ("最低", "月3", "万円")]
_AD_EXAMPLES = [(10, 3, 13), (20, 4, 24), (30, 6, 36)]
# 広告の3ページ（web_detail_menus.py にもある）で共通の、代表2名の経歴（どちらがどのサービスを担当するかは書かない）
_AD_PEOPLE = [("石原 佑真", "リクルートの新規事業開発室で事業の立ち上げに従事し、その後も新規事業の推進と組織の拡大に携わりました。"), ("片井 進太", "静岡県庁で地域課題の解決に取り組み、データ分析にも従事しました。")]

WEB_DETAIL = {
    "website": dict(
        whom="ホームページからの問い合わせを増やしたい企業さまへ",
        lead="顧客が検討する順に情報を構成し、6つのページを制作します。契約の前に、無料の見本で完成イメージをご確認いただけます。",
        people=[("石原 佑真", "リクルートの新規事業開発室で事業の立ち上げを経験し、サイバーセキュリティの会社などでも新規事業に携わりました。")],
        case=["reform"],
        parent="marketing", name="ホームページ制作", service="ホームページ制作", nav="ホームページをつくりたい",
        title="ホームページ制作（5万円から・3つのプラン）",
        ask="見本を確認してから、|ご契約を判断いただけます。",
        cta="無料の見本で、|ご確認ください。",
        message="比較検討で選ばれ、|問い合わせを生む|ホームページ。",
        description="地方の会社・お店のホームページ制作。会社紹介や問い合わせなど6つのページが揃って5万円から、公開後の保守・運用は月5,000円からです。必要な機能に合わせて3つのプランから選べます。",
        # プランは機能で分ける（人の決定 2026-12-23。ページ数では分けない）。構造化データもここから読む。比較表の行は web_page_site.py の hp_plans
        plans=[
            dict(name="基本プラン", catch="会社のホームページに必要な内容を備える", fit="会社の情報を、|正確に伝えたい",
                 price=[("新規制作", "5", "万円"), ("保守・運用", "月5,000", "円")],
                 spec=[("ページ", "6ページ"), ("文章の作成", "ご提供資料をもとに|当社が整える"), ("公開後の更新", "月1回、当社で差し替え"), ("フォーム", "1つ"), ("追加の機能", "―"), ("修正", "2回まで")]),
            dict(name="標準プラン", rec=True, catch="自社で情報を発信し、問い合わせを増やす", fit="問い合わせを増やし、|自社でも発信したい",
                 price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")],
                 spec=[("ページ", "6ページ"), ("文章の作成", "ヒアリングをもとに|当社が作成"), ("公開後の更新", "月1回、当社で差し替え。|お知らせと実績は|貴社でも更新"), ("フォーム", "2つ|（見積もり依頼など）"), ("追加の機能", "―"), ("修正", "3回まで")]),
            dict(name="機能追加プラン", catch="予約や販売まで、ホームページで受け付ける", fit="予約や販売を、|ホームページで受けたい",
                 price=[("新規制作", "20", "万円〜"), ("保守・運用", "月1", "万円〜")],
                 spec=[("ページ", "6ページ"), ("文章の作成", "ヒアリングをもとに|当社が作成"), ("公開後の更新", "月1回、当社で差し替え。|お知らせと実績は|貴社でも更新"), ("フォーム", "2つ|（見積もり依頼など）"), ("追加の機能", "予約、ネット販売、|外国語、会員ページから|必要なもの"), ("修正", "3回まで")]),
        ],
        spec_title="全プラン共通の仕様",
        spec=site_spec("電話、メール、問い合わせフォーム", "入力・確認・完了の画面と、送信のお知らせメール", "デザインと内容の修正は、基本プラン2回、標準プラン・機能追加プラン3回まで"),
        common=[
            ("ご用意いただくもの", "会社の資料と写真。会社案内や、現在のホームページでも承ります。公開前に、内容のご確認をお願いします。"),
            ("別途お見積もりする内容", "標準の6ページとプランの機能に含まれないページ・機能、撮影、ドメイン代、予約・決済サービスの利用料などの実費。"),
            ("含まれない内容", "記事の制作など、公開後も継続する検索対策。SEO対策で承ります。"),
        ],
        next=["map", "seo", "sns-ads"],
        faq=[
            ("基本プランの5万円には、何が含まれますか？", "6ページの制作、問い合わせフォーム、検索とアクセス解析の基本設定、公開前の修正2回が含まれます。公開後の保守・運用は、月5,000円です。"),
            ("型をもとに制作すると、他社と似たページになりませんか？", "掲載する内容は、貴社の資料やヒアリングをもとに決定します。色・写真・見せ方も、貴社に合わせて調整します。"),
            ("公開までの期間はどのくらいですか？", "2週間〜1か月ほどです。取材や機能の追加がある場合は、2〜3か月ほどかかります。"),
            ("文章や写真がなくても依頼できますか？", "基本プランでは、貴社の資料をもとに文章を整えます。資料がない場合は、ヒアリングをもとに文章を作成する標準プランをご利用ください。撮影は別途お見積もりのうえ、提携するカメラマンが伺います。"),
            ("公開後の更新は、自社で行う必要がありますか？", "必要ありません。掲載する文章や写真をお送りいただければ、月1回、30分までの範囲で当社が差し替えます。標準プランと機能追加プランでは、お知らせと実績を貴社でも更新できます。"),
            ("契約後に、上位のプランへ変更できますか？", "変更できます。追加する機能について、事前にお見積もりを提出します。"),
            ("検索結果の上位に表示されますか？", "順位は保証しておりません。検索に必要な基本設定は、すべてのプランに含まれます。記事制作などの継続的な対策は、SEO対策で承ります。"),
            *SITE_FAQ_CONTRACT,
        ],
    ),
    "recruit-site": dict(
        whom="条件以外の理由でも選ばれる採用を目指す企業さまへ",
        parent="recruit", name="採用ホームページ制作", service="採用ホームページ制作",
        title="採用ホームページ制作（10万円・月5,000円）",
        ask="見本を確認してから、|ご契約を判断いただけます。",
        cta="採用の課題を、|お聞かせください。",
        message="自社に合う|優秀な人材を|採用するための|ホームページ。",
        lead="来てほしい人が応募を決めるまでの疑問に、6つのページで回答します。会社のホームページがない場合も、採用ホームページのみで承ります。",
        description="地方企業の採用ホームページ制作。仕事紹介や募集要項、応募フォームなど6ページで10万円、公開後の保守・運用は月5,000円です。契約前に、無料の見本をご確認いただけます。",
        price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")],
        fee_title="6ページの制作と、|公開後の保守の料金",
        fee_items=[["6つのページの制作と公開", "ヒアリングをもとにした|文章の作成", "応募フォーム1つ", "公開前の修正3回まで"],
                   ["公開の維持", "不具合の対応", "文章や写真の差し替え|（月1回、30分まで）"]],
        included=[
            ("新規制作に含むもの", "6つのページの制作と公開。文章は、ヒアリングをもとに当社が作成します。"),
            ("保守・運用に含むもの", SITE_CARE),
            ("ご用意いただくもの", "仕事の内容と職場の様子のヒアリングへのご協力と、写真。公開前に、内容のご確認をお願いします。"),
            ("別途お見積もりする内容", "撮影、ドメイン代などの実費。"),
        ],
        spec_title="仕様",
        spec=site_spec("電話、メール、応募フォーム", "入力・確認・完了の画面と、送信のお知らせメール。プライバシーポリシーも含みます。", "デザインと内容の修正は3回まで"),
        next=["plan", "jobads", "rpo"],
        faq=[
            ("会社のホームページがなくても依頼できますか？", "依頼できます。採用ホームページのみで制作します。"),
            ("文章や写真がなくても依頼できますか？", "文章は、ヒアリングをもとに当社が作成します。撮影は別途お見積もりのうえ、提携するカメラマンが伺います。"),
            ("会社のホームページに、採用のページを追加する場合との違いは何ですか？", "募集要項のみを掲載する場合は、1ページの追加で足りることもあります。仕事の流れや働く人まで紹介する場合は、顧客向けの案内と分けられる、採用専用のホームページが適しています。"),
            ("大変なことを掲載すると、応募が減りませんか？", "応募の数が減る可能性はあります。一方で、入社後の期待とのずれを減らすことにつながります。掲載する内容と表現は、貴社にご確認いただいて決定します。"),
            ("公開までの期間はどのくらいですか？", "2週間〜1か月ほどです。取材や機能の追加がある場合は、2〜3か月ほどかかります。"),
            ("入社後の定着についても相談できますか？", "入社後の受け入れ方は、採用戦略・計画づくりで承ります。採用ホームページと合わせてご相談いただけます。"),
            *SITE_FAQ_CONTRACT,
        ],
    ),
    "sns-ads": dict(  # 文体は法人向け。冒頭から比較表までは web_page_ads.py
        whom="地域での認知を高めたい企業さまへ", term="配信の開始までの期間は",
        please="写真や動画のご提供と、配信前の広告のご確認をお願いしています。素材がない場合は、撮影から承ります。",
        people=_AD_PEOPLE,
        parent="marketing", name="SNS広告", service="SNS広告の運用",
        message="まだ貴社を知らない|見込み顧客に、|必要性を届ける。",
        lead="興味関心と来訪データで配信対象を設計し、複数の訴求を検証します。広告の制作から配信、毎月の改善まで承ります。",
        description="地域企業のSNS広告の運用を支援します。InstagramやFacebookなどの広告の制作から配信、毎月の報告と改善まで行います。手数料は広告費の20%（最低 月3万円）、最低契約期間は1か月です。",
        ask="広告費の目安から、|ご相談いただけます。",
        cta="認知を広げたい相手を、|お聞かせください。",
        title="SNS広告の運用（手数料は広告費の20%）",
        unfit="「水漏れ 修理」のように、緊急性の高い検索から問い合わせを獲得する場合は、検索広告が適しています。ご相談時に、適した方法をご案内します。",
        price=_AD_PRICE, examples=_AD_EXAMPLES,
        fee_title="広告費と、|手数料",
        included=[("手数料に含まれる内容", "配信対象と予算の設計、画像と文章の作成、配信の設定、毎月の報告と改善。"), ("解約後のアカウント", "広告のアカウントは、解約後も貴社でそのままご利用いただけます。")],
        next=["sns", "search-ads", "website"],
        faq=[
            ("広告費はいくら必要ですか？", "配信する地域の広さと目的により変動します。ご相談時に目安をご提示し、ご承認いただいた予算の範囲で配信します。"),
            ("SNSのアカウントがなくても依頼できますか？", "承ります。広告の配信に必要なアカウントの準備から対応します。"),
            ("SNS広告は、若年層以外にも届きますか？", "年齢や関心を指定して配信できます。当社が支援した整体院では、40代〜60代の方もInstagramを見て来院されました。対象の年代と地域を伺い、ほかの方法が適している場合は、理由とともにお伝えします。"),
            ("問い合わせの増加は保証されますか？", "成果の保証はいたしかねます。毎月の結果をもとに、増額・継続・停止の判断をご提案します。"),
            ("採用の広告も依頼できますか？", "承ります。求職者に向けた広告は、採用支援の「求人広告・SNS採用広告」をご利用ください。"),
        ],
    ),
}


# ---------------------------------------------------------------- 描画


def dl_rows(items):
    return "".join(f"<div><dt>{lines_html(t) if "|" in t else e(t)}</dt><dd>{lines_html(x) if "|" in x else e(x)}</dd></div>" for t, x in items)


# 文の中のメニュー名 → 詳しいページ（長い言葉から順に当てる）
_MENU_WORDS = [("広告を見た人が開くページの制作", "website"), ("求人広告・SNS採用広告", "recruit-ads"), ("採用ホームページ", "recruit-site"), ("採用代行", "recruit-rpo"), ("ホームページ制作", "website"),
               ("SEO対策", "seo"), ("検索広告", "search-ads"), ("SNS広告", "sns-ads"), ("SNS運用", "sns"), ("求人広告", "recruit-ads")]


def menu_links(text, own):
    """文の中のメニュー名を、そのページへのリンクにする（同じ名前は最初の1つだけ）"""
    urls, seen = dict(_MENU_WORDS), set()
    def one(m):
        k = urls[m.group(0)]
        if k == own or k in seen:
            return m.group(0)
        seen.add(k)
        return f'<a href="service-{k}.html">{m.group(0)}</a>'
    return re.sub("|".join(w for w, _ in _MENU_WORDS), one, e(text))


def scope_table(heads, rows):
    """作業の項目を縦、料金の区分を横に並べ、どちらに入るかを見せる表"""
    cell = lambda v: '<td class="is-none"><span class="visually-hidden">含まない</span>—</td>' if not v else f'<td>{"<i></i><span class=\'visually-hidden\'>含む</span>" if v is True else lines_html(v)}</td>'
    head = "".join(f'<th scope="col">{e(t)}<small>{e(x)}</small></th>' for t, x in heads)
    body = "".join(f'<tr><th scope="row">{e(r[0])}</th>{"".join(cell(v) for v in r[1:])}</tr>' for r in rows)
    return f'          <table class="wscope"><thead><tr><th scope="col"><span class="visually-hidden">作業</span></th>{head}</tr></thead><tbody>{body}</tbody></table>\n'


def plan_cards(plans):
    """プランの比較：同じ軸（文章・更新・機能・修正）を同じ高さに並べる。スマホは1プランずつ詰めて縦に"""
    def year(p):
        make, care, tail = first_year(p)
        return f'<p class="wplan__year"><span>1年目の合計</span><b>{make + care}</b>万円{tail}</p>'
    cols = "\n".join(f"""          <li class="wplan{" wplan--rec" if p.get("rec") else ""}">
            <h3 class="wplan__name">{e(p["name"])}{'<span class="wplan__rec">おすすめ</span>' if p.get("rec") else ""}</h3>
            <p class="wplan__catch">{e(p["catch"])}</p>
            <p class="wfee__price">{"".join(price_num(*x) for x in p["price"])}</p>
            {year(p)}
            <dl class="wplan__spec">{dl_rows(p["spec"] + [("向いている会社", p["fit"])])}</dl>
          </li>""" for p in plans)
    return f'        <ol class="wplans reveal">\n{cols}\n        </ol>'


def detail_offers(d, url):
    """構造化データの Offer。「〜」の付く金額は最低価格として書く"""
    def offer(name, price, key="price", **extra):
        spec = {"@type": "UnitPriceSpecification" if extra else "PriceSpecification", key: price, "priceCurrency": "JPY", "valueAddedTaxIncluded": False, **extra}
        return {"@type": "Offer", "name": name, "url": url, "priceSpecification": spec}
    if "examples" in d:
        return [offer("手数料（広告費の20%・最低 月3万円）", "30000", "minPrice", unitCode="MON")]
    out = []
    for p in d.get("plans") or [d]:
        for label, num, unit in p["price"]:
            yen = int(re.sub(r"\D", "", num)) * (10000 if "万" in unit else 1)
            monthly = num.startswith("月")
            out.append(offer(f"{p['name']}：{label}{'（月額）' if monthly else ''}", str(yen), "minPrice" if "〜" in unit else "price",
                             **({"unitCode": "MON"} if monthly else {})))
    return out


def detail_page(key):
    """節の並びと中身は web_short.py。ここは題・説明・構造化データだけ"""
    d = WEB_DETAIL[key]
    url = f"{SITE}/service-{key}.html"
    parent = d["parent"]
    pname = dict(SERVICES)[parent]
    ld = [
        service_ld(d["name"], d["description"], url, serviceType=d["service"], offers=detail_offers(d, url + "#price")),
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "name": "事業内容", "item": f"{SITE}/services.html"},
            {"@type": "ListItem", "name": pname, "item": f"{SITE}/service-{parent}.html"},
            {"@type": "ListItem", "name": d["name"]}]},
    ]
    page(f"service-{key}.html", d["title"], d["description"], short_detail_sections(key), current=key, jsonld=ld)
