# -*- coding: utf-8 -*-
# build.py の一部：戦略・採用戦略のページの、分析の進め方。単独では動かない。見た目は css/service-analysis.css
#
# 組み立て（手本：docs/service-pages/design-patterns.md「参考：andplus.co.jp」。人の指摘 2026-12-25「説明の内容が浅すぎる」）
#   全体の流れの図 → 段階ごとに「なぜやるか → 図 → 手法の名前と、何をして何を決めるか → 計画書に残るページ（絵）」の順でそろえる
#   分析の名前と項目を並べるだけにしない。「調べた結果を、どう判断するか」まで書く
#   架空の会社の例にしない（人の指摘 2026-12-25「事例ベースではチープに見える。専門家的に見せよう」）
#   使う手法は、戦略を練るときに基本すべて行うもの（人の確認 2026-12-25）


# 計画書に残るページ → 見本の画像（tools/samples/plan.html）
SHEETS = {"市場の見通し": "market", "競合の比較": "rivals", "選ばれる理由の仮説": "reason", "伸ばす強み": "strong", "直す課題": "fix", "やめること": "stop",
          "お客様の9分類": "who", "お客様への約束": "promise", "相手ごとの伝え方": "later", "施策の順番": "order", "予算の配分": "budget", "毎月見る数字": "watch"}


def chapter(sid, no, title, why, body, methods, doc, cls="", fold=""):
    """段階1つ分。why＝なぜやるか（段落の列）、methods＝[(手法, 何をして何を決めるか)]、doc＝計画書に残るページ（SHEETS の名前。1枚ずつ横幅いっぱいで切り替える。小さく並べると文字が読めない。人の指摘 2026-12-26）、fold＝手法を開く欄にまとめるときの見出し（図と表だけで文字が多い段階）"""
    ps = "".join(f"<p>{e(p)}</p>" for p in why)
    ms = "".join(f"<div><dt>{e(n)}</dt><dd>{e(x)}</dd></div>" for n, x in methods)
    way = sv_more(fold, [(n, e(x)) for n, x in methods]) if fold else f'<dl class="sa-ms">{ms}</dl>'
    tabs = "".join(f'<label><input type="radio" name="doc-{sid}"{" checked" if not i else ""}><span>{e(x)}</span></label>' for i, x in enumerate(doc))
    dd = "".join(f'<a href="images/samples/p-{SHEETS[x]}.webp" target="_blank" rel="noopener">{shot("p-" + SHEETS[x], f"計画書の「{x}」のページの見本")}</a>' for x in doc)
    return f"""    <section class="sv-sec sa-ch{" " + cls if cls else ""}" id="{sid}">
      <div class="container reveal">
        <div class="sa-head"><div><p class="sa-no">段階<b>{no}</b></p><h2 class="sv-h">{lines_html(title)}</h2></div><div class="sa-why">{ps}</div></div>
        {body}
        {way}
        <fieldset class="sa-doc"><legend>計画書に残るページ</legend><div class="sa-doc__tabs">{tabs}</div><div class="sa-doc__pages">{dd}</div></fieldset>
      </div>
    </section>"""


def strategy_flow(d):
    phases = [("env", "環境を|調べる", ["PEST分析", "5フォース分析", "3C分析"], "選ばれる理由の仮説"), ("strong", "強みを|見極める", ["SWOT分析", "バリューチェーン分析"], "伸ばす強みと、直す課題"),
              ("aim", "誰に、何を、|どう届けるか", ["顧客の9分類", "STP分析"], "来てほしい人と、伝えること"), ("act", "施策に|落とす", ["4P・4C分析", "AIDMA・AISAS・SIPS"], "施策の順番と、予算")]
    li = "".join(f'<li><a href="#{sid}"><b>{i}</b><h3>{lines_html(t)}</h3><ul>{"".join(f"<li>{e(m)}</li>" for m in ms)}</ul><p><span>決まること</span>{e(out)}</p></a></li>' for i, (sid, t, ms, out) in enumerate(phases, 1))
    body = f'<div class="sc-flow">{person("c-strategists")}<ol>{li}</ol><p class="sc-flow__back">毎月の結果を見て、仮説が外れていたら、前の段階へ戻って直します</p></div>'
    return sec("flow4", "施策は、|最後に決めます。", body, "sv-case", "先に広告やSNSを決めると、誰に何を伝えるかが、施策ごとにばらばらになります。だから、調べることから始めます。")


def three_c(sides):
    """3C：人物の立つ3つの円。お客様（働く人）と自社の円が重なる所が、選ばれる理由。sides は (絵, 名前, 英語, 確かめる問い) を、相手・自社・競合の順で"""
    lens = '<svg class="c3-win" viewBox="0 0 110 291" aria-hidden="true"><path d="M55,0 A220,220 0 0 1 55,291 A220,220 0 0 1 55,0 Z"/></svg><b class="c3-word">選ばれる理由</b>'
    li = "".join(f'<li class="is-{c}"><div class="c3-disc">{person(p)}{lens if c == "you" else ""}</div><div><h3>{e(t)}<small>{en}</small></h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div></li>' for c, (p, t, en, xs) in zip(("you", "own", "other"), sides))
    return f'<ol class="sc-c3">{li}</ol>'


def sheet_fig(name, alt):
    """計画書のページを1枚だけ、大きく見せる。押すと原寸"""
    return f'<figure class="th-sheet"><a href="images/samples/p-{name}.webp" target="_blank" rel="noopener">{shot("p-" + name, alt)}</a></figure>'


def lacks(title, rows):
    """選ばれる理由の3つの条件と、1つ欠けたときに起きること"""
    li = "".join(f"<li><h4>{e(a)}</h4><p>{e(b)}</p></li>" for a, b in rows)
    return f'<div class="sa-lack"><h3>{lines_html(title)}</h3><ul>{li}</ul></div>'


def strategy_issue(d):
    """解く問い：売上が止まった理由の仮説 → 本当なら数字はどう動くか → 解く問い。外れたと分かる形で仮説を立てる"""
    rows = [("需要そのものが減った", "検索される回数も、同業の売上も減っている", "伸びている需要へ、どう移るか"),
            ("競合に負けるようになった", "見積もりの数は同じで、契約だけが減っている", "誰に、何が理由で負けているか"),
            ("見つけてもらえていない", "見積もりに進んだ人は、前と同じ割合で契約になる", "探し始めた人に、どこで出会うか"),
            ("手が足りない", "断った仕事や、待たせた仕事が増えている", "どの仕事を減らし、何に手を回すか")]
    tr = "".join(f'<tr><th scope="row">{e(a)}</th><td data-h="当てはまるなら、数字に表れること">{e(b)}</td><td data-h="解く問い" class="is-q">{e(c)}</td></tr>' for a, b, c in rows)
    body = f"""<div class="th-issue"><table class="th-whw"><thead><tr><th scope="col"><span>理由の仮説</span></th><th scope="col"><span>当てはまるなら、数字に表れること</span></th><th scope="col"><span>解く問い</span></th></tr></thead><tbody>{tr}</tbody></table>
          {sheet_fig("issue", "計画書の「解く問い」のページの見本。4つの仮説を数字で確かめ、見つけてもらえていないことに絞っている")}</div>"""
    return sec("issue", "対策を考える前に、|解く問いを|1つに絞ります。", body, "sv-sec--soft", "「問い合わせを増やしたい」は、まだ願いです。同じ売上の減り方でも、理由が違えば、することは逆になります。仮説を並べ、数字で1つずつ消していきます。")


def strategy_env(d):
    body = three_c([("c-customers", "市場・顧客", "Customer", ["何に困って、探し始めるか", "何と比べて、何が決め手になるか", "この需要は、増えているか"]),
                    ("c-carpenter", "自社", "Company", ["選んだ人は、何が理由だったか", "競合に、真似できない所は何か", "今の人数で、続けられるか"]),
                    ("c-other", "競合", "Competitor", ["代わりに、誰が選ばれているか", "お客様を、どこから集めているか", "口コミの不満は、何か"])])
    body += lacks("条件が1つ欠けると、|選ばれる理由に|なりません。", [("競合にもできる", "違いが伝わらず、価格で比べられます"), ("お客様が望んでいない", "良さを説明しても、買う理由になりません"), ("自社では続けられない", "約束を守れず、評判を落とします")])
    return chapter("env", 1, "環境を|調べる", ["問い合わせが減った理由は、社内だけを見ても分かりません。需要が減ったのか、競合が増えたのか、お客様の選び方が変わったのか。原因が違えば、打つ手も変わります。", "世の中、業界、お客様と競合の順に、外側から調べます。"], body,
                   [("PEST分析", "法律・景気・人口・技術の変化から、これから先の売上を左右するものを選びます。"), ("5フォース分析", "同業・新規・代わりの商品・買い手・仕入先から、利益が残りにくい理由を探します。"),
                    ("3C分析", "お客様が望み、競合にはできないことを、選ばれる理由の仮説にします。")], ["市場の見通し", "競合の比較", "選ばれる理由の仮説"], "sv-sec--soft")


def strategy_strong(d):
    cells = [("強み × 機会", "攻める", "伸びる需要に、強みをぶつけます。予算は、まずここに使います。"), ("強み × 脅威", "違いを出す", "価格の比べ合いになる前に、競合との違いを伝えます。"),
             ("弱み × 機会", "補う", "取りこぼしている需要のために、足りない所を直します。"), ("弱み × 脅威", "手を引く", "続けても勝てない仕事は、減らすか、ほかに任せます。")]
    li = "".join(f"<li><span>{e(a)}</span><h3>{e(b)}</h3><p>{e(c)}</p></li>" for a, b, c in cells)
    body = f'<div class="sa-swot"><p class="sa-x"><b>機会<small>追い風</small></b><b>脅威<small>向かい風</small></b></p><p class="sa-y"><b>強み</b><b>弱み</b></p><ul>{li}</ul></div>'
    return chapter("strong", 2, "強みを|見極める", ["社内で挙げた長所が、そのまま強みになるとは限りません。お客様が選んだ理由になっていて、競合が簡単に真似できないものだけを、強みと呼びます。", "見つけた強みは、市場の動きと掛け合わせて、打つ手に変えます。"], body,
                   [("SWOT分析", "強みと弱み、機会と脅威を書き出して終わりにせず、掛け合わせて4つの打つ手に分けます。"), ("バリューチェーン分析", "仕入れから、納めたあとの対応までを工程に分けます。お客様が価値を感じる工程と、費用ばかりかかる工程を見分けます。"), ("仕事ごとの採算", "お客様の満足と、残る利益の2つで仕事を分けます。喜ばれても利益が残らない仕事は、価格か頼み方を変えます。")], ["伸ばす強み", "直す課題", "やめること"])


def strategy_aim(d):
    rows = [("いつも頼む人", "続けて頼むと、良くなること", "SNS運用、LINEでのお知らせ"), ("前に頼んだ人", "前と変わったこと、今頼めること", "はがき、メール"),
            ("知っているが、頼んでいない人", "料金の目安、似た事例、頼み方", "ホームページ制作、Googleマップ対策"), ("御社を知らない人", "その困りごとに、答えられること", "検索広告、SEO対策、SNS広告")]
    body = strategy_who() + f'<div class="th-next"><h3>相手が変われば、伝えることも、届け方も変わります</h3>{whw(rows, (("WHO", "誰に"), ("WHAT", "何を伝えるか"), ("HOW", "どう届けるか")))}</div>'
    return chapter("aim", 3, "誰に、何を、|どう届けるか", ["「60代の男性」のような分け方では、何を伝えればよいかは決まりません。同じ人でも、雨漏りした夜と、老後の家を考える休日では、選ぶ会社が変わるからです。", "まず、困る場面とそのときの気持ちで需要を分けます。次に、御社との関係で9つに分け、誰に動いてもらうと利益が残るかを決めます。"], body,
                   [("市場を分ける（S）", "困る場面と、そのときの気持ちで分けます。年代や性別は、広告を届けるときに使います。"), ("相手を選ぶ（T）", "需要の大きさ、勝てる見込み、残る利益の3つで選びます。大きな需要でも、勝てる理由がなければ追いません。"), ("立ち位置を決める（P）", "その場面で、何と比べられるかを先に決めます。比べる相手が変われば、伝える違いも変わります。")], ["お客様の9分類", "相手ごとの伝え方", "お客様への約束"], "sv-sec--soft", "STP分析で、確かめること")


def strategy_act(d):
    rows = [("製品", "Product", "機能だけを並べて、|何が良くなるかを書いていない", "得られる価値", "Customer Value"), ("価格", "Price", "総額が分からず、|問い合わせる前に離れる", "かかる負担", "Cost"),
            ("流通", "Place", "電話でしか頼めず、|夜に探す人が離れる", "買いやすさ", "Convenience"), ("販促", "Promotion", "知らせるだけで、|質問に答える場所がない", "対話", "Communication")]
    li = "".join(f'<li><h3>{e(a)}<small>{en}</small></h3><p>{lines_html(q)}</p><h3>{e(b)}<small>{en2}</small></h3></li>' for a, en, q, b, en2 in rows)
    head = f'<div class="p4-head"><p><span><b>4P</b>会社から見る</span>{person("c-planners")}</p><p><span><b>4C</b>お客様から見る</span>{person("c-couple")}</p></div>'
    paths = [("AIDMA", "広告や店頭で知り、あとで買う商品", ["注意", "興味", "欲求", "記憶", "行動"]), ("AISAS", "検索して、比べてから決める商品", ["注意", "興味", "検索", "行動", "共有"]), ("SIPS", "SNSの共感から広がる商品", ["共感", "確認", "参加", "共有"])]
    pl = "".join(f'<li><div><h4>{n}</h4><p>{e(w)}</p></div><ol>{"".join(f"<li>{e(s)}</li>" for s in ss)}</ol></li>' for n, w, ss in paths)
    body = f'<div class="sc-p4">{head}<h3 class="p4-gap">よくある、ずれ</h3><ol>{li}</ol></div><div class="sa-path"><h3>買うまでの動きは、商品で変わります</h3><ul>{pl}</ul></div>'
    return chapter("act", 4, "施策に|落とす", ["ここで初めて、ホームページや広告の話をします。会社の側から見た4つと、お客様の側から見た4つを並べ、ずれている所から直します。", "次に、知ってから買うまでをたどります。途中で離れる人が多い所へ、先に予算を使います。"], body,
                   [("4P・4C分析", "商品・価格・売る場所・伝え方が、同じお客様に向いているかを確かめます。"), ("AIDMA・AISAS・SIPS", "商品に合う型を選び、段階ごとに、毎月見る数字を1つ決めます。")], ["施策の順番", "予算の配分", "毎月見る数字"])


def strategy_tree(d):
    """ロジックツリー：売上を漏れなく分け、止まっている数字ごとに、先に打つ手を変える"""
    pages = {k: f'<a href="service-{k}.html">{n}</a>' for k, n in (("search-ads", "検索広告"), ("seo", "SEO対策"), ("map", "Googleマップ対策"), ("website", "ホームページ制作"), ("sns", "SNS運用"))}
    leaf = [("見た人の数", "少ないとき", pages["search-ads"] + pages["seo"] + pages["map"]), ("問い合わせる割合", "低いとき", pages["website"]), ("契約になる割合", "低いとき", "<span>見積もりと説明の見直し</span>")]
    lf = "".join(f"<li><h4>{e(a)}</h4><p>{e(b)}</p><div>{c}</div></li>" for a, b, c in leaf)
    body = f"""<div class="sa-tree"><p class="is-root">売上</p>
          <div class="sa-tree__two"><div><h3>お客様の数</h3><div class="sa-tree__two"><div class="is-new"><h3>新しいお客様</h3><ul>{lf}</ul></div><div><h3>戻ってくるお客様</h3><ul><li><h4>また来る割合</h4><p>低いとき</p><div>{pages["sns"]}</div></li></ul></div></div></div>
          <div><h3>1人あたりの金額</h3><ul><li><h4>選ばれる商品</h4><p>安い物に偏るとき</p><div><span>商品と価格の見直し</span></div></li></ul></div></div></div>"""
    return sec("data", d["claim"]["title"] + "。", body, "sv-case sc-dark", "ロジックツリーで、売上を漏れも重なりもない形（MECE）に分けます。どの数字が止まっているかで、先に頼む仕事が変わります。")


def recruit_plan_three(d):
    body = three_c([("r-seeker", "働く人", "Candidate", ["なぜ、今の仕事を辞めたいか", "何と比べて、何で決めるか", "求人を、どこで探しているか"]),
                    ("r-pair", "自社", "Company", ["長く働く人は、何が理由か", "入ってすぐ辞めた人は、何が理由か", "条件のうち、変えられるのは何か"]),
                    ("r-other", "ほかの求人", "Competitor", ["同じ人を、どの会社が募集しているか", "給与と休みは、どれだけ違うか", "求人票に、書いていないことは何か"])])
    body += lacks("条件が1つ欠けると、|働く理由に|なりません。", [("ほかの求人にもある", "違いが伝わらず、時給で比べられます"), ("働く人が望んでいない", "魅力として書いても、応募の理由になりません"), ("実際の職場と違う", "入ったあとに、すぐ辞める原因になります")])
    return sec("three", "御社で働く理由を、|見つけます。", body, "sv-sec--soft", "3C分析：働く人が望み、ほかの求人にはなく、御社にあることを探します。給与で勝てないときほど、ここから始めます。")
