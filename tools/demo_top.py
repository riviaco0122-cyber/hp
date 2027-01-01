# -*- coding: utf-8 -*-
"""比較用の仮ページ pages/demo-top.html を作る：今のトップページに、サービスページ（css/service-lp.css）の書体・文字の大きさ・太さを当てたもの。
画面の下の切り替えで、今のトップと見比べられる。検索には出さない（noindex）。

人の依頼 2027-01-02「サービスページの文字の大きさや太さをホームページの TOP に反映したらどうなるか見たい」。
採用するか決まったら、このファイルと pages/demo-top.html を消す（採用なら css/style.css に反映する）。本番に公開する前にも消す。
使い方：python3 tools/build.py のあとに python3 tools/demo_top.py"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = """
html.sp { --font-serif: "Noto Sans JP", sans-serif; }
html.sp main { font-size: 16px; line-height: 1.9; }
html.sp main :is(h1, h2, h3, h4) { font-family: var(--font-sans); font-weight: 700; letter-spacing: 0.01em; }
html.sp .hero__title { font-size: clamp(35px, 4.2vw, 56px); font-weight: 900; line-height: 1.32; letter-spacing: 0; }
html.sp main :is(.section-title, .vision__copy, .biz__catch, .cta__title) { font-size: clamp(28px, 3.2vw, 44px); font-weight: 700; line-height: 1.42; letter-spacing: 0.01em; }
html.sp main .biz__name { font-size: 22px; font-weight: 700; line-height: 1.5; }
html.sp main .why__title { font-size: 22px; font-weight: 700; line-height: 1.55; }
html.sp main :is(.info__title, .careers__title) { font-size: 22px; font-weight: 700; }
html.sp main p { font-family: var(--font-sans); }
html.sp main :is(.hero__mark, .hero__en, .project__name, .eyebrow, .info__title .eyebrow) { font-family: var(--font-en); }
html.sp main .hero__mark { font-weight: 500; }
html.sp main .project__name { font-weight: 400; }
html.sp main .biz__value { font-weight: 700; }
html.sp main .btn { font-weight: 700; }
html.sp main .hero a, html.sp main .hero a * { font-weight: 700; }
@media (max-width: 899px) { html.sp main { font-size: 15px; } html.sp main :is(.biz__name, .why__title, .info__title, .careers__title) { font-size: 18px; } }
.demo-sw { position: fixed; z-index: 999; left: 50%; bottom: 20px; translate: -50% 0; display: flex; gap: 4px; padding: 5px; border-radius: 40px; background: #12402a; box-shadow: 0 10px 30px -8px #0009; }
.demo-sw button { padding: 11px 18px; border: 0; border-radius: 30px; font: 700 14px/1.4 "Noto Sans JP"; white-space: nowrap; color: #fff; background: none; cursor: pointer; }
.demo-sw [aria-pressed="true"] { color: #12402a; background: #fff; }
.fixed-cta { display: none !important; }
"""
SWITCH = """<div class="demo-sw"><button type="button" aria-pressed="false">今のトップ</button><button type="button" aria-pressed="true">サービスページの文字</button></div>
<script>const bs = [...document.querySelectorAll('.demo-sw button')]; bs.forEach((b, i) => b.addEventListener('click', () => { const y = scrollY / document.documentElement.scrollHeight; document.documentElement.classList.toggle('sp', i === 1); bs.forEach((x, k) => x.setAttribute('aria-pressed', k === i)); scrollTo({ top: y * document.documentElement.scrollHeight, behavior: 'instant' }); }));</script>
"""
s = (ROOT / "pages/index.html").read_text(encoding="utf-8")
s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", s, flags=re.S)
s = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta name="robots"[^>]*>\s*', "", s)
s = re.sub(r"<title>.*?</title>", '<title>文字の見え方の比較（トップページの仮ページ）｜RIVIA&amp;CO.</title>\n  <meta name="robots" content="noindex, nofollow">', s, flags=re.S)
s = s.replace("</head>", '  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&display=swap">\n  <style>' + CSS + "</style>\n</head>", 1)
s = re.sub(r"<html([^>]*)>", r'<html\1 class="sp">', s, count=1)
s = s.replace("</body>", SWITCH + "</body>", 1)
(ROOT / "pages/demo-top.html").write_text(s, encoding="utf-8")
print("pages/demo-top.html")
