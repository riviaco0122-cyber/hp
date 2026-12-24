# -*- coding: utf-8 -*-
# build.py の一部：WEB集客・WEB採用の、メニューごとの詳しいページ（service-<キー>.html）の中身と描画。
# ホームページ・採用ホームページ・SNS広告のほかの9つの中身は web_detail_menus.py にある。単独では動かない。build.py が決まった順番で読み込み、1つのファイルとして実行する。
#
# ページを足すとき：WEB_DETAIL にデータを足し、web_menu.py の同じメニューに href を足す。書いた項目の節だけが出る。
#   どのページも：parent（親の事業）・name・message・lead・description・photo・price・ask・cta・steps・faq
#   claim＝このページで納得してほしい主張（1つ）と、その根拠。kind は proof（調査の数字）／vs（近いメニューとの比べ方）／order（順番の図）／span（日数の帯）。
#     数字は主張を支えるものだけを web_survey.py から取る。支える数字がなければ、グラフを足さずに vs か order で答える（design-guide「データは主張の根拠として…」）
#   広告・運用のページ：fit／unfit・does・examples（広告費ごとの例）／ホームページのページ：pages・spec・plans または included
#   does がなく fit があるページは、任せる中身と流れを1つの節にまとめる（steps の3つ目に、その段階ですることを書く）
#   nav（やりたいこと）を書くと、ヘッダーのメニュー・フッター・事業内容の一覧にも出る
# 料金は web_menu.py と同じ金額にする（手数料は広告費の20%・最低 月3万円、税別、1か月から）。

# ホームページのつくりと設定（会社のホームページ・採用ホームページで共通。人の決定 2026-12-23）
def site_spec(entry, form, fixes):
    return [
        ("デザイン", "整えた型をもとに、会社に合わせて色・写真・見せ方を調整"),
        ("対応する画面", "パソコン、スマートフォン、タブレット"),
        ("メニュー", "ページ上部・下部の案内とメニュー"),
        ("問い合わせへの|入り口", entry),
        ("フォーム", form),
        ("検索の基本設定", "ページの題と説明文、見出しの整理、正規URLの指定など"),
        ("安全と公開の設定", "通信の暗号化（SSL）、サイトマップ、robots.txt など"),
        ("アクセス数の計測", "Googleアナリティクスとサーチコンソールの初期設定"),
        ("SNS", "お使いのアカウントへのリンク"),
        ("公開前の確認", "主な端末とブラウザでの表示、リンク、フォームの動作"),
        ("公開", "公開の作業と、公開後の表示の確認"),
        ("修正", fixes),
    ]


SITE_CARE = "公開の維持、不具合の対応、文字や写真の差し替え（月1回・30分まで）。"
# 解約は1週間前までの申し出（人の決定 2026-12-24）。違約金・日割りは、決まるまで書かない
SITE_FAQ_CONTRACT = [
    ("契約期間の決まりはありますか？", WEB_CONTRACT_NOTE),
    ("解約したら、ホームページはどうなりますか？", "ページのデータをお渡しし、公開の維持と更新はそこで終わります。別のサーバーへの設置もご希望の場合は、別に見積もりをお出しします。"),
]

AD_BUDGET = "広告費の目安は、相談のときにお伝えします。決めた予算の範囲で配信します。"

# 近い2つのメニューの比べ方（どちらのページにも同じ表を出し、自分の列に色を敷く）。中身は、それぞれのページの fit・unfit・faq と同じ範囲
WEB_VS = {
    "search": dict(menus=["search-ads", "seo"], rows=[
        ("出る場所", "検索結果の広告の枠", "広告ではない検索結果"),
        ("続き方", "費用をかけている間、出る", "公開した記事は、そのまま残る"),
        ("向いているとき", "早く問い合わせや予約を増やしたい", "長く問い合わせを得たい"),
        ("気をつけること", "広告を見た人が開くページが必要", "見つかるまで、数か月は見ておく"),
    ]),
    "sns": dict(menus=["sns-ads", "sns"], rows=[
        ("見てもらう相手", "まだつながりのない人", "アカウントを見てくれる人"),
        ("すること", "費用をかけて、広告を出す", "会社や店の様子を、投稿し続ける"),
        ("向いているとき", "短い期間で、多くの人に知ってもらいたい", "お客様と、長くお付き合いしたい"),
    ]),
}

WEB_DETAIL = {
    "website": dict(
        case=["reform"],
        parent="marketing", name="ホームページ制作", service="ホームページ制作", nav="ホームページをつくりたい",
        title="ホームページ制作（5万円から・3つのプラン）",
        claim=dict(kind="proof", title="お店を選ぶ前に、|ホームページで|確かめる人がいます", text="気になる飲食店を調べるとき、店のホームページは、口コミのサイトとほぼ同じくらい使われています。見に来た人に、何の会社か、どう連絡すればよいかが伝わるページをつくります。",
                   proof=[("店のホームページ", survey_value("website", "店のホームページ"), "％"), ("口コミのサイト", survey_value("website", "口コミのサイト"), "％")],
                   note=WEB_SURVEY["website"]["note"], src=[survey_source("website")]),
        ask="どのプランが合うか迷うときは、|そのままご相談ください。", cta="どんなページにするか、一緒に決めます。",
        photo=("u-laptop-notepad", "ノートパソコンと、書き込む前のノートを開いた机", 1920, 1440, "40% 50%"),
        message="ホームページを、|5万円から。",
        lead="会社に必要な6つのページを、5万円から。予約や販売の機能も足せます。制作から公開後まで引き受けます。",
        description="地方の会社・お店のホームページ制作。会社紹介や問い合わせなど6つのページがそろって5万円から、公開後の保守・運用は月5,000円からです。必要な機能に合わせて3つのプランから選べます。",
        pages_title="どのプランにも入る、|6つのページ",
        pages=[
            ("トップページ", "会社の概要、サービス、強み、問い合わせへの入り口。実績や事例は、素材があれば載せます。"),
            ("事業・サービス紹介", "何を、どんなお客様に提供しているか。内容と、選ぶ決め手になる点を伝えます。"),
            ("会社概要・代表紹介", "所在地、設立、代表者、企業理念など。"),
            ("お問い合わせ", "入力・確認・完了の画面と、送信のお知らせメール。個人情報の取り扱いへの案内も入れます。"),
            ("よくある質問", "料金、対応範囲、依頼の流れなど、5問まで。"),
            ("プライバシーポリシー", "文面はご提供いただくか、ひな形をご確認いただいて載せます。"),
        ],
        spec_title="どのプランにも入る、つくりと設定",
        spec=site_spec("電話、メール、問い合わせフォーム", "標準の問い合わせフォーム1つ", "デザインと内容の修正は、基本プラン2回、標準・機能追加プラン3回まで"),
        # プランは機能で分ける（人の決定 2026-12-23。ページ数では分けない）。spec＝比べる軸。ld は構造化データ用の (新規制作, 月額)
        plans_title="機能で選ぶ、|3つのプラン",
        plans=[
            dict(name="基本プラン", catch="会社のホームページに必要なものを、ひと通り", fit="まずは、基本のホームページを持ちたい",
                 price=[("新規制作", "5", "万円"), ("保守・運用", "月5,000", "円")],
                 spec=[("文章", "いただいた資料をもとに整える"), ("更新", "月1回、当社で差し替え"),
                       ("機能", "問い合わせフォーム"), ("修正", "2回まで")]),
            dict(name="標準プラン", rec=True, catch="自社で発信し、問い合わせを増やす", fit="問い合わせを増やしたい",
                 price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")],
                 spec=[("文章", "聞き取りをもとに作成"), ("更新", "お知らせと実績を、自社でも更新できる"),
                       ("機能", "基本の内容に加えて、目的別のフォームをもう1つ（見積もり依頼・資料請求など）"), ("修正", "3回まで")]),
            dict(name="機能追加プラン", catch="予約や販売まで、ホームページで受ける", fit="電話や手作業を減らしたい",
                 price=[("新規制作", "20", "万円〜"), ("保守・運用", "月1", "万円〜")],
                 spec=[("文章", "聞き取りをもとに作成"), ("更新", "お知らせと実績を、自社でも更新できる"),
                       ("機能", "標準の内容に加えて、|予約・ネット販売・|外国語・会員ページから|必要なものを追加"), ("修正", "3回まで")]),
        ],
        common=[
            ("毎月の保守・運用に含むもの（全プラン共通）", SITE_CARE),
            ("別に見積もるもの", "標準の6ページとプランの機能にないページ・機能、撮影、ドメイン代や予約・決済サービスの利用料などの実費。"),
            ("ご用意いただくもの", "会社の資料と写真。パンフレットや今あるホームページでも構いません。"),
        ],
        other=("採用ホームページは、|別のプランがあります", "recruit", "site"),  # 表に混ぜず、下で案内する別のメニュー
        points_title="見本を見てから、|頼むかどうかを|決められます",
        points=[
            ("見本を先に見る", "制作を決める前に、見本のページをお見せします。仕上がりを見てから、頼むかどうかを決めてください。"),
            ("公開後も任せられる", "文字や写真の差し替えも、不具合の対応も、毎月の保守・運用の中で行います。"),
            ("費用を抑えられる", "制作の作業にAIを使い、手間を減らしています。内容の確認と仕上げは人が行います。"),
        ],
        steps_title="公開までの流れ",
        steps=[
            ("相談", "載せたいことと、問い合わせや予約など、増やしたいことを伺います。"),
            ("見本の確認", "見本のページをお見せします。ここで頼むかどうかを決められます。"),
            ("制作・修正", "文章と写真を入れて仕上げます。修正の回数はプランごとに決まっています。"),
            ("公開・管理", "公開したあとは、毎月の保守・運用に移ります。"),
        ],
        next_title="公開したあと、|見つけてもらうために",
        next_text="ホームページは、公開しただけでは見つけてもらえないことがあります。必要になったら、地図・検索・広告を足せます。",
        next=["map", "seo", "search-ads", "sns-ads"],
        faq=[
            ("5万円で、どこまでつくれますか？", "トップページ、事業・サービス紹介、会社概要・代表紹介、お問い合わせ、よくある質問、プライバシーポリシーの6つのページがそろいます。"),
            ("今あるホームページのつくり直しも頼めますか？", "はい。今の文章や写真を活かしてつくり直せます。引き継ぐページが多い場合は、先に見積もりをお出しします。"),
            ("文章や写真がなくても頼めますか？", "文章は、会社の資料があればこちらで整えます。資料がない場合は、お話を伺って文章をつくる標準プランがあります。撮影は別の見積もりで、提携するカメラマンが伺います。"),
            ("あとから上のプランに変えられますか？", "はい。必要な機能を足す形で、先に見積もりをお出しします。"),
            ("パソコンが苦手でも大丈夫ですか？", "はい。差し替えたい文章や写真を送っていただければ、こちらで更新します。"),
            ("AIでつくると、ほかの会社と似たページになりませんか？", "載せる内容は、会社ごとに伺ってから決めます。AIは作業を早めるために使い、内容の確認と仕上げは人が行います。"),
            *SITE_FAQ_CONTRACT,
            ("検索で上位に出ますか？", "順位はお約束できません。検索のための基本の設定は、どのプランにも入っています。記事を増やすなどの継続した対策は、SEO対策のメニューで承ります。"),
        ],
    ),
    "recruit-site": dict(
        case=["ryokan"],
        parent="recruit", name="採用ホームページ制作", service="採用ホームページ制作",
        title="採用ホームページ制作（10万円・月5,000円）",
        claim=dict(kind="proof", title="応募を考えるときに、|会社のページが|見られています", text="アルバイトを探す人の{0}%が、会社のホームページや採用サイトを見ています。そのときに、仕事の中身と職場の様子が分かるページを用意します。".format(survey_value("recruit-site", "見る")),
                   proof=[("応募を考えるとき", survey_value("recruit-site", "応募を考えるとき"), "％"), ("面接の準備をするとき", survey_value("recruit-site", "面接の準備をするとき"), "％", "sub"), ("採用が決まったあと", survey_value("recruit-site", "採用が決まったあと"), "％", "sub")],
                   note=WEB_SURVEY["recruit-site"]["note"], src=[survey_source("recruit-site")]),
        ask="写真や文章がなくても、|そのままご相談ください。", cta="どんな人に来てほしいか、お聞かせください。",
        photo=("b-kitchen-breakfast", "窓のある台所で、並んで手を動かす二人", 1672, 941, "50% 50%"),
        message="仕事と職場が伝わる、|採用専用のホームページ。",
        lead="仕事の中身、職場の様子、募集要項、応募フォームまで、6つのページにまとめます。会社のホームページがなくても、採用ホームページだけで頼めます。",
        description="地方の会社の採用ホームページ制作。仕事紹介や募集要項、応募フォームなど6つのページがそろって10万円、公開後の保守・運用は月5,000円です。会社のホームページがなくても頼めます。",
        pages_title="採用に必要な、|6つのページ",
        pages_lead="求人サイトの掲載が終わったあとも残り、仕事の中身を詳しく伝えられます。",
        pages=[
            ("トップページ", "どんな人に来てほしいか、会社の魅力、応募への入り口。"),
            ("仕事紹介", "仕事の内容、1日の流れ。"),
            ("働く人・職場の紹介", "社員の声や職場の写真は、素材があれば載せます。"),
            ("募集要項", "給与、勤務時間、休日、選考の流れ。"),
            ("よくある質問", "5問まで。"),
            ("応募フォーム", "入力・確認・完了の画面と、送信のお知らせメール。個人情報の取り扱いへの案内と、プライバシーポリシーも入れます。"),
        ],
        spec_title="つくりと設定",
        spec=site_spec("電話、メール、応募フォーム", "応募フォーム1つ", "デザインと内容の修正は3回まで"),
        price=[("新規制作", "10", "万円"), ("保守・運用", "月5,000", "円")], year="制作費と、保守・運用12か月分",
        fee_title="料金と、|含むもの",
        included=[
            ("新規制作に含むもの", "6つのページの制作と公開の作業。文章は、聞き取りをもとに当社でつくります。修正は3回まで。"),
            ("保守・運用に含むもの", SITE_CARE),
            ("別に見積もるもの", "撮影、ドメイン代などの実費。"),
        ],
        steps_title="公開までの流れ",
        steps=[
            ("相談", "どんな人に来てほしいかと、今の募集の様子を伺います。"),
            ("聞き取り", "仕事の内容や職場の様子を伺い、文章をつくります。"),
            ("制作・修正", "文章と写真を入れて仕上げます。修正は3回までです。"),
            ("公開・管理", "公開したあとは、毎月の保守・運用に移ります。"),
        ],
        faq=[
            ("会社のホームページがなくても頼めますか？", "はい。採用ホームページだけで頼めます。"),
            ("文章や写真がなくても頼めますか？", "はい。文章は、お話を伺ってこちらでつくります。撮影は別の見積もりで、提携するカメラマンが伺います。"),
            ("求人サイトに出すのと何が違うのですか？", "求人サイトは、掲載している間だけ募集を見てもらえます。自社の採用ホームページは、掲載が終わったあとも残り、仕事の中身を詳しく伝えられます。求人サイトも、必要に応じて組み合わせて使います。"),
            *SITE_FAQ_CONTRACT,
        ],
    ),
    "sns-ads": dict(
        case=["seitai", "kengakukai"],
        parent="marketing", name="SNS広告", service="SNS広告の運用",
        message="地域の人に、|SNSで知ってもらう。",
        lead="InstagramやFacebookなどの広告を、広告づくりから配信、毎月の見直しまで引き受けます。",
        description="地方の会社・お店のSNS広告運用。InstagramやFacebookなどの広告づくりから配信、毎月の報告と見直しまで行います。手数料は広告費の20%（最低 月3万円）、1か月から契約できます。",
        claim=dict(kind="vs", vs="sns", title="まだ御社を知らない人に|見てもらうための|広告です", text="地域や年齢などから、広告を見せる相手を絞ります。お持ちの写真や動画をもとに、画像と文章もこちらでつくります。"),
        ask="どのメニューが合うか迷うときは、|そのままご相談ください。", cta="だれに知ってほしいか、お聞かせください。",
        photo=("u-phone-travel", "スマートフォンで、海辺のまちを撮る手元", 1920, 1281, "50% 50%"),
        title="SNS広告の運用（手数料は広告費の20%）",
        fit_title="こんなときに向いています",
        fit=["まだ会社やお店を知らない人に、存在を知らせたい", "写真や動画で魅力が伝わる商品・サービスがある", "イベントや新しいサービスを、地域の人に知らせたい"],
        unfit="「水漏れ 修理」のように、困ってすぐ検索する人を集めたいときは、検索広告のほうが向いています。どちらがよいかは、相談のときにお伝えします。",
        does_title="見せる相手を決めて、|広告をつくり、|配信します",
        does=[
            ("見せる相手を決める", "地域や年齢などから、広告を見せる相手を絞ります。"),
            ("広告をつくる", "お持ちの写真や動画をもとに、画像と文章をつくります。"),
            ("配信する", "予算の範囲で広告を出し、結果を見ながら調整します。"),
            ("毎月、報告する", "使った金額、見られた回数、問い合わせの数と、次に変えることをお伝えします。"),
        ],
        price=[("手数料", "広告費の20", "%"), ("最低", "月3", "万円")],
        # 広告費, 手数料, 合計（万円）。手数料は20%と月3万円の高いほう
        examples=[(10, 3, 13), (20, 4, 24), (30, 6, 36)],
        fee_title="広告費と、|手数料",
        budget=AD_BUDGET,
        extra="広告費はSNSの運営会社に支払う実費です。撮影が必要な場合は、別に見積もりをお出しします。",
        steps_title="画像と文章を確かめていただいてから、|配信します",
        steps=[
            ("相談", "知ってほしいことと、来てほしいお客様を伺います。"),
            ("計画と見積もり", "広告を見せる相手、内容、予算をまとめてお出しします。"),
            ("広告づくり", "画像と文章を確かめていただいてから、配信の準備をします。"),
            ("配信・見直し", "配信を始め、毎月の結果をもとに見直します。"),
        ],
        faq=[
            ("広告費はいくら必要ですか？", "地域の広さや目的によって変わります。相談のときに目安をお伝えし、決めた予算の範囲で配信します。"),
            ("SNSのアカウントがなくても頼めますか？", "はい。広告に必要なアカウントの準備からお手伝いします。"),
            ("SNS運用とは何が違いますか？", "SNS広告は、費用をかけて、まだつながりのない人に見てもらう方法です。SNS運用は、会社のアカウントで投稿を続け、見てくれる人に会社や店の様子を伝えます。"),
            ("必ず問い合わせは増えますか？", "成果のお約束はできません。毎月の結果をお見せし、続けるか、変えるか、止めるかを一緒に決めます。"),
            ("契約期間の決まりはありますか？", "1か月から契約できます。"),
            ("採用の広告も頼めますか？", "はい。働く人を集める広告は、採用支援の「求人広告・SNS採用広告」で承ります。"),
        ],
    ),
}


# ---------------------------------------------------------------- 描画
def page_rows(pages):
    """ホームページに入るページの一覧（番号・名前・載せるもの）"""
    rows = "\n".join(f'            <li><b class="wpages__name">{e(t)}</b><span class="wpages__text">{e(x)}</span></li>' for t, x in pages)
    return f'          <ol class="wpages">\n{rows}\n          </ol>'


def dl_rows(items):
    return "".join(f"<div><dt>{lines_html(t) if "|" in t else e(t)}</dt><dd>{lines_html(x) if "|" in x else e(x)}</dd></div>" for t, x in items)


def detail_section(sid, title, body, soft=False, split=False, lead=""):
    """見出し＋中身の節。split は PC で左に見出し・右に中身"""
    return f"""    <section class="section{" section--soft" if soft else ""}" id="{sid}">
      <div class="container{" wworry" if split else ""}">
        <div class="section-head reveal">
          <h2 class="section-title">{lines_html(title)}</h2>{lead}
        </div>
{body}
      </div>
    </section>"""


# 文の中のメニュー名 → 詳しいページ（長い言葉から順に当てる）
_MENU_WORDS = [("広告を見た人が開くページの制作", "website"), ("求人広告・SNS採用広告", "recruit-ads"), ("採用ホームページ", "recruit-site"), ("ホームページ制作", "website"),
               ("SEO対策", "seo"), ("検索広告", "search-ads"), ("SNS広告", "sns-ads"), ("求人原稿", "recruit-copy"), ("求人広告", "recruit-ads")]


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


def fit_section(d, key):
    """向いているとき（3つを横に）と、向いていないとき。向いていないときも、同じ大きさの文字で正直に書く"""
    rows = [("向いていないとき", menu_links(d["unfit"], key))] + ([(e(d["fit_plus"][0]), e(d["fit_plus"][1]))] if "fit_plus" in d else [])
    return f"""    <section class="section section--soft wfit" id="fit">
      <div class="container reveal">
        <h2 class="section-title">{lines_html(d["fit_title"])}</h2>
        <ul class="wfit__list">{"".join(f"<li>{e(x)}</li>" for x in d["fit"])}</ul>
        <dl class="wfit__not">{"".join(f"<div><dt>{t}</dt><dd>{x}</dd></div>" for t, x in rows)}</dl>
      </div>
    </section>"""


def vs_table(key, own):
    v = WEB_VS[key]
    on = [' class="is-on"' if k == own else "" for k in v["menus"]]
    names = [lines_html(WEB_DETAIL[k]["name"].replace("・", "・|")) for k in v["menus"]]
    head = "".join(f'<th scope="col"{c}>{n if c else f"""<a href="service-{k}.html">{n}</a>"""}</th>' for k, n, c in zip(v["menus"], names, on))
    rows = "".join(f'<tr><th scope="row">{e(t)}</th>{"".join(f"<td{c}>{e(x)}</td>" for x, c in zip(xs, on))}</tr>' for t, *xs in v["rows"])
    return f'<table class="wvs"><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table>'


def span_band(c, key):
    """日数の帯：幅は日数の割合。当社の受け持ちを濃く塗り、だれがするかを言葉でも書く"""
    s = WEB_SURVEY[key]
    cols = " ".join(f"minmax(0, {v}fr)" for _, v in s["rows"])
    own = [who == "当社" for who, _ in c["band"]]
    segs = "".join(f'<i class="{"is-own" if o else ""}"></i>' for o in own)
    items = "".join(f'<li class="{"is-own" if o else ""}"><p class="wspan__name">{e(n)}</p><p class="wspan__val"><b>{v}</b>日</p><p class="wspan__who"><b>{e(who)}</b>{e(x)}</p></li>'
                    for (n, v), (who, x), o in zip(s["rows"], c["band"], own))
    return f"""<div class="wspan" style="--cols: {cols}">
          <p class="wspan__total">合計の平均 <b>{s["total"]}</b>日</p>
          <div class="wspan__band" aria-hidden="true">{segs}</div>
          <ol class="wspan__list">{items}</ol>
        </div>"""


def claim_section(key):
    """主張とその根拠の節：左に言いたいこと、右に根拠。根拠は主張を支える数字だけを小さく（グラフだけの節を作らない）"""
    c, kind = WEB_DETAIL[key]["claim"], WEB_DETAIL[key]["claim"]["kind"]
    if kind == "order":
        return f"""    <section class="section section--dark worder" id="data">
      <div class="container">
{order_grid(WEB_DETAIL[key]["parent"], c["title"], c["text"])}
      </div>
    </section>"""
    after = ""
    if kind == "vs":
        body = vs_table(c["vs"], key)
    elif kind == "span":
        x = c["sub"]
        body = span_band(c, key) + proof_src(c["note"], c["src"])
        after = f"""
        <div class="wclaim wclaim--sub reveal">
          <h3 class="wclaim__sub">{lines_html(x["title"])}</h3>
          <div>{proof_bars(x["proof"], " wproof--lg")}{proof_src(x["note"], x["src"])}</div>
        </div>"""
    else:
        cap = f'<p class="wclaim__cap">{e(c["cap"])}</p>' if "cap" in c else ""
        bars = "".join(f'<p class="wclaim__cap">{e(t)}</p>{proof_bars(x, " wproof--lg")}' for t, x in c["groups"]) if "groups" in c else proof_bars(c["proof"], " wproof--lg")
        body = cap + bars + proof_src(c["note"], c["src"])
    return f"""    <section class="section" id="data">
      <div class="container">
        <div class="wclaim{" wclaim--wide" if kind == "span" else ""} reveal">
          <div><h2 class="section-title">{lines_html(c["title"])}</h2><p class="wclaim__text">{e(c["text"])}</p></div>
          <div>{body}</div>
        </div>{after}
      </div>
    </section>"""


def point_cols(items, survey=""):
    """線で区切った列。3つ目の要素（dict）は、tag＝料金のどちらに入るか、proof＝調査の項目（上に数字を出す）、own＝お客様にお願いすること"""
    cols, own = "", ' class="wpoint__own"'
    for t, x, *opt in items:
        o = opt[0] if opt else {}
        num = proof_bars([(o["proof"] + "を見る人", survey_value(survey, o["proof"]), "％")], " wproof--lg") if "proof" in o else ""
        tag = f'<span class="wpoint__tag">{e(o["tag"])}</span>' if "tag" in o else ""
        head = f'<h3 class="wpoint__title">{e(t)}</h3>'
        cols += f'          <li{own if o.get("own") else ""}>{f"""<div class="wpoint__num">{num}</div>""" if survey else ""}{f'<div class="wpoint__head">{head}{tag}</div>' if tag else head}<p class="wpoint__text">{_keep_numbers(x, whole=True)}</p></li>\n'
    return f'        <ul class="wpoint wpoint--{len(items)} reveal">\n{cols}        </ul>'


def flow_list(steps, attrs="", cls=""):
    """流れ：番号と題を1行に。3つ目の要素は、その段階ですること"""
    items = ""
    for i, (t, x, *subs) in enumerate(steps, 1):
        sub = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in subs[0]) if subs else ""
        items += f"""          <li class="wflow__step reveal" data-delay="{i - 1}">
            <h3 class="wflow__title"><span class="wflow__num">{i:02d}</span>{e(t)}</h3>
            <p class="wflow__desc">{e(x)}</p>{f'<dl class="wflow__sub">{sub}</dl>' if sub else ""}
          </li>
"""
    return f'        <ol class="wflow{cls}"{attrs}>\n{items}        </ol>'


def fee_table(rows):
    """広告費ごとの、手数料と毎月の合計の例（万円）"""
    body = ""
    for ad, fee, total in rows:
        assert fee == max(3, ad * 0.2) and total == ad + fee, (ad, fee, total)
        body += f'<tr><th scope="row"><b>{ad}</b>万円</th><td><b>{fee}</b>万円</td><td><b>{total}</b>万円</td></tr>'
    return f'<table class="wfees"><caption>毎月の費用の例</caption><thead><tr><th scope="col">広告費</th><th scope="col">手数料</th><th scope="col">毎月の合計</th></tr></thead><tbody>{body}</tbody></table>'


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
    d = WEB_DETAIL[key]
    url = f"{SITE}/service-{key}.html"
    parent = d["parent"]
    pname = dict(SERVICES)[parent]
    menus = {m["id"]: m for m in WEB_MENU[parent]["menus"]}
    # 契約期間の一文は、毎月の料金があるメニューだけに出す
    monthly = any(n.startswith("月") for p in d.get("plans") or [d] for _, n, _ in p["price"])
    contract = f'\n          <p class="wmenu__contract">{e(WEB_CONTRACT_NOTE)}</p>' if monthly else ""
    plans = "plans" in d
    hero_price = "".join(price_num(p["name"], *p["price"][0][1:]) for p in d["plans"]) if plans else "".join(price_num(*p) for p in d["price"])
    note = ('新規制作の金額（税別）です。<a href="#price">プランの違いを見る</a>' if plans
            else e(d.get("price_more", "")) + '金額は税別です。<a href="#price">料金を詳しく見る</a>')
    ph, alt, w, h, pos = d["photo"]
    road = WEB_INDEX[parent]["road"]
    stages = next(m["stages"] for m in menus.values() if m["href"] == f"service-{key}.html")
    ask = "\n        " + ask_row(parent, d["ask"])
    merged = "fit" in d and "does" not in d  # 任せる中身と流れを1つの節にまとめるページ
    secs = []
    if "fit" in d:
        secs.append(fit_section(d, key))
    if "claim" in d:
        secs.append(claim_section(key))
    if "case" in d:
        secs.append(web_case(d["case"], dark=True))
    if "points" in d:
        secs.append(detail_section("points", d["points_title"], point_cols(d["points"])))
    if "pages" in d:
        plead = f'\n          <p class="section-lead">{e(d["pages_lead"])}</p>' if "pages_lead" in d else ""
        secs.append(detail_section("pages", d["pages_title"], f"""        <div>
{page_rows(d["pages"])}
          <details class="wspec" id="spec">
            <summary class="wspec__q">{e(d["spec_title"])}<span class="faq__toggle" aria-hidden="true"></span></summary>
            <dl class="wrows">{dl_rows(d["spec"])}</dl>
          </details>
        </div>""", soft=True, split=True, lead=plead))
    if "does" in d:
        k = d.get("does_survey", "")
        src = ""
        if k:
            rest = "ほかに、" + "、".join(f"{n} {survey_value(k, n)}%" for n in d["does_others"]) + "。"
            src = "\n        " + proof_src(WEB_SURVEY[k]["note"] + rest, [survey_source(k)], ' id="data"')
        secs.append(detail_section("does", d["does_title"], point_cols(d["does"], k) + src + ask))
    if merged:
        secs.append(detail_section("does", d["does_title"], flow_list(d["steps"], ' id="flow"', " wflow--rows") + ask, soft=True))
    if plans:
        ot, ok, oid = d["other"]
        o = next(m for m in WEB_MENU[ok]["menus"] if m["id"] == oid)
        secs.append(detail_section("price", d["plans_title"], f"""{plan_cards(d["plans"])}
        <p class="wmenu__foot wplans__note">1年目の合計は、制作費と、保守・運用12か月分を足した金額です（税別）。</p>
        <dl class="wcommon">{dl_rows(d["common"])}</dl>
        <p class="wmenu__foot">{e(WEB_PRICE_NOTE)}</p>{ask}
        <div class="wother">
          <div><h3 class="wother__title">{lines_html(ot)}</h3><p class="wother__text">{e(o["catch"])}</p></div>
          <p class="wfee__price">{"".join(price_num(*x) for x in o["price"])}</p>
          <a href="{o["href"]}" class="wmore">{e(o["name"])} {ARROW}</a>
        </div>""", lead=contract))
    else:
        more = f'\n          <p class="wfee__more">{e(d["price_more"])}</p>' if "price_more" in d else ""
        if "year" in d:  # 1年目にかかる合計。料金から計算する
            make, care, _ = first_year(d)
            more += f'\n          <p class="wfee__more">1年目の合計は、<b>{make + care}</b>万円{"から" if "〜" in d["price"][1][2] else ""}です（{e(d["year"])}。税別）。</p>'
        right = (f'          <p class="wfee__more">{e(d["budget"])}</p>\n          {fee_table(d["examples"])}\n          <p class="wmenu__foot">{menu_links(d["extra"], key)}</p>'
                 if "examples" in d else f'          <dl class="wrows">{dl_rows(d["included"])}</dl>')
        secs.append(detail_section("price", d["fee_title"], f"""        <div class="reveal">
          <p class="wfee__price">{"".join(price_num(*x) for x in d["price"])}</p>{more}
{right}
          <p class="wmenu__foot">{e(WEB_PRICE_NOTE)}</p>
        </div>{ask if "pages" in d else ""}""", soft="does" in d, split=True, lead=contract))
    if key == "recruit-ads":
        secs.append(web_ad_cost())
    if not merged:
        secs.append(detail_section("flow", d["steps_title"], flow_list(d["steps"])))
    # ほかのメニュー（ページの最後）：next（id の並び）があればそれだけ、なければ同じ事業のほかのメニューを全部
    own = f"service-{key}.html"
    others = [menus[i] for i in d["next"]] if "next" in d else [m for m in menus.values() if m["href"] != own]
    more = f'\n          <a href="service-{parent}.html#menu" class="wmore">{e(pname)}の料金一覧 {ARROW}</a>'
    text = f'\n          <p class="section-lead">{e(d["next_text"])}</p>' if "next_text" in d else ""
    nxt = detail_section("next", d.get("next_title", "あわせて頼める|メニュー"), link_rows(
        [(m["href"], m["name"], m.get("catch") or m["title"].replace("|", "")) for m in others]), split=True, lead=text + more)
    sections = "\n\n".join(secs)
    body = f"""    <section class="whero">
      <div class="container whero__grid">
        <div class="whero__text">
          <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a><span class="crumbs__sep" aria-hidden="true">/</span><a href="service-{parent}.html">{e(pname)}</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">{e(d["name"])}</span></nav>
          <h1><span class="whero__label reveal">{e(d["name"])}</span>
            <span class="whero__copy reveal" data-delay="1">{lines_html(d["message"])}</span></h1>
          <p class="whero__lead reveal" data-delay="1">{_keep_numbers(d["lead"], whole=True)}</p>
          <a href="service-{parent}.html#road" class="wstage">{track_html(stages, road)}<span>「{e("・".join(stages))}」の場面に役立ちます</span></a>
          <p class="wfee__price wfee__price--hero reveal" data-delay="2">{hero_price}</p>
          <p class="whero__note">{note}</p>
          <div class="whero__btn"><a href="contact.html?category={parent}" class="btn">無料で相談する {ARROW}</a></div>
        </div>
        <span class="whero__ph reveal" style="--pos: {pos}">{photo(ph, alt=alt, width=w, height=h, sizes="(max-width: 899px) 100vw, 640px", lazy=False, priority=True)}</span>
      </div>
    </section>

{sections}

{cta(parent, d["cta"], text=WEB_ASK_TEXT, btn="無料で相談する")}

    <section class="section" id="faq">
      <div class="container container--narrow">
        <div class="section-head section-head--center reveal">
          <h2 class="section-title">よくあるご質問</h2>
        </div>
        <div class="faq reveal">
{faq_html(d["faq"])}
        </div>
      </div>
    </section>

{nxt}"""
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": d["name"], "serviceType": d["service"], "url": url,
         "description": d["description"], "provider": org_ref(), "areaServed": {"@type": "Country", "name": "日本"},
         "offers": detail_offers(d, url + "#price")},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "name": "事業内容", "item": f"{SITE}/services.html"},
            {"@type": "ListItem", "name": pname, "item": f"{SITE}/service-{parent}.html"},
            {"@type": "ListItem", "name": d["name"]}]},
    ]
    page(own, d["title"], d["description"], body, current=key, jsonld=ld)
