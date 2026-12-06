/**
 * アキヤド：不動産会社様向け 物件の宿向き診断（media/property-check.html だけで読む。js/tool-core.js のあと）
 * 仕様は docs/tools/property-check.md。営業できそうかと点数は、民泊できる？1分診断と同じ判定（AkiTool.site()）。
 * 結果から、協業のページの「物件の情報を送る」フォームへ、答えを ?memo= と項目（p_*）で渡す。
 * 計測（GA4）: tool_start・tool_step・tool_complete（tool_name=property-check。score_band・seido・sales）。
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
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var label = function (k, v) { return D.labels[k] && D.labels[k][v] ? D.labels[k][v] : v; };
  var pct = function (v) { return (Math.round(v * 10) / 10).toLocaleString('ja-JP'); };

  var W = T.wizard(root, {
    send: send,
    onFinish: function (a) { finish(a); },
    onReset: function () { result.hidden = true; panel.hidden = false; root.classList.remove('is-done'); }
  });
  function finish(a) {
    var r = T.site(a);
    render(a, r);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    T.toResult(result, true);
    send('tool_complete', { score_band: r.band, seido: r.seido, sales: a.sales, score: r.score });
  }

  var BAND = { high: '宿の商品として、ご紹介いただけそうな物件です', mid: '条件しだいで、宿の商品にできそうな物件です', low: '宿にするには、手を入れる所が多そうな物件です' };
  function render(a, r) {
    out('meta').textContent = [a.place, label('type', a.type), label('area', a.area)].join('・');
    var pre = { ryokan: '1年中営業できる旅館業で、', minpaku: '民泊新法（年180日まで）で、', unknown: '', consult: '', hard: '' }[r.seido];
    var head = r.seido === 'hard' ? 'この場所で宿にするのは、難しそうです'
      : r.seido === 'unknown' ? '用途地域しだいで、宿の商品にできる物件です'
      : r.seido === 'consult' ? '事前の相談で認められれば、宿にできる物件です' : BAND[r.band];
    out('verdict').innerHTML = (pre ? '<span class="mchk-top__pre">' + esc(pre) + '</span>' : '') + '<span class="mtool-verdict">' + clauses(head) + '</span>';
    out('verdictNote').textContent = (r.seido === 'hard' ? '旅館業・民泊新法のどちらも難しい用途地域です。宿以外の活かし方も、ご相談いただけます。'
      : a.sales === 'slow' ? D.slowNote + '。' : '利回りは、現地と周辺の宿を調べて算出します。') + '営業の許可や利回りを約束するものではありません。';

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

    // 物件の情報を送る（協業のページのフォーム。答えを入れて開く）と、協業の相談（お問い合わせ）
    var memo = ['【物件の宿向き診断の結果】'].concat(D.order.map(function (k) { return '・' + D.short[k] + '：' + label(k, a[k]); }))
      .concat(['・判定：旅館業 ' + r.ryokan.t + '／民泊新法 ' + r.minpaku.t, '・宿としての目安：' + r.score + '点']).join('\n');
    var q = 'memo=' + encodeURIComponent(memo) + '&from=property-check&p_place=' + encodeURIComponent(a.place) +
      '&p_type=' + encodeURIComponent(label('type', a.type)) + '&p_area=' + encodeURIComponent(label('area', a.area)) + '&p_state=' + encodeURIComponent(label('state', a.state));
    var top = out('topCta');
    top.href = D.send + '?' + q + '#send'; top.setAttribute('data-cta', 'property-check-send');
    var sub = out('subCta');
    sub.href = D.contact + '?category=partnership&from=property-check&memo=' + encodeURIComponent(memo); sub.setAttribute('data-cta', 'property-check-consult');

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

  root.classList.add('is-ready');
  W.show(1, true);
})();
