// 最後の行が短い（「ます。」だけなど）文を探す（<br> で区切った部分ごと）。スマホの主な幅で各ページを開き、段落・リスト・見出し・ラベルの最後の行の文字数を数える。
// 人の方針 2026-11-13: 最後の行が2〜3文字になるのは許す。続けて起きる（すぐ前の段落・項目も最後の行が3文字以下）ものだけを数える。
// --all を付けると、続けて起きていないものも含めて全部出す。
// 使い方: node tools/check/short_lines.js [--all] [--max 3] [--widths 375,390] [--only ページ名の一部,...] [--out ファイル]
const { chromium } = require(process.env.PLAYWRIGHT_PATH || '/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path');
const scrollThrough = require('./scroll_through');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const ALL = process.argv.includes('--all'), MAX = +arg('--max', 3), WIDTHS = arg('--widths', '375,390').split(',').map(Number);
const ONLY = (arg('--only', '') || '').split(',').filter(Boolean), OUT = arg('--out', '');
const root = path.resolve(__dirname, '../../pages');
let files = fs.readdirSync(root).filter(f => f.endsWith('.html')).map(f => f);
files = files.concat(fs.readdirSync(path.join(root, 'media')).filter(f => f.endsWith('.html')).map(f => 'media/' + f));
if (ONLY.length) files = files.filter(f => ONLY.some(o => f.includes(o)));
(async () => {
  const b = await chromium.launch(); const rows = [];
  for (const w of WIDTHS) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    for (const f of files) {
      await p.goto('file://' + path.join(root, f) + '?preview=1');
      await p.addStyleTag({ content: '.reveal{opacity:1!important;transform:none!important}' });
      await p.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 5000))])); // Webフォントで組んだ改行で数える
      await p.waitForTimeout(300); // js/main.js の改行の調整を待つ
      await scrollThrough(p);
      const found = await p.evaluate(([MAX, ALL]) => {
        const out = [];
        const blocks = document.querySelectorAll('main p, main li, main dd, main dt, main h1, main h2, main h3, main h4, main figcaption, main blockquote, main [class*="__lead"], main [class*="__text"], main [class*="__desc"], main [class*="__sub"]');
        for (const el of blocks) {
          if (el.closest('nav, header, footer, .toc, [hidden]')) continue;
          const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
          if (el.querySelector('p, li, dd, div, ul, ol, table')) continue; // 中に段落を含む入れ物は除く
          if (/flex|grid/.test(cs.display) || cs.writingMode.indexOf('vertical') === 0) continue; // 横並びの部品（数字カードなど）は除く
          const text = el.innerText.trim(); if (text.length < 8 || !/[ぁ-んァ-ン一-龯]/.test(text)) continue;
          if (/^H[1-6]$/.test(el.tagName)) continue; // 見出しは数えない（js/main.js と同じ）
          // <br>（手で入れた改行・文ごとの改行 br.sb）で区切った部分ごとに、最後の行の文字数を見る
          const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT); const r = document.createRange();
          const segs = [[]]; let n;
          while ((n = walker.nextNode())) {
            if (n.nodeType === 1) { if (n.tagName === 'BR' && getComputedStyle(n).display !== 'none' && segs[segs.length - 1].length) segs.push([]); continue; } // 隠している改行（文をつなげたときの br.sb）は数えない
            const pe = n.parentElement; if (!pe || pe.offsetParent === null) continue;
            const lines = segs[segs.length - 1];
            for (let i = 0; i < n.length; i++) {
              const c = n.data[i]; if (/\s/.test(c)) continue;
              r.setStart(n, i); r.setEnd(n, i + 1); const rc = r.getClientRects()[0]; if (!rc || !rc.width) continue;
              const last = lines[lines.length - 1];
              if (!last || rc.top > last.top + rc.height * 0.6) lines.push({ top: rc.top, s: c }); else last.s += c;
            }
          }
          // すぐ前に並ぶ文のまとまり（前の兄弟。項目の中の先頭の文なら前の項目）の最後の行が3文字以下か（js/main.js の prevEndsShort と同じ決め方）
          const prevShort = (() => {
            let ps = el.previousElementSibling; const li = el.parentElement && el.parentElement.closest('li');
            if (!ps && li) ps = li.previousElementSibling;
            if (!ps || ps.offsetParent === null || /^(H[1-6]|SUMMARY|DETAILS|TABLE|FIGURE|IMG|HR|SVG)$/i.test(ps.tagName) || ps.querySelector('table, figure, img, svg, details')) return false;
            const rr = document.createRange(), ls = []; const tw = document.createTreeWalker(ps, NodeFilter.SHOW_TEXT); let t;
            while ((t = tw.nextNode())) { if (!t.parentElement || t.parentElement.offsetParent === null) continue;
              for (let i = 0; i < t.length; i++) { if (/\s/.test(t.data[i])) continue; rr.setStart(t, i); rr.setEnd(t, i + 1); const q = rr.getClientRects()[0]; if (!q || !q.width) continue;
                const l = ls[ls.length - 1]; if (!l || q.top > l.top + q.height * 0.6) ls.push({ top: q.top, n: 1 }); else l.n++; } }
            return ls.length > 1 && ls[ls.length - 1].n <= MAX;
          })();
          const near = !/^T[DH]$/.test(el.tagName); // 表のマスは数えない（js/main.js と同じ）
          for (const lines of segs) {
            if (lines.length < 2) continue; // 1行に収まった部分（<br> の後ろが元から短いものを含む）は数えない
            const tail = lines[lines.length - 1].s;
            if (tail.length > MAX) continue;
            if (ALL || (near && prevShort)) out.push({ tail, prev: lines[lines.length - 2].s.slice(-14), text: text.replace(/\s+/g, ' ').slice(0, 70), cls: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : '') });
          }
        }
        // 手順の図の説明（.fig-step__sub）は1行に収める（人の指摘 2026-11-13。docs/design-guide.md 3章）
        for (const el of document.querySelectorAll('main .fig-step__sub')) {
          const lh = parseFloat(getComputedStyle(el).lineHeight), n = Math.round(el.getBoundingClientRect().height / lh);
          if (n > 1) out.push({ tail: `${n}行`, prev: '', text: el.textContent.trim(), cls: 'fig-step__sub（1行に収める）' });
        }
        return out;
      }, [MAX, ALL]);
      for (const x of found) rows.push({ w, f, ...x });
    }
    await p.close();
  }
  await b.close();
  const lines = rows.map(r => `${r.w}\t${r.f}\t${r.cls}\t…${r.prev}／${r.tail}\t${r.text}`);
  const head = `最後の行が${MAX}文字以下${ALL ? '' : '（続けて起きたもの）'}: ${rows.length}件（幅 ${WIDTHS.join('・')}px）`;
  if (OUT) fs.writeFileSync(OUT, head + '\n' + lines.join('\n') + '\n');
  console.log(head);
})();
