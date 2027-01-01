# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のページの、文字を減らした型（人の指摘 2026-12-24「1スクロールの中に死ぬほど文字が詰まってるように見える」）。単独では動かない。
#
# 決まり（docs/service-pages/scoring.md 1-3b）
#   ・1画面で言うことは1つ。見出しと数字と絵を大きく、説明は1〜2行。1画面の平均は PC 260字・スマホ200字まで
#   ・詳しい条件・細かい作業は開く欄（more）へ。料金・別にかかるもの・1か月・1週間前・税別は、開かなくても見える所に置く
# WEB_SHORT にキーがあるページだけ、この型で組む。見た目は css/service.css（このページだけで読む）。

# 「〜」のつく料金の意味（人の確認 2026-12-25。docs/service-pages/briefs.md 7章）
FROM_ONE = "表示価格は、基本プランの料金です。<wbr><n-b>追加のご要望は、</n-b><wbr><n-b>別途お見積もりいたします。</n-b>"  # 詳しいページ用
SV_TERMS = "税別｜最低契約期間1か月｜解約は1週間前までに通知"

# what＝横いっぱいの書類を置く冒頭で、書類の上に書く題と説明（何の書類か）。secs＝冒頭のあとの節の並び（SV_SECS の名前）。fee_at＝冒頭で料金の札を絵のどの角に重ねるか（rt・lb・rb）。works＝当社がすること（言葉, 絵。絵は web_pics.py の sv_pic の名前）。ask_after＝（どの節のあとに相談のボタンを足すか, 添える言葉）。pains＝冒頭のすぐ下に置く、悩みと当社がすること（悩み, すること。悩みは docs/service-pages/briefs.md 4章の仮の言葉なので、お客様の声のように見せない）。works＝料金に含む作業。next＝相談のあとに当社がすること（最後の相談の帯に出す）。note＝料金のすぐ下に、開かなくても見える形で置く条件
WEB_SHORT = {
    "search-ads": dict(
        band=("px-monitor-graphs", "50% 50%"),
        price_title="手数料は、|広告費の20%です。",
        note="広告費は、検索エンジンの運営会社へお支払いいただく実費です。広告から遷移するページの制作は、別途お見積もりいたします。",
        next="対象の事業と地域を伺い、|広告費の目安を|ご提示します。",
    ),
    "website": dict(
        band=("u-laptop-notepad", "50% 60%"),  # 中身は web_page_site.py
        next="事業の内容と現在の|ホームページを伺い、|無料の見本を制作します。",
    ),
    "map": dict(  # 冒頭から進め方までは web_page_organic.py。ここは、料金と相談の帯だけ
        band=("u-cafe-terrace", "50% 60%"),
        price_title="初期設定と、|毎月の運用の料金",
        note="写真の撮影と、2拠点目以降の整備は、別途お見積もりいたします。",
        next="貴社が地図でどう表示されているかを確認し、|優先して整備する|項目をお伝えします。",
    ),
    "seo": dict(  # 冒頭から進め方までは web_page_organic.py。ここは、料金と相談の帯だけ
        band=("px-laptop-analytics", "50% 50%"),
        price_title="調査から報告までの|月額料金",
        note="2本目以降の記事、写真の撮影、ホームページの作り直しは、別途お見積もりいたします。",
        next="現在のホームページと、|顧客からの質問をもとに、|優先して制作する|記事をご提案します。",
    ),
    "sns-ads": dict(
        band=("px-laptop-charts", "50% 50%"),
        price_title="手数料は、|広告費の20%です。",
        note="広告費は、SNSの運営会社へお支払いいただく実費です。撮影が必要な場合は、別途お見積もりいたします。",
        next="対象の顧客層と地域を伺い、|広告費の目安を|ご提示します。",
    ),
    "sns": dict(  # 冒頭から進め方までは web_page_sns.py。ここは、料金と相談の帯だけ
        band=("u-camera-tripod", "50% 60%"),
        price_title="企画から報告までの|月額料金",
        note="現地での撮影と、広告の配信は、別途お見積もりいたします。",
        next="現在のアカウントと、|季節の予定をもとに、|優先して投稿する|題材をご提案します。",
    ),
    "strategy": dict(
        band=("px-meeting-desk", "50% 60%"),  # 冒頭から進め方までは web_strategy.py の strategy_secs。ここは、料金と相談の帯だけ
        price_title="計画策定と|定例会議の料金",
        works=[("ターゲットの|選定", ("px-chart-papers", "60% 50%")), ("強みと|提供価値の特定", ("px-notebook-dark", "50% 60%")), ("優先順位と|予算の策定", ("u-calculator-pen", "50% 50%")), ("月次の検証と|改善提案", ("px-laptop-charts", "50% 60%"))],
        note="顧客への聞き取り調査と、ホームページ制作や広告運用などの実務は、別途お見積もりいたします。",
        next="現在の施策と課題を伺い、|優先して取り組む|事項をご提案します。",
    ),
    "recruit-plan": dict(  # 冒頭から進め方までは web_page_hire.py
        band=("px-notepad-pen", "50% 60%"),
        price_title="計画策定と|定例会議の料金",
        works=[("必要な人員の|算出", ("u-calendar-pins", "50% 80%")), ("来てほしい人と|魅力の特定", ("px-resume-clipboard", "35% 50%")), ("募集方法と|予算の策定", ("u-calculator-red", "60% 50%")), ("入社後の|受け入れの設計", ("px-office-desk", "50% 60%"))],
        note="在籍者・退職者への聞き取り調査と、採用ホームページ制作、求人広告の運用、採用代行は、別途お見積もりいたします。",
        next="現在の採用状況を伺い、|優先して見直す|事項をご提案します。",
    ),
    "recruit-site": dict(
        band=("u-wireframe-laptop", "50% 50%"),  # 中身は web_page_site.py
        next="職種と採用の課題を伺い、|無料の見本を制作します。",
    ),
    "recruit-ads": dict(
        band=("laptop-dashboard", "40% 50%"),
        price_title="手数料は、|広告費の20%です。",
        note="広告費は、求人サイトやSNSの運営会社へお支払いいただく実費です。撮影が必要な場合は、別途お見積もりいたします。",
        next="職種と地域を伺い、|広告費の目安を|ご提示します。",
    ),
    "recruit-rpo": dict(  # 冒頭から比較表までは web_page_hire.py
        band=("u-desk-calendar", "50% 60%"),
        price_title="専任の担当者|1名の料金",
        works=[("求人票の|作成と見直し", "r-job"), ("スカウトの|送信", "r-scout"), ("応募者への|連絡", "r-mail"), ("面接の|日程調整", "rpo")],
        note="一部の業務のみの場合は、月20万円より低い金額でお見積もりいたします。求人広告の配信と手数料は含まれません。",
        next="募集の状況を伺い、|業務の分担と費用を|ご提案します。",
    ),
}

def sv_css():
    return "\n".join(f'    <link rel="stylesheet" href="css/{n}.css?v={asset_version(f"css/{n}.css")}">' for n in ("service", "service-gap")) + '\n    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700&display=swap">' 


def sv_more(label, rows):
    """開く欄：条件や細かい作業。rows は (名前, 中身の HTML)"""
    return f'<details class="sv-more"><summary>{e(label)}</summary><dl>{"".join(f"<div><dt>{e(t)}</dt><dd>{x}</dd></div>" for t, x in rows)}</dl></details>'


def sv_terms(text=SV_TERMS):
    return f'<ul class="sv-terms">{"".join(f"<li>{e(t)}</li>" for t in text.split("｜"))}</ul>'


def sv_split(items):
    """割合の棒：幅は金額の割合どおり。金額は棒の外に書く"""
    return f'<p class="sv-split" aria-hidden="true">{"".join(f"""<i style="flex: {v} 1 0"></i>""" for v in items)}</p>'


def sv_fee(examples):
    """広告費と手数料：棒は割合どおり、金額は棒の外に書く"""
    top = max(t for _, _, t in examples)
    rows = "".join(f'<li style="--w: {t / top:.3f}">{sv_split((a, f))}<p class="sv-fee__two"><span>{a}万円</span><b>{f}万円</b></p><p class="sv-fee__sum">月<b>{t}</b>万円</p></li>' for a, f, t in examples)
    return f'<div class="sv-fee"><p class="sv-fee__key"><span>広告費</span><b>手数料</b></p><ul>{rows}</ul></div>'


def sv_band(key, title):
    """相談の帯。全幅の緑の帯に、相談で伝えることとボタンだけを置く。返事の目安は人の確認 2026-12-25（「必ず」とは書かない）"""
    return f"""    <section class="sv-band" id="ask">
      <div class="container reveal"><div><h2 class="sv-h">{lines_html(title)}</h2><p class="sv-band__next">{lines_html(WEB_SHORT[key]["next"])}</p></div>
        <div class="whero__btn">{ask_btn(key, " btn--lg")}<p><span>ご相談・お見積もりは無料です。</span><span>原則24時間以内にご返信します。</span></p></div></div>
    </section>"""


def sv_name(t):
    """メニューの名前が2行になるときの切れ目（「・」のあとと、「ホームページ｜制作」）"""
    return t.replace("・", "・|").replace("ホームページ制作", "ホームページ|制作")


def sv_faq(items, tail=""):
    return f"""    <section class="sv-sec" id="faq">
      <div class="container container--narrow">
        <h2 class="sv-h reveal">よくあるご質問</h2>
        <div class="faq reveal">
{faq_html(items)}
        </div>{tail}
      </div>
    </section>"""


def sv_next(links, more=""):
    """合わせて使えるサービス：今ある絵の札。links は (行き先, 名前, 絵の名前の並び)"""
    items = "".join(f'<li><a href="{h}"><span class="sv-next__pics">{"".join(sv_pic(p) for p in ps)}</span><b>{lines_html(sv_name(t))}</b>{ARROW}</a></li>' for h, t, ps in links)
    return f"""    <section class="sv-sec sv-sec--soft" id="next">
      <div class="container reveal sv-next"><div><h2 class="sv-h">ほかのサービス</h2>{more}</div><ul class="is-{len(links)}">{items}</ul></div>
      <p class="container sv-made">掲載している画面・書類・地図は、説明用に制作したものです。</p>
    </section>"""


# ---------------------------------------------------------------- 絵（見本）
def sv_works(items):
    """当社がすること：順に並べた4枚の札。絵は、写真 (名前, 位置) か、画面・紙の重なり"""
    li = "".join(f"<li>{pic_at(p) if isinstance(p, tuple) else sv_pic(p)}<b>{lines_html(t)}</b></li>" for t, p in items)
    return f'<div class="sv-works"><p>支援内容</p><ol>{li}</ol></div>'


def sv_price(key):
    """料金：金額・条件・含む作業（絵）・別にかかるもの。残りの条件は開く欄にまとめる"""
    d, s = WEB_DETAIL[key], WEB_SHORT[key]
    if key in HP_PRICE:  # web_page_site.py
        return HP_PRICE[key](key)
    monthly = any(n.startswith("月") for _, n, _ in d["price"])
    body = sv_fee(d["examples"]) if "examples" in d else ""
    if "scope" in d:
        body += scope_table(**d["scope"])
    if "works" in s:
        body += sv_works(s["works"])
    if "year" in d:
        make, care, _ = first_year(d)
        body += f'<p class="sv-year">1年目の合計<b>{make + care}</b>万円{"から" if "〜" in d["price"][1][2] else ""}<small>{e(d["year"])}</small></p>'
    keep = [x for _, x in d.get("included", []) if "解約後" in x]  # 解約後も使えることは、料金の下に※で添える（折りたたみに隠さず、大きくも見せない。人の指摘 2026-12-27）
    rows = [r for r in d.get("included", []) if r[1] not in keep] + [(t, d[k]) for k, t in (("please", "ご協力いただきたいこと"), ("without", "含まれない内容"), ("unfit", "個別サービスのご利用")) if k in d]
    return f"""    <section class="sv-sec sv-sec--soft" id="price">
      <div class="container reveal">
        <div class="sv-price__top"><div><h2 class="sv-h">{lines_html(s.get("price_title", d["fee_title"]))}</h2>{sv_terms() if monthly else sv_terms("税別｜1回ごとの料金")}</div>
          <div><p class="wfee__price">{"".join(price_num(*p) for p in d["price"])}</p>{ask_btn(key)}</div></div>
        {body}
        <p class="sv-price__note">{FROM_ONE + "<br>" if any("〜" in u for *_, u in d["price"]) else ""}{e(s["note"])}{"".join(f"<br>※{e(x)}" for x in keep)}</p>
        {sv_more("支援範囲の詳細", [(t, menu_links(x, key)) for t, x in rows])}
      </div>
    </section>"""


