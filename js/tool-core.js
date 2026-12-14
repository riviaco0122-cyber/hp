/**
 * アキヤドの診断（media/minpaku-check.html・yado-check.html・property-check.html）で共通の部品。
 * 各診断の JS より先に読む（tools/build_parts/media_check.py の tool_scripts()）。window.AkiTool に置く。
 *  - wizard(): 1画面に1問の質問（戻る・進み具合・選んだら次へ・数字の入力）と、GA4 の tool_start / tool_step
 *  - site(): 物件が旅館業・民泊新法で営業できそうかの判定と、100点満点の目安（仕様 docs/tools/minpaku-check.md 3-1・3-2）
 *  - 文字の部品（esc・segs・clauses）と、判定の印（図形。docs/design-guide.md 6章）
 */
(function () {
  'use strict';
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  // 「|」は改行してよい位置。区切りごとに折れないまとまりにする（狭い列で語の途中で折らない）
  var segs = function (t) { return String(t).split('|').map(function (s) { return '<span class="mchk-nw">' + esc(s) + '</span>'; }).join(''); };
  // 見出しは「、」の後ろでだけ折る
  var clauses = function (t) { return segs(String(t).replace(/、/g, '、|')); };
  var svg = function (d) { return '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; };
  var MARK = { ok: svg('<circle cx="10" cy="10" r="7"/>'), consult: svg('<path d="M10 3.5 17 16H3z"/>'), hold: svg('<circle cx="10" cy="10" r="7" stroke-dasharray="3 3"/>'), hard: svg('<path d="M4.5 4.5l11 11M15.5 4.5l-11 11"/>') };

  // GA4：どの診断かは tool_name で分ける（minpaku-check・yado-check・property-check）。gtag があるときだけ送る
  var sender = function (toolName) {
    return function (name, params) {
      if (typeof window.gtag !== 'function') return;
      params = params || {};
      params.tool_name = toolName;
      window.gtag('event', name, params);
    };
  };

  // ------------------------------------------------------------ 営業できそうかと、宿としての目安の点数（仕様 minpaku-check.md 3-1・3-2）
  // a: type（house 一戸建て／condo マンションの1室／bldg 一棟の建物）・zone・hazard・state・area
  function site(a) {
    var condo = a.type === 'condo', z = a.zone;
    var ryokan, minpaku;
    var C = function (n) { return { s: 'consult', t: '個別の相談が必要', n: n }; };
    var big = a.area === 'gt200' ? '約200㎡より広い建物は、建物の用途を変える手続き（確認申請）が要ります。' : '';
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
    return { ryokan: ryokan, minpaku: minpaku, seido: seido, pts: pts, score: score, band: score >= 70 ? 'high' : score >= 45 ? 'mid' : 'low' };
  }

  // ------------------------------------------------------------ 1画面に1問の質問
  // opts: send（GA4）、onFinish（最後の「結果を見る」）、onReset（「はじめからやり直す」）
  function wizard(root, opts) {
    var steps = root.querySelectorAll('.mchk__step');
    var form = root.querySelector('.mchk__form');
    var back = root.querySelector('.mchk__back');
    var next = root.querySelector('.mchk__next');
    var count = root.querySelector('.mchk__count b');
    var bar = root.querySelector('.mchk__progress');
    var N = steps.length, cur = 1, started = false, pointer = false;

    // 数字の欄（.mchk__num）は、決まりの範囲の数字か「わからない」で答えたことにする
    var numDone = function (g) {
      var unk = g.querySelector('.mchk__unk input'), inp = g.querySelector('input[type="number"]');
      return (unk && unk.checked) || (inp.value !== '' && inp.checkValidity());
    };
    var stepDone = function (n) {
      return Array.prototype.every.call(steps[n - 1].querySelectorAll('.mchk__group'), function (g) {
        if (g.classList.contains('mchk__num')) return numDone(g);
        var sel = g.querySelector('select');
        return sel ? !!sel.value : !!g.querySelector('input:checked');
      });
    };
    var answers = function () {
      var a = {};
      form.querySelectorAll('input[type="radio"]:checked, select').forEach(function (i) { if (i.value) a[i.name] = i.value; });
      form.querySelectorAll('.mchk__num').forEach(function (g) {
        var inp = g.querySelector('input[type="number"]'), unk = g.querySelector('.mchk__unk input');
        a[inp.name] = unk && unk.checked ? 'unknown' : inp.value;
      });
      return a;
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
    var scrollTop = function () {
      var r = root.getBoundingClientRect();
      if (r.top < 0) window.scrollTo({ top: window.scrollY + r.top - 140, behavior: 'smooth' });
    };
    function go() {
      if (!stepDone(cur)) return;
      opts.send('tool_step', { step: cur });
      if (cur < N) { show(cur + 1); scrollTop(); }
      else opts.onFinish(answers(), false);
    }
    var touch = function () { if (!started) { started = true; opts.send('tool_start'); } };

    root.addEventListener('pointerdown', function () { pointer = true; });
    root.addEventListener('keydown', function () { pointer = false; });
    form.addEventListener('change', function (ev) {
      touch();
      // 「わからない」を選んだら数字の欄を空けて止める（外したら、また入れられる）
      if (ev.target.closest && ev.target.closest('.mchk__unk')) {
        var inp = ev.target.closest('.mchk__num').querySelector('input[type="number"]');
        inp.disabled = ev.target.checked;
        if (ev.target.checked) inp.value = '';
      }
      next.disabled = !stepDone(cur);
      // 指やマウスで選んだときは、1つだけ聞く画面なら次へ進む（キーボードの矢印では進めない。「次へ」で進む）
      var multi = steps[cur - 1].getAttribute('data-multi') === '1';
      var pick = ev.target.type === 'radio' || ev.target.tagName === 'SELECT';
      if (pointer && pick && (!multi || stepDone(cur))) setTimeout(go, 220);
    });
    form.addEventListener('input', function (ev) { if (ev.target.type === 'number') { touch(); next.disabled = !stepDone(cur); } });
    form.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' && ev.target.type === 'number') { ev.preventDefault(); go(); } });
    next.addEventListener('click', go);
    back.addEventListener('click', function () { if (cur > 1) show(cur - 1); });
    var retry = root.querySelector('.mchk__retry');
    if (retry) retry.addEventListener('click', function () {
      form.reset();
      form.querySelectorAll('.mchk__num input[type="number"]').forEach(function (i) { i.disabled = false; });
      opts.onReset();
      show(1); scrollTop();
    });
    return { show: show, answers: answers, N: N, setCur: function (n) { cur = n; } };
  }

  // 結果の見出しを、固定のヘッダーのすぐ下に出す
  var headerOffset = function () { var v = parseFloat(getComputedStyle(document.body).getPropertyValue('--header-h')); return (isNaN(v) ? 100 : v) + 8; };
  var toResult = function (result, smooth) {
    var t = result.querySelector('.mchk-res__title');
    if (t) t.focus({ preventScroll: true });
    window.scrollTo({ top: window.scrollY + result.getBoundingClientRect().top - headerOffset(), behavior: smooth ? 'smooth' : 'auto' });
  };


  // ------------------------------------------------------------ 売上の試算とグラフ（民泊できる？1分診断・物件の宿向き診断で共通）
  // D は各診断の #mchk-data（occ・base・occAvg・margin・cost・year を使う）。result は結果の枠（ツールチップを付ける）。
  // 「うまく運営できた場合」と県の平均の2つの場合で、売上を出す（line＝県の平均の折れ線を描くか）
  function charts(D, result) {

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
    var yGrid = function (g, L0, R0, w, y, ymax, step, fmt) {
      for (var v = 0; v <= ymax + 0.01; v += step) {
        g += tag('line', { x1: L0, x2: w - R0, y1: px(y(v)), y2: px(y(v)), 'class': v === 0 ? 'c-base' : 'c-grid' }) +
          tag('text', { x: L0 - 6, y: px(y(v) + 4), 'class': 'c-tick', 'text-anchor': 'end' }, v === 0 ? '0' : fmt(v));
      }
      return g;
    };


    // 月ごとの売上（棒＝うまく運営できた場合。手元に残る額と運営費の積み上げ）と、県の平均の埋まり方での売上（折れ線）。
    // m.noKeep のときは、手元に残る額を分けない（物件の宿向き診断：買い手の運営の形で変わるので、売上だけを1色で描く。mKeep＝mSales で渡す）
    function drawMonth(el, m, o, line) {
      var w = el.clientWidth, sp = isSp(w), h = sp ? 220 : 260;
      // 民泊新法だけで、県の平均でも180泊近くまで埋まるときは、2つの場合がほぼ同じ泊数になり比べる意味がないので、折れ線を出さない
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
          'data-tip': (i + 1) + '月\n売上 約' + man(s) + (m.noKeep ? '' : '（手元に 約' + man(k) + '）') + (line ? '\n県の平均なら 約' + man(m.mAvg[i]) : '') });
      });
      if (line) g += tag('polyline', { points: pts.join(' '), 'class': 'c-line' });
      if (line) pts.forEach(function (p) { var q = p.split(','); g += tag('circle', { cx: q[0], cy: q[1], r: 3.5, 'class': 'c-dot' }); });
      // 数字は山の月だけに添える（全部の棒に数字を付けない）
      var pcx = L0 + band * (peak + 0.5);
      g += tag('text', { x: px(Math.min(w - R0 - 2, Math.max(L0 + 14, pcx))), y: px(y(m.mSales[peak]) - 7), 'class': 'c-val', 'text-anchor': pcx > w - 30 ? 'end' : 'middle' },
        '約' + Math.round(m.mSales[peak]) + '万');
      put(el, w, h, o.pref + 'の月ごとの売上の目安（うまく運営できた場合）。' + m.mSales.map(function (s, i) {
        return (i + 1) + '月 約' + Math.round(s) + '万円' + (m.noKeep ? '' : '（手元に約' + Math.round(m.mKeep[i]) + '万円）');
      }).join('、') + '。' + (line ? '県の平均の埋まり方なら、' + m.mAvg.map(function (s, i) { return (i + 1) + '月 約' + Math.round(s) + '万円'; }).join('、') + '。' : ''), g + hits);
      var li = result.querySelector('.mchk-legend .is-line');
      if (li) li.parentNode.hidden = !line;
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
    return { DAYS: DAYS, r10: r10, occOf: occOf, money: money, man: man, tag: tag, px: px, niceStep: niceStep, colPath: colPath,
             put: put, isSp: isSp, yGrid: yGrid, drawMonth: drawMonth, drawOcc: drawOcc };
  }
  // ------------------------------------------------------------ 診断の記録（仕様 docs/tools/diagnosis-log.md）
  // 結果を出したとき、答えと結果を、名前・連絡先なしで Apps Script（tools/forms/Code.gs）に送り、スプレッドシートの「診断の記録」に1行残す。
  // 同じ端末の最近の診断ID（localStorage の aki_diag）は、相談フォームを送るときに一緒に届き（js/main.js）、その行に「相談」が付く。
  // 送り先はフォームと同じ URL（tools/build_parts のフォームの action と一致させる）
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbx-SeTX9iRu6f45DUkCBj28vYeyQZnXH-958CJ6XYU0y7Ie1Pn1hDV1ahcyxWaBX3Uc/exec';
  var store = function (k, v) {
    try { if (v === undefined) return window.localStorage.getItem(k); window.localStorage.setItem(k, v); } catch (e) {}
    return null;
  };
  var rid = function () {
    var c = 'abcdefghjkmnpqrstuvwxyz23456789', s = '';
    for (var i = 0; i < 8; i++) s += c.charAt(Math.floor(Math.random() * c.length));
    return s;
  };
  var visitor = function () {
    var v = store('aki_vid');
    if (!/^V[a-z0-9]{8}$/.test(v || '')) { v = 'V' + rid(); store('aki_vid', v); }
    return v;
  };
  var post = function (fields) {
    var body = JSON.stringify({ fields: fields });
    try { if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, body)) return; } catch (e) {}
    try { fetch(ENDPOINT, { method: 'POST', mode: 'no-cors', keepalive: true, body: body }); } catch (e) {}
  };
  // くわしい結果を開いた人の名前とメール（次の診断からは聞かずに開き、結果を同じ人に結びつける）
  var lead = function () {
    try {
      var l = JSON.parse(store('aki_lead') || 'null');
      return l && String(l.name || '').trim() && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(l.email || '') ? l : null;
    } catch (e) { return null; }
  };
  var lastRec = null;
  var withLead = function (rec, l) {
    var f = {}; Object.keys(rec).forEach(function (k) { f[k] = rec[k]; });
    f._form = 'diagnosis_lead'; f.name = l.name; f.email = l.email; f.privacy_agree = '同意する';
    return f;
  };
  // 結果を出したときに呼ぶ。名前とメールがわかっている人は1回の送信で結びつけ、くわしい結果を開く
  var record = function (toolName, memo, summary) {
    var d = new Date(), id = 'D' + String(d.getFullYear()).slice(2) + ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2) + '-' + rid();
    store('aki_diag', JSON.stringify({ id: id, t: d.getTime() }));
    var from = window.URLSearchParams ? new URLSearchParams(location.search).get('from') || '' : '';
    var ref = '';
    try { ref = document.referrer ? new URL(document.referrer) : ''; ref = !ref ? '' : ref.host === location.host ? ref.pathname : ref.host; } catch (e) { ref = ''; }
    lastRec = {
      _form: 'diagnosis', tool: toolName, diag_id: id, visitor_id: visitor(), memo: memo, summary: summary || '',
      from: [from, ref].filter(Boolean).join(' / '), device: window.innerWidth < 768 ? 'スマホ' : 'PC', host: location.host,
      page: location.origin + location.pathname
    };
    var l = lead();
    post(l ? withLead(lastRec, l) : lastRec);
    if (gate) gate.update(l);
    return id;
  };

  // ------------------------------------------------------------ くわしい結果の入口（仕様 docs/tools/diagnosis-log.md 4章）
  // [data-gate]（build の tool_gate()）より後ろの節を包み、名前とメールを入れるまでぼかして触れないようにする
  var gate = (function () {
    var g = document.querySelector('[data-gate]');
    if (!g) return null;
    var lock = document.createElement('div');
    lock.className = 'mchk-lock';
    while (g.nextElementSibling) lock.appendChild(g.nextElementSibling);
    g.parentNode.appendChild(lock);
    var form = g.querySelector('form'), err = g.querySelector('.mchk-gate__err'), done = g.querySelector('.mchk-gate__done'),
      lead0 = g.querySelector('.mchk-gate__lead'), title = g.querySelector('.mchk-gate__title');
    var setOpen = function (l) {
      var open = !!l;
      g.classList.toggle('is-open', open);
      lock.classList.toggle('is-open', open);
      lock.inert = !open;
      if (open) lock.removeAttribute('aria-hidden'); else lock.setAttribute('aria-hidden', 'true');
      form.hidden = open; lead0.hidden = open; title.hidden = open; done.hidden = !open;
      if (open) done.textContent = 'くわしい結果を開きました。同じ内容を ' + l.email + ' にお送りします。';
    };
    setOpen(null);
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var el = form.elements, name = String(el.name.value || '').trim(), email = String(el.email.value || '').trim();
      var msg = !name ? 'お名前を入れてください。' : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) ? 'メールアドレスを確かめてください。' :
        !el.privacy_agree.checked ? 'プライバシーポリシーへの同意にチェックを入れてください。' : '';
      err.hidden = !msg; err.textContent = msg;
      if (msg || !lastRec) return;
      var l = { name: name, email: email };
      store('aki_lead', JSON.stringify(l));
      post(withLead(lastRec, l));
      if (typeof window.gtag === 'function') window.gtag('event', 'tool_unlock', { tool_name: lastRec.tool });
      setOpen(l);
      var first = lock.querySelector('h2, h3');
      if (first) { first.setAttribute('tabindex', '-1'); first.focus({ preventScroll: true }); }
      lock.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    return { update: setOpen };
  })();

  window.AkiTool = { esc: esc, segs: segs, clauses: clauses, svg: svg, MARK: MARK, sender: sender, site: site, wizard: wizard, toResult: toResult, charts: charts, record: record };
})();
