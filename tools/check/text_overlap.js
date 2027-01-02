#!/usr/bin/env node
/* 文字どうしの重なりの点検（人の指摘 2027-01-02：iPhone で、表の言葉が隣の数字に重なった）。
 * 端末で字の幅が違うので、字間を 0.03em 広げた状態でも測る。別々の要素の文字が 2px を超えて重なったら出す。
 * 使い方：NODE_PATH=$(npm root -g) node tools/check/text_overlap.js [--only 名前,名前] [--widths 360,390,1280] */
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const root = path.resolve(__dirname, '../../pages'), only = arg('--only', '').split(',').filter(Boolean);
const widths = arg('--widths', '360,390,1280').split(',').map(Number);
const files = ['', 'media/'].flatMap(d => fs.readdirSync(path.join(root, d)).filter(f => f.endsWith('.html')).map(f => d + f)).filter(f => !only.length || only.some(o => f.startsWith(o)));
const measure = () => {
  const skip = '[aria-hidden="true"], .header, .fixed-cta, .mtop, script, style, noscript, select, svg', rows = [];
  const w = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT), r = document.createRange();
  for (let n; (n = w.nextNode());) {
    const p = n.parentElement, t = n.data.trim();
    if (!t || p.closest(skip) || p.closest('.visually-hidden')) continue;
    if (!p.checkVisibility({ opacityProperty: false, visibilityProperty: true })) continue;
    const fs = parseFloat(getComputedStyle(p).fontSize); r.selectNodeContents(n);
    for (const b of r.getClientRects()) { const m = Math.max(0, (b.height - fs) / 2); if (b.width > 3) rows.push({ p, t, l: b.left, r: b.right, y: b.top + scrollY + m, e: b.bottom + scrollY - m }); }
  }
  rows.sort((a, b) => a.y - b.y); const out = new Set();
  for (let i = 0; i < rows.length; i++) for (let j = i + 1; j < rows.length && rows[j].y < rows[i].e; j++) {
    const a = rows[i], b = rows[j];
    if (a.p === b.p || Math.min(a.r, b.r) - Math.max(a.l, b.l) <= 2 || Math.min(a.e, b.e) - b.y <= 2) continue;
    /* 横に流す帯・重ねて見せるカルーセルの、画面の外の分は数えない */
    if (a.l >= innerWidth || b.l >= innerWidth || a.r <= 0 || b.r <= 0) continue;
    out.add(`「${a.t.slice(0, 18)}」×「${b.t.slice(0, 18)}」 ${a.p.closest('section,article')?.className || ''}`);
  }
  return [...out];
};
(async () => {
  const browser = await chromium.launch(); let total = 0; const jobs = files.flatMap(f => widths.map(w => [f, w]));
  const run = async () => {
    const page = await browser.newPage(); await page.route(/googletag|clarity|\.(?:avif|webp|jpe?g|png|mp4)(?:\?|$)/, r => r.abort());
    for (let j; (j = jobs.shift());) {
      await page.setViewportSize({ width: j[1], height: 900 }); await page.goto('file://' + path.join(root, j[0]), { waitUntil: 'load' });
      await page.addStyleTag({ content: '*{animation:none!important;transition:none!important}.reveal{opacity:1!important;transform:none!important}' }); await page.evaluate(() => document.fonts.ready);
      const hit = new Set(await page.evaluate(measure));
      await page.addStyleTag({ content: 'main *{letter-spacing:.07em!important}' }); for (const x of await page.evaluate(measure)) hit.add(x);
      if (hit.size) { total += hit.size; console.log(`${j[0]} [${j[1]}]\n  ` + [...hit].slice(0, 8).join('\n  ')); }
    }
  };
  await Promise.all(Array.from({ length: 5 }, run)); await browser.close(); console.log(`文字の重なり: ${total}件（${files.length}ページ × 幅 ${widths.join('・')}px）`);
})();
