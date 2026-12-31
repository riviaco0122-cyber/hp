// 保存できる見本の書類を、文字を選べる PDF で images/samples/doc-*.pdf に書き出す。要 pip install pypdf。使い方: node tools/samples/pdf.js [冊の名前]。中身を変えたら shoot.js のあとに実行する
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const BOOKS = new Function(fs.readFileSync(path.join(__dirname, 'books.js'), 'utf8') + ';return BOOKS')();
(async () => {
  const b = await chromium.launch(), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pdf-')), out = path.join(__dirname, '../../images/samples');
  const names = Object.keys(BOOKS).filter(k => !process.argv[2] || k === process.argv[2]);
  const todo = names.flatMap(k => BOOKS[k].pages.map(([src, p], i) => [src, p, path.join(tmp, `${k}-${i}.pdf`)]));
  await Promise.all([1, 2, 3, 4, 5].map(async () => { while (todo.length) {
    const [src, p, to] = todo.shift(), page = await b.newPage({ viewport: { width: 960, height: 540 } });
    page.on('pageerror', e => console.log(p, e.message));
    // webp は PDF の中で大きくなるので、JPEG に替えて渡す
    await page.route('**/*.webp', r => { const o = path.join(tmp, path.basename(r.request().url()) + `-${p.replace(':', '')}.jpg`); execFileSync('python3', ['-c', 'import sys;from PIL import Image;i=Image.open(sys.argv[1]).convert("RGB");i.thumbnail((1000,1000));i.save(sys.argv[2],quality=88)', new URL(r.request().url()).pathname, o]); r.fulfill({ path: o, contentType: 'image/jpeg' }); });
    await page.goto(`file://${__dirname}/${src}.html?p=${p}`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const over = await page.evaluate(() => { const m = document.querySelector('main'); if (!m) return ''; const r = m.getBoundingClientRect(), bad = [...m.querySelectorAll('*')].filter(x => { const q = x.getBoundingClientRect(); return q.width && (q.bottom > 457 || q.right > 922) }); const l = [...document.querySelectorAll('h1,.lead')].filter(x => x.scrollWidth > x.clientWidth + 1).map(x => x.textContent); return (bad.length ? `はみ出し ${Math.max(...bad.map(x => x.getBoundingClientRect().bottom)).toFixed(0)}px ${bad[bad.length-1].textContent.slice(0,20)}` : '') + l.join() });
    if (over) console.log(p, over);
    await page.pdf({ path: to, width: '960px', height: '540px', printBackground: true, pageRanges: '1' }); await page.close();
  } }));
  await b.close();
  for (const k of names) { const to = path.join(out, BOOKS[k].file + '.pdf'); execFileSync('pdfunite', [...BOOKS[k].pages.map((_, i) => path.join(tmp, `${k}-${i}.pdf`)), to]); execFileSync('python3', ['-W', 'ignore', '-c', 'import sys,logging;logging.disable(50);from pypdf import PdfWriter;w=PdfWriter(clone_from=sys.argv[1]);w.compress_identical_objects(remove_identicals=True,remove_orphans=True);[p.compress_content_streams() for p in w.pages];w.add_metadata({"/Title":sys.argv[2],"/Author":"RIVIA&CO."});w.write(sys.argv[1])', to, BOOKS[k].title]); // 同じ文字の形を1つにまとめて軽くする（要 pypdf）
    console.log(k, BOOKS[k].pages.length, Math.round(fs.statSync(to).size / 1024) + 'KB'); }
  fs.rmSync(tmp, { recursive: true });
})();
