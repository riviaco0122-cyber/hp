# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援の一覧ページ（service-marketing.html・service-recruit.html）。単独では動かない。
# 役目は「自分の会社には何が必要か」を短い時間で分かってもらうこと。自分で見て分かる状況から選ぶ表（ix_find）→ 顧客の行動と施策の全体像（ix_map）→ サービス一覧 → 実績 → 想い → 体制 → 流れ → 相談。
# 料金は載せない（人の指摘 2026-12-25）。想いの文は web_index.py の why（言葉を変えない）。見た目は css/service-story.css と css/service-index.css（.ix-）。

INDEX_STORY = {
    "marketing": dict(
        lead="ホームページ、地図、検索、広告、|SNSの中から、必要なところを|改善します。",
        hero=("px-laptop-graph", "グラフを表示したノートパソコンを、真上から見たところ", "50% 50%"),
        find=[("紹介のほかに、|新規の顧客が増えない", "まだ探していない人に、社名が届いていない", "興味関心に合わせて広告を配信", "sns-ads"),
              ("広告費を増やしても、|問い合わせが変わらない", "依頼につながらない検索に、予算が使われている", "検索語句と予算配分を見直し", "search-ads"),
              ("ホームページがあっても、|問い合わせが来ない", "料金や実績など、比較の材料が足りない", "比較に必要な6ページへ作り替え", "website"),
              ("地図で検索すると、|競合ばかり表示される", "業種、写真、営業時間の登録が不足している", "掲載情報と口コミ対応を整備", "map"),
              ("SNSを続けても、|売上につながらない", "見せ方と、予約までの案内が決まっていない", "見せ方を設計し、動画を制作", "sns"),
              ("広告を止めると、|問い合わせも止まる", "検索から読まれるページがない", "受注に近い疑問に答える記事を制作", "seo"),
              ("何から始めるべきか、|決まらない", "誰に何を伝えるかが定まっていない", "優先順位と予算配分を決定", "strategy")],
        road=("当社は、顧客の行動を|4つに分けて|原因を調べます。", "顧客の行動", [
            ("認知", "会社を知る", "存在が伝わって|いない", "広告の表示回数、|来訪者数", ["sns-ads"]),
            ("検索", "依頼先を探す", "競合が先に|表示される", "検索順位、|地図の閲覧数", ["map", "seo", "search-ads"]),
            ("比較", "料金や実績を|見比べる", "違いと判断材料が|分からない", "読まれたページ、|離脱した場所", ["website", "sns"]),
            ("問い合わせ", "連絡を決める", "費用や連絡方法が|分からない", "電話と送信の|件数", ["website"])], "4つの段階の優先順位と、予算配分を決める"),
        top=dict(id="strategy", img="p-sum", what="ターゲットと訴求内容を定め、施策の優先順位と予算配分を決定します。", get="集客戦略計画書、月1回の定例会議"),
        cards={"website": ("nokiba-top-card", "比較検討の疑問に答える6ページを制作し、公開後の更新も代行します。", "ホームページ、月1回の更新"),
               "map": ("m-town", "営業時間、写真、口コミへの返信文など、地図での比較に必要な情報を整備します。", "掲載情報の整備、月次報告"),
               "seo": ("d-article", "受注に近い検索語句から、貴社の知見をもとにした記事を制作します。", "記事 月1本、既存ページの改善"),
               "search-ads": ("d-serp", "依頼先を探している検索に絞り、広告を配信します。", "広告の設計と運用、月次報告"),
               "sns-ads": ("d-ad", "興味関心と来訪データをもとに、見込み顧客へ広告を配信します。", "広告の制作と運用、月次報告"),
               "sns": ("d-cal", "ショート動画を中心に、企画、編集、投稿までを代行します。", "週2回の投稿、月次報告")},
        case=("予約、見積もり依頼、|問い合わせが|増加しました。", "ホームページ制作と広告運用で、|当社が支援した実績です。", "成果は、業種・地域・時期により異なります。工務店の以前の件数は、別のWeb広告による問い合わせです。"),
        why=("代表の実務経験をもとに、|実行できる施策を|提案します。", WHY_REASONS),
        people=WEB_DETAIL["strategy"]["people"],
        start=("現在の施策と|課題を共有", "課題のある段階と、|適したサービスを|提案"),
        run=[("ご契約・|準備", "資料や写真を共有", "制作・配信の|準備", ""), ("公開・|運用開始", "内容を確認・|承認", "公開・配信を|開始", "制作物、|配信内容"), ("毎月の|見直し", "継続・変更を|判断", "実績を報告し、|改善策を提案", "月次報告")],
        cta="現在の課題を伺い、|適したサービスを|提案します。", next="集客の現状を伺い、改善が必要な段階と、適したサービスをお伝えします。",
        band=("px-meeting-glass", "50% 50%"), other="recruit"),
    "recruit": dict(
        lead="採用ホームページ、求人原稿、広告、|応募者への連絡の中から、|必要なところを改善します。",
        hero=("px-meeting-sunlight", "朝の光が差し込む会議室に、白い机と椅子が並ぶ", "50% 50%"),
        find=[("求人を出しても、|応募が来ない", "職種名と掲載先が、探し方に合っていない", "職種ごとに広告を設計し配信", "jobads"),
              ("応募はあるが、|求める人材と合わない", "仕事の内容と実情が、求人票では伝わらない", "応募前の疑問に答えるページを制作", "site"),
              ("面接の前に、|連絡が途絶える", "返信を待つ間に、ほかの会社に決まっている", "返信と日程調整を代行", "rpo"),
              ("採用しても、|早期に退職する", "入社前の説明と、実際の仕事に違いがある", "人材の条件と受け入れ方を設計", "plan"),
              ("採用費が増え、|売上に見合わない", "媒体ごとの、応募1件の費用が分からない", "費用を計測し、予算を配分", "jobads"),
              ("人員はいても、|生産性が上がらない", "必要な役割と、教育の順番が決まっていない", "事業計画から必要な役割を決定", "plan"),
              ("採用業務に、|現場の時間が取られる", "連絡、日程調整、原稿の担当者がいない", "専任の担当者が採用業務を代行", "rpo")],
        road=("当社は、求職者の行動を|4つに分けて|原因を調べます。", "求職者の行動", [
            ("認知", "求人を見つける", "探し方と求人が|合っていない", "求人の表示、|閲覧の回数", ["jobads"]),
            ("応募", "条件と仕事を|見比べる", "仕事の実情が|分からない", "閲覧から応募に|至る割合", ["site"]),
            ("選考", "面接を受ける", "連絡を待つ間に|他社に決まる", "返信までの時間、|辞退の件数", ["rpo"]),
            ("入社後", "働き始める", "説明と仕事に|違いがある", "退職の時期、|役割の習熟", ["plan", "site"])], "必要な人員と役割、募集の時期と予算を決める"),
        top=dict(id="plan", img="h-need", what="事業に必要な人員から、募集の時期・方法・予算と、入社後の受け入れ方を決定します。", get="採用計画書、月1回の定例会議"),
        cards={"site": ("minamo-top-card", "応募前の疑問に答える6ページで、仕事の実像を伝えます。", "採用ホームページ、公開後の管理"),
               "jobads": ("d-jobsite", "職種と地域に合わせて、求人サイトとSNSに広告を配信します。", "広告の制作と運用、月次報告"),
               "rpo": ("d-week", "求人票の作成、スカウト、応募者への連絡、日程調整を代行します。", "専任の担当者1名による実務")},
        case=("SNS広告と|採用ホームページで、|応募を獲得しました。", "当社が支援した実績です。", "応募率と応募1件あたりの広告費は、4社以上の実績がある職種の中央値で、当社の手数料は含みません。成果は、業種・地域・時期により異なります。", ("会社・業界", "課題・傾向", "見直した内容", "成果・実績")),
        why=("採用と地域行政の経験から、|事業の成長につながる|採用を提案します。", [WHY_REASONS[0], ("入社後の定着まで|計画に反映", "採用の成否を、入社した人数だけでは判断しません。入社後の受け入れ方も、採用計画の中で検討します。")]),
        people=WEB_DETAIL["recruit-plan"]["people"],
        start=("募集の状況と|課題を共有", "課題のある段階と、|適したサービスを|提案"),
        run=[("ご契約・|準備", "仕事内容や職場の|情報を共有", "原稿・ページ・|広告の準備", ""), ("募集開始", "内容を確認し、|面接を実施", "公開・配信・|応募者対応を開始", "制作物、|配信内容"), ("毎月の|見直し", "継続・変更を|判断", "実績を報告し、|改善策を提案", "月次報告")],
        cta="採用の課題を伺い、|適したサービスを|提案します。", next="募集の現状を伺い、改善が必要な段階と、適したサービスをお伝えします。",
        band=("px-office-lounge", "50% 50%"), other="marketing"),
}


def ix_hero(key, name):
    d, s = WEB_INDEX[key], INDEX_STORY[key]
    ph, alt, pos = s["hero"]
    return f"""    <section class="st-hero ix-hero">
      {hero_photo(ph, alt, pos)}
      <div class="container">
        <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>
        <h1><span class="st-hero__label">{e(name)}</span><span class="st-hero__copy">{lines_html(d["message"])}</span></h1>
        <div class="st-hero__foot"><p class="st-hero__lead">{lines_html(s["lead"])}</p>
          <div class="whero__btn">{ask_btn(key)}</div></div>
      </div>
    </section>"""


def ix_find(key):
    """自分の会社を見て分かる状況から、必要なサービスへ案内する表。どの段階に課題があるかを知らない人を、置いていかない（人の指摘 2026-12-31）。原因を特定するのは当社の役目にする"""
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    li = "".join(f'<li><a href="{menus[m]["href"]}"><b>{lines_html(now)}</b><span class="ix-find__why">{e(why)}</span><span class="ix-find__do">{e(do)}<small>{e(menus[m]["name"])}</small></span>{ARROW}</a></li>' for now, why, do, m in INDEX_STORY[key]["find"])
    return f"""    <section class="ix-find" id="find">
      <div class="container"><div class="ix-head reveal"><h2 class="st-h">{lines_html("どこに課題があるかは、|当社が特定します。")}</h2><p>近い状況をお選びください。原因と、最初に行うことをご案内します。</p></div>
        <div class="ix-find__th" aria-hidden="true"><span>現在の状況</span><span>考えられる原因</span><span>最初に行うこと</span></div>
        <ol class="reveal">{li}</ol>
        <p class="ix-find__any reveal">{lines_html("当てはまる状況がない場合も、|無料のご相談で原因を確認します。")}</p></div>
    </section>"""


def ix_map(key):
    """全体像：4つの段階（矢羽）× 相手の行動・離れる理由・当社が確認する数字・支援。スマホでも4列のまま、小さな文字で1画面に収める（人の指摘 2026-12-31「多少文字が小さくても、全部の内容を見渡せるように」）"""
    s = INDEX_STORY[key]
    title, who, stages, whole = s["road"]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    row = lambda c, h, cells: f'<tr class="is-{c}"><th scope="row">{h}</th>{"".join(f"<td>{x}</td>" for x in cells)}</tr>'
    link = lambda m: f'<a href="{menus[m]["href"]}">{lines_html(sv_name(menus[m]["name"]))}</a>'
    top = menus[s["top"]["id"]]
    return f"""    <section class="ix-map" id="road">
      <div class="container"><h2 class="st-h reveal">{lines_html(title)}</h2>
        <table class="reveal"><thead><tr><td></td>{"".join(f'<th scope="col"><span>{e(x[0])}</span></th>' for x in stages)}</tr></thead><tbody>
          {row("act", who, (lines_html(x[1]) for x in stages))}
          {row("lose", "離れる理由", (lines_html(x[2]) for x in stages))}
          {row("num", "確認する数字", (lines_html(x[3]) for x in stages))}
          {row("do", "当社の支援", ("".join(map(link, x[4])) for x in stages))}
          <tr class="is-all"><th scope="row">全体の設計</th><td colspan="4"><a href="{top["href"]}">{e(top["name"])}</a><span>{e(whole)}</span></td></tr></tbody></table></div>
    </section>"""


def ix_menu(key):
    """サービス一覧：成果物の画面つきの札を、同じ大きさ・同じ色で並べる。戦略・計画は順番だけ先頭にする（人の指摘 2026-12-27「そのサービスだけ重要視したい意図は無い」）"""
    s = INDEX_STORY[key]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    t = s["top"]
    card = "".join(f'<li id="menu-{k}"><a href="{menus[k]["href"]}"><span class="ix-card__pic is-{img}">{shot(img, "")}</span><h3>{lines_html(menus[k]["name"].replace("・", "・|"))}</h3><p>{e(what)}</p><p class="ix-card__get"><small>お渡しするもの</small>{e(get)}</p>{ARROW}</a></li>' for k, (img, what, get) in {t["id"]: (t["img"], t["what"], t["get"]), **s["cards"]}.items())
    return f"""    <section class="ix-menu" id="menu">
      <div class="container"><div class="ix-head reveal"><h2 class="st-h">サービス一覧</h2><p>1つのサービスから依頼ができます。</p></div>
        <ul class="ix-cards reveal">{card}</ul></div>
    </section>"""


def ix_band(key):
    s = INDEX_STORY[key]
    return f"""    <section class="sv-band is-photo" id="ask">
      {pic_at(s["band"], "100vw", big=True)}
      <div class="container reveal"><div><h2 class="sv-h">{lines_html(s["cta"])}</h2><p class="sv-band__next">{lines_html(s["next"])}</p></div>
        <div class="whero__btn">{ask_btn(key, " btn--lg")}<p><span>ご相談・お見積もりは無料です。</span><span>原則24時間以内にご返信します。</span></p></div></div>
    </section>"""


def ix_flow(key):
    s = INDEX_STORY[key]
    you, we = s["start"]
    return dict(title="ご契約まで、|費用は不要です。", lead="支援の範囲と費用をご確認いただいたうえで、ご契約となります。", phases=[
        dict(name="ご契約前", fee="無料", steps=[("ご相談", you, "原則24時間以内に|返信", ""), ("ご提案・|お見積もり", "内容と費用を|確認", we, "お見積もり")]),
        dict(name="ご契約後", fee="料金は各サービスのページに記載", steps=s["run"], terms=[("最低契約期間", "1か月"), ("解約", "終了希望日の1週間前までに|ご連絡ください。")])])


# 業界ごとの配信実績。1社ごとの結果は社名の都合で出せないため、応募率と応募1件の広告費は、4社以上ある職種の会社単位の中央値。出どころの記録は docs/brand/experience.md
AD_TRENDS = {
    "care": dict(who="介護・福祉（介護職の中途採用）", job="介護", rate="1.1", trend="広告から求人を開く割合は3業界で最も高いが、応募に至る人は約1%", did="1日の流れと夜勤の回数を明記し、来訪者に再配信"),
    "shop": dict(who="小売・飲食（店舗のアルバイト）", job="店舗スタッフ（アルバイト）", rate="3", trend="求人を開いた人の約3%が応募。応募1件の広告費は10職種で最も低い", did="店舗から通える範囲に配信し、応募当日に面接日を調整"),
    "build": dict(who="建設（施工管理の中途採用）", job="施工管理", rate="0.7", trend="経験者が限られ、応募1件の広告費は10職種で最も高い", did="関心と来訪のデータで対象を絞り、必要な資格と担当する現場を明記"),
}


def ad_trend_case(key, link=False):
    x = AD_TRENDS[key]
    return dict(who=x["who"], menu="recruit-ads", link=link, issue=x["trend"], did=x["did"], was=("応募率", ("", x["rate"], "%")), now=("応募1件の広告費", ("約", str(dict(WEB_AD_COST)[x["job"]]), "万円")), diff=True, voice="")


def index_story_sections(key, name, faq, extra):
    s = INDEX_STORY[key]
    cases = [case_row(k) for k in ("seitai", "koumuten", "reform")] if key == "marketing" else [ad_trend_case("care", True), ad_trend_case("shop", True), case_row("ryokan")]
    other = s["other"]
    css = "".join(f'\n    <link rel="stylesheet" href="css/{n}.css?v={asset_version(f"css/{n}.css")}">' for n in ("service-story", "service-site", "service-index"))
    parts = [ix_hero(key, name), ix_find(key), ix_map(key), ix_menu(key), st_case(*s["case"][:2], cases, *s["case"][2:]), web_why(key),
             st_why(key, *s["why"], sid="team", people=s["people"]), st_process(**ix_flow(key)), ix_band(key), sv_faq(faq, extra),
             sv_next([(f"service-{other}.html", dict(SERVICES)[other], [m["id"] for m in WEB_MENU[other]["menus"]][:5])])]
    return f"""{sv_css()}{css}
    <div class="st">
{name_sections((chr(10) * 2).join(parts))}
    </div>"""
