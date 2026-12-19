# 全記事の書き直しの仕分け（2026-12-19・新マニュアル 第3部・第4部）

人の指示（2026-12-18）「事例以外の記事全部改めて新マニュアルで必要箇所だけ書き直してほしい」。対象54本（事例・ガイド・サービス・一覧を除く。PMS・清掃費の2本は同日に書き直し済みのため除く）。品質管理部3人が `page_text.py` で読み、editorial-engine 第4部 18-2 の重大な問題で仕分けた。詳細（行番号つきの例）は `2026-12-19-rewrite-triage-1.md`〜`-3.md`。

| 区分 | 本数 | 扱い |
|---|---|---|
| A（重大な問題が3つ以上） | 15 | 先に直す。1回5本ずつ |
| B（1〜2つ） | 28 | Aのあと、重いものから |
| C（重大な問題なし） | 11 | 手を入れない |

## 直す順番
1回目：akiya-utilization-options／akiya-holding-costs／minpaku-setsuzei／minpaku-ryokin-kimekata／minpaku-homepage-ai
2回目：guest-review-tips／inn-startup-funding／cleaning-linen-operations／why-minpaku-for-akiya／kominka-renovation-points
3回目：shizuoka-yaizu-akiya-inn／minpaku-staff-atsumekata／akiya-demolish-or-renovate／japan-tourism-market-data／akiya-bank-guide
4回目以降：B（2件の記事から。long-stay-travel-demand・minpaku-ai-katsuyou・minpaku-bihin-priority・minpaku-break-even・minpaku-guest-question-report・minpaku-house-guide・minpaku-investment-yield・minpaku-kotei-shisanzei ほか）

C（触らない）：accommodation-tax・akiya-3000man-deduction・akiya-lease-types・kani-shukusho-kyoka-guide・minpaku-180days-rule・minpaku-chintai-start・minpaku-haigyo-todoke・minpaku-management-company・minpaku-neighbor-rules・minpaku-vs-ryokan-law・tsunami-advisory-guest-response

## 直し方の決まり
- 直すのは仕分けで挙がった重大な問題と、その周りの必要な箇所だけ（第4部 16章・第3部 16章：過剰に手を入れない）。
- 事実・数字・出典・体験・URL・公開日は変えない。本文と説明文・ポイントで数字が食い違う所は、出典（記事の参考資料・experience.md）で照合してから、正しい方にそろえ、PR の「人の確認が必要な点」に書く。照合できなければ直さずに書き出す。
- 既存記事の主張・言い方が変わるので、PR で人が確認してマージする（編集長はマージしない）。
