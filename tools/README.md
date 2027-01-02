# サイトを作るスクリプト（tools/）

`pages/`・`css/`・`js/`・`seo/` の中身は、このフォルダのスクリプトで作っています。
HTMLを直接書き換えず、ここを直してから作り直してください。
このフォルダは公開されません（`.vercelignore` で除外）。

## 作り直す

```sh
pip install beautifulsoup4 pillow
python3 tools/build.py
```


日本語のページを作ったあと、英語版（`pages/en/`）も自動で作ります。

## ファイル

| ファイル | 中身 |
| --- | --- |
| `build.py` | サイトを作り直す入口。本体の `build_parts/*.py` を決まった順番で読み込み、1つのファイルとして実行する |
| `build_parts/*.py` | 全ページの文言・構成・プラン・アキヤドの設定（テーマ、ガイド、よくある悩みなど）。役割ごとのファイル（一覧と中身は `build.py` の `BUILD_PARTS`）。ほかのファイルの関数・定数は import なしで使える |
| `samples/` | 集客・採用のページに出す見本（会社はすべて架空の HTML）と撮影のスクリプト。`banners.html` バナー・`phones.html` 業種ごとのスマホのトップページ・`feeds.html` SNSと検索の画面・`deco.js` 飾り・`img/` 切り抜き。`map`・`trades`・`desk`・`slots`・`lp` は画面1枚ずつ。撮影は `node tools/samples/shoot.js 名前の先頭` → `images/samples/*.webp`。作り方は `docs/service-pages/banner-manual.md` |
| `build_parts/web_lp.py`・`web_lp_data.py` | 集客・採用の13ページの組み立てと中身（お悩み・背景・支援内容・流れ）。料金と質問は `web_detail_menus.py`。見た目は `css/service-lp.css`、試算は `js/sim.js`、流れる制作例は `js/show.js` |
| `articles_base.py` | アキヤドの初期の記事（以前は build.py の中にあったもの） |
| `articles_sched1.py`・`articles_sched2.py`・`articles_case.py` | アキヤドの記事（公開日は各記事の `date`） |
| `articles_auto.py` | AI社員チーム（毎朝の日次サイクル）が追加する記事 |
| `figures.py` | 記事の図解（`ARTICLE_FIGURES` に、記事ごとの図を書く） |
| `i18n/` | 英語版の作成（`build_en.py`）と英訳（`en_1.py`〜`en_4.py`） |
| `check/enchk.js` | 英語版のリンク切れ・はみ出し・訳し漏れの確認 |
| `gen_diff.py`・`page_text.py` | 生成物の変化の要約（生成物は `git diff` に本文が出ない設定）と、HTML を本文だけのテキストにする（AI が読む量を減らす） |
| `css_prune.py`・`code_health.py` | 使われていない CSS の一覧・削除と、コードの健康診断（月1回の点検） |
| `media_preview.js` | ホームページの「私たちのメディア」に載せるアキヤドの画面見本を、今のトップから撮り直す。**アキヤドのトップの見た目を変えたら必ず実行する**（人の指摘 2026-12-25：刷新後も古い画面が載っていた）。`node tools/media_preview.js` のあと `build.py` |
| `check/site_check.js` | サイト全体の点検（全ページ×スマホ・PC幅で、JSエラー・読み込み失敗・リンク切れ・はみ出し・本番との見た目の差分。例：`node tools/check/site_check.js --no-visual`） |
| `forms/Code.gs` | お問い合わせフォームの受け口（Google Apps Script。自動返信・添付ファイル保存） |
| `check/lazyshot.js` | ページ全体のスクリーンショット（例：`node tools/check/lazyshot.js media.html 390 shot.png`） |

## よく使う設定

* 記事の公開日：記事の `date` を変える（公開日前の記事は、自動で一覧から隠れる）
* お客様の声：実際の声がそろったら `build.py` の `SAMPLE_VOICES` を差し替え、`SHOW_SAMPLE_VOICES=1 python3 tools/build.py` で確認
* フォームの送信先：`YOUR_FORM_ID`・`YOUR_CAREERS_FORM_ID` を Formspree の発行IDに置き換える

## サイトの構造（CLAUDE.md から移した。人の依頼 2026-12-18）

- **サイトは生成スクリプトで作る。HTML を直接書き換えない。** `pages/`・`css/` 以外の生成物・`seo/`（sitemap・robots・llms.txt）・`js/media-index.js`・`docs/site-spec.md` は `python3 tools/build.py` が作る（依存: `pip install beautifulsoup4 pillow`。使い方は `tools/README.md`）。直すのは次のデータ:
  - 記事: `tools/articles_*.py`（AI社員チームが新しく足す記事は `tools/articles_auto.py`）。図は `tools/figures.py`
  - ページの文言・構成・テーマ・ガイド・よくある悩み・llms.txt: `tools/build_parts/*.py`（`tools/build.py` は入口で、本体を役割ごとのファイルに分けてある。どのファイルに何があるかは `build.py` の `BUILD_PARTS` の注記。資料に「`build.py` の `○○`」とあれば、`Grep "def ○○\|^○○ = " tools/build_parts` で探す）
  - 共通の見た目・動き: `css/style.css`・`js/main.js`（手で直す。版番号は build.py が自動で付ける）
- **技術負債をためない書き方**（人の方針 2026-10-29）: ①CSS は、後ろに上書きのルールや `!important` を足して押し切らず、元のルールを直す ②使わなくなったクラス・ルール・関数は、その場で消す ③似た処理・似た部品が2つ目になったら、共通の関数・部品にまとめる ④記事データは `tools/articles_*.py`、図は `tools/figures.py` に置き、`tools/build_parts/` にはページの組み立てと設定だけを書く。1つのファイルが800行を超えたら、役割で分けて `BUILD_PARTS` に足す。月1回、`/seo-daily` で見た目を変えずに片付ける（「月1回のコードの点検」）。
- 作り直したら必ず `python3 tools/seo_check.py`（エラー0）と `node tools/check/site_check.js`（**サイト全体の点検**。全ページをスマホ幅・PC幅で開き、JSエラー・読み込み失敗・リンク切れ・横はみ出し・画像の欠けを点検し、本番ブランチとの見た目の差分も比べる。重大0）を通す。
- **ブランチを合わせるときの衝突**（2026-12-03 の失敗から）：`git checkout --ours/--theirs` で丸ごと片方を取ってよいのは生成物（`pages/`・`404.html`・`seo/`・`js/media-index.js`・`docs/site-spec.md`）だけで、取ったあと必ず `python3 tools/build.py` で作り直す。ソース（`tools/`・`css/`・`js/`・`docs/`）は衝突の印を手で直して両方の中身を残し、衝突のないファイルも含めて、両側で足した規則・関数・章が残っているかを Grep で確かめてからコミットする（ホームページの CSS 約200行とデザインの決まり10章が消え、本番のホームページが崩れたまま5日間出ていた）。
- HTML は `pages/` にある（例外: `404.html` はリポジトリ直下）。公開URLは `vercel.json` の rewrites で対応づける: `/` → `pages/index.html`、`/xxx.html` → `pages/xxx.html`、`/media/xxx.html` → `pages/media/xxx.html`、`/robots.txt`・`/sitemap.xml`・`/llms.txt` → `seo/`。
- `docs/`・`tools/`・`.claude/`・`CLAUDE.md` は `.vercelignore` で公開対象外。
- メディア「アキヤド（空き家と民泊のメディア）」は `/media.html`（トップ）と `/media/` 配下。
  - 記事: `pages/media/<slug>.html`。テーマ（カテゴリ）は `sell` 売る・手放す／`lend` 貸す・任せる／`house` 物件・改修／`start` 開業・手続き／`money` お金・税金／`operate` 集客・運営／`trend` 観光と地域（`category-<キー>.html`）。
  - ガイド（読者の状況別）: `guide-sell`（売りたい）・`guide-use`（活かしたい）・`guide-side`（副業で宿をはじめたい）・`guide-run`（宿の運営を伸ばしたい＝運営中の方。集客・採用の記事の受け皿。Step 1 数字・Step 2 予約を増やす・Step 3 人手と運営）。記事データの `guides` で Step に並ぶ。`services` の先頭が `marketing`／`recruit` の記事は、記事中の相談の案内が WEB集客支援／WEB採用支援に向く。
  - ほかに `learn.html`（体系的に学ぶ）、`plans.html`、`service-*.html`、`company.html`、`search.html`（noindex）、`contact.html`・`thanks.html`。
- 英語版の公開はやめた（`tools/i18n/` は残っているが使っていない）。
- お問い合わせフォームは全ページ **Google Apps Script**（`tools/forms/Code.gs`）に送る。自動返信・社内通知・添付ファイルのドライブ保存・スプレッドシート記録を行う。`Code.gs` を変えたら、人が Apps Script に貼り直して「新バージョン」でデプロイする必要がある（`docs/forms-setup-guide.md`）。「サービス資料の請求」の自動返信にはドライブの資料 PDF（スクリプト プロパティ `DOC_FILE_ID`）を添付し、フォームのメルマガ受け取りの同意（任意・初期はチェックなし）はスプレッドシートの「メルマガ」列に記録する（配信は未実装）。
- 写真: `images/photos/<名前>.jpg`（原寸のまま。再圧縮しない）と `images/photos/w/<名前>-800.webp`（軽量版）。記事の写真は、1枚を1つの記事にだけ使う。合う写真がなければ Unsplash（コネクタ）から選び、`images/photos/u-<名前>.jpg` に置いて `docs/photo-credits.md` に出典を書く（`docs/design-guide.md`）。看板・屋号・ロゴが読める店や宿、作品、顔がはっきり分かる人が写った写真は選ばない（写っているものの権利は Unsplash の許可に含まれない。人の指摘 2026-11-28）。
- 予約公開: 記事データの `date` が公開日。`js/main.js` が公開日前の記事を一覧・関連記事・ガイド・検索から隠す（HTML はできるが、sitemap・llms.txt には公開日を迎えた記事だけ載る。公開日前の記事ページを直接開いた場合は、そのまま表示する。以前の JS による記事一覧への転送は、Google に「ページにリダイレクトがあります」と記録されるためやめた）。
- 計測: GA4（G-RZVE2XBPQ2）と Microsoft Clarity。イベント: `generate_lead`（お問い合わせ完了）・`cta_click`・`select_guide`・`search`。自動返信メールのリンクには `utm_source=autoreply` が付く。

## ツール

| コマンド | 用途 |
|---|---|
| `python3 tools/build.py` | サイト全体を作り直す（記事データ・設定から HTML・sitemap・llms.txt・仕様書まで） |
| `node tools/check/site_check.js [--no-visual] [--out ファイル]` | サイト全体の点検（表示・動作・リンク・はみ出し・本番との見た目の差分） |
| `node tools/check/forms_check.js` | **フォームの点検**（人の指摘 2027-01-02）。全フォームを PC・スマホで実際に入力・送信し、選んだ印が見えるか・必須の確認・エラーの見え方・添付・電話番号の書き方・応答がないときを確かめる。送信先は模擬で、本物には送らない。フォーム・`js/main.js` の送信・入力欄の CSS を変えたら必ず実行し、問題0件にする |
| `python3 tools/seo_check.py [--json]` | 全ページの SEO/AIO チェック |
| `python3 tools/article_score.py <原稿 or HTML>` | 記事の機械採点（40点分）と重大NGのゲート判定。合格は品質管理部の60点と合わせて90点以上（playbook 5章） |
| `python3 tools/analytics.py` | GA4/Search Console のレポート（要 `pip install -r tools/requirements.txt` と環境変数） |
| `python3 tools/plan.py simulate / check / weekly` | **CV 計画**（いつまでに何件の CV を見込むか）のシミュレーション、計画に対する進み具合と「今日の最優先」（定期実行では月曜だけ）、週次レポート（前提は `docs/seo/plan.json`、計画は `docs/seo/plan.md`、記録は `docs/seo/plan-tracking.md`、週次は `docs/seo/reports/`） |
| `python3 tools/pdca.py new / baseline <ID> / check / report` | 改善施策（PDCA）の登録・ベースライン取得・効果の判定・集計（台帳は `docs/seo/experiments.md`） |
| `python3 tools/youtube_research.py "キーワード"` | YouTube の動画情報・概要欄（要 `YOUTUBE_API_KEY`。コメント本文は保存しない） |
| `python3 tools/yt_trend.py "キーワード" [--transcripts 3]` | **伸びている動画の発見**（最近・登録者が少ない・再生÷登録者が高い動画に絞る）と、上位の字幕・概要欄（`/tmp/akiyado-yt/` にだけ置く）。要 `pip install yt-dlp`（数字は `YOUTUBE_API_KEY` があれば API で取る） |
| `python3 tools/x_post_date.py <投稿URL...> [--days 180]` | X の投稿 URL から投稿日を出す（WebSearch を x.com に絞って集めた投稿の古さを見る） |
| `python3 tools/estat.py lodging 静岡県` ／ `akiya 静岡県 下田市` ／ `search "キーワード"` | e-Stat（政府統計）から宿泊者数・外国人の割合（宿泊旅行統計調査）、空き家数・空き家率（住宅・土地統計調査）などを出典つきで取る（要 `ESTAT_APP_ID`。結果は `docs/sources/estat/`）。**記事の統計の数字はこれで取り、出典を付ける** |
| `python3 tools/code_health.py [--record]` | コードの健康診断（大きいファイルの行数・CSS の重ね書き・使われていないルール・seo_check）。月1回の点検で使い、記録は `docs/seo/code-health.md` |
| `python3 tools/css_prune.py [--apply]` | `css/style.css` のうち、どのページ・ソースでも使われていないルールの一覧（`--apply` で消す。消したら build → site_check で見た目の差分0を確かめる） |
| `python3 tools/build_dashboard.py` | `docs/dashboard.md` の再生成 |
| `python3 tools/indexnow.py diff <基準> / urls <URL...> / all [--dry-run]` | IndexNow で、変わった URL を Bing などに知らせる（AI 検索に載るまでを早める）。本番ブランチへの反映時に GitHub Actions が自動で実行する。直下の `<32桁>.txt` は鍵のファイル（消さない） |
| `bash tools/check_secrets.sh` | コミット前の鍵の混入チェック |
| `python3 tools/youtube_analytics.py report / retention <動画ID>` | YouTube のチャンネルの数字（再生・平均再生率・視聴者維持・入口）。要 `YT_CLIENT_ID`・`YT_CLIENT_SECRET`・`YT_REFRESH_TOKEN`（analytics-setup.md 8章） |
| `python3 tools/video/make_strategy_ep<N>.py [出力] [--hq]` ／ `make_reel.py` ／ `layout_check.py` | YouTube の解説動画・リール（縦長）の書き出しと自動点検（`docs/youtube/manual.md` 4章） |
| `python3 tools/eyecatch.py [slug ...]` | 記事のアイキャッチ（記事トップ・OGP、1200×630）を `images/eyecatch/<slug>.jpg` に作る。デザインは記事ごとに `tools/eyecatch_designs.py` に書く（なければ標準デザイン）。作ったあと `python3 tools/build.py` で反映 |
| `node tools/check/linebreak_samples.js [--only id] [--shots フォルダ] [--update id]` | **改行の見本の回帰テスト**。人が確かめた改行（`tools/check/linebreak_samples.json`）が崩れていないかを、Web フォントを読み込んだ実際の表示で行ごとに比べる（approved が崩れたら NG。`docs/design-guide.md` 8章） |
| `node tools/check/line_quality.js [--widths 360,375,390,414] [--only ページ名] [--out ファイル]` | 改行の質の点検。全ページをスマホ幅で開き、文字のはみ出しと、行末に残った開きかっこを数える（どちらも0件にする。`docs/design-guide.md` 3章） |
| `node tools/check/badge_center.js [--widths 390,1280] [--only ページ名]` | 丸い印（円の中の数字・「Q」など）の文字が円の真ん中にあるかを、画面を撮って測る（1px を超えるずれを出す。`docs/design-guide.md` 3章） |
| `node tools/check/gutters.js [--widths 375,390] [--only ページ名の一部] [--min 16]` | 文字の左右の余白の点検。スマホ幅で全ページを開き、端からの余白が決まりより狭い所（文字そのものの位置で測る）と、左右がそろっていない所を数える（0件にする。`docs/design-guide.md`） |
| `node tools/check/column_center.js [--widths 390,1280] [--only ページ名]` | 縦の線で区切った同じ幅の列（数字＋短い説明の並び）で、文字が列の中央にない所を数える。文章が入る列（1つでも31文字以上）は左揃えでよいので数えない（社長の指摘 2026-12-25） |
| `node tools/check/punct_center.js [--widths 390,1280] [--only ページ名]` | 中央揃え・右揃えの行で、行末の句読点のせいで見た目の中心がずれていないかを測る（0件にする。`docs/design-guide.md` 3章） |
| `node tools/check/photo_text_contrast.js [--widths 390,1280] [--only ページ名の一部]` | 写真の上の文字の読みやすさの点検。文字を消した画面で文字の下の写真の明るさを測り、コントラスト比が足りない所を数える（大きい文字 3・それ以外 4.5。0件にする。`docs/design-guide.md` 3章） |
| `node tools/check/short_lines.js [--all] [--widths 375,390] [--only ページ名]` | 最後の行が3文字以下の文が、続けて起きている所をスマホ幅で数える（2〜3文字の最後の行そのものは許す。`--all` で全部。`docs/design-guide.md` 3章） |
| `node tools/check/text_overlap.js [--only ページ名] [--widths 360,390,1280]` | 別々の要素の文字どうしが重なっている所を出す。端末の字の幅の差を見込み、字間を広げた状態でも測る（人の指摘 2027-01-02） |
| `python3 tools/gen_diff.py [基準]` | 生成物（`pages/`・`404.html`・`js/media-index.js`・`seo/`）の変化を、同じ変化をまとめて短く出す（生成物は `git diff` に本文が出ない設定） |
| `python3 tools/page_text.py <HTML...>` | 生成された HTML を本文だけのテキストにする（見出し・段落・表・画像の alt）。記事 HTML は1ファイル10万字を超えるので、中身の確認・採点はこれで読む |
