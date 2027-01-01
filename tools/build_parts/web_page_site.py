# -*- coding: utf-8 -*-
# build.py の一部：ホームページ制作（service-website.html）と、採用ホームページ制作（service-recruit-site.html）。単独では動かない。
# 組む型は web_story.py・web_casework.py、見た目は css/service-site.css（.hp- で始まる）、見本の画面は tools/samples/site.html・minamo.html。
# 文体は法人向け（docs/service-pages/briefs.md「文体」）。見本の画面の数字は、画面の中だけに置く

# ---------------------------------------------------------------- ホームページ制作
def hp_funnel():
    """記録：アクセス解析の画面。100人が、どのページで離れたか（見本の数字）。棒の長さは人数どおり"""
    steps = [("トップページ", 100), ("事業紹介", 58), ("料金", 14), ("お問い合わせ", 4), ("送信完了", 1)]
    li = ""
    for i, (t, n) in enumerate(steps):
        lost = n - steps[i + 1][1] if i + 1 < len(steps) else 0
        note = f'<p class="hp-ga__lost"><small>{"最も多い離脱" if i == 1 else "離脱"}</small><b>{lost}</b>人</p>' if lost else '<p class="hp-ga__lost is-end"><small>問い合わせ</small></p>'
        li += f'<li class="{"is-worst" if i == 1 else ""}" style="--v: {n}%; --i: {i}"><h3><span>{i + 1}</span>{e(t)}</h3><p class="hp-ga__num"><b>{n}</b>人</p><i aria-hidden="true"></i>{note}</li>'
    return f"""<div class="hp-ga st-play reveal"><div class="hp-ga__bar"><p>経路の分析<small>訪問した100人が、どのページまで進んだか</small></p><ul><li>過去30日間</li><li>すべての端末</li></ul></div>
          <ol>{li}</ol></div>"""


def hp_hero_fig():
    return shot("s-top", "工務店のトップページ。「古い家を、これからも住める家に。」の縦書きの見出しと、障子から光の入る座敷の写真", eager=True, cls="hp-hero__pc") + shot("s-top-sp", "同じホームページのスマートフォンの画面", eager=True, cls="hp-hero__sp")


# 問い合わせの決め手の調査（docs/service-pages/web-marketing-notes.md 3章）。（決め手, 割合, 当社の設計）
DECIDE = [("料金の公開", 36.3, "工事やサービスごとに、費用の目安を掲載します。"), ("専門的な記事や資料", 33.3, "検討中の疑問に、よくある質問で答えます。"),
          ("自社に近い会社の事例", 27.4, "状況、費用、期間をそろえて掲載します。"), ("大手との取引や実績の数", 9.6, "数の多さより、状況の近さを優先します。")]


def hp_decide():
    """何を載せるか：問い合わせの決め手（出典つきの調査）と、ページに載せる内容を、同じ行に並べる"""
    tr = "".join(f'<tr{" class=is-low" if n < 20 else ""}><th scope="row">{e(t)}</th><td class="hp-dec__bar"><span style="--v: {n / 36.3 * 100:.1f}%"></span><b>{n}<small>%</small></b></td><td>{e(x)}</td></tr>' for t, n, x in DECIDE)
    return f"""    <section class="hp-dec" id="decide">
      <div class="container reveal"><div class="hp-dec__head"><h2 class="st-h">{lines_html("決め手は、|実績の数よりも、|料金と近い事例です。")}</h2><p>発注先を探した経営者に聞いた、問い合わせの決め手です。</p></div>
        <table class="st-play"><thead><tr><th scope="col">問い合わせの決め手</th><th scope="col">選んだ人の割合</th><th scope="col">当社が掲載する内容</th></tr></thead><tbody>{tr}</tbody></table>
        {proof_src("法人向けの会社の経営者で、過去1年に自分で発注先を探した135人に聞いた調査（3つまでの複数回答）。", [("TaTap「法人向けの会社の経営者の58.5%は、営業と話す前に候補を3社以内に絞っていた」", "https://tatap.jp/news/20261109-btob/")])}</div>
    </section>"""


# 業種ごとの見本：（業種, パソコンの画面, スマートフォンの画面, 上から下までの1枚, 画面の説明, 見出し, 顧客が最初に確かめること, 先頭に置く内容）。画面は tools/samples/site.html・tops.html
TRADES = [
    ("工務店", "s-top", "t-full-sp", "t-full", "縦書きの見出しと、障子から光の入る座敷の写真がある、工務店のトップページ", "写真と縦書きで、|仕事の質を伝える", "見えない所まで、直してもらえるか", "床下の無料点検と、工事ごとの費用"),
    ("会計事務所", "t-tax-pc", "t-tax-sp", "t-tax", "「人を雇っても、資金は足りますか。」の見出しと、預金残高の3つの見込みのグラフがある、会計事務所のトップページ", "経営者の質問に、|数字で答える", "相談すると、いつ、何が返ってくるか", "質問への答えの見本と、返信までの時間"),
    ("貸切の宿", "t-inn-pc", "t-inn-sp", "t-inn", "海の見える居間の写真と、空室・料金の一覧がある、貸切の宿のトップページ", "泊まる前の景色と、|空室を並べる", "泊まりたい日に、空きがあるか", "日ごとの空室と、1泊の料金")]


def hp_trade():
    """完成イメージ：業種の違う3社のホームページを、事例のように1社ずつ、パソコンとスマートフォンの組で見せる"""
    li = "".join(f"""
          <li><a href="images/samples/{full}.webp" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">{shot_duo(pc, sp, alt)}</a>
            <div><p class="hp-tr__kind">{e(t)}</p><h3>{lines_html(h)}</h3><dl><div><dt>顧客が最初に確かめること</dt><dd>{e(q)}</dd></div><div><dt>先頭に置く内容</dt><dd>{e(x)}</dd></div></dl>
              <a class="wmore" href="images/samples/{full}.webp" target="_blank" rel="noopener">{e(t)}のページ全体を見る {ARROW}</a></div></li>""" for t, pc, sp, full, alt, h, q, x in TRADES)
    return f"""    <section class="hp-tr" id="trade">
      <div class="container"><div class="hp-tr__head reveal"><h2 class="st-h">{lines_html("業種が変われば、|最初に見せる内容も|変わります。")}</h2><p>{lines_html("顧客が最初に確かめることを、|先頭に配置します。")}</p></div>
        <ol class="reveal">{li}
        </ol></div>
    </section>"""


def hp_pages():
    """標準の6ページ：切り替えて見る。何を載せるかは、決め手の調査と設計図で見せたので、判断の説明は重ねない"""
    return f"""    <section class="st-plan" id="pages">
      <div class="container"><div class="st-plan__head reveal"><h2 class="st-h">{lines_html("全プランに、|6つのページを|含みます。")}</h2><p>工務店の制作例です。</p></div>
        <div class="reveal">{st_book("plan", SITE_PAGES)}</div></div>
    </section>"""


def hp_blueprint(rows):
    """主役の図：トップページの設計図。帯に切り分けた1枚の画面と、そこで顧客が抱く疑問・配置の理由を、同じ行に並べる。rows は（疑問, 理由, 画像の説明）"""
    li = "".join(f'<li>{shot(f"s-b{i}", alt)}<div><b aria-hidden="true">{i}</b><h3>{e(t)}</h3><p>{e(x)}</p></div></li>' for i, (t, x, alt) in enumerate(rows, 1))
    return f'<ol class="hp-bp">{li}</ol>'


_SITE = lambda what: f"工務店のホームページの制作例。{what}"
SITE_PAGES = [
    ("トップ", "依頼できる会社かどうかを、最初の画面で判断できるようにします。", "s-top", _SITE("縦書きの見出し、座敷の写真と、点検の申し込みボタン")),
    ("事業紹介", "対応できる範囲と、費用の目安を示します。", "s-service", _SITE("雨漏りの修理3万円から、家全体の改修600万円まで、4つの工事の費用と工期")),
    ("会社概要", "代表の考えと、会社の基本情報を伝えます。", "s-company", _SITE("代表の言葉、かんなの写真と、所在地・創業・人数・対応地域")),
    ("お問い合わせ", "相談したあとの流れを、フォームの隣に示します。", "s-contact", _SITE("相談の3つの手順、電話番号と、入力フォーム")),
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


def hp_flow(fee, items):
    """ご支援の流れ（ホームページ制作・採用ホームページ制作で共通）。契約前＝無料の見本までを目立たせる。items は（ご相談で共有すること, 制作で提供すること, 修正の回数）"""
    return dict(
        title="見本の確認までは、|費用が発生しません。",
    lead="公開までの期間は、2週間〜1か月ほどです。|取材や機能の追加がある場合は、|2〜3か月ほどです。",
    phases=[dict(name="ご契約前", fee="無料", note="ここまで無料", steps=[
                ("ご相談", items[0], "原則24時間以内に|返信", ""),
                ("無料の見本", "見本を確認し、|契約を判断", "見本を制作し、|費用と時期を|提示", "見本のページ、|お見積もり")]),
            dict(name="ご契約後", fee=fee, steps=[
                ("制作", items[1], "文章とデザインを|制作", ""),
                ("確認・修正", "公開前の内容を|確認", items[2], "公開前の|ホームページ"),
                ("公開・|保守", "差し替える文章と|写真を送付", "月1回、|当社で更新", "公開後の|ホームページ")],
                terms=[("最低契約期間", "1か月"), ("解約", "終了希望日の1週間前までに|ご連絡ください。")])])


def website_secs(key):
    return [
        st_hero(key, fig=hp_hero_fig(), term="税別・保守運用は月5,000円〜"),
        st_sum("完成イメージを、|契約前に無料で|ご確認いただけます。", [
            ("対象となる企業", "ホームページに費用をかけても、|売上につながらない企業", "新規の制作と、作り直しの両方を承ります。引き継ぐページが多い場合は、事前にお見積もりします。"),
            ("標準で含む内容", "6つのページと、問い合わせフォーム", ""),
            ("契約前の確認", "無料の見本", ""),
            ("費用", "制作費5万円〜、|保守・運用 月5,000円〜（税別）", "")]),
        st_issue("閲覧されていても、|問い合わせに至らない。", hp_funnel(),
                 [("閲覧はあるが、|問い合わせがない", "誰に、何を伝えるかを決め、検討する順に並べます。"),
                  ("価格だけで|比較される", "選ばれている理由を伺い、伝える言葉と証拠を決めます。"),
                  ("公開後に、|情報が古くなる", "文章や写真を、月1回、当社が差し替えます。")], "先に整えるべきは、|見た目ではなく、|コミュニケーション設計です。", bad="費用の目安が見つからず、|58人のうち44人が離れています。"),
        hp_decide(),
        hp_trade(),
        st_case("直接の問い合わせが、|平均毎月約12件に|増加しました。", "当社がホームページを|作り直した実績です。", [case_row("reform", False)], "検索対策と合わせて実施した成果です。成果は、業種・地域・時期により異なります。"),
        st_figure("blueprint", "トップページの設計図（工務店の例）", "上から順に、|顧客の疑問に|答えます。", "1枚のページで、検討から相談までを進めます。", hp_blueprint([
            ("頼める会社か", "仕事の内容と対応地域を、最初の画面で伝えます。", "トップページの最初の画面。縦書きの見出し、座敷の写真、対応する仕事と地域"),
            ("ほかと何が違うか", "「丁寧」「安心」ではなく、47年、自社の大工4人、点検0円の事実で示します。", "この町の家を直して47年、自社の大工4人、床下の点検0円"),
            ("いくらかかるか", "料金が分からないことによる離脱を防ぎます。", "4つの工事の費用の目安"),
            ("近い事例はあるか", "築年、直した所、費用、工期をそろえ、依頼後の姿を示します。", "築年・費用・工期のついた3つの施工事例"),
            ("頼むとどうなるか", "手順と日数を示し、不安を解消します。", "当日の相談、2日以内の点検、1週間ほどで見積もり、契約後に工事の4つの手順"),
            ("どう相談するか", "電話とフォームから、相談方法を選べます。", "夕暮れの家の写真と、電話番号、フォームのボタン")])),
        hp_pages(),
        st_ops(key),
        st_why(key, "集客と採用の|支援経験をもとに、|選ばれる理由を|言葉にします。", [
            ("地域の実情に即した|構成", "静岡を拠点に、商圏と顧客に合う内容を設計します。"),
            ("検索と計測の|基本設定まで対応", "検索対策とアクセス解析の初期設定も、当社が行います。"),
            ("公開後の|更新まで対応", "不具合の対応と、文章や写真の差し替えを行います。")]),
        st_ways("文章の作成から|公開後の更新まで、|任せたい場合に適しています。", "独自のデザインや大規模な機能が必要な場合は、制作会社への依頼が適しています。", ["当社へ依頼", "制作会社へ依頼", "自社で制作|（作成ツール）"],
                [("適した状況", "費用を抑え、|短い期間で公開したい", "独自のデザインや|大規模な機能が必要", "制作と更新の担当者を|社内で確保できる"),
                 ("文章の作成", "○当社が作成", "範囲により|異なる", "△貴社で作成"),
                 ("デザイン", "整えた型をもとに、|色・写真・見せ方を調整", "○一からの設計も|依頼できる", "ツールの型から選択"),
                 ("契約前の確認", "○無料の見本", "会社により異なる", "○試しながら|制作できる"),
                 ("公開後の更新", "○月1回、当社で|差し替え", "契約により|異なる", "△貴社で更新"),
                 ("費用", "△制作費5万円〜、|月5,000円〜（税別）", "△内容に応じた|制作費", "○ツールの利用料")])]


STORY["website"] = dict(lead="貴社が選ばれる理由を、|顧客が検討する順に構成します。", secs=website_secs, flow=hp_flow("制作費5万円〜（税別）", ("事業の内容と|課題を共有", "会社の資料と|写真を提供", "プランの回数まで|修正")), css=("service-site",))


# ---------------------------------------------------------------- 採用ホームページ制作
def hp_jobs():
    """記録：求人サイトの検索結果。同じ職種・同じ条件が並び、違いが分からない（見本の画面）"""
    rows = [("旅館A", "1,200円〜", "週2日〜", "アットホームな職場です"), ("ホテルB", "1,200円〜", "週2日〜", "未経験の方も歓迎します"), ("貴社", "1,200円〜", "週2日〜", "明るく楽しい職場です"),
            ("旅館C", "1,220円〜", "週2日〜", "丁寧に指導します"), ("旅館D", "1,200円〜", "週3日〜", "やりがいのある仕事です")]
    li = "".join(f'<li{" class=is-own" if n == "貴社" else ""}><div><h3>接客スタッフ</h3><p>{"<b>貴社の求人</b>" if n == "貴社" else n}<span>みどり浜市</span></p></div><p class="hp-jobs__pay"><span>時給 {p}</span><span>{d}</span></p><p>{t}</p></li>' for n, p, d, t in rows)
    return f"""<div class="hp-jobs reveal"><div class="hp-jobs__bar"><p><span>接客スタッフ</span><span>みどり浜市</span><b>検索</b></p><ul><li class="is-on">アルバイト・パート</li><li>給与</li><li>こだわり条件</li></ul></div>
          <ul class="hp-jobs__list">{li}</ul>
          <p class="hp-jobs__none"><b>5件とも記載なし</b><span>任せる仕事の範囲</span><span>働いている人</span><span>忙しい時期</span></p></div>"""


def hp_recruit_hero():
    return shot("s-r-people", "働く人を紹介するページ。灯りのともる客室の写真と、入社の理由、大変だったこと、続けている理由", eager=True, cls="hp-hero__back") + shot("s-r-top", "旅館の採用ホームページのトップページ。「また来たよ」と言われる宿で働く、の見出しと、廊下・客室の写真", eager=True, cls="hp-hero__front")


def hp_path():
    """主役の図：応募から入社までの3つの時期に、見られる割合（調査）と、疑問に答えるページを対応させる"""
    v = lambda n: survey_value("recruit-site", n)
    rows = [("応募を|考えるとき", v("応募を考えるとき"), [("top", "トップ", "どのような会社か"), ("work", "仕事紹介", "自分に務まる仕事か"), ("people", "働く人", "どのような人と働くか"), ("terms", "募集要項", "条件は合っているか")]),
            ("面接の|準備をするとき", v("面接の準備をするとき"), [("faq", "よくある質問", "聞きにくい質問は"), ("form", "応募フォーム", "応募後の連絡はいつか")]),
            ("採用が|決まったあと", v("採用が決まったあと"), [("work", "仕事紹介", "入社後の働き方は"), ("terms", "募集要項", "初日までの流れは")])]
    li = ""
    for t, n, pages in rows:
        ps = "".join(f'<li><p>{e(q)}</p>{shot(f"s-r-{k}", "")}<h4>{e(name)}</h4></li>' for k, name, q in pages)
        li += f'<li><div class="hp-path__when"><h3>{e(t.replace("|", ""))}</h3><p>ホームページを見る人の<b>約{round(n / 10)}割</b>が確認</p></div><ol>{ps}</ol></li>'
    src = src_line("recruit-site", f"アルバイトを探す人に聞いた、2024年7〜8月の調査（複数回答）。会社のホームページや採用サイトを見る人（{v('見る'):g}％）のうち、応募を考えるときに見る人は90.9％、面接の準備は40.6％、採用が決まったあとは20.3％。")
    return f'<ol class="hp-path">{li}</ol>{src}'


def hp_real():
    """大変なことも載せる理由：求人票でよく使われる表現を、入社前に確かめられる事実に書き換える（旅館の制作例）"""
    rows = [("アットホームな|職場です", "仕事の始めに、食べられないものや記念日を、|全員で共有します。", "働き方が分かる"),
            ("繁忙期は|忙しくなります", "満室の日は、21時半まで座る時間がほとんどありません。|月に6日ほどです。", "負担が分かる"),
            ("未経験の方にも|丁寧に指導します", "着付けは、はじめの1週間、毎日指導します。|10日ほどで、一人で着られるようになります。", "慣れるまでが分かる")]
    tr = "".join(f'<tr><th scope="row"><small>求人票の表現</small>{lines_html(a)}</th><td><small>ホームページの記載</small><b>{lines_html(b)}</b><span>{e(c)}</span></td></tr>' for a, b, c in rows)
    return f"""    <section class="hp-real" id="real">
      <div class="container reveal"><div class="hp-real__head"><h2 class="st-h">{lines_html("大変なことも、|応募前に伝えます。")}</h2><div><p>仕事の実際を入社前に伝えると、期待とのずれが減り、職場になじみやすくなることが、研究で報告されています。</p>{proof_src("", [RJP_SRC])}</div></div>
        <table><caption class="visually-hidden">求人票の表現と、ホームページの記載の比較（旅館の制作例）</caption><tbody>{tr}</tbody></table></div>
    </section>"""


def hp_fee(key):
    """料金：制作費と、毎月の保守・運用を、含む内容と並べる"""
    d, c = WEB_DETAIL[key], dict(WEB_DETAIL[key]["included"])
    make, care, _ = first_year(d)
    cards = "".join(f'<li><h3>{e(p[0])}</h3><p class="hp-fee__num">{"<small>月</small>" if p[1].startswith("月") else ""}<b>{e(p[1].lstrip("月"))}</b><small>{e(p[2])}</small></p><ul>{"".join(f"<li>{lines_html(x)}</li>" for x in xs)}</ul></li>' for p, xs in zip(d["price"], d["fee_items"]))
    return f"""    <section class="sv-sec sv-sec--soft" id="price">
      <div class="container reveal">
        <div class="sv-price__top"><div><h2 class="sv-h">{lines_html(d["fee_title"])}</h2>{sv_terms()}</div></div>
        <div class="hp-fee"><ul>{cards}</ul><p class="hp-fee__year"><span>1年目の合計<small>制作費と、保守・運用12か月分</small></span><span><b>{make + care}</b>万円</span></p></div>
        <div class="hp-plan__foot"><p>撮影、ドメイン代などの実費は、別途お見積もりします。</p>{ask_btn(key)}</div>
        {sv_more("支援範囲の詳細", [(t, e(x)) for t, x in d["included"]] + [(t, e(x)) for t, x in d["spec"]])}
      </div>
    </section>"""


HP_PRICE = {"website": hp_plans, "recruit-site": hp_fee}

_INN = lambda what: f"旅館の採用ホームページの制作例。{what}"
RECRUIT_PAGES = [
    ("トップ", "どのような会社で、どのような人に来てほしいかを、最初の画面で伝えます。", "s-r-top", _INN("見出し、見学の申し込みボタンと、廊下・客室の写真")),
    ("仕事紹介", "任せる仕事の範囲と、1日の流れを示します。", "s-r-work", _INN("客室係の13時から21時30分までの仕事")),
    ("働く人", "入社の理由と、続けている理由を伝えます。", "s-r-people", _INN("客室係6年目の人の、入社の理由、大変だったこと、続けている理由")),
    ("募集要項", "給与の決まり方、休日、残業、選考の流れを明記します。", "s-r-terms", _INN("時給、働く時間、休み、残業、通い方と、選考の流れ")),
    ("よくある質問", "面接では聞きにくい質問に、5問まで回答します。", "s-r-faq", _INN("忙しい日、着物、急な休み、退職についての質問と回答")),
    ("応募フォーム", "応募したあとの連絡の時期を、フォームの隣に示します。", "s-r-form", _INN("応募後の3つの連絡と、入力フォーム")),
]


def recruit_site_secs(key):
    return [
        st_hero(key, fig=hp_recruit_hero(), term="制作費と、毎月の保守運用費（税別）"),
        st_sum("求人票では伝わらない|仕事の実像を、|応募前に示します。", [
            ("対象となる企業", "求人に費用をかけても、|自社に合う人材と出会えない企業", "会社のホームページがない場合も承ります。"),
            ("標準で含む内容", "6つのページと、応募フォーム", ""),
            ("契約前の確認", "無料の見本", ""),
            ("費用", "制作費10万円、|保守・運用 月5,000円（税別）", "")]),
        st_issue("条件だけでは、|他社との違いが|伝わらない。", hp_jobs(),
                 [("応募はあっても、|求める人物像と|合わない", "活躍している方の仕事の進め方を掲載します。"),
                  ("面接や内定のあとに|辞退される", "内定後に比べられる、働く人と会社の方針を掲載します。"),
                  ("入社後、|早期に離職する", "仕事の大変な点も、応募前に伝えます。")], "目指すのは、|応募の数ではなく、|入社後の活躍です。", bad="5社とも同じ条件で、|貴社を選ぶ理由が分かりません。"),
        st_case("直接の応募が、|毎月届くように|なりました。", "当社が採用ホームページを|制作した実績です。", [case_row("ryokan", False)], "直接の応募は、求人サイトなどを通さない応募です。成果は、業種・地域・時期により異なります。"),
        st_plan("制作の前に、|伝える相手と事実を|決定します。", "整った画面だけでは、自社に合う人の応募は増えません。",
                [("どのような人に|来てほしいか", "活躍している方に共通する、仕事の進め方", "求める人物像と、|伝える内容の優先順位"),
                 ("応募の決め手に|なる事実は何か", "長く働く方が、入社し、続けている理由", "トップページの見出しと、|働く人の紹介"),
                 ("入社前に伝える|大変なことは何か", "忙しい時期と、慣れるまでの期間", "仕事紹介と、|よくある質問の記載")],
                "標準で含まれる6ページ", "旅館の制作例です。", RECRUIT_PAGES),
        st_figure("path", "疑問と、答えるページの対応", "応募前から入社まで、|疑問に答え続けます。", "求職者は、応募を決めたあとも、会社のホームページを確認しています。", hp_path()),
        hp_real(),
        st_ops(key),
        st_free(key, "採用ホームページ|のみのご依頼も|承ります。", "求人サイトの掲載が終わったあとも、契約期間中は応募を受け付けられます。", "px-meeting-plants", "木の長い机に観葉植物が置かれた、明るい会議室", 2000, 1333),
        st_why(key, "集客と採用の|支援経験をもとに、|貴社で働く理由を|言葉にします。", [
            ("地域の実情に即した|内容", "静岡を拠点に、商圏と人員体制に合う内容を設計します。"),
            ("ヒアリングから|文章を作成", "貴社で原稿をご用意いただく必要はありません。"),
            ("公開後の|更新まで対応", "不具合の対応と、文章や写真の差し替えを行います。")]),
        st_ways("仕事と人を伝える場合は、|採用ホームページが|適しています。", "急ぎの募集には求人サイト、募集要項のみの掲載には会社のホームページへの追加が適しています。", ["採用ホームページ", "求人サイトのみ", "会社のホームページに|1ページ追加"],
                [("適した状況", "条件以外の理由でも|選ばれたい", "急ぎで募集し、|多くの求職者に知らせたい", "掲載する内容が|募集要項のみ"),
                 ("求職者との接点", "△求人サイトや広告からの|案内が必要", "○サイト内の検索で|表示", "△会社のホームページの|閲覧者が中心"),
                 ("仕事と人の紹介", "○6ページで|詳しく掲載", "掲載枠の範囲で紹介", "1ページの範囲で紹介"),
                 ("掲載する期間", "○契約期間中は|継続して掲載", "プランにより|異なる", "○継続して掲載"),
                 ("応募の受付", "○専用の応募フォーム", "○サイトの応募機能", "フォームの設置状況に|より異なる"),
                 ("費用", "△制作費10万円、|月5,000円（税別）", "プランにより|異なる", "△ページの追加費用")])]


STORY["recruit-site"] = dict(lead="来てほしい人が応募を決めるまでの疑問に、|6つのページで回答します。", secs=recruit_site_secs, css=("service-site",),
                             flow=hp_flow("制作費10万円（税別）", ("職種と採用の|課題を共有", "ヒアリングと|写真の提供", "3回まで修正")))
