// 見本のバナー・画面に使う飾り。<i data-d="名前 値…"> を SVG に置き換える。手本の要素分解は docs/service-pages/banner-manual.md
(() => {
  const svg = (w, h, s) => `<svg viewBox="0 0 ${w} ${h}" width="100%" height="100%" preserveAspectRatio="none" style="display:block;overflow:visible">${s}</svg>`;
  const leaf = (x, y, r, k) => `<path d="M0 0C${5 * k} ${-5 * k} ${5 * k} ${-13 * k} 0 ${-19 * k}C${-5 * k} ${-13 * k} ${-5 * k} ${-5 * k} 0 0Z" transform="translate(${x} ${y}) rotate(${r})"/>`;
  const D = {
    laurel: (c = '#c79a3b') => { let s = ''; for (const m of [1, -1]) for (let i = 0; i < 9; i++) { const a = (100 + i * 17) * Math.PI / 180, x = 60 + m * 52 * Math.cos(a), y = 56 + 50 * Math.sin(a) * -1 + 0, t = m * (100 + i * 17 - 90); const yy = 56 + 50 * Math.sin((250 - i * 17) * Math.PI / 180) * -1, xx = 60 + m * 54 * Math.cos((250 - i * 17) * Math.PI / 180); s += leaf(xx, yy, m * (-20 + i * 15 - 40), .95) + leaf(xx, yy, m * (-20 + i * 15 + 35), .75); } return svg(120, 112, `<g fill="${c}">${s}</g>`); },
    burst: (n = 20, c = '#e60012', k = .88) => { let p = ''; for (let i = 0; i < n * 2; i++) { const r = i % 2 ? 50 * k : 50, a = i * Math.PI / n; p += `${50 + r * Math.cos(a)},${50 + r * Math.sin(a)} `; } return svg(100, 100, `<polygon points="${p}" fill="${c}"/>`); },
    brush: (c = '#ffe100', seed = 3, sc = 16) => svg(300, 80, `<filter id="b${seed}" x="-10%" y="-30%" width="120%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="3" seed="${seed}"/><feDisplacementMap in="SourceGraphic" scale="${sc * 2}" xChannelSelector="R" yChannelSelector="G"/></filter><g filter="url(#b${seed})" fill="${c}"><path d="M8 14 286 6l8 30-6 36L16 76 4 46Z"/><path d="M0 30h20v6H0zM284 20h22v5h-22zM280 50h26v6h-26z"/></g>`),
    spark: (c = '#fff') => svg(40, 40, `<path d="M20 0C21.500 14 26 18.500 40 20 26 21.500 21.500 26 20 40 18.500 26 14 21.500 0 20 14 18.500 18.500 14 20 0Z" fill="${c}"/>`),
    lines: (c = '#e5543e') => svg(40, 40, `<g stroke="${c}" stroke-width="4" stroke-linecap="round"><path d="M6 34 2 14M18 28 20 4M30 32 38 16"/></g>`),
    check: (c = '#1496e0') => svg(40, 40, `<path d="M4 20 15 32 37 6" fill="none" stroke="${c}" stroke-width="8"/>`),
    ribbon: (c = '#e9cf97', d = '#b8924a') => svg(300, 64, `<path d="M0 16h44v48H0l16-24ZM300 16h-44v48h44l-16-24Z" fill="${d}"/><path d="M30 52h14v12ZM270 52h-14v12Z" fill="#7d5d23"/><path d="M30 0h240v52H30Z" fill="${c}"/><path d="M36 5h228M36 47h228" stroke="#fff" stroke-opacity=".7"/>`),
    under: (c = '#e5322d') => svg(200, 14, `<path d="M3 9C60 2 130 2 197 6 140 6 70 8 30 13" fill="none" stroke="${c}" stroke-width="3.500" stroke-linecap="round"/>`),
    medal: (c = '#b3262b') => svg(120, 160, `<path d="M34 96 20 158l20-12 12 14 12-52ZM86 96l14 62-20-12-12 14-12-52Z" fill="${c}"/><circle cx="60" cy="58" r="56" fill="#a8741c"/><circle cx="60" cy="58" r="53" fill="#f4d98f"/><circle cx="60" cy="58" r="46" fill="${c}"/><circle cx="60" cy="58" r="42" fill="none" stroke="#f4d98f" stroke-width="1.500"/>`),
    wave: (c = '#fff') => svg(600, 60, `<path d="M0 30C100 0 200 0 300 24S500 60 600 20V60H0Z" fill="${c}"/>`),
  };
  document.querySelectorAll('[data-d]').forEach(x => { const [n, ...a] = x.dataset.d.split(' '); x.style.display = 'block'; x.innerHTML = D[n](...a.map(v => isNaN(v) ? v : +v)); });
  const on = document.getElementById(new URLSearchParams(location.search).get('p')) || document.querySelector('.s'); on.classList.add('on');
})();
