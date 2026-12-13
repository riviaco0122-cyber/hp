/**
 * アキヤド：運営中の宿の伸びしろ診断（media/yado-check.html だけで読む。js/tool-core.js のあと）
 * 仕様は docs/tools/yado-check.md。伸びしろの判定は levels()、表示は render()。文言と数字は build（media_tools.py）が #mchk-data に入れる。
 * 比べる数字は、その県の客室稼働率（観光庁 宿泊旅行統計調査。簡易宿所とすべての宿）だけ。答えにない数字は推測で埋めず「測れない」と出す。
 * 計測（GA4）: tool_start・tool_step・tool_complete（tool_name=yado-check。top＝いちばん大きい伸びしろ、route＝相談先）。
 */
(function () {
  'use strict';
  var root = document.getElementById('mchk');
  var dataEl = document.getElementById('mchk-data');
  if (!root || !dataEl || !window.AkiTool) return;
  var T = window.AkiTool, esc = T.esc, segs = T.segs, clauses = T.clauses;
  var D = JSON.parse(dataEl.textContent);
  var panel = document.getElementById('mchk-panel');
  var result = document.getElementById('mchk-result');
  var send = T.sender('yado-check');
  var memoNow = '';  // 結果の答え（診断の記録 T.record に渡す。render で作る）
  var C = T.charts(D, result), seasonO = null, lastW = 0;
  var drawSeason = function () { if (seasonO && !result.hidden) { C.drawOcc(out('season'), seasonO); lastW = result.clientWidth; } };
  var rt = null;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { if (result.clientWidth !== lastW) drawSeason(); }, 150); });
  var out = function (k) { return result.querySelector('[data-out="' + k + '"]'); };
  var num = function (v) { var x = parseFloat(v); return isNaN(x) ? null : x; };
  var yen = function (v) { return Math.round(v).toLocaleString('ja-JP'); };
  var pct = function (v) { return (Math.round(v * 10) / 10).toLocaleString('ja-JP'); };
  var fill = function (t, o) { return String(t).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ''; }); };
  var LV = { big: '大', mid: '中', small: '小', unknown: '測れない' };
  var RANK = { big: 0, mid: 1, small: 2, unknown: 3 };
  var CAP = 180 / 365 * 100;  // 民泊新法の上限（年180日）を稼働率にした値

  // ------------------------------------------------------------ 伸びしろの判定（仕様 3章）
  function levels(a, o) {
    var occ = num(a.occ), minpaku = a.law === 'minpaku';
    var res = {};
    // 埋まり方：県の簡易宿所の平均より下＝大、すべての宿の平均まで＝中、それより上＝小。民泊新法で上限に近いときは小
    if (occ == null) res.occ = { lv: 'unknown', m: 'unknown' };
    else if (minpaku && occ >= CAP - 4) res.occ = { lv: 'small', m: 'cap' };
    else if (occ < o.kani) res.occ = { lv: 'big', m: 'big' };
    else if (occ < o.all) res.occ = { lv: 'mid', m: 'mid' };
    else res.occ = { lv: 'small', m: 'small' };
    // 料金：よく埋まっている（すべての宿の平均以上、民泊新法なら上限の近く）か、料金をほとんど動かしていないほど大きい
    var hi = occ != null && (occ >= o.all || (minpaku && occ >= CAP - 4)), lo = occ != null && occ < o.kani;
    var P = { fixed: hi ? 'big' : lo ? 'mid' : occ == null ? 'mid' : 'big', season: hi ? 'big' : lo ? 'small' : 'mid', daily: hi ? 'mid' : 'small' }[a.pricing];
    res.price = { lv: P, m: hi ? 'hi' : lo && a.pricing !== 'fixed' ? 'low' : { fixed: 'fixed', season: 'season', daily: 'ok' }[a.pricing] };
    res.channel = { lv: { one90: 'big', one60: 'mid', mix: 'small', direct: 'small', unknown: 'unknown' }[a.channel], m: a.channel };
    res.review = { lv: { low: 'big', few: 'mid', same: 'mid', high: 'small', unknown: 'unknown' }[a.review], m: a.review };
    res.work = { lv: { self: 'big', part: 'mid', out: 'small' }[a.work], m: a.work };
    // 並び：伸びしろの大きい順。同じ大きさなら、伸ばしたいことに近いものを先に
    var first = D.goals[a.goal].first, base = ['occ', 'price', 'channel', 'review', 'work'];
    var order = base.slice().sort(function (x, y) {
      var d = RANK[res[x].lv] - RANK[res[y].lv];
      if (d) return d;
      var fx = first.indexOf(x), fy = first.indexOf(y);
      fx = fx < 0 ? 9 : fx; fy = fy < 0 ? 9 : fy;
      return fx - fy || base.indexOf(x) - base.indexOf(y);
    });
    return { res: res, order: order, occ: occ, adr: num(a.adr) };
  }

  // ------------------------------------------------------------ 画面
  var W = T.wizard(root, {
    send: send,
    onFinish: function (a) { finish(a); },
    onReset: function () { result.hidden = true; panel.hidden = false; root.classList.remove('is-done'); }
  });
  function finish(a) {
    var o = D.occ[a.place] || D.occ['全国'];
    o = { pref: a.place, kani: o.kani != null ? o.kani : D.occ['全国'].kani, all: o.all, monthly: o.kaniMonthly };
    var L = levels(a, o);
    render(a, o, L);
    panel.hidden = true; result.hidden = false; root.classList.add('is-done');
    drawSeason();
    T.toResult(result, true);
    send('tool_complete', { top: L.order[0], level: L.res[L.order[0]].lv, route: D.goals[a.goal].svc });
    T.record('yado-check', memoNow, '伸ばしたいこと：' + label('goal', a.goal));
  }

  var label = function (k, v) { return D.labels[k] && D.labels[k][v] ? D.labels[k][v] : v; };
  function render(a, o, L) {
    var res = L.res, top = L.order[0], occ = L.occ, adr = L.adr, vars = { pref: o.pref, kani: pct(o.kani), all: pct(o.all) };
    var name = function (k) { return D.levers[k].name; };
    out('meta').textContent = [a.place, label('law', a.law)].join('・');

    // ① まとめ：いちばん大きい伸びしろ（大がなければ中、どれも測れなければ数字を集めるところから）
    var anyBig = res[top].lv === 'big', anyMid = res[top].lv === 'mid';
    out('verdict').innerHTML = anyBig || anyMid
      ? '<span class="mchk-top__pre">' + (anyBig ? clauses('伸びしろがいちばん大きいのは、') : '大きな穴はありません。<br>次の伸びしろは、') + '</span><span class="mtool-key">「' + esc(name(top)) + '」</span><span class="mchk-top__post">です</span>'
      : '<span class="mchk-top__pre is-only">' + clauses(res[top].lv === 'small' ? 'どれもよく伸ばせています、次は細かな磨き込みです' : '数字がそろうと、伸びしろを測れます') + '</span>';
    out('verdictNote').textContent = '5つの伸びしろを、' + (occ != null ? o.pref + 'の宿の稼働率（観光庁の統計）と比べて' : 'いただいた答えから') + '判定しました。将来の売上を約束するものではありません。';

    // 伸びしろをお金にした目安（答えの数字と県の統計で計算できるときだけ）。部屋の数をかけて、宿全体の年の売上にする
    var rooms = Math.max(1, Math.round(num(a.rooms) || 1)), capOcc = function (v) { return a.law === 'minpaku' ? Math.min(v, CAP) : v; };
    var yr = function (oc, p) { return oc / 100 * 365 * p * rooms / 10000; };
    var gain = '';
    if (occ != null && adr != null && res.occ.lv === 'big') {
      var g = yr(capOcc(o.kani), adr) - yr(occ, adr);
      gain = ['県の簡易宿所の平均（' + pct(o.kani) + '%）まで埋まると', '年 +約' + yen(g) + '万円', rooms + '室で計算。いまの1泊の料金のまま'];
    } else if (occ != null && adr != null && res.price.lv === 'big') {
      gain = ['1泊の料金を1割上げて、埋まり方が変わらなければ', '年 +約' + yen(yr(occ, adr) * 0.1) + '万円', rooms + '室で計算した例'];
    }
    // 伸びしろを、年の売上の棒で並べる（いま／県の簡易宿所の平均まで／すべての宿の平均まで／料金を1割上げる）
    if (occ != null && adr != null) {
      var now = yr(occ, adr), rows = [['いまの年の売上', now, 'is-now']];
      if (capOcc(o.kani) > occ + 0.5) rows.push([capOcc(o.kani) < o.kani ? '民泊新法の上限（年180日・約49%）まで埋まると' : o.pref + 'の簡易宿所の平均（' + pct(o.kani) + '%）まで埋まると', yr(capOcc(o.kani), adr), '']);
      if (capOcc(o.all) > occ + 0.5) rows.push([capOcc(o.all) < o.all ? '民泊新法の上限（年180日・約49%）まで埋まると' : o.pref + 'のすべての宿の平均（' + pct(o.all) + '%）まで埋まると', yr(capOcc(o.all), adr), '']);
      rows.push(['1泊の料金を1割上げて、埋まり方が同じなら', yr(occ, adr * 1.1), '']);
      var top2 = Math.max.apply(null, rows.map(function (r) { return r[1]; })) * 1.04;
      out('up').innerHTML = '<ul class="mtool-up__list" role="img" aria-label="' + esc(rows.map(function (r) { return r[0] + ' 年 約' + yen(r[1]) + '万円'; }).join('、')) + '">' +
        rows.map(function (r) {
          var d = r[1] - now;
          return '<li class="' + r[2] + '"><p class="mtool-up__t">' + esc(r[0]) + '</p><span class="mtool-up__track"><i style="width:' + (r[1] / top2 * 100).toFixed(1) + '%"></i>' +
            (r[2] ? '' : '<i class="is-now" style="width:' + (now / top2 * 100).toFixed(1) + '%"></i>') + '</span>' +
            '<p class="mtool-up__v"><small>年 約</small><b>' + yen(r[1]) + '</b><small>万円</small>' + (r[2] ? '' : '<em>+' + yen(d) + '万円</em>') + '</p></li>';
        }).join('') + '</ul>';
      out('upSrc').textContent = '売上 ＝ 稼働率 × 365日 × 1泊の平均の料金 × ' + rooms + '室。県の数字は観光庁「宿泊旅行統計調査」' + D.year + '年。' +
        (a.law === 'minpaku' ? '民泊新法は年180日（稼働率 約49%）までで計算しています。' : '') + '料金を上げると埋まり方が変わることがあるので、目安です。';
    } else {
      out('up').innerHTML = '<p class="mchk-plot__empty">稼働率と1泊の平均の料金がわかると、伸びしろを年の売上で出せます。予約サイトの管理画面で確かめられます。</p>';
      out('upSrc').textContent = '';
    }
    out('gain').innerHTML = gain ? '<p class="mtool-gain__t">' + clauses(gain[0]) + '</p><p class="mtool-gain__n">' + esc(gain[1]) + '</p><p class="mtool-gain__d">' + esc(gain[2]) + '</p>' : '';
    out('gain').hidden = !gain;

    // 稼働率の比べ（あなたの宿・県の簡易宿所・県のすべての宿。民泊新法なら上限の線）と、1室あたりの売上
    var rows = [['あなたの宿', occ, 'is-you'], [o.pref + 'の簡易宿所', o.kani, ''], [o.pref + 'のすべての宿', o.all, '']];
    var max = 100;
    var bar = function (r) {
      return '<li class="' + r[2] + '"><span class="mtool-cmp__name">' + esc(r[0]) + '</span><span class="mtool-cmp__track">' +
        (r[1] == null ? '<i class="is-none"></i>' : '<i style="width:' + (r[1] / max * 100).toFixed(1) + '%"></i>') + '</span>' +
        '<b class="mtool-cmp__v">' + (r[1] == null ? '—' : pct(r[1]) + '<small>%</small>') + '</b></li>';
    };
    var kpi = function (t, v, u, d) { return '<div><dt>' + esc(t) + '</dt><dd>' + (v == null ? '<span class="mtool-kpi__none">' + esc(d) + '</span>' : '<b>' + v + '</b><small>' + u + '</small>') + '</dd></div>'; };
    var revpar = occ != null && adr != null ? occ / 100 * adr : null;
    out('cmp').innerHTML = '<p class="mtool-cmp__h">稼働率の比べ</p><ul class="mtool-cmp__list' + (a.law === 'minpaku' ? ' has-cap' : '') + '" role="img" aria-label="' +
      esc(rows.map(function (r) { return r[0] + ' ' + (r[1] == null ? 'わからない' : pct(r[1]) + '%'); }).join('、')) + '">' + rows.map(bar).join('') +
      (a.law === 'minpaku' ? '<li class="mtool-cmp__cap" style="--cap:' + (CAP / max * 100).toFixed(1) + '"><span>民泊新法の上限 約49%</span></li>' : '') + '</ul>' +
      '<dl class="mtool-kpi">' + kpi('1室あたりの売上（1日）', revpar == null ? null : yen(Math.round(revpar / 100) * 100), '円', '稼働率と料金がわかると出ます') +
      kpi('年の売上の目安（1室）', revpar == null ? null : yen(revpar * 365 / 10000), '万円', '同じく、数字がわかると出ます') + '</dl>';
    out('src').textContent = '県の数字は、観光庁「宿泊旅行統計調査」' + D.year + '年の客室稼働率。1室あたりの売上 ＝ 稼働率 × 1泊の平均の料金。';

    // 相談：伸ばしたいことに合う事業へ（答えをメッセージ欄に入れて渡す）
    var svc = D.goals[a.goal].svc;
    var memo = ['【宿の伸びしろ診断の結果】'].concat(D.order.map(function (k) {
      var v = a[k];
      if (k === 'occ') v = v === 'unknown' ? 'わからない' : v + '%';
      else if (k === 'rooms') v = v === 'unknown' ? 'わからない' : v + '室';
      else if (k === 'adr') v = v === 'unknown' ? 'わからない' : yen(num(v)) + '円';
      else v = label(k, v);
      return '・' + D.short[k] + '：' + v;
    })).concat(['・伸びしろの大きい順：' + L.order.filter(function (k) { return res[k].lv !== 'unknown'; }).map(function (k) { return name(k) + '（' + LV[res[k].lv] + '）'; }).join('、')]).join('\n');
    memoNow = memo;
    var href = D.contact + '?category=' + svc + '&from=yado-check&memo=' + encodeURIComponent(memo);
    var cta = out('topCta');
    cta.href = href; cta.setAttribute('data-cta', 'yado-check-top-' + svc);

    // ② 伸びしろの一覧（大きい順。印は3本の棒、言葉でも「伸びしろ 大」と書く）
    var today = new Date(), ymd = today.getFullYear() + '-' + ('0' + (today.getMonth() + 1)).slice(-2) + '-' + ('0' + today.getDate()).slice(-2);
    out('levers').innerHTML = L.order.map(function (k, i) {
      var r = res[k], lv = D.levers[k], msg = fill(lv.msg[r.m] || '', vars);
      var arts = lv.arts.filter(function (s) { return D.arts[s] && D.arts[s].d <= ymd; }).map(function (s) {
        return '<li><a href="' + esc(s) + '.html">' + esc(D.arts[s].t) + '</a></li>';
      }).join('');
      var showAct = r.lv === 'big' || r.lv === 'mid' || r.lv === 'unknown';
      return '<li class="mtool-lever is-' + r.lv + (i === 0 && r.lv !== 'unknown' ? ' is-top' : '') + '">' +
        '<div class="mtool-lever__head"><span class="mtool-lever__no">' + ('0' + (i + 1)).slice(-2) + '</span>' +
        '<p class="mtool-lever__name"><span class="mtool-lever__en">' + esc(lv.en) + '</span>' + esc(lv.name) + '</p>' +
        '<p class="mtool-lever__lv"><i class="mtool-meter is-' + r.lv + '" aria-hidden="true"><b></b><b></b><b></b></i>' + (r.lv === 'unknown' ? '測れない' : '伸びしろ ' + LV[r.lv]) + '</p></div>' +
        '<p class="mtool-lever__msg">' + esc(msg) + (lv.note && (r.lv === 'big' || r.lv === 'mid') ? '<span class="mtool-lever__note">' + esc(lv.note) + '</span>' : '') + '</p>' +
        '<div class="mtool-lever__act">' + (showAct ? '<p class="mtool-lever__act-h">打ち手</p><p>' + esc(lv.act) + '</p>' : '<p class="mtool-lever__act-h">いまの形を続ける</p>') +
        (arts ? '<ul class="mtool-lever__arts">' + arts + '</ul>' : '') + '</div></li>';
    }).join('');

    // ③ 県の季節の波（簡易宿所の月ごとの客室稼働率。公表のない月は年の値）
    var mo = o.monthly.map(function (v) { return v != null ? v : o.kani; });
    var peak = mo.indexOf(Math.max.apply(null, mo)), low = mo.indexOf(Math.min.apply(null, mo)), top100 = Math.max.apply(null, mo);
    out('seasonTitle').textContent = o.pref + 'の簡易宿所は、' + (peak + 1) + '月がいちばん埋まり、' + (low + 1) + '月がいちばん空きます';
    // グラフは1分診断・物件の診断と同じ部品（js/tool-core.js の charts().drawOcc。見えてから幅を測って描く）
    seasonO = { pref: o.pref, monthly: mo };
    var gap = o.monthly.some(function (v) { return v == null; });
    out('seasonSrc').textContent = '数字は客室稼働率（%）。観光庁「宿泊旅行統計調査」' + D.year + '年。' + (gap ? '公表のない月は、年の値で描いています。' : '') + '空く月の打ち手は、上の「埋まり方」と「料金」で。';

    // 結果の最後：伸ばしたいことに合う事業のページ
    out('nextLead').textContent = D.svc[svc].name + 'の、支援の中身と流れを見る。';
    var nl = out('nextLink');
    nl.href = D.svc[svc].href; nl.setAttribute('data-cta', 'yado-check-svc-' + svc);
    nl.innerHTML = esc(D.svc[svc].name) + 'を見る <span class="arrow" aria-hidden="true"></span>';
  }

  root.classList.add('is-ready');
  W.show(1, true);
})();
