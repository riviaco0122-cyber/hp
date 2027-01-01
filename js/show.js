// 制作例の帯：左右に自動で流れ続ける。矢印・指・マウスで動かせ、触れている間は止まる。動きを減らす設定の端末では止めたままにする
document.querySelectorAll('[data-show]').forEach(box => {
  const rail = box.querySelector('ul'), n = rail.children.length, still = matchMedia('(prefers-reduced-motion: reduce)');
  for (let k = 0; k < 2; k++) [...rail.children].slice(0, n).forEach(li => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); rail.append(c); });
  const span = () => rail.children[n].offsetLeft - rail.children[0].offsetLeft; // 1周の長さ
  let x = 0, seen = false, hold = 0, last = 0, self = false;
  const set = v => { const w = span(); x = ((v % w) + w) % w; self = true; rail.scrollLeft = x; };
  const tick = t => {
    const dt = Math.min(t - last, 50); last = t;
    if (seen && t > hold && !still.matches) set(x + dt * 0.045);
    if (seen) requestAnimationFrame(tick);
  };
  const pause = (ms = 2500) => { hold = performance.now() + ms; };
  rail.addEventListener('scroll', () => { if (self) { self = false; return; } x = rail.scrollLeft; if (x >= span() * 2 - 1) { x -= span(); self = true; rail.scrollLeft = x; } }, { passive: true });
  ['pointerdown', 'touchstart', 'touchmove', 'wheel'].forEach(k => rail.addEventListener(k, () => pause(), { passive: true }));
  box.addEventListener('mouseenter', () => { hold = Infinity; });
  box.addEventListener('mouseleave', () => pause(300));
  box.addEventListener('focusin', () => { hold = Infinity; });
  box.addEventListener('focusout', () => pause(300));
  box.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    const step = rail.children[1].offsetLeft - rail.children[0].offsetLeft, d = Number(b.dataset.d);
    if (d < 0 && rail.scrollLeft < step) { self = true; rail.scrollLeft += span(); }
    hold = performance.now() + 4000; rail.scrollBy({ left: d * step, behavior: still.matches ? 'auto' : 'smooth' });
  }));
  new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) { last = performance.now(); requestAnimationFrame(tick); } }).observe(box);
});
