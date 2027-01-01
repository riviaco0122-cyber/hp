# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援の13ページ（一覧2・詳細11）の組み立て。単独では動かない。見た目は css/service-lp.css、試算の動きは js/sim.js。
#
# 決まり（人の指摘 2027-01-02「サービスページは知識を披露する場ではない」。docs/service-pages/scoring.md 1章）
#   ・節の並びは、お客様の判断の順：冒頭 → お悩み → 背景 → 支援内容 → 選ばれる理由 → 流れ → 料金 → 試算 → 詳細 → よくあるご質問
#   ・書くのは4つだけ：①問題の認識 ②このサービスが最適か ③当社が何をするか ④費用に見合うか・信頼できるか
#   ・書かない：分析や制作の細かい手順、納品物の構成、見本の説明、判断の基準。商談と受注のあとに、会社ごとに提案する
#   ・冒頭に図解を置かない（前置きなしでは意味が伝わらない）。図解は「背景」で、説明と一緒に見せる
#   ・お悩みの原因は1つに決めて書かない。数字には誰に聞いたかと出典を付ける
# 中身は web_lp_data.py の LP、名前・料金・よくあるご質問は web_detail.py と web_detail_menus.py。

LP_HERO = {  # 冒頭：（背景の写真, 写真の位置, 札の絵の並べ方, 画面, 媒体のロゴ）。写真は明るく、人を写さない。書類は置かない
    "marketing": ("u-laptop-notepad", "50% 40%", "phones", [("f-gs", "検索結果の画面"), ("ph-sushi", "海鮮料理店のホームページ"), ("f-ig", "Instagramの動画を見ている画面")], []),
    "recruit": ("px-office-lounge", "40% 50%", "phones", [("f-rp", "応募者とのメッセージの画面"), ("ph-r1", "鉄工所の採用ホームページ"), ("ph-r4", "旅館の採用ホームページ")], []),
    "strategy": ("px-chart-papers", "40% 50%", "", [], []),
    "website": ("px-desk-notebook", "30% 60%", "phones", [("ph-ie", "設計事務所のホームページ"), ("ph-sushi", "海鮮料理店のホームページ"), ("ph-seitai", "整体院のホームページ")], []),
    "map": ("u-residential-alley", "50% 55%", "pair", [("m-dist", "地図に表示された店舗の位置"), ("x-m-sei", "地図で開いた店舗の情報")], []),
    "seo": ("u-laptop-notepad", "50% 40%", "pair", [("d-article", "工務店のホームページに掲載された記事"), ("f-gq", "検索結果の先頭に表示された記事")], []),
    "search-ads": ("px-monitor-graphs", "50% 40%", "pair", [("x-g-kiki", "検索広告を開いた先のページ"), ("f-gs", "検索結果の先頭に表示された広告")], ["google-ads", "microsoft"]),
    "sns-ads": ("px-phone-ad-desk", "50% 40%", "trio", [("bn-don", "海鮮丼のSNS広告"), ("bn-home", "住宅の見学会のSNS広告"), ("bn-tea", "抹茶の飲み物のSNS広告")], ["instagram", "facebook", "tiktok", "youtube"]),
    "sns": ("px-ringlight-phone", "50% 50%", "phones", [("f-ig", "Instagramのリールで、工務店の動画を見ている画面"), ("f-tt", "TikTokで、焼き鳥店の動画を見ている画面"), ("f-yt", "YouTubeショートで、抹茶店の動画を見ている画面")], ["instagram", "tiktok", "youtube"]),
    "recruit-plan": ("px-meeting-sunlight", "50% 50%", "", [], []),
    "recruit-site": ("px-office-blue", "50% 50%", "phones", [("ph-r4", "旅館の採用ホームページ"), ("ph-r1", "鉄工所の採用ホームページ"), ("ph-r5", "清掃会社の採用ホームページ")], []),
    "recruit-ads": ("px-office-lounge", "40% 50%", "trio", [("bn-clean", "清掃スタッフの求人広告"), ("bn-weld", "溶接職の求人広告"), ("bn-inn", "旅館の客室係の求人広告")], ["instagram", "facebook", "tiktok", "linkedin"]),
    "recruit-rpo": ("px-resume-clipboard", "40% 50%", "phones", [("v-c-jobs", "求人サイトの検索結果"), ("f-rp", "応募者との、面接の日程を決めるメッセージ"), ("ph-r5", "清掃会社の採用ホームページ")], []),
}
LP_SHOW = {  # 制作例：暗い地の上を左右に流れる（js/show.js）。（画像, 業種）
    "website": ("さまざまな業種の|ホームページを制作します。", [("ph-sushi", "海鮮料理店"), ("ph-seitai", "整体院"), ("ph-ie", "設計事務所"), ("ph-yado", "旅館"), ("ph-kissa", "喫茶店"), ("ph-soji", "ハウスクリーニング"), ("ph-koum", "工務店")]),
    "recruit-site": ("職種ごとの魅力が伝わる|デザインを制作します。", [("ph-r1", "溶接職"), ("ph-r2", "大工"), ("ph-r3", "飲食店"), ("ph-r4", "旅館の客室係"), ("ph-r5", "清掃スタッフ")]),
    "sns-ads": ("商品と顧客に合わせて、|表現を変えます。", [("bn-home", "住宅の見学会"), ("bn-don", "海鮮料理店"), ("bn-satei", "不動産の売却査定"), ("bn-okashi", "食品の通販"), ("bn-paint", "外壁塗装"), ("bn-karada", "整体院"), ("bn-sentaku", "洗濯代行"), ("bn-rent", "賃貸住宅"), ("bn-condo", "分譲マンション")]),
    "recruit-ads": ("職種ごとの魅力が|一目で伝わる広告を|制作します。", [("bn-weld", "溶接職"), ("bn-clean", "清掃スタッフ"), ("bn-inn", "旅館の客室係"), ("bn-kojo", "製造職"), ("bn-daiku", "大工"), ("bn-yaki", "飲食店")]),
}
LP_STEP_PH = {  # 流れの札の写真（人物なし）。段の名前の先頭で選び、なければ順番で選ぶ
    "ご相談": "px-notebook-coffee", "ご提案": "px-office-desk", "無料の見本": "px-desk-notebook", "現状の確認": "px-laptop-graph", "ご契約": "px-notepad-pen", "分析": "px-chart-papers", "調査": "px-laptop-analytics", "企画": "px-notebook-dark", "準備": "px-notepad-pen",
    "方針の決定": "px-meeting-plants", "初期設定": "px-laptop-report", "制作": "u-laptop-notepad", "制作・投稿": "px-ringlight-phone", "公開": "u-laptop-window-bed", "配信": "px-phone-ad-desk", "運用": "px-laptop-report", "実行": "px-monitor-graphs", "実務": "px-resume-clipboard", "募集開始": "px-office-blue",
    "毎月の見直し": "u-desk-calendar", "保守・運用": "u-desk-calendar",
}
LP_TITLES = {"pains": "こんなお悩みありませんか？", "background": "お悩みの背景", "support": "支援内容", "layers": "媒体の使い分け", "methods": "分析手法", "choose": "サービスの選び方", "show": "制作例", "why": "選ばれる理由", "flow": "支援の流れ", "price": "料金プラン", "sim": "費用対効果の目安", "proof": "費用対効果の事例"}
CHECK = '<svg class="lp-check" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="12" cy="12" r="12"/><path d="m7 12.500 3.400 3.400L17.200 9"/></svg>'


@functools.lru_cache(None)
def sample_size(name):
    from PIL import Image
    return Image.open(os.path.join(OUT, "images/samples", name + ".webp")).size


def shot(name, alt, w=0, h=0, eager=False, cls=""):
    """見本の画像。大きさは画像から読む"""
    if not w:
        w, h = sample_size(name)
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="images/samples/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" {"fetchpriority" if eager else "loading"}="{"high" if eager else "lazy"}" decoding="async">'


def media_icons(names):
    return "".join(f'<img src="images/media/{g}.svg" alt="" width="28" height="28" loading="lazy" decoding="async">' for g in names)


def lp_head(sid, title, lead=""):
    """節の見出し：上に節の名前、下に言いたいこと"""
    return f'<div class="lp-head is-center reveal"><h2><small>{e(LP_TITLES[sid])}</small>{lines_html(title)}</h2>{f"<p>{lines_html(lead)}</p>" if lead else ""}</div>'


def lp_ask(key, cls=""):
    """相談のボタン。上に小さな吹き出しを付ける（手本：プロパゲート）"""
    return f'<div class="lp-ask{cls}"><p>ご契約前は<b>無料</b></p>{ask_btn(key)}</div>'


def lp_hero(key, name, copy, lead, price=(), crumbs=""):
    """冒頭：左に約束と丸い札3つ、右に白い札（画面の絵・料金・ボタン）。背景の写真は、文字の下だけ無地になじませる"""
    ph, pos, kind, shots, icons = LP_HERO[key]
    url, w, h = webp_cover(ph, 1600)
    web = key == "marketing" or (key in WEB_DETAIL and WEB_DETAIL[key]["parent"] == "marketing")
    badge = lambda a, b, c: f"<li><span>{a}</span><b>{b}</b><span>{c}</span></li>"
    last = f'<li class="is-media"><span>対応媒体</span><span class="lp-badge__ic">{media_icons(icons)}</span></li>' if icons else badge("契約前の見本", "無料", "で制作") if key in ("website", "recruit-site") else badge("返信は原則", "24<small>時間</small>", "以内")
    badges = (badge("代表の集客支援", "100<small>社</small>", "以上") if web else badge("代表の採用支援", "200<small>社</small>", "以上")) + badge("ご契約は", "1<small>か月</small>", "から") + last
    fee = f'<div class="lp-hero__fee"><p class="wfee__price">{"".join(price_num(*p) for p in price)}</p><p>税別・最低1か月</p></div>' if price else ""
    links = [("支援内容", "#support"), ("支援実績", "#reasons"), ("料金プラン", "#price")] if price else [("サービス一覧", "#menu"), ("支援実績", "#reasons")]
    vis = f'<div class="hs is-{kind}">{"".join(shot(n, a, eager=True) for n, a in shots)}</div>' if shots else ""
    opts = "" if vis else f'<ul class="lp-hero__links">{"".join(f"""<li><a href="{u}">{t}</a></li>""" for t, u in links)}</ul>'
    return f"""    <section class="lp-hero" id="hero">
      <div class="lp-hero__bg"><img src="{url}" alt="" width="{w}" height="{h}" style="object-position:{pos}" fetchpriority="high" decoding="async"></div>
      <div class="container">
        <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a><span class="crumbs__sep" aria-hidden="true">/</span>{crumbs}<span aria-current="page">{e(name)}</span></nav>
        <div class="lp-hero__main"><h1><span class="lp-hero__label">{e(name)}</span><span class="lp-hero__copy">{lines_html(copy)}</span></h1>
          <p class="lp-hero__lead">{lines_html(lead)}</p>
          <ul class="lp-badges">{badges}</ul></div>
        <div class="lp-hero__card"><p class="lp-hero__tip">ご契約前は<b>無料</b></p>{vis}{fee}{opts}{ask_btn(key)}</div>
      </div>
    </section>"""


def lp_pains(d):
    """お悩み：濃い地に枠線の札を2枚。場合ごとの3つの悩み → その結果。一覧のページは、悩みごとに行き先のサービスを付ける"""
    if isinstance(d, tuple):
        title, cols = d
        body = '<ul class="lp-cause reveal">' + "".join(f'<li><h3>{e(t)}</h3><ul>{"".join(f"<li>{CHECK}{e(x)}</li>" for x in xs)}</ul><p><span>その結果</span><b>{lines_html(r)}</b></p></li>' for t, xs, r in cols) + "</ul>"
    else:
        title = "課題によって、|適したサービスは|異なります。"
        body = '<ul class="lp-links reveal">' + "".join(f'<li><a href="{u}"><b>{lines_html(t)}</b><span>{e(n)}{ARROW}</span></a></li>' for t, u, n in d) + "</ul>"
    return f"""    <section class="lp-sec lp-pains is-dark" id="pains">
      <div class="container">{lp_head("pains", title)}{body}</div>
    </section>"""


def lp_chain(items):
    """背景の図：多くの会社で起きている流れを、上から3段でつなぐ。最後の段＝お悩みとして表に出る結果"""
    return f'<ol class="lp-chain">{"".join(f"<li><p>{lines_html(x)}</p></li>" for x in items)}</ol>'


def lp_bars(title, rows, note, src):
    li = "".join(f'<li style="--v:{v}%"><span>{e(t)}</span><i aria-hidden="true"></i><b>{v}%</b></li>' for t, v in rows)
    return f'<div class="lp-bars"><h3>{e(title)}</h3><ol>{li}</ol>{proof_src(note, [src])}</div>'


def lp_stat(text, n, note, src):
    """調査の数字：何の割合かを文で先に言い、数字は文の中に置く（数字だけを大きくしない）"""
    return f'<div class="lp-stat"><p>{lines_html(text).replace("@", f"<b>{n}%</b>")}</p>{proof_src(note, [src])}</div>'


def fig_berg(hire=True):
    """WEB広告の背景：氷山の図。水面の上＝いま探している人、下＝まだ探していない人（人の了承 2027-01-01、3ページとも残す 2027-01-02）。採用の人数は総務省の統計どおり。集客は統計がないので、人数を書かない"""
    w, h = sample_size("fig-iceberg")
    ic = lambda c, label, g: f'<p class="lp-berg__ic {c}" aria-label="{label}">{media_icons(g)}</p>'
    if hire:
        top, mid, low = '<b>360</b>万人</p><ul><li>求人媒体</li><li>人材紹介</li><li>スカウト</li></ul>', "<b>663</b>万人</p>", "<b>5,797</b>万人</p>"
        left, src = ["instagram", "facebook", "linkedin"], f'''{proof_src("就業者6,820万人の内訳です。顕在層は転職などを希望し求職活動中の人、準顕在層は希望するが求職していない人、潜在層はそれ以外の人です。潜在層の人数は当社で計算しました。", [("総務省「労働力調査（詳細集計）」2025年平均", "https://www.stat.go.jp/data/roudou/sokuhou/nen/dt/pdf/gaiyou.pdf"), ("e-Stat「転職希望者及び追加就業希望者数」", "https://www.e-stat.go.jp/dbview?sid=0002060059")])}'''
    else:
        top, mid, low = "</p><ul><li>検索広告が届く層</li></ul>", "</p><ul><li>関心はあるが、決めていない</li></ul>", "</p><ul><li>必要性に気づいていない</li></ul>"
        left, src = ["instagram", "facebook"], ""
    return f"""<div><figure class="lp-berg{"" if hire else " is-plain"}"><img src="images/samples/fig-iceberg.webp" alt="氷山の図。水面の上の小さな部分が、今探している顕在層。水面の下の大きな部分が、まだ探していない準顕在層と潜在層" width="{w}" height="{h}" loading="lazy" decoding="async">
          <div class="lp-berg__l is-top"><p><span>顕在層</span>{top}</div>
          <div class="lp-berg__l is-mid"><p><span>準顕在層</span>{mid}</div>
          <div class="lp-berg__l is-low"><p><span>潜在層</span>{low}</div>
          {ic("is-a", "準顕在層に届く媒体", left)}{ic("is-b", "準顕在層に届く媒体", ["youtube", "google-ads"] + (["microsoft"] if hire else []))}{ic("is-c", "潜在層に届く媒体：TikTok", ["tiktok"])}{ic("is-d", "潜在層に届く媒体：LINE", ["line"])}</figure>
        {src}</div>"""


def lp_layers(d):
    """媒体と層：氷山の続き。どの層に、どの媒体で、何を伝えるか（割り当ては人の指示 2027-01-01）"""
    title, rows, tail = d
    li = "".join(f'<li><div><h3>{t}</h3><p>{e(who)}</p></div><dl>{"".join(f"""<div><dt>{g}</dt><dd>{"".join(f"<span>{media_icons([i]) if i else str()}{e(n)}</span>" for i, n in ms)}</dd></div>""" for g, ms in gs)}</dl><p><small>伝えること</small><b>{lines_html(say)}</b></p></li>' for t, who, gs, say in rows)
    return f"""    <section class="lp-sec lp-layers" id="layers">
      <div class="container">{lp_head("layers", title)}<ol class="reveal">{li}</ol>{tail}</div>
    </section>"""


def lp_methods(title, groups):
    """コンサルの2ページ：10の分析手法を、何を決めるために使うかの順に4つに分けて見せる（人の指示 2027-01-02）"""
    li = "".join(f'<li><h3>{e(t)}</h3><dl>{"".join(f"<div><dt>{e(n)}</dt><dd>{e(x)}</dd></div>" for n, x in ms)}</dl></li>' for t, ms in groups)
    return f"""    <section class="lp-sec lp-methods" id="methods">
      <div class="container">{lp_head("methods", title)}<ol class="reveal">{li}</ol></div>
    </section>"""


def fig_tub():
    """採用計画の背景：穴のあいた桶。退職の要因が残ったまま採用を増やしても、在籍する人は増えない（人の了承 2027-01-01）"""
    w, h = sample_size("fig-tub")
    labels = [(66, 14, "", "採用"), (47, 61, "is-in", "在籍する人"), (14, 59, "is-key", "ミスマッチ"), (84, 45, "is-key", "育成の課題"), (86, 79, "is-key", "環境の課題"), (49, 91, "", "退職")]
    li = "".join(f'<li class="{c}" style="left:{x}%;top:{y}%">{e(t)}</li>' for x, y, c, t in labels)
    return f"""<figure class="lp-tub"><img src="images/samples/fig-tub.webp" alt="水のもれる桶の図。採用で水を注いでも、穴から流れ出ると、在籍する人は増えない" width="{w}" height="{h}" loading="lazy" decoding="async"><ul>{li}</ul></figure>"""


def lp_back(title, text, fig, stat=""):
    return f"""    <section class="lp-sec lp-back" id="background">
      <div class="container"><div>{lp_head("background", title).replace(" is-center", "")}<p class="lp-back__text reveal">{e(text)}</p>{stat}</div><div class="reveal">{fig}</div></div>
    </section>"""


def lp_support(key, d):
    """支援内容：3つの支援 →（SNS運用は扱う媒体）→ 相談のボタン"""
    li = "".join(f"<li><p><small>支援</small><b>0{i}</b></p><h3>{e(t)}</h3><p>{e(x)}</p></li>" for i, (t, x) in enumerate(d["support"], 1))
    more = ""
    if "media" in d and "layers" not in d:
        names, others = d["media"]
        more += f'<div class="lp-media reveal"><h3>対応媒体</h3><ul>{"".join(f"<li>{media_icons([g]) if g else str()}{e(t)}</li>" for g, t in names)}</ul>{f"<p>{e(others)}</p>" if others else ""}</div>'
    return f"""    <section class="lp-sec lp-support" id="support">
      <div class="container">{lp_head("support", d["support_title"])}
        <ol class="lp-three reveal">{li}</ol>{more}{lp_ask(key)}</div>
    </section>"""


def fee_text(k):
    """比較表の料金。金額は WEB_DETAIL から読む"""
    w = WEB_DETAIL[k]
    rows = [w["plans"][0]["price"][0][:2] + ("万円〜",)] if "plans" in w else w["price"]
    return "".join(f'<span><small>{e(a)}</small>{money("".join(x))}</span>' for a, *x in rows)


def wb(name):
    """サービス名の折り返しの位置（CSS の word-break: keep-all と組む）"""
    return re.sub("(・|ホームページ(?=制作)|採用(?=ホーム)|Googleマップ|ブランド(?=構築))", r"\1<wbr>", e(name))


def lp_choose(key, d):
    """サービスの選び方：このサービスと、迷いやすいサービス2つの比較表。スマホでも横に動かさない"""
    ks = (key,) + d["others"]
    cell = lambda x, i: f'<td{" class=is-own" if not i else ""}>{x}</td>'
    head = "".join(f'<th scope="col" class="is-own">{wb(WEB_DETAIL[k]["name"])}</th>' if k == key else f'<th scope="col"><a href="service-{k}.html">{wb(WEB_DETAIL[k]["name"])}</a></th>' for k in ks)
    row = lambda t, f: f'<tr><th scope="row">{lines_html(t)}</th>{"".join(cell(f(k), i) for i, k in enumerate(ks))}</tr>'
    body = row("適した|状況", lambda k: (CHECK if k == key else "") + f'<span>{e(LP[k]["best"]).replace("|", "<wbr>")}</span>') + row("支援の|中心", lambda k: e(LP_CORE[k]).replace("|", "<wbr>")) + row("料金", fee_text)
    return f"""    <section class="lp-sec lp-choose is-green" id="choose">
      <div class="container">{lp_head("choose", "状況に合わせて、|適した方法を選べます。")}
        <table class="lp-vs reveal"><thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table><p class="lp-note">料金は税別です。広告費は別途必要です。</p></div>
    </section>"""


def lp_show(key):
    """制作例の帯。スマホの画面は枠を付け、広告は正方形のまま流す"""
    title, items = LP_SHOW[key]
    ph = items[0][0].startswith("ph-")
    li = "".join(f'<li><span>{shot(n, t + ("のホームページの例" if ph else "の広告の例"))}</span><b>{e(t)}</b></li>' for n, t in items)
    return f"""    <section class="lp-sec lp-show is-dark" id="show">
      <div class="container">{lp_head("show", title)}</div>
      <div class="lp-rail{" is-phone" if ph else ""}" data-show><ul>{li}</ul><button type="button" data-d="-1" aria-label="前の制作例を見る">{ARROW}</button><button type="button" data-d="1" aria-label="次の制作例を見る">{ARROW}</button></div>
    </section>
    <script src="js/show.js?v={asset_version("js/show.js")}" defer></script>"""


def lp_case(c):
    """事例の札：業種・使ったサービス → 前と後の数字 → したこと"""
    menu = c.get("tag") or next(m["name"] for g in WEB_MENU.values() for m in g["menus"] if m["href"] == f"service-{c['menu']}.html")
    num = lambda cls, x: f'<p class="{cls}"><span>{e(x[0])}</span><span>{e(x[1][0])}<b>{e(x[1][1])}</b>{e(x[1][2])}</span></p>'
    voice = f'<blockquote>{e(c["voice"])}</blockquote>' if c.get("voice") else ""
    more = f'<dl class="lp-case__more">{"".join(f"<div><dt>{e(t)}</dt><dd>{e(v)}</dd></div>" for t, v in c["more"])}</dl>' if c.get("more") else ""
    return f'<li><p class="lp-case__tag">{e(menu)}</p><h4>{lines_html(c["who"].replace("（", "|（"))}</h4><div class="lp-case__num{" is-diff" if c.get("diff") else ""}">{num("is-was", c["was"])}{num("is-now", c["now"])}</div>{more}<p class="lp-case__did">{e(c["did"])}</p>{voice}</li>'


def lp_why(parent, title, reasons, cases, note, people=()):
    """選ばれる理由：代表の経験（数字）→ 支援の実績 → 続けやすさなどの理由。会社の支援社数ではないので「代表の経験」と添える"""
    nums = "".join(f'<li><h3>{e(t)}</h3><p class="lp-num"><b>{n}</b>社以上</p><p>{lines_html(x)}</p></li>' for n, t, x in (WHY_NUMS[k] for k in sorted(WHY_NUMS, key=lambda k: (k == "web") != (parent == "marketing"))))
    people = f'<ul class="lp-people reveal">{"".join(f"<li><h3>代表社員 {e(n)}</h3><p>{e(t)}</p></li>" for n, t in people)}</ul>' if people else ""
    return f"""    <section class="lp-sec lp-why" id="reasons">
      <div class="container">{lp_head("why", title)}
        <ul class="lp-nums reveal">{nums}</ul>{people}
        <h3 class="lp-sub reveal">支援実績</h3>
        <ul class="lp-cases is-{len(cases)} reveal">{"".join(map(lp_case, cases))}</ul><p class="lp-note">{e(note)}</p>
        <ul class="lp-reasons reveal">{"".join(f"<li><h3>{lines_html(t)}</h3><p>{e(x)}</p></li>" for t, x in reasons)}</ul>
        <a href="about.html" class="wmore">代表の紹介 {ARROW}</a></div>
    </section>"""


def lp_flow(steps, free, note=""):
    """流れ：写真つきの札（PC は5列、スマホは写真を左に置いた縦の並び）。free 段目までが無料"""
    def card(i, t, x):
        url, w, h = webp_cover(LP_STEP_PH[t.replace("|", "")], 800)
        return f'<li><img src="{url}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"><div><p><small>ステップ{i}</small>{"<b>無料</b>" if i <= free else ""}</p><h3>{lines_html(t)}</h3><p>{lines_html(x)}</p></div></li>'
    return f"""    <section class="lp-sec lp-flow" id="flow">
      <div class="container">{lp_head("flow", "ご契約の前に、|費用は発生しません。", note)}
        <ol class="lp-steps reveal">{"".join(card(i, t, x) for i, (t, x) in enumerate(steps, 1))}</ol></div>
    </section>"""


def lp_plans(key):
    """ホームページ制作：3つのプランの比較表。金額・条件は WEB_DETAIL の plans"""
    ps = WEB_DETAIL[key]["plans"]
    own = lambda p: ' class="is-own"' if p.get("rec") else ""
    head = "".join(f'<th scope="col"{own(p)}>{"<small>おすすめ</small>" if p.get("rec") else ""}{e(p["name"])}</th>' for p in ps)
    row = lambda name, cells, cls="": f'<tr{f" class={cls}" if cls else ""}><th scope="row">{lines_html(name)}</th>{"".join(f"<td{own(p)}>{x}</td>" for p, x in zip(ps, cells))}</tr>'
    def num(p, i):
        pre, n = re.match(r"(\D*)([\d,]+)", p["price"][i][1]).groups()
        return f'{f"<small>{pre}</small>" if pre else ""}<b>{n}</b><small>{p["price"][i][2]}</small>'
    body = row("制作費", [num(p, 0) for p in ps], "is-make") + row("保守・運用", [num(p, 1) for p in ps], "is-care") + row("適した状況", [lines_html(p["fit"]) for p in ps])
    body += "".join(row(n.replace("公開後の", "公開後の|"), [lines_html(dict(p["spec"])[n]) for p in ps]) for n, _ in ps[0]["spec"] if n != "ページ")
    return f'<div class="lp-plan tbl-x reveal" tabindex="0" role="region" aria-label="3つのプランの比較"><table><thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def lp_price(key, d):
    w = WEB_DETAIL[key]
    if "plans" in w:
        body, title = lp_plans(key), "必要な機能に合わせて、|3つのプランから選べます。"
    else:
        inc = "".join(f"<li>{CHECK}{e(x)}</li>" for x in d["inc"])
        media = [g for g, _ in d.get("media", ([], ""))[0] if g]
        icons = f'<p class="lp-fee__ic" aria-label="対応媒体">{media_icons(media)}</p>' if media else ""
        body = f'<div class="lp-fee reveal"><div><p class="wfee__price">{"".join(price_num(*p) for p in w["price"])}</p><p>税別・最低1か月</p></div><div><h3>料金に含まれる内容</h3><ul>{inc}</ul>{icons}</div></div>'
        title = d["price_title"]
    notes = [f"別途必要な費用：{d['extra']}"] + ([FROM_ONE] if any("〜" in u for p in w.get("plans", [w]) for *_, u in p["price"]) else []) + ["税別。最低契約期間は1か月です。解約は、終了希望日の1週間前までにご連絡ください。"]
    return f"""    <section class="lp-sec lp-price" id="price">
      <div class="container">{lp_head("price", title)}{body}
        <ul class="lp-notes">{"".join(f"<li>{x}</li>" for x in notes)}</ul>{lp_ask(key)}</div>
    </section>"""


# ---------------------------------------------------------------- 広告の費用対効果（他社事例の数字・職種ごとの目安。計算は js/sim.js と同じで、JS がなくても例が読める）


def lp_proof(title, lead, keys, note):
    """広告の費用対効果：当社が支援した会社の、配信前と後の数字（人の指示 2027-01-02「他社事例の数字をつけてほしい」）。
    同じものを数えている事例だけ棒で比べ、数えたものが違う事例は数字を並べるだけにする。広告費は社外秘なので書かない"""
    def card(k):
        c, x = case_row(k, link=False), WEB_CASES[k]
        a, b = c["was"][1], c["now"][1]
        bar = lambda cls, t, n: f'<li class="{cls}"><p>{e(n[0])}<b>{e(n[1])}</b>{e(n[2])}</p><i style="--h:{float(n[1]) / max(float(a[1]), float(b[1])):.3f}"></i><span>{e(t)}</span></li>'
        up = "" if c["diff"] else f'<p class="lp-proof__up">約<b>{round(float(b[1]) / float(a[1]), 1):g}</b>倍</p>'
        rows = [("以前の費用", "、".join(f"{t.replace('依頼の前の、', '').replace('依頼の前の', '').replace('（1件5万円）', '')} {'1件5万円' if '1件5万円' in t else v}" for t, v in x.get("cost", []))), ("見直した内容", c["did"])]
        return (f'<li><h3>{lines_html(c["who"].replace("（", "|（"))}</h3><div class="lp-proof__num{" is-diff" if c["diff"] else ""}"><ol>{bar("is-was", c["was"][0], a)}{bar("is-now", c["now"][0], b)}</ol>{up}</div>'
                f'<dl>{"".join(f"<div><dt>{t}</dt><dd>{e(v)}</dd></div>" for t, v in rows if v)}</dl><blockquote>{e(c["voice"])}</blockquote></li>')
    return f"""    <section class="lp-sec lp-proof" id="sim">
      <div class="container">{lp_head("proof", title, lead)}
        <ul class="is-{len(keys)} reveal">{"".join(map(card, keys))}</ul><p class="lp-note">{e(CASE_NOTE + note)}</p></div>
    </section>"""


def lp_sim(title, lead):
    """求人広告：当社の支援実績（職種ごとの応募1件の広告費）を棒で見せ、職種と人数から1か月の費用を出す。
    ホームページ制作・Googleマップ・SEO は中長期で育てるサービスなので、試算を置かない（人の指示 2027-01-02）"""
    job, n = "介護", 5
    unit = dict(WEB_AD_COST)[job]
    ad = unit * n
    fee = max(3, ad * 0.2)
    top = max(v for _, v in WEB_AD_COST)
    bars = "".join(f'<li{" class=is-on" if t == job else ""}><span>{e(t)}</span><i style="--v:{v / top * 100:.0f}%"></i><b>{v}</b></li>' for t, v in WEB_AD_COST)
    line = lambda t, v, k: f'<div><dt>{t}</dt><dd><b data-o="{k}">{v:g}</b>万円</dd></div>'
    return f"""    <section class="lp-sec lp-sim" id="sim">
      <div class="container">{lp_head("sim", title, lead)}
        <div class="lp-sim__box reveal"><div class="lp-bars"><h3>応募1件あたりの広告費（万円）</h3><ol>{bars}</ol></div>
          <form class="lp-sim__out" data-sim><label><span>募集する職種</span><select name="job">{"".join(f'<option value="{v}"{" selected" if t == job else ""}>{e(t)}</option>' for t, v in WEB_AD_COST)}</select></label>
            <label><span>目標とする応募数</span><output><b data-v="n">{n}</b>件</output><input type="range" name="n" min="1" max="30" step="1" value="{n}"></label>
            <div aria-live="polite"><dl>{line("広告費", ad, "ad")}{line("当社の手数料", fee, "fee")}</dl><p>費用の目安</p><p class="lp-sim__big">約<b data-o="sum">{round(ad + fee)}</b>万円</p></div></form></div>
        <p class="lp-note">当社が支援したInstagram・Facebookの求人広告のうち、4社以上の実績がある職種の中央値です。「アルバイト」以外は中途採用、金額は税別です。応募数を保証するものではありません。</p></div>
    </section>
    <script src="js/sim.js?v={asset_version("js/sim.js")}" defer></script>"""


def lp_detail(key):
    """その他の詳細：範囲・お願いすること・契約を、開く欄に分けて置く"""
    w, rows = WEB_DETAIL[key], []
    if "scope" in w:
        rows.append(("支援範囲", scope_table(**w["scope"])))
    dl = lambda xs: f'<dl>{"".join(f"<div><dt>{e(t)}</dt><dd>{menu_links(x, key)}</dd></div>" for t, x in xs)}</dl>'
    inc = list(w.get("included", [])) + list(w.get("common", [])) + ([("含まれない内容", w["without"])] if "without" in w else [])
    if inc:
        rows.append(("料金と範囲の補足", dl(inc)))
    if "spec" in w:
        rows.append(("仕様", dl(w["spec"])))
    if "please" in w:
        rows.append(("ご協力いただきたいこと", f'<p>{menu_links(w["please"], key)}</p>'))
    return f"""    <section class="lp-sec lp-more" id="detail">
      <div class="container container--narrow"><div class="lp-head reveal"><h2>サービスの詳細</h2></div>
        <div class="reveal">{"".join(f"<details><summary>{e(t)}</summary><div>{x}</div></details>" for t, x in rows)}</div></div>
    </section>"""


def lp_band(key, title, text):
    """相談の帯。返事の目安は人の確認 2026-12-25（「必ず」とは書かない）"""
    return f"""    <section class="lp-band" id="ask">
      <div class="container reveal"><h2>{lines_html(title)}</h2><p>{lines_html(text)}</p>{lp_ask(key)}<p>原則24時間以内にご返信します。</p></div>
    </section>"""


def lp_faq(items, tail=""):
    return f"""    <section class="lp-sec lp-faq is-green" id="faq">
      <div class="container"><div class="lp-head reveal"><h2>よくある|ご質問</h2></div>
        <div class="faq reveal">
{faq_html(items)}
        </div>{tail}</div>
    </section>""".replace("よくある|ご質問", lines_html("よくある|ご質問"))


def lp_next(links, more=""):
    li = "".join(f'<li><a href="{h}"><b>{e(t)}</b><span>{e(x)}</span>{ARROW}</a></li>' for h, t, x in links)
    return f"""    <section class="lp-sec lp-next" id="next">
      <div class="container"><div class="lp-head reveal"><h2>ほかのサービス</h2>{more}</div><ul class="reveal">{li}</ul>
        <p class="lp-note">掲載している画面は、説明用に制作したものです。</p></div>
    </section>"""


def lp_css():
    return '    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700;900&display=swap">\n' + f'    <link rel="stylesheet" href="css/service-lp.css?v={asset_version("css/service-lp.css")}">'


def lp_wrap(parts):
    return f"{lp_css()}\n    <div class=\"lp\">\n{(chr(10) * 2).join(parts)}\n    </div>"


CASE_NOTE = "当社が支援した実績です。成果は、業種・地域・時期により異なります。"


def lp_cases(names):
    """支援実績を3件まで選ぶ。自分のサービスの実績がないページは、ほかのサービスの実績を、そのサービス名つきで見せる"""
    return [ad_trend_case(k) if k in AD_TRENDS else MENU_CASES.get(k) or case_row(k) for k in names], CASE_NOTE + ("Googleマップの実績は、最新情報の投稿など、現在のメニューに含まない施策の成果を含みます。" if any(k.endswith("_map") for k in names) else "") + ("以前の件数は、別のWeb広告による問い合わせです。" if "koumuten" in names else "") + ("応募率と応募1件の広告費は、4社以上の実績がある職種の中央値で、当社の手数料は含みません。" if any(k in AD_TRENDS for k in names) else "")


def service_sections(key):
    """詳細11ページの中身"""
    w, d = WEB_DETAIL[key], LP[key]
    parent = w["parent"]
    price = [w["plans"][0]["price"][0][:2] + ("万円〜",)] if "plans" in w else w["price"]
    crumb = f'<a href="service-{parent}.html">{e(dict(SERVICES)[parent])}</a><span class="crumbs__sep" aria-hidden="true">/</span>'
    menus = {m["id"]: re.match(r"service-(.+)\.html", m["href"]).group(1) for m in WEB_MENU[parent]["menus"]}
    cases, note = lp_cases(d["cases"])
    parts = [lp_hero(key, w["name"], w["message"], d["lead"], price, crumb), lp_pains(d["pains"]), lp_back(*d["back"]), *([lp_layers(d["layers"])] if "layers" in d else []), lp_support(key, d), *([lp_methods(*d["methods"])] if "methods" in d else []), lp_choose(key, d),
             lp_why(parent, d["why"], d.get("reasons", LP_REASONS), cases, note), *([lp_show(key)] if key in LP_SHOW else []), lp_flow(*d["flow"]), lp_price(key, d)]
    parts += [lp_proof(*d["proof"])] if "proof" in d else [lp_sim(*d["sim"])] if "sim" in d else []
    parts += [lp_detail(key), lp_faq(w["faq"]), lp_band(key, w["cta"], d["ask"]),
              lp_next([(f"service-{menus[i]}.html", WEB_DETAIL[menus[i]]["name"], LP_MENU[menus[i]]) for i in w["next"]], f'<a href="service-{parent}.html#menu" class="wmore">サービス一覧 {ARROW}</a>')]
    return lp_wrap(parts)


def lp_services(key):
    """一覧ページのサービス：画面か写真と、何を改善するかの一文だけ。納品物と料金は書かない"""
    def card(m):
        k = re.match(r"service-(.+)\.html", m["href"]).group(1)
        kind, img = LP_CARD[k]
        pic_ = photo(img, alt="", cls="", width=1200, height=800) if kind == "photo" else shot(img, "")
        return f'<li id="menu-{m["id"]}"><a href="{m["href"]}"><span class="lp-card__pic is-{kind}">{pic_}</span><h3>{wb(m["name"])}</h3><p>{e(LP_MENU[k])}</p>{ARROW}</a></li>'
    return f"""    <section class="lp-sec lp-menu" id="menu">
      <div class="container"><div class="lp-head reveal"><h2><small>支援内容</small>サービス一覧</h2><p>1つのサービスから依頼ができます。</p></div>
        <ul class="reveal">{"".join(map(card, WEB_MENU[key]["menus"]))}</ul></div>
    </section>"""


def lp_road(title, text, stages, menus):
    """一覧ページの背景：相手の行動の4段階。どこで途切れるかによって、使うサービスが変わる"""
    li = "".join(f'<li><h3>{e(t)}</h3><p>{lines_html(x)}</p><p class="lp-road__do">{"".join(f"""<a href="{menus[m][1]}">{e(menus[m][0])}</a>""" for m in ms)}</p></li>' for t, x, ms in stages)
    return f"""    <section class="lp-sec lp-road" id="background">
      <div class="container">{lp_head("background", title, text)}<ol class="reveal">{li}</ol></div>
    </section>"""


def index_story_sections(key, name, faq, extra):
    """一覧2ページの中身"""
    d, s = LP[key], WEB_INDEX[key]
    menus = {m["id"]: (m["name"], m["href"]) for m in WEB_MENU[key]["menus"]}
    other = "recruit" if key == "marketing" else "marketing"
    cases, note = lp_cases(d["cases"])
    parts = [lp_hero(key, name, s["message"], d["lead"]), lp_pains([(t, menus[m][1], menus[m][0]) for t, m in d["pains"]]), lp_road(*d["back"], menus), lp_services(key),
             lp_why(key, d["why"], LP_REASONS, cases, note, d["people"]), web_why(key), lp_flow(*d["flow"]), lp_faq(faq, extra), lp_band(key, d["cta"], d["ask"]),
             lp_next([(f"service-{other}.html", dict(SERVICES)[other], LP[other]["short"])])]
    return lp_wrap(parts)
