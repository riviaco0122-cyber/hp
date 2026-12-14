/**
 * RIVIA&CO.／アキヤド お問い合わせフォームの受け口（Google Apps Script）
 *
 * できること（すべて無料。あなたの Google アカウントの中で動く）
 *   1. サイトのフォームから送られた内容を受け取る（項目はフォームごとに違ってよい）
 *   2. 添付ファイルを Google ドライブのフォルダに保存する
 *   3. 内容を Google スプレッドシートに1件1行で記録する
 *   4. 社内（NOTIFY_TO）に通知メールを送る（返信すると、お客様に直接届く）
 *   5. お客様に自動返信（お礼）メールを送る
 *   6. 「サービス資料の請求」には、ドライブ上の資料（PDF）を自動返信に添付して送る（DOC_FILE_ID）
 *   7. メールマガジンの受け取りの同意（newsletter）をスプレッドシートの「メルマガ」列に記録する
 *      （配信そのものはしない。今後、配信サービスにつなぐ）
 *   8. サイトの診断（1分診断・物件の宿向き診断・宿の伸びしろ診断）の答えと結果を、同じスプレッドシートの
 *      シート「診断の記録」に1件1行で残す（名前・連絡先は受け取らない。メールは送らない）。
 *      相談フォームに診断IDが付いて届いたら、その診断の行の「相談」列に、いつ・どのフォームで相談したかを書く
 *      （仕様 docs/tools/diagnosis-log.md）
 *
 * 設置方法は docs/forms-setup-guide.md を参照。
 * このファイルを変えたら、Apps Script の画面で「デプロイ」→「デプロイを管理」→ 編集 →
 * バージョン「新バージョン」→「デプロイ」をする（URL は変わらない）。
 */

// ===== 設定（必要に応じて書き換える） =====
var CONFIG = {
  NOTIFY_TO: 'rivia.co0122@gmail.com',          // 社内通知の送り先（カンマ区切りで複数可）
  SENDER_NAME: '合同会社RIVIA&CO.',              // 自動返信メールの差出人名
  SITE_URL: 'https://rivia-co.com',
  FOLDER_NAME: 'RIVIA_お問い合わせ_添付ファイル',  // 添付ファイルを保存するドライブのフォルダ名
  SHEET_NAME: 'RIVIA_お問い合わせ一覧',            // 記録用スプレッドシートの名前
  MAX_TOTAL_BYTES: 10 * 1024 * 1024,              // 添付ファイルの合計の上限（10MB）
  MAX_FILES: 5,
  ALLOWED_EXT: ['pdf', 'doc', 'docx', 'xls', 'xlsx', 'ppt', 'pptx', 'jpg', 'jpeg', 'png', 'heic', 'gif', 'webp'],
  RATE_LIMIT_PER_10MIN: 3,                         // 同じメールアドレスから10分間に受け付ける件数
  // 資料請求の自動返信に添付する資料（Google ドライブのファイルID）。
  // 空のときは、スクリプト プロパティ「DOC_FILE_ID」を使う（差し替えはプロパティで行えば、プログラムの貼り直しは不要）
  DOC_FILE_ID: '',
  DOC_MAX_BYTES: 20 * 1024 * 1024                  // 添付できる資料の大きさの上限（Gmail の上限 25MB に余裕を持たせて 20MB）
};

// 「資料請求」と判断するフォームの値（tools/build.py のフォームの選択肢と一致させる）
//   コーポレート（contact.html）：ご相談カテゴリ（category）＝「サービス資料の請求」
//   アキヤド（media/contact.html）：ご相談の内容（複数選択。「、」でつながる）に「サービス資料がほしい」
var DOC_REQUEST_VALUES = ['サービス資料の請求', 'サービス資料がほしい'];
var DOC_REQUEST_KEYS = ['category', 'ご相談の内容', 'ご相談カテゴリ'];

// フォームの種類ごとの自動返信の文面（{name} はお名前に置き換わる）
var REPLY = {
  contact: {
    subject: '【RIVIA&CO.】お問い合わせを受け付けました',
    body: [
      '{name} 様',
      '',
      'このたびは合同会社RIVIA&CO.にお問い合わせいただき、ありがとうございます。',
      '以下の内容でお問い合わせを受け付けました。',
      '内容を確認のうえ、2営業日以内に担当者よりご連絡いたします。',
      '',
      '※ このメールは、お問い合わせを受け付けた時点で自動でお送りしています。',
      '※ 2営業日を過ぎても連絡がない場合は、お手数ですがこのメールにご返信ください。'
    ]
  },
  akiyado: {
    subject: '【アキヤド】お問い合わせを受け付けました',
    body: [
      '{name} 様',
      '',
      'このたびはアキヤド（運営：合同会社RIVIA&CO.）にお問い合わせいただき、ありがとうございます。',
      '以下の内容でお問い合わせを受け付けました。',
      '内容を確認のうえ、2営業日以内に担当者よりご連絡いたします。',
      '',
      '※ このメールは、お問い合わせを受け付けた時点で自動でお送りしています。',
      '※ 2営業日を過ぎても連絡がない場合は、お手数ですがこのメールにご返信ください。'
    ]
  },
  diagnosis: {
    subject: '【アキヤド】診断の結果をお送りします',
    pairsTitle: '診断の答えと結果',
    promoTitle: 'あわせて、アキヤドの記事もご覧ください',
    body: [
      '{name} 様',
      '',
      'アキヤド（運営：合同会社RIVIA&CO.）の診断をご利用いただき、ありがとうございます。',
      '診断の答えと結果を、下にまとめました。',
      '',
      '結果は、答えていただいた内容から出した目安です。実際に営業できるか、どれくらいの売上になるかは、用途地域や自治体の決まり、建物の状態によって変わるため、物件ごとに確かめる必要があります。',
      '',
      '結果を見て気になったことがあれば、無料相談をご利用ください。このメールにそのまま返信していただいても大丈夫です。営業はしません。',
      '',
      '※ このメールは、診断の画面で「くわしい結果を見る」を押された時点で、自動でお送りしています。'
    ]
  },
  careers: {
    subject: '【RIVIA&CO.】エントリーを受け付けました',
    body: [
      '{name} 様',
      '',
      'このたびは合同会社RIVIA&CO.の採用にご応募いただき、ありがとうございます。',
      '以下の内容でエントリーを受け付けました。',
      '内容を確認のうえ、担当者よりご連絡いたします。',
      '',
      '※ このメールは、エントリーを受け付けた時点で自動でお送りしています。'
    ]
  }
};
// 資料請求の自動返信の文面（{name} はお名前、{doc} は資料の案内の1文に置き換わる）
// subject は資料を添付できたとき、subjectNoDoc は添付できなかったとき（お客様には失敗を見せない）
var DOC_LINE = {
  attached: '資料（PDF）をこのメールに添付しましたので、ご確認ください。',
  later: '資料は、担当者より追ってお送りします。いましばらくお待ちください。'
};
var DOC_HIGHLIGHTS = [
  '【資料の見どころ】',
  '・サービスの全体像：空き家の再生から、宿の開業・運営まで、私たちがお手伝いできること',
  '・プラン：ご状況に合わせて選べるプランと、それぞれの違い',
  '・相談から開業までの流れ：ご相談のあと、どのような順番で進むか',
  '・よくある質問：はじめての方からよくいただく質問と、その答え'
];
var REPLY_DOC = {
  contact: {
    subject: '【RIVIA&CO.】サービス資料をお送りします',
    subjectNoDoc: '【RIVIA&CO.】資料のご請求を受け付けました',
    body: ['{name} 様', '', 'このたびは合同会社RIVIA&CO.のサービス資料をご請求いただき、ありがとうございます。', '{doc}', '']
      .concat(DOC_HIGHLIGHTS)
      .concat(['', '資料をご覧になって気になることがあれば、無料相談をご利用ください。まだ考えがまとまっていない段階でも大丈夫です。',
        '',
        '※ このメールは、ご請求を受け付けた時点で自動でお送りしています。',
        '※ お問い合わせ内容にご質問を書いていただいた場合は、2営業日以内に担当者よりご連絡いたします。']),
    cta: ['無料相談を申し込む', '/contact.html?category=operation'],
    promoTitle: '資料とあわせて、アキヤドもご覧ください'
  },
  akiyado: {
    subject: '【アキヤド】サービス資料をお送りします',
    subjectNoDoc: '【アキヤド】資料のご請求を受け付けました',
    body: ['{name} 様', '', 'このたびはアキヤド（運営：合同会社RIVIA&CO.）のサービス資料をご請求いただき、ありがとうございます。', '{doc}', '']
      .concat(DOC_HIGHLIGHTS)
      .concat(['', '資料をご覧になって気になることがあれば、無料相談をご利用ください。まだ考えがまとまっていない段階でも大丈夫です。',
        '',
        '※ このメールは、ご請求を受け付けた時点で自動でお送りしています。',
        '※ お問い合わせ内容にご質問を書いていただいた場合は、2営業日以内に担当者よりご連絡いたします。']),
    cta: ['アキヤドに無料で相談する', '/media/contact.html?category=operation'],
    promoTitle: '資料とあわせて、アキヤドの記事もご覧ください'
  }
};
var SIGNATURE = [
  '',
  '────────────────',
  '合同会社RIVIA&CO.',
  'https://rivia-co.com',
  '────────────────'
];

// 自動返信メールの下部に載せる、アキヤド（メディア）の案内。リンクには GA4 で効果を測るための utm を付ける
var PROMO = {
  title: 'ご連絡までの間に、アキヤドもご覧ください',
  lead: '空き家を手放す・任せる、自分で宿をはじめる・伸ばすときの悩みについて、宿を運営する私たちが悩みに沿って解説しているメディアです。',
  links: [
    ['空き家を手放したい方へ', '/media/guide-sell.html'],
    ['空き家を任せたい方へ', '/media/guide-use.html'],
    ['宿をはじめたい方へ', '/media/guide-side.html'],
    ['宿の運営を伸ばしたい方へ', '/media/guide-run.html'],
    ['空き家と民泊を、ゼロから体系的に学ぶ', '/media/learn.html']
  ],
  top: ['アキヤドのトップへ', '/media.html']
};
function promoUrl(path, formType) {
  return CONFIG.SITE_URL + path + (path.indexOf('?') >= 0 ? '&' : '?') + 'utm_source=autoreply&utm_medium=email&utm_campaign=' + formType;
}

// 画面に出したくない内部用の項目
var HIDDEN_KEYS = ['_subject', '_form', '_gotcha', 'website', '_hp', '_page'];
// お客様向けの自動返信には載せない項目（社内でだけ使う情報・お客様が入力していない項目）
var CUSTOMER_HIDDEN_KEYS = ['流入元', 'ご相談カテゴリ', 'プライバシーポリシーへの同意', 'privacy_agree', '診断ID', '来訪者ID'];
// 項目名の日本語表記
var LABELS = { name: 'お名前', email: 'メールアドレス', tel: '電話番号', company: '会社名', category: 'ご相談の種類', message: 'お問い合わせ内容', detail: '詳細', privacy_agree: 'プライバシーポリシーへの同意', newsletter: 'メールマガジン' };

// ===== 受け口 =====
function doPost(e) {
  try {
    // サイトの JS は JSON（text/plain）で送る。JS を通らない送信（JS が動かない環境や、フォームに直接送るボット）は
    // 「_hp=...&name=...」の形（URL エンコード）で届くので、JSON として読まずに e.parameter から項目を取る
    var raw = (e && e.postData && e.postData.contents) || '';
    var viaJs = /^\s*\{/.test(raw);
    var data = viaJs ? JSON.parse(raw) : { fields: (e && e.parameter) || {} };
    var fields = data.fields || {};
    var files = data.files || [];

    // 診断の記録（名前・メールを持たないので、ほかのフォームの検査より前に分ける）
    if (fields._form === 'diagnosis') return json(recordDiagnosis(fields));
    if (fields._form === 'diagnosis_lead') return json(recordDiagnosisLead(fields));

    // 迷惑送信の対策：人には見えない項目（_hp）に入力があれば「迷惑の疑い」として扱う。
    // ブラウザの自動入力で人が誤判定されることもあるので、捨てずに記録・社内通知し、自動返信だけ送らない。
    var suspected = !!(fields._hp || fields._gotcha || fields.website);
    // JS を通らずに届き、しかも _hp に入力があるものは、ほぼ確実にボット。記録だけして、通知メールは送らない
    if (suspected && !viaJs) {
      if (fields.name && fields.email) record(['contact', 'akiyado', 'careers'].indexOf(fields._form) >= 0 ? fields._form : 'contact', fields, [], true);
      return json({ ok: true });
    }

    var email = String(fields.email || '').trim();
    var name = String(fields.name || '').trim();
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ ok: false, error: 'invalid' });
    if (!suspected && !rateLimitOk(email)) return json({ ok: false, error: 'rate_limit' });

    var formType = ['contact', 'akiyado', 'careers'].indexOf(fields._form) >= 0 ? fields._form : 'contact';
    var saved = saveFiles(files, name);
    var row = record(formType, fields, saved, suspected);
    if (!suspected && fields['診断ID']) markDiagnosis(fields['診断ID'], formType, row);
    // 資料請求なら、自動返信に添付する資料を読み込む（迷惑の疑いのものには送らない）
    var doc = (!suspected && formType !== 'careers' && isDocRequest(fields)) ? loadDoc() : null;
    notify(formType, fields, saved, row, suspected, doc);
    if (!suspected) autoReply(formType, fields, doc);
    return json({ ok: true });
  } catch (err) {
    console.error(err);
    try { MailApp.sendEmail(CONFIG.NOTIFY_TO, '【要確認】フォームの受け付けでエラー', String(err && err.stack || err)); } catch (e2) {}
    return json({ ok: false, error: 'server' });
  }
}

// 動作確認用（ブラウザで URL を開くと ok と出る）
function doGet() {
  return json({ ok: true, service: 'rivia-forms', quota: MailApp.getRemainingDailyQuota() });
}

// ===== 部品 =====
// ----- 診断の記録（仕様 docs/tools/diagnosis-log.md）
var DIAG = {
  SHEET: '診断の記録',
  HEADER: ['日時', '診断ID', '診断', '来訪者ID', 'お名前', 'メール', '結果の要点', '答えと結果', '入口', '端末', 'サイト', '相談'],
  TOOLS: { 'minpaku-check': '民泊できる？1分診断', 'property-check': '物件の宿向き診断（不動産会社様）', 'yado-check': '宿の伸びしろ診断' },
  // 結果のメールの相談の案内（診断ごと）
  CTA: {
    'minpaku-check': ['アキヤドに無料で相談する', '/media/contact.html?from=diagnosis-mail'],
    'property-check': ['この物件の情報を送る', '/service-partnership.html?from=diagnosis-mail#send'],
    'yado-check': ['アキヤドに無料で相談する', '/media/contact.html?from=diagnosis-mail']
  },
  PER_EMAIL_10MIN: 10,     // 同じメールアドレスに10分間に送る結果のメールの件数
  PER_VISITOR_10MIN: 20,   // 同じ来訪者IDから10分間に受け付ける件数
  PER_ALL_10MIN: 300       // 全体で10分間に受け付ける件数（いたずらの大量送信で表が埋まらないように）
};

function getDiagSheet() {
  var ss = getSheet().getParent();
  var sh = ss.getSheetByName(DIAG.SHEET);
  if (!sh) {
    sh = ss.insertSheet(DIAG.SHEET);
    sh.appendRow(DIAG.HEADER);
    sh.setFrozenRows(1);
  }
  return sh;
}

// 表の計算式として読まれないように（= + - @ で始まる値の前に ' を付ける）。長すぎる値は切る
function cell(v, max) {
  var t = String(v == null ? '' : v).slice(0, max || 3000);
  return /^[=+\-@]/.test(t) ? "'" + t : t;
}

function countOk(key, limit) {
  var cache = CacheService.getScriptCache();
  var n = Number(cache.get(key) || 0);
  if (n >= limit) return false;
  cache.put(key, String(n + 1), 600);
  return true;
}

function recordDiagnosis(f) {
  if (!validDiag(f)) return { ok: false, error: 'invalid' };
  if (!countOk('dg_all', DIAG.PER_ALL_10MIN) || !countOk('dg_' + f.visitor_id, DIAG.PER_VISITOR_10MIN)) return { ok: false, error: 'rate_limit' };
  getDiagSheet().appendRow(diagRow(f, '', ''));
  return { ok: true };
}

function validDiag(f) {
  return /^D\d{6}-[a-z0-9]{8}$/.test(String(f.diag_id || '')) && /^V[a-z0-9]{8}$/.test(String(f.visitor_id || '')) && !!DIAG.TOOLS[f.tool];
}

function diagRow(f, name, email) {
  var now = Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyyy/MM/dd HH:mm');
  return [now, f.diag_id, DIAG.TOOLS[f.tool], f.visitor_id, cell(name, 100), cell(email, 200), cell(f.summary, 300), cell(f.memo),
    cell(f.from, 300), cell(f.device, 20), cell(f.host, 100), ''];
}

function findDiagRow(sh, id) {
  if (sh.getLastRow() < 2) return null;
  return sh.getRange(2, 2, sh.getLastRow() - 1, 1).createTextFinder(id).matchEntireCell(true).findNext();
}

// くわしい結果を開いた人：診断の行に名前とメールを書き（行がなければ足し）、結果のメールを送り、社内に知らせる
function recordDiagnosisLead(f) {
  if (!validDiag(f)) return { ok: false, error: 'invalid' };
  var name = String(f.name || '').trim(), email = String(f.email || '').trim();
  if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !String(f.privacy_agree || '').trim()) return { ok: false, error: 'invalid' };
  if (!countOk('dg_all', DIAG.PER_ALL_10MIN) || !countOk('dgm_' + Utilities.base64EncodeWebSafe(email.toLowerCase()).slice(0, 200), DIAG.PER_EMAIL_10MIN)) {
    return { ok: false, error: 'rate_limit' };
  }
  var sh = getDiagSheet(), hit = findDiagRow(sh, String(f.diag_id)), row;
  if (hit) {
    row = hit.getRow();
    sh.getRange(row, DIAG.HEADER.indexOf('お名前') + 1, 1, 2).setValues([[cell(name, 100), cell(email, 200)]]);
  } else {
    sh.appendRow(diagRow(f, name, email));
    row = sh.getLastRow();
  }
  var mailFields = { name: name, '診断': DIAG.TOOLS[f.tool], '答えと結果': String(f.memo || '').slice(0, 3000) };
  var t = {};
  Object.keys(REPLY.diagnosis).forEach(function (k) { t[k] = REPLY.diagnosis[k]; });
  t.cta = DIAG.CTA[f.tool];
  var mail = buildReply('diagnosis', mailFields, null, t);
  MailApp.sendEmail({ to: email, subject: mail.subject, body: mail.text, htmlBody: mail.html, name: CONFIG.SENDER_NAME, replyTo: CONFIG.NOTIFY_TO });
  MailApp.sendEmail({ to: CONFIG.NOTIFY_TO, subject: '【診断の結果を受け取り】' + name + ' 様（' + DIAG.TOOLS[f.tool] + '）', replyTo: email, name: 'RIVIA フォーム通知',
    body: ['診断の結果を受け取る操作がありました（相談のお申し込みではありません）。このメールに返信すると、お客様に直接届きます。', '',
      '・お名前：' + name, '・メール：' + email, '・診断ID：' + f.diag_id, '・入口：' + (f.from || ''), '', String(f.memo || ''), '',
      '■ 記録', 'スプレッドシート「' + CONFIG.SHEET_NAME + '」のシート「' + DIAG.SHEET + '」の ' + row + ' 行目'].join('\n') });
  return { ok: true };
}

// 相談フォームに診断IDが付いて届いたら、その診断の行の「相談」列に書く（見つからなければ何もしない）
function markDiagnosis(id, formType, row) {
  try {
    id = String(id);
    if (!/^D\d{6}-[a-z0-9]{8}$/.test(id)) return;
    var sh = getDiagSheet();
    var hit = findDiagRow(sh, id);
    if (!hit) return;
    var col = DIAG.HEADER.indexOf('相談') + 1;
    var now = Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyyy/MM/dd HH:mm');
    var c = sh.getRange(hit.getRow(), col), prev = String(c.getValue() || '');
    c.setValue((prev ? prev + '\n' : '') + now + ' ' + formType + '（「' + CONFIG.SHEET_NAME + '」の ' + row + ' 行目）');
  } catch (e) { console.error(e); }
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function rateLimitOk(email) {
  return countOk('rl_' + Utilities.base64EncodeWebSafe(email.toLowerCase()).slice(0, 200), CONFIG.RATE_LIMIT_PER_10MIN);
}

function getFolder() {
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty('FOLDER_ID');
  if (id) { try { return DriveApp.getFolderById(id); } catch (e) {} }
  var folder = DriveApp.createFolder(CONFIG.FOLDER_NAME);
  props.setProperty('FOLDER_ID', folder.getId());
  return folder;
}

function getSheet() {
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty('SHEET_ID');
  var ss = null;
  if (id) { try { ss = SpreadsheetApp.openById(id); } catch (e) {} }
  if (!ss) {
    ss = SpreadsheetApp.create(CONFIG.SHEET_NAME);
    props.setProperty('SHEET_ID', ss.getId());
    ss.getSheets()[0].appendRow(['受付日時', 'フォーム', 'お名前', 'メール', '内容（すべての項目）', '添付ファイル', '流入元', 'メルマガ']);
  }
  return ss.getSheets()[0];
}

function saveFiles(files, name) {
  var out = [];
  if (!files.length) return out;
  if (files.length > CONFIG.MAX_FILES) files = files.slice(0, CONFIG.MAX_FILES);
  var total = 0;
  var folder = null;
  var stamp = Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyyyMMdd-HHmm');
  files.forEach(function (f) {
    var ext = String(f.name || '').split('.').pop().toLowerCase();
    if (CONFIG.ALLOWED_EXT.indexOf(ext) < 0) { out.push({ name: f.name, error: '対応していない形式のため保存していません' }); return; }
    var bytes = Utilities.base64Decode(f.data || '');
    total += bytes.length;
    if (total > CONFIG.MAX_TOTAL_BYTES) { out.push({ name: f.name, error: '合計サイズの上限を超えたため保存していません' }); return; }
    folder = folder || getFolder();
    var blob = Utilities.newBlob(bytes, f.type || 'application/octet-stream', stamp + '_' + name + '_' + f.name);
    var file = folder.createFile(blob);  // 共有設定は「自分のみ」のまま（外部に公開しない）
    out.push({ name: f.name, url: file.getUrl() });
  });
  return out;
}

// 入力された項目を [項目名, 値] の一覧にする（空欄は省く）
function fieldPairs(fields, forCustomer) {
  var out = [];
  Object.keys(fields).forEach(function (k) {
    if (HIDDEN_KEYS.indexOf(k) >= 0) return;
    if (forCustomer && CUSTOMER_HIDDEN_KEYS.indexOf(k) >= 0) return;
    var v = String(fields[k] == null ? '' : fields[k]).trim();
    if (!v) return;
    out.push([LABELS[k] || k, v]);
  });
  return out;
}

function fieldLines(fields, forCustomer) {
  return fieldPairs(fields, forCustomer).map(function (p) {
    return p[1].indexOf('\n') >= 0 ? '■ ' + p[0] + '\n' + p[1] : '■ ' + p[0] + '：' + p[1];
  });
}

function esc(t) {
  return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// 見出し（1行目）に title の列がなければ末尾に足し、その列番号（1から）を返す。既存のシートの列は動かさない
function ensureColumn(sheet, title) {
  var lastCol = sheet.getLastColumn();
  if (lastCol > 0) {
    var header = sheet.getRange(1, 1, 1, lastCol).getValues()[0];
    var i = header.indexOf(title);
    if (i >= 0) return i + 1;
  }
  sheet.getRange(1, lastCol + 1).setValue(title);
  return lastCol + 1;
}

function record(formType, fields, saved, suspected) {
  var sheet = getSheet();
  var now = Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyyy/MM/dd HH:mm');
  var row = [now, (suspected ? '【迷惑の疑い】' : '') + formType, fields.name, fields.email, fieldLines(fields).join('\n\n'),
    saved.map(function (s) { return s.url || (s.name + '（' + s.error + '）'); }).join('\n'), fields['流入元'] || fields._page || ''];
  var newsCol = ensureColumn(sheet, 'メルマガ');
  while (row.length < newsCol) row.push('');
  row[newsCol - 1] = String(fields.newsletter || '').trim() ? '希望する' : '';
  sheet.appendRow(row);
  return sheet.getLastRow();
}

// ===== 資料請求 =====
function isDocRequest(fields) {
  return DOC_REQUEST_KEYS.some(function (k) {
    return String(fields[k] || '').split('、').some(function (v) { return DOC_REQUEST_VALUES.indexOf(v.trim()) >= 0; });
  });
}

// 資料のファイルID（CONFIG → スクリプト プロパティの順）。ドライブの URL がそのまま入っていても ID を取り出す
function getDocFileId() {
  var id = String(CONFIG.DOC_FILE_ID || '').trim();
  if (!id) {
    try { id = String(PropertiesService.getScriptProperties().getProperty('DOC_FILE_ID') || '').trim(); } catch (e) { id = ''; }
  }
  var m = id.match(/\/d\/([-\w]+)/);
  return m ? m[1] : id;
}

// 資料を読み込む。成功：{ ok: true, blob, name, size }、失敗：{ ok: false, error: 理由 }
function loadDoc() {
  var id = getDocFileId();
  if (!id) return { ok: false, error: 'DOC_FILE_ID が設定されていません' };
  try {
    var file = DriveApp.getFileById(id);
    var size = file.getSize();
    if (size > CONFIG.DOC_MAX_BYTES) return { ok: false, error: 'ファイルが大きすぎます（' + mb(size) + '。上限 ' + mb(CONFIG.DOC_MAX_BYTES) + '）' };
    return { ok: true, blob: file.getBlob(), name: file.getName(), size: size };
  } catch (e) {
    return { ok: false, error: 'ファイルを読み込めませんでした（ID が違う・削除された など）：' + String(e && e.message || e) };
  }
}

function mb(bytes) {
  return (Math.round(bytes / 1024 / 1024 * 10) / 10) + 'MB';
}

function docNoticeLine(doc) {
  if (!doc) return [];
  return doc.ok
    ? ['■ 資料：自動返信に「' + doc.name + '」（' + mb(doc.size) + '）を添付しました']
    : ['■ 資料の添付に失敗（DOC_FILE_ID 未設定など）：' + doc.error + '。お客様には「担当者より追ってお送りします」と案内したので、資料を手動で送ってください。'];
}

function notify(formType, fields, saved, row, suspected, doc) {
  var label = { contact: 'お問い合わせ', akiyado: 'アキヤドのお問い合わせ', careers: '採用エントリー' }[formType];
  var subject = (suspected ? '【迷惑の疑い】' : '') + '【' + label + '】' + fields.name + ' 様' + (fields._subject ? '（' + fields._subject + '）' : '');
  var body = [label + 'がありました。このメールに返信すると、お客様に直接届きます。']
    .concat(suspected ? ['', '※ ボット対策の隠し項目に入力があったため「迷惑の疑い」としています。お客様への自動返信は送っていません。内容が本物なら、このメールから返信してください。'] : [])
    .concat(doc ? [''].concat(docNoticeLine(doc)) : [])
    .concat([''])
    .concat(fieldLines(fields))
    .concat(['', '■ 添付ファイル'])
    .concat(saved.length ? saved.map(function (s) { return '- ' + s.name + '：' + (s.url || s.error); }) : ['なし'])
    .concat(['', '■ 記録', 'スプレッドシート「' + CONFIG.SHEET_NAME + '」の ' + row + ' 行目'])
    .join('\n');
  MailApp.sendEmail({ to: CONFIG.NOTIFY_TO, subject: subject, body: body, replyTo: fields.email, name: 'RIVIA フォーム通知' });
}

function autoReply(formType, fields, doc) {
  var mail = buildReply(formType, fields, doc);
  var attach = doc && doc.ok;
  var msg = { to: fields.email, subject: mail.subject, body: mail.text, htmlBody: mail.html, name: CONFIG.SENDER_NAME, replyTo: CONFIG.NOTIFY_TO };
  if (!attach) { MailApp.sendEmail(msg); return; }
  try {
    msg.attachments = [doc.blob];
    MailApp.sendEmail(msg);
  } catch (err) {
    // 添付つきで送れなかったときは、添付なし（「追ってお送りします」の文面）で送り直し、社内に知らせる
    var failed = { ok: false, error: '添付つきのメールを送れませんでした：' + String(err && err.message || err) };
    var plain = buildReply(formType, fields, failed);
    MailApp.sendEmail({ to: fields.email, subject: plain.subject, body: plain.text, htmlBody: plain.html, name: CONFIG.SENDER_NAME, replyTo: CONFIG.NOTIFY_TO });
    MailApp.sendEmail({ to: CONFIG.NOTIFY_TO, subject: '【要確認】資料の添付に失敗（' + fields.name + ' 様）', body: docNoticeLine(failed).join('\n'), replyTo: fields.email, name: 'RIVIA フォーム通知' });
  }
}

// 自動返信の件名・本文（文字の版・HTML の版）を作る。doc があれば資料請求の文面にする
// tpl を渡すと、その文面を使う（診断の結果のメールで、診断ごとに相談の案内を変えるため）
function buildReply(formType, fields, doc, tpl) {
  var isDoc = !!doc && !!REPLY_DOC[formType];
  var t = tpl || (isDoc ? REPLY_DOC[formType] : (REPLY[formType] || REPLY.contact));
  var subject = isDoc && !doc.ok ? t.subjectNoDoc : t.subject;
  var promoTitle = t.promoTitle || PROMO.title;
  var name = String(fields.name).trim();
  var pairs = fieldPairs(fields, true).filter(function (p) { return !t.pairsTitle || p[0] !== LABELS.name; });
  var pairsTitle = t.pairsTitle || 'お問い合わせ内容';
  var docLine = isDoc ? (doc.ok ? DOC_LINE.attached : DOC_LINE.later) : '';
  var lines = t.body.map(function (l) { return l.replace(/\{name\}/g, name).replace(/\{doc\}/g, docLine); });
  var ctaUrl = t.cta ? promoUrl(t.cta[1], formType) : '';

  // 文字だけの版（HTML を表示できないメールソフト向け）
  // 相談の導線は「※」の注記より前に置く
  var textLines = lines.slice();
  if (t.cta) {
    var firstNote = textLines.findIndex(function (l) { return l.indexOf('※') === 0; });
    if (firstNote < 0) firstNote = textLines.length;
    textLines.splice(firstNote, 0, '▶ ' + t.cta[0], '  ' + ctaUrl, '');
  }
  var text = textLines.concat(['', '【' + pairsTitle + '】'])
    .concat(pairs.map(function (p) { return p[1].indexOf('\n') >= 0 ? '・' + p[0] + '\n' + p[1] : '・' + p[0] + '：' + p[1]; }))
    .concat(['', '――――――――――――――', '■ ' + promoTitle, PROMO.lead])
    .concat(PROMO.links.concat([PROMO.top]).map(function (l) { return '・' + l[0] + '\n  ' + promoUrl(l[1], formType); }))
    .concat(SIGNATURE).join('\n');

  // HTML の版（スマホでも読みやすいように、段落と表で整える）
  var notes = lines.filter(function (l) { return l.indexOf('※') === 0; });
  var paras = lines.filter(function (l) { return l.indexOf('※') !== 0; }).join('\n').split(/\n\s*\n/);
  var html = '<div style="font-family:-apple-system,BlinkMacSystemFont,\'Hiragino Sans\',\'Noto Sans JP\',sans-serif;font-size:15px;line-height:1.8;color:#111;max-width:600px;">'
    + paras.map(function (p) { return '<p style="margin:0 0 16px;">' + esc(p).replace(/\n/g, '<br>') + '</p>'; }).join('')
    + (t.cta ? '<p style="margin:8px 0 24px;"><a href="' + ctaUrl + '" style="display:inline-block;padding:12px 22px;background:#1A472A;color:#fff;text-decoration:none;border-radius:4px;font-size:15px;">' + esc(t.cta[0]) + ' &rarr;</a></p>' : '')
    + '<p style="margin:24px 0 8px;font-weight:bold;">' + esc(pairsTitle) + '</p>'
    + '<table style="width:100%;border-collapse:collapse;font-size:14px;">'
    + pairs.map(function (p) {
      return '<tr><th style="text-align:left;vertical-align:top;white-space:nowrap;padding:8px 12px 8px 0;border-top:1px solid #eee;color:#555;font-weight:normal;">' + esc(p[0])
        + '</th><td style="padding:8px 0;border-top:1px solid #eee;word-break:break-all;">' + esc(p[1]).replace(/\n/g, '<br>') + '</td></tr>';
    }).join('')
    + '</table>'
    + (notes.length ? '<p style="margin:24px 0 0;font-size:13px;color:#666;">' + notes.map(esc).join('<br>') + '</p>' : '')
    + '<div style="margin:32px 0 0;padding:20px;background:#f6f7f5;border-radius:6px;">'
    + '<p style="margin:0 0 6px;font-weight:bold;font-size:15px;">' + esc(promoTitle) + '</p>'
    + '<p style="margin:0 0 12px;font-size:13px;color:#555;">' + esc(PROMO.lead) + '</p>'
    + PROMO.links.map(function (l) {
      return '<a href="' + promoUrl(l[1], formType) + '" style="display:block;padding:10px 0;border-top:1px solid #e3e6e1;color:#1A472A;text-decoration:none;font-size:14px;">' + esc(l[0]) + ' &rarr;</a>';
    }).join('')
    + '<a href="' + promoUrl(PROMO.top[1], formType) + '" style="display:inline-block;margin-top:12px;padding:10px 18px;background:#1A472A;color:#fff;text-decoration:none;border-radius:4px;font-size:14px;">' + esc(PROMO.top[0]) + '</a>'
    + '</div>'
    + '<p style="margin:32px 0 0;padding-top:16px;border-top:1px solid #eee;font-size:13px;color:#555;">合同会社RIVIA&amp;CO.<br><a href="' + CONFIG.SITE_URL + '" style="color:#1A472A;">' + CONFIG.SITE_URL.replace('https://', '') + '</a></p>'
    + '</div>';

  return { subject: subject, text: text, html: html };
}

// 設置したあと、Apps Script の画面で一度だけ実行する（権限の許可と、フォルダ・スプレッドシートの作成）
function setup() {
  var f = getFolder();
  var s = getSheet();
  console.log('フォルダ: ' + f.getUrl());
  console.log('スプレッドシート: ' + s.getParent().getUrl());
  console.log('メルマガ列: ' + ensureColumn(s, 'メルマガ') + ' 列目');
  console.log('今日あと送れるメール数: ' + MailApp.getRemainingDailyQuota());
  // 資料請求の自動返信に添付する資料
  var id = getDocFileId();
  if (!id) {
    console.log('資料（DOC_FILE_ID）: 未設定。資料請求には添付なしでお礼を送り、社内通知で知らせます。');
    console.log('  設定方法: 資料の PDF をドライブに入れ、URL の /d/ と /view の間の文字列（ファイルID）を、');
    console.log('  左の歯車「プロジェクトの設定」→「スクリプト プロパティ」に、プロパティ「DOC_FILE_ID」・値「ファイルID」で保存する。');
  } else {
    var d = loadDoc();
    console.log(d.ok ? '資料（DOC_FILE_ID）: 「' + d.name + '」（' + mb(d.size) + '）を添付します' : '資料（DOC_FILE_ID）: 読み込めません → ' + d.error);
  }
}
