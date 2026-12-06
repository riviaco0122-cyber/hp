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

  window.AkiTool = { esc: esc, segs: segs, clauses: clauses, svg: svg, MARK: MARK, sender: sender, site: site, wizard: wizard, toResult: toResult };
})();
