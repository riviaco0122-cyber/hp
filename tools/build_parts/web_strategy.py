# -*- coding: utf-8 -*-
# build.py の一部：戦略・採用戦略のページの、分析の進め方。単独では動かない。見た目は css/service-analysis.css
#
# 組み立て（手本：docs/service-pages/design-patterns.md「参考：andplus.co.jp」。人の指摘 2026-12-25「説明の内容が浅すぎる」）
#   全体の流れの図 → 段階ごとに「なぜやるか → 図 → 手法の名前と、何をして何を決めるか → 計画書に残るページ（絵）」の順でそろえる
#   分析の名前と項目を並べるだけにしない。「調べた結果を、どう判断するか」まで書く
#   架空の会社の例にしない（人の指摘 2026-12-25「事例ベースではチープに見える。専門家的に見せよう」）
#   使う手法は、戦略を練るときに基本すべて行うもの（人の確認 2026-12-25）


# 計画書のページの絵。中身の文は入れず、何が描かれたページかだけを伝える（色は CSS のクラスで付ける：g 緑・s くすんだ緑・c 朱・l 線・b 地）
def _sheet_art():
    def bar(x, y, w, h, c): return f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    def rows(y0, n, x, w, c, step=18, h=6): return "".join(bar(x, y0 + i * step, w - (i % 2) * 24, h, c) for i in range(n))
    grid = lambda hit: "".join(bar(12 + c * 60, 12 + r_ * 25, 56, 21, "c" if (r_, c) == hit else "g" if r_ == 0 else "s" if c == 0 else "b") for r_ in range(4) for c in range(3))
    return {
        "市場の見通し": '<path class="l" d="M16,12V100H190"/><path class="ln-s" d="M22,40L70,48L118,66L184,84"/><path class="ln-c" d="M22,86L70,76L118,50L184,24"/>',
        "競合の比較": grid((2, 2)),
        "選ばれる理由の仮説": '<circle class="s" cx="76" cy="56" r="42"/><circle class="b" cx="124" cy="56" r="42"/><path class="c" d="M100,21.5A42,42 0 0 1 100,90.5A42,42 0 0 1 100,21.5Z"/>',
        "伸ばす強み": bar(16, 16, 164, 16, "c") + bar(16, 42, 118, 16, "g") + bar(16, 68, 84, 16, "s") + bar(16, 94, 50, 8, "b"),
        "直す課題": "".join(f'<circle class="{c}" cx="24" cy="{22 + i * 23}" r="7"/>' for i, c in enumerate("cgss")) + rows(19, 4, 42, 140, "b", 23),
        "やめること": rows(20, 4, 20, 156, "b", 23) + '<path class="ln-c" d="M14,46H172M14,92H172"/>',
        "来てほしいお客様": '<circle class="g" cx="46" cy="36" r="18"/><path class="g" d="M16,98C16,70 76,70 76,98Z"/>' + rows(24, 4, 96, 88, "s"),
        "お客様への約束": '<path class="g" d="M16,14H184V78H112L100,94L88,78H16Z"/><path class="w" d="M34,34H166V41H34ZM34,53H128V60H34Z"/>',
        "後回しにする相手": bar(16, 14, 78, 84, "g") + bar(106, 14, 78, 24, "b") + bar(106, 44, 78, 24, "b") + bar(106, 74, 78, 24, "b"),
        "施策の順番": '<path class="l" d="M58,8V104M100,8V104M142,8V104"/>' + bar(16, 16, 58, 15, "c") + bar(58, 40, 70, 15, "g") + bar(100, 64, 84, 15, "s") + bar(142, 88, 42, 12, "b"),
        "予算の配分": bar(16, 30, 84, 48, "c") + bar(102, 30, 50, 48, "g") + bar(154, 30, 30, 48, "s") + rows(90, 1, 16, 168, "b"),
        "毎月見る数字": "".join(bar(22 + i * 28, 98 - h, 18, h, "c" if i == 5 else "s") for i, h in enumerate((24, 34, 30, 46, 58, 76))) + '<path class="l" d="M14,99H190"/>',
    }


SHEET_ART = _sheet_art()


def chapter(sid, no, title, why, body, methods, doc, cls=""):
    """段階1つ分。why＝なぜやるか（段落の列）、methods＝[(手法, 何をして何を決めるか)]、doc＝計画書に残るページ（SHEET_ART の名前）"""
    ps = "".join(f"<p>{e(p)}</p>" for p in why)
    ms = "".join(f"<div><dt>{e(n)}</dt><dd>{e(x)}</dd></div>" for n, x in methods)
    dd = "".join(f'<li><h4>{lines_html(x)}</h4><svg viewBox="0 0 200 112" aria-hidden="true">{SHEET_ART[x.replace("|", "")]}</svg></li>' for x in doc)
    return f"""    <section class="sv-sec sa-ch{" " + cls if cls else ""}" id="{sid}">
      <div class="container reveal">
        <div class="sa-head"><div><p class="sa-no">段階<b>{no}</b></p><h2 class="sv-h">{lines_html(title)}</h2></div><div class="sa-why">{ps}</div></div>
        {body}
        <dl class="sa-ms">{ms}</dl>
        <div class="sa-doc"><h3>{lines_html("計画書に|残るページ")}</h3><ul>{dd}</ul></div>
      </div>
    </section>"""


def strategy_flow(d):
    phases = [("env", "環境を|調べる", ["PEST分析", "5フォース分析", "3C分析"], "選ばれる理由の仮説"), ("strong", "強みを|見極める", ["SWOT分析", "バリューチェーン分析"], "伸ばす強みと、直す課題"),
              ("aim", "狙いを|定める", ["STP分析"], "来てほしいお客様"), ("act", "施策に|落とす", ["4P・4C分析", "AIDMA・AISAS・SIPS"], "施策の順番と、予算")]
    li = "".join(f'<li><a href="#{sid}"><b>{i}</b><h3>{lines_html(t)}</h3><ul>{"".join(f"<li>{e(m)}</li>" for m in ms)}</ul><p><span>決まること</span>{e(out)}</p></a></li>' for i, (sid, t, ms, out) in enumerate(phases, 1))
    body = f'<div class="sc-flow">{person("c-strategists")}<ol>{li}</ol><p class="sc-flow__back">毎月の結果を見て、仮説が外れていたら、前の段階へ戻って直します</p></div>'
    return sec("flow4", "施策は、|最後に決めます。", body, "sv-case", "先に広告やSNSを決めると、誰に何を伝えるかが、施策ごとにばらばらになります。だから、調べることから始めます。")


def three_c(sides):
    """3C：人物の立つ3つの円。お客様（働く人）と自社の円が重なる所が、選ばれる理由。sides は (絵, 名前, 英語, 確かめる問い) を、相手・自社・競合の順で"""
    lens = '<svg class="c3-win" viewBox="0 0 110 291" aria-hidden="true"><path d="M55,0 A220,220 0 0 1 55,291 A220,220 0 0 1 55,0 Z"/></svg><b class="c3-word">選ばれる理由</b>'
    li = "".join(f'<li class="is-{c}"><div class="c3-disc">{person(p)}{lens if c == "you" else ""}</div><div><h3>{e(t)}<small>{en}</small></h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div></li>' for c, (p, t, en, xs) in zip(("you", "own", "other"), sides))
    return f'<ol class="sc-c3">{li}</ol>'


def lacks(title, rows):
    """選ばれる理由の3つの条件と、1つ欠けたときに起きること"""
    li = "".join(f"<li><h4>{e(a)}</h4><p>{e(b)}</p></li>" for a, b in rows)
    return f'<div class="sa-lack"><h3>{lines_html(title)}</h3><ul>{li}</ul></div>'


def strategy_env(d):
    body = three_c([("c-customers", "市場・顧客", "Customer", ["何に困って、探し始めるか", "何と比べて、何が決め手になるか", "この需要は、増えているか"]),
                    ("c-carpenter", "自社", "Company", ["選んだ人は、何が理由だったか", "競合に、真似できない所は何か", "今の人数で、続けられるか"]),
                    ("c-other", "競合", "Competitor", ["代わりに、誰が選ばれているか", "お客様を、どこから集めているか", "口コミの不満は、何か"])])
    body += lacks("条件が1つ欠けると、|選ばれる理由に|なりません。", [("競合にもできる", "違いが伝わらず、価格で比べられます"), ("お客様が望んでいない", "良さを説明しても、買う理由になりません"), ("自社では続けられない", "約束を守れず、評判を落とします")])
    return chapter("env", 1, "環境を|調べる", ["問い合わせが減った理由は、社内だけを見ても分かりません。需要が減ったのか、競合が増えたのか、お客様の選び方が変わったのか。原因が違えば、打つ手も変わります。", "世の中、業界、お客様と競合の順に、外側から調べます。"], body,
                   [("PEST分析", "法律・景気・人口・技術の変化から、これから先の売上を左右するものを選びます。"), ("5フォース分析", "同業者、新しく入る会社、代わりの商品、買い手、仕入先を見て、利益が残りにくい理由を探します。"),
                    ("3C分析", "お客様が望み、競合にはできないことを、選ばれる理由の仮説にします。")], ["市場の見通し", "競合の比較", "選ばれる|理由の仮説"], "sv-sec--soft")


def strategy_strong(d):
    cells = [("強み × 機会", "攻める", "伸びる需要に、強みをぶつけます。予算は、まずここに使います。"), ("強み × 脅威", "違いを出す", "価格の比べ合いになる前に、競合との違いを伝えます。"),
             ("弱み × 機会", "補う", "取りこぼしている需要のために、足りない所を直します。"), ("弱み × 脅威", "手を引く", "続けても勝てない仕事は、減らすか、ほかに任せます。")]
    li = "".join(f"<li><span>{e(a)}</span><h3>{e(b)}</h3><p>{e(c)}</p></li>" for a, b, c in cells)
    body = f'<div class="sa-swot"><p class="sa-x"><b>機会<small>追い風</small></b><b>脅威<small>向かい風</small></b></p><p class="sa-y"><b>強み</b><b>弱み</b></p><ul>{li}</ul></div>'
    return chapter("strong", 2, "強みを|見極める", ["社内で挙げた長所が、そのまま強みになるとは限りません。お客様が選んだ理由になっていて、競合が簡単に真似できないものだけを、強みと呼びます。", "見つけた強みは、市場の動きと掛け合わせて、打つ手に変えます。"], body,
                   [("SWOT分析", "強みと弱み、機会と脅威を書き出して終わりにせず、掛け合わせて4つの打つ手に分けます。"), ("バリューチェーン分析", "仕入れから、納めたあとの対応までを工程に分けます。お客様が価値を感じる工程と、費用ばかりかかる工程を見分けます。")], ["伸ばす強み", "直す課題", "やめること"])


def strategy_aim(d):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/><text x="{x}" y="{y + 6}">競合{n}</text>' for x, y, r, n in ((190, 330, 52, "A"), (310, 262, 44, "B"), (250, 128, 40, "C"), (590, 338, 46, "D")))
    svg = f'<svg viewBox="0 0 760 460" role="img" aria-label="横に価格で選ばれるか中身で選ばれるか、縦に専門か幅広いかを取り、競合を並べた図。専門で、中身で選ばれる所が空いている"><rect class="m-bg" width="760" height="460"/><path class="m-ax" d="M60,230H700M380,40V420"/><g class="m-co">{dots}</g><ellipse class="m-me" cx="566" cy="112" rx="122" ry="62"/><text class="m-word" x="566" y="122">空いている所</text><g class="m-t"><text x="380" y="28">専門に絞る</text><text x="380" y="447">幅広く受ける</text><text class="is-l" x="24" y="216">価格で選ばれる</text><text class="is-r" x="736" y="216">中身で選ばれる</text></g></svg>'
    crit = [("人数", "続けていけるだけの人がいるか"), ("強み", "その人の決め手に、強みが合うか"), ("届く方法", "検索・地図・広告・紹介で届くか"), ("利益", "かけた費用より、多く残るか")]
    body = f'<div class="sa-aim"><figure class="sa-map">{svg}<figcaption>図は、考え方の見本です</figcaption></figure><div><h3>相手を選ぶ、4つの基準</h3><dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in crit)}</dl></div></div>'
    return chapter("aim", 3, "狙いを|定める", ["「どなたでもどうぞ」では、自分に向けた話だと思ってもらえません。人も予算も限られる会社ほど、誰に来てほしいかを先に絞ります。", "絞っても、ほかのお客様を断るわけではありません。最初に伝える相手を決める、ということです。"], body,
                   [("市場を分ける（S）", "年齢や地域だけで分けず、困りごとと、探し始めるきっかけで分けます。"), ("相手を選ぶ（T）", "分けた相手を、上の4つの基準で比べて選びます。"), ("立ち位置を決める（P）", "お客様が比べるときの軸を2つ選び、競合のいない所を探します。")], ["来てほしい|お客様", "お客様への|約束", "後回しに|する相手"], "sv-sec--soft")


def strategy_act(d):
    rows = [("製品", "Product", "機能だけを並べて、|何が良くなるかを書いていない", "得られる価値", "Customer Value"), ("価格", "Price", "総額が分からず、|問い合わせる前に離れる", "かかる負担", "Cost"),
            ("流通", "Place", "電話でしか頼めず、|夜に探す人が離れる", "買いやすさ", "Convenience"), ("販促", "Promotion", "知らせるだけで、|質問に答える場所がない", "対話", "Communication")]
    li = "".join(f'<li><h3>{e(a)}<small>{en}</small></h3><p>{lines_html(q)}</p><h3>{e(b)}<small>{en2}</small></h3></li>' for a, en, q, b, en2 in rows)
    head = f'<div class="p4-head"><p><span><b>4P</b>会社から見る</span>{person("c-planners")}</p><p><span><b>4C</b>お客様から見る</span>{person("c-couple")}</p></div>'
    paths = [("AIDMA", "広告や店頭で知り、あとで買う商品", ["注意", "興味", "欲求", "記憶", "行動"]), ("AISAS", "検索して、比べてから決める商品", ["注意", "興味", "検索", "行動", "共有"]), ("SIPS", "SNSの共感から広がる商品", ["共感", "確認", "参加", "共有"])]
    pl = "".join(f'<li><div><h4>{n}</h4><p>{e(w)}</p></div><ol>{"".join(f"<li>{e(s)}</li>" for s in ss)}</ol></li>' for n, w, ss in paths)
    body = f'<div class="sc-p4">{head}<h3 class="p4-gap">よくある、ずれ</h3><ol>{li}</ol></div><div class="sa-path"><h3>買うまでの動きは、商品で変わります</h3><ul>{pl}</ul></div>'
    return chapter("act", 4, "施策に|落とす", ["ここで初めて、ホームページや広告の話をします。会社の側から見た4つと、お客様の側から見た4つを並べ、ずれている所から直します。", "次に、知ってから買うまでをたどります。途中で離れる人が多い所へ、先に予算を使います。"], body,
                   [("4P・4C分析", "商品・価格・売る場所・伝え方が、同じお客様に向いているかを確かめます。"), ("AIDMA・AISAS・SIPS", "商品に合う型を選び、段階ごとに、毎月見る数字を1つ決めます。")], ["施策の順番", "予算の配分", "毎月見る|数字"])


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
    body += lacks("条件が1つ欠けると、|選ばれる理由に|なりません。", [("ほかの求人にもある", "違いが伝わらず、時給で比べられます"), ("働く人が望んでいない", "魅力として書いても、応募の理由になりません"), ("実際の職場と違う", "入ったあとに、すぐ辞める原因になります")])
    return sec("three", "選ばれる理由を、|見つけます。", body, "sv-sec--soft", "3C分析：働く人が望み、ほかの求人にはなく、御社にあることを探します。給与で勝てないときほど、ここから始めます。")
