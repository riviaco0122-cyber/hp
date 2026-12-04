// 点検の前に、ページを上から下まで実際にスクロールする。
// js/main.js の改行の組み直しは、画面に近づいた所から順に行う（重い処理を一度にしないため。2026-12-04）。
// 人が読むときと同じく下まで送ってから測らないと、まだ組んでいない所を「崩れ」と数えてしまう。
module.exports = async function scrollThrough(page) {
  await page.evaluate(async () => {
    const step = Math.max(400, Math.floor(window.innerHeight * 0.8));
    for (let y = 0; y < document.documentElement.scrollHeight; y += step) {
      window.scrollTo(0, y);
      await new Promise(r => requestAnimationFrame(() => setTimeout(r, 60)));
    }
    await new Promise(r => setTimeout(r, 300)); // 最後に近づいた所の組み直しを待つ
    window.scrollTo(0, 0);
    await new Promise(r => setTimeout(r, 100));
  });
};
