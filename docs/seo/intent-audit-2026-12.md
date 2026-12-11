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

## D. 4分類（playbook 11-1）で見た記事の段階

| 分類 | 記事 |
|---|---|
| 取引・行動型（Do/Buy） | akiyado-consultation-flow、akiyado-what-we-do（どちらも記事というより相談の入口。サービスページ・プランへの導線をいちばん強く） |
| 比較検討型（Commercial） | akiya-utilization-options、akiya-demolish-or-renovate、akiya-lease-types、akiya-minpaku-suitability、inherited-house-family-talk、minpaku-vs-ryokan-law、new-build-vs-used-house-inn、minpaku-management-company、minpaku-remote-operation、minpaku-seisou-kojin-kakunin、ota-vs-direct-booking、minpaku-vs-rental-income、minpaku-investment-yield、inn-startup-funding、small-inn-subsidies |
| 情報収集型（Know） | 上記以外の41本（制度・税・手続き・運営のやり方・市場データ） |
| 案内型（Go） | 記事は該当なし。ホーム・会社概要・アキヤドのトップが受け皿 |

**見つかった穴**
- 取引・行動型の言葉（運営代行・借り上げ・開業支援）で受け止めるページがない：サービスページの題が社内の事業名（「開業・運営支援事業」など）だけだった → 検索結果の題（`seo_title`）を検索する人の言葉に（PR #292 に入れた）。
- 案内型：「rivia」で平均5位・クリック0、「りびあ」で平均8.9位・クリック0（2026-09-08〜12-06）→ ホームの題と説明文に読み「リビアアンドコー」を入れた（PR #292）。
- 比較検討型の15本は、計画の CV の主な出どころ。語り口の書き直しと同じ回で、記事末の相談の導線（どのサービスへ向くか＝記事データの `services`）が合っているかを確かめる。

## E. 需要のない記事の統合・削除（人の方針 2026-12-08）

判断に使った数字：Search Console の表示（2026-09-01〜12-06）と、主キーワードの月間検索数（OpenSEO・日本）。

| 消す記事 | 表示 | 主キーワードの検索数 | 移す先（301） | 理由 |
|---|---|---|---|---|
| minpaku-vs-rental-income | 0 | 「民泊 賃貸 比較」ほぼなし | minpaku-investment-yield（表示170） | 賃貸との比べ方が重なる |
| long-stay-guest-equipment | 0 | 「民泊 長期滞在」40 | long-stay-travel-demand（表示85） | 長期滞在の設備が重なる |
| why-akiya-utilization-now | 1 | 「空き家 活用」は options で受ける | akiya-utilization-options | 空き家の活用の入口が3本に分かれていた |
| minpaku-seisou-kojin-kakunin | 2 | 「民泊 清掃 外注」10 | cleaning-linen-operations（「民泊 清掃」880） | 清掃の検索を2本で分け合っていた |
| souzoku-touki-gimuka | 7 | 平均掲載順位43 | inherited-house-family-talk | 書き直しても採点が2回とも86点（一次情報がない）。期限と過料は、家族での話し合いの記事の表で説明している |

**消さない記事（表示がなくても需要がある）**
- akiya-demolish-or-renovate：「空き家 解体 費用」1,000
- minpaku-management-company：「住宅宿泊管理業者」1,000
- minpaku-kotei-shisanzei：「民泊 固定資産税」70
- minpaku-haigyo-todoke：「民泊 廃業届」40。公開から3日
- 公開から1か月たたない記事（guest-question-report・google-map・mujin-checkin・staff-atsumekata・ryokin-kimekata）：まだ判断しない
