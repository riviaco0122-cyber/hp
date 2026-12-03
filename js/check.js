/**
 * アキヤド：民泊できる？1分診断（media/minpaku-check.html だけで読む）
 * 仕様は docs/tools/minpaku-check.md。判定の計算は judge() にまとめ、表示は render() が行う。
 * 計測（GA4）: tool_start（1問目に答えた）・tool_step（step 番号）・tool_complete（score_band・route）。gtag があるときだけ送る。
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
    var big = a.area === 'gt200' ? 'とても大きい家は、建物の用途を変える手続き（確認申請）が要ります。' : '';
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
    return { pref: pref, avg: avg, all: o.all, good: good, monthly: mAvg, nAvg: nights(mAvg), nGood: nights(mGood) };
  }
  // 1泊の料金 adr（万円）で、売上・手元に残る目安・回収の年数を出す。民泊新法は年180泊まで
  function money(o, adr, minpakuOnly) {
    var cap = function (n) { return minpakuOnly ? Math.min(180, n) : n; };
    var sales = [cap(o.nAvg) * adr, cap(o.nGood) * adr];
    var keep = sales[1] * D.margin / 100;
    return { sales: sales.map(r10), keep: r10(keep),
             years: keep > 0 ? D.cost.map(function (c) { return Math.round(c / keep * 2) / 2; }) : null,
             ryokan: [o.nAvg * adr, o.nGood * adr].map(r10), minpaku: [Math.min(180, o.nAvg) * adr, Math.min(180, o.nGood) * adr].map(r10) };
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
    adrIn.value = D.adr;
    result.hidden = true; panel.hidden = false; root.classList.remove('is-done'); show(1); scrollTop();
  });

  // ------------------------------------------------------------ 結果
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var L = function (name, v) { return D.labels[name][v]; };
  function finish() {
    var a = answers(), r = judge(a);
    render(a, r);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    result.querySelector('.mchk-res__title').focus({ preventScroll: true });
    scrollTop();
    send('tool_complete', { score_band: r.band, route: r.primary.join('+'), score: r.score });
  }
  var BAND = { high: '宿として有望', mid: '条件しだいで有望', low: '宿以外の道も比べたい' };
  // 判定の印は文字ではなく図形で描く（docs/design-guide.md 6章）
  var svg = function (d) { return '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>'; };
  var MARK = { ok: svg('<circle cx="10" cy="10" r="7"/>'), consult: svg('<path d="M10 3.5 17 16H3z"/>'), hold: svg('<circle cx="10" cy="10" r="7" stroke-dasharray="3 3"/>'), hard: svg('<path d="M4.5 4.5l11 11M15.5 4.5l-11 11"/>') };
  var last = null, adrIn = result.querySelector('[data-out="adr"]');
  var yen = function (y) { return y[0] === y[1] ? '年 約' + y[1] + '万円' : '年 約' + y[0] + '万〜' + y[1] + '万円'; };
  function drawChart(o) {
    out('chartTitle').textContent = o.pref + 'の宿、泊まりが入った日の割合（' + D.year + '年）';
    out('chartAvg').textContent = '年の平均 ' + o.avg + '%';
    out('chart').querySelector('.mchk-bars').style.setProperty('--avg', o.avg);
    var top = Math.max.apply(null, o.monthly.concat([o.avg]));
    var scale = top > 0 ? 100 / Math.max(top, 40) : 1;  // 低い県でも棒が見えるよう、縦の目盛りを合わせる（上は40%以上）
    out('chart').querySelector('.mchk-bars').style.setProperty('--k', scale);
    out('bars').innerHTML = o.monthly.map(function (v, i) {
      return '<li class="mchk-bars__item" style="--v:' + v + '"><span class="mchk-bars__v">' + Math.round(v) + '</span>' +
        '<span class="mchk-bars__bar"></span><span class="mchk-bars__m">' + (i + 1) + '月</span></li>';
    }).join('');
    out('chart').setAttribute('role', 'img');
    out('chart').setAttribute('aria-label', o.pref + 'の簡易宿所の月別の客室稼働率。' + o.monthly.map(function (v, i) { return (i + 1) + '月 ' + v + '%'; }).join('、') + '。年の平均は' + o.avg + '%。');
  }
  // 1泊の料金を動かすたびに、売上の数字だけを計算し直す
  var span = function (y) {
    var f = function (v) { return Math.max(0.5, v); };
    return y[1] > 20 ? '20年より長く' : f(y[0]) === f(y[1]) ? '約' + f(y[1]) + '年' : '約' + f(y[0]) + '〜' + f(y[1]) + '年';
  };
  function renderMoney() {
    if (!last) return;
    var a = last.a, r = last.r, o = last.o, adr = parseFloat(adrIn.value) || D.adr;
    var onlyMinpaku = r.seido === 'minpaku';
    var m = money(o, adr, onlyMinpaku);
    out('adrVal').textContent = adr.toFixed(1) + '万円';
    out('law').querySelectorAll('[data-yen]').forEach(function (el) { el.textContent = yen(m[el.getAttribute('data-yen')]); });
    out('nights').innerHTML = '<small>年 約</small>' + r10(onlyMinpaku ? Math.min(180, o.nGood) : o.nGood) + '<small>泊</small>';
    out('nightsNote').textContent = 'うまく運営できた場合（稼働率 約' + Math.round(o.good) + '%）。' + o.pref + 'の簡易宿所の平均なら 年 約' + r10(onlyMinpaku ? Math.min(180, o.nAvg) : o.nAvg) + '泊' + (onlyMinpaku ? '。民泊新法なので180泊まで' : '');
    out('sales').innerHTML = '<small>年 約</small>' + m.sales[1] + '万<small>円</small>';
    out('salesNote').textContent = '平均の埋まり方なら 年 約' + m.sales[0] + '万円。オーナーの事例は 月 約' + D.caseMonthly[0] + '万〜' + D.caseMonthly[1] + '万円';
    out('keep').innerHTML = '<small>年 約</small>' + m.keep + '万<small>円</small>';
    out('cost').innerHTML = a.state === 'major'
      ? '<dt>はじめにかかる費用</dt><dd class="is-text">見積が必要</dd><p>大きな修繕は、事例の範囲を超えることがあります</p>'
      : '<dt>はじめにかかる費用と、取り戻すまでの年数</dt><dd><small>約</small>' + D.cost[0] + '万〜' + D.cost[1] + '万<small>円</small></dd><p>' +
        (m.years ? 'うまく運営できた場合の手元に残る目安で割ると、' + span(m.years) + 'で取り戻す計算です。' : '') +
        '費用はオーナーの事例（下田の宿は、改修 約410万円＋家具・家電・備品 約240万円）</p>';
    var n180 = out('note180');
    n180.hidden = r.minpaku.s === 'hard';
    n180.textContent = o.nGood >= 180
      ? '民泊新法は年180日までです。' + o.pref + 'でうまく運営できると年 約' + r10(o.nGood) + '泊入る計算です。民泊新法では180泊で頭打ちになるため、売上は旅館業なら 年 約' + m.ryokan[1] + '万円、民泊新法なら 年 約' + m.minpaku[1] + '万円です（うまく運営できた場合）。'
      : '民泊新法は年180日までですが、' + o.pref + 'では、うまく運営できても年 約' + r10(o.nGood) + '泊の計算です。180日の上限には届かないので、民泊新法でも売上はほとんど変わりません。';
  }
  adrIn.addEventListener('input', renderMoney);
  function render(a, r) {
    out('score').textContent = r.score;
    out('band').textContent = BAND[r.band];
    out('band').className = 'mchk-score__band is-' + r.band;
    out('meter').style.width = r.score + '%';
    out('break').innerHTML = [['宿にできるか', r.pts.seido, 40], ['災害', r.pts.hazard, 20], ['建物の状態', r.pts.state, 25], ['広さ', r.pts.area, 15]].map(function (x) {
      return '<li><span>' + x[0] + '</span><i style="--p:' + (x[1] / x[2] * 100) + '%" aria-hidden="true"></i><b>' + x[1] + '<small>/' + x[2] + '</small></b></li>';
    }).join('');
    out('law').innerHTML = [['旅館業の許可がとれた場合', '1年中営業できる（簡易宿所）', r.ryokan, 'ryokan'],
                            ['民泊新法で届け出た場合', '届出で始められる。年180日まで（住宅宿泊事業）', r.minpaku, 'minpaku']].map(function (x) {
      return '<li class="mchk-law__item is-' + x[2].s + '"><span class="mchk-law__mark" aria-hidden="true">' + MARK[x[2].s] + '</span>' +
        '<div><p class="mchk-law__name">' + x[0] + '<small>' + x[1] + '</small></p><p class="mchk-law__res">' + x[2].t + '</p>' +
        (x[2].s === 'hard' ? '' : '<p class="mchk-law__yen">売上の目安 <b data-yen="' + x[3] + '"></b></p>') +
        '<p class="mchk-law__note">' + x[2].n + '</p></div></li>';
    }).join('');
    var o = occOf(a.place);
    last = { a: a, r: r, o: o };
    drawChart(o);
    out('place').textContent = '稼働率は、観光庁「宿泊旅行統計調査」' + D.year + '年の' + o.pref + 'の数字（簡易宿所の平均 ' + o.avg + '%、すべての宿 ' + o.all +
      '%）と、創業メンバーが下田で開業した宿の1年目（約' + D.occAvg + '%）から計算しています。' + (o.pref === D.base ? '' : 'うまく運営できた場合は、下田の宿の稼働率を、' + o.pref + 'と' + D.base + 'の宿の埋まり方の差で調整しています。');
    renderMoney();
    var law = { ryokan: '旅館業（簡易宿所）で、通年で営業できそうです。', minpaku: '民泊新法なら、届出できそうです（年180日まで）。',
      unknown: '旅館業と民泊新法のどちらが使えるかは、用途地域で決まります。両方の場合の結果を出しました。',
      consult: '市街化調整区域は、保健所・市町村への事前の相談で決まります。',
      hard: 'この場所では、宿として営業するのは難しそうです。売る・任せるなど、ほかの道を比べるのがおすすめです。' }[r.seido];
    var haz = { none: 'ハザードマップで、浸水・土砂災害などの色が付いていません。', colored: '浸水・土砂災害などの色が付いている場所です。', unknown: 'ハザードマップは、まだ確かめていません。' }[a.hazard];
    out('found').innerHTML = [law, haz, '広さは「' + L('area', a.area) + '」、状態は「' + L('state', a.state) + '」の' + L('type', a.type) + 'です。'].map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('');
    var unk = ['建物の傷みと、直すのにかかる費用（現地を見ないとわかりません）', '市町村の決まり（営業できる日数など）と、保健所・消防への事前の相談', 'その場所で1泊いくらにできるか、どれくらい予約が入るか'];
    if (a.zone === 'unknown') unk.unshift('用途地域（旅館業と民泊新法のどちらが使えるかが決まります）。私たちが無料で調べます');
    if (a.type === 'condo') unk.push('マンションの管理規約');
    out('unknown').innerHTML = unk.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('');

    var memo = ['【1分診断の結果】'].concat(D.order.map(function (k) { return '・' + D.short[k] + '：' + L(k, a[k]); }))
      .concat(['・点数：' + r.score + '点（' + BAND[r.band] + '）']).join('\n');
    var card = function (k, big) {
      var p = D.plans[k];
      var href = 'contact.html?category=' + k + '&from=minpaku-check&memo=' + encodeURIComponent(memo);
      return '<article class="mchk-plan' + (big ? ' is-main' : '') + '">' +
        (big ? '<p class="mchk-plan__tag">おすすめ</p>' : '') +
        '<p class="mchk-plan__who">' + esc(p.who) + '</p><h3 class="mchk-plan__name">' + esc(p.name) + '</h3>' +
        '<p class="mchk-plan__text">' + esc(p.title) + '</p>' +
        '<div class="mchk-plan__btns"><a href="' + esc(href) + '" class="mbtn' + (big ? '' : ' mbtn--sub') + '" data-cta="minpaku-check-' + k + '">この内容で無料相談する</a>' +
        '<a href="' + esc(p.href) + '" class="mchk-plan__more">プランを見る</a></div></article>';
    };
    // 中央揃えの文は、「、」「。」の区切りでだけ折る（docs/design-guide.md 3章）
    out('plead').innerHTML = (r.band === 'low' ? ['宿に向かない場合も、', '売る・任せるなど、', 'ほかの道をご相談いただけます。', '診断の答えは、', 'フォームに入れてお渡しします。'] : ['ご相談のフォームに、', '診断の答えを入れてお渡しします。'])
      .map(function (t) { return '<span class="mchk-nw">' + t + '</span>'; }).join('');
    out('plans').className = 'mchk-plans__list is-' + (r.primary.length + r.secondary.length);
    out('plans').innerHTML = r.primary.map(function (k) { return card(k, true); }).join('') + r.secondary.map(function (k) { return card(k, false); }).join('');
  }

  root.classList.add('is-ready');
  show(1, true); // ページを開いた直後は、質問にフォーカスを移さない
})();
