/**
 * RIVIA&CO. Corporate Site
 */
(function () {
  'use strict';

  window.RIVIA_READY = true;
  var EN = document.documentElement.lang === 'en';  // 英語ページかどうか（一部の文言を切り替える）
  document.documentElement.classList.add('js');

  /**
   * Header の下線
   */
  var header = document.querySelector('.header');
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('is-scrolled', y > 10);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /**
   * スマホ：右上のメニューボタン（3本線）で全画面メニューを開閉
   */
  // アキヤド：ヘッダーのボタン（3本線）でメニューを開閉する（PC・スマホ共通）
  var mmenuBtn = document.querySelector('.mmenu-btn');
  var mheader = document.querySelector('.header--media');
  if (mmenuBtn && mheader) {
    var setMmenu = function (open) {
      mheader.classList.toggle('is-mnav-open', open);
      document.documentElement.classList.toggle('is-menu-open', open);
      mmenuBtn.setAttribute('aria-expanded', String(open));
      mmenuBtn.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
    };
    mmenuBtn.addEventListener('click', function () { setMmenu(!mheader.classList.contains('is-mnav-open')); });
    mheader.querySelectorAll('.mnav a').forEach(function (a) { a.addEventListener('click', function () { setMmenu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMmenu(false); });
    // PC：メニューの外をクリックしたら閉じる
    document.addEventListener('click', function (e) { if (mheader.classList.contains('is-mnav-open') && !mheader.contains(e.target)) setMmenu(false); });
  }
  // アキヤド：PC のヘッダーの「状況から選ぶ」（押すと4つのガイドが開く。外を押す・Esc・フォーカスが外れると閉じる）
  var drop = document.querySelector('.mtabs__drop');
  if (drop) {
    var dropBtn = drop.querySelector('button');
    var setDrop = function (open) { dropBtn.setAttribute('aria-expanded', String(open)); };
    dropBtn.addEventListener('click', function () { setDrop(dropBtn.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('click', function (e) { if (!drop.contains(e.target)) setDrop(false); });
    drop.addEventListener('focusout', function (e) { if (e.relatedTarget && !drop.contains(e.relatedTarget)) setDrop(false); });
    drop.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setDrop(false); dropBtn.focus(); } });
  }
  // アキヤド：切り替え（トップの「ご自身の状況から選ぶ」）。左右の矢印・Home・End でも選べる
  document.querySelectorAll('[data-tabs]').forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.classList.toggle('is-on', on);
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).classList.toggle('is-on', on);
      });
      if (focus) tab.focus();
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault();
        select(tabs[(to + tabs.length) % tabs.length], true);
      });
    });
  });
  // アキヤド：横に送る行（.mrail）の前後のボタン。1画面分ずつ送り、端では押せなくする
  document.querySelectorAll('.mrail').forEach(function (rail) {
    var list = rail.querySelector('.mrail__list'), wrap = document.createElement('div');
    wrap.className = 'mrail__btns';
    var make = function (cls, label, dir) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'mrail__btn mrail__btn--' + cls; b.setAttribute('aria-label', label);
      b.addEventListener('click', function () { list.scrollBy({ left: dir * list.clientWidth, behavior: 'smooth' }); });
      wrap.appendChild(b);
      return b;
    };
    var prev = make('prev', '前の記事を見る', -1), next = make('next', '次の記事を見る', 1);
    var sync = function () {
      prev.disabled = list.scrollLeft < 4;
      next.disabled = list.scrollLeft + list.clientWidth > list.scrollWidth - 4;
    };
    rail.insertBefore(wrap, list);
    list.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });
  var menuBtn = document.querySelector('.menu-btn');
  function setMenu(open) {
    if (!menuBtn || !header) return;
    header.classList.toggle('is-menu-open', open);
    document.documentElement.classList.toggle('is-menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', EN ? (open ? 'Close menu' : 'Open menu') : (open ? 'メニューを閉じる' : 'メニューを開く'));
    if (!open) closeSubnav();
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      setMenu(!header.classList.contains('is-menu-open'));
    });
    document.querySelectorAll('.gnav a').forEach(function (a) {
      a.addEventListener('click', function () { setMenu(false); });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') setMenu(false);
    });
    window.matchMedia('(min-width: 900px)').addEventListener('change', function (mq) {
      if (mq.matches) setMenu(false);
    });
  }

  /**
   * Service ドロップダウン
   * PC はホバーで開き、タップ・クリック・キーボードでも開閉できる
   */
  var subItems = document.querySelectorAll('.gnav__item--has-sub');
  subItems.forEach(function (item) {
    var trigger = item.querySelector('.gnav__link');
    trigger.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !item.classList.contains('is-open');
      item.classList.toggle('is-open', open);
      trigger.setAttribute('aria-expanded', String(open));
    });
  });

  // Serviceメニュー：お客様の立場（個人／法人・事業者）のタブ切り替え
  document.querySelectorAll('.subnav__tab').forEach(function (tab) {
    tab.addEventListener('click', function (e) {
      e.stopPropagation();
      var menu = tab.closest('.subnav');
      menu.querySelectorAll('.subnav__tab').forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', String(on));
        document.getElementById(t.getAttribute('aria-controls')).classList.toggle('is-active', on);
      });
    });
  });

  function closeSubnav() {
    subItems.forEach(function (item) {
      item.classList.remove('is-open');
      item.querySelector('.gnav__link').setAttribute('aria-expanded', 'false');
    });
  }
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.gnav__item--has-sub')) closeSubnav();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeSubnav();
  });

  /**
   * スクロールに応じたフェードイン
   * 画面内に入った要素、またはすでに通り過ぎた要素はすべて表示する
   * （ページ内リンクでの移動や高速スクロールでも表示抜けが起きないようにする）
   */
  var ticking = false;
  function revealInView() {
    ticking = false;
    var limit = window.innerHeight * 0.92;
    document.querySelectorAll('.reveal:not(.is-visible)').forEach(function (el) {
      if (el.getBoundingClientRect().top < limit) el.classList.add('is-visible');
    });
  }
  function requestReveal() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(revealInView);
    }
  }
  // 最初の画面に入っている要素は、待たずにすぐ表示する（ふわっと出す演出は、スクロールして出てくる所だけ）。
  // 最初の写真や見出しまで演出を待たせると、写真が届いても見えない時間が長くなるため（2026-12-04 の速さの点検。LCP）
  (function () {
    var limit = window.innerHeight;
    document.querySelectorAll('.reveal:not(.is-visible)').forEach(function (el) {
      if (el.getBoundingClientRect().top < limit) el.classList.add('is-visible', 'no-fade');
    });
  })();
  window.addEventListener('scroll', requestReveal, { passive: true });
  window.addEventListener('resize', requestReveal);
  window.addEventListener('hashchange', requestReveal);
  requestReveal();

  /**
   * Contact: 相談ボタンから遷移した場合、ご相談カテゴリを自動選択
   * 例) contact.html?category=operation
   */
  // アキヤドのお問い合わせ：押したボタンに合わせて「ご相談の内容」に先にチェックを入れる
  var mchecks = document.querySelectorAll('.mform__check input[data-keys]');
  if (mchecks.length && window.URLSearchParams) {
    var mcat = new URLSearchParams(location.search).get('category');
    var mmsg = document.getElementById('m-message');
    // 選んだご相談の内容に合わせて、詳細欄に書き方の例（テンプレート）を入れる。自分で書き換えたあとは上書きしない
    var lastTpl = '';
    var fillTemplate = function () {
      if (!mmsg || (mmsg.value && mmsg.value !== lastTpl)) return;
      lastTpl = Array.prototype.filter.call(mchecks, function (c) { return c.checked; })
        .map(function (c) { return c.getAttribute('data-template'); }).join('\n');
      mmsg.value = lastTpl;
    };
    mchecks.forEach(function (c) { c.addEventListener('change', fillTemplate); });
    if (mcat) mchecks.forEach(function (c) { if (c.getAttribute('data-keys').split(' ').indexOf(mcat) >= 0) c.checked = true; });
    fillTemplate();
  }
  // コーポレートのお問い合わせ：ご相談カテゴリを選ぶと、内容欄に書き方の例を入れる（自分で書き換えたあとは上書きしない）
  var CORP_TEMPLATES = EN ? {} : {
    operation: '【空き家再生事業について】\n・物件の所在地：\n・物件の状況（空き家・相続など）：\n・ご希望（売りたい／貸したい／まだ決めていない）：\n',
    management: '【宿泊施設の開業・運営支援について】\n・物件の有無（ある／探している）：\n・はじめたい宿のイメージ：\n・任せたい範囲（開業準備のみ／運営まで）：\n',
    partnership: '【不動産事業者様との協業について】\n・会社名・ご担当：\n・ご紹介・ご相談したい物件や案件：\n・ご希望の協業の形：\n',
    marketing: '【WEB集客支援について】\n・事業・施設の概要：\n・今の集客の課題：\n・ご予算の目安：\n',
    recruit: '【WEB採用支援について】\n・募集したい職種・人数：\n・今の採用の課題：\n・採用したい時期：\n',
    property: '【物件についてのご相談】\n・物件の所在地：\n・物件の種類・状況（空き家・相続・賃貸中など）：\n・気になっていること：\n',
    other: '',
    document: 'サービス資料を希望します。\n'
  };
  // ご相談カテゴリ（カードで選ぶ）：立場のタブ切り替え、選んだカテゴリに合わせた書き出し、URL の ?category= で選んだ状態にする
  var picker = document.querySelector('.catpick');
  var corpMsg = document.getElementById('message'), corpLast = '';
  var corpFill = function (key) {
    if (!corpMsg) return;
    var tpl = CORP_TEMPLATES[key] || '';
    if (corpMsg.value && corpMsg.value !== corpLast) return;
    corpMsg.value = corpLast = tpl;
  };
  if (picker) {
    var tabs = picker.querySelectorAll('.catpick__tab'), panels = picker.querySelectorAll('.catpick__panel');
    var showWho = function (who) {
      tabs.forEach(function (t) { t.setAttribute('aria-selected', String(t.getAttribute('data-who') === who)); });
      panels.forEach(function (p) { p.hidden = p.getAttribute('data-who') !== who; });
    };
    tabs.forEach(function (t) { t.addEventListener('click', function () { showWho(t.getAttribute('data-who')); }); });
    picker.addEventListener('change', function (ev) {
      if (ev.target.name === 'category') corpFill(ev.target.getAttribute('data-key'));
    });
    showWho('personal');
    var param = window.URLSearchParams ? new URLSearchParams(window.location.search).get('category') : '';
    if (param && /^[a-z]+$/.test(param)) {
      // 個人向けにもある事業は個人のタブで、法人向けだけの事業は法人のタブで選ぶ
      var radio = picker.querySelector('.catpick__panel[data-who="personal"] input[data-key="' + param + '"]') ||
                  picker.querySelector('input[data-key="' + param + '"]');
      if (radio) {
        radio.checked = true;
        var panel = radio.closest('.catpick__panel');
        if (panel) showWho(panel.getAttribute('data-who'));
        // 資料請求から来た場合は、本文を書かなくても送れるように入れておく
        corpFill(param);
      }
    }
  }

  /**
   * Media: 公開日を迎えていない記事は表示しない（予約公開）
   * 各カードの data-date（YYYY-MM-DD）と今日の日付を比べる
   */
  var now = new Date();
  var today = now.getFullYear() + '-' + ('0' + (now.getMonth() + 1)).slice(-2) + '-' + ('0' + now.getDate()).slice(-2);
  // 確認用: URL に ?preview=1 を付けると、公開日前の記事も表示する（人がプレビューで新記事を確かめるため）。
  // スマホのアプリ内ブラウザなどで sessionStorage が使えなくても、URL に付いていれば必ず効く
  var previewOn = /[?&]preview=1(&|$)/.test(location.search);
  try {
    if (previewOn) sessionStorage.setItem('akiyadoPreview', '1');
    else if (sessionStorage.getItem('akiyadoPreview') === '1') previewOn = true;
  } catch (e) {}
  if (previewOn) today = '2999-12-31';
  // 公開日前の記事ページを直接開いた場合も、転送はしない（記事はそのまま表示する）。
  // 以前は記事一覧へ JS で転送していたが、Google が記事内のリンクからページを見つけて開くと
  // 「ページにリダイレクトがあります」と記録され、公開日を過ぎてもインデックスされにくくなるため（2026-10-22）
  document.querySelectorAll('.media-card[data-date]').forEach(function (c) {
    if (c.getAttribute('data-date') > today) {
      c.setAttribute('data-future', '');
      c.hidden = true;
    }
  });
  // トップ・サービス・記事下の記事一覧: 公開済みの先頭 N 件だけ表示
  document.querySelectorAll('.media-grid[data-limit]').forEach(function (grid) {
    var limit = parseInt(grid.getAttribute('data-limit'), 10) || 3;
    var published = Array.prototype.slice.call(grid.querySelectorAll('.media-card:not([data-future])'));
    published.forEach(function (c, i) { c.hidden = i >= limit; });
    if (!published.length) {
      var section = grid.closest('.section');
      if (section) section.hidden = true;
    }
  });

  // よくある悩み：公開前の記事への質問は出さない
  // 基礎から学ぶ：公開前の記事は隠し、記事がひとつもない章も隠す
  document.querySelectorAll('.lchap__list li[data-date]').forEach(function (li) {
    if (li.getAttribute('data-date') > today) li.hidden = true;
  });
  document.querySelectorAll('.lchap').forEach(function (ch) {
    if (!ch.querySelector('.lchap__list li:not([hidden])')) ch.hidden = true;
  });
  // 章を隠したあとは、残った章を第1章から数え直す（番号が飛ばないように）
  document.querySelectorAll('.lchaps').forEach(function (list) {
    var n = 0;
    list.querySelectorAll('.lchap').forEach(function (ch) {
      if (ch.hidden) return;
      n += 1;
      var no = ch.querySelector('.lchap__no');
      if (no) no.textContent = '第' + n + '章';
    });
  });
  document.querySelectorAll('[data-fold-sp] > li[data-date]').forEach(function (li) {
    if (li.getAttribute('data-date') > today) li.hidden = true;
  });
  // スマホでは、長い一覧（事例・よくある悩み）を先頭の数件だけ出し、残りはボタンで開く（件数は data-fold-sp）
  if (window.matchMedia('(max-width: 899px)').matches) {
    document.querySelectorAll('[data-fold-sp]').forEach(function (list) {
      var keep = parseInt(list.getAttribute('data-fold-sp'), 10) || 5;
      var rest = Array.prototype.slice.call(list.querySelectorAll(':scope > li:not([hidden])')).slice(keep);
      if (!rest.length) return;
      rest.forEach(function (li) { li.hidden = true; });
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'mfold__more';
      var label = list.getAttribute('data-fold-text'); // 例：「残りの{n}本を見る ＋」（基礎から学ぶの章）
      btn.textContent = label ? label.replace('{n}', rest.length) : 'ほかの' + (list.classList.contains('mq') ? '悩み' : '事例') + 'も見る（' + rest.length + '件）';
      btn.addEventListener('click', function () {
        rest.forEach(function (li) { li.hidden = false; });
        btn.remove();
      });
      list.after(btn);
    });
  }
  // お問い合わせ：電話番号は、お電話・オンライン面談を希望したときだけ必須にする（メールを希望する人の入力の手間を減らす）
  document.querySelectorAll('input[data-tel-when]').forEach(function (tel) {
    var form = tel.form, mark = form && form.querySelector('[data-tel-mark]');
    var sync = function () {
      var c = form.querySelector('input[name="ご希望の連絡方法"]:checked'), need = !!c && c.value !== 'メール';
      tel.required = need;
      if (mark) { mark.textContent = need ? '必須' : '任意'; mark.classList.toggle('is-req', need); }
    };
    form.addEventListener('change', function (e) { if (e.target.name === 'ご希望の連絡方法') sync(); });
    sync();
  });
  // 計測：フォームに入力し始めた（1回だけ）・電話とメールのリンクを押した（コンサルの指摘 12-1。個人情報は送らない）
  document.querySelectorAll('form').forEach(function (f) {
    var started = false;
    f.addEventListener('input', function () { if (started) return; started = true; track('form_start', { form: f.id || f.className.split(' ')[0] || 'form' }); });
  });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"], a[href^="mailto:"]');
    if (a) track(a.getAttribute('href').indexOf('tel:') === 0 ? 'click_tel' : 'click_email', {});
  });
  // ガイド：公開前の記事は「公開予定」として表示し、リンクにしない
  document.querySelectorAll('.gitem[data-date]').forEach(function (li) {
    var d = li.getAttribute('data-date');
    if (d <= today) return;
    var link = li.querySelector('a');
    var box = document.createElement('div');
    box.className = link.className;
    box.innerHTML = link.innerHTML;
    var meta = box.querySelector('.gitem__meta');
    if (meta) {
      meta.className = 'gitem__soon';
      meta.textContent = Number(d.slice(5, 7)) + '月' + Number(d.slice(8, 10)) + '日 公開予定';
    }
    li.replaceChild(box, link);
    li.classList.add('is-upcoming');
  });
  // ガイド：1つの Step に記事が多いときは、先頭の3件だけ見せて「残りを見る」で開く（ボタンはトップの「ほかの事例も見る」と同じ形）
  document.querySelectorAll('.gsteps[data-fold]').forEach(function (list) {
    var keep = parseInt(list.getAttribute('data-fold'), 10) || 3;
    var items = Array.prototype.slice.call(list.querySelectorAll('.gitem'));
    if (items.length <= keep + 1) return;
    var rest = items.slice(keep);
    rest.forEach(function (li) { li.hidden = true; });
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'mfold__more';
    btn.setAttribute('aria-expanded', 'false');
    btn.textContent = '残りの' + rest.length + '本を見る ＋';
    btn.addEventListener('click', function () {
      rest.forEach(function (li) { li.hidden = false; });
      btn.remove();
    });
    list.after(btn);
  });
  // 記事ページのガイド欄：公開前の記事は出さない
  // 前後の記事は、公開済みの記事の中で決める
  document.querySelectorAll('.guide-box').forEach(function (box) {
    var items = Array.prototype.slice.call(box.querySelectorAll('.guide-box__list li'));
    items.forEach(function (li) { if (li.getAttribute('data-date') > today) li.hidden = true; });
    var shown = items.filter(function (li) { return !li.hidden; });
    var i = shown.findIndex(function (li) { return li.hasAttribute('aria-current'); });
    // 5件を超えるときは、この記事とその前後の3件だけ見せ、残りは「ほかの◯本を見る」で開く
    if (shown.length <= 5 || i < 0) return;
    var rest = shown.filter(function (li, k) { return Math.abs(k - i) > 1; });
    if (rest.length < 2) return;
    rest.forEach(function (li) { li.hidden = true; });
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'guide-steps__more guide-box__more';
    btn.setAttribute('aria-expanded', 'false');
    btn.textContent = 'ほかの' + rest.length + '本を見る ＋';
    btn.addEventListener('click', function () {
      rest.forEach(function (li) { li.hidden = false; });
      btn.remove();
    });
    box.querySelector('.guide-box__list').after(btn);
  });
  // シェア：リンクをコピー
  document.querySelectorAll('.share__copy').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var url = btn.getAttribute('data-url');
      var done = function () { btn.textContent = 'コピーしました'; setTimeout(function () { btn.textContent = 'リンクをコピー'; }, 2000); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, function () { window.prompt('URLをコピーしてください', url); });
      else window.prompt('URLをコピーしてください', url);
    });
  });
  // 旧URL（media.html?cat=○○）はカテゴリ一覧へ
  if (window.URLSearchParams && document.querySelector('.mnav') && /media\.html$/.test(location.pathname)) {
    var oldCat = new URLSearchParams(location.search).get('cat');
    if (oldCat && /^[a-z]+$/.test(oldCat) && document.querySelector('a[href$="category-' + oldCat + '.html"]')) location.replace(new URL('media/category-' + oldCat + '.html', location.href).href);
  }

  /**
   * 計測（GA4）：相談ボタン・ガイド・検索の利用を記録し、どこから問い合わせにつながったかを見えるようにする
   */
  var track = function (name, params) { if (typeof window.gtag === 'function') window.gtag('event', name, params); };
  // 解説動画の再生（最初の1回だけ）と、最後まで見たか
  document.querySelectorAll('video[data-video]').forEach(function (v) {
    var started = false;
    v.addEventListener('play', function () { if (!started) { started = true; track('video_play', { video_name: v.getAttribute('data-video'), page_path: location.pathname }); } });
    v.addEventListener('ended', function () { track('video_complete', { video_name: v.getAttribute('data-video'), page_path: location.pathname }); });
  });
  // 1分診断の1問目を選んで始めるフォーム（トップ・ガイド・プランのページ）
  document.querySelectorAll('form.mstart').forEach(function (f) {
    f.addEventListener('submit', function () { track('cta_click', { cta_position: f.getAttribute('data-cta'), link_text: '診断をはじめる', page_path: location.pathname }); });
  });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var href = a.getAttribute('href');
    if (/contact\.html/.test(href)) {
      track('cta_click', { cta_position: a.getAttribute('data-cta') || a.className || 'link', link_text: a.textContent.trim().slice(0, 40), page_path: location.pathname });
    } else if (/guide-[a-z]+\.html/.test(href)) {
      track('select_guide', { guide: href.match(/guide-([a-z]+)/)[1], page_path: location.pathname });
    }
  });
  // 記事の目次：スマホでは折りたたみ（既定）、PC幅では開いておく
  var tocDetails = document.querySelector('.toc__details');
  if (tocDetails && window.matchMedia('(min-width: 900px)').matches) tocDetails.open = true;
  // PC の右の目次：今読んでいる節に印を付ける（画面の上から3割の線を越えた最後の節）
  if (tocDetails && 'IntersectionObserver' in window) {
    var tocLinks = Array.prototype.slice.call(tocDetails.querySelectorAll('a[href^="#"]'));
    var tocSecs = tocLinks.map(function (l) { return document.getElementById(l.getAttribute('href').slice(1)); });
    var markToc = function () {
      var line = window.innerHeight * 0.3, cur = -1;
      tocSecs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top < line) cur = i; });
      tocLinks.forEach(function (l, i) { l.classList.toggle('is-current', i === cur); });
    };
    var tocSpyTick = false;
    window.addEventListener('scroll', function () {
      if (tocSpyTick) return;
      tocSpyTick = true;
      requestAnimationFrame(function () { markToc(); tocSpyTick = false; });
    }, { passive: true });
    markToc();
  }
  // 「目次に戻る」：目次より下で、上にスクロールしたときだけ右下に出す（読み進めている間は、読んでいる行を隠さない。
  // スマホで読む一般の方に負担をかけない形。docs/seo/benchmark-2026-11-12.md）。押したら目次を開く
  var toToc = document.querySelector('.to-toc'), tocNav = document.getElementById('toc');
  if (toToc && tocNav) {
    var lastY = window.scrollY, tocTick = false;
    window.addEventListener('scroll', function () {
      if (tocTick) return;
      tocTick = true;
      requestAnimationFrame(function () {
        var y = window.scrollY, below = tocNav.getBoundingClientRect().bottom < 0;
        if (!below) toToc.hidden = true;
        else if (y < lastY - 4) toToc.hidden = false;   // 上へ戻ろうとしている
        else if (y > lastY + 4) toToc.hidden = true;    // 読み進めている
        lastY = y; tocTick = false;
      });
    }, { passive: true });
    toToc.addEventListener('click', function () { if (tocDetails) tocDetails.open = true; toToc.hidden = true; });
  }
  // 会社のサービスページ：かんたんフォームが見えている間は、下に固定した相談ボタンを隠す（重なりを防ぐ）
  var fixedCta = document.querySelector('.fixed-cta'), qforms = document.querySelectorAll('.qform');
  if (qforms.length && fixedCta && 'IntersectionObserver' in window) {
    var visible = new Set();
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) visible.add(x.target); else visible.delete(x.target); });
      fixedCta.classList.toggle('is-hidden', visible.size > 0);
    }, { threshold: 0.05 });
    qforms.forEach(function (t) { io.observe(t); });
  }
  // お問い合わせフォーム：流入元（例：アキヤドの記事）を一緒に送る
  var fromField = document.getElementById('from-field');
  if (fromField && window.URLSearchParams) {
    var from = new URLSearchParams(location.search).get('from');
    var ref = document.referrer && document.referrer.indexOf(location.host) >= 0 ? document.referrer.replace(/^https?:\/\/[^/]+/, '') : '';
    fromField.value = [from, ref].filter(Boolean).join(' / ');
  }

  /**
   * Media: 記事検索（media/search.html?q=…）
   * js/media-index.js の索引から、すべてのキーワードを含む公開済みの記事を探す
   */
  var results = document.getElementById('search-results');
  if (results && window.MEDIA_INDEX) {
    var norm = function (t) { return (t.normalize ? t.normalize('NFKC') : t).toLowerCase(); };
    var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
    // 題名の最後の4文字を改行しないまとまりにする（最後の行が2〜3文字だけにならないように。build の n-b と同じ）
    var tailKeep = function (t) { t = String(t); return t.length > 8 ? esc(t.slice(0, -4)) + '<n-b>' + esc(t.slice(-4)) + '</n-b>' : esc(t); };
    var q = (new URLSearchParams(location.search).get('q') || '').trim();
    var words = norm(q).split(/[\s、，,・]+/).filter(Boolean);
    var input = document.querySelector('.msearch__input');
    if (input) input.value = q;
    var count = function (t, w) { return t.split(w).length - 1; };
    // タイトル・要点・見出し・テーマに含む記事、または本文でくり返し扱う記事を「関連の深い記事」とし、
    // 本文で少し触れているだけの記事は下に分けて出す
    var hits = window.MEDIA_INDEX.filter(function (a) { return a.date <= today; }).map(function (a) {
      var title = norm(a.title), key = norm(a.key), text = norm(a.text), score = 0, strong = true;
      for (var i = 0; i < words.length; i++) {
        var w = words[i], inKey = key.indexOf(w) >= 0, n = count(text, w);
        if (!inKey && !n) return null;
        if (!inKey && n < 3) strong = false;
        score += (title.indexOf(w) >= 0 ? 30 : 0) + (inKey ? 10 : 0) + Math.min(n, 10);
      }
      return { a: a, score: score, strong: strong };
    }).filter(Boolean).sort(function (x, y) { return y.score - x.score || (x.a.date < y.a.date ? 1 : -1); });
    var snippet = function (a) {
      if (!words.length) return esc(a.desc);
      var src = a.text, low = norm(src), at = low.indexOf(words[0]);
      if (at < 0) { src = a.key; low = norm(src); at = low.indexOf(words[0]); }
      if (at < 0) return esc(a.desc);
      var from = Math.max(0, at - 12), part = src.slice(from, at + 70);
      var html = (from ? '…' : '') + esc(part) + '…';
      words.forEach(function (w) { html = html.split(esc(w)).join('<mark>' + esc(w) + '</mark>'); });
      return html;
    };
    var card = function (h) {
      var a = h.a;
      return '<a href="' + a.slug + '.html" class="media-card is-visible">' +
        '<div class="thumb thumb--photo"><img src="../../images/photos/w/' + a.thumb + '-800.webp" alt="" loading="lazy" decoding="async" width="720" height="450"></div>' +
        '<div class="media-card__body"><p class="ctags"><span class="ctag">' + esc(a.cat) + '</span></p>' +
        '<h3 class="media-card__title">' + tailKeep(a.title) + '</h3>' +
        (q ? '<p class="media-card__snippet">' + snippet(a) + '</p>' : '') +
        '<p class="media-card__meta"><time class="media-card__date" datetime="' + a.date + '">' + a.date.replace(/-/g, '.') + '</time></p></div></a>';
    };
    var strong = hits.filter(function (h) { return h.strong; });
    var weak = hits.filter(function (h) { return !h.strong; });
    // 写真つきのカードは12件ずつ出す（全部を一度に出すと、スマホで写真を数MB読むため）
    var PAGE = 12, shown = 0, more = document.querySelector('.msearch-more');
    var showMore = function () {
      results.insertAdjacentHTML('beforeend', strong.slice(shown, shown + PAGE).map(card).join(''));
      shown = Math.min(strong.length, shown + PAGE);
      if (more) {
        more.hidden = shown >= strong.length;
        more.firstChild.textContent = 'さらに表示する（残り' + (strong.length - shown) + '件）';
      }
      document.dispatchEvent(new Event('riv:content'));
    };
    if (more) more.firstChild.addEventListener('click', showMore);
    showMore();
    var weakBox = document.querySelector('.msearch-weak');
    if (weakBox) {
      weakBox.hidden = !weak.length;
      weakBox.querySelector('.msearch-weak__title').textContent = strong.length
        ? '本文で「' + q + '」に触れている記事'
        : '「' + q + '」を主に扱う記事はまだありませんが、本文で触れている記事があります';
      weakBox.querySelector('.msearch-weak__list').innerHTML = weak.map(function (h) {
        return '<li><a href="' + h.a.slug + '.html" class="msearch-weak__item"><span class="msearch-weak__name">' + esc(h.a.title) + '</span>' +
          '<span class="media-card__snippet">' + snippet(h.a) + '</span></a></li>';
      }).join('');
    }
    var status = document.querySelector('.msearch-status');
    if (status) status.textContent = q ? '「' + q + '」の検索結果：' + strong.length + '件' : 'すべての記事：' + hits.length + '件';
    var none = document.querySelector('.msearch-empty');
    if (none) none.hidden = strong.length > 0;
    if (q) document.title = '「' + q + '」の検索結果｜アキヤド';
    if (q) track('search', { search_term: q, results: hits.length });
    document.dispatchEvent(new Event('riv:content')); // 後から差し込んだカードも、改行を組み直す（fitAll）
  }

  /**
   * Media: カテゴリの絞り込みと「もっと記事を見てみる」
   * 例) media.html?cat=akiya
   */
  var mediaList = document.getElementById('media-list');
  if (mediaList) {
    var cards = Array.prototype.slice.call(mediaList.querySelectorAll('.media-card:not([data-future])'));
    var filters = document.querySelectorAll('.media-filter');
    var moreBtn = document.querySelector('.media-more__btn');
    var empty = document.querySelector('.media-empty');
    // スマホは1画面に詰めすぎないよう、data-page-size-sp があればその件数ずつ出す
    var spSize = window.matchMedia('(max-width: 899px)').matches && mediaList.getAttribute('data-page-size-sp');
    var pageSize = parseInt(spSize || mediaList.getAttribute('data-page-size'), 10) || 6;
    var shown = pageSize;
    // 「もっと見る」で足す数（格子に案内の1枚がはさまるトップは、最初だけ1枚少ない）
    var step = parseInt(mediaList.getAttribute('data-page-step'), 10) || pageSize;
    var current = 'all';

    var renderMedia = function () {
      var matched = cards.filter(function (c) {
        return current === 'all' || c.getAttribute('data-category') === current;
      });
      cards.forEach(function (c) { c.hidden = true; });
      matched.slice(0, shown).forEach(function (c) { c.hidden = false; c.classList.add('is-visible'); });
      if (moreBtn) moreBtn.hidden = matched.length <= shown;
      if (empty) empty.hidden = matched.length > 0;
      filters.forEach(function (f) {
        var on = f.getAttribute('data-filter') === current;
        f.classList.toggle('is-active', on);
        f.setAttribute('aria-pressed', String(on));
      });
    };

    filters.forEach(function (f) {
      f.addEventListener('click', function () {
        current = f.getAttribute('data-filter');
        shown = pageSize;
        renderMedia();
      });
    });
    if (moreBtn) {
      moreBtn.addEventListener('click', function () {
        shown += step;
        renderMedia();
      });
    }
    if (window.URLSearchParams) {
      var cat = new URLSearchParams(window.location.search).get('cat');
      if (cat && document.querySelector('.media-filter[data-filter="' + cat + '"]')) current = cat;
    }
    renderMedia();
  }

  /**
   * ファイル添付（採用・お問い合わせ）: 選択したファイル名を表示
   */
  document.querySelectorAll('.file input[type="file"]').forEach(function (input) {
    input.addEventListener('change', function () {
      var box = input.closest('.file');
      var name = box.querySelector('.file__name');
      var files = input.files || [];
      box.classList.toggle('has-file', files.length > 0);
      name.textContent = files.length === 0 ? name.getAttribute('data-default')
        : files.length === 1 ? files[0].name
        : files[0].name + (EN ? ' and ' + (files.length - 1) + ' more' : ' ほか' + (files.length - 1) + '件');
    });
  });

  /**
   * アキヤドのサービスページのフォーム：最初に「無料で相談する／資料をもらう」を選ぶ
   * 資料を選ぶと、ご相談カテゴリを「サービス資料の請求」にする
   * （tools/forms/Code.gs と下のフォーム送信が、この文言で資料の請求と判定する）
   */
  document.querySelectorAll('.mform2').forEach(function (box) {
    var form = box.querySelector('form');
    var cat = form.querySelector('input[name="ご相談カテゴリ"]');
    var subject = form.querySelector('input[name="_subject"]');
    var subjectBase = subject ? subject.value : '';
    var submitT = form.querySelector('.mform2__submit-t');
    var setMode = function (mode) {
      box.querySelectorAll('.mform2__mode').forEach(function (m) { m.setAttribute('aria-checked', String(m.getAttribute('data-mode') === mode)); });
      var doc = mode === 'doc';
      cat.value = cat.getAttribute(doc ? 'data-doc' : 'data-consult');
      if (subject) subject.value = doc ? subjectBase.replace('のご相談', 'の資料請求') : subjectBase;
      if (submitT) submitT.textContent = doc ? '資料をもらう（無料）' : '無料で相談する';
      form.querySelectorAll('.mform2__consult-only').forEach(function (el) { el.hidden = doc; });
    };
    box.querySelectorAll('.mform2__mode').forEach(function (m) {
      m.addEventListener('click', function () { setMode(m.getAttribute('data-mode')); });
    });
    // ページ内のボタン：#diag は相談、#diag-doc は資料を選んだ状態でフォームへ
    document.querySelectorAll('a[href="#diag"], a[href="#diag-doc"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        setMode(a.getAttribute('href') === '#diag-doc' ? 'doc' : 'consult');
        box.scrollIntoView({ behavior: 'smooth', block: 'start' });
        var first = form.querySelector('input[name="name"]');
        if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, 500);
      });
    });
  });

  /**
   * 送信完了ページ（thanks.html・media/thanks.html）：GA4 の generate_lead を送る
   * フォームを送った直後（main.js が sessionStorage に印を付けたとき）だけ1回送る。
   * 再読み込み・ページへの直接の訪問・メールのリンクからの訪問では数えない（2026-12-04：完了ページの表示13回に対し26件と数えていた）
   * form_type はどのフォームからか（contact / careers / akiyado）、lead_type は相談か資料請求か（document / consult / careers）
   */
  (function () {
    var mark = document.querySelector('[data-lead-form]');
    if (!mark || typeof gtag !== 'function') return;
    var sent = false;
    try { sent = sessionStorage.getItem('rv_lead_sent') === '1'; sessionStorage.removeItem('rv_lead_sent'); } catch (e) { sent = false; }
    if (!sent) return;
    var q = new URLSearchParams(location.search), form = q.get('form') || mark.getAttribute('data-lead-form');
    gtag('event', 'generate_lead', { form_type: form, lead_type: q.get('lead') || (form === 'careers' ? 'careers' : 'consult') });
  })();

  /**
   * フォーム送信：画面を移動せずに送信し、成功したら送信完了ページ（thanks.html）へ移動する
   * （JS が使えない環境では、通常の送信にそのまま切り替わる）
   */
  document.querySelectorAll('form[data-thanks]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      if (!window.fetch || !window.FormData) return;
      e.preventDefault();
      var btn = form.querySelector('[type="submit"]');
      var err = form.querySelector('.form__error');
      if (!err) {
        err = document.createElement('p');
        err.className = 'form__error';
        err.setAttribute('role', 'alert');
        form.appendChild(err);
      }
      err.textContent = '';
      if (btn) { btn.disabled = true; btn.classList.add('is-sending'); }
      var fail = function (msg) {
        err.textContent = msg || (EN ? 'Your message could not be sent. Please try again later or check your entries.' : '送信できませんでした。時間をおいて再度お試しいただくか、入力内容をご確認ください。');
        if (btn) { btn.disabled = false; btn.classList.remove('is-sending'); }
      };
      // 送信先（Google Apps Script）が受け取れる形にする：項目は文字、添付ファイルは base64
      var thanks = form.getAttribute('data-thanks') || '';
      var fields = { _form: /form=careers/.test(thanks) ? 'careers' : (/\/media\//.test(location.pathname) ? 'akiyado' : 'contact'), _page: location.pathname };
      var fileList = [];
      new FormData(form).forEach(function (v, k) {
        if (typeof v === 'string') { fields[k] = fields[k] ? fields[k] + '、' + v : v; }
        else if (v && v.size) { fileList.push(v); }
      });
      // GA4 の generate_lead に付ける lead_type（document 資料請求／consult 相談／careers 採用）。thanks ページへ ?lead= で渡す
      // 資料請求の判定は tools/forms/Code.gs の DOC_REQUEST_VALUES・DOC_REQUEST_KEYS と同じ文言にそろえる（片方を変えたらもう片方も）
      var DOC_REQUEST_VALUES = ['サービス資料の請求', 'サービス資料がほしい'];
      var DOC_REQUEST_KEYS = ['category', 'ご相談の内容', 'ご相談カテゴリ'];
      var isDoc = DOC_REQUEST_KEYS.some(function (k) {
        return String(fields[k] || '').split('、').some(function (v) { return DOC_REQUEST_VALUES.indexOf(v.trim()) >= 0; });
      });
      var leadType = fields._form === 'careers' ? 'careers' : (isDoc ? 'document' : 'consult');
      var total = fileList.reduce(function (n, f) { return n + f.size; }, 0);
      if (total > 10 * 1024 * 1024) { fail('添付ファイルの合計が10MBを超えています。ファイルを減らすか、小さくしてから送信してください。'); return; }
      if (fileList.length > 5) { fail('添付ファイルは5つまでです。'); return; }
      Promise.all(fileList.map(function (f) {
        return new Promise(function (resolve, reject) {
          var r = new FileReader();
          r.onload = function () { resolve({ name: f.name, type: f.type, data: String(r.result).split(',')[1] || '' }); };
          r.onerror = reject;
          r.readAsDataURL(f);
        });
      }))
        .then(function (files) {
          // text/plain で送る（ブラウザの事前確認が不要な形式。Apps Script 側で JSON として読む）
          return fetch(form.action, { method: 'POST', body: JSON.stringify({ fields: fields, files: files }) });
        })
        .then(function (res) { return res.json(); })
        .then(function (data) {
          if (!data || !data.ok) {
            if (data && data.error === 'rate_limit') throw new Error('rate');
            throw new Error('send failed');
          }
          // 送信完了ページは、この印があるときだけ generate_lead を送る（再読み込み・直接の訪問では数えない）
          try { sessionStorage.setItem('rv_lead_sent', '1'); } catch (e2) {}
          window.location.href = thanks + (thanks.indexOf('?') >= 0 ? '&' : '?') + 'lead=' + leadType;
        })
        .catch(function (e) {
          fail(e && e.message === 'rate' ? '短い時間に続けて送信されたため、受け付けを一時停止しています。10分ほどおいてから、もう一度お試しください。' : null);
        });
    });
  });
})();

// スマホでは補足（.spfold）を閉じた状態で表示する
(function () {
  if (!window.matchMedia('(max-width: 899px)').matches) return;
  document.querySelectorAll('details.spfold[open]').forEach(function (d) { d.removeAttribute('open'); });
})();

// コーポレート：スクロールの進み具合・TOPの写真の切り替え・数字のカウントアップ
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 画面上端の細い線で、ページのどこまで読んだかを示す
  var bar = document.querySelector('.progress');
  if (bar) {
    var tick = false;
    var update = function () {
      tick = false;
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.setProperty('--p', max > 0 ? Math.min(1, window.scrollY / max).toFixed(4) : 0);
    };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  // 改行の仕方（人の方針 2026-11-13。docs/design-guide.md 3章）
  // ・すべての文は、言葉の切れ目を待たずに行末まで詰めて折り返す（右詰め）。言葉の単位で早めに折ると、右に空きができて読みにくいため
  // ・最後の行が2〜3文字になるのは許す。ただし、それが続けて起きる（直前の段落・項目も最後の行が3文字以下）ときだけ、
  //   最後の4文字を改行しないまとまり（n-b.keep）にして、最後の行を4文字以上にする
  // ・数字と単位（「9,500円」「2営業日」）は途中で折らない（n-b.nu）
  // ・左揃えの小さな文字（本文・項目・表のマス）は両端揃えにして、右端をそろえる（.jfy）
  // 部品によってはスマホとPCで幅が変わるので、画面の幅が変わったら付け直す
  var blockOf = function (el) { // 文字が並ぶまとまり（display: inline でない一番近い祖先）
    while (el.parentElement && getComputedStyle(el).display === 'inline') el = el.parentElement;
    return el;
  };
  var lineBoxes = function (blk) { // まとまりの中の文字の行（上から順に、行の左端・右端と、おおよその文字数）
    var cs = getComputedStyle(blk), fs = parseFloat(cs.fontSize), ls = parseFloat(cs.letterSpacing) || 0;
    var lines = [], r = document.createRange(), tw = document.createTreeWalker(blk, NodeFilter.SHOW_TEXT), t;
    while ((t = tw.nextNode())) { // 文字の部分だけで測る（要素の箱の幅は数えない）。1文字ずつ測ると長い記事で重いので、文字の塊ごとに測る
      if (!t.data.trim() || (t.parentElement && t.parentElement.closest('.visually-hidden'))) continue;
      r.selectNodeContents(t);
      Array.prototype.forEach.call(r.getClientRects(), function (q) {
        if (!q.width || !q.height) return;
        var l = null;
        for (var k = 0; k < lines.length; k++) if (Math.abs(lines[k].top - q.top) < fs * 0.6) { l = lines[k]; break; }
        if (!l) lines.push({ top: q.top, left: q.left, right: q.right });
        else { l.left = Math.min(l.left, q.left); l.right = Math.max(l.right, q.right); }
      });
    }
    lines.sort(function (x, y) { return x.top - y.top; });
    lines.forEach(function (l) { l.n = Math.round((l.right - l.left) / (fs + ls)); });
    return lines;
  };
  var lineCount = function (blk) { return lineBoxes(blk).length; };
  var maxGap = function (blk) { // 最後の行以外の行末の空き（文字数）の最大。手で入れた改行（<br>）の直前の行は数えない
    var cs = getComputedStyle(blk), fs = parseFloat(cs.fontSize);
    var right = blk.getBoundingClientRect().right - parseFloat(cs.paddingRight) - parseFloat(cs.borderRightWidth);
    var lines = lineBoxes(blk), brs = Array.prototype.map.call(blk.querySelectorAll('br'), function (br) { return br.getBoundingClientRect().top; });
    return lines.slice(0, -1).reduce(function (m, l) {
      return brs.some(function (y) { return Math.abs(y - l.top) < fs * 0.6; }) ? m : Math.max(m, (right - l.right) / fs);
    }, 0);
  };
  // 数字と単位、ブランド・サービスの名前は途中で折らない（「アキ／ヤド」を防ぐ。人の指摘の原則：語の途中で折らない）
  var NUM = /アキヤド|RIVIA&CO\.|RIVIA|NODE Shimoda|約?\d[\d,.]*(?:万|億|兆)?(?:人泊|営業日|時間|か月|円|人|泊|年|月|日|倍|件|戸|棟|回|歳|㎡|室|%|％)?/g;
  var keepNums = function (b) { // b の中の数字と単位を、改行しないまとまり（n-b.nu）で包む
    var tw = document.createTreeWalker(b, NodeFilter.SHOW_TEXT), t, nodes = [];
    while ((t = tw.nextNode())) if (!(t.parentElement && t.parentElement.closest('n-b.nu'))) nodes.push(t);
    nodes.forEach(function (node) {
      var m, hits = [];
      NUM.lastIndex = 0;
      while ((m = NUM.exec(node.data))) if (m[0].length >= 2) hits.push([m.index, m[0].length]);
      for (var i = hits.length - 1; i >= 0; i--) {
        var mid = node.splitText(hits[i][0]); mid.splitText(hits[i][1]);
        var nb = document.createElement('n-b'); nb.className = 'nu'; mid.parentNode.insertBefore(nb, mid); nb.appendChild(mid);
      }
    });
  };
  var keepLast4 = function (blk) { // 最後の4文字を改行しないまとまり（n-b.keep）にする
    var tw = document.createTreeWalker(blk, NodeFilter.SHOW_TEXT), t, last = null;
    while ((t = tw.nextNode())) if (t.data.trim()) last = t;
    if (!last) return;
    var txt = last.data.replace(/\s+$/, '');
    if (txt.length < 4) { // 最後の文字の塊が短い（「…<strong>10月</strong>です。」）ときは、その塊ごと直前とまとめる
      var host = last.parentElement !== blk && last.parentElement.tagName === 'N-B' ? last.parentElement : last;
      var prev = host.previousSibling;
      if (!prev || prev.nodeType !== 3 || prev.data.length < 4 - txt.length) return;
      var moved = prev.splitText(prev.data.length - (4 - txt.length)), nb2 = document.createElement('n-b');
      nb2.className = 'keep'; host.parentNode.insertBefore(nb2, moved); nb2.appendChild(moved); nb2.appendChild(host);
      return;
    }
    var tail = last.splitText(txt.length - 4), nb = document.createElement('n-b'); nb.className = 'keep';
    last.parentNode.insertBefore(nb, tail); nb.appendChild(tail);
  };
  // すぐ前に並ぶ文のまとまり（前の兄弟。項目の中の先頭の文なら、前の項目）の最後の行が3文字以下か。
  // 間に見出し・表・図・折りたたみがあれば、続けてとは数えない（tools/check/short_lines.js と同じ決め方）
  var prevEndsShort = function (el) {
    var ps = el.previousElementSibling, li = el.parentElement && el.parentElement.closest('li');
    if (!ps && li) ps = li.previousElementSibling;
    if (!ps || ps.offsetParent === null || /^(H[1-6]|SUMMARY|DETAILS|TABLE|FIGURE|IMG|HR|SVG)$/i.test(ps.tagName) || ps.querySelector('table, figure, img, svg, details')) return false;
    var ls = lineBoxes(ps);
    return ls.length > 1 && ls[ls.length - 1].n <= 3;
  };
  var unwrap = function (n) { while (n.firstChild) n.parentNode.insertBefore(n.firstChild, n); n.parentNode.removeChild(n); };
  // 最後の行に1〜2文字だけはみ出すときは、字間を少しずつ詰めて前の行に収める（人の指摘 2026-11-16：「…運営ま／で。」）。
  // 詰めるのは最大 0.08em まで・字間がマイナス 0.02em を下回らない範囲。収まらなければ元に戻す。
  // 実際の表示（iPhone の Safari など、端末ごとのフォントの幅）で測ってから詰めるので、機種による1文字のずれにも合う
  var tailChars = function (blk) { // 最後の行の文字数（後ろから1文字ずつ位置を測る。3文字まで数えれば足りる）
    var tw = document.createTreeWalker(blk, NodeFilter.SHOW_TEXT), t, nodes = [], r = document.createRange(), tops = [];
    while ((t = tw.nextNode())) if (t.data.trim()) nodes.push(t);
    for (var i = nodes.length - 1; i >= 0 && tops.length < 4; i--) {
      for (var j = nodes[i].length - 1; j >= 0 && tops.length < 4; j--) {
        if (/\s/.test(nodes[i].data[j])) continue;
        r.setStart(nodes[i], j); r.setEnd(nodes[i], j + 1);
        var q = r.getBoundingClientRect(); if (q.width) tops.push(q.top);
      }
    }
    var fs = parseFloat(getComputedStyle(blk).fontSize), n = 0;
    while (n < tops.length && Math.abs(tops[n] - tops[0]) < fs * 0.6) n++;
    return n;
  };
  // 最後の行に1〜2文字だけはみ出すときは、字間を少しずつ詰めて前の行に収める（人の指摘 2026-11-16：「…運営ま／で。」。3文字は許す）。
  // 詰めるのは最大 0.15em まで・字間がマイナス 0.05em を下回らない範囲。収まらなければ元に戻す。
  // 実際の表示（iPhone の Safari など、端末ごとのフォントの幅）で測ってから詰めるので、機種による1文字のずれにも合う
  var pullTail = function (blk, lines) {
    var cs = getComputedStyle(blk), fs = parseFloat(cs.fontSize), base = parseFloat(cs.letterSpacing) || 0, n0 = lines.length;
    var floor = /^H[1-3]$/.test(blk.tagName) && blk.closest('.article') ? 0.02 : -0.05; // 記事の見出しは大きな文字なので、詰まって見えない 0.02em まで（人の指摘 2026-12-24）
    for (var k = 1; k <= 15; k++) {
      var ls = base - fs * 0.01 * k;
      if (ls < fs * floor - 0.01) break;
      blk.style.letterSpacing = ls + 'px';
      if (lineCount(blk) < n0) { blk.setAttribute('data-pull', ''); return true; }
    }
    blk.style.letterSpacing = '';
    return false;
  };
  // 記事のタイトルは、行末まで詰めて右の空きを作らない（右詰め。人の指摘 2026-12-24「文字サイズもしくは文字数を調整して」）。
  // 最後の行が3文字以下か、途中の行に1文字分を超える空きがあるときは、文字の大きさを最大1割まで下げ、いちばん空きの少ない大きさにする
  var fitTitle = function (blk) {
    var fs = parseFloat(getComputedStyle(blk).fontSize), best = null;
    for (var k = 0; k <= 10; k++) {
      blk.style.fontSize = k ? fs * (1 - 0.01 * k) + 'px' : '';
      if (lineCount(blk) < 2) { best = k; break; }
      var score = Math.max(0, maxGap(blk) - 1) + (tailChars(blk) <= 3 ? 10 : 0);
      if (best === null || score < best.score) best = { k: k, score: score };
      if (!score) break;
    }
    var n = typeof best === 'number' ? best : best.k;
    blk.style.fontSize = n ? fs * (1 - 0.01 * n) + 'px' : '';
    if (n) blk.setAttribute('data-pull', '');
  };
  var textBlocks = function () { // 文字が並ぶ一番内側のまとまり（段落・項目・見出し・表のマスなど）
    return Array.prototype.filter.call(document.querySelectorAll('main :is(p, li, dd, dt, h1, h2, h3, h4, td, th, figcaption, summary, blockquote, .kp__main, .ml-s)'), function (b) {
      return !b.querySelector('p, li, dd, div, ul, ol, table, h2, h3, h4, .kp__main, .ml-s') && b.textContent.trim().length > 0;
    });
  };
  // 中央揃えの文は、About us の紹介文のように「キリの良いところ」で改行する（人の方針 2026-11-26）。
  // 「、」「。」などで区切った節を1つのかたまり（n-c、inline-block）にまとめ、改行は節と節の間でだけ起こす。
  // 1行に入らない長い節だけは、節の中の言葉の切れ目（<wbr>）で折れる。一度まとめたら、やり直さない
  var CORP = document.body.classList.contains('is-corp');
  var CLAUSE_END = /[、。！？!?」』）]$/;
  var clauseChunks = function (n) {
    if (n.dataset.cl) return;
    n.dataset.cl = '1';
    // 文字の途中にある句読点のあとで、文字のまとまりを分ける（「地域には、まだ」→「地域には、」「まだ」）
    Array.prototype.slice.call(n.childNodes).forEach(function (t) {
      if (t.nodeType !== 3) return;
      var m;
      while ((m = /[、。！？!?](?=[^、。！？!?」』）])/.exec(t.data)) && m.index + 1 < t.data.length) t = t.splitText(m.index + 1);
    });
    var nodes = Array.prototype.slice.call(n.childNodes), cur = null, chunks = 0;
    nodes.forEach(function (x) {
      if (!cur) { cur = document.createElement('n-c'); n.insertBefore(cur, x); chunks++; }
      cur.appendChild(x);
      if (CLAUSE_END.test((x.textContent || '').trim())) cur = null;
    });
    if (chunks < 2) { n.querySelectorAll('n-c').forEach(unwrap); } // 節が1つだけなら、まとめる意味がない
  };
  // 中央揃え・右揃えの行で、行末に来た「。」「、」を半分の幅に詰める（p-e）。全角の句読点は点が左に寄り右半分が空くため、
  // 詰めないと、その行だけ見た目の中心が左にずれる（人の指摘 2026-11-28。design-guide 3章）。build が付けた .pe はそのまま。
  // 詰めたことで次の言葉が同じ行に上がってきたら（行末でなくなったら）、その字は元に戻す
  var trimLineEnds = function (blocks) {
    var undo = function (x) { var par = x.parentNode; par.replaceChild(document.createTextNode(x.textContent), x); par.normalize(); };
    blocks.forEach(function (b) { b.querySelectorAll('p-e').forEach(undo); });
    var rectOf = function (c) { var r = document.createRange(); r.setStart(c.n, c.i); r.setEnd(c.n, c.i + 1); return r.getBoundingClientRect(); };
    var ends = function (blk) { // 行末の句読点の [文字ノード, 位置] の一覧
      var tw = document.createTreeWalker(blk, NodeFilter.SHOW_TEXT), t, cs = [], out = [];
      while ((t = tw.nextNode())) for (var i = 0; i < t.data.length; i++) if (!/\s/.test(t.data[i])) cs.push({ n: t, i: i });
      var fs = parseFloat(getComputedStyle(blk).fontSize);
      cs.forEach(function (c, k) {
        if (!/[。、]/.test(c.n.data[c.i]) || c.n.parentElement.closest('.pe, p-e')) return;
        var a = rectOf(c); if (!a.width) return;
        var nx = cs[k + 1], b = nx && rectOf(nx);
        if (!b || b.top > a.top + fs * 0.5) out.push(c);
      });
      return out;
    };
    blocks.forEach(function (blk) {
      if (blk.offsetParent === null || !/center|right|end/.test(getComputedStyle(blk).textAlign)) return;
      var made = [];
      for (var pass = 0; pass < 3; pass++) { // 詰めると後ろの行の折り返しが変わることがあるので、行末が出なくなるまで繰り返す
      var es = ends(blk); if (!es.length) break;
      es.reverse().forEach(function (c) { // 後ろから包む（前の位置がずれないように）
        var st = c.i > 0 && !/\s/.test(c.n.data[c.i - 1]) ? c.i - 1 : c.i; // 直前の1字と一緒にまとめる（句読点だけが次の行に落ちないように）
        var rest = c.n.splitText(st); rest.splitText(c.i - st + 1);
        var w = document.createElement('p-e'), box = document.createElement('span');
        rest.parentNode.insertBefore(w, rest);
        if (c.i > st) w.appendChild(document.createTextNode(rest.data.slice(0, 1)));
        box.textContent = rest.data.slice(-1); w.appendChild(box); rest.parentNode.removeChild(rest); made.push(w);
      });
      }
      made.forEach(function (w) { // 行末でなくなった字は戻す
        var r = w.getBoundingClientRect(), fs = parseFloat(getComputedStyle(w).fontSize), nxt = w.nextSibling;
        while (nxt && !(nxt.textContent || '').trim()) nxt = nxt.nextSibling;
        if (!nxt) return;
        var rg = document.createRange(); rg.selectNodeContents(nxt); var q = rg.getClientRects()[0];
        if (q && Math.abs(q.top - r.top) < fs * 0.5) undo(w);
      });
    });
  };
  var fitLines = function () {
    // 文ごとの改行（br.sb。build が短い文に入れる）は、どの文も1行に収まるときだけ残す。そうでなければ文をつなげて流す
    // （PC の狭いカードで「受け付けて／います。」のように行が増え、ページが無駄に縦に長くなるため。人の指摘 2026-11-07）
    var sbBlocks = [];
    document.querySelectorAll('main br.sb').forEach(function (br) { var b = blockOf(br.parentElement); if (sbBlocks.indexOf(b) < 0) sbBlocks.push(b); });
    sbBlocks.forEach(function (b) {
      b.classList.remove('nosb');
      if (b.offsetParent === null) return;
      var n = b.querySelectorAll('br.sb').length + 1, withSb = lineCount(b);
      b.classList.add('nosb');
      if (withSb <= n && lineCount(b) >= n) b.classList.remove('nosb');
    });
    // 中央揃えの文（トップのコンセプトなど）は、右詰めにならないので、これまでどおり言葉の切れ目でだけ改行する（n-w.c・.ml-c。人のお手本 2026-11-07）
    document.querySelectorAll('n-w').forEach(function (n) {
      var p = n.parentElement; if (!p || !n.querySelector('wbr')) return;
      var c = getComputedStyle(p).textAlign === 'center';
      n.classList.toggle('c', c);
      if (c) clauseChunks(n);
      // ホームページ（会社のページ）の見出し・説明文は、左揃えでも言葉の切れ目でだけ改行する（右詰めにしない）。
      // 記事・アキヤドは、これまでどおり行末まで詰める（人の方針 2026-12-05）
      n.classList.toggle('p', !c && CORP);
    });
    document.querySelectorAll('.ml-s').forEach(function (m) { m.classList.toggle('ml-c', getComputedStyle(m).textAlign === 'center'); });
    // 1文ごとに改行するリード（.ml-s）で、短い最後の行（4文字以下。「す。」「います。」）が2文続くときは、
    // 文ごとの改行をやめて段落としてつなげて流す（中途半端に残る行を続けて出さない。人の指摘 2026-11-13）
    var mlBoxes = [];
    document.querySelectorAll('.ml-s:not(.ml-c)').forEach(function (m) { if (mlBoxes.indexOf(m.parentElement) < 0) mlBoxes.push(m.parentElement); });
    mlBoxes.forEach(function (box) {
      box.classList.remove('ml-flow');
      if (box.offsetParent === null) return;
      var prevShort = false, both = false;
      box.querySelectorAll(':scope > .ml-s').forEach(function (m) {
        var ls = lineBoxes(m), sh = ls.length > 1 && ls[ls.length - 1].n <= 4;
        if (sh && prevShort) both = true;
        prevShort = sh;
      });
      if (both) box.classList.add('ml-flow');
    });
    document.querySelectorAll('n-b.keep').forEach(unwrap);
    document.querySelectorAll('[data-pull]').forEach(function (b) { b.style.letterSpacing = ''; b.style.fontSize = ''; b.removeAttribute('data-pull'); });
    document.querySelectorAll('.jfy').forEach(function (b) { b.classList.remove('jfy'); });
  };
  // まとまり1つ分の組み直し（右端をそろえる・短い最後の行を防ぐ）。画面に近づいたものから順に呼ぶ（fitAll の予定表）
  var fitBlock = function (blk) {
    (function () {
      if (blk.offsetParent === null) return;
      keepNums(blk);
      var cs = getComputedStyle(blk), fsz = parseFloat(cs.fontSize);
      var lines = lineBoxes(blk);
      if (!lines.length) return;
      if (blk.matches('.article__title') && lines.length > 1) { fitTitle(blk); lines = lineBoxes(blk); }
      if (lines.length > 1 && lines[lines.length - 1].n <= 4 && tailChars(blk) <= 2 && pullTail(blk, lines)) lines = lineBoxes(blk);
      // 直前のまとまり（同じ親の中で、すぐ前に並ぶもの）も最後の行が3文字以下なら、続けて起きないように最後の4文字をまとめる。
      // 見出しは文字の大きさも形も違い、続けて並んでも目立たないので数えない（見出しのあとは数え直す）
      // 表のマスも、ほかの文と同じく行末まで詰めるだけにする（隣のマスと比べて送ると、マスの中で右が空くため。人の指摘 2026-11-13）
      if (/^H[1-6]$/.test(blk.tagName) || blk.tagName === 'SUMMARY') return;
      var short = lines.length > 1 && lines[lines.length - 1].n <= 3;
      if (short && !/^T[DH]$/.test(blk.tagName) && prevEndsShort(blk)) {
        keepLast4(blk);
        lines = lineBoxes(blk);
        short = lines.length > 1 && lines[lines.length - 1].n <= 3;
      }
      // 左揃えの本文・項目・表のマスは、両端揃えにして右端をそろえる（見出し・大きな文字・中央揃えは対象外。最後の行は左揃えのまま）
      // 図・カードの見出し（fig-col__name など）は、h 要素でなくても見出しなので両端揃えにしない（字間が開いて読みにくい。人の指摘 2026-12-11）
      if (blk.matches('.fig-col__name, .fig__title, .fig-point__name, .carousel__title, .compare__head, .callout__label, .stat__label')) return;
      if (fsz < 20 && !/^H[1-6]$/.test(blk.tagName) && cs.textAlign !== 'center' && cs.textAlign !== 'right' && !blk.querySelector('.ml-s, n-w.p') &&
          lines.length > 1 && maxGap(blk) <= 1.2) blk.classList.add('jfy'); // 1文字分を超える空きを両端揃えで埋めると、字間が目立って開くため
    })();
    trimLineEnds([blk]);
  };
  // 段落・見出しなどのほか、display: block にした文字のまとまり（数字のカードの注記 .stat__note など）も、行末の句読点を詰める対象にする
  var extraBlocks = function (blocks) {
    return Array.prototype.filter.call(document.querySelectorAll('main :is(span, div)[class]'), function (b) {
      var cs = getComputedStyle(b);
      return cs.display === 'block' && /center|right|end/.test(cs.textAlign) && !b.querySelector('p, li, div, h2, h3, h4, .ml-s') && b.textContent.trim().length > 0 && blocks.indexOf(b) < 0;
    });
  };
  // 見出しの最後の行に1〜2文字だけ落ちたら、末尾の数文字をひとまとまり（h-t）にして、一緒に次の行へ送る（最後の行を3文字以上にする）。
  // 見出しは行末まで詰めて折り返す（右詰め。人の方針 2026-11-13）ので、ブラウザの text-wrap: pretty（行全体を早めに折る）は使わず、末尾だけを動かす
  var HEADS = 'main :is(h1, h2, h3, .media-card__title)';
  var headOne = function (h) {
    h.querySelectorAll('h-t').forEach(function (t) { var p = t.parentNode; while (t.firstChild) p.insertBefore(t.firstChild, t); p.removeChild(t); p.normalize(); });
    (function () {
      if (h.offsetParent === null) return;
      var lines = lineBoxes(h); if (lines.length < 2) return;
      // 最後の行の幅で判定する（数字・英字は全角より細いので、文字数ではなく幅で見る。点検 line_quality.js と同じ基準：文字2.6個分未満）
      var last = lines[lines.length - 1], fs = parseFloat(getComputedStyle(h).fontSize), total = h.textContent.replace(/\s/g, '').length;
      if (last.right - last.left >= fs * 2.6 || total < 8) return;
      var end = null, tw = document.createTreeWalker(h, NodeFilter.SHOW_TEXT), t, nodes = [];
      while ((t = tw.nextNode())) if (t.data.trim()) nodes.push(t);
      if (!nodes.length) return;
      // 最後の行にある文字を、末尾から1文字ずつ実際の位置で数える（細い数字・英字が混ざっても正しく数えるため）
      var onLast = 0, cr = document.createRange();
      outer: for (var j = nodes.length - 1; j >= 0; j--) {
        var dd = nodes[j].data.replace(/\s+$/, '');
        for (var c = dd.length - 1; c >= 0; c--) {
          cr.setStart(nodes[j], c); cr.setEnd(nodes[j], c + 1);
          var q = cr.getClientRects()[0];
          if (q && Math.abs(q.top - last.top) > fs * 0.6) break outer;
          onLast++;
        }
      }
      var need = onLast + 2;
      end = nodes[nodes.length - 1];
      // 末尾から need 文字ぶんさかのぼった位置を探す
      var left = need, i = nodes.length - 1, startNode = end, startOff = 0;
      for (; i >= 0; i--) { var d = nodes[i].data.replace(/\s+$/, ''); if (d.length >= left) { startNode = nodes[i]; startOff = d.length - left; break; } left -= d.length; }
      if (i < 0) return;
      var r = document.createRange(); r.setStart(startNode, startOff); r.setEnd(end, end.data.length);
      var w = document.createElement('h-t'); w.appendChild(r.extractContents()); r.insertNode(w);
      h.querySelectorAll('n-b:empty').forEach(function (x) { x.parentNode.removeChild(x); }); // 切り出したあとに残る空の箱を消す
    })();
  };
  if (document.querySelector('main')) {
    var fitTimer, fitW = window.innerWidth;
    // 組み直しは重い（文字の位置を測る）ので、ページ全体を一度に組まない（記事ページで最初の表示が数秒止まっていた。2026-12-04）。
    // 画面に見えている所と次の1画面ぶんはすぐ組み、残りは画面に近づいたときに組む。フォントが届いてから組む（届く前に組んでも、幅が変わってやり直しになる）
    var fitGen = 0;
    var fitAll = function () {
      var gen = ++fitGen;
      fitLines();
      var blocks = textBlocks(), items = blocks.map(function (b) { return [b, fitBlock]; });
      extraBlocks(blocks).forEach(function (b) { items.push([b, function (x) { trimLineEnds([x]); }]); });
      document.querySelectorAll(HEADS).forEach(function (h) { items.push([h, headOne]); });
      var near = window.innerHeight * 2, later = [];
      items.forEach(function (it) {
        var r = it[0].getBoundingClientRect();
        if (it[0].offsetParent !== null && r.bottom > -near && r.top < near) it[1](it[0]); else later.push(it);
      });
      // 残りは、ブラウザの手が空いたときに少しずつ（1回 30ms まで）上から順に組む。画面の操作を止めない
      var idle = window.requestIdleCallback || function (f) { return setTimeout(function () { f({ timeRemaining: function () { return 30; } }); }, 50); };
      var run = function (dl) {
        if (gen !== fitGen) return;
        var t0 = Date.now();
        while (later.length && (Date.now() - t0) < 30) { var it = later.shift(); if (it[0].isConnected) it[1](it[0]); }
        if (later.length) idle(run);
      };
      if (later.length) idle(run);
    };
    var fitOnce = false, fitStart = function () { if (fitOnce) return; fitOnce = true; fitAll(); };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitStart); else fitStart();
    window.addEventListener('load', function () { if (fitOnce) fitAll(); else fitStart(); }); // 画像などが入って幅が決まったあとに、もう一度だけ組む（いまは軽いので2回目もすぐ終わる）
    document.addEventListener('riv:content', function () { if (fitOnce) fitAll(); }); // 後から差し込んだ中身（検索の結果など）
    // 幅が変わったときだけ組み直す（スマホはスクロールでアドレスバーが出入りし、高さだけが変わる resize が続くため）
    window.addEventListener('resize', function () { if (window.innerWidth === fitW) return; fitW = window.innerWidth; clearTimeout(fitTimer); fitTimer = setTimeout(fitAll, 150); });
  }

  // 横にスライドする表の案内（「表は左右にスライドできます →」）は、表が枠からはみ出すときだけ出す
  var hints = document.querySelectorAll('.table-hint');
  if (hints.length) {
    var checkHints = function () {
      Array.prototype.forEach.call(hints, function (h) {
        var sc = h.nextElementSibling;
        h.hidden = !(sc && sc.scrollWidth > sc.clientWidth + 2);
      });
    };
    checkHints();
    window.addEventListener('load', checkHints);
    window.addEventListener('resize', checkHints);
  }

  // TOPのファーストビュー：写真をゆっくり寄りながら切り替える（動きを減らす設定のときは1枚目のまま）
  var slides = document.querySelectorAll('.hero--x .hero__bg');
  var count = document.querySelector('.hero__count');
  if (slides.length) {
    var cur = 0, ms = 6000;
    slides[0].classList.add('is-active');
    if (!reduce && slides.length > 1) {
      // 2枚目以降の写真は、次に出す1枚だけを先に読む（ページを読み終えてから。見ない写真まで読まず、スマホの通信を軽くする。画質はそのまま）
      var load = function (i) {
        var im = slides[i], src = im.previousElementSibling, ds = src && src.getAttribute('data-srcset');
        if (ds) { src.srcset = ds; src.removeAttribute('data-srcset'); }
        var d = im.getAttribute('data-src'); if (d) { im.src = d; im.removeAttribute('data-src'); }
      };
      var later = function () { load(1); };
      if (document.readyState === 'complete') later(); else window.addEventListener('load', later);
      var num = count && count.querySelector('.hero__count-n');
      var season = document.querySelector('.hero__season');
      var run = function () {
        if (!count) return;
        count.classList.remove('is-running');
        void count.offsetWidth;  // アニメーションを最初からやり直す
        count.style.setProperty('--slide-ms', ms + 'ms');
        count.classList.add('is-running');
      };
      run();
      setInterval(function () {
        if (document.hidden) return;
        var next = (cur + 1) % slides.length;
        var img = slides[next];
        if (!img.getAttribute('src') || !img.complete) return;  // 次の写真が読み込めるまで待つ
        slides[cur].classList.remove('is-active');
        img.classList.add('is-active');
        cur = next;
        load((cur + 1) % slides.length);  // その次の1枚を読んでおく
        if (num) num.textContent = ('0' + (cur + 1)).slice(-2);
        if (season) {  // 季節の名前（英字と漢字）を、写真に合わせて替える
          season.children[0].textContent = img.getAttribute('data-season');
          season.children[1].textContent = img.getAttribute('data-season-ja');
        }
        run();
      }, ms);
    }
  }

  // 数字のカウントアップ（data-count。画面に入ったら0から数える）
  // （動きを減らす設定でも数える。小さな数字の変化だけで、画面は動かないため）
  var nums = document.querySelectorAll('[data-count]');
  if (nums.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        io.unobserve(en.target);
        var el = en.target.matches('[data-count]') ? en.target : en.target.querySelector('[data-count]'), to = parseFloat(el.getAttribute('data-count'));
        var dec = (el.getAttribute('data-count').split('.')[1] || '').length;
        var t0 = performance.now(), dur = 1400;
        var step = function (t) {
          var k = Math.min(1, (t - t0) / dur);
          el.textContent = (to * (1 - Math.pow(1 - k, 3))).toFixed(dec);
          if (k < 1) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
      });
    }, { threshold: 0.3 });
    nums.forEach(function (el) {
      // まだ画面の下にあるときだけ 0 にしておく（見えている数字は書き換えない）
      if (el.getBoundingClientRect().top > window.innerHeight) el.textContent = (0).toFixed((el.getAttribute('data-count').split('.')[1] || '').length);
      io.observe(el.closest('.project__rating') || el);
    });
  }
})();

// TOPの事業紹介（スマホ）：カルーセルで画面の中央に来たカードに色を付ける（ホバーの代わり）
(function () {
  'use strict';
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!window.matchMedia('(hover: none)').matches) return;
  document.querySelectorAll('.vrow__list').forEach(function (list) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { en.target.classList.toggle('is-current', en.intersectionRatio >= 0.75); });
    }, { root: list.scrollWidth > list.clientWidth ? list : null, threshold: [0, 0.75, 1], rootMargin: '0px 0px -25% 0px' });
    list.querySelectorAll('.vsvc').forEach(function (c) { io.observe(c); });
  });
})();

// コーポレート：図やカードが画面に入ったら .is-in を付けて動かす
(function () {
  'use strict';
  if (!document.body.classList.contains('is-corp')) return;
  var targets = document.querySelectorAll('.timeline, .issue, .flow, .sflow, .faq__list, .overview');
  if (!('IntersectionObserver' in window)) { targets.forEach(function (t) { t.classList.add('is-in'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
  }, { threshold: 0.25 });
  targets.forEach(function (t) { io.observe(t); });
})();


// スマホのプラン比較：3本の帯の右側の斜めの線を、帯の高さにかかわらず1本のまっすぐな線につなげる
(function () {
  'use strict';
  var pds = document.querySelectorAll('.pd');
  if (!pds.length) return;
  var mq = window.matchMedia('(max-width: 899px)');
  var TOP = 0.7; // 一番上の帯の上端の幅（帯の列幅に対する割合）。下端で 100% になる
  function shape() {
    pds.forEach(function (pd) {
      var segs = Array.prototype.slice.call(pd.querySelectorAll('.pd__seg'));
      if (!mq.matches) { segs.forEach(function (s) { s.style.clipPath = ''; }); return; }
      var top = segs[0].getBoundingClientRect().top;
      var h = segs[segs.length - 1].getBoundingClientRect().bottom - top;
      if (h <= 0) return;
      segs.forEach(function (s) {
        var r = s.getBoundingClientRect();
        var ft = TOP + (1 - TOP) * (r.top - top) / h;
        var fb = TOP + (1 - TOP) * (r.bottom - top) / h;
        s.style.clipPath = 'polygon(0 0, ' + (ft * 100).toFixed(2) + '% 0, ' + (fb * 100).toFixed(2) + '% 100%, 0 100%)';
      });
    });
  }
  var t;
  function later() { clearTimeout(t); t = setTimeout(shape, 100); }
  shape();
  window.addEventListener('load', shape);
  window.addEventListener('resize', later);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(shape);
})();

