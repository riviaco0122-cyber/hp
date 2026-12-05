/**
 * アキヤド：民泊できる？1分診断（media/minpaku-check.html だけで読む）
 * 仕様は docs/tools/minpaku-check.md。判定の計算は judge() にまとめ、表示は render() が行う。
 * 計測（GA4）: tool_start（1問目に答えた）・tool_step（step 番号）・tool_complete（score_band・route）・tool_tab（くわしい数字のタブ）・tool_share（結果のURLをコピー）。gtag があるときだけ送る。
 * 結果のグラフは SVG を JS で描く（外部のライブラリは使わない）。共有の URL は #r=答え.答え.…（開くと同じ結果を出す）。
 */
(function () {
  'use strict';
  var root = document.getElementById('mchk');
  var dataEl = document.getElementById('mchk-data');
  if (!root || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var panel = document.getElementById('mchk-panel');
  var result = document.getElementById('mchk-result');
  var steps = root.querySelectorAll('.mchk__step');
  var back = root.querySelector('.mchk__back');
  var next = root.querySelector('.mchk__next');
  var count = root.querySelector('.mchk__count b');
  var bar = root.querySelector('.mchk__progress');
  var N = steps.length, cur = 1, started = false, pointer = false;

  var send = function (name, params) {
    if (typeof window.gtag !== 'function') return;
    params = params || {};
    params.tool_name = 'minpaku-check';
    window.gtag('event', name, params);
  };
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  // ------------------------------------------------------------ 判定（仕様 3章。数字は仕様の表のものだけ）
  function judge(a) {
    var condo = a.type === 'condo', z = a.zone;
    var ryokan, minpaku;
    // 用途地域（わかれば）で、旅館業と民泊新法のそれぞれが使えるかを決める。わからなければ両方を保留にし、両方の結果を出す
    var C = function (n) { return { s: 'consult', t: '個別の相談が必要', n: n }; };
    var big = a.area === 'gt200' ? '約200㎡より広い家は、建物の用途を変える手続き（確認申請）が要ります。' : '';
    if (condo) ryokan = { s: 'hard', t: '難しい', n: 'マンション・アパートの1室は、旅館業の許可は現実的に難しいです。' };
    else if (z === 'unknown') ryokan = { s: 'hold', t: '用途地域で決まります', n: '旅館業ができる用途地域なら、この結果になります。' + big };
    else if (z === 'both') ryokan = { s: 'ok', t: 'できそう', n: '第一種住居地域は、床面積3,000㎡以下の建物です。' + big };
    else if (z === 'chosei') ryokan = C('建物の用途を変えるのに許可が要り、難しいことが多いです。');
    else ryokan = { s: 'hard', t: '難しい', n: 'この用途地域では、旅館業の許可はとれません。' };

    if (z === 'unknown') minpaku = { s: 'hold', t: '用途地域で決まります', n: '工業専用地域でなければ、多くの地域で届け出られます。' };
    else if (z === 'indx') minpaku = { s: 'hard', t: '難しい', n: '工業専用地域は住宅が建てられないため、届け出られません。' };
    else if (z === 'chosei') minpaku = C('市町村の判断によります。保健所・市町村に、前もって相談します。');
    else minpaku = { s: 'ok', t: '届け出られそう', n: '' };
    if (minpaku.s !== 'hard') minpaku.n += '市町村の決まりで、日数や場所が限られることがあります。' + (condo ? 'マンションは、管理規約で民泊が禁止されていないことが必要です。' : '');

    var seido = ryokan.s === 'ok' ? 'ryokan' : minpaku.s === 'ok' ? 'minpaku' : (ryokan.s === 'hard' && minpaku.s === 'hard') ? 'hard' : z === 'unknown' ? 'unknown' : 'consult';
    var pts = {
      seido: { ryokan: 40, minpaku: 25, unknown: 20, consult: 20, hard: 0 }[seido],
      hazard: { none: 20, unknown: 10, colored: 5 }[a.hazard],
      state: { ready: 25, care: 15, major: 5 }[a.state],
      area: { m60: 15, m150: 12, lt60: 8, gt200: 8 }[a.area]
    };
    var score = pts.seido + pts.hazard + pts.state + pts.area;
    var band = score >= 70 ? 'high' : score >= 45 ? 'mid' : 'low';
    var p1, p2;
    if (a.goal === 'sell' || seido === 'hard') { p1 = ['sell']; p2 = ['use']; }
    else if (a.goal === 'lend') { p1 = ['use']; p2 = ['sell']; }
    else if (a.goal === 'start') { p1 = ['side']; p2 = ['use']; }
    else { p1 = band === 'high' ? ['use', 'side'] : band === 'mid' ? ['use'] : ['sell']; p2 = []; }
    return { ryokan: ryokan, minpaku: minpaku, seido: seido, pts: pts, score: score, band: band, primary: p1, secondary: p2 };
  }

  // ------------------------------------------------------------ 売上のシミュレーション（仕様 3-3。計算はここだけ）
  // 埋まり方は2つ: 平均＝その県の簡易宿所の客室稼働率（統計）。うまく運営できた場合＝下田の宿の1年目（約53%）を、
  // その県と静岡県の宿の需要の差（すべての宿の客室稼働率の比）で調整したもの（上限80%）。月ごとの波は、その県の簡易宿所の月別の数字を使う
  var DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  var r10 = function (x) { return Math.round(x / 10) * 10; };
  function occOf(pref) {
    var o = D.occ[pref] || D.occ['全国'], base = D.occ[D.base];
    var avg = o.kani != null ? o.kani : D.occ['全国'].kani;
    var good = Math.max(avg, Math.min(80, D.occAvg * o.all / base.all));
    var mAvg = o.kaniMonthly.map(function (v) { return v != null ? v : avg; });
    var mGood = mAvg.map(function (v) { return Math.min(95, v * good / avg); });
    var nights = function (m) { return m.reduce(function (s, v, i) { return s + DAYS[i] * v / 100; }, 0); };
    return { pref: pref, avg: avg, all: o.all, good: good, monthly: mAvg, mGood: mGood, nAvg: nights(mAvg), nGood: nights(mGood) };
  }
  // 1泊の料金 adr（万円）で、売上・手元に残る目安・回収の年数と、月ごとの売上を出す。
  // 民泊新法は年180泊まで（年の泊数が180を超える分は、どの月も同じ割合で減らす）
  function money(o, adr, minpakuOnly) {
    var fA = minpakuOnly ? Math.min(1, 180 / o.nAvg) : 1, fG = minpakuOnly ? Math.min(1, 180 / o.nGood) : 1;
    var mSales = o.mGood.map(function (v, i) { return DAYS[i] * v / 100 * fG * adr; });
    var keep = o.nGood * fG * adr * D.margin / 100;
    return { sales: [o.nAvg * fA * adr, o.nGood * fG * adr].map(r10), keep: r10(keep), keepRaw: keep,
             nights: [o.nAvg * fA, o.nGood * fG],
             years: keep > 0 ? D.cost.map(function (c) { return Math.round(c / keep * 2) / 2; }) : null,
             mSales: mSales, mKeep: mSales.map(function (v) { return v * D.margin / 100; }),
             mAvg: o.monthly.map(function (v, i) { return DAYS[i] * v / 100 * fA * adr; }),
             ryokan: [o.nAvg * adr, o.nGood * adr].map(r10), minpaku: [Math.min(180, o.nAvg) * adr, Math.min(180, o.nGood) * adr].map(r10) };
  }
  // 売上の行き先（売上100のうち）：手元に残る割合 D.margin と、下田の宿の月々の運営費の比で、残りを分ける（整数で合計100）
  function shares() {
    var tot = D.opex.reduce(function (s, x) { return s + x.v; }, 0), rest = 100 - D.margin;
    var raw = D.opex.map(function (x) { return x.v / tot * rest; });
    var p = raw.map(Math.floor), left = rest - p.reduce(function (s, v) { return s + v; }, 0);
    raw.map(function (v, i) { return [v - Math.floor(v), i]; }).sort(function (x, y) { return y[0] - x[0]; })
      .slice(0, left).forEach(function (x) { p[x[1]] += 1; });
    return [{ k: 'keep', name: '手元に残る額', p: D.margin }].concat(D.opex.map(function (x, i) { return { k: x.k, name: x.name, p: p[i] }; }));
  }

  // ------------------------------------------------------------ 画面の切り替え
  var answers = function () {
    var a = {};
    root.querySelectorAll('.mchk__form input:checked, .mchk__form select').forEach(function (i) { if (i.value) a[i.name] = i.value; });
    return a;
  };
  var stepDone = function (n) {
    var groups = steps[n - 1].querySelectorAll('.mchk__group');
    return Array.prototype.every.call(groups, function (g) { var sel = g.querySelector('select'); return sel ? !!sel.value : g.querySelector('input:checked'); });
  };
  function show(n, quiet) {
    cur = n;
    steps.forEach(function (s, i) { s.hidden = i !== n - 1; });
    back.hidden = n === 1;
    count.textContent = n;
    bar.setAttribute('aria-valuenow', n);
    bar.firstElementChild.style.width = (n / N * 100) + '%';
    next.disabled = !stepDone(n);
    next.textContent = n === N ? '結果を見る' : '次へ';
    var q = steps[n - 1].querySelector('.mchk__q');
    if (q && !quiet) q.focus({ preventScroll: true });
  }
  function go() {
    if (!stepDone(cur)) return;
    send('tool_step', { step: cur });
    if (cur < N) { show(cur + 1); scrollTop(); }
    else finish();
  }
  var scrollTop = function () {
    var r = root.getBoundingClientRect();
    if (r.top < 0) window.scrollTo({ top: window.scrollY + r.top - 140, behavior: 'smooth' });
  };

  root.addEventListener('pointerdown', function () { pointer = true; });
  root.addEventListener('keydown', function () { pointer = false; });
  root.querySelector('.mchk__form').addEventListener('change', function (ev) {
    if (!started) { started = true; send('tool_start'); }
    next.disabled = !stepDone(cur);
    // 指やマウスで選んだときは、1つだけ聞く画面なら次へ進む（キーボードの矢印では進めない。「次へ」で進む）
    if (pointer && steps[cur - 1].getAttribute('data-multi') === '0' && (ev.target.type === 'radio' || ev.target.tagName === 'SELECT')) setTimeout(go, 220);
    else if (pointer && stepDone(cur) && steps[cur - 1].getAttribute('data-multi') === '1') setTimeout(go, 220);
  });
  next.addEventListener('click', go);
  back.addEventListener('click', function () { if (cur > 1) show(cur - 1); });
  root.querySelector('.mchk__retry').addEventListener('click', function () {
    root.querySelector('.mchk__form').reset();
    result.hidden = true; panel.hidden = false; root.classList.remove('is-done'); show(1); scrollTop();
    if (/^#r=/.test(location.hash) && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
  });

  // ------------------------------------------------------------ 結果
  // 並び（仕様 3-3c）：①まとめ（結論の一文・いちばん大事な不確かさ・相談のボタン。スマホの1画面目に収める）
  // → ②3つの道の比べる表（今回の主役。合う道に「おすすめ」）→ ③くわしい数字（タブ：お金・回収・県の埋まり方）
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var L = function (name, v) { return D.labels[name][v]; };
  var last = null;
  // 結果の見出しを、固定のヘッダーのすぐ下に出す
  var headerOffset = function () { var v = parseFloat(getComputedStyle(document.body).getPropertyValue('--header-h')); return (isNaN(v) ? 100 : v) + 8; };
  function finish(fromLink) {
    var a = answers(), r = judge(a);
    render(a, r);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    selectTab('money', true);
    result.querySelector('.mchk-res__title').focus({ preventScroll: true });
    window.scrollTo({ top: window.scrollY + result.getBoundingClientRect().top - headerOffset(), behavior: fromLink ? 'auto' : 'smooth' });
    if (!fromLink) send('tool_complete', { score_band: r.band, route: r.primary.join('+'), score: r.score });
  }
  var BAND = { high: '宿として有望', mid: '条件しだいで有望', low: '宿以外の道も比べたい' };
  // 判定の印は文字ではなく図形で描く（docs/design-guide.md 6章）
  var svg = function (d) { return '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; };
  var MARK = { ok: svg('<circle cx="10" cy="10" r="7"/>'), consult: svg('<path d="M10 3.5 17 16H3z"/>'), hold: svg('<circle cx="10" cy="10" r="7" stroke-dasharray="3 3"/>'), hard: svg('<path d="M4.5 4.5l11 11M15.5 4.5l-11 11"/>') };
  var span = function (y) {
    var f = function (v) { return Math.max(0.5, v); };
    return y[1] > 20 ? '20年より長く' : f(y[0]) === f(y[1]) ? '約' + f(y[1]) + '年' : '約' + f(y[0]) + '〜' + f(y[1]) + '年';
  };
  var man = function (v) { return Math.round(v).toLocaleString('ja-JP') + '万円'; };
  // 「|」は改行してよい位置。区切りごとに折れないまとまりにする（狭い列で語の途中で折らない）
  var segs = function (t) { return String(t).split('|').map(function (s) { return '<span class="mchk-nw">' + esc(s) + '</span>'; }).join(''); };
  // 見出しは「、」の後ろでだけ折る
  var clauses = function (t) { return segs(String(t).replace(/、/g, '、|')); };

  // ------------------------------------------------------------ グラフ（SVG を JS で描く。数字は計算済みのものだけ）
  var tag = function (n, at, inner) {
    var s = '<' + n;
    for (var k in at) if (at[k] != null && at[k] !== '') s += ' ' + k + '="' + esc(at[k]) + '"';
    return s + (inner == null ? '/>' : '>' + inner + '</' + n + '>');
  };
  var px = function (v) { return Math.round(v * 10) / 10; };
  function niceStep(range, n) {
    var raw = range / n, p = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), m = raw / p;
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p;
  }
  // 棒：根元は四角、先だけ少し丸く（dataviz の決まり）
  function colPath(x, y, w, h, r) {
    if (h <= 0.5) return '';
    r = Math.min(r, w / 2, h);
    return 'M' + px(x) + ' ' + px(y + h) + 'V' + px(y + r) + 'Q' + px(x) + ' ' + px(y) + ' ' + px(x + r) + ' ' + px(y) +
      'H' + px(x + w - r) + 'Q' + px(x + w) + ' ' + px(y) + ' ' + px(x + w) + ' ' + px(y + r) + 'V' + px(y + h) + 'Z';
  }
  var put = function (el, w, h, label, inner) {
    el.innerHTML = '<svg width="' + w + '" height="' + px(h) + '" viewBox="0 0 ' + w + ' ' + px(h) + '" role="img" aria-label="' + esc(label) + '">' + inner + '</svg>';
  };
  var isSp = function (w) { return w < 560; };
  var noCompare = function (m) { return last.minpakuOnly && m.nights[0] >= m.nights[1] * 0.9; };
  var yGrid = function (g, L0, R0, w, y, ymax, step, fmt) {
    for (var v = 0; v <= ymax + 0.01; v += step) {
      g += tag('line', { x1: L0, x2: w - R0, y1: px(y(v)), y2: px(y(v)), 'class': v === 0 ? 'c-base' : 'c-grid' }) +
        tag('text', { x: L0 - 6, y: px(y(v) + 4), 'class': 'c-tick', 'text-anchor': 'end' }, v === 0 ? '0' : fmt(v));
    }
    return g;
  };

  // 月ごとの売上（棒＝うまく運営できた場合。手元に残る額と運営費の積み上げ）と、県の平均の埋まり方での売上（折れ線）
  function drawMonth(el, m, o) {
    var w = el.clientWidth, sp = isSp(w), h = sp ? 220 : 260;
    // 民泊新法だけで、県の平均でも180泊近くまで埋まるときは、2つの場合がほぼ同じ泊数になり比べる意味がないので、折れ線を出さない
    var line = !noCompare(m);
    var L0 = 34, R0 = 4, T0 = 24, B0 = 26, pw = w - L0 - R0, ph = h - T0 - B0;
    var top = Math.max.apply(null, line ? m.mSales.concat(m.mAvg) : m.mSales);
    var step = niceStep(top, 3), ymax = Math.ceil(top / step) * step;
    var y = function (v) { return T0 + ph - v / ymax * ph; };
    var band = pw / 12, bw = Math.min(24, band * 0.6);
    var g = yGrid('', L0, R0, w, y, ymax, step, function (v) { return v + '万'; });
    var peak = m.mSales.indexOf(Math.max.apply(null, m.mSales));
    var hits = '', pts = [];
    m.mSales.forEach(function (s, i) {
      var cx = L0 + band * (i + 0.5), k = m.mKeep[i], x0 = cx - bw / 2;
      var kh = k / ymax * ph, ch = (s - k) / ymax * ph;
      g += tag('rect', { x: px(x0), y: px(y(k)), width: px(bw), height: px(kh), 'class': 'c-keep' }) +
        tag('path', { d: colPath(x0, y(s), bw, ch - 2, 4), 'class': 'c-cost' }) +
        tag('text', { x: px(cx), y: h - 8, 'class': 'c-tick', 'text-anchor': 'middle' }, sp ? String(i + 1) : (i + 1) + '月');
      pts.push(px(cx) + ',' + px(y(m.mAvg[i])));
      hits += tag('rect', { x: px(L0 + band * i), y: T0, width: px(band), height: ph, 'class': 'c-hit',
        'data-tip': (i + 1) + '月\n売上 約' + man(s) + '（手元に 約' + man(k) + '）' + (line ? '\n県の平均なら 約' + man(m.mAvg[i]) : '') });
    });
    if (line) g += tag('polyline', { points: pts.join(' '), 'class': 'c-line' });
    if (line) pts.forEach(function (p) { var q = p.split(','); g += tag('circle', { cx: q[0], cy: q[1], r: 3.5, 'class': 'c-dot' }); });
    // 数字は山の月だけに添える（全部の棒に数字を付けない）
    var pcx = L0 + band * (peak + 0.5);
    g += tag('text', { x: px(Math.min(w - R0 - 2, Math.max(L0 + 14, pcx))), y: px(y(m.mSales[peak]) - 7), 'class': 'c-val', 'text-anchor': pcx > w - 30 ? 'end' : 'middle' },
      '約' + Math.round(m.mSales[peak]) + '万');
    put(el, w, h, o.pref + 'の月ごとの売上の目安（うまく運営できた場合）。' + m.mSales.map(function (s, i) {
      return (i + 1) + '月 約' + Math.round(s) + '万円（手元に約' + Math.round(m.mKeep[i]) + '万円）';
    }).join('、') + '。' + (line ? '県の平均の埋まり方なら、' + m.mAvg.map(function (s, i) { return (i + 1) + '月 約' + Math.round(s) + '万円'; }).join('、') + '。' : ''), g + hits);
    var li = result.querySelector('.mchk-legend .is-line');
    if (li) li.parentNode.hidden = !line;
  }

  // 投資の回収（累計の収支）。はじめにかかる費用の幅（350万〜450万円）を帯で見せ、0を超える点に印
  function drawPay(el, m) {
    var w = el.clientWidth, sp = isSp(w), h = sp ? 220 : 250;
    var K = m.keepRaw, c0 = D.cost[0], c1 = D.cost[1];
    var T = Math.min(20, Math.max(5, Math.ceil(c1 / K) + 1));
    var L0 = 46, R0 = 8, T0 = 14, B0 = 26, pw = w - L0 - R0, ph = h - T0 - B0;
    var step = niceStep(K * T - c0 + c1, 5), lo = Math.floor(-c1 / step) * step, hi = Math.ceil((K * T - c0) / step) * step;
    var x = function (t) { return L0 + t / T * pw; }, y = function (v) { return T0 + (hi - v) / (hi - lo) * ph; };
    var g = '', v, t;
    for (v = lo; v <= hi + 0.01; v += step) {
      g += tag('line', { x1: L0, x2: w - R0, y1: px(y(v)), y2: px(y(v)), 'class': v === 0 ? 'c-base' : 'c-grid' }) +
        tag('text', { x: L0 - 6, y: px(y(v) + 4), 'class': 'c-tick', 'text-anchor': 'end' }, v === 0 ? '0' : (v > 0 ? '+' : '−') + Math.abs(v).toLocaleString('ja-JP') + '万');
    }
    var every = T > 10 ? 2 : 1;
    for (t = 0; t <= T; t += every) g += tag('text', { x: px(x(t)), y: h - 8, 'class': 'c-tick', 'text-anchor': t === 0 ? 'start' : t === T ? 'end' : 'middle' }, t + (t === 0 || t === T || !sp ? '年' : ''));
    g += tag('polygon', { points: [[0, -c0], [T, K * T - c0], [T, K * T - c1], [0, -c1]].map(function (p) { return px(x(p[0])) + ',' + px(y(p[1])); }).join(' '), 'class': 'c-band' });
    [c0, c1].forEach(function (c) { g += tag('line', { x1: px(x(0)), y1: px(y(-c)), x2: px(x(T)), y2: px(y(K * T - c)), 'class': 'c-pay' }); });
    var hits = '';
    for (t = 1; t <= T; t++) {
      hits += tag('rect', { x: px(x(t - 0.5)), y: T0, width: px(pw / T), height: ph, 'class': 'c-hit',
        'data-tip': t + '年目の終わり\n累計 ' + [c0, c1].map(function (c) { var s = K * t - c; return (s >= 0 ? '+' : '−') + man(Math.abs(s)); }).join(' 〜 ') });
    }
    [c0, c1].forEach(function (c) { g += tag('circle', { cx: px(x(c / K)), cy: px(y(0)), r: 5, 'class': 'c-mark' }); });
    g += tag('text', { x: px(x(c0 / K) - 10), y: px(y(0) - 10), 'class': 'c-val', 'text-anchor': 'end' }, '回収 ' + span(m.years));
    put(el, w, h, '投資の回収の目安。はじめにかかる費用 約' + c0 + '万〜' + c1 + '万円に、手元に残る目安 年 約' + m.keep + '万円が毎年足され、' +
      span(m.years) + 'で累計がプラスになる計算です。', hits + g);
  }

  // その県の簡易宿所の、月ごとの客室稼働率（棒）と全国の値（横の線）。順位は出さない（判断を変えないため）
  function drawOcc(el, o) {
    var w = el.clientWidth, sp = isSp(w), h = sp ? 200 : 230;
    var nat = D.occ['全国'].kani, vals = o.monthly;
    var L0 = 34, R0 = 4, T0 = 24, B0 = 26, pw = w - L0 - R0, ph = h - T0 - B0;
    var ymax = Math.max(20, Math.ceil(Math.max.apply(null, vals.concat([nat])) / 20) * 20), y = function (v) { return T0 + ph - v / ymax * ph; };
    var band = pw / 12, bw = Math.min(24, band * 0.6), hits = '';
    var g = yGrid('', L0, R0, w, y, ymax, ymax / 4 >= 10 ? ymax / 4 : 10, function (v) { return v + '%'; });
    var peak = vals.indexOf(Math.max.apply(null, vals));
    vals.forEach(function (v, i) {
      var cx = L0 + band * (i + 0.5);
      g += tag('path', { d: colPath(cx - bw / 2, y(v), bw, v / ymax * ph, 4), 'class': 'c-keep' }) +
        tag('text', { x: px(cx), y: h - 8, 'class': 'c-tick', 'text-anchor': 'middle' }, sp ? String(i + 1) : (i + 1) + '月');
      hits += tag('rect', { x: px(L0 + band * i), y: T0, width: px(band), height: ph, 'class': 'c-hit', 'data-tip': (i + 1) + '月\n稼働率 ' + Math.round(v) + '%' });
    });
    g += tag('line', { x1: L0, x2: w - R0, y1: px(y(nat)), y2: px(y(nat)), 'class': 'c-ref' }) +
      tag('text', { x: w - R0, y: px(y(nat) - 6), 'class': 'c-val', 'text-anchor': 'end' }, '全国 ' + nat + '%');
    var pcx = L0 + band * (peak + 0.5);
    g += tag('text', { x: px(Math.max(L0 + 14, pcx)), y: px(y(vals[peak]) - 7), 'class': 'c-val', 'text-anchor': 'middle' }, Math.round(vals[peak]) + '%');
    put(el, w, h, o.pref + 'の簡易宿所の月ごとの客室稼働率。' + vals.map(function (v, i) { return (i + 1) + '月 ' + Math.round(v) + '%'; }).join('、') + '。全国の値は' + nat + '%。', g + hits);
  }

  // 売上の行き先：1つの全体の内訳なので、1本の帯（内訳バー）にする（docs/design-guide.md 2章）。色は「手元に残る額」と「運営費」の2つだけで、名前は一覧に並べる
  function drawWhere(el, m) {
    var parts = shares();
    el.innerHTML = '<div class="mchk-where__bar" role="img" aria-label="' + esc('売上100のうち、' + parts.map(function (p) { return p.name + ' 約' + p.p; }).join('、') + '。') + '">' +
      parts.map(function (p) { return '<i class="' + (p.k === 'keep' ? 'is-keep' : 'is-cost') + '" style="width:' + p.p + '%" data-tip="' + esc(p.name + '\n売上の約' + p.p + '%') + '">' + (p.k === 'keep' ? p.p + '%' : '') + '</i>'; }).join('') + '</div>' +
      '<ul class="mchk-where__list">' + parts.map(function (p) {
        return '<li><i class="' + (p.k === 'keep' ? 'is-keep' : 'is-cost') + '" aria-hidden="true"></i><span>' + esc(p.name) +
          (p.k === 'keep' && m ? '<small>年 約' + m.keep + '万円</small>' : '') + '</span><b>' + p.p + '<small>%</small></b></li>';
      }).join('') + '</ul>';
  }

  function drawCharts() {
    if (!last || result.hidden || !last.money) return;
    var o = last.o, m = last.m, t = last.tab;
    if (t === 'money') { drawMonth(out('month'), m, o); drawWhere(out('where'), m); }
    if (t === 'pay' && last.a.state !== 'major') drawPay(out('pay'), m);
    if (t === 'occ') drawOcc(out('occ'), o);
    last.w = result.clientWidth;
  }
  var rt = null;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { if (last && !result.hidden && result.clientWidth !== last.w) drawCharts(); }, 150);
  });

  // タブ（お金・回収・県の埋まり方）。隠れているグラフは幅が測れないので、開いたときに描く
  var tabs = result.querySelectorAll('[role="tab"]');
  function selectTab(name, quiet) {
    tabs.forEach(function (b) {
      var on = b.getAttribute('data-tab') === name;
      b.setAttribute('aria-selected', on ? 'true' : 'false');
      b.tabIndex = on ? 0 : -1;
    });
    result.querySelectorAll('[data-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== name; });
    if (last) { last.tab = name; drawCharts(); }
    if (!quiet) send('tool_tab', { tab: name });
  }
  tabs.forEach(function (b, i) {
    b.addEventListener('click', function () { selectTab(b.getAttribute('data-tab')); });
    b.addEventListener('keydown', function (ev) {
      var d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      var nb = tabs[(i + d + tabs.length) % tabs.length];
      nb.focus(); selectTab(nb.getAttribute('data-tab'));
    });
  });

  // ツールチップ（棒・点・帯の上に乗ったとき、触れたとき）
  var tip = document.createElement('div');
  tip.className = 'mchk-tip'; tip.hidden = true; tip.setAttribute('aria-hidden', 'true');
  result.appendChild(tip);
  var tipAt = function (ev) {
    var t = ev.target && ev.target.closest ? ev.target.closest('[data-tip]') : null;
    if (!t) { tip.hidden = true; return; }
    tip.textContent = t.getAttribute('data-tip'); tip.hidden = false;
    var rb = result.getBoundingClientRect(), x = ev.clientX - rb.left, y = ev.clientY - rb.top;
    tip.style.left = Math.max(0, Math.min(rb.width - tip.offsetWidth, x - tip.offsetWidth / 2)) + 'px';
    tip.style.top = (y - tip.offsetHeight - 16) + 'px';
  };
  result.addEventListener('pointermove', tipAt);
  result.addEventListener('pointerdown', tipAt);
  result.addEventListener('pointerleave', function () { tip.hidden = true; });

  // ------------------------------------------------------------ 結果の文と数字
  var planHref = function (k, memo) { return 'contact.html?category=' + k + '&from=minpaku-check&memo=' + encodeURIComponent(memo); };
  var NAME = { side: '自分で宿にする', use: '任せる', sell: '売る' };
  // 年の売上の幅（下＝県の平均の埋まり方、上＝うまく運営できた場合）。用途地域がわからない・要相談のときは、民泊新法の下から旅館業の上まで
  function rangeOf(o, r) {
    var mm = money(o, D.adr, false);
    if (r.seido === 'ryokan') return mm.ryokan;
    if (r.seido === 'minpaku' || r.ryokan.s === 'hard') return mm.minpaku;
    return [mm.minpaku[0], mm.ryokan[1]];
  }
  // いちばん大事な不確かさ（1つだけ、結論のすぐ下に出す）。id は「まだわからないこと」の一覧と重ねないため
  function mainUnknown(a, r) {
    if (r.seido === 'hard') return { id: 'price', t: '家の値段は、まだわかりません', d: '現地を拝見して、無料で査定します。' };
    if (a.zone === 'unknown') return { id: 'zone', t: '用途地域が、まだわかりません', d: '旅館業と民泊新法のどちらで営業できるかが、これで決まります。私たちが無料で調べます。' };
    if (a.zone === 'chosei') return { id: 'chosei', t: '宿にできるかは、事前の相談で決まります', d: '市街化調整区域は、保健所・市町村に前もって相談します。進め方を無料でご相談いただけます。' };
    if (a.state === 'major') return { id: 'repair', t: '直すのにかかる費用が、まだわかりません', d: '大きな修理は、費用が事例の範囲を超えることがあります。現地を見て、私たちが無料で確かめます。' };
    if (a.type === 'condo') return { id: 'rules', t: '管理規約で民泊ができるかは、まだわかりません', d: 'マンションは、管理規約で民泊が禁止されていないことが必要です。確かめ方もご相談いただけます。' };
    return { id: 'price', t: '1泊いくらにできるかは、まだわかりません', d: '周辺の宿の料金と予約の入り方を調べて、無料で確かめます。' };
  }
  function render(a, r) {
    var o = occOf(a.place), hasMoney = r.seido !== 'hard';
    var minpakuOnly = r.seido === 'minpaku' || (hasMoney && r.ryokan.s === 'hard');
    var m = money(o, D.adr, minpakuOnly), rg = rangeOf(o, r);
    last = { a: a, r: r, o: o, m: m, money: hasMoney, minpakuOnly: minpakuOnly, tab: 'money' };

    // ① まとめ：結論の一文（金額は大きく、前置きと単位は小さく）
    out('meta').textContent = [a.place, L('type', a.type), L('area', a.area)].join('・');
    var amount = '<span class="mchk-top__num"><small>年 約</small><b>' + rg[0] + '</b>' + (rg[0] === rg[1] ? '' : '<small>万〜</small><b>' + rg[1] + '</b>') + '<small>万円</small></span>';
    var lead = { ryokan: '1年中営業できる旅館業で、', minpaku: '民泊新法の届出で、', unknown: '用途地域しだいで、', consult: '事前の相談で認められれば、' }[r.seido];
    out('verdict').innerHTML = hasMoney
      ? '<span class="mchk-top__pre">' + lead + '</span>' + amount + '<span class="mchk-top__post">' + (r.seido === 'consult' ? 'の宿にできる計算です' : 'の宿にできそうです') + '</span>'
      : '<span class="mchk-top__pre is-only">' + clauses('この場所で宿にするのは、難しそうです') + '</span>';
    // 売上の幅は、0から始まる2本の棒で見せる（少ない方＝県の宿の平均の埋まり方、多い方＝うまく運営できた場合）
    var showRange = hasMoney && rg[0] !== rg[1];
    out('range').hidden = !showRange;
    out('range').innerHTML = !showRange ? '' : [['is-avg', '県の宿の平均の埋まり方', rg[0]], ['is-good', 'うまく運営できた場合', rg[1]]].map(function (x) {
      return '<div class="mchk-range__row ' + x[0] + '"><p class="mchk-range__label"><span>' + x[1] + '</span><b>約' + x[2] + '<small>万円</small></b></p>' +
        '<span class="mchk-range__bar" aria-hidden="true"><i style="width:' + Math.round(x[2] / rg[1] * 100) + '%"></i></span></div>';
    }).join('');
    out('range').setAttribute('aria-label', '年の売上の目安：県の宿の平均の埋まり方なら約' + rg[0] + '万円、うまく運営できた場合は約' + rg[1] + '万円');
    out('range').setAttribute('role', 'img');
    out('verdictNote').textContent = !hasMoney ? '売る・任せるなど、ほかの道を下で比べられます。'
      : (rg[0] === rg[1] ? '民泊新法の上限の年180泊まで埋まる計算です。' : '') +
        (minpakuOnly ? '民泊新法は年180日までで計算しました。' : '') + '将来の売上を約束するものではありません。';
    var mu = mainUnknown(a, r);
    out('unc').innerHTML = '<span class="mchk-unc__mark" aria-hidden="true">' + MARK.consult + '</span><div><p class="mchk-unc__t">' + clauses(mu.t) + '</p><p class="mchk-unc__d">' + esc(mu.d) + '</p></div>';

    // わかったこと／まだわからないこと（短く。いちばん大事な不確かさは上に出したので、ここでは重ねない）
    var found = [];
    if (r.ryokan.s !== 'hold') found.push('旅館業：' + r.ryokan.t, '民泊新法：' + r.minpaku.t);
    if (a.hazard !== 'unknown') found.push('ハザードマップ：' + (a.hazard === 'none' ? '色なし' : '色あり'));
    found.push('建物：' + L('state', a.state));
    var unk = [['zone', a.zone === 'unknown', '用途地域'], ['hazard', a.hazard === 'unknown', 'ハザードマップの色'], ['repair', true, a.state === 'major' ? '直すのにかかる費用' : '建物の傷みと直す費用'],
               ['rules', a.type === 'condo', 'マンションの管理規約'], ['price', true, '1泊の料金の相場と予約の入り方'], ['city', true, '市町村の決まり（営業できる日数など）']]
      .filter(function (x) { return x[1] && x[0] !== mu.id; }).slice(0, 3).map(function (x) { return x[2]; });
    var li = function (t) { return '<li>' + esc(t) + '</li>'; };
    out('found').innerHTML = found.map(li).join('');
    out('unknown').innerHTML = unk.map(li).join('');

    // 点数は残すが主役にしない。制度が決まっていないときは、判定の言葉より先に「変わります」と書く
    out('score').innerHTML = '宿としての目安 <b>' + r.score + '</b><small>/100点</small>・' +
      (r.seido === 'unknown' ? '用途地域で変わります' : r.seido === 'consult' ? '相談の結果で変わります' : r.seido === 'hard' ? '宿にするのは難しい場所です' : BAND[r.band]);

    // 相談（診断の答えをメッセージ欄に入れて渡す）
    var memo = ['【1分診断の結果】'].concat(D.order.map(function (k) { return '・' + D.short[k] + '：' + L(k, a[k]); }))
      .concat(['・点数：' + r.score + '点（' + BAND[r.band] + '）']).join('\n');
    var topCta = out('topCta');
    topCta.href = planHref(r.primary[0], memo);
    topCta.setAttribute('data-cta', 'minpaku-check-top-' + r.primary[0]);

    // ② 3つの道の比べる表。宿にするのが難しいときは、売る・任せるを前に出す
    var order = hasMoney ? ['side', 'use', 'sell'] : ['sell', 'use', 'side'];
    var rec = r.primary;
    out('waysTitle').innerHTML = clauses(!hasMoney ? '宿にするのは難しいので、売る道から比べましょう'
      : rec.length > 1 ? rec.map(function (k) { return NAME[k]; }).join('か、') + 'かを比べましょう'
      : { side: '自分で宿にする道が、合っていそうです', use: '家を持ったまま、任せる道が合っていそうです', sell: 'ご希望の、売る道が合っていそうです' }[rec[0]]);
    var MK = { best: 'とてもよい', good: 'よい', warn: '負担・注意', none: '比べない' };
    var cls = function (k) { return (rec.indexOf(k) >= 0 ? ' is-rec' : '') + (k === 'side' && !hasMoney ? ' is-off' : ''); };
    var head = '<thead><tr><td class="mchk-ways__corner"></td>' + order.map(function (k) {
      var w = D.ways[k], off = k === 'side' && !hasMoney;
      // 「おすすめ」の札の行は、どの列にも同じ高さでとり、道の名前の高さをそろえる
      return '<th scope="col" class="mchk-ways__col' + cls(k) + '"><span class="mchk-ways__tag' + (rec.indexOf(k) >= 0 ? '' : ' is-empty') + '"' + (rec.indexOf(k) >= 0 ? '' : ' aria-hidden="true"') + '>おすすめ</span>' +
        '<span class="mchk-ways__ico" aria-hidden="true">' + w.icon + '</span><span class="mchk-ways__name">' + segs(w.name) + '</span><span class="mchk-ways__plan">' + (off ? segs('この場所では|難しい') : esc(w.plan)) + '</span></th>';
    }).join('') + '</tr></thead>';
    // 任せる＝この県で同じくらいの広さの家を貸したときの家賃の平均、売る＝この県の一戸建ての土地の値段の目安（マンションは出さない）
    var val = D.val[a.place], rent = val.rent[a.type][a.area].slice().sort(function (x, y) { return x - y; });
    var land = a.type === 'house' ? val.land : 0;
    var numCell = function (label, lo, hi, dp) {
      var f = function (v) { return v.toLocaleString('ja-JP', { minimumFractionDigits: dp || 0, maximumFractionDigits: dp || 0 }); };
      return '<span class="mchk-nw">' + label + '</span><b class="mchk-ways__num">' + (lo === hi ? '' : '<span class="mchk-nw">約' + f(lo) + '〜</span>') +
        '<span class="mchk-nw">' + (lo === hi ? '約' : '') + f(hi) + '<small>万円</small></span></b>';
    };
    var cell = function (k, row) {
      var w = D.ways[k], v = w[row];
      if (row === 'money') {
        if (k === 'side') return hasMoney ? numCell('年の売上', rg[0], rg[1]) : '—';
        if (k === 'use') return numCell('家賃の相場（月）', rent[0], rent[rent.length - 1], 1);
        return land ? numCell('土地の相場', land, land) : segs(v);
      }
      if (row === 'who') return segs(v);
      return '<i class="mchk-mk is-' + v[0] + '" role="img" aria-label="' + MK[v[0]] + '"></i><span class="mchk-ways__val">' + segs(v[1]) + '</span>';
    };
    var body = '<tbody>' + D.wayRows.map(function (rw) {
      return '<tr class="is-' + rw[0] + '"><th scope="row">' + segs(rw[1]) + '</th>' + order.map(function (k) { return '<td class="mchk-ways__col' + cls(k) + '">' + cell(k, rw[0]) + '</td>'; }).join('') + '</tr>';
    }).join('') + '</tbody>';
    var foot = '<tfoot><tr><td class="mchk-ways__corner"></td>' + order.map(function (k) {
      var on = rec.indexOf(k) >= 0, off = k === 'side' && !hasMoney;
      return '<td class="mchk-ways__col' + cls(k) + '">' + (off ? '' : '<a href="' + esc(planHref(k, memo)) + '" class="mbtn' + (on ? '' : ' mbtn--sub') + '" data-cta="minpaku-check-way-' + k + '">相談する</a>') +
        '<a href="' + esc(D.plans[k].href) + '" class="mchk-ways__more">プランを見る</a></td>';
    }).join('') + '</tr></tfoot>';
    out('ways').innerHTML = head + body + foot;
    out('valNote').textContent = (land ? '任せる・売るの金額は、' + a.place + 'の平均です（総務省 住宅・土地統計調査、国土交通省 地価公示 ' + D.landYear + '年）。'
      : '任せるの金額は、' + a.place + 'の平均です（総務省 住宅・土地統計調査）。') +
      '借り上げの家賃と買取の価格は、場所と建物の状態で大きく変わるため、現地を見て試算・査定します。';
    out('waysNote').textContent = hasMoney ? '' : '借り上げも、宿として営業できることが前提です。できる道があるかを、現地を見て確かめます。';
    out('ways').setAttribute('aria-label', '3つの道の比べ（' + rec.map(function (k) { return NAME[k]; }).join('・') + 'がおすすめ）');

    // ご相談からの流れ（おすすめの道の手順。無料の手順を緑で示し、提案のあとに「決める」を置く）
    var fk = rec[0], steps = D.flows[fk], lastFree = -1;
    steps.forEach(function (st, i) { if (st.free) lastFree = i; });
    out('flowSub').textContent = NAME[fk] + '場合の流れです。';
    out('flow').style.setProperty('--n', steps.length);
    out('flow').innerHTML = steps.map(function (st, i) {
      return '<li class="mchk-flow__step' + (st.free ? ' is-free' : '') + '"><span class="mchk-flow__no" aria-hidden="true">' + (i + 1) + '</span>' +
        '<div class="mchk-flow__body"><p class="mchk-flow__t">' + segs(st.t.replace(/・/g, '・|')) + '</p><p class="mchk-flow__p">' + esc(st.p) + '</p>' +
        (st.free ? '<span class="mchk-flow__free">無料</span>' : '') + '</div></li>' +
        (i === lastFree ? '<li class="mchk-flow__decide" style="--span:' + (i + 1) + '">' + clauses(D.decide) + '</li>' : '');
    }).join('');

    // ③ くわしい数字（宿にするのが難しいときは出さない）
    out('more').hidden = !hasMoney;
    out('shareMsg').textContent = '';
    if (!hasMoney) return;
    var mi = m.mSales.indexOf(Math.max.apply(null, m.mSales)), lo = m.mSales.indexOf(Math.min.apply(null, m.mSales));
    out('monthTitle').textContent = '売上の山は' + (mi + 1) + '月、谷は' + (lo + 1) + '月です';
    var noLine = noCompare(m);
    out('monthSrc').textContent = '棒はうまく運営できた場合（年 約' + r10(m.nights[1]) + '泊）' + (noLine ? '。' : '、線は' + o.pref + 'の宿の平均の埋まり方（年 約' + r10(m.nights[0]) + '泊）。') +
      '月ごとの埋まり方は観光庁の統計（' + D.year + '年）。' + (minpakuOnly ? '民泊新法の180泊の上限に合わせて減らしています。' : '') + (noLine ? '県の平均の埋まり方でも180泊近くまで埋まるため、比べる線は出していません。' : '');
    out('monthTable').innerHTML = '<table><thead><tr><th>月</th><th>売上</th><th>手元に残る額</th><th>県の平均なら</th></tr></thead><tbody>' +
      m.mSales.map(function (s, i) { return '<tr><td>' + (i + 1) + '月</td><td>約' + man(s) + '</td><td>約' + man(m.mKeep[i]) + '</td><td>約' + man(m.mAvg[i]) + '</td></tr>'; }).join('') +
      '</tbody></table>';

    // 宿にする2つの方法（判定と、うまく運営できた場合の年の売上）
    var mm = money(o, D.adr, false);
    var lost = r.ryokan.s !== 'hard' && r.minpaku.s !== 'hard' && o.nGood > 180 ? mm.ryokan[1] - mm.minpaku[1] : 0;
    out('lawTitle').textContent = r.ryokan.s === 'hard' ? '民泊新法で、宿にする道があります'
      : r.minpaku.s === 'hard' ? '旅館業で、宿にする道があります'
      : lost > 0 ? '旅館業なら、年の売上が約' + lost + '万円多い計算です' : 'どちらの方法でも、売上はほとんど変わりません';
    out('law').innerHTML = [['旅館業', '1年中営業できる', r.ryokan, mm.ryokan[1]], ['民泊新法', '年180日まで', r.minpaku, mm.minpaku[1]]].map(function (x) {
      return '<li class="mchk-law__item is-' + x[2].s + '"><span class="mchk-law__mark" aria-hidden="true">' + MARK[x[2].s] + '</span>' +
        '<div><p class="mchk-law__name">' + x[0] + '<small>' + x[1] + '</small></p><p class="mchk-law__res">' + x[2].t +
        (x[2].s === 'hard' ? '' : '<span class="mchk-law__val">年 約<b>' + x[3] + '</b>万円</span>') + '</p>' +
        '<p class="mchk-law__note">' + x[2].n + '</p></div></li>';
    }).join('');
    out('whereTitle').textContent = '売上の約' + D.margin + '%が、手元に残ります';

    if (a.state === 'major') {
      out('payTitle').textContent = '回収は、修理の見積のあとに計算します';
      out('pay').innerHTML = '<p class="mchk-plot__empty">大きな修理が必要なときは、費用が事例の範囲を超えることがあります。現地を見て、修理の見積と回収の見通しを一緒に計算します。</p>';
      out('paySrc').textContent = '';
    } else {
      out('payTitle').textContent = span(m.years) + 'で、はじめの費用を回収する計算です';
      out('paySrc').textContent = 'はじめにかかる費用 約' + D.cost[0] + '万〜' + D.cost[1] + '万円（オーナーの事例。下田の宿は、改修 約410万円＋家具・家電・備品 約240万円）に、手元に残る目安 年 約' + m.keep + '万円を毎年足した累計です。';
    }
    var peak = o.monthly.indexOf(Math.max.apply(null, o.monthly));
    out('occTitle').textContent = o.pref + 'の宿は、' + (peak + 1) + '月がいちばん埋まります';
    var gap = (D.occ[o.pref].kaniMonthly || []).some(function (v) { return v == null; });
    out('occSrc').textContent = '簡易宿所の客室稼働率（' + D.year + '年・観光庁の統計）。横の線は全国の値。' + (gap ? '公表のない月は、年の値で描いています。' : '');
  }

  // ------------------------------------------------------------ 結果を家族に見せる（答えを URL の # に入れる。#r=値.値.…）
  var shareUrl = function (a) { return location.href.split('#')[0] + '#r=' + D.order.map(function (k) { return encodeURIComponent(a[k]); }).join('.'); };
  var copyOld = function (text) {
    var t = document.createElement('textarea');
    t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(t);
    return ok;
  };
  var shareBtn = root.querySelector('.mchk-share');
  shareBtn.addEventListener('click', function () {
    if (!last) return;
    var url = shareUrl(last.a);
    var done = function (ok) {
      out('shareMsg').textContent = ok ? 'URLをコピーしました。送った相手が開くと、同じ結果が出ます。' : 'このURLをコピーしてください：' + url;
      if (ok) { shareBtn.textContent = 'コピーしました'; setTimeout(function () { shareBtn.textContent = 'この結果のURLをコピー'; }, 2400); }
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(url).then(function () { done(true); }, function () { done(copyOld(url)); });
    else done(copyOld(url));
    send('tool_share', { method: 'copy', score_band: last.r.band });
  });
  function fromHash() {
    var mt = /^#r=(.+)$/.exec(location.hash);
    if (!mt) return false;
    var v;
    try { v = mt[1].split('.').map(decodeURIComponent); } catch (e) { return false; }
    if (v.length !== D.order.length) return false;
    var ok = D.order.every(function (k, i) { return D.labels[k] && Object.prototype.hasOwnProperty.call(D.labels[k], v[i]); });
    if (!ok) return false;
    D.order.forEach(function (k, i) {
      var sel = root.querySelector('select[name="' + k + '"]');
      if (sel) sel.value = v[i];
      else { var inp = root.querySelector('input[name="' + k + '"][value="' + v[i] + '"]'); if (inp) inp.checked = true; }
    });
    cur = N;
    finish(true);
    return true;
  }

  root.classList.add('is-ready');
  // 共有された URL（#r=…）で開いたときは、同じ結果をすぐ出す。ふつうに開いた直後は、質問にフォーカスを移さない
  if (!fromHash()) show(1, true);
})();
