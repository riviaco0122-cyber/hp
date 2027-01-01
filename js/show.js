// 制作例の帯：左へ流れ続ける。マウスを載せても、指で触れても止まらない（人の指示 2027-01-02「常に動かして」）。
// 矢印と、指・マウスで引いた分は、流れる動きに足す。位置は transform で動かす（scrollLeft は端数が丸められ、動きがつかえて見えるため）。動きを減らす設定の端末では、自動では流さない
document.querySelectorAll('[data-show]').forEach(box => {
  const rail = box.querySelector('ul'), n = rail.children.length, still = matchMedia('(prefers-reduced-motion: reduce)');
  for (let k = 0; k < 2; k++) [...rail.children].slice(0, n).forEach(li => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); rail.append(c); });
  rail.querySelectorAll('img').forEach(i => { i.loading = 'eager'; i.draggable = false; }); // 流れてきたときに、絵が遅れて出ないように
  box.classList.add('is-moving');
  let span = 0, x = 0, push = 0, last = 0, seen = false, grab = null;
  const size = () => { span = rail.children[n].offsetLeft - rail.children[0].offsetLeft; };
  const draw = d => { if (!span) return; x = (((x + d) % span) + span) % span; rail.style.transform = `translate3d(${-x}px,0,0)`; };
  const tick = t => {
    const dt = Math.min(t - last, 50), go = push * Math.min(1, dt / 140); last = t; push -= go;
    draw((still.matches ? 0 : dt * 0.045) + go);
    if (seen) requestAnimationFrame(tick);
  };
  rail.addEventListener('pointerdown', ev => { grab = ev.clientX; });
  addEventListener('pointermove', ev => { if (grab !== null) { draw(grab - ev.clientX); grab = ev.clientX; } }, { passive: true });
  ['pointerup', 'pointercancel'].forEach(k => addEventListener(k, () => { grab = null; }));
  box.querySelectorAll('button').forEach(b => b.addEventListener('click', () => { push += Number(b.dataset.d) * (rail.children[1].offsetLeft - rail.children[0].offsetLeft); }));
  new ResizeObserver(size).observe(rail);
  new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) { last = performance.now(); requestAnimationFrame(tick); } }).observe(box);
});
