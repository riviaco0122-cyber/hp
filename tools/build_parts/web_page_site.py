# -*- coding: utf-8 -*-
# build.py の一部：ホームページ制作（service-website.html）と、採用ホームページ制作（service-recruit-site.html）。単独では動かない。
# 組む型は web_story.py・web_casework.py、見た目は css/service-site.css（.hp- で始まる）、見本の画面は tools/samples/site.html・minamo.html。
# 文体は法人向け（docs/service-pages/briefs.md「文体」）。見本の画面の数字は、画面の中だけに置く

for _k in ("website", "recruit-site"):
    WEB_DETAIL[_k]["people"] = WEB_DETAIL["strategy"]["people"]


def hp_order(old, new):
    """事例の図：構成の見直し方。会社が伝えたい順と、読み手が検討する順を、2枚の画面の並びで比べる。old・new は（題, [上からの項目], 注目する項目の番号）"""
    one = lambda x, cls: f'<div class="{cls}"><p>{lines_html(x[0])}</p><ol>{"".join(f"""<li{" class=is-on" if i == x[2] else ""}>{lines_html(t)}</li>""" for i, t in enumerate(x[1]))}</ol></div>'
    return f'<div class="hp-order">{one(old, "is-old")}{one(new, "is-new")}</div>'


# 支援の実績（数字と事実は web_index.py の WEB_CASES の範囲だけ）。集客・採用の一覧のページでも使う
SITE_CASES = {
    "website": dict(
        id="reform", menu=("ホームページ制作", "service-website.html"), was=("作り直す前", "問い合わせ"), now=("作り直した後", "問い合わせ"),
        h="部分的な修正から、|全面的な作り直しへ", issue="15年ほど前のホームページを、|少しずつ直しながら|使用していました。", change=("既存のページを|部分的に修正", "ホームページを|全面的に作り直し"),
        did=["検索から見つけてもらうための計画の策定", "すべてのページの作り直し"],
        fig=("構成の見直し方", hp_order(("会社が|伝えたい順", ["代表あいさつ", "会社の沿革", "事業の紹介", "お知らせ", "問い合わせ"], 4), ("顧客が|検討する順", ["対応できる工事", "費用の目安", "施工事例", "依頼の流れ", "問い合わせ"], 1)))),
}


def hp_own_case(key):
    """そのサービスのページに置く事例（自分のページへのリンクは出さない）"""
    c = SITE_CASES[key]
    return dict(c, menu=(c["menu"][0], ""))


# ---------------------------------------------------------------- ホームページ制作
def hp_funnel():
    """記録：アクセス解析の画面。100人が、どのページで離れたか（見本の数字）。棒の長さは人数どおり"""
    steps = [("トップページ", 100), ("事業紹介", 58), ("料金", 14), ("お問い合わせ", 4), ("送信完了", 1)]
    li = ""
    for i, (t, n) in enumerate(steps):
        lost = n - steps[i + 1][1] if i + 1 < len(steps) else 0
        note = f'<p class="hp-ga__lost"><small>{"最も多い離脱" if i == 1 else "離脱"}</small><b>{lost}</b>人</p>' if lost else '<p class="hp-ga__lost is-end"><small>問い合わせ</small></p>'
        li += f'<li class="{"is-worst" if i == 1 else ""}" style="--v: {n}%; --i: {i}"><h3><span>{i + 1}</span>{e(t)}</h3><p class="hp-ga__num"><b>{n}</b>人</p><i aria-hidden="true"></i>{note}</li>'
    return f"""<div class="hp-ga st-play reveal"><div class="hp-ga__bar"><p>経路の分析<small>工務店のホームページ</small></p><ul><li>過去30日間</li><li>すべての端末</li></ul></div>
          <ol>{li}</ol></div>"""


def hp_hero_fig():
    return shot("s-top", "工務店のトップページ。「古い家を、これからも住める家に。」の見出しと、縁側に面した和室の写真", eager=True, cls="hp-hero__pc") + shot("s-top-sp", "同じホームページのスマートフォンの画面", eager=True, cls="hp-hero__sp")


def hp_blueprint(rows):
    """主役の図：トップページの設計図。帯に切り分けた1枚の画面と、配置の理由を、同じ行に並べる。狭い画面では、帯のすぐ下に理由を置く。rows は（題, 理由, 画像の説明）"""
    pic = lambda n, alt: shot2(n, alt).replace("max-width: 899px", "max-width: 599px")
    li = "".join(f'<li>{pic(f"s-b{i}", alt)}<div><b aria-hidden="true">{i}</b><h3>{e(t)}</h3><p>{lines_html(x)}</p></div></li>' for i, (t, x, alt) in enumerate(rows, 1))
    return f'<ol class="hp-bp">{li}</ol>'


_SITE = lambda what: f"工務店のホームページの制作例。{what}"
SITE_PAGES = [
    ("トップ", "依頼できる会社かどうかを、最初の画面で判断できるようにします。", "s-top", _SITE("見出し、和室の写真、点検の申し込みボタンと、会社の3つの事実")),
    ("事業紹介", "対応できる範囲と、費用の目安を示します。", "s-service", _SITE("4つの工事の内容、費用の目安、工期の一覧")),
    ("会社概要", "代表の考えと、会社の基本情報を伝えます。", "s-company", _SITE("代表の言葉と、所在地・創業・人数・対応地域")),
    ("お問い合わせ", "相談したあとの流れを、フォームの隣に示します。", "s-contact", _SITE("相談の3つの手順と、入力フォーム")),
    ("よくある質問", "電話では聞きにくい質問に、5問まで回答します。", "s-faq", _SITE("費用に関する質問と回答")),
    ("プライバシーポリシー", "個人情報の利用目的と、管理の方法を明記します。", "s-privacy", _SITE("取得する情報、利用の目的、第三者への提供など")),
]


def hp_plans(key):
    """料金：3つのプランの比較表。金額・条件は WEB_DETAIL の plans から読む"""
    d = WEB_DETAIL[key]
    ps, c = d["plans"], dict(d["common"])
    own = lambda p: ' class="is-own"' if p.get("rec") else ""
    head = "".join(f'<th scope="col"{own(p)}>{"<small>おすすめ</small>" if p.get("rec") else ""}{e(p["name"])}</th>' for p in ps)
    money = lambda pre, n, unit: f'{f"<small>{pre}</small>" if pre else ""}<b>{n}</b><small>{unit}</small>'
    row = lambda name, cells, cls="": f'<tr{f" class={cls}" if cls else ""}><th scope="row">{lines_html(name)}</th>{"".join(f"<td{own(p)}>{x}</td>" for p, x in zip(ps, cells))}</tr>'
    split = lambda p, i: re.match(r"(\D*)([\d,]+)", p["price"][i][1]).groups() + (p["price"][i][2],)
    years = [first_year(p) for p in ps]
    body = row("制作費", [money(*split(p, 0)) for p in ps], "is-make") + row("保守・運用", [money(*split(p, 1)) for p in ps], "is-care")
    body += row("1年目の|合計", [money("", a + b, "万円" + t) for a, b, t in years], "is-year") + row("適した状況", [lines_html(p["fit"]) for p in ps])
    body += "".join(row(n.replace("公開後の", "公開後の|"), [lines_html(dict(p["spec"])[n]) for p in ps]) for n, _ in ps[0]["spec"])
    o = next(m for m in WEB_MENU["recruit"]["menus"] if m["id"] == "site")
    more = [("保守・運用に含むもの", e(SITE_CARE))] + [(t, e(x)) for t, x in d["spec"]] + [(t, menu_links(c[t], key)) for t in c]
    return f"""    <section class="sv-sec sv-sec--soft" id="price">
      <div class="container reveal">
        <div class="sv-price__top"><div><h2 class="sv-h">{lines_html("必要な機能に合わせて、|3つのプランから|選択できます。")}</h2>{sv_terms()}</div></div>
        <div class="hp-plan"><div class="tbl-x" tabindex="0" role="region" aria-label="3つのプランの比較"><table><thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div></div>
        <div class="hp-plan__foot"><p>「〜」のある金額は、基本の内容の料金です。1年目の合計は、制作費と、保守・運用12か月分の合計です。撮影、ドメイン代、予約・決済サービスの利用料は、別途お見積もりします。</p>{ask_btn(key)}</div>
        {sv_more("支援範囲の詳細", more)}
        <a href="{o["href"]}" class="hp-other"><span>採用ホームページ制作</span><span>{e("".join(o["price"][0][1:]))}<small>（保守・運用 {e("".join(o["price"][1][1:]))}）</small></span>{ARROW}</a>
      </div>
    </section>"""


WEBSITE_FLOW = dict(
    title="見本の確認までは、|費用が発生しません。", lead="公開までの期間は、2週間〜1か月ほどです。|取材や機能の追加がある場合は、|2〜3か月ほどです。",
    phases=[dict(name="ご契約前", fee="無料", note="ここまで無料", steps=[
                ("ご相談", "事業の内容と|課題を共有", "原則24時間以内に|返信", ""),
                ("無料の見本", "見本を確認し、|契約を判断", "見本を制作し、|費用と公開時期を|提示", "見本のページ|お見積もり")]),
            dict(name="ご契約後", fee="制作費5万円〜（税別）", steps=[
                ("制作", "会社の資料と|写真を提供", "文章とデザインを|制作", ""),
                ("確認・修正", "公開前の内容を|確認", "プランの回数まで|修正", "公開前の|ホームページ"),
                ("公開・|保守", "差し替える文章と|写真を送付", "月1回、|当社で更新", "公開後の|ホームページ")],
                terms=[("最低契約期間", "1か月"), ("解約", "終了希望日の1週間前までに|ご連絡ください。")])])


def website_secs(key):
    return [
        st_hero(key, fig=hp_hero_fig(), term="税別・保守運用は月5,000円〜"),
        st_sum("完成イメージを、|契約前に無料で|ご確認いただけます。", [
            ("対象となる企業", "閲覧はあっても、|問い合わせが伸びない企業", "ホームページがない場合や、長期間更新していない場合も承ります。"),
            ("標準で含む内容", "6つのページと、問い合わせフォーム", "検索とアクセス解析の基本設定も含みます。"),
            ("契約前の確認", "無料の見本", "見本とお見積もりを確認してから、ご契約を判断いただけます。"),
            ("費用", "制作費5万円〜、|保守・運用 月5,000円〜（税別）", "保守・運用の最低契約期間は1か月です。")]),
        st_issue("閲覧されていても、|問い合わせに至らない。", hp_funnel(),
                 [("閲覧はあるが、|問い合わせがない", "会社が伝えたい順に情報が並び、費用と依頼の流れが見つからない", "顧客が検討する順に情報を並べ、各ページに次の行動を1つ配置します。"),
                  ("他社と|同じに見える", "「丁寧」「安心」など、どの会社にも当てはまる表現が並んでいる", "選ばれている理由を伺い、仕事の事実で違いを示します。"),
                  ("公開後に、|情報が古くなる", "更新の担当者と時期が決まっていない", "お送りいただいた文章や写真を、月1回、当社が差し替えます。")], "先に整えるべきは、|見た目ではなく、|情報の順番です。"),
        st_case("直接の問い合わせが、|毎月10数件に|増加しました。", "当社がホームページを|作り直した実績です。", [hp_own_case(key)], "検索対策と合わせて実施した成果です。成果は、業種・地域・時期により異なります。構成の図は、見直しの考え方を示したもので、支援先の画面ではありません。"),
        st_plan("デザインの前に、|3つの判断を|確定します。", "掲載する内容と順番を、先に決めます。",
                [("誰のどの疑問に|答えるか", "検討中の顧客から多い質問", "各ページに掲載する|内容と順番"),
                 ("競合との違いを|何で示すか", "他社にはなく、貴社が示せる事実", "見出しと、|裏付けになる実績"),
                 ("どこで|問い合わせを促すか", "検討の段階と、相談のしやすさ", "ボタンの位置と文言、|電話とフォームの使い分け")],
                "全プランに含まれる6ページ", "工務店のホームページの制作例です。項目を選択すると、各ページをご覧いただけます。", SITE_PAGES),
        st_figure("blueprint", "トップページの設計図", "すべての配置に、|理由があります。", "顧客が検討を進める順に、情報を上から配置します。", hp_blueprint([
            ("誰の、何を解決する会社か", "最初の画面で、依頼先の候補かどうかを判断できます。|写真は、仕事の内容が伝わるものを選びます。", "トップページの最初の画面。見出し、対応する仕事と地域、和室の写真"),
            ("他社との違いを示す事実", "「丁寧」「安心」ではなく、数字と体制で示します。", "この町で47年、自社の大工4人、床下の点検0円"),
            ("費用の目安", "費用が分からないことによる離脱を防ぎます。", "4つの工事の費用の目安"),
            ("検討中の内容に近い事例", "写真と金額を並べ、依頼後の姿を|具体的に示します。", "3つの施工事例の写真と金額"),
            ("相談したあとの流れ", "次に何が起きるかを示し、不安を解消します。", "相談、無料の点検、お見積もり、工事の4つの手順"),
            ("次の行動", "電話とフォームを並べ、相談方法を選べる形にします。", "電話番号と、点検の申し込みボタン")])),
        st_free(key, "既存のホームページの|作り直しも承ります。", "現在の文章や写真を活かして制作します。引き継ぐページが多い場合は、事前にお見積もりを提出します。", "u-wireframe-laptop", "ホームページの画面構成の図を表示した、ノートパソコン", 1920, 1440),
        st_why(key, "集客と採用の|支援経験をもとに、|選ばれる理由を|言葉にします。", [
            ("地域の実情に即した|構成", "静岡を拠点に、地域産業の課題解決に取り組んできました。商圏と顧客を踏まえ、掲載する内容を決定します。"),
            ("検索と計測の|基本設定まで対応", "ページの題と説明文、サイトマップ、アクセス解析の初期設定まで、当社が行います。"),
            ("公開後の|更新まで対応", "公開の維持、不具合の対応、文章や写真の差し替えを、当社が継続して行います。")]),
        st_ways("文章の作成から|公開後の更新まで、|任せたい場合に適しています。", "独自のデザインや大規模な機能が必要な場合は、制作会社への依頼が適しています。", ["当社へ依頼", "制作会社へ依頼", "自社で制作|（作成ツール）"],
                [("適した状況", "費用を抑え、|短い期間で公開したい", "独自のデザインや|大規模な機能が必要", "制作と更新の担当者を|社内で確保できる"),
                 ("文章の作成", "○資料または|ヒアリングをもとに作成", "依頼する範囲により|異なる", "△貴社で作成"),
                 ("デザイン", "整えた型をもとに、|色・写真・見せ方を調整", "○一からの設計も|依頼できる", "ツールの型から選択"),
                 ("契約前の確認", "○無料の見本", "会社により異なる", "○試しながら|制作できる"),
                 ("公開後の更新", "○月1回、当社で|差し替え", "契約の内容により|異なる", "△貴社で更新"),
                 ("費用", "△制作費5万円〜、|月5,000円〜（税別）", "△内容に応じた|制作費", "○ツールの利用料")])]


STORY["website"] = dict(lead="貴社が選ばれる理由を、|顧客が検討する順に構成します。", secs=website_secs, flow=WEBSITE_FLOW, css=("service-site",))
