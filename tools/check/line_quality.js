// 改行の質の点検：全ページをスマホ幅で開き、次を数える（人の方針 2026-11-13。docs/design-guide.md 3章）
//   はみ出し       … 文字が、その文字が並ぶ枠（段落・項目・見出し）の右端より外に出ている
//   開きかっこ     … 「「」『（ などが行末に残っている
//   （短い最後の行が続けて起きていないかは、tools/check/short_lines.js が数える。js/main.js と同じ決め方にするため、ここでは数えない）
// 改行は全部ブラウザに任せて右まで詰める方針なので、語の途中の改行は数えない。
// 使い方: node tools/check/line_quality.js [--widths 360,375,390,414] [--only ページ名の一部,...] [--out ファイル]
// 終了コード: どれか1件でもあれば 1
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const scrollThrough = require('./scroll_through');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const WIDTHS = arg('--widths', '360,375,390,414').split(',').map(Number);
const ONLY = (arg('--only', '') || '').split(',').filter(Boolean), OUT = arg('--out', '');
const ROOT = path.resolve(__dirname, '..', '..');
const files = [
  ...fs.readdirSync(path.join(ROOT, 'pages')).filter(f => f.endsWith('.html')).map(f => 'pages/' + f),
  ...fs.readdirSync(path.join(ROOT, 'pages/media')).filter(f => f.endsWith('.html')).map(f => 'pages/media/' + f),
].filter(f => !ONLY.length || ONLY.some(o => f.includes(o)));

function inspect() {
  const blockOf = el => { while (el.parentElement && getComputedStyle(el).display === 'inline') el = el.parentElement; return el; };
  // はみ出しは、段落・項目・表のマスなど「幅が決まっている箱」と比べる（inline-block の n-w などは文字に合わせて広がるので比べても分からない。
  // 表のマスで、改行しない数字のまとまりが隣のマスに重なっていたのを見逃していた。人の指摘 2026-11-15）
  const boxOf = el => { while (el.parentElement && /^(inline|inline-block|contents)$/.test(getComputedStyle(el).display)) el = el.parentElement; return el; };
  const hidden = el => !!el.closest('.visually-hidden, [aria-hidden="true"], svg, script, style, noscript'); // 飾り・読み上げ用の文字は対象外
  const out = { over: [], open: [], orphan: [] };
  const tw = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT);
  const items = []; let t;
  const rng = document.createRange();
  while ((t = tw.nextNode())) {
    const pe = t.parentElement; if (!pe || hidden(pe)) continue;
    const blk = blockOf(pe);
    const bcs = getComputedStyle(blk);
    if (blk.clientWidth <= 2 || bcs.writingMode.startsWith('vertical') || bcs.textOverflow === 'ellipsis') continue; // 見えない（1px に切り抜いた）文字・縦書き・省略表示
    for (let i = 0; i < t.data.length; i++) {
      const c = t.data[i]; if (/\s/.test(c)) continue;
      rng.setStart(t, i); rng.setEnd(t, i + 1);
      const r = rng.getClientRects()[0]; if (!r || !r.width) continue;
      items.push({ c, r, blk, box: boxOf(pe) });
    }
  }
  const desc = el => el.tagName.toLowerCase() + (el.classList.length ? '.' + [...el.classList].join('.') : '');
  const ctx = k => items.slice(Math.max(0, k - 8), k + 8).map(x => x.c).join('') + '\t' + desc(items[k].blk);
  const seenOver = new Set(), lines = new Map(); // 枠 → [行ごとの文字数]
  items.forEach((it, k) => {
    // はみ出し：枠（の内側）の右端より外
    const bs = getComputedStyle(it.box), br = it.box.getBoundingClientRect();
    const right = br.left + it.box.clientWidth + parseFloat(bs.borderLeftWidth) - parseFloat(bs.paddingRight);
    if (it.box.clientWidth > 2 && it.r.right > right + 2 && !seenOver.has(it.box)) { seenOver.add(it.box); out.over.push(ctx(k)); }
    const ls = lines.get(it.blk) || []; lines.set(it.blk, ls);
    const pv = items[k - 1];
    if (!pv || pv.blk !== it.blk || it.r.top >= pv.r.bottom - 2) ls.push(0);
    ls[ls.length - 1]++;
    const nx = items[k + 1];
    if (nx && nx.blk === it.blk && nx.r.top >= it.r.bottom - 2 && /[「『（(【〈《［]/.test(it.c)) out.open.push(ctx(k));
  });
  // 改行しないマス・まとまり（white-space: nowrap）は、iPhone の Safari では <wbr> でも折れず1行のままになる。
  // 1行の幅が枠より広いものを数える（Chromium は <wbr> で折るので、文字の位置だけでは見つからない。人の指摘 2026-11-15）
  document.querySelectorAll('main td, main th').forEach(el => {
    if (getComputedStyle(el).whiteSpace !== 'nowrap' || el.offsetParent === null) return;
    const probe = document.createElement('span');
    probe.style.cssText = 'position:absolute;visibility:hidden;white-space:nowrap;';
    probe.textContent = el.textContent;
    el.appendChild(probe);
    const w = probe.getBoundingClientRect().width;
    probe.remove();
    const cs = getComputedStyle(el), inner = el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    if (w > inner + 2) out.over.push(el.textContent.trim().slice(0, 20) + '\t' + desc(el) + '（1行の幅 ' + Math.round(w) + 'px ＞ マス ' + Math.round(inner) + 'px）');
  });
  // 見出しの最後の行に1〜2文字だけ落ちているもの（「…プラン／例」。design-guide 1章）
  document.querySelectorAll('main h1, main h2, main h3').forEach(el => {
    if (el.offsetParent === null) return;
    // 文字のかたまりごとに行の位置と文字の大きさを取る（見出しの中に小さい添え書きがあっても、その行の文字の大きさで測る）
    const rects = []; const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      if (!n.textContent.trim()) continue;
      const rg = document.createRange(); rg.selectNodeContents(n); const fs = parseFloat(getComputedStyle(n.parentElement).fontSize);
      [...rg.getClientRects()].filter(q => q.width > 1).forEach(q => rects.push({ top: q.top, width: q.width, fs }));
    }
    // 行にまとめる（同じ行でも、文字のかたまりごとに上端が少しずれるので、文字の大きさの半分以内は同じ行とみなす）
    rects.sort((x, y) => x.top - y.top);
    const lines = [];
    rects.forEach(q => { const ln = lines[lines.length - 1]; if (ln && q.top - ln[0].top < Math.min(ln[0].fs, q.fs) * 0.5) ln.push(q); else lines.push([q]); });
    if (lines.length < 2) return;
    const chars = [...el.textContent.replace(/\s/g, '')].length;
    // 最後の行の幅が2文字ぶん以下なら、1〜2文字だけ落ちている（Safari と Chrome で1文字ずれるため2文字まで見る）
    const lastRects = lines[lines.length - 1];
    const lastW = lastRects.reduce((s, q) => s + q.width, 0);
    const em = Math.max(...lastRects.map(q => q.fs));
    if (chars > 2 && lastW < em * 2.4) out.orphan.push(el.textContent.trim().slice(0, 30) + '\t' + desc(el));
  });
  return out;
}

(async () => {
  const browser = await chromium.launch();
  const rows = [], sum = { over: 0, open: 0, orphan: 0 };
  for (const w of WIDTHS) {
    const page = await browser.newPage({ viewport: { width: w, height: 800 } });
    for (const f of files) {
      await page.goto('file://' + path.join(ROOT, f));
      await page.addStyleTag({ content: '.reveal{opacity:1!important;transform:none!important}' });
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(300);
      await scrollThrough(page);
      const r = await page.evaluate(inspect);
      for (const k of Object.keys(sum)) { sum[k] += r[k].length; r[k].forEach(x => rows.push(`${w}\t${k}\t${f.replace('pages/', '')}\t${x}`)); }
    }
    await page.close();
  }
  await browser.close();
  const head = `改行の質（幅 ${WIDTHS.join('・')}px）: はみ出し ${sum.over}件 ／ 開きかっこが行末 ${sum.open}件 ／ 見出しの最後の行が1〜2文字 ${sum.orphan}件`;
  const text = [head, ...rows].join('\n') + '\n';
  if (OUT) { fs.writeFileSync(OUT, text); console.log(head); } else process.stdout.write(text);
  process.exit(sum.over || sum.open ? 1 : 0); // 見出しの1〜2文字は、全体の見直しが済むまで報告だけ（2026-11-15 時点 119件）
})();
