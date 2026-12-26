// 写真の上の文字の読みやすさの点検（人の指摘 2026-12-06：アキヤドのスマホの表紙で、細かく明るい写真に白い文字が重なり「死ぬほど見にくい」）。
// 全ページを開き、写真（img）の上に直接のっている文字を探す。文字だけを消した画面を撮り、文字の箱の中の写真の明るさを測る。
// 箱の中で明るい側から 5%・暗い側から 5% の明るさのうち、文字の色と差の小さいほうとのコントラスト比を出す。
// 決まり（design-guide 3章）：大きい文字（24px 以上、または 19px 以上の太字）は 3.0 以上、それ以外は 4.5 以上。届かない所を数える（0件にする）。
// 表紙の写真が何枚もあるとき（ホームの四季）は、1枚ずつ表示して全部を測る。
// 使い方: node tools/check/photo_text_contrast.js [--widths 390,1280] [--only ページ名の一部,...]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const root = path.resolve(__dirname, '..', '..');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const widths = arg('--widths', '390,1280').split(',').map(Number);
const only = (arg('--only', '') || '').split(',').filter(Boolean);
const T = { '.html': 'text/html', '.css': 'text/css', '.js': 'application/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.avif': 'image/avif' };
const list = d => fs.readdirSync(path.join(root, d)).filter(f => f.endsWith('.html')).map(f => d + '/' + f);
let pages = list('pages').concat(list('pages/media'));
if (only.length) pages = pages.filter(p => only.some(o => p.includes(o)));
if (!pages.length) { console.error('点検するページがありません（--only の名前を確かめる）'); process.exit(2); }
// 記事は同じ作りなので1本だけ見る（表紙は記事ごとに写真が違わない作り）
const isArticle = p => /^pages\/media\/(?!guide-|category-|learn|plans|service-|search|contact|thanks|about|minpaku-check)/.test(p);
let firstArticle = true;
pages = pages.filter(p => !isArticle(p) || (firstArticle && !(firstArticle = false)));

(async () => {
  const b = await chromium.launch(); let total = 0; const out = [];
  const calc = await b.newPage();
  // 画像（PNG）の、指定した箱の中の明るさを測る（明るい側から 5% と、暗い側から 5%）
  const measure = (png, boxes) => calc.evaluate(async ({ src, boxes }) => {
    const img = new Image(); img.src = src; await img.decode();
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
    const g = c.getContext('2d'); g.drawImage(img, 0, 0);
    const lin = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return boxes.map(bx => {
      const d = g.getImageData(bx.x, bx.y, Math.max(1, bx.w), Math.max(1, bx.h)).data, L = [];
      for (let i = 0; i < d.length; i += 4) L.push(0.2126 * lin(d[i]) + 0.7152 * lin(d[i + 1]) + 0.0722 * lin(d[i + 2]));
      L.sort((a, b) => a - b);
      return { hi: L[Math.floor(L.length * 0.95)] || 0, lo: L[Math.floor(L.length * 0.05)] || 0 };
    });
  }, { src: 'data:image/png;base64,' + png.toString('base64'), boxes });

  for (const w of widths) {
    const p = await b.newPage({ viewport: { width: w, height: w < 900 ? 844 : 900 } });
    await p.route('http://site.local/**', r => {
      const f = path.join(root, decodeURIComponent(new URL(r.request().url()).pathname));
      if (fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({ body: fs.readFileSync(f), contentType: T[path.extname(f)] || 'application/octet-stream' });
      return r.fulfill({ status: 404, body: '' });
    });
    for (const pg of pages) {
      await p.goto('http://site.local/' + pg, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
      await p.addStyleTag({ content: '*, *::before, *::after { transition: none !important; animation: none !important; } .reveal { opacity: 1 !important; transform: none !important; }' });
      // 遅れて読む写真（data-src）も読ませる
      await p.evaluate(async () => {
        document.querySelectorAll('img[data-src]').forEach(i => { i.src = i.dataset.src; });
        document.querySelectorAll('source[data-srcset]').forEach(s => { s.srcset = s.dataset.srcset; });
        document.querySelectorAll('img[loading="lazy"]').forEach(i => { i.loading = 'eager'; });
        await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
      });
      const slides = await p.evaluate(() => document.querySelectorAll('.hero__bg').length);
      for (let s = 0; s < Math.max(1, slides); s++) {
        if (slides > 1) await p.evaluate(s => document.querySelectorAll('.hero__bg').forEach((im, j) => { im.style.opacity = j === s ? 1 : 0; im.style.transform = 'none'; }), s);
        // 写真の上に直接のっている文字の要素を探す
        const items = await p.evaluate(() => {
          const res = []; document.querySelectorAll('[data-ptc]').forEach(e => e.removeAttribute('data-ptc'));
          const opaque = el => { const c = getComputedStyle(el).backgroundColor; const m = c.match(/[\d.]+/g); return m && (m.length < 4 || +m[3] > 0.6); };
          const els = [...document.querySelectorAll('body *')].filter(el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
          for (const el of els) {
            const s = getComputedStyle(el); if (s.visibility === 'hidden' || +s.opacity === 0 || el.closest('[aria-hidden="true"], [hidden], .visually-hidden, .sr-only')) continue;
            const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
            const x = r.left + r.width / 2, y = r.top + r.height / 2 + scrollY;
            window.scrollTo(0, Math.max(0, y - innerHeight / 2));
            const rr = el.getBoundingClientRect(), cx = rr.left + rr.width / 2, cy = rr.top + rr.height / 2;
            if (cy < 0 || cy > innerHeight) continue;
            const stack = document.elementsFromPoint(cx, cy); let onPhoto = false, photo = null;
            for (const z of stack) {
              if (z === el || el.contains(z)) continue;
              if (z.tagName === 'IMG' && getComputedStyle(z).opacity > 0.5) { onPhoto = true; photo = z; break; }
              if (opaque(z)) break;
            }
            if (!onPhoto) continue;
            // ボタンなど、文字のすぐ下に色のある箱があるものは除く（ボタンの色で読める）
            let anc = el, boxed = false; while (anc && anc !== document.body) { if (opaque(anc)) { boxed = true; break; } if (getComputedStyle(anc).backdropFilter !== 'none') { boxed = true; break; } anc = anc.parentElement; if (anc && anc.contains(photo)) break; }
            if (boxed) continue;
            const m = s.color.match(/[\d.]+/g).map(Number); const fw = +s.fontWeight || 400, fz = parseFloat(s.fontSize);
            el.dataset.ptc = res.length;
            res.push({ id: res.length, sel: el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : ''), text: el.textContent.trim().slice(0, 18), y, rgb: m.slice(0, 3), large: fz >= 24 || (fz >= 19 && fw >= 700) });
          }
          return res;
        });
        for (const it of items) {
          await p.evaluate(y => window.scrollTo(0, Math.max(0, y - innerHeight / 2)), it.y);
          // 文字だけを消して撮る
          const css = await p.addStyleTag({ content: 'body * { color: transparent !important; -webkit-text-stroke-color: transparent !important; text-shadow: none !important; }' });
          const box = await p.evaluate(id => { const el = document.querySelector(`[data-ptc="${id}"]`); const r = el.getBoundingClientRect(); return { x: Math.max(0, Math.round(r.left)), y: Math.max(0, Math.round(r.top)), w: Math.round(Math.min(r.width, innerWidth - r.left)), h: Math.round(Math.min(r.height, innerHeight - r.top)) }; }, it.id);
          const png = await p.screenshot();
          await css.evaluate(n => n.remove());
          const [m] = await measure(png, [box]);
          const lin = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
          const Lt = 0.2126 * lin(it.rgb[0]) + 0.7152 * lin(it.rgb[1]) + 0.0722 * lin(it.rgb[2]);
          const cr = L => (Math.max(Lt, L) + 0.05) / (Math.min(Lt, L) + 0.05);
          const ratio = Math.min(cr(m.hi), cr(m.lo)); // 写真の明るい所・暗い所のうち、文字が読みにくい側で測る
          const need = it.large ? 3 : 4.5;
          if (ratio < need) { total++; out.push(`${pg} [${w}${slides > 1 ? ' 写真' + (s + 1) : ''}] ${it.sel}「${it.text}」 コントラスト ${ratio.toFixed(2)}（必要 ${need}）`); }
        }
      }
    }
    await p.close();
  }
  await b.close();
  out.forEach(l => console.log(l));
  console.log(`写真の上の文字のコントラスト（幅 ${widths.join('・')}px）: ${total}件`);
  process.exit(0);
})();
