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
  if (!root || !dataEl || !window.AkiTool) return;
  var T = window.AkiTool, esc = T.esc, segs = T.segs, clauses = T.clauses, MARK = T.MARK;
  var D = JSON.parse(dataEl.textContent);
  var panel = document.getElementById('mchk-panel');
  var result = document.getElementById('mchk-result');
  var send = T.sender('minpaku-check');
  // 売上の試算とグラフは js/tool-core.js の charts()（物件の宿向き診断と共通）
  var C = T.charts(D, result), DAYS = C.DAYS, r10 = C.r10, occOf = C.occOf, money = C.money, man = C.man,
    tag = C.tag, px = C.px, niceStep = C.niceStep, colPath = C.colPath, put = C.put, isSp = C.isSp, yGrid = C.yGrid;

  // ------------------------------------------------------------ 判定（仕様 3章。数字は仕様の表のものだけ）
  // 営業できそうかと点数は js/tool-core.js の site()（物件の診断と同じ判定）。ここでは、合う道（3-4）を決める
  function judge(a) {
    var r = T.site(a), seido = r.seido, band = r.band;
    var p1, p2;
    if (a.goal === 'sell' || seido === 'hard') { p1 = ['sell']; p2 = ['use']; }
    else if (a.goal === 'lend') { p1 = ['use']; p2 = ['sell']; }
    else if (a.goal === 'start') { p1 = ['side']; p2 = ['use']; }
    else { p1 = band === 'high' ? ['use', 'side'] : band === 'mid' ? ['use'] : ['sell']; p2 = []; }
    r.primary = p1; r.secondary = p2;
    return r;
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

  // ------------------------------------------------------------ 画面の切り替え（js/tool-core.js の wizard）
  var W = T.wizard(root, {
    send: send,
    onFinish: function (a) { finish(a, false); },
    onReset: function () {
      result.hidden = true; panel.hidden = false; root.classList.remove('is-done');
      if (/^#r=/.test(location.hash) && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
    }
  });

  // ------------------------------------------------------------ 結果
  // 並び（仕様 3-3c）：①まとめ（結論の一文・いちばん大事な不確かさ・相談のボタン。スマホの1画面目に収める）
  // → ②3つの道の比べる表（今回の主役。合う道に「おすすめ」）→ ③くわしい数字（タブ：お金・回収・県の埋まり方）
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var L = function (name, v) { return D.labels[name][v]; };
  var last = null;
  function finish(a, fromLink) {
    var r = judge(a);
    render(a, r);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    selectTab('money', true);
    T.toResult(result, !fromLink);
    if (!fromLink) send('tool_complete', { score_band: r.band, route: r.primary.join('+'), score: r.score });
  }
  var BAND = { high: '宿として有望', mid: '条件しだいで有望', low: '宿以外の道も比べたい' };
  var span = function (y) {
    var f = function (v) { return Math.max(0.5, v); };
    return y[1] > 20 ? '20年より長く' : f(y[0]) === f(y[1]) ? '約' + f(y[1]) + '年' : '約' + f(y[0]) + '〜' + f(y[1]) + '年';
  };

  var noCompare = function (m) { return last.minpakuOnly && m.nights[0] >= m.nights[1] * 0.9; };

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
    if (t === 'money') { C.drawMonth(out('month'), m, o, !noCompare(m)); drawWhere(out('where'), m); }
    if (t === 'pay' && last.a.state !== 'major') drawPay(out('pay'), m);
    if (t === 'occ') C.drawOcc(out('occ'), o);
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
    out('verdictNote').textContent = !hasMoney ? '売る・任せるなど、ほかの道を下で比べられます。'
      : (rg[0] === rg[1] ? '民泊新法の上限の年180泊まで埋まる計算です。' : '少ない方は県の宿の平均の埋まり方、多い方はうまく運営できた場合の、年の売上の目安です。') +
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
        '<span class="mchk-ways__name">' + segs(w.name) + '</span><span class="mchk-ways__plan">' + (off ? segs('この場所では|難しい') : esc(w.plan)) + '</span></th>';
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
    out('occTitle').textContent = o.pref + 'の宿は、' + (peak + 1) + '月が一番埋まります';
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
    W.setCur(W.N);
    finish(W.answers(), true);
    return true;
  }

  root.classList.add('is-ready');
  // 共有された URL（#r=…）で開いたときは、同じ結果をすぐ出す。ふつうに開いた直後は、質問にフォーカスを移さない
  // トップなどで都道府県を選んで来たとき（?place=静岡県）は、1問目に答えたことにして2問目から始める。選択肢にない値は無視する
  function fromPlace() {
    var place = window.URLSearchParams && new URLSearchParams(location.search).get('place');
    var sel = root.querySelector('select[name="place"]');
    if (!place || !sel || !Array.prototype.some.call(sel.options, function (o) { return !o.disabled && o.value === place; })) return false;
    sel.value = place;
    W.start(); // GA4 の tool_start と、1問目の tool_step を1回ずつ送る
    W.show(2, true);
    root.scrollIntoView({ block: 'start', behavior: 'instant' });
    return true;
  }
  if (!fromHash() && !fromPlace()) W.show(1, true);
})();
