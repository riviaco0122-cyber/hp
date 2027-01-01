// 小さく並べる見本（動画のコマ g-cut・表紙 g-t）は、表示の3倍の幅まで縮めて置く（SNS運用のページが重くなるため）
// 見本の画面を撮って images/samples/ に webp で置く。使い方: node tools/samples/shoot.js [名前の先頭]
// 1枚＝[ファイル名, 元の HTML, ページ, 幅, 高さ（FULL は上から下まで）, 倍率]。変えたら web_samples.py の画像の大きさも合わせる
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const FULL = 0; // 高さの代わりに書くと、ページの上から下までを撮る
const SHOTS = [
  // ホームページ制作（site.html）：6つのページ（PC・スマホ）、上から下までのトップページ、設計図に使う6つの帯
  ['nokiba-top-pc', 'site', 'top', 1280, 800, 1.5], ['nokiba-top-card', 'site', 'top', 1200, 800, 1],
  ...['top', 'service', 'company', 'contact', 'faq', 'privacy'].flatMap(p => [[`s-${p}`, 'site', p, 1280, p === 'top' ? 800 : 853, 1.6], [`s-${p}-sp`, 'site', p, 390, p === 'top' ? 640 : 700, 2]]),
  ...[1, 2, 3, 4, 5, 6].map(i => [`s-b${i}`, 'site', `b${i}`, 1280, FULL, 1.25]),
  // 業種ごとのトップページ：工務店（site.html）・会計事務所・貸切の宿（tops.html）。上から下まで
  ...[['full', 'site', 'full'], ['tax', 'tops', 'tax'], ['inn', 'tops', 'inn']].flatMap(([n, f, p]) => [[`t-${n}`, f, p, 1280, FULL, 1], ...(p === 'full' ? [] : [[`t-${n}-pc`, f, p, 1280, 800, 1.25]]), [`t-${n}-sp`, f, p === 'full' ? 'top' : p, 390, 700, 2]]),
  // 採用ホームページ制作（minamo.html）：6つのページ（PC・スマホ）と、上から下までのトップページ
  ['minamo-top-sp', 'minamo', 'top', 390, 760, 2], ['minamo-top-card', 'minamo', 'top', 1200, 912, 1],
  ...['top', 'work', 'people', 'terms', 'faq', 'form'].flatMap(p => [[`s-r-${p}`, 'minamo', p, 1200, 912, 1.7], [`s-r-${p}-sp`, 'minamo', p, 390, 760, 2]]),

  // 戦略の計画書（1枚の要約と、段階ごとの3ページ）
  ...['sum', 'issue', 'lines', 'market', 'rivals', 'reason', 'strong', 'fix', 'stop', 'who', 'promise', 'later', 'order', 'budget', 'watch'].map(p => [`p-${p}`, 'plan', p, 960, 540, 2.2]), ['p-sum-sp', 'plan', 'sum-sp', 390, 588, 2],
  // 採用計画書（8枚で1つの計画）と、採用代行で届くもの3枚
  ...['sum', 'need', 'who', 'reason', 'budget', 'select', 'days', 'watch', 'job', 'letter', 'report'].map(p => [`h-${p}`, 'hire', p, 960, 540, 2.2]), ['h-sum-sp', 'hire', 'sum-sp', 390, 588, 2],
  // 地図と、地図に出る店の情報
  ['m-town', 'map', 'town', 900, 980, 1.6], ['m-trio', 'map', 'trio', 760, 900, 1.6], ['m-dist', 'map', 'dist', 500, 300, 2],
  ['m-before', 'map', 'before', 340, 474, 2], ['m-after', 'map', 'after', 380, 700, 2], ['m-reply', 'map', 'reply', 480, 452, 2.2],
  // SEO対策・SNS運用でお渡しする資料
  ...[['words', 960, 540, 2.2], ['words-sp', 390, 606, 2], ['outline', 960, 540, 2.2], ['outline-sp', 390, 640, 2], ['seo-report', 960, 540, 2.2], ['seo-report-sp', 390, 556, 2], ['reels', 440, 660, 2], ['prof', 390, 620, 2], ['j1', 390, 620, 2], ['j2', 390, 620, 2], ...[1, 2, 3, 4, 5, 6].map((n) => [`cut${n}`, 390, 694, 1.4]), ...[1, 2, 3, 4].map((n) => [`t${n}`, 390, 694, 1.4]), ['diag', 960, 540, 2.2], ['diag-sp', 390, 772, 2], ['year', 960, 540, 2.2], ['year-sp', 390, 740, 2], ['draft', 960, 540, 2.2], ['draft-sp', 390, 800, 2], ['sns-report', 960, 540, 2.2], ['sns-report-sp', 390, 610, 2]].map(([p, w, h, k]) => [`g-${p}`, 'organic', p, w, h, k]),
  // 仕事で使う・できあがる画面と書類
  ...[['cal', 1120, 676, 2.15], ['cal-sp', 390, 736, 2], ['week', 900, 538, 2.4], ['mail', 620, 560, 1.9],
    ['jobsite', 380, 606, 2], ['serp', 390, 536, 2], ['article', 680, 836, 1.5], ['ad', 380, 612, 2]].map(([p, w, h, k]) => [`d-${p}`, 'desk', p, w, h, k]),
  // 広告の3ページ：管理画面・広告・設計書・月次レポート（設計書は広告の画像を読むので、ad1〜ad3 を先に撮る）
  ...[['ad1', 480, 600, 2], ['ad2', 480, 600, 2], ['ad3', 480, 600, 2], ['terms', 1200, 732, 1.6], ['terms-sp', 350, 650, 2.4], ['sns', 1200, 614, 1.6], ['sns-sp', 350, 522, 2.4], ['jobs', 1200, 644, 1.6], ['jobs-sp', 350, 532, 2.4],
    ...['kw', 'area', 'rep', 'splan', 'srep', 'jplan', 'jrep'].map(p => [p, 960, 540, 2.2])].map(([p, w, h, k]) => [`a-${p}`, 'ads', p, w, h, k]),
  // 広告の3ページ：広告が表示される画面
  ...['h-reel', 'h-site', 'h-serp', 's-reel', 's-feed', 's-book', 'c-reel', 'c-feed', 'c-jobs'].map(p => [`v-${p}`, 'slots', p, 360, 480, 3]),
  // 業種や働き方ごとの画面：地図の掲載、求人、検索から開くページ
  ...['m-iza', 'm-sei', 'm-ref', 'j-full', 'j-part', 'j-pro'].map(p => [`x-${p}`, 'trades', p, 240, 470, 3]),
  // 広告と、広告を押すと開くページ（lp.html）
  ...['mame', 'kashi', 'ie'].flatMap(k => [`a-${k}`, `l-${k}1`, `l-${k}2`, `l-${k}3`]).map(p => [`x-${p}`, 'lp', p, 260, 520, 3]),
  ...['mame', 'kashi', 'ie'].map(k => [`x-l-${k}`, 'lp', `l-${k}`, 260, 1560, 3]),
  ...['g-kiki', 'g-hikko', 'g-juku'].map(p => [`x-${p}`, 'lp', p, 400, 470, 3]),
  ...['s-kako', 's-zei', 's-yado'].map(p => [`x-${p}`, 'trades', p, 400, 264, 3]),
];
(async () => {
  const out = path.join(__dirname, '../../images/samples'), b = await chromium.launch();
  const todo = SHOTS.filter(([n]) => !process.argv[2] || n.startsWith(process.argv[2]));
  const run = async () => { while (todo.length) { // 4枚ずつ同時に撮る
    const [name, src, p, width, height, k] = todo.shift();
    const deviceScaleFactor = width <= 500 && height ? Math.max(k, 3) : k; // スマホで横いっぱいに出る画像は、画面の細かさ（3倍）に合わせる。2倍だと文字がにじむ（人の指摘 2026-12-26）
    const page = await b.newPage({ viewport: { width, height: height || 10 }, deviceScaleFactor });
    page.on('pageerror', x => { console.error(`撮影に失敗：${name}（${x.message}）`); process.exit(1); }); // 元の HTML が壊れていると白い画像になる（2027-01-01 に起きた）
    await page.goto(`file://${__dirname}/${src}.html?p=${p}`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(150);
    // 文字と線だけの書類は劣化のない形式（lossless）で、写真の入った画面は高い品質（90）で保存する
    const png = path.join(os.tmpdir(), name + '.png');
    await page.screenshot({ path: png, fullPage: !height }); await page.close();
    execFileSync('python3', ['-c', 'import sys,os;from PIL import Image;i=Image.open(sys.argv[1]).convert("RGB");o=sys.argv[2];b=os.path.basename(o);W=660 if b.startswith(("g-cut","g-t")) else i.width;i=i.resize((W,round(i.height*W/i.width)),Image.LANCZOS) if W<i.width else i;i.save(o,quality=90,method=6);n=os.path.getsize(o);i.save(o+".l",format="WEBP",lossless=True,method=6);os.replace(o+".l",o) if os.path.getsize(o+".l")<n*1.7 else os.remove(o+".l")', png, path.join(out, name + '.webp')]);
    fs.unlinkSync(png);
  } };
  await Promise.all([1, 2, 3, 4].map(run));
  await b.close();
})();
