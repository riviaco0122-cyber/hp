# -*- coding: utf-8 -*-
# build.py の一部：一覧に並べる記事のサムネイル（色の面に、大きな言葉・数字と、写真か人の絵）。
# 単独では動かない（build.py が読み込む）。文字は画像にせず HTML で置く（小さくしても粗くならず、言葉も直せる）。
# 記事を足したら THUMB_WORDS に1行足す（足さなければ、記事の short の1行目を使った標準の形になる）。

# 記事: (形, 大きな言葉, 単位, 小さな1行)
#   形 … photo＝右に写真／person＝人の絵（ILLS_BY_SLUG の1つ目の場面）／face＝オーナーの顔（単位の欄に images/portraits の番号）
#   大きな言葉 … 改行（\n）で2行まで。1行6文字くらいまで。数字は、下の1行で「何の数字か」が分かるものだけ
#   言葉と数字は、記事の題名・本文にあるものだけを使う。題名が真下に出るので、題名をそのまま写さず、いちばん知りたい所だけを抜く
THUMB_WORDS = {
    # オーナーの事例
    "case-owner-pricing-mistake": ("face", "満室なのに\n赤字", "1", "単価を見直した"),
    "case-owner-diy-cottage": ("face", "週末DIY", "2", "約80万円で別荘を宿に"),
    "case-owner-subsidy-akiya": ("face", "自己資金\n100万円", "3", "空き家を宿に"),
    "case-owner-fishing-port": ("face", "融資\n400万円", "6", "実績ゼロから"),
    "case-owner-rental-side-business": ("face", "週1〜2\n時間", "4", "会社員のまま民泊"),
    "case-owner-licensed-akiya": ("face", "旅館業で\n開業", "6", "初期費用400万円の内訳"),
    "case-owner-setouchi-cycling": ("face", "空き店舗を\n宿に", "1", "サイクリストが泊まる"),
    "case-owner-castle-town-nagaya": ("face", "長屋を\n宿に", "3", "融資の3つの関門"),
    "case-owner-satoyama-airdna": ("face", "データで\n融資", "2", "里山の古民家を宿に"),
    "case-rental-house-inn-first-year": ("photo", "14", "か月", "家具・家電の投資を回収"),

    # 売る・手放す
    "akiya-inherited-house-to-inn": ("person", "売る？\n残す？", "", "放置した実家"),
    "akiya-3000man-deduction": ("photo", "3,000", "万円", "相続した家の特別控除"),
    "akiya-law-kanri-fuzen": ("photo", "税が\n上がる前に", "", "管理不全空家の勧告"),
    "akiya-holding-costs": ("photo", "維持費", "", "税金と見回りの金額"),
    "inherited-house-family-talk": ("person", "家族会議", "", "相続した実家をどうする"),
    "akiya-demolish-or-renovate": ("photo", "解体？\n改修？", "", "空き家の分かれ道"),
    "souzoku-touki-gimuka": ("person", "相続登記", "", "義務化で最初にやること"),

    # 物件・改修
    "akiya-bank-guide": ("person", "空き家\nバンク", "", "登録と、買う前の確認"),
    "shizuoka-yaizu-akiya-inn": ("photo", "観光地で\nなくても", "", "民泊は成り立つ？"),
    "kominka-renovation-points": ("photo", "壊してから\n決める", "", "古民家の改修"),
    "akiya-utilization-options": ("person", "売る？貸す？\n宿にする？", "", "空き家の活用方法"),
    "akiya-minpaku-suitability": ("person", "その家、\n向いてる？", "", "民泊に向く空き家"),
    "remote-renovation-tips": ("person", "遠くから\n改修", "", "工事の進め方"),
    "akiya-rate-and-inn": ("photo", "31.3", "%", "下田市の空き家率"),
    "new-build-vs-used-house-inn": ("photo", "新築？\n中古？", "", "小さな宿を始めるなら"),
    "long-stay-guest-equipment": ("photo", "長く泊まる\n人の設備", "", "選ばれる宿の条件"),

    # 貸す・任せる
    "akiya-lease-types": ("person", "定期借家と\nサブリース", "", "空き家を貸す契約"),
    "minpaku-management-company": ("person", "委託は\n必要？", "", "住宅宿泊管理業者"),
    "akiyado-what-we-do": ("person", "アキヤド", "", "買取から運営の支援まで"),
    "minpaku-partner-choose": ("person", "誰に\n頼む？", "", "相談先・委託先の選び方"),
    "minpaku-vs-rental-income": ("photo", "民泊？\n賃貸？", "", "収入の仕組みの違い"),

    # 開業・手続き
    "minpaku-vs-ryokan-law": ("photo", "民泊新法？\n旅館業？", "", "どちらで始めるか"),
    "minpaku-keiei-senryaku": ("photo", "どの宿と\n比べられる？", "", "民泊の経営"),
    "minpaku-hoken": ("photo", "その保険で\n足りる？", "", "Airbnbの補償と民泊"),
    "minpaku-start-steps": ("person", "年180日？\n通年？", "", "民泊の始め方"),
    "minpaku-fire-safety": ("photo", "消防設備", "", "住宅並みか旅館並みか"),
    "akiyado-consultation-flow": ("person", "相談から\n開業まで", "", "アキヤドの流れ"),
    "minpaku-chintai-start": ("person", "賃貸で\n民泊", "", "承諾書と管理規約"),
    "kani-shukusho-kyoka-guide": ("photo", "簡易宿所", "", "許可の取り方"),
    "minpaku-180days-rule": ("photo", "180", "日", "民泊の年間の上限"),
    "minpaku-haigyo-todoke": ("person", "廃業届", "", "民泊をやめるとき"),

    # お金・税金
    "small-inn-subsidies": ("photo", "補助金", "", "開業でどこまで頼れる？"),
    "inn-startup-funding": ("person", "開業資金", "", "自己資金の範囲から組む"),
    "accommodation-tax": ("photo", "宿泊税", "", "民泊にもかかる？"),
    "minpaku-investment-yield": ("photo", "利回り", "", "賃貸と同じに見てよい？"),
    "minpaku-kakutei-shinkoku": ("person", "確定申告", "", "民泊の所得区分と経費"),
    "minpaku-break-even": ("person", "稼働率\n何%？", "", "民泊が黒字になる線"),
    "minpaku-kotei-shisanzei": ("photo", "固定資産税", "", "民泊にすると上がる？"),
    "minpaku-setsuzei": ("person", "節税に\nなる？", "", "減るのは税金の一部"),
    "minpaku-baikyaku": ("photo", "4,500", "万円", "民泊が売れた値段の例"),
    "airdna-revenue-simulation": ("person", "AirDNA", "", "民泊の収益を試算する"),
    "kaishain-minpaku-fukugyo": ("photo", "会社員の\n副業", "", "就業規則と20万円ルール"),

    # 集客・運営
    "inn-kpi-basics": ("photo", "RevPAR", "", "売上を読み解く指標"),
    "ota-vs-direct-booking": ("person", "予約サイト？\n自社？", "", "予約の受け方"),
    "cleaning-linen-operations": ("person", "清掃を\n任せる", "", "遠くからの3段階"),
    "listing-photo-tips": ("person", "予約が入る\n写真", "", "誰向けかで決める"),
    "guest-review-tips": ("photo", "弱点を\n先に言う", "", "レビューの評価"),
    "minpaku-hard-truth": ("person", "民泊は\n大変？", "", "つまずいた5つの場面"),
    "minpaku-neighbor-rules": ("photo", "近隣\nトラブル", "", "防ぐルールづくり"),
    "minpaku-off-season": ("photo", "閑散期", "", "どう乗り越える？"),
    "minpaku-shukyaku-first-steps": ("person", "集客は\n何から？", "", "インスタの前に"),
    "minpaku-remote-operation": ("photo", "遠くても\n運営できる？", "", "離れた物件の宿"),
    "minpaku-seisou-kojin-kakunin": ("person", "清掃を\n個人に頼む", "", "その前の確認"),
    "minpaku-house-guide": ("person", "質問が\n減る案内", "", "ゲストへの送り方"),
    "minpaku-bihin-priority": ("photo", "何から\n買う？", "", "民泊の備品"),
    "tsunami-advisory-guest-response": ("person", "津波\n注意報", "", "外国人ゲストへの伝え方"),
    "minpaku-ryokin-kimekata": ("photo", "1泊\nいくら？", "", "下限から決める"),
    "minpaku-staff-atsumekata": ("person", "スタッフ\n集め", "", "小さな宿の人手"),
    "minpaku-mujin-checkin": ("photo", "無人で\nできる？", "", "民泊のチェックイン"),
    "minpaku-google-map": ("person", "Google\nマップ", "", "民泊は載せられる？"),
    "minpaku-guest-question-report": ("photo", "408", "件", "ゲストの質問を数えた"),
    "minpaku-ai-katsuyou": ("person", "AIに\n任せる？", "", "任せること・任せないこと"),
    "minpaku-homepage-ai": ("photo", "AIで\n作る？", "", "民泊のホームページ"),
    "minpaku-seisou-daikou-souba": ("photo", "連泊で\n下げる", "", "民泊の清掃費"),
    "minpaku-pms": ("photo", "二重予約\nを防ぐ", "", "PMSを入れる目安"),

    # 観光と地域
    "japan-tourism-market-data": ("photo", "34", "%", "訪日客の宿泊に占める地方"),
    "akiya-regional-revitalization": ("photo", "地方創生", "", "空き家活用がつながる理由"),
    "long-stay-travel-demand": ("photo", "暮らすように\n泊まる", "", "長期滞在のゲスト"),
    "inn-local-economy": ("photo", "地域に\nお金が落ちる", "", "宿の仕組み"),
    "inbound-regional-dispersion": ("photo", "訪日客を\n地方へ", "", "インバウンドの分散"),
    "tourism-labor-shortage": ("person", "人手不足", "", "観光業はどう乗り越える？"),
    "kankei-jinko-and-inns": ("person", "関係人口", "", "宿ができること"),
    "akiya-data-9-million": ("photo", "900", "万戸", "日本の空き家"),
    "why-akiya-utilization-now": ("person", "なぜ今、\n空き家？", "", "注目される理由"),
    "akiya-local-resource": ("photo", "空き家は\n資源", "", "地域に人の流れを生む"),
    "why-minpaku-for-akiya": ("person", "なぜ\n民泊？", "", "借り手がつかない空き家に"),
    "kominka-stay-value": ("photo", "古いから\n選ばれる", "", "古民家に泊まる価値"),
}

THUMB_TONES = ["forest", "ochre", "kinari", "shu", "sage"]  # 面の色。公開順に回すので、新着に並べても隣と同じ色にならない


def thumb_tone(a):
    order = sorted(ARTICLES, key=lambda x: (x["date"], x["slug"]))
    return THUMB_TONES[next(i for i, x in enumerate(order) if x["slug"] == a["slug"]) % len(THUMB_TONES)]


def cover(a, pic=None, tone=None):
    """一覧のサムネイル。真下に題名が出るので、文字は読み上げない（aria-hidden）"""
    kind, big, unit, small = THUMB_WORDS.get(a["slug"]) or ("photo", a["short"].split("\n")[0], "", MEDIA_CAT_NAMES[a["category"]])
    lines = big.split("\n")
    num = kind != "face" and bool(unit)
    # いちばん長い行の幅（全角=1、半角=0.56）。字の大きさは、この幅が面に収まるように CSS で決める
    wide = lambda s: sum(0.3 if c in ",." else 0.58 if ord(c) < 128 else 1 for c in s)
    w = max(wide(l) for l in lines) + (wide(unit) * 0.42 if num else 0)
    text = "".join(f"<span>{e(l)}</span>" for l in lines[:-1]) + f'<span>{e(lines[-1])}{f"<i>{e(unit)}</i>" if num else ""}</span>'
    img = ""
    if kind == "person":
        name = ill_names(a)[0]
        iw, ih, _ = ARTICLE_ILLS[name]
        img = f'<img class="cover__ill{" cover__ill--pair" if iw / ih > 0.5 else ""}" src="images/illust/top-{name}.webp" alt="" width="{iw}" height="{ih}" loading="lazy" decoding="async">'
    elif kind == "face":
        img = f'<img class="cover__face" src="images/portraits/w/user_0{unit}-192.webp" alt="" width="192" height="192" loading="lazy" decoding="async">'
    name, _ = pic or ARTICLE_PHOTOS[a["slug"]]
    ph = "" if kind == "person" else photo(name, width=720, height=480, sizes="(max-width: 899px) 45vw, 400px")
    if a.get("photo_pos") and not pic:
        ph = ph.replace("<img ", f'<img style="object-position:{a["photo_pos"]}" ', 1)
    return f"""<div class="thumb cover cover--{kind} cover--{thumb_tone(a) if tone is None else THUMB_TONES[tone % len(THUMB_TONES)]}" style="--w:{max(w, 3.2):.2f}" aria-hidden="true">
              {f'<div class="cover__photo">{ph}</div>' if ph else ""}{img}
              <p class="cover__t"><b{' class="is-num"' if num else ''}>{text}</b><small>{e(small)}</small></p>
            </div>"""
