/**
 * アキヤド：不動産会社様向け 物件の宿向き診断（media/property-check.html だけで読む。js/tool-core.js のあと）
 * 仕様は docs/tools/property-check.md。営業できそうかと点数は、民泊できる？1分診断と同じ判定（AkiTool.site()）。
 * 売上の試算とグラフも1分診断と同じ（AkiTool.charts()）。1室あたりの売上 × 貸す部屋の数で、物件全体の売上を出し、価格から表面利回りを出す。
 * 1泊の料金・部屋の数・価格は、結果の画面で変えて計算し直せる（読み手は物件のプロなので、前提を自分の見立てに合わせられるようにする）。
 * 結果から、協業のページの「物件の情報を送る」フォームへ、答えを ?memo= と項目（p_*）で渡す。
 * 計測（GA4）: tool_start・tool_step・tool_complete（tool_name=property-check。score_band・seido・sales）・tool_sim（前提を変えた）。
 */
(function () {
  'use strict';
  var root = document.getElementById('mchk');
  var dataEl = document.getElementById('mchk-data');
  if (!root || !dataEl || !window.AkiTool) return;
  var T = window.AkiTool, esc = T.esc, clauses = T.clauses, MARK = T.MARK;
  var D = JSON.parse(dataEl.textContent);
  var panel = document.getElementById('mchk-panel');
  var result = document.getElementById('mchk-result');
  var send = T.sender('property-check');
  var memoNow = '';  // 結果の答え（診断の記録 T.record に渡す。render で作る）
  var C = T.charts(D, result), man = C.man, r10 = C.r10;
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var label = function (k, v) { return D.labels[k] && D.labels[k][v] ? D.labels[k][v] : v; };
  var pct = function (v) { return (Math.round(v * 10) / 10).toLocaleString('ja-JP'); };
  var num = function (v) { var x = parseFloat(v); return isNaN(x) || x <= 0 ? null : x; };
  var fmt = function (v) { return Math.round(v).toLocaleString('ja-JP'); };
  var sim = result.querySelector('.mtool-sim');
  var last = null;

  var W = T.wizard(root, {
    send: send,
    onFinish: function (a) { finish(a); },
    onReset: function () { result.hidden = true; panel.hidden = false; root.classList.remove('is-done'); }
  });
  function finish(a) {
    var r = T.site(a);
    var p = { adr: D.adr, rooms: Math.max(1, Math.round(num(a.rooms) || 1)), price: num(a.price) };
    sim.adr.value = Math.round(p.adr * 10000); sim.rooms.value = p.rooms; sim.price.value = p.price || '';
    last = { a: a, r: r, p: p };
    render(a, r);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    drawCharts();
    T.toResult(result, true);
    send('tool_complete', { score_band: r.band, seido: r.seido, sales: a.sales, score: r.score });
    T.record('property-check', memoNow, r.score + '点・旅館業 ' + r.ryokan.t + '／民泊新法 ' + r.minpaku.t);
  }

  // ------------------------------------------------------------ 売上と利回り（1室あたりの試算 × 部屋の数。数字は1分診断と同じ前提）
  // 年の売上の幅：下＝県の平均の埋まり方、上＝うまく運営できた場合。用途地域がわからない・要相談のときは、民泊新法の下から旅館業の上まで
  function calc() {
    var a = last.a, r = last.r, p = last.p, o = C.occOf(a.place);
    var minpakuOnly = r.seido === 'minpaku' || (r.seido !== 'hard' && r.ryokan.s === 'hard');
    var m = C.money(o, p.adr, minpakuOnly), mm = C.money(o, p.adr, false), n = p.rooms;
    var rg = r.seido === 'ryokan' ? mm.ryokan : (r.seido === 'minpaku' || r.ryokan.s === 'hard') ? mm.minpaku : [mm.minpaku[0], mm.ryokan[1]];
    var times = function (xs) { return xs.map(function (v) { return v * n; }); };
    var mAll = { mSales: times(m.mSales), mKeep: times(m.mSales), mAvg: times(m.mAvg), nights: m.nights, noKeep: true };
    var sales = [r10(rg[0] * n), r10(rg[1] * n)];
    var yld = p.price ? sales.map(function (v) { return v / p.price * 100; }) : null;
    return { o: o, m: mAll, sales: sales, yld: yld, minpakuOnly: minpakuOnly, line: !(minpakuOnly && m.nights[0] >= m.nights[1] * 0.9) };
  }
  var range = function (x, f, u) { return f(x[0]) === f(x[1]) ? f(x[1]) + u : f(x[0]) + '〜' + f(x[1]) + u; };
  var pct1 = function (v) { return (Math.round(v * 10) / 10).toFixed(1); };

  function renderMoney() {
    var a = last.a, r = last.r, p = last.p, k = calc(), hasMoney = r.seido !== 'hard';
    last.k = k;
    out('moneySec').hidden = !hasMoney;
    var kpi = function (t, v, d) { return '<div><dt>' + esc(t) + '</dt><dd>' + v + (d ? '<span class="mtool-kpi__d">' + esc(d) + '</span>' : '') + '</dd></div>'; };
    out('kpi').hidden = !hasMoney;
    if (!hasMoney) return;
    var big = function (x, u) { return x[0] === x[1] ? '<b>' + fmt(x[1]) + '</b><small>' + u + '</small>' : '<b>' + fmt(x[0]) + '</b><small>〜</small><b>' + fmt(x[1]) + '</b><small>' + u + '</small>'; };
    out('kpi').innerHTML = kpi('年の売上の目安', '<small>約</small>' + big(k.sales, '万円'), p.rooms + '室・1泊 ' + fmt(p.adr * 10000) + '円で計算') +
      kpi('表面利回りの目安', k.yld ? '<b>' + pct1(k.yld[0]) + '</b>' + (pct1(k.yld[0]) === pct1(k.yld[1]) ? '' : '<small>〜</small><b>' + pct1(k.yld[1]) + '</b>') + '<small>%</small>'
        : '<span class="mtool-kpi__none">価格を入れると出ます</span>', k.yld ? '価格 ' + fmt(p.price) + '万円・運営費を引く前' : '');

    // 月ごとの売上
    var ms = k.m.mSales, mi = ms.indexOf(Math.max.apply(null, ms)), lo = ms.indexOf(Math.min.apply(null, ms));
    out('monthTitle').textContent = '売上の山は' + (mi + 1) + '月、谷は' + (lo + 1) + '月です';
    out('monthSrc').textContent = '棒はうまく運営できた場合（1室 年 約' + r10(k.m.nights[1]) + '泊）' + (k.line ? '、線は' + k.o.pref + 'の宿の平均の埋まり方（1室 年 約' + r10(k.m.nights[0]) + '泊）' : '') +
      '。うまく運営できた場合は、RIVIA が運営する下田の宿の1年目の稼働率（約' + D.occAvg + '%）を、県の宿の需要の差で調整した値です。月ごとの波は観光庁の統計（' + D.year + '年）。' +
      (k.minpakuOnly ? '民泊新法の年180日の上限に合わせて減らしています。' : '');

    // 利回りから見た、価格の目安（表面利回りごとに、売上の幅から出した価格の上限。入れた価格に印）
    var rows = D.yields.map(function (y) { return { y: y, lo: k.sales[0] / y * 100, hi: k.sales[1] / y * 100 }; });
    var max = Math.max.apply(null, rows.map(function (x) { return x.hi; }).concat(p.price ? [p.price] : [])) * 1.08;
    var w = function (v) { return (v / max * 100).toFixed(1) + '%'; };
    out('yield').innerHTML = '<ul class="mtool-yield__key" aria-hidden="true"><li><i></i>うまく運営できた場合</li><li><i class="is-avg"></i>県の平均の埋まり方</li>' +
      (p.price ? '<li><i class="is-price"></i>入れた価格 ' + fmt(p.price) + '万円</li>' : '') + '</ul>' +
      '<ul class="mtool-yield__list" role="img" aria-label="' + esc(rows.map(function (x) {
        return '表面利回り' + x.y + '%なら、価格 約' + fmt(r10(x.lo)) + '万〜' + fmt(r10(x.hi)) + '万円まで';
      }).join('、') + (p.price ? '。入れた価格は' + fmt(p.price) + '万円。' : '。')) + '"' + (p.price ? ' style="--price:' + w(p.price) + '"' : '') + '>' +
      rows.map(function (x) {
        return '<li><span class="mtool-yield__y">利回り <b>' + x.y + '</b>%</span><span class="mtool-yield__track"><i class="is-avg" style="width:' + w(x.lo) + '"></i><i class="is-good" style="width:' + w(x.hi) + '"></i></span>' +
          '<span class="mtool-yield__v">' + fmt(r10(x.lo)) + '〜<b>' + fmt(r10(x.hi)) + '</b><small>万円</small></span></li>';
      }).join('') + '</ul>';
    out('yieldSrc').textContent = '表面利回り ＝ 年の売上 ÷ 物件の価格。棒は、その利回りになる価格の上限です。' +
      '運営費・運営の委託料・改修の費用を引く前の値で、実際の利回りは、現地と周辺の宿を調べて算出します。';

    var o = k.o, peak = o.monthly.indexOf(Math.max.apply(null, o.monthly));
    out('occTitle').textContent = o.pref + 'の宿は、' + (peak + 1) + '月がいちばん埋まります';
    var gap = (D.occ[o.pref].kaniMonthly || []).some(function (v) { return v == null; });
    out('occSrc').textContent = '簡易宿所の客室稼働率（観光庁「宿泊旅行統計調査」' + D.year + '年）。横の線は全国の値。' + (gap ? '公表のない月は、年の値で描いています。' : '');
  }
  function drawCharts() {
    if (!last || !last.k || result.hidden || last.r.seido === 'hard') return;
    C.drawMonth(out('month'), last.k.m, last.k.o, last.k.line);
    C.drawOcc(out('occ'), last.k.o);
    last.w = result.clientWidth;
  }
  var rt = null;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { if (last && !result.hidden && result.clientWidth !== last.w) drawCharts(); }, 150);
  });
  // 前提を変えたら、数字とグラフと送る情報を作り直す
  var simSent = false;
  sim.addEventListener('input', function () {
    if (!last) return;
    var adr = num(sim.adr.value), rooms = num(sim.rooms.value);
    if (adr) last.p.adr = Math.min(30, Math.max(0.3, adr / 10000));
    if (rooms) last.p.rooms = Math.min(100, Math.max(1, Math.round(rooms)));
    last.p.price = num(sim.price.value);
    renderMoney(); drawCharts(); renderLinks();
    if (!simSent) { simSent = true; send('tool_sim', {}); }
  });

  var BAND = { high: '宿の商品として、ご紹介いただけそうな物件です', mid: '条件しだいで、宿の商品にできそうな物件です', low: '宿にするには、手を入れる所が多そうな物件です' };
  function render(a, r) {
    out('meta').textContent = [a.place, label('type', a.type), label('area', a.area)].join('・');
    var pre = { ryokan: '1年中営業できる旅館業で、', minpaku: '民泊新法（年180日まで）で、', unknown: '', consult: '', hard: '' }[r.seido];
    var head = r.seido === 'hard' ? 'この場所で宿にするのは、難しそうです'
      : r.seido === 'unknown' ? '用途地域しだいで、宿の商品にできる物件です'
      : r.seido === 'consult' ? '事前の相談で認められれば、宿にできる物件です' : BAND[r.band];
    out('verdict').innerHTML = (pre ? '<span class="mchk-top__pre">' + esc(pre) + '</span>' : '') + '<span class="mtool-verdict">' + clauses(head) + '</span>';
    out('verdictNote').textContent = (r.seido === 'hard' ? '旅館業・民泊新法のどちらも難しい用途地域です。宿以外の活かし方も、ご相談いただけます。'
      : a.sales === 'slow' ? D.slowNote + '。' : '') + '営業の許可や売上・利回りを約束するものではありません。';

    // 旅館業・民泊新法のそれぞれ（印は図形。js/tool-core.js の MARK）
    out('law').innerHTML = [['旅館業', '1年中営業できる', r.ryokan], ['民泊新法', '年180日まで', r.minpaku]].map(function (x) {
      return '<li class="mchk-law__item is-' + x[2].s + '"><span class="mchk-law__mark" aria-hidden="true">' + MARK[x[2].s] + '</span>' +
        '<div><p class="mchk-law__name">' + x[0] + '<small>' + x[1] + '</small></p><p class="mchk-law__res">' + esc(x[2].t) + '</p>' +
        '<p class="mchk-law__note">' + esc(x[2].n) + '</p></div></li>';
    }).join('');
    var o = D.occ[a.place], nat = D.occ['全国'];
    out('stat').innerHTML = esc(a.place) + 'の簡易宿所の客室稼働率 <b>' + (o.kani != null ? pct(o.kani) : '—') + '</b><small>%</small><i>（全国 ' + pct(nat.kani) + '%）</i><span>観光庁「宿泊旅行統計調査」' + D.year + '年</span>';
    out('score').innerHTML = '宿としての目安 <b>' + r.score + '</b><small>/100点</small>・' +
      (r.seido === 'unknown' ? '用途地域で変わります' : r.seido === 'consult' ? '相談の結果で変わります' : r.seido === 'hard' ? '宿にするのは難しい場所です' : { high: '宿として有望', mid: '条件しだいで有望', low: '手を入れる所が多い' }[r.band]);
    renderMoney();
    renderLinks();

    // ご紹介のあとに確かめること（答えでまだわからない所に「要確認」）と、協業の流れ
    // 耐震と用途変更：旧耐震・未確認、検査済証がない・未確認（とくに 200㎡ を超える用途変更で効く）。接道と排水：接道に心配・未確認、浄化槽・くみ取り
    var need = { zone: a.zone === 'unknown' || a.zone === 'chosei', city: true, rules: a.type === 'condo',
      build: a.built !== 'new' || a.kensa !== 'yes', road: a.road !== 'ok' || a.sewer !== 'public',
      repair: a.state !== 'ready', market: true };
    out('checks').innerHTML = D.checks.filter(function (c) { return c[0] !== 'rules' || a.type === 'condo'; }).map(function (c) {
      return '<li class="' + (need[c[0]] ? 'is-need' : '') + '"><p class="mtool-checks__t">' + esc(c[1]) + (need[c[0]] && c[0] !== 'city' && c[0] !== 'market' ? '<span class="mtool-checks__tag">この物件で要確認</span>' : '') + '</p><p class="mtool-checks__d">' + esc(c[2]) + '</p></li>';
    }).join('');
    out('flow').innerHTML = '<li class="mtool-flow__h">協業の流れ</li>' + D.flow.map(function (t) {
      var m = /^([①-⑳])\s*(.*)$/.exec(t);
      return '<li><span class="mtool-flow__no">' + esc(m ? m[1] : '') + '</span><span>' + esc(m ? m[2] : t) + '</span></li>';
    }).join('');
  }

  // 物件の情報を送る（協業のページのフォーム。答えと試算を入れて開く）と、協業の相談（お問い合わせ）
  function renderLinks() {
    var a = last.a, r = last.r, p = last.p, k = last.k;
    var val = function (key) {
      if (key === 'rooms') return p.rooms + '室';
      if (key === 'price') return p.price ? fmt(p.price) + '万円' : '未定';
      return label(key, a[key]);
    };
    var memo = ['【物件の宿向き診断の結果】'].concat(D.order.map(function (key) { return '・' + D.short[key] + '：' + val(key); }))
      .concat(['・判定：旅館業 ' + r.ryokan.t + '／民泊新法 ' + r.minpaku.t, '・宿としての目安：' + r.score + '点'])
      .concat(r.seido === 'hard' ? [] : ['・年の売上の目安：約' + range(k.sales, fmt, '万円') + '（1泊 ' + fmt(p.adr * 10000) + '円）'])
      .concat(k && k.yld && r.seido !== 'hard' ? ['・表面利回りの目安：' + range(k.yld, pct1, '%')] : []).join('\n');
    memoNow = memo;
    var q = 'memo=' + encodeURIComponent(memo) + '&from=property-check&p_place=' + encodeURIComponent(a.place) +
      '&p_type=' + encodeURIComponent(label('type', a.type)) + '&p_area=' + encodeURIComponent(label('area', a.area)) + '&p_state=' + encodeURIComponent(label('state', a.state));
    var top = out('topCta');
    top.href = D.send + '?' + q + '#send'; top.setAttribute('data-cta', 'property-check-send');
    var sub = out('subCta');
    sub.href = D.contact + '?category=partnership&from=property-check&memo=' + encodeURIComponent(memo); sub.setAttribute('data-cta', 'property-check-consult');
  }

  root.classList.add('is-ready');
  W.show(1, true);
})();
