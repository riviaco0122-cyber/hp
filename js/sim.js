// 求人広告の費用の目安（service-recruit-ads の #sim）。計算は tools/build_parts/web_lp.py の lp_sim と同じ
document.querySelectorAll('form[data-sim]').forEach((form) => {
  const { job, n } = form.elements, bars = form.parentElement.querySelectorAll('.lp-bars li');
  const put = (k, v) => { form.querySelector(`[data-o="${k}"]`).textContent = v; };
  const update = () => {
    const ad = Number(job.value) * Number(n.value), fee = Math.max(3, ad * 0.2); // 手数料は広告費の20%、最低 月3万円
    form.querySelector('[data-v="n"]').textContent = n.value;
    n.style.setProperty('--p', `${((n.value - n.min) / (n.max - n.min)) * 100}%`);
    bars.forEach((li, i) => li.classList.toggle('is-on', i === job.selectedIndex));
    put('ad', Math.round(ad * 10) / 10); put('fee', Math.round(fee * 10) / 10); put('sum', Math.round(ad + fee));
  };
  form.addEventListener('input', update);
  form.addEventListener('submit', (ev) => ev.preventDefault());
  update();
});
