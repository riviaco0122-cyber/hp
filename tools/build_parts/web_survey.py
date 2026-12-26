# -*- coding: utf-8 -*-
# build.py の一部：集客・採用のページで、主張の根拠に使う調査の数字（一覧と詳しいページで共通の正本）と、料金から計算する費用。単独では動かない。
#
# 数字は出典の原典で確かめたものだけ（2026-12-23 に確認）。直すときも原典を開いて確かめる。ページで使う数字だけを置く。
#   rows＝(項目, 値)／note＝誰に・いつ聞いた調査か、読み方の注意（ページから省かない）
#   source＝(出典の表記, URL)。出典の表記は、発表元が求める書き方に合わせる。
#   調査の数字は「そういう人が多い」までで、当社の支援の効果として書かない。
# 見せ方は web_scenes.py、出典の書き方は web_menu.py の proof_src()。

_TENSHOKU = "https://career-research.mynavi.jp/wp-content/uploads/2026/03/tenshoku_report_20261021.pdf"

WEB_SURVEY = {
    # Googleマップで店を選ぶときに確認するもの（％・複数回答）
    "map": dict(
        rows=[("口コミの内容", 70.0), ("星の数", 49.8), ("口コミの件数", 41.3), ("写真", 41.3), ("価格帯", 31.0), ("営業時間", 30.7)],
        note="Googleマップで店を選ぶときに確認するもの（複数回答）。20〜59歳の303人に聞いた、2026年5月の調査。",
        source=("ナレッジホールディングス「Googleマップで店舗を選ぶときに確認する情報」", "https://knowledge-hd.co.jp/map-decision-factors-survey/")),
    # アルバイト探しで、会社のホームページや採用サイトを見る人の割合と、見る人のうちの時期ごとの割合（％・時期は複数回答）
    "recruit-site": dict(
        rows=[("見る", 85.9), ("応募を考えるとき", 90.9), ("面接の準備をするとき", 40.6), ("採用が決まったあと", 20.3)],
        note="会社のホームページや採用サイトを見る人に、見る時期を聞いた割合（複数回答）。アルバイトを探す人についての、2024年7〜8月の調査。",
        source=("マイナビ「非正規雇用に関する求職者・新規就業者の活動状況調査（2024年7〜8月）」", "https://nalevi.mynavi.jp/seeker-trends/21704/")),
    # 選考を途中で辞退した会社がある人（47.6%）のうち、会社の返事がない・遅いことを理由に挙げた人の割合（％）
    "decline": dict(
        rows=[("返事がない・遅い", 14.4)],
        note="2025年に転職した20〜50代の正社員1,446人の答え。選考の途中で辞退した会社がある人は、47.6%でした。",
        source=("マイナビ「転職動向調査2026年版（2025年実績）」2025年12月調査", _TENSHOKU)),
}


def survey_value(key, name):
    return dict(WEB_SURVEY[key]["rows"])[name]


def survey_source(key):
    return WEB_SURVEY[key]["source"]


def first_year(plan):
    """ホームページのプランの1年目の費用（万円）：制作費と、毎月の料金の12か月分。返すのは (制作費, 12か月分, 「〜」など)"""
    (_, make, unit), (_, month, munit) = plan["price"]
    yen = int(re.sub(r"\D", "", month)) * (10000 if "万" in munit else 1) * 12
    assert "万" in unit and yen % 10000 == 0
    return int(make), yen // 10000, "〜" if "〜" in unit else ""
