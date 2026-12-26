// ホームページの「私たちのメディア」に載せるアキヤドの画面見本（images/media-preview-{pc,sp}.webp）を、今のトップから撮り直す。
// アキヤドのトップ（media.html）の見た目を変えたら必ず実行し、そのあと python3 tools/build.py を実行する。
//   node tools/media_preview.js [書体のフォルダ]
//   書体のフォルダ：Google Fonts に届かない環境用（@fontsource-variable の noto-sans-jp・noto-serif-jp が入ったフォルダ）
const { chromium } = require('playwright'), fs = require('fs'), http = require('http'), path = require('path');
const { execFileSync } = require('child_process'), os = require('os');
const ROOT = path.join(__dirname, '..'), FONTS = process.argv[2] && path.resolve(process.argv[2]);
const TYPES = { html: 'text/html', webp: 'image/webp', avif: 'image/avif', jpg: 'image/jpeg', png: 'image/png', svg: 'image/svg+xml', js: 'text/javascript', css: 'text/css', woff2: 'font/woff2' };
const SHOTS = [['pc', 1440, 900, 1440], ['sp', 390, 780, 520]]; // 名前・画面の幅・高さ・書き出す幅
const server = http.createServer((q, r) => {
  const u = decodeURI(q.url.split('?')[0]);
  const f = u.startsWith('/_fonts/') ? path.join(FONTS || ROOT, u.slice(8)) : fs.existsSync(ROOT + u) && fs.statSync(ROOT + u).isFile() ? ROOT + u : ROOT + '/pages' + u;
  fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPES[f.split('.').pop()] || 'text/plain' }); r.end(d); });
}).listen(0);
(async () => {
  const base = `http://localhost:${server.address().port}`, browser = await chromium.launch(), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mp-'));
  const css = FONTS && ['noto-sans-jp', 'noto-serif-jp'].map(n => fs.readFileSync(`${FONTS}/${n}/index.css`, 'utf8').replaceAll(' Variable', '').replaceAll('url(./', `url(${base}/_fonts/${n}/`)).join('');
  for (const [name, width, height, out] of SHOTS) {
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
    if (css) await page.route('**/fonts.googleapis.com/**', r => r.fulfill({ contentType: 'text/css', body: css }));
    await page.goto(`${base}/media.html`);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(800);
    const png = path.join(tmp, `${name}.png`);
    await page.screenshot({ path: png });
    execFileSync('python3', ['-c', 'import sys\nfrom PIL import Image\na=Image.open(sys.argv[1]).convert("RGB");w=int(sys.argv[3])\na.resize((w,round(a.height*w/a.width)),Image.LANCZOS).save(sys.argv[2],"WEBP",quality=84,method=6)', png, path.join(ROOT, `images/media-preview-${name}.webp`), String(out)]);
    await page.close();
  }
  fs.rmSync(tmp, { recursive: true });
  await browser.close();
  server.close();
})().catch(e => { console.error(e); process.exit(1); });
