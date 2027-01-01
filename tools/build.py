# -*- coding: utf-8 -*-
"""RIVIA&CO. サイトの静的HTMLを生成する（作業用スクリプト）"""
from html import escape as e, unescape
import collections
import functools
import math
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figures import insert_figure, cycle as fig_cycle  # 記事の図解


# ---------------------------------------------------------------- 本体（tools/build_parts/）
# 中身は役割ごとのファイルに分けてある（AI・人が、直したい部分だけを開けるように）。
# 上から順に、このファイルの続きとして実行する（1つの大きなファイルだったときと同じ動き）。
# 順番に意味がある（後のファイルは、前のファイルの定数・関数を使う）。足すときは BUILD_PARTS に書く。
BUILD_PARTS = [
    "common.py",  # 文字組み（強調のマーカー・見出しの改行位置）と、出力先・日付・計測 ID・サービス一覧・ナビの項目などの設定
    "icons.py",  # アイコン（SVG）と SNS のリンク
    "layout.py",  # ページの外枠（ヘッダー・フッター・パンくず・版番号）と、共通の部品（相談の案内・流れ・お客様の声・実績・よくある質問）
    "plans.py",  # 空き家再生・開業支援のプラン例（料金と内容）と、三者の関係を描く三角形の図
    "web_menu.py",  # WEB集客・採用支援のメニューと料金のデータ・共通の部品
    "web_survey.py",  # 集客・採用のページで、主張の根拠に使う調査の数字と、料金から計算する費用
    "web_index.py",  # WEB集客・採用支援の一覧のページ：お客様がたどる道の図・順番・料金・始め方の例
    "web_detail.py",  # メニューごとの詳しいページ（service-website・recruit-site・sns-ads）と描画
    "web_detail_menus.py",  # 同じく、残り9つのメニューの中身
    "web_pics.py",  # 集客・採用の、文字を減らした型の絵（web_short.py が使う）
    "web_scenes.py",  # 集客・採用の詳しいページの、ページごとの場面（見本・図・調査の見せ方）
    "web_think.py",  # 集客・採用の詳しいページの、当社の考え方（原因の見分け方・相手の決め方・直す順番）
    "web_gap.py",  # 全サービス共通の、支援の考え方の図（現状と目標の差 → 課題 → 誰に・何を・どう）
    "web_story.py",  # サービスページの、読み物のように組む型（全面の写真・巨大な数字・閲覧枠・開く段階。戦略・ブランド構築が手本）
    "web_cases.py",  # 業種・会社・働き方ごとに設計が変わることを見せる部品（web_story.py の st_plan に渡す）
    "web_casework.py",  # その型の、事例（3社を比べて1社を読む）と、ご支援の流れの工程表
    "web_strategy.py",  # 戦略・採用戦略のページの、分析の進め方（段階ごとの図と説明）
    "web_ops.py",  # サービスごとの「実務の工程」と、起こりうる問題への対応（9ページ）
    "web_page_index.py",  # 一覧の2ページ（どのサービスを選ぶか）
    "web_page_ads.py",  # 広告の3ページ（検索広告・SNS広告・求人広告）の中身。見た目は css/service-ads.css
    "web_page_site.py",  # ホームページ制作・採用ホームページ制作のページ
    "web_page_hire.py",  # 採用戦略・計画づくりと、採用代行のページの中身
    "web_page_organic.py",  # Googleマップ・SEOのページの中身
    "web_page_sns.py",  # SNS運用のページの中身
    "web_short.py",  # 集客・採用の、文字を減らした型（WEB_SHORT にキーがあるページだけ）
    "services.py",  # コーポレート：しくみの図・対応エリア・かんたんフォームと、サービス一覧・サービスごとのページ
    "corporate.py",  # コーポレート：トップ・会社概要・採用・お問い合わせ・プライバシー・送信完了のページ
    "spec.py",  # 仕様書 docs/site-spec.md の生成
    "media_articles.py",  # アキヤド：記事データの読み込みと、写真・アイキャッチ・記事カード・ヘッダー・フッター・相談の案内
    "media_plans.py",  # アキヤド：プランのページと、ご相談の解説動画
    "media_services.py",  # アキヤド：サービスごとのページ（図・収支シミュレーション・フォーム）と、会社のページ
    "media_learn.py",  # アキヤド：基礎から学ぶ（learn.html）
    "media_contact.py",  # アキヤド：お問い合わせ・送信完了のページ
    "media_top.py",  # アキヤド：ナビ・トップ・テーマ別・ガイド・検索のページ
    "media_check.py",  # アキヤド：民泊できる？1分診断（minpaku-check.html。動きは js/check.js、見た目は css/check.css）
    "media_tools.py",  # アキヤド：宿の伸びしろ診断（yado-check.html）・物件の宿向き診断（property-check.html）と、診断への案内の部品
    "article_page.py",  # アキヤド：記事ページの組み立て（出典の欄を含む）
    "seo_files.py",  # 404 ページ・llms.txt・sitemap.xml・robots.txt
]
_PARTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_parts")
for _part in BUILD_PARTS:
    _path = os.path.join(_PARTS_DIR, _part)
    with open(_path, encoding="utf-8") as _f:
        exec(compile(_f.read(), _path, "exec"), globals())


if __name__ == "__main__":
    index_page()
    about_page()
    services_page()
    for k, n in SERVICES:
        service_page(k, n)
    for key in WEB_DETAIL:
        detail_page(key)
    careers_page()
    contact_page()
    privacy_page()
    thanks_page()
    media_index_page()
    media_plans_page()
    for sv in MEDIA_SERVICES:
        media_service_page(sv)
    media_company_page()
    media_learn_page()
    media_check_page()
    yado_check_page()
    property_check_page()
    media_contact_page()
    media_thanks_page()
    for k, n in MEDIA_CATEGORIES:
        media_category_page(k, n)
    for g in MEDIA_GUIDES:
        media_guide_page(g)
    media_search_page()
    not_found_page()
    for a in ARTICLES:
        article_page(a)
    sitemap()
    llms_txt()
    # 英語版（コーポレートページのみ。いまは出していない）
    if BUILD_EN:
        import subprocess
        subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n", "build_en.py")], check=True)
    spec_md()
    print("done")
