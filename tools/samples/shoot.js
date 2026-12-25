// 見本の画面を撮って images/samples/ に webp で置く。使い方: node tools/samples/shoot.js [名前の一部]
// 1枚＝[ファイル名, 元の HTML, ページ, 幅, 高さ, 倍率]。変えたら web_samples.py の画像の大きさも合わせる
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const NOKIBA = ['top', 'service', 'company', 'contact', 'faq', 'privacy'];
const SHOTS = [
  ['nokiba-top-pc', 'nokiba', 'top', 1440, 900, 1.25], ['nokiba-top-sp', 'nokiba', 'top', 390, 760, 2],
  ...NOKIBA.flatMap(p => [[`nokiba-${p}-card`, 'nokiba', p, 1200, 800, 1], [`nokiba-${p}-card-sp`, 'nokiba', p, 390, 520, 2]]),
  ['hirune-top-pc', 'shops', 'cafe', 1440, 900, 1], ['hirune-top-sp', 'shops', 'cafe', 390, 620, 2],
  ['hoshimizu-top-pc', 'shops', 'mizu', 1440, 900, 1], ['hoshimizu-top-sp', 'shops', 'mizu', 390, 620, 2],
  ['minamo-top-pc', 'minamo', 'top', 1440, 900, 1.25], ['minamo-top-sp', 'minamo', 'top', 390, 760, 2],
  ['minamo-work-pc', 'minamo', 'work', 1440, 1040, 1.25], ['minamo-work-sp', 'minamo', 'work', 390, 760, 2],
  ...['top', 'work', 'people', 'terms', 'faq', 'form'].map(p => [`minamo-${p}-card`, 'minamo', p, 1000, 760, 1]),
];
(async () => {
  const out = path.join(__dirname, '../../images/samples'), b = await chromium.launch();
  for (const [name, src, p, width, height, deviceScaleFactor] of SHOTS.filter(([n]) => !process.argv[2] || n.includes(process.argv[2]))) {
    const page = await b.newPage({ viewport: { width, height }, deviceScaleFactor });
    await page.goto(`file://${__dirname}/${src}.html?p=${p}`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const png = path.join(os.tmpdir(), name + '.png');
    await page.screenshot({ path: png }); await page.close();
    execFileSync('python3', ['-c', 'import sys;from PIL import Image;Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],quality=82,method=6)', png, path.join(out, name + '.webp')]);
    fs.unlinkSync(png);
  }
  await b.close();
})();
