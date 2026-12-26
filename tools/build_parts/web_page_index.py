# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援の一覧ページ（service-marketing.html・service-recruit.html）。単独では動かない。
# 役目は「どのサービスを選べばよいか」を短い時間で決めてもらうこと。離脱している段階から選ぶ図 → サービス一覧 → 実績 → 想い → 体制 → 流れ → 相談。
# 料金は載せない（人の指摘 2026-12-25）。想いの文は web_index.py の why（言葉を変えない）。見た目は css/service-story.css と css/service-index.css（.ix-）。

INDEX_STORY = {
    "marketing": dict(
        lead="ホームページ、地図、検索、広告、|SNSの中から、必要なところを|改善します。",
        hero=("u-slope-to-sea", "並木の坂道と、その先に見える港と町", "50% 60%"),
        pick=("見込み顧客が離脱する|段階から、必要な施策を|選びます。", "施策を増やす前に、どの段階で顧客を失っているかを特定します。"),
        stages=[("認知", "既存顧客と紹介に|依存し、新規顧客が|増えない", "商圏内の見込み顧客に、社名と提供価値が届いていない", ["sns-ads", "strategy"]),
                ("検索", "検索や地図で、|競合が先に表示される", "検索語句に対応するページと、地図の掲載情報が不足している", ["map", "seo", "search-ads"]),
                ("比較", "閲覧されても、|選ばれない", "競合との違いと、選定の判断材料が示されていない", ["website", "sns"]),
                ("問い合わせ", "問い合わせの直前で|離脱している", "費用の目安、依頼の流れ、連絡手段が分かりにくい", ["website"])],
        multi="複数の段階に課題がある場合や、優先順位が定まっていない場合は、戦略の策定から承ります。",
        top=dict(id="strategy", img="p-sum", alt="集客戦略計画書の1ページ目。狙う顧客、選ばれる理由、予算の要点をまとめている", what="ターゲットと訴求内容を定め、施策の優先順位と予算配分を決定します。", get="集客戦略計画書、月1回の定例会議"),
        cards={"website": ("nokiba-top-card", "比較検討の疑問に答える6ページを制作し、公開後の更新も代行します。", "ホームページ、月1回の更新"),
               "map": ("m-town", "営業時間、写真、口コミへの返信文など、地図での比較に必要な情報を整備します。", "掲載情報の整備、月次報告"),
               "seo": ("d-article", "受注に近い検索語句から、貴社の知見をもとにした記事を制作します。", "記事 月1本、既存ページの改善"),
               "search-ads": ("d-serp", "依頼先を探している検索に絞り、広告を配信します。", "広告の設計と運用、月次報告"),
               "sns-ads": ("d-ad", "興味関心と来訪データをもとに、見込み顧客へ広告を配信します。", "広告の制作と運用、月次報告"),
               "sns": ("d-cal", "年間の計画を立て、画像と文章の作成から投稿までを代行します。", "週2回の投稿、月次報告")},
        case=("予約、見積もり依頼、|問い合わせが|増加しました。", "ホームページ制作と広告運用で、|当社が支援した実績です。", "成果は、業種・地域・時期により異なります。地図は配信する商圏の考え方を示した図、画面は説明用の見本です。"),
        why=("代表の実務経験をもとに、|実行できる施策を|提案します。", WHY_REASONS),
        people=WEB_DETAIL["strategy"]["people"],
        start=("現在の施策と|課題を共有", "課題のある段階と、|適したサービスを|提案"),
        run=[("ご契約・|準備", "資料や写真を共有", "制作・配信の|準備", ""), ("公開・|運用開始", "内容を確認・|承認", "公開・配信を|開始", "制作物、|配信内容"), ("毎月の|見直し", "継続・変更を|判断", "実績を報告し、|改善策を提案", "月次報告")],
        cta="現在の課題を伺い、|適したサービスを|提案します。", next="集客の現状を伺い、改善が必要な段階と、適したサービスをお伝えします。",
        band=("u-old-wooden-row", "50% 50%"), other="recruit"),
    "recruit": dict(
        lead="採用ホームページ、求人原稿、広告、|応募者への連絡の中から、|必要なところを改善します。",
        hero=("u-metal-grinding", "作業場で火花を散らしながら、金属を削る人", "46% 42%"),
        pick=("応募者が離脱する|段階から、必要な施策を|選びます。", "入社後の定着までを含めて、どの段階に課題があるかを特定します。"),
        stages=[("認知", "求人を掲載しても、|閲覧されない", "職種名と掲載先が、仕事を探す人の探し方に合っていない", ["jobads"]),
                ("応募", "閲覧されても、|応募に至らない", "仕事の内容と職場の実情が、求人票だけでは伝わっていない", ["site", "rpo"]),
                ("選考", "選考の途中で、|辞退される", "返信や日程調整に、時間を要している", ["rpo"]),
                ("定着", "入社しても、|長く続かない", "入社前の説明と、実際の仕事に違いがある", ["plan", "site"])],
        multi="複数の段階に課題がある場合や、生産性、教育の費用に課題がある場合は、計画の策定から承ります。",
        top=dict(id="plan", img="h-need", alt="採用計画書の人員計画のページ。時間帯ごとの必要人員と、現在の配置を比べている", what="事業に必要な人員から、募集の時期・方法・予算と、入社後の受け入れ方を決定します。", get="採用計画書、月1回の定例会議"),
        cards={"site": ("minamo-top-card", "応募前の疑問に答える6ページで、仕事の実像を伝えます。", "採用ホームページ、公開後の管理"),
               "jobads": ("d-jobsite", "職種と地域に合わせて、求人サイトとSNSに広告を配信します。", "広告の制作と運用、月次報告"),
               "rpo": ("d-week", "求人票の作成、スカウト、応募者への連絡、日程調整を代行します。", "専任の担当者1名による実務")},
        case=("SNS広告と|採用ホームページで、|応募を獲得しました。", "当社が支援した実績です。", "応募率と応募1件あたりの広告費は、4社以上の実績がある職種の中央値で、当社の手数料は含みません。表示・閲覧・応募の件数は、この中央値から算出した目安です。成果は、業種・地域・時期により異なります。"),
        why=("採用と地域行政の経験から、|事業の成長につながる|採用を提案します。", [WHY_REASONS[0], ("入社後の定着まで|計画に反映", "採用の成否を、入社した人数だけでは判断しません。入社後の受け入れ方も、採用計画の中で検討します。")]),
        people=WEB_DETAIL["recruit-plan"]["people"],
        start=("募集の状況と|課題を共有", "課題のある段階と、|適したサービスを|提案"),
        run=[("ご契約・|準備", "仕事内容や職場の|情報を共有", "原稿・ページ・|広告の準備", ""), ("募集開始", "内容を確認し、|面接を実施", "公開・配信・|応募者対応を開始", "制作物、|配信内容"), ("毎月の|見直し", "継続・変更を|判断", "実績を報告し、|改善策を提案", "月次報告")],
        cta="採用の課題を伺い、|適したサービスを|提案します。", next="募集の現状を伺い、改善が必要な段階と、適したサービスをお伝えします。",
        band=("b-dusk-engawa-house", "50% 50%"), other="marketing"),
}


def ix_hero(key, name):
    d, s = WEB_INDEX[key], INDEX_STORY[key]
    ph, alt, pos = s["hero"]
    pic = pic_at((ph, pos), "(max-width: 899px) 100vw, 50vw").replace("<img", '<img class="st-hero__ph"', 1).replace('alt=""', f'alt="{e(alt)}"').replace('loading="lazy"', 'fetchpriority="high"')
    return f"""    <section class="st-hero ix-hero">
      {pic}
      <div class="container">
        <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>
        <h1><span class="st-hero__label">{e(name)}</span><span class="st-hero__copy">{lines_html(d["message"])}</span></h1>
        <div class="st-hero__foot"><p class="st-hero__lead">{lines_html(s["lead"])}</p>
          <div class="whero__btn">{ask_btn(key)}</div></div>
      </div>
    </section>"""


def ix_pick(key):
    """主役の図：4つの段階（矢羽）ごとに、状況・要因・適したサービスを縦に読む"""
    s = INDEX_STORY[key]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    link = lambda m: f'<li><a href="{menus[m]["href"]}"><span>{lines_html(sv_name(menus[m]["name"]))}</span>{ARROW}</a></li>'
    li = "".join(f'<li><h3><small>{i}</small>{e(t)}</h3><p class="ix-pick__now">{lines_html(now)}</p><p class="ix-pick__why"><b>主な要因</b>{e(why)}</p><div><b>適したサービス</b><ul>{"".join(map(link, ms))}</ul></div></li>' for i, (t, now, why, ms) in enumerate(s["stages"], 1))
    top = menus[s["top"]["id"]]
    return f"""    <section class="ix-pick" id="road">
      <div class="container"><div class="ix-head reveal"><h2 class="st-h">{lines_html(s["pick"][0])}</h2><p>{e(s["pick"][1])}</p></div>
        <ol class="reveal">{li}</ol>
        <p class="ix-pick__multi reveal"><span>{e(s["multi"])}</span><a href="{top["href"]}">{e(top["name"])} {ARROW}</a></p></div>
    </section>"""


def ix_menu(key):
    """サービス一覧：上流の戦略・計画を大きく、残りを成果物の画面つきの札で"""
    s = INDEX_STORY[key]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    t = s["top"]
    card = "".join(f'<li id="menu-{k}"><a href="{menus[k]["href"]}"><span class="ix-card__pic is-{img}">{shot(img, "")}</span><h3>{lines_html(menus[k]["name"].replace("・", "・|"))}</h3><p>{e(what)}</p><p class="ix-card__get"><small>お渡しするもの</small>{e(get)}</p>{ARROW}</a></li>' for k, (img, what, get) in s["cards"].items())
    return f"""    <section class="ix-menu" id="menu">
      <div class="container"><div class="ix-head reveal"><h2 class="st-h">サービス一覧</h2><p>1つのサービスから依頼ができます。</p></div>
        <a class="ix-top reveal" id="menu-{t["id"]}" href="{menus[t["id"]]["href"]}"><span class="ix-top__pic">{shot(t["img"], t["alt"])}</span><span class="ix-top__text"><small>施策を決める前に</small><b>{lines_html(menus[t["id"]]["name"].replace("・", "・|"))}</b><span>{e(t["what"])}</span><span class="ix-card__get"><small>お渡しするもの</small>{e(t["get"])}</span>{ARROW}</span></a>
        <ul class="ix-cards reveal">{card}</ul></div>
    </section>"""


def ix_band(key):
    s = INDEX_STORY[key]
    return f"""    <section class="sv-band is-photo" id="ask">
      {pic_at(s["band"], "100vw")}
      <div class="container reveal"><div><h2 class="sv-h">{lines_html(s["cta"])}</h2><p class="sv-band__next">{lines_html(s["next"])}</p></div>
        <div class="whero__btn">{ask_btn(key, " btn--lg")}<p><span>ご相談・お見積もりは無料です。</span><span>原則24時間以内にご返信します。</span></p></div></div>
    </section>"""


def ix_flow(key):
    s = INDEX_STORY[key]
    you, we = s["start"]
    return dict(title="ご契約まで、|費用は不要です。", lead="支援の範囲と費用をご確認いただいたうえで、ご契約となります。", phases=[
        dict(name="ご契約前", fee="無料", steps=[("ご相談", you, "原則24時間以内に|返信", ""), ("ご提案・|お見積もり", "内容と費用を|確認", we, "お見積もり")]),
        dict(name="ご契約後", fee="料金は各サービスのページに記載", steps=s["run"], terms=[("最低契約期間", "1か月"), ("解約", "終了希望日の1週間前までに|ご連絡ください。")])])


# SNS採用広告の実績。1社ごとの結果は社名の都合で出せないため、職種ごとの中央値（WEB_AD_COST）を1件の実績として見せる（人の指摘 2026-12-26「なんでホームページの事例に限定してるの？」）
AD_COST_CASE = dict(
    data=dict(who="SNS採用広告の配信実績", num=(("", "", str(len(WEB_AD_COST)), "職種"), ("", "約", str(dict(WEB_AD_COST)["介護"]), "万円")), rows=[]),
    menu=("求人広告・SNS採用広告", "service-recruit-ads.html"), was=("当社の支援実績", "職種の数"), now=("介護の中央値", "応募1件の広告費"), num=("", str(len(WEB_AD_COST)), "職種"),
    h="職種ごとの実績から、|採用予算を算出",
    rows=[("配信先", "InstagramとFacebookの広告"), ("実施内容", ["職種と通勤範囲、関心に合わせた配信", "採用ページの来訪者へのリターゲティング", "来訪と応募のデータをもとにした拡張配信"]), ("実績の活用", "応募1件の広告費と、|必要な応募数から、|採用予算をご提示します。")],
    fig=("応募1件あたりの広告費（万円）", f"""<ol class="ix-cost">{"".join(f'<li style="--v: {v / max(y for _, y in WEB_AD_COST):.3f}"{" class=is-on" if n == "介護" else ""}><span>{e(n)}</span><b>{v}</b></li>' for n, v in WEB_AD_COST)}</ol>"""))


# 業界ごとの配信実績（クリック率・応募率・応募1件の広告費は、4社以上ある職種の会社単位の中央値）。件数は、広告費30万円をその中央値で割った目安。出どころの記録は docs/brand/experience.md
AD_TRENDS = {
    "care": dict(who="介護・福祉", job="介護", case="介護職の中途採用", funnel=("約85,000", "0.8%", "約660", "1.1%", "約7"),
                 h="広告への反応は良好。|応募率の改善を優先", trend="広告を見て求人を開く割合は、|3業界の中で最も高い水準です。|応募に至る割合は約1%です。", did=["1日の流れと夜勤の回数の明記", "来訪者へのリターゲティング"]),
    "shop": dict(who="小売・飲食", job="店舗スタッフ（アルバイト）", case="店舗スタッフのアルバイト採用", funnel=("約180,000", "0.6%", "約1,000", "3%", "約30"),
                 h="応募が集まりやすい職種。|面接までの早さを優先", trend="求人を開いた人のうち、|約3%が応募に至ります。|応募1件の広告費は、|10職種で最も低い水準です。", did=["店舗から通える範囲への配信", "応募当日の、面接日の調整"]),
    "build": dict(who="建設", job="施工管理", case="施工管理の中途採用", funnel=("約165,000", "0.3%", "約540", "0.7%", "約4"),
                  h="経験者が限られる職種。|対象者を絞り込んで配信", trend="求人を開く割合も応募率も低く、|応募1件の広告費は、|10職種で最も高い水準です。", did=["関心と来訪データによる配信対象の設計", "必要な資格と、担当する現場の明記"]),
}


def ad_trend_figure(f):
    """事例の図：広告費30万円で、表示・閲覧・応募が何件になるか。段の間に、次へ進む割合を置く"""
    li = "".join(f'<li><span>{t}</span><p><b>{n}</b>{u}</p></li>{f"""<li class="is-rate"><span>{r}</span><b>{v}</b></li>""" if r else ""}'
                 for t, n, u, r, v in (("広告の表示", f[0], "回", "クリック率", f[1]), ("求人の閲覧", f[2], "回", "応募率", f[3]), ("応募", f[4], "件", "", "")))
    return f'<ol class="st-fn">{li}</ol>'


def ad_trend_case(key, link=False):
    x = AD_TRENDS[key]
    return dict(data=dict(who=x["who"], num=(("", "", "", ""), ("", "約", str(dict(WEB_AD_COST)[x["job"]]), "万円")), rows=[]),
                menu=("求人広告・SNS採用広告", "service-recruit-ads.html" if link else ""), was=("応募率", "閲覧から応募"), now=("応募1件あたり", "広告費"), num=("", x["funnel"][3].rstrip("%"), "%"),
                h=x["h"], rows=[("対象", x["case"]), ("実績の傾向", x["trend"]), ("改善の重点", x["did"])], fig=("広告費30万円あたりの目安", ad_trend_figure(x["funnel"])))


def index_story_sections(key, name, faq, extra):
    s = INDEX_STORY[key]
    cases = [c for c in STRATEGY_CASES if c["id"] != "kengakukai"] + [SITE_CASES["website"]] if key == "marketing" else [AD_COST_CASE, ad_trend_case("shop", link=True), SITE_CASES["recruit-site"]]
    other = s["other"]
    css = "".join(f'\n    <link rel="stylesheet" href="css/{n}.css?v={asset_version(f"css/{n}.css")}">' for n in ("service-story", "service-site", "service-index"))
    parts = [ix_hero(key, name), ix_pick(key), ix_menu(key), st_case(*s["case"][:2], cases, s["case"][2]), web_why(key),
             st_why(key, *s["why"], sid="team", people=s["people"]), st_process(**ix_flow(key)), ix_band(key), sv_faq(faq, extra),
             sv_next([(f"service-{other}.html", dict(SERVICES)[other], [m["id"] for m in WEB_MENU[other]["menus"]][:5])])]
    return f"""{sv_css()}{css}
    <div class="st">
{(chr(10) * 2).join(parts)}
    </div>"""
