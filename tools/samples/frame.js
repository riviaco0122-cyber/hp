// 書類の枠を仕上げる：books.js の順番からページ番号を、根拠の一文を題の下に入れる
(() => {
  const n = new URLSearchParams(location.search).get('p') || '', src = location.pathname.split('/').pop().replace('.html', ''), base = n.replace(/-sp$/, '');
  for (const b of Object.values(BOOKS)) b.pages.forEach(([h, p, lead], i) => {
    if (h !== src || p !== base) return;
    const no = document.querySelector('.src>:last-child'), h1 = document.querySelector('.doc>h1,body>h1');
    if (no) no.textContent = no.textContent.replace(/　.*/, '') + '　' + (i + 1);
    if (n === base && h1 && lead) h1.insertAdjacentHTML('afterend', `<p class="lead">${lead}</p>`);
  });
})();
