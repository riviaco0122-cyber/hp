// 見本の画面を撮って images/samples/ に webp で置く。使い方: node tools/samples/shoot.js [名前の先頭]
// 1枚＝[ファイル名, 元の HTML, ページ, 幅, 高さ（FULL は上から下まで）, 倍率]
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const FULL = 0; // 高さの代わりに書くと、ページの上から下までを撮る
const SHOTS = [
  // 冒頭の絵：スマートフォンで見ている、SNS（tt・ig・yt）・検索結果（gs・gq）・応募者とのメッセージ（rp）の画面
  ...['tt', 'ig', 'yt', 'gs', 'gu', 'gq', 'rp'].map(p => [`f-${p}`, 'feeds', p, 390, 844, 2]),
  // SNS広告・採用広告のバナー（正方形）
  ...['weld', 'clean', 'inn', 'don', 'tea', 'home', 'paint', 'rent', 'satei', 'condo', 'daiku', 'yaki', 'kojo', 'okashi', 'sentaku', 'karada'].map(p => [`bn-${p}`, 'banners', p, 600, 600, 2]),
  // 横に流して見せる、業種ごとのスマートフォンのトップページ（h＝ホームページ、r＝採用ホームページ）
  ...['fudo', 'sushi', 'seitai', 'ie', 'yado', 'kissa', 'soji', 'koum', 'r1', 'r2', 'r3', 'r4', 'r5'].map(p => [`ph-${p}`, 'phones', p, 390, 820, 2]),
  // サービス一覧のカードの絵（ph-・f- を撮ったあとに撮る。中に使っているため）
  ...['website', 'recruit-site', 'seo', 'search-ads', 'sns', 'recruit-rpo'].map(p => [`cd-${p}`, 'cards', p, 720, 530, 2]),
  // Googleマップ（map・trades）、記事（desk）、求人サイト（slots）、検索広告を開いた先（lp）
  ['m-dist', 'map', 'dist', 500, 300, 2], ['x-m-sei', 'trades', 'm-sei', 240, 470, 3], ['d-article', 'desk', 'article', 680, 836, 1.5], ['v-c-jobs', 'slots', 'c-jobs', 360, 480, 3], ['x-g-kiki', 'lp', 'g-kiki', 400, 470, 3],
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
    execFileSync('python3', ['-c', 'import sys,os;from PIL import Image;i=Image.open(sys.argv[1]).convert("RGB");o=sys.argv[2];b=os.path.basename(o);W=780 if b.startswith(("f-","ph-")) else i.width;i=i.resize((W,round(i.height*W/i.width)),Image.LANCZOS) if W<i.width else i;i.save(o,quality=90,method=6);n=os.path.getsize(o);i.save(o+".l",format="WEBP",lossless=True,method=6);os.replace(o+".l",o) if os.path.getsize(o+".l")<n*1.7 else os.remove(o+".l")', png, path.join(out, name + '.webp')]);
    fs.unlinkSync(png);
  } };
  await Promise.all([1, 2, 3, 4].map(run));
  await b.close();
})();
