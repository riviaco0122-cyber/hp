// 縦の線で区切った列の文字の位置の点検（社長の指摘 2026-12-25：「無料・2〜4週間・不要」が列の中央にそろっていない）。
// 縦の線（border-left）で区切った同じ幅の列が横に並ぶ所で、文字のかたまりが列の中央から 3px を超えてずれていたら数える。
// 数字＋短い説明の並びだけを見る。文章が入る列（1つでも31文字以上）は左揃えでよいので数えない。記事やコースの題名のリンクの並び（目次）も、読む文字なので数えない。
// 使い方: node tools/check/column_center.js [--widths 390,1280] [--only media,service-kaitori]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const root = path.resolve(__dirname, '..', '..');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const widths = arg('--widths', '390,1280').split(',').map(Number);
const only = arg('--only', '').split(',').filter(Boolean).map(o => o.replace(/\.html$/, ''));
const T = { '.html': 'text/html', '.css': 'text/css', '.js': 'application/javascript' }; // 列の位置だけを見るので、画像・書体は読まない
const list = d => fs.readdirSync(path.join(root, d)).filter(f => f.endsWith('.html')).map(f => d + '/' + f);
const pages = list('pages').concat(list('pages/media')).filter(p => !only.length || only.some(o => p.endsWith('/' + o + '.html')));
const inspect = () => {
  const res = [], seen = new Set();
  for (const el of document.querySelectorAll('main :is(li, div, dl > *, a, article)')) {
    const pr = el.parentElement, s = getComputedStyle(el);
    if (seen.has(pr) || !el.previousElementSibling || s.borderLeftStyle === 'none' || parseFloat(s.borderLeftWidth) < 0.5 || s.borderRightStyle !== 'none') continue;
    seen.add(pr);
    const cols = [...pr.children].filter(c => c.offsetParent), box = cols.map(c => c.getBoundingClientRect());
    if (cols.length < 2 || box.some(b => Math.abs(b.top - box[0].top) > 3 || Math.abs(b.width - box[0].width) > 4)) continue;
    if (cols.some(c => c.textContent.replace(/\s/g, '').length > 30 || c.querySelector('a') || c.closest('a'))) continue;
    const sizes = c => new Set([c, ...c.querySelectorAll('*')].filter(x => [...x.childNodes].some(n => n.nodeType === 3 && n.data.trim())).map(x => getComputedStyle(x).fontSize)).size;
    if (cols.some(c => sizes(c) < 2)) continue; // 大きい数字・言葉＋小さい説明の並びだけ。文章だけの列は左揃えでよい
    cols.forEach((c, i) => {
      const rs = [], w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT); // 箱ではなく、文字そのものの幅を測る
      while (w.nextNode()) if (w.currentNode.data.trim()) { const g = document.createRange(); g.selectNodeContents(w.currentNode); rs.push(...[...g.getClientRects()].filter(q => q.width > 1)); }
      if (!rs.length) return;
      const off = Math.round(((Math.min(...rs.map(q => q.left)) - box[i].left) - (box[i].right - Math.max(...rs.map(q => q.right)))) / 2);
      if (Math.abs(off) > 3) res.push(`${pr.className.split(' ')[0] || pr.tagName.toLowerCase()} の${i + 1}列目「${c.textContent.trim().replace(/\s+/g, ' ').slice(0, 18)}」中央から${off}px`);
    });
  }
  return res;
};
(async () => {
  const b = await chromium.launch(), out = []; let next = 0, total = 0;
  await Promise.all([...Array(4)].map(async () => {
    const p = await b.newPage();
    await p.route('**/*', r => {
      const u = new URL(r.request().url()), f = path.join(root, decodeURIComponent(u.pathname)), type = T[path.extname(f)];
      return u.host === 'site.local' && type && fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: type }) : r.abort();
    });
    while (next < pages.length) {
      const pg = pages[next++];
      await p.goto('http://site.local/' + pg, { waitUntil: 'load' });
      for (const w of widths) {
        await p.setViewportSize({ width: w, height: 900 });
        const found = await p.evaluate(inspect);
        if (found.length) { out.push(`## ${pg}（${w}px）`, ...found.map(x => '- ' + x)); total += found.length; }
      }
    }
  }));
  await b.close();
  console.log(out.join('\n'));
  console.log(`線で区切った列の文字のずれ（幅 ${widths.join('・')}px、${pages.length}ページ）: ${total}件`);
})();
