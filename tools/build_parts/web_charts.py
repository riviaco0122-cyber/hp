# -*- coding: utf-8 -*-
# build.py の一部：WEB集客・WEB採用のページに載せるグラフのデータ（数字・見出し・出典）。描画は同じファイルの下。単独では動かない。
#
# 数字は出典の原典で確かめたものだけ（2026-12-23 に確認）。直すときも原典を開いて確かめる。
#   title＝グラフから言えること（1文。「|」は改行してよい所）／what＝何のグラフか（対象・単位）／note＝読み方の注意
#   source＝(出典の表記, URL)。出典の表記は、発表元が求める書き方に合わせる。
#   調査の数字は「そういう人が多い」までで、当社の支援の効果として書かない。
# kind：bars（横棒・大きい順）／cols（縦棒）／stack（内訳の帯。1行＝100%）／line（折れ線）／donut（内訳の円）／pair（2つの集まりの比べ棒）／gantt（日程）
# ordinal＝項目に順番があるとき（内訳の帯を、同じ緑の薄い→濃いで塗る）
# hot＝朱で目立たせる項目の番号（1つだけ。ほかは落ち着いた色）

_DENTSU = ("電通「2025年 日本の広告費」", "https://www.dentsu.co.jp/knowledge/ad_cost/2025/media.html")
_KOYO = "厚生労働省「雇用動向調査」を中小企業庁が再編加工。中小企業庁「2026年版 中小企業白書」"
_HAKUSHO = "https://www.chusho.meti.go.jp/pamflet/hakusyo/2026/chusho/b2_3_1.html"

WEB_CHARTS = {
    "marketing": [
        dict(kind="stack", title="広告費の半分は、|インターネットに|使われています", what="日本の広告費の内訳（％）",
             series=["インターネット", "新聞・雑誌・ラジオ・テレビ", "屋外・交通・チラシなど"], hot=0,
             rows=[("2023年", [45.5, 31.7, 22.8]), ("2024年", [47.6, 30.4, 22.0]), ("2025年", [50.2, 28.5, 21.3])],
             note="", source=_DENTSU),
        dict(kind="bars", title="1日でいちばん|長く見られているのは、|スマートフォンです", what="メディアに触れる時間（1日あたり・分）", unit="分", hot=0,
             rows=[("スマートフォン", 332), ("テレビ", 229), ("パソコン", 110), ("タブレット", 68), ("ラジオ", 17), ("新聞・雑誌", 10)],
             note="12〜69歳の11,112人に聞いた、2026年6月の調査。",
             source=("博報堂 メディア環境研究所「メディア定点/ex 2026」", "https://mekanken.com/data/9193/")),
    ],
    "recruit": [
        dict(kind="line", title="必要な人数を|採れなかった会社は、|5割を超えています", what="中途採用で、必要な人数を確保できなかった会社の割合（％・各年度の下半期）", unit="％", hot=0,
             rows=[("2013", 33.6), ("2014", 36.4), ("2015", 40.3), ("2016", 44.3), ("2017", 49.9), ("2018", 49.9), ("2019", 42.7),
                   ("2020", 36.3), ("2021", 45.4), ("2022", 52.7), ("2023", 53.2), ("2024", 54.7), ("2025", 51.5)],
             note="従業員5人以上の会社のうち、中途採用をした会社の答え。",
             source=("リクルートワークス研究所「中途採用実態調査（2025年度実績、正規社員）」", "https://www.works-i.com/surveys/item/260612_midcareer.pdf")),
        dict(kind="bars", title="2035年に最も|人が足りなくなるのは、|サービス業です", what="2035年に足りなくなる働き手の人数（万人・推計。上位6業種）", unit="万人", hot=0,
             rows=[("サービス", 115), ("卸売・小売", 77), ("医療・福祉", 49), ("建設", 44), ("製造", 35), ("運輸・郵便", 23)],
             note="全体では384万人が足りなくなる見込みです。",
             source=("パーソル総合研究所・中央大学「労働市場の未来推計2035」", "https://rc.persol-group.co.jp/wp-content/uploads/thinktank/data/roudou2035.pdf")),
    ],
    "strategy": [
        dict(kind="pair", title="違いを意識している|会社ほど、売上が|増える見通しです", what="2024年の見通しが「増加」と答えた会社の割合（％）", unit="％",
             series=["ほかの会社との違いを意識している", "意識していない"], hot=0,
             rows=[("売上高", [43.8, 30.0]), ("営業利益", [39.2, 26.8]), ("顧客数", [33.8, 15.5])],
             note="2つの間に関係が見られたという調査で、違いをつくれば必ず売上が増えるという意味ではありません。",
             source=("中小企業庁「2025年版 小規模企業白書」第2-1-11図（帝国データバンクの調査）", "https://www.chusho.meti.go.jp/pamflet/hakusyo/2025/shokibo/b2_1_1.html")),
    ],
    "website": [
        dict(kind="bars", title="気になる店を|調べるとき、|いちばん見られるのは|ホームページ", what="気になる飲食店を調べるときに使うもの（％・複数回答）", unit="％", hot=0,
             rows=[("店のホームページ", 44.8), ("口コミのサイト", 42.8), ("グルメサイトの店のページ", 42.6), ("店のSNS", 38.7), ("友人や家族", 36.9), ("ネットの記事やブログ", 19.6), ("AI", 9.7)],
             note="1人3,000円以上の外食を3か月に1回以上する、20〜60代の1,049人に聞いた2026年1月の調査。",
             source=("COLLINS株式会社調べ「飲食店の選び方に関するアンケート2026」", "https://prtimes.jp/main/html/rd/p/000000010.000135874.html")),
    ],
    "map": [
        dict(kind="bars", title="地図で店を選ぶ人の7割が、|口コミの内容を読んでいます", what="Googleマップで店を選ぶときに確認するもの（％・複数回答）", unit="％", hot=0,
             rows=[("口コミの内容", 70.0), ("星の数", 49.8), ("口コミの件数", 41.3), ("写真", 41.3), ("価格帯", 31.0), ("営業時間", 30.7)],
             note="20〜59歳の303人に聞いた、2026年5月の調査。上位6つを載せています。",
             source=("ナレッジホールディングス「Googleマップで店舗を選ぶときに確認する情報」", "https://knowledge-hd.co.jp/map-decision-factors-survey/")),
    ],
    "seo": [
        dict(kind="cols", title="20代から50代の8割以上が、|検索を使っています", what="インターネットを使う人のうち、検索サービスを使う人の割合（％）", unit="％", hot=None,
             rows=[("10代", 81.6), ("20代", 81.4), ("30代", 81.2), ("40代", 84.9), ("50代", 84.7), ("60代", 77.7), ("70代", 67.6), ("80歳〜", 45.6)],
             note="10代は13〜19歳。2025年8月末の調査。",
             source=("総務省「令和7年通信利用動向調査」", "https://www.soumu.go.jp/johotsusintokei/statistics/data/260529_1.pdf")),
    ],
    "search-ads": [
        dict(kind="donut", title="ネット広告費のうち、|いちばん多いのは|検索広告です", what="インターネット広告媒体費の内訳（2025年）", unit="億円", hot=0,
             rows=[("検索広告", 12814), ("動画広告", 10275), ("画像の広告など", 10004)],
             note="全体は3兆3,093億円。「画像の広告など」は、全体から検索広告と動画広告を引いた金額です。",
             source=("CARTA COMMUNICATIONS／電通／電通デジタル／セプテーニ「2025年 日本の広告費 インターネット広告媒体費 詳細分析」", "https://www.dentsu.co.jp/news/release/2026/0305-011004.html")),
    ],
    "sns-ads": [
        dict(kind="line", title="SNSなどの広告費は、|3年で1.5倍になりました", what="ソーシャル広告費（億円）", unit="億円", hot=0,
             rows=[("2022年", 8595), ("2023年", 9735), ("2024年", 11008), ("2025年", 13067)],
             note="SNSのほか、動画の共有サイトやブログなどの広告を含みます。",
             source=("電通ほか「日本の広告費 インターネット広告媒体費 詳細分析」2022〜2025年の各年版", "https://www.dentsu.co.jp/news/release/2026/0305-011004.html")),
    ],
    "sns": [
        dict(kind="cols", title="10代から40代の9割以上、|60代でも8割近くが|SNSを使っています", what="インターネットを使う人のうち、SNSを使う人の割合（％）", unit="％", hot=None,
             rows=[("10代", 92.9), ("20代", 93.1), ("30代", 90.6), ("40代", 91.3), ("50代", 86.4), ("60代", 78.3), ("70代", 67.9), ("80歳〜", 54.3)],
             note="LINEなどの無料通話も含みます。10代は13〜19歳。2025年8月末の調査。",
             source=("総務省「令和7年通信利用動向調査」", "https://www.soumu.go.jp/johotsusintokei/statistics/data/260529_1.pdf")),
    ],
    "recruit-plan": [
        dict(kind="stack", title="来てほしい人が|はっきりしている|会社ほど、|人が残っています", what="2019年以降に採用した人のうち、今も働いている人の割合ごとの会社の内訳（％）",
             series=["7割以上が残っている", "5割以上7割未満", "3割以上5割未満", "3割未満"], hot=0, ordinal=True,
             rows=[("はっきり|している", [50.3, 23.2, 13.1, 13.4]), ("はっきり|していない", [41.9, 24.0, 15.8, 18.3])],
             note="2つの間に関係が見られたという調査で、必ず定着するという意味ではありません。",
             source=("中小企業庁「2026年版 中小企業白書」第2-3-6図（帝国データバンクの調査）", _HAKUSHO)),
        dict(kind="donut", title="若手社員の8割近くが、|入社前のイメージとの|違いを感じています", what="入社前のイメージと、入社後の実態に違いを感じた人の割合", unit="％", hot=0,
             rows=[("違いを感じた", 76.6), ("感じていない", 23.4)],
             note="大学などを出て正社員になった18〜29歳の800人に聞いた、2019年の調査。3年以内に辞めた200人を含みます。",
             source=("パーソル総合研究所×CAMP「就職活動と入社後の実態に関する定量調査」", "https://rc.persol-group.co.jp/thinktank/data/reality-shock/")),
    ],
    "recruit-site": [
        dict(kind="donut", title="アルバイトを探す人の|86%が、会社の|ホームページを|見ています", what="アルバイト探しで、会社のホームページや採用サイトを見る人の割合", unit="％", hot=0,
             rows=[("見る", 85.9), ("見ない", 14.1)], note="", source=None),
        dict(kind="bars", title="見るのは、|応募するか迷っているとき", what="会社のホームページや採用サイトを見る時期（％・複数回答）", unit="％", hot=0,
             rows=[("応募を考えるとき", 90.9), ("面接の準備をするとき", 40.6), ("採用が決まったあと", 20.3)], note="",
             source=("マイナビ「非正規雇用に関する求職者・新規就業者の活動状況調査（2024年7〜8月）」", "https://nalevi.mynavi.jp/seeker-trends/21704/")),
    ],
    "recruit-copy": [
        dict(kind="bars", title="給与や休日のほかに、|雰囲気の分かりにくさも|応募をためらう理由です", what="求人に応募するのをためらう理由（％・複数回答。上位6つ）", unit="％", hot=3,
             rows=[("給与が低い", 39.6), ("休日が少ない", 32.4), ("勤務地が希望と違う", 24.4), ("雰囲気が分かりにくい", 24.3), ("福利厚生が少ない", 23.7), ("仕事内容が分かりにくい", 22.5)],
             note="2025年に転職した20〜50代の正社員1,446人の答え。",
             source=("マイナビ「転職動向調査2026年版（2025年実績）」2025年12月調査", "https://career-research.mynavi.jp/wp-content/uploads/2026/03/tenshoku_report_20261021.pdf")),
        dict(kind="bars", title="会社を選んだ理由で|いちばん多いのは、|仕事の内容への興味", what="大企業から中小企業へ転職した人の、入社の理由（％・2023年）", unit="％", hot=0,
             rows=[("仕事の内容に興味", 34.5), ("休日や労働時間がよい", 18.3), ("能力や資格を生かせる", 17.5), ("とにかく働きたかった", 10.7), ("通勤が便利", 9.3), ("給料がよい", 7.1), ("会社の将来性", 2.6)],
             note="中小企業から移った人でも、仕事の内容への興味が27.9%で最も多い理由でした。",
             source=(_KOYO + " 第2-3-3図", _HAKUSHO)),
    ],
    "recruit-ads": [
        dict(kind="stack", title="年代によって、|仕事の見つけ方が違います", what="転職で中小企業に入った人が、仕事を見つけた方法（％）",
             series=["求人広告", "ハローワーク", "知人などの紹介", "人材紹介会社", "そのほか"], hot=0,
             rows=[("20代", [29.4, 32.1, 19.9, 11.4, 7.2]), ("30代", [29.6, 33.7, 18.2, 11.1, 7.4]), ("40代", [25.9, 38.6, 16.2, 10.7, 8.7]),
                   ("50代", [24.3, 36.3, 20.3, 4.8, 14.4]), ("60代以上", [14.1, 35.6, 21.7, 3.5, 25.0])],
             note="ハローワークは、窓口とインターネットサービスの合計。求人広告には、求人情報誌とインターネットの広告を含みます。2023年の調査。",
             source=(_KOYO + " 第2-3-2図", _HAKUSHO)),
    ],
    "recruit-rpo": [
        dict(kind="gantt", title="応募から採用が決まるまで、|平均で約1か月かかります", what="中途採用で、対面の面接をする場合の平均日数", unit="日", hot=None,
             rows=[("応募から面接まで", 12.1), ("1次面接から内定まで", 10.1), ("内定から返事まで", 8.4)], total=30.2,
             note="それぞれの平均を出しているため、足した日数と合計（30.2日）は少し違います。",
             source=("マイナビ「中途採用状況調査2026年版（2025年実績）」2025年12月調査", "https://career-research.mynavi.jp/wp-content/uploads/2026/03/tyutosaiyouzyoukyou2026.pdf")),
        dict(kind="donut", title="転職した人の約半数が、|選考の途中で辞退しています", what="転職活動で、選考を途中で辞退した会社がある人の割合", unit="％", hot=0,
             rows=[("辞退した会社がある", 47.6), ("ない", 52.4)],
             note="2025年に転職した20〜50代の正社員1,446人の答え。辞退した人の14.4%は、会社からの返事がない・遅いことを理由に挙げています。",
             source=("マイナビ「転職動向調査2026年版（2025年実績）」2025年12月調査", "https://career-research.mynavi.jp/wp-content/uploads/2026/03/tenshoku_report_20261021.pdf")),
    ],
}
for _k, _cs in WEB_CHARTS.items():
    for _c in _cs:
        if _c["kind"] == "stack":
            for _n, _v in _c["rows"]:
                assert len(_v) == len(_c["series"]) and abs(sum(_v) - 100) < 0.4, (_k, _n, sum(_v))


# ---------------------------------------------------------------- 描画（見た目は css/style.css の .wchart）
# 文字は全部 HTML（スマホで縮まない）。図の中身は role="img" と、全部の数字を入れた aria-label で読み上げる。
# 色（--ch-2〜）は dataviz スキルの validate_palette.js で確かめた並び。朱のとなりは必ず明るい緑（--ch-2）にする。

def chart_layout(c, prev):
    """置き方：横に長い図（内訳の帯・日程・点の多い折れ線）は見出しの下に横いっぱい。ほかは左に見出し・右に図で、同じ種類が続くときは左右を入れ替える"""
    if c["kind"] in ("stack", "gantt") or c["kind"] == "line" and len(c["rows"]) > 6:
        return " wchart--wide"
    return " wchart--flip" if prev and prev["kind"] == c["kind"] else ""


def chart_num(v):
    return f"{v:,}"


def chart_val(v, unit=""):
    """値：数字は明朝、単位は小さく"""
    return f'<span class="wchart__val"><b>{chart_num(v)}</b>{e(unit)}</span>'


def chart_bar(frac, start=0.0):
    at = f"; --at: {start:.4f}" if start else ""
    return f'<span class="wbar" style="--v: {frac:.4f}{at}"></span>'


def chart_legend(names, cls):
    return '<ul class="wchart__legend">' + "".join(f'<li><i class="{c}"></i>{e(n)}</li>' for n, c in zip(names, cls)) + "</ul>"


def _hot(i, c):
    return " is-hot" if i == c["hot"] else ""


def chart_bars(c):
    top = max(v for _, v in c["rows"])
    rows = "".join(f'<li class="wbars__row{_hot(i, c)}"><span class="wbars__name">{e(n)}</span><span class="wbars__track">{chart_bar(v / top)}{chart_val(v, c["unit"])}</span></li>'
                   for i, (n, v) in enumerate(c["rows"]))
    return f'<ul class="wbars">{rows}</ul>'


def chart_pair(c):
    top = max(v for _, vs in c["rows"] for v in vs)
    rows = "".join(f'<li class="wbars__row"><span class="wbars__name">{e(n)}</span><span class="wbars__pair">' + "".join(
        f'<span class="wbars__track{_hot(i, c)}">{chart_bar(v / top)}{chart_val(v, c["unit"])}</span>' for i, v in enumerate(vs)) + "</span></li>" for n, vs in c["rows"])
    return chart_legend(c["series"], ["is-hot", "is-2"]) + f'<ul class="wbars wbars--pair">{rows}</ul>'


def chart_cols(c):
    top = max(v for _, v in c["rows"])
    return '<ul class="wcols">' + "".join(
        f'<li class="wcols__col"><span class="wcols__plot">{chart_val(v)}{chart_bar(v / top)}</span><span class="wcols__name">{e(n)}</span></li>' for n, v in c["rows"]) + "</ul>"


def chart_stack(c):
    kinds = [("is-hot" if i == c["hot"] else f"is-o{i}" if c.get("ordinal") else f"is-{i + 1}") for i in range(len(c["series"]))]
    rows = ""
    for n, vs in c["rows"]:
        segs = "".join(f'<span class="wstack__seg {k}{" is-thin" if v < 6 else ""}" style="flex-grow: {v}" title="{e(s)} {v}％">{"" if k == "is-hot" else f"<span>{v}</span>"}</span>'
                       for s, k, v in zip(c["series"], kinds, vs))
        rows += f'<li class="wstack__row"><span class="wstack__name">{lines_html(n)}</span>{chart_val(vs[c["hot"]], "％")}<span class="wstack__bar">{segs}</span></li>'
    return chart_legend(c["series"], kinds) + f'<ul class="wstack">{rows}</ul>'


def chart_donut(c):
    """輪は、角度の始まりを12時にそろえた円の線（pathLength=100）で描く。境目は地の色で2pxあける"""
    total = sum(v for _, v in c["rows"])
    rest = len(c["rows"]) == 2
    kinds = ["is-hot" if i == c["hot"] else "is-rest" if rest else f"is-{i + 1}" for i in range(len(c["rows"]))]
    arcs, at = "", 0.0
    for k, (_, v) in zip(kinds, c["rows"]):
        p = v / total * 100
        arcs += f'<circle class="{k}" cx="100" cy="100" r="84" pathLength="100" stroke-dasharray="{p - 0.45:.2f} {100 - p + 0.45:.2f}" stroke-dashoffset="{-at - 0.225:.2f}"/>'
        at += p
    name, v = c["rows"][c["hot"]]
    legend = "".join(f'<li><i class="{k}"></i><span>{e(n)}</span>{chart_val(x, c["unit"])}</li>' for k, (n, x) in zip(kinds, c["rows"]))
    return (f'<div class="wdonut"><div class="wdonut__ring"><svg viewBox="0 0 200 200" aria-hidden="true">{arcs}</svg>'
            f'<p class="wdonut__center{" wdonut__center--long" if v > 999 else ""}"><span>{e(name)}</span>{chart_val(v, c["unit"])}</p></div><ul class="wdonut__legend">{legend}</ul></div>')


def _line_shown(vs):
    """数字を書く点：7点以上なら、最初・山・谷・最後だけに絞る（全部の数字は aria-label にある）"""
    n = len(vs)
    if n < 7:
        return set(range(n))
    turns = {i for i in range(1, n - 1) if vs[i - 1] <= vs[i] > vs[i + 1] or vs[i - 1] >= vs[i] < vs[i + 1]}
    return {0, n - 1} | turns


def chart_line(c):
    """縦軸は0から。点と数字は HTML、線と下の淡い面だけを SVG で引く。前より下がった点の数字は、線の下に書く"""
    vs = [v for _, v in c["rows"]]
    n, top, shown = len(vs), max(vs), _line_shown(vs)
    pts = [((i + 0.5) / n * 100, v / top * 100) for i, v in enumerate(vs)]
    line = " ".join(f"{x:.2f},{100 - y:.2f}" for x, y in pts)
    dots = ""
    for i, ((x, y), (t, v)) in enumerate(zip(pts, c["rows"])):
        cls = " ".join(k for k, on in (("is-minor", i not in shown), ("is-last", i == n - 1), ("is-low", i and v < vs[i - 1])) if on)
        dots += f'<li class="{cls}" style="left: {x:.2f}%; bottom: {y:.2f}%" title="{e(t)} {chart_num(v)}{e(c["unit"])}">{chart_val(v) if i in shown else ""}</li>'
    step = max(1, -(-(n - 1) // 5))  # スマホで残す目盛り：最後から数えて5〜6個
    axis = "".join(f'<li{"" if (n - 1 - i) % step == 0 else " class=\"is-minor\""}>{e(t)}</li>' for i, (t, _) in enumerate(c["rows"]))
    return (f'<div class="wline{" wline--long" if len(shown) < n else ""}"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polygon points="{pts[0][0]:.2f},100 {line} {pts[-1][0]:.2f},100"/><polyline points="{line}"/></svg>'
            f'<ul class="wline__dots">{dots}</ul></div><ul class="wline__axis">{axis}</ul>')


def chart_gantt(c):
    """日程：前の段階が終わった所から次の棒を始める。いちばん下に全体"""
    end = max(sum(v for _, v in c["rows"]), c["total"])
    rows, at = "", 0.0
    for n, v in c["rows"] + [("合計", c["total"])]:
        whole = n == "合計"
        rows += (f'<li class="wgantt__row{" wgantt__row--total" if whole else ""}"><span class="wbars__name">{e(n)}</span><span class="wbars__track">'
                 f'{chart_bar(v / end, start=0 if whole else at / end)}{chart_val(v, c["unit"])}</span></li>')
        at += v
    ticks = "".join(f'<span style="--at: {t / end:.4f}">{t}{e(c["unit"]) if t else ""}</span>' for t in range(0, int(end) + 1, 10))
    return f'<ul class="wgantt" style="--tick: {10 / end:.4f}">{rows}</ul><p class="wgantt__axis">{ticks}</p>'


_CHART_DRAW = {"bars": chart_bars, "pair": chart_pair, "cols": chart_cols, "stack": chart_stack, "donut": chart_donut, "line": chart_line, "gantt": chart_gantt}


def chart_text(c):
    """グラフの数字を1行の文にする（読み上げと仕様書で共通）"""
    unit = c.get("unit", "％")
    def one(n, v):
        n = n.replace("|", "")
        return f"{n} " + ("・".join(f"{s}{x}{unit}" for s, x in zip(c["series"], v)) if isinstance(v, list) else f"{chart_num(v)}{unit}")
    rows = [one(n, v) for n, v in c["rows"]] + ([f"合計 {c['total']}{unit}"] if "total" in c else [])
    return ("／" if "series" in c else "、").join(rows)


def chart_figure(c, prev=None):
    """1つのグラフ：見出し（言えること）・何のグラフか・図・読み方の注意・出典。prev は、同じ節の1つ前のグラフ（出典がなければ、ここにまとめて書く）"""
    shared = prev and prev["source"] is None
    note = f'\n            <p>{e(c["note"])}</p>' if c["note"] else ""
    src = ""
    if c["source"]:
        name, url = c["source"]
        src = f'\n            <p>{"2つのグラフの出典" if shared else "出典"}：<a href="{e(url)}" target="_blank" rel="noopener">{e(name)}</a></p>'
    foot = f'\n          <figcaption class="wchart__foot">{note}{src}\n          </figcaption>' if note or src else ""
    return f"""        <div class="wchart{chart_layout(c, prev)} reveal">
          <h2 class="wchart__title">{lines_html(c["title"])}</h2>
          <figure class="wchart__fig">
          <p class="wchart__what">{e(c["what"])}</p>
          <div class="wchart__plot" role="img" aria-label="{e(c["what"] + "：" + chart_text(c))}">{_CHART_DRAW[c["kind"]](c)}</div>{foot}
          </figure>
        </div>"""


def chart_section(key):
    """調査のグラフの節（白い地）。見出しは、グラフから言えること"""
    cs = WEB_CHARTS[key]
    figs = "\n".join(chart_figure(c, cs[i - 1] if i else None) for i, c in enumerate(cs))
    return f"""    <section class="section" id="data">
      <div class="container">
        <span class="eyebrow reveal">Data</span>
{figs}
      </div>
    </section>"""


# ---------------------------------------------------------------- 料金の節に入れる費用のグラフ（万円。金額は料金のデータから計算する）

def fee_cols(caption, rows, kinds, wide=False):
    """内訳を積み上げた縦の棒。rows は (下の名前, [(内訳の名前, 万円)…（下から）], 合計に付ける「〜」など)"""
    top = max(sum(v for _, v in parts) for _, parts, _ in rows)
    cols = ""
    for name, parts, tail in rows:
        total = sum(v for _, v in parts)
        segs = "".join(f'<span class="wfcols__seg {k}" style="flex-grow: {v}"><span class="wfcols__text"><span>{e(n)}</span> <span>{v}万円{tail}</span></span></span>'
                       for (n, v), k in reversed(list(zip(parts, kinds))))
        cols += (f'<li class="wcols__col"><span class="wcols__plot">{chart_val(total, "万円" + tail)}<span class="wfcols__stack" style="--v: {total / top:.4f}">{segs}</span></span>'
                 f'<span class="wcols__name">{e(name)}</span></li>')
    return f"""          <figure class="wfcols{" wfcols--wide" if wide else ""}">
            <figcaption class="wfcols__cap">{caption}</figcaption>
            <ul class="wcols">{cols}</ul>
          </figure>"""


def fee_examples(rows):
    """広告費ごとの、手数料と毎月の合計の例"""
    for ad, fee, total in rows:
        assert fee == max(3, ad * 0.2) and total == ad + fee, (ad, fee, total)
    return fee_cols("毎月の費用の例", [(f"広告費{a}万円のとき", [("広告費", a), ("手数料", f)], "") for a, f, _ in rows], ["is-2", "is-hot"])


def first_year(plan):
    """プランの1年目の費用（万円）：制作費と、毎月の料金の12か月分"""
    (_, make, unit), (_, month, munit) = plan["price"]
    yen = int(re.sub(r"\D", "", month)) * (10000 if "万" in munit else 1) * 12
    assert "万" in unit and yen % 10000 == 0
    return int(make), yen // 10000, "〜" if "〜" in unit else ""


def first_year_cols(plans):
    """プランごとの1年目の費用。上のプランの表と同じ3列に並べる"""
    rows = []
    for p in plans:
        make, care, tail = first_year(p)
        rows.append((p["name"], [("制作費", make), ("保守・運用", care)], tail))
    return fee_cols('<b class="wmenu__sub">1年目にかかる費用</b><span>制作費と、保守・運用12か月分の合計（税別）</span>', rows, ["is-3", "is-2"], wide=True)
