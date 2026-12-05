"""記事のアイキャッチ（記事トップの画像・OGP）を作る

各記事のデザインデータ（tools/eyecatch_designs.py。なければ articles の short）と写真（ARTICLE_PHOTOS）から、
1200×630 の画像を images/eyecatch/<slug>.jpg に書き出す。

組み方は1つにそろえる（会社とアキヤドのブランド統一 2026-12-05。docs/brand/design-system.md）:
  - 左に生成りの面、右に写真（帯・斜線・円の切り抜き・暗い重ねをしない。写真をそのまま見せる）
  - 小さな朱のラベル（テーマ名）→ 大きな言葉・数字（あれば。明朝の細字）→ 見出し（明朝 400）→ 補足（ゴシック）
  - 強調（[ ] で囲んだ部分）は、マーカーや白抜きでなく、朱の文字色だけで示す
  - 記事ごとの違いは「何を大きく見せるか」（big・lines）と写真で出し、色・書体・配置は変えない
旧デザイン（紺・からし色の地、極太の見出し、斜線、VS の丸など）はやめた。

使い方:
  python3 tools/eyecatch.py            # すべての記事
  python3 tools/eyecatch.py <slug> ... # 指定した記事だけ

必要なもの: Node.js と playwright（tools/check と同じ）、Noto Serif JP・Noto Sans JP
（Google Fonts から読み込むので、ネットにつながる環境で実行する）。
画像を作り直したら python3 tools/build.py を実行してページに反映する（WebP の軽量版も作り直される）。
"""
import html
import importlib.util
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eyecatch_designs import DESIGNS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "images", "eyecatch")

# アキヤドのマーク（ヤドカリ。tools/build.py の AKIYADO_MARK と同じ形）。家は文字色（.logo の color）に合わせる
MARK = ('<svg viewBox="0 0 67 64" width="40" height="38" style="overflow:visible">'
        '<g stroke="#CF5F37" stroke-width="3.6" stroke-linecap="round" fill="none"><path d="M14 52l-4 7M21 54l-1 7M28 53l2 6M14 40l-2-9M22 40v-9"/></g>'
        '<ellipse cx="22" cy="46" rx="13" ry="9" fill="#CF5F37"/>'
        '<path d="M3 46a8 8 0 1 1 13-6.5l-6.5 1.5 4 5.5A8 8 0 0 1 3 46z" fill="#CF5F37"/>'
        '<circle cx="12" cy="27" r="4.6" fill="#fff" stroke="#262a27" stroke-width="1.6"/><circle cx="22" cy="27" r="4.6" fill="#fff" stroke="#262a27" stroke-width="1.6"/>'
        '<circle cx="13.2" cy="27.4" r="2.1" fill="#262a27"/><circle cx="23.2" cy="27.4" r="2.1" fill="#262a27"/>'
        '<path d="M30 28 45 14l15 14v18a4 4 0 0 1-4 4H34a4 4 0 0 1-4-4z" fill="currentColor"/>'
        '<path d="M26.5 30.5 45 12.5l18.5 18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="40" y="30" width="10" height="10" rx="2" fill="#F4C65A"/></svg>')

# ブランドの色（css/style.css の :root と同じ値）
INK, SUB, FOREST, KINARI, SHU_DEEP, LINE = "#262a27", "#555b56", "#1a472a", "#f4efe4", "#a8431f", "#d9d2c3"

CSS = f"""
@import url("https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;400&family=Noto+Sans+JP:wght@400;500&display=block");
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;overflow:hidden;font-family:"Noto Sans JP",sans-serif;-webkit-font-smoothing:antialiased;color:{INK}}}
.w{{display:grid;grid-template-columns:620px 1fr;width:1200px;height:630px;background:{KINARI}}}
.t{{position:relative;display:flex;flex-direction:column;justify-content:center;padding:96px 56px 120px 72px;min-width:0}}
.kicker{{position:absolute;left:72px;top:56px;display:flex;align-items:center;gap:14px;font-weight:500;font-size:19px;letter-spacing:.2em;color:{SHU_DEEP}}}
.kicker::before{{content:"";width:28px;height:1px;background:{SHU_DEEP}}}
.big{{font-family:"Noto Serif JP",serif;font-weight:300;font-size:108px;line-height:1.12;letter-spacing:.04em;white-space:nowrap;max-width:100%}}
.big small{{margin-left:10px;font-size:34px;font-weight:400;letter-spacing:.08em}}
.big.num{{color:{SHU_DEEP};font-feature-settings:"tnum"}}
.big i{{font-style:normal;margin:0 .18em;color:{LINE}}}
.h{{font-family:"Noto Serif JP",serif;font-weight:400;font-size:44px;line-height:1.55;letter-spacing:.05em;white-space:nowrap;max-width:100%}}
.big + .h{{margin-top:22px;font-size:36px}}
.h em{{font-style:normal;color:{SHU_DEEP}}}
.sub{{margin-top:22px;font-size:20px;line-height:1.7;letter-spacing:.1em;color:{SUB};white-space:nowrap;max-width:100%}}
.logo{{position:absolute;left:72px;bottom:52px;display:flex;align-items:center;gap:12px;font-weight:500;font-size:22px;letter-spacing:.16em;color:{FOREST}}}
.logo small{{font-size:14px;font-weight:400;letter-spacing:.12em;color:{SUB}}}
.p{{background:#cfc8b8 var(--pos)/cover no-repeat}}
/* オーナーの事例：写真の代わりに、森の緑の面に顔のイラストと名前 */
.case{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;background:{FOREST};color:#fff}}
.case .av{{width:300px;height:300px;border-radius:50%;background:#fff center/cover no-repeat}}
.case .avs{{display:grid;grid-template-columns:repeat(3,112px);gap:20px}}
.case .avs i{{display:block;width:112px;height:112px;border-radius:50%;background:#fff center/cover no-repeat}}
.case .who{{font-family:"Noto Serif JP",serif;font-weight:400;font-size:30px;letter-spacing:.12em}}
.chips{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:36px;border-top:1px solid {INK}}}
.chip{{padding:14px 12px 0 0}}
.chip + .chip{{padding-left:16px;border-left:1px solid {LINE}}}
.chip small{{display:block;font-size:15px;letter-spacing:.08em;color:{SHU_DEEP}}}
.chip b{{display:block;margin-top:4px;font-family:"Noto Serif JP",serif;font-weight:400;font-size:24px;white-space:nowrap}}
"""


def load_build():
    """build.py を読み込む（記事データ・写真の対応・カテゴリ名を使う）。ページは書き出さない"""
    spec = importlib.util.spec_from_file_location("site_build", os.path.join(ROOT, "tools", "build.py"))
    mod = importlib.util.module_from_spec(spec)
    cwd = os.getcwd()
    os.chdir(os.path.join(ROOT, "tools"))
    try:
        spec.loader.exec_module(mod)
    finally:
        os.chdir(cwd)
    return mod


def mark_up(text):
    """[ ] で囲んだ部分を強調（朱の文字）にする"""
    return html.escape(text).replace("[", "<em>").replace("]", "</em>")


def default_design(a):
    """デザインの書かれていない記事：キャッチ（short）を見出しにし、「？」のある行を強調する"""
    lines = [f"[{l}]" if "？" in l else l for l in a["short"].split("\n")]
    return dict(layout="default", lines=lines)


def design_html(a, b, d):
    """デザインデータを、1つの組み方（左に文字・右に写真）で HTML にする。
    layout は、大きく見せるもの（big・数字・対比・事例の数字）を選ぶためだけに使う"""
    layout = d["layout"]
    name = d.get("photo") or b.ARTICLE_PHOTOS[a["slug"]][0]
    photo_url = "file://" + os.path.join(ROOT, "images", "photos", f"{name}.jpg")
    kicker = "オーナーの事例" if layout == "case" else html.escape(b.MEDIA_CAT_NAMES[a["category"]])
    big = ""
    if layout == "duo":
        big = f'<div class="big fit">{html.escape(d["a"])}<i>／</i>{html.escape(d["b"])}</div>'
    elif d.get("big"):
        unit = f'<small>{html.escape(d["unit"])}</small>' if d.get("unit") else ""
        big = f'<div class="big fit{" num" if layout == "number" else ""}">{mark_up(d["big"])}{unit}</div>'
    h = "<br>".join(mark_up(l) for l in d.get("lines", []))
    sub = f'<p class="sub fit">{html.escape(d["sub"])}</p>' if d.get("sub") else ""
    chips = ""
    if d.get("chips"):
        chips = '<div class="chips">' + "".join(
            f'<div class="chip"><small>{html.escape(k)}</small><b class="fit">{html.escape(v)}</b></div>' for k, v in d["chips"]) + "</div>"
    logo = f'<div class="logo">{MARK}アキヤド<small>空き家と民泊のメディア</small></div>'
    text = f'<div class="t"><span class="kicker">{kicker}</span>{big}<div class="h fit">{h}</div>{sub}{chips}{logo}</div>'
    if layout == "case":
        circle = lambda n: "file://" + os.path.join(ROOT, "images", "portraits", "circle", f"user_0{n}.png")
        if d.get("avatars"):
            face = '<div class="avs">' + "".join(f'<i style="background-image:url(\'{circle(n)}\')"></i>' for n in d["avatars"]) + "</div>"
        else:
            face = f'<div class="av" style="background-image:url(\'{circle(d.get("avatar", 1))}\')"></div>'
        who = f'<span class="who">{html.escape(d.get("who", ""))}</span>' if d.get("who") else ""
        side = f'<div class="case">{face}{who}</div>'
    else:
        side = f'<div class="p" style="background-image:url(\'{photo_url}\')"></div>'
    return (f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body style="--pos:{d.get("pos", "center")}"><div class="w">{text}{side}</div>'
            f'<img id="pre" src="{photo_url}" alt="" style="display:none"></body></html>')


RENDER_JS = """
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [src, out] of jobs) {
    await p.goto('file://' + src);
    await p.evaluate(async () => { await document.fonts.ready; await document.getElementById('pre').decode().catch(() => {}); });
    await p.evaluate(() => {
      // 枠からはみ出す行は、収まるまで文字を小さくする
      document.querySelectorAll('.fit').forEach(el => {
        let fs = parseFloat(getComputedStyle(el).fontSize);
        const box = el.parentElement;
        const limit = () => el.scrollWidth > el.clientWidth + 1 || el.getBoundingClientRect().right > box.getBoundingClientRect().right + 1;
        let guard = 0;
        while (limit() && fs > 14 && guard++ < 200) { fs -= 1; el.style.fontSize = fs + 'px'; }
      });
    });
    await p.waitForTimeout(150);
    await p.screenshot({ path: out, type: 'jpeg', quality: 86 });
  }
  await b.close();
})();
"""


def main(slugs):
    b = load_build()
    arts = [a for a in b.ARTICLES if not slugs or a["slug"] in slugs]
    os.makedirs(OUT_DIR, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        for a in arts:
            src = os.path.join(tmp, a["slug"] + ".html")
            with open(src, "w", encoding="utf-8") as f:
                f.write(design_html(a, b, DESIGNS.get(a["slug"]) or default_design(a)))
            jobs.append([src, os.path.join(OUT_DIR, a["slug"] + ".jpg")])
        js = os.path.join(tmp, "render.js")
        with open(js, "w") as f:
            f.write(RENDER_JS)
        import json
        env = dict(os.environ)
        node_paths = [os.path.join(ROOT, "tools", "check", "node_modules")]
        try:
            node_paths.append(subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
        except OSError:
            pass
        env["NODE_PATH"] = os.pathsep.join(p for p in node_paths + [env.get("NODE_PATH", "")] if p)
        subprocess.run(["node", js, json.dumps(jobs)], check=True, env=env)
    for a in arts:
        layout = DESIGNS[a["slug"]]["layout"] if a["slug"] in DESIGNS else "標準"
        print(f"{layout:10}  images/eyecatch/{a['slug']}.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
