/**
 * フォームの点検：相談・採用・資料請求の全フォームを、実際に入力・送信して確かめる（人の指摘 2027-01-02）
 *   node tools/check/forms_check.js [サイトのフォルダ]
 * 送信先は模擬の応答に差し替えるので、本物の受け口（Google Apps Script）には1件も送らない。問題が0件でなければ終了コード1。
 * フォーム・js/main.js の送信・入力欄の CSS を変えたら必ず実行する。
 */
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(process.argv[2] || path.join(__dirname, '../..'));
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml' };
const PAGES = ['', 'media/'].flatMap(d => fs.readdirSync(path.join(ROOT, 'pages', d)).filter(f => f.endsWith('.html')).map(f => '/' + d + f))
  .filter(u => fs.readFileSync(path.join(ROOT, 'pages', u), 'utf8').includes('data-thanks='));
const file = (name, size) => ({ name, mimeType: 'application/octet-stream', buffer: Buffer.alloc(size || 10, 'a') });
const bad = [], done = [];

const server = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split('?')[0]), f = path.join(ROOT, u.endsWith('.html') ? 'pages' + u : u);
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});

(async () => {
  await new Promise(ok => server.listen(0, ok));
  const base = 'http://localhost:' + server.address().port;
  const browser = await chromium.launch();

  // ページを開く。mode は模擬の応答：ok／invalid・rate_limit・server（受け口のエラー）／off（通信できない）／hang（応答なし）
  const open = async (url, w, mode) => {
    const c = await browser.newContext({ viewport: { width: w, height: 800 }, isMobile: w < 900, hasTouch: w < 900 });
    const p = await c.newPage();
    p.sent = []; p.mode = mode; p.on('pageerror', e => bad.push(`${url} ${w}px JSエラー ${e.message}`));
    await c.route(x => !x.href.startsWith(base), r => {
      if (!/script\.google/.test(r.request().url())) return r.abort();
      p.sent.push(JSON.parse(r.request().postData()));
      if (p.mode === 'off') return r.abort();
      if (p.mode === 'hang') return;
      return r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(p.mode === 'ok' ? { ok: true } : { ok: false, error: p.mode }) });
    });
    if (mode === 'hang') await p.clock.install();
    await p.goto(base + url);
    await p.addStyleTag({ content: 'html { scroll-behavior: auto !important; }' }); // 押す前の自動スクロールが終わらないうちに位置を測らないように
    p.form = p.locator('form[data-thanks]').first(); p.btn = p.form.locator('[type=submit]');
    return p;
  };
  const fill = async p => {
    for (const e of await p.form.locator('input:visible:not(.hp-field), textarea:visible, select:visible').all()) {
      const t = await e.evaluate(x => x.tagName === 'SELECT' ? 'select' : x.type);
      if (t === 'select') await e.selectOption({ index: 1 });
      else if (t === 'checkbox') { if (!(await e.isChecked())) await e.click(); }
      else if (t === 'file') await e.setInputFiles(file('a.pdf'));
      else if (t !== 'radio') await e.fill({ email: 'test@example.com', tel: '090-1234-5678' }[t] || 'テスト');
    }
  };
  const error = p => p.form.evaluate(f => { const e = f.querySelector('.form__error:not(.is-info)'); if (!e || !e.textContent) return null; const r = e.getBoundingClientRect(); return { text: e.textContent, seen: r.top >= 0 && r.bottom <= innerHeight }; });

  const check = async (url, w) => {
    const ng = m => bad.push(`${url} ${w}px ${m}`), ok = m => done.push(m);
    const expect = (cond, m) => cond ? ok(m) : ng(m);
    // 1. 選んだ印が、選んだ直後に見える（印と地の色が同じなら見えない）。入力欄の字は16px以上（iPhoneの拡大を防ぐ）
    let p = await open(url, w, 'ok');
    for (const e of await p.form.locator('input[type=checkbox]:visible').all()) {
      await e.click(); await p.waitForTimeout(30);
      expect(await e.evaluate(x => { const s = getComputedStyle(x); return x.checked && (s.appearance !== 'none' || s.backgroundColor !== getComputedStyle(x, '::after').borderLeftColor); }), 'チェックの印が選んだ直後に見える');
      await e.click();
    }
    if (w < 900) expect(await p.form.evaluate(f => [...f.querySelectorAll('input:not([type=hidden],[type=checkbox],[type=radio],[type=file],.hp-field),select,textarea')].every(e => parseFloat(getComputedStyle(e).fontSize) >= 16)), '入力欄の字が16px以上');
    // 2. 全部入れて送信 → 内容が届き、完了ページへ
    await fill(p); await p.btn.click();
    await p.waitForURL(/thanks\.html/, { timeout: 5000 }).then(() => ok('完了ページ'), () => ng('送信後に完了ページへ行かない'));
    const d = p.sent[0] || { fields: {}, files: [] };
    expect(p.sent.length === 1 && d.fields.name && d.fields.email && d.files.length > 0, '内容と添付が1回だけ届く'); await p.context().close();
    // 3. 必須を1つずつ空にする → 送らずに、その欄へ移る
    p = await open(url, w, 'server'); await fill(p);
    for (const e of await p.form.locator('[required]').all()) {
      const t = await e.getAttribute('type'), n = await e.getAttribute('name'), v = t === 'checkbox' || t === 'file' ? '' : await e.inputValue();
      if (t === 'checkbox') await e.click(); else if (t === 'file') await e.setInputFiles([]); else await e.fill('');
      await p.btn.click(); await p.waitForTimeout(60);
      expect(!p.sent.length && await e.evaluate(x => x === document.activeElement), `必須「${n}」が空なら止まる`);
      if (t === 'checkbox') await e.click(); else if (t === 'file') await e.setInputFiles(file('a.pdf')); else await e.fill(v);
    }
    // 4. 受け口のエラー・通信できない → 理由が画面の中に出て、もう一度押せる
    for (const m of ['server', 'invalid', 'rate_limit', 'off']) {
      p.mode = m;
      // いちばん見えにくい位置（送信ボタンが画面の下端）に置いて、人と同じようにその場所を押す
      await p.btn.evaluate(b => b.scrollIntoView({ block: 'end' })); await p.waitForTimeout(450);
      expect(await p.btn.evaluate(b => { const r = b.getBoundingClientRect(); return [0.1, 0.5, 0.9].every(k => b.contains(document.elementFromPoint(r.x + r.width * k, r.y + r.height / 2))); }), '送信ボタンに、固定のボタンなどが重ならない');
      await p.btn.click(); await p.waitForFunction(() => document.querySelector('.form__error:not(.is-info)')); await p.waitForTimeout(60);
      const e = await error(p); expect(e && e.seen && await p.btn.isEnabled(), `エラー（${m}）が画面の中に出て、もう一度押せる`);
    }
    // 5. 送れないもの → 送る前に止める
    const stop = async m => { const n = p.sent.length; await p.btn.click(); await p.waitForTimeout(150); const e = await error(p); expect(p.sent.length === n && e && e.seen, m); };
    const mail = p.form.locator('input[name=email]'); await mail.fill('a@b'); { const n = p.sent.length; await p.btn.click(); await p.waitForTimeout(60); expect(p.sent.length === n && await mail.evaluate(x => x === document.activeElement), '途中までのメールアドレスを止める'); } await mail.fill('test@example.com');
    const f = p.form.locator('input[type=file]').first();
    await f.setInputFiles(file('a.svg')); await stop('受け取れない種類の添付を止める');
    await f.setInputFiles(file('a.pdf', 11 * 1024 * 1024)); await stop('10MBを超える添付を止める');
    if (await f.evaluate(e => e.multiple)) { await f.setInputFiles([1, 2, 3, 4, 5, 6].map(i => file(i + '.jpg'))); await stop('6つの添付を止める'); }
    // 6. 電話番号は、全角・記号の違いを受け付ける
    const tel = p.form.locator('input[type=tel]');
    if (await tel.count()) for (const v of ['09012345678', '０９０−１２３４−５６７８', '０９０ー１２３４ー５６７８', '090　1234　5678', '＋81 90 1234 5678', '（03）1234-5678', '090‐1234‐5678']) { await tel.fill(v); expect(await tel.evaluate(e => e.checkValidity()), `電話番号「${v}」`); }
    await p.context().close();
    // 7. 応答なし → 二重に押せず、2分で知らせる。戻るボタンで復元されたときは、もう一度押せる
    p = await open(url, w, 'hang'); await fill(p); await p.btn.click(); await p.waitForTimeout(100);
    expect(await p.btn.isDisabled(), '送信中は二重に押せない');
    await p.clock.fastForward(121000); await p.waitForTimeout(100); const e = await error(p); expect(e && /時間がかかって/.test(e.text) && await p.btn.isEnabled(), '応答がないとき2分で知らせる');
    await p.btn.click(); await p.evaluate(() => window.dispatchEvent(new PageTransitionEvent('pageshow', { persisted: true })));
    expect(await p.btn.isEnabled(), '戻るボタンのあと、もう一度押せる'); await p.context().close();
  };

  const jobs = PAGES.flatMap(u => [1280, 390].map(w => [u, w]));
  await Promise.all([0, 1, 2, 3].map(async h => { for (let i = h; i < jobs.length; i += 4) await check(...jobs[i]).catch(e => bad.push(jobs[i].join(' ') + 'px 点検が途中で止まった：' + e.message.split('\n')[0])); }));
  await browser.close(); server.close();
  console.log(`フォーム ${PAGES.length} ページ × PC・スマホ：合格 ${done.length} 件 ／ 問題 ${bad.length} 件`);
  [...new Set(bad)].forEach(x => console.log('× ' + x));
  process.exit(bad.length ? 1 : 0);
})();
