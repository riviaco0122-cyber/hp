/**
 * アキヤド：民泊できる？1分診断（media/minpaku-check.html だけで読む）
 * 仕様は docs/tools/minpaku-check.md。判定の計算は judge() にまとめ、表示は render() が行う。
 * 計測（GA4）: tool_start（1問目に答えた）・tool_step（step 番号）・tool_complete（score_band・route）・tool_share（結果のURLをコピー）。gtag があるときだけ送る。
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
  // 簡易宿所の客室稼働率の、47都道府県の順位（高い順）
  function ranking(pref) {
    var list = Object.keys(D.occ).filter(function (k) { return k !== '全国'; })
      .map(function (k) { return { pref: k, v: D.occ[k].kani }; }).sort(function (x, y) { return y.v - x.v; });
    var mine = D.occ[pref].kani;
    return { list: list, rank: 1 + list.filter(function (x) { return x.v > mine; }).length, v: mine, nat: D.occ['全国'].kani };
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
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var L = function (name, v) { return D.labels[name][v]; };
  var last = null;
  function finish(fromLink) {
    var a = answers(), r = judge(a);
    render(a, r);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    drawCharts();
    result.querySelector('.mchk-res__title').focus({ preventScroll: true });
    if (fromLink) {
      var t = root.getBoundingClientRect().top;
      window.scrollTo({ top: window.scrollY + t - 140 });
    } else {
      scrollTop();
      send('tool_complete', { score_band: r.band, route: r.primary.join('+'), score: r.score });
    }
  }
  var BAND = { high: '宿として有望', mid: '条件しだいで有望', low: '宿以外の道も比べたい' };
  // 判定の印は文字ではなく図形で描く（docs/design-guide.md 6章）
  var svg = function (d) { return '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>'; };
  var MARK = { ok: svg('<circle cx="10" cy="10" r="7"/>'), consult: svg('<path d="M10 3.5 17 16H3z"/>'), hold: svg('<circle cx="10" cy="10" r="7" stroke-dasharray="3 3"/>'), hard: svg('<path d="M4.5 4.5l11 11M15.5 4.5l-11 11"/>') };
  var span = function (y) {
    var f = function (v) { return Math.max(0.5, v); };
    return y[1] > 20 ? '20年より長く' : f(y[0]) === f(y[1]) ? '約' + f(y[1]) + '年' : '約' + f(y[0]) + '〜' + f(y[1]) + '年';
  };
  // 数字を大きく、前置き・単位を小さく（docs/design-guide.md 2章）
  var big = function (pre, num, unit) { return '<small>' + pre + '</small>' + num + '<small>' + unit + '</small>'; };
  var man = function (v) { return Math.round(v).toLocaleString('ja-JP') + '万円'; };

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
  var noCompare = function (m) { return last.r.seido === 'minpaku' && m.nights[0] >= m.nights[1] * 0.9; };

  // 月ごとの売上（棒＝うまく運営できた場合。手元に残る額と運営費の積み上げ）と、県の平均の埋まり方での売上（折れ線）
  function drawMonth(el, m, o) {
    var w = el.clientWidth, sp = isSp(w), h = sp ? 230 : 280;
    // 民泊新法だけで、県の平均でも180泊近くまで埋まるときは、2つの場合がほぼ同じ泊数になり比べる意味がないので、折れ線を出さない
    var line = !noCompare(m);
    var L0 = 34, R0 = 4, T0 = 24, B0 = 26, pw = w - L0 - R0, ph = h - T0 - B0;
    var top = Math.max.apply(null, line ? m.mSales.concat(m.mAvg) : m.mSales);
    var step = niceStep(top, 3), ymax = Math.ceil(top / step) * step;
    var y = function (v) { return T0 + ph - v / ymax * ph; };
    var band = pw / 12, bw = Math.min(24, band * 0.6), g = '';
    for (var v = 0; v <= ymax + 0.01; v += step) {
      g += tag('line', { x1: L0, x2: w - R0, y1: px(y(v)), y2: px(y(v)), 'class': v === 0 ? 'c-base' : 'c-grid' }) +
        tag('text', { x: L0 - 6, y: px(y(v) + 4), 'class': 'c-tick', 'text-anchor': 'end' }, v === 0 ? '0' : v + '万');
    }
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
    var li = el.closest('.mchk-month').querySelector('.mchk-legend .is-line');
    if (li) li.parentNode.hidden = !line;
  }

  // 売上の行き先（ドーナツ）。色見本の一覧に名前と割合を並べ、色だけで区別させない
  function drawDonut(el, m) {
    var parts = shares(), size = 176, R = size / 2, r0 = R * 0.6, a = -90, g = '';
    var pt = function (rad, deg) { var t = deg * Math.PI / 180; return px(R + rad * Math.cos(t)) + ' ' + px(R + rad * Math.sin(t)); };
    parts.forEach(function (p) {
      var b = a + p.p * 3.6, lg = b - a > 180 ? 1 : 0;
      g += tag('path', { d: 'M' + pt(R, a) + 'A' + R + ' ' + R + ' 0 ' + lg + ' 1 ' + pt(R, b) + 'L' + pt(r0, b) + 'A' + px(r0) + ' ' + px(r0) + ' 0 ' + lg + ' 0 ' + pt(r0, a) + 'Z',
        'class': 'c-seg c-' + p.k, 'data-tip': p.name + '\n売上の約' + p.p + '%' });
      a = b;
    });
    g += tag('text', { x: R, y: R + 4, 'class': 'c-center', 'text-anchor': 'middle' }, D.margin + '%') +
      tag('text', { x: R, y: R + 26, 'class': 'c-center-sub', 'text-anchor': 'middle' }, '手元に残る');
    var label = '売上100のうち、' + parts.map(function (p) { return p.name + ' 約' + p.p; }).join('、') + '。';
    el.innerHTML = '<svg width="' + size + '" height="' + size + '" viewBox="0 0 ' + size + ' ' + size + '" role="img" aria-label="' + esc(label) + '">' + g + '</svg>' +
      '<ul class="mchk-donut__list">' + parts.map(function (p) {
        return '<li><i class="c-' + p.k + '" aria-hidden="true"></i><span>' + esc(p.name) +
          (p.k === 'keep' && m ? '<small>年 約' + m.keep + '万円</small>' : '') + '</span><b>' + p.p + '<small>%</small></b></li>';
      }).join('') + '</ul>';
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

  // 47都道府県の中での位置（簡易宿所の客室稼働率の高い順）。選んだ県だけを緑で強調
  function drawRank(el, rk, pref) {
    var w = el.clientWidth, sp = isSp(w), h = sp ? 180 : 210;
    var L0 = 30, R0 = 2, T0 = 26, B0 = 8, pw = w - L0 - R0, ph = h - T0 - B0;
    var ymax = Math.ceil(rk.list[0].v / 25) * 25, y = function (v) { return T0 + ph - v / ymax * ph; };
    var band = pw / rk.list.length, bw = Math.max(2, Math.min(12, band - 2)), g = '', hits = '', sel = null, v;
    for (v = 0; v <= ymax; v += 25) {
      g += tag('line', { x1: L0, x2: w - R0, y1: px(y(v)), y2: px(y(v)), 'class': v === 0 ? 'c-base' : 'c-grid' }) +
        tag('text', { x: L0 - 6, y: px(y(v) + 4), 'class': 'c-tick', 'text-anchor': 'end' }, v + '%');
    }
    rk.list.forEach(function (it, i) {
      var cx = L0 + band * (i + 0.5), me = it.pref === pref;
      g += tag('path', { d: colPath(cx - bw / 2, y(it.v), bw, it.v / ymax * ph, Math.min(4, bw / 2)), 'class': me ? 'c-keep' : 'c-other' });
      hits += tag('rect', { x: px(L0 + band * i), y: T0, width: px(band), height: ph, 'class': 'c-hit', 'data-tip': (i + 1) + '位 ' + it.pref + '\n' + it.v + '%' });
      if (me) sel = { cx: cx, v: it.v };
    });
    g += tag('line', { x1: L0, x2: w - R0, y1: px(y(rk.nat)), y2: px(y(rk.nat)), 'class': 'c-ref' });
    var anchor = sel.cx < L0 + 50 ? 'start' : sel.cx > w - 50 ? 'end' : 'middle';
    g += tag('line', { x1: px(sel.cx), x2: px(sel.cx), y1: 18, y2: px(y(sel.v) - 3), 'class': 'c-lead' }) +
      tag('text', { x: px(sel.cx), y: 12, 'class': 'c-val', 'text-anchor': anchor }, pref + ' ' + sel.v + '%');
    put(el, w, h, '簡易宿所の客室稼働率の47都道府県の順位。' + pref + 'は' + sel.v + '%で' + rk.rank + '位。全国の値は' + rk.nat + '%。1位は' +
      rk.list[0].pref + 'の' + rk.list[0].v + '%、47位は' + rk.list[rk.list.length - 1].pref + 'の' + rk.list[rk.list.length - 1].v + '%。', g + hits);
  }

  // 点数の内訳（多角形のチャート）。4項目は満点に対する割合。5本目の「県の埋まり方」は参考（合計点には入らない）
  function drawRadar(el, r, rk) {
    var w = el.clientWidth;
    var ax = [['宿にできるか', r.pts.seido, 40], ['災害の心配', r.pts.hazard, 20], ['建物の状態', r.pts.state, 25], ['広さ', r.pts.area, 15],
              ['県の埋まり方', (rk.list.length - rk.rank) / (rk.list.length - 1) * 100, 100, rk.rank]];
    var R = Math.max(52, Math.min(86, (w / 2 - 16 - 76) / 0.951)), top = 40, cx = w / 2, cy = top + R, h = cy + R * 0.809 + 44;
    var ang = function (i) { return (-90 + i * 72) * Math.PI / 180; };
    var P = function (i, f) { return [cx + R * f * Math.cos(ang(i)), cy + R * f * Math.sin(ang(i))]; };
    var poly = function (f) { return ax.map(function (_, i) { var p = P(i, typeof f === 'function' ? f(i) : f); return px(p[0]) + ',' + px(p[1]); }).join(' '); };
    var g = '';
    [0.25, 0.5, 0.75, 1].forEach(function (f) { g += tag('polygon', { points: poly(f), 'class': f === 1 ? 'c-ring c-ring--out' : 'c-ring' }); });
    ax.forEach(function (_, i) { var p = P(i, 1); g += tag('line', { x1: px(cx), y1: px(cy), x2: px(p[0]), y2: px(p[1]), 'class': 'c-grid' }); });
    var f = function (i) { return Math.max(0.03, ax[i][1] / ax[i][2]); };
    g += tag('polygon', { points: poly(f), 'class': 'c-area' });
    ax.forEach(function (a, i) {
      var p = P(i, f(i)), ref = i === 4;
      g += tag('circle', { cx: px(p[0]), cy: px(p[1]), r: 4, 'class': ref ? 'c-dot-ref' : 'c-mark' });
      var q = P(i, 1), c = Math.cos(ang(i)), s = Math.sin(ang(i));
      var anchor = c > 0.2 ? 'start' : c < -0.2 ? 'end' : 'middle';
      var lx = q[0] + (anchor === 'start' ? 10 : anchor === 'end' ? -10 : 0), ly = s < -0.5 ? q[1] - 26 : s > 0.5 ? q[1] + 18 : q[1] - 6;
      var val = ref ? '（参考）' + a[3] + '位' : a[1] + '/' + a[2] + '点';
      g += tag('text', { x: px(lx), y: px(ly), 'text-anchor': anchor, 'class': 'c-axis' },
        tag('tspan', { x: px(lx) }, a[0]) + tag('tspan', { x: px(lx), dy: 16, 'class': 'c-axis-v' }, val));
    });
    put(el, w, h, '点数の内訳。宿にできるか 40点中' + r.pts.seido + '点、災害の心配 20点中' + r.pts.hazard + '点、建物の状態 25点中' + r.pts.state +
      '点、広さ 15点中' + r.pts.area + '点。参考として、県の宿の埋まり方は47都道府県で' + rk.rank + '位（合計点には入りません）。', g);
    el.insertAdjacentHTML('beforeend', '<figcaption class="mchk-radar__cap"><span class="mchk-nw">外側ほど、宿に向いています。</span><span class="mchk-nw">県の埋まり方は参考で、</span><span class="mchk-nw">合計点には入りません。</span></figcaption>');
  }

  // 旅館業と民泊新法の年の売上（うまく運営できた場合）。「難しい」は棒を出さずに言葉で示す
  function drawCmp(el, r, o) {
    var m = money(o, D.adr, false);
    var rows = [['旅館業', '1年中', r.ryokan, m.ryokan[1]], ['民泊新法', '年180日まで', r.minpaku, m.minpaku[1]]];
    var max = Math.max.apply(null, rows.filter(function (x) { return x[2].s !== 'hard'; }).map(function (x) { return x[3]; }).concat([1]));
    var lost = r.ryokan.s !== 'hard' && r.minpaku.s !== 'hard' && o.nGood > 180 ? m.ryokan[1] - m.minpaku[1] : 0;
    el.innerHTML = '<figcaption class="mchk-cmp__cap">年の売上（うまく運営できた場合）</figcaption>' + rows.map(function (x, i) {
      var head = '<p class="mchk-cmp__name">' + x[0] + '<small>' + x[1] + '</small></p>';
      if (x[2].s === 'hard') return '<div class="mchk-cmp__row is-hard">' + head + '<p class="mchk-cmp__hard">難しい</p></div>';
      var ghost = i === 1 && lost > 0 ? '<i class="mchk-cmp__lost" style="width:' + (lost / max * 100) + '%"></i>' : '';
      return '<div class="mchk-cmp__row">' + head + '<div class="mchk-cmp__bar"><div class="mchk-cmp__track"><i style="width:' + (x[3] / max * 100) + '%"></i>' + ghost + '</div>' +
        '<p class="mchk-cmp__val">' + big('年 約', x[3], '万円') + '</p></div></div>';
    }).join('') + (lost > 0 ? '<p class="mchk-cmp__note"><i aria-hidden="true"></i><span>180泊の上限で、約' + lost + '万円少なくなります</span></p>' : '');
    el.setAttribute('aria-label', rows.map(function (x) { return x[0] + '：' + (x[2].s === 'hard' ? '難しい' : '年 約' + x[3] + '万円'); }).join('、') + (lost > 0 ? '。民泊新法は180泊の上限で、約' + lost + '万円少なくなります。' : '。'));
    el.setAttribute('role', 'img');
    return { lost: lost, m: m };
  }

  function drawCharts() {
    if (!last || result.hidden) return;
    var a = last.a, r = last.r, o = last.o, m = last.m;
    var rk = ranking(o.pref);
    drawRadar(out('radar'), r, rk);
    drawRank(out('rank'), rk, o.pref);
    if (last.money) {
      drawMonth(out('month'), m, o);
      drawDonut(out('donut'), m);
      if (a.state !== 'major') drawPay(out('pay'), m);
    }
    last.w = result.clientWidth;
  }
  var rt = null;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { if (last && !result.hidden && result.clientWidth !== last.w) drawCharts(); }, 150);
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
  function render(a, r) {
    var o = occOf(a.place), onlyMinpaku = r.seido === 'minpaku', major = a.state === 'major';
    var m = money(o, D.adr, onlyMinpaku), hasMoney = r.seido !== 'hard';
    last = { a: a, r: r, o: o, m: m, money: hasMoney };
    var law = { ryokan: '旅館業（簡易宿所）で、1年中営業できそうです。', minpaku: '民泊新法なら、届け出られそうです（年180日まで）。',
      unknown: '旅館業と民泊新法のどちらが使えるかは、用途地域で決まります。両方の場合の結果を出しました。',
      consult: '市街化調整区域は、保健所・市町村への事前の相談で決まります。',
      hard: 'この場所では、宿として営業するのは難しそうです。売る・任せるなど、ほかの道を比べるのがおすすめです。' }[r.seido];

    // 要約（3秒で状況がわかる：点数・判定と、年の売上・手元に残る目安・投資回収期間）
    out('score').textContent = r.score;
    out('band').textContent = BAND[r.band];
    out('band').className = 'mchk-score__band is-' + r.band;
    out('meter').style.width = r.score + '%';
    out('verdict').textContent = law;
    result.querySelector('.mchk-kpi').hidden = !hasMoney;
    if (hasMoney) {
      out('kpiSales').innerHTML = big('年 約', m.sales[1], '万円');
      out('kpiKeep').innerHTML = big('年 約', m.keep, '万円');
      out('kpiPay').innerHTML = major || !m.years ? '<span class="is-text">見積のあとで</span>' : span(m.years).replace(/(約|年|より長く)/g, '<small>$1</small>');
      out('kpiNote').textContent = 'うまく運営できた場合（' + o.pref + '・稼働率 約' + Math.round(o.good) + '%・1泊 約' + D.adr + '万円）の目安です。' +
        o.pref + 'の宿の平均の埋まり方なら、年の売上は 約' + m.sales[0] + '万円。' + (onlyMinpaku ? '民泊新法なので年180泊までで計算しました。' : '');
    } else {
      out('kpiNote').textContent = '宿にするのが難しいため、売上の目安は計算していません。';
    }

    // 宿にする2つの方法
    out('law').innerHTML = [['旅館業の許可がとれた場合', '1年中営業できる（簡易宿所）', r.ryokan],
                            ['民泊新法で届け出た場合', '届出で始められる。年180日まで（住宅宿泊事業）', r.minpaku]].map(function (x) {
      return '<li class="mchk-law__item is-' + x[2].s + '"><span class="mchk-law__mark" aria-hidden="true">' + MARK[x[2].s] + '</span>' +
        '<div><p class="mchk-law__name">' + x[0] + '<small>' + x[1] + '</small></p><p class="mchk-law__res">' + x[2].t + '</p>' +
        '<p class="mchk-law__note">' + x[2].n + '</p></div></li>';
    }).join('');
    var c = drawCmp(out('cmp'), r, o);
    out('lawTitle').textContent = r.seido === 'hard' ? 'この場所で宿にするのは、難しそうです'
      : r.ryokan.s === 'hard' ? '民泊新法で、宿にする道があります'
      : r.minpaku.s === 'hard' ? '旅館業で、宿にする道があります'
      : c.lost > 0 ? '旅館業なら、年の売上が約' + c.lost + '万円多い計算です'
      : 'どちらの方法でも、売上はほとんど変わりません';

    // お金のグラフ（宿にするのが難しいときは出さない）
    ['.mchk-month', '.mchk-money'].forEach(function (s) { result.querySelector(s).hidden = !hasMoney; });
    if (hasMoney) {
      var mi = m.mSales.indexOf(Math.max.apply(null, m.mSales)), lo = m.mSales.indexOf(Math.min.apply(null, m.mSales));
      out('monthTitle').textContent = '売上の山は' + (mi + 1) + '月、谷は' + (lo + 1) + '月です';
      var noLine = noCompare(m);
      out('monthSrc').textContent = '棒はうまく運営できた場合（年 約' + r10(m.nights[1]) + '泊）' + (noLine ? '。' : '、線は' + o.pref + 'の宿の平均の埋まり方（年 約' + r10(m.nights[0]) + '泊）。') +
        '月ごとの埋まり方は観光庁の統計（' + D.year + '年）。' + (onlyMinpaku ? '民泊新法の180泊の上限に合わせて減らしています。' : '') + (noLine ? '県の平均の埋まり方でも180泊近くまで埋まるため、比べる線は出していません。' : '');
      out('monthTable').innerHTML = '<table><thead><tr><th>月</th><th>売上</th><th>手元に残る額</th><th>県の平均なら</th></tr></thead><tbody>' +
        m.mSales.map(function (s, i) { return '<tr><td>' + (i + 1) + '月</td><td>約' + man(s) + '</td><td>約' + man(m.mKeep[i]) + '</td><td>約' + man(m.mAvg[i]) + '</td></tr>'; }).join('') +
        '</tbody></table>';
      out('whereTitle').textContent = '売上の約' + D.margin + '%が、手元に残ります';
      if (major) {
        out('payTitle').textContent = 'はじめにかかる費用は、見積のあとに計算します';
        out('pay').innerHTML = '<p class="mchk-plot__empty">大きな修理が必要なときは、費用が事例の範囲を超えることがあります。現地を見て、修理の見積と回収の見通しを一緒に計算します。</p>';
        out('paySrc').textContent = '';
      } else {
        out('payTitle').textContent = span(m.years) + 'で、はじめの費用を回収する計算です';
        out('paySrc').textContent = 'はじめにかかる費用 約' + D.cost[0] + '万〜' + D.cost[1] + '万円（オーナーの事例。下田の宿は、改修 約410万円＋家具・家電・備品 約240万円）に、手元に残る目安 年 約' + m.keep + '万円を毎年足した累計です。';
      }
    }

    // 47都道府県の中での位置
    var rk = ranking(o.pref);
    out('rankTitle').textContent = o.pref + 'の宿の埋まり方は、47都道府県で' + rk.rank + '位';
    out('rankSrc').textContent = '簡易宿所の客室稼働率（' + D.year + '年・観光庁の統計）。横の線は全国の値 ' + rk.nat + '%。';

    // わかったこと／まだわからないこと
    var haz = { none: 'ハザードマップで、浸水・土砂災害などの色が付いていません。', colored: '浸水・土砂災害などの色が付いている場所です。', unknown: 'ハザードマップは、まだ確かめていません。' }[a.hazard];
    out('found').innerHTML = [law, haz, '間取りは「' + L('area', a.area) + '」、状態は「' + L('state', a.state) + '」の' + L('type', a.type) + 'です。'].map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('');
    var unk = ['建物の傷みと、直すのにかかる費用（現地を見ないとわかりません）', '市町村の決まり（営業できる日数など）と、保健所・消防への事前の相談', 'その場所で1泊いくらにできるか、どれくらい予約が入るか'];
    if (a.zone === 'unknown') unk.unshift('用途地域（旅館業と民泊新法のどちらが使えるかが決まります）。私たちが無料で調べます');
    if (a.type === 'condo') unk.push('マンションの管理規約');
    out('unknown').innerHTML = unk.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('');

    // ご相談（診断の答えをメッセージ欄に入れて渡す）
    var memo = ['【1分診断の結果】'].concat(D.order.map(function (k) { return '・' + D.short[k] + '：' + L(k, a[k]); }))
      .concat(['・点数：' + r.score + '点（' + BAND[r.band] + '）']).join('\n');
    var card = function (k, isMain) {
      var p = D.plans[k];
      return '<article class="mchk-plan' + (isMain ? ' is-main' : '') + '">' +
        (isMain ? '<p class="mchk-plan__tag">おすすめ</p>' : '') +
        '<p class="mchk-plan__who">' + esc(p.who) + '</p><h3 class="mchk-plan__name">' + esc(p.name) + '</h3>' +
        '<p class="mchk-plan__text">' + esc(p.title) + '</p>' +
        '<div class="mchk-plan__btns"><a href="' + esc(planHref(k, memo)) + '" class="mbtn' + (isMain ? '' : ' mbtn--sub') + '" data-cta="minpaku-check-' + k + '">この内容で無料相談する</a>' +
        '<a href="' + esc(p.href) + '" class="mchk-plan__more">プランを見る</a></div></article>';
    };
    var topCta = out('topCta');
    topCta.href = planHref(r.primary[0], memo);
    topCta.setAttribute('data-cta', 'minpaku-check-top-' + r.primary[0]);
    // 中央揃えの文は、「、」「。」の区切りでだけ折る（docs/design-guide.md 3章）
    out('plead').innerHTML = (r.band === 'low' ? ['宿に向かない場合も、', '売る・任せるなど、', 'ほかの道をご相談いただけます。', '診断の答えは、', 'フォームに入れてお渡しします。'] : ['ご相談のフォームに、', '診断の答えを入れてお渡しします。'])
      .map(function (t) { return '<span class="mchk-nw">' + t + '</span>'; }).join('');
    out('plans').className = 'mchk-plans__list is-' + (r.primary.length + r.secondary.length);
    out('plans').innerHTML = r.primary.map(function (k) { return card(k, true); }).join('') + r.secondary.map(function (k) { return card(k, false); }).join('');
    out('shareMsg').textContent = '';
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
