# 検索意図の点検（2026-12-07・事例以外の58本）

人の方針（2026-12-07）「1記事＝1つの検索意図。その意図で読み手が知りたいことを網羅し、最後に1つの明確な答えを出す」（`docs/seo/playbook.md` 2章）に照らして、全記事の見出しを並べて点検した結果。Search Console の検索語は、3か月で検索語×ページが111件と少なく、データからの共食いの判定はまだできない（見出しと題からの判定）。

## A. 検索意図からそれた節（1〜2文＋既存記事への案内に縮める）

| 記事 | それた節 | 本来の受け皿 |
|---|---|---|
| guest-review-tips（レビュー評価を上げる対応） | 津波警報・注意報が出たときの対応 | tsunami-advisory-guest-response |
| guest-review-tips | レビュー0件の開業直後の価格 | minpaku-ryokin-kimekata |
| listing-photo-tips（予約が入るページ） | レビューで評価された設備（guest-review-tips と同じ見出し） | guest-review-tips・minpaku-bihin-priority |
| minpaku-house-guide（質問を減らす方法） | ホストの対応はレビューでどう見られた | minpaku-guest-question-report |
| long-stay-travel-demand（長期滞在の旅が広がる理由） | 下田で用意した設備 | long-stay-guest-equipment |
| minpaku-investment-yield（投資としての利回り） | 宿泊の需要の動き | japan-tourism-market-data |
| akiya-utilization-options（活用方法の比較） | 下田市の空き家の数 | shizuoka-yaizu-akiya-inn・why-akiya-utilization-now |
| minpaku-haigyo-todoke（廃業届） | 届出がどれくらい廃止されているか | （読み手の手続きに関係しない。1文に） |
| akiya-inherited-house-to-inn（実家を放置するとどうなる） | 小さな宿の初期費用・始める前の4つの確認 | inn-startup-funding・minpaku-start-steps |

## B. 意図で当然知りたいことの欠け・1つの答えの欠け

| 記事 | 足りないもの |
|---|---|
| minpaku-start-steps（民泊の始め方） | 収益の見込み（いくら残るか）、よくある失敗（題が「つまずきやすいポイント」を約束している） |
| minpaku-vs-rental-income・minpaku-off-season・souzoku-touki-gimuka・akiya-law-kanri-fuzen・why-akiya-utilization-now・why-minpaku-for-akiya | 最後の「1つの答え」（まとめ）がない |

## C. 意図が重なっている記事（役割を分ける。統合・削除は人の確認）

| 記事の組 | 重なり | 分け方の案 |
|---|---|---|
| minpaku-house-guide ／ minpaku-guest-question-report | どちらも「質問408件」 | house-guide＝運営者が何を用意するか（やり方）、question-report＝調査データ（数字の出典）。house-guide の数字は要約と案内に |
| minpaku-investment-yield ／ minpaku-vs-rental-income | 賃貸と宿の比べ方 | investment-yield＝投資家が利回りで判断、vs-rental-income＝持ち主が貸し方を選ぶ |
| akiya-utilization-options ／ why-akiya-utilization-now ／ why-minpaku-for-akiya ／ akiya-inherited-house-to-inn ／ inherited-house-family-talk | 「空き家をどうするか」 | options＝5つの道の比較（親）、why-now＝制度の変化、why-minpaku＝宿が向く理由、inherited-to-inn＝放置したときの負担、family-talk＝家族での決め方 |
| long-stay-travel-demand ／ long-stay-guest-equipment | 長期滞在の設備 | demand＝需要（なぜ増えるか）、equipment＝何を用意するか |
| guest-review-tips ／ listing-photo-tips | 評価された設備 | review＝滞在中の対応、listing＝予約前のページ |

## 進め方

- A・B は、語り口の書き直し（社長の確認後）と同じ回で直す（1本を1回読むだけで済むように）。
- C は、まず A の縮小で重なりを減らし、それでも同じ検索語で2本が出るようになったら、統合（301 リダイレクトつき）を人に提案する。
