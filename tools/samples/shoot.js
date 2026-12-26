// 見本の画面を撮って images/samples/ に webp で置く。使い方: node tools/samples/shoot.js [名前の先頭]
// 1枚＝[ファイル名, 元の HTML, ページ, 幅, 高さ, 倍率]。変えたら web_samples.py の画像の大きさも合わせる
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const NOKIBA = ['top', 'service', 'company', 'contact', 'faq', 'privacy'];
const SHOTS = [
  ['nokiba-top-pc', 'nokiba', 'top', 1440, 900, 1.25],
  ...NOKIBA.map(p => [`nokiba-${p}-card`, 'nokiba', p, 1200, 800, 1]),
  ['hirune-top-sp', 'shops', 'cafe', 390, 620, 2],
  ['hoshimizu-top-sp', 'shops', 'mizu', 390, 620, 2],
  ['minamo-top-pc', 'minamo', 'top', 1440, 900, 1.25], ['minamo-top-sp', 'minamo', 'top', 390, 760, 2],
  ['minamo-work-pc', 'minamo', 'work', 1440, 1040, 1.25], ['minamo-work-sp', 'minamo', 'work', 390, 760, 2],
  ...['top', 'work', 'people', 'terms', 'faq', 'form'].map(p => [`minamo-${p}-card`, 'minamo', p, 1000, 760, 1]),
  // 困りごとの画面と書類
  ...[['website', 560, 560], ['map', 360, 640], ['seo', 520, 520], ['search-ads', 360, 640], ['sns-ads', 400, 430], ['sns', 360, 514], ['recruit-plan', 460, 376], ['recruit-site', 360, 620], ['recruit-ads', 420, 470], ['recruit-rpo', 360, 560]].map(([p, w, h]) => [`t-${p}`, 'trouble', p, w, h, 720 / w]),
  // 戦略の計画書（1枚の要約と、段階ごとの3ページ）
  ...['sum', 'issue', 'lines', 'need', 'market', 'rivals', 'reason', 'strong', 'fix', 'stop', 'who', 'promise', 'later', 'order', 'budget', 'watch'].map(p => [`p-${p}`, 'plan', p, 960, 540, 2.2]), ['p-sum-sp', 'plan', 'sum-sp', 390, 588, 2],
  // 地図と、地図に出る店の情報
  ['m-town', 'map', 'town', 900, 980, 1.6], ['m-trio', 'map', 'trio', 760, 900, 1.6], ['m-dist', 'map', 'dist', 500, 300, 2], ['m-wide', 'map', 'wide', 720, 540, 2], ['m-clinic', 'map', 'clinic', 720, 540, 2],
  ['m-before', 'map', 'before', 340, 474, 2], ['m-after', 'map', 'after', 380, 700, 2], ['m-reply', 'map', 'reply', 480, 452, 2.2],
  // SEO対策・SNS運用でお渡しする資料
  ...[['words', 960, 540, 2.2], ['words-sp', 390, 606, 2], ['outline', 960, 540, 2.2], ['outline-sp', 390, 640, 2], ['seo-report', 960, 540, 2.2], ['seo-report-sp', 390, 556, 2], ['promo', 390, 520, 2], ['post', 390, 508, 2], ['year', 960, 540, 2.2], ['year-sp', 390, 600, 2], ['draft', 960, 540, 2.2], ['draft-sp', 390, 872, 2], ['sns-report', 960, 540, 2.2], ['sns-report-sp', 390, 610, 2]].map(([p, w, h, k]) => [`g-${p}`, 'organic', p, w, h, k]),
  // 仕事で使う・できあがる画面と書類
  ...[['cal', 1120, 676, 2.15], ['cal-sp', 390, 736, 2], ['back', 900, 480, 2.4], ['back-sp', 390, 456, 2], ['week', 900, 538, 2.4], ['week-sp', 390, 672, 2], ['mail', 620, 560, 1.9],
    ['job-before', 420, 520, 2], ['jobs', 380, 640, 2], ['jobsite', 380, 606, 2], ['serp', 390, 536, 2], ['serp-seo', 390, 330, 2], ['article', 680, 836, 1.5], ['ad', 380, 612, 2], ['ad-job', 380, 612, 2],
    ['feed', 440, 660, 2], ['company', 640, 434, 1.5]].map(([p, w, h, k]) => [`d-${p}`, 'desk', p, w, h, k]),
];
(async () => {
  const out = path.join(__dirname, '../../images/samples'), b = await chromium.launch();
  const todo = SHOTS.filter(([n]) => !process.argv[2] || n.startsWith(process.argv[2]));
  const run = async () => { while (todo.length) { // 4枚ずつ同時に撮る
    const [name, src, p, width, height, deviceScaleFactor] = todo.shift();
    const page = await b.newPage({ viewport: { width, height }, deviceScaleFactor });
    await page.goto(`file://${__dirname}/${src}.html?p=${p}`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(150);
    const png = path.join(os.tmpdir(), name + '.png');
    await page.screenshot({ path: png }); await page.close();
    execFileSync('python3', ['-c', 'import sys;from PIL import Image;Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],quality=82,method=6)', png, path.join(out, name + '.webp')]);
    fs.unlinkSync(png);
  } };
  await Promise.all([1, 2, 3, 4].map(run));
  await b.close();
})();
