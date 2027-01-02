"""SNS広告のページの冒頭の写真を作る：画面が緑の合成用写真（Pexels 7657487）に、自作の投稿画面を映す。
使い方: python3 tools/samples/phone_photo.py <合成用写真.jpg>  → images/photos/px-phone-ad-desk.jpg と w/ の軽量版"""
import subprocess, sys, tempfile
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
CSS = """*{margin:0;box-sizing:border-box}body{width:1170px;height:2532px;background:#fff;color:#1d2a22;font-family:"Zen Kaku Gothic New","Noto Sans JP";font-weight:500}
.top{height:150px}.h{display:flex;align-items:center;gap:30px;padding:30px 46px;font-size:46px}.h i{width:104px;height:104px;border-radius:50%;background:#1f4b2e;flex:none}.h i.b{background:#c9693d}.h small{display:block;font-size:36px;color:#6d766f}
.im{display:block;width:100%;height:1180px;object-fit:cover}.cta{display:flex;justify-content:space-between;padding:40px 46px;font-size:50px;color:#fff;background:#1f4b2e}.ic{display:flex;gap:46px;padding:38px 46px 20px}.ic svg{width:78px;height:78px;fill:none;stroke:#1d2a22;stroke-width:1.7}.ic svg:last-child{margin-left:auto}p{padding:0 46px 34px;font-size:44px;line-height:1.5}"""
IC = ['<path d="M12 20S4 15 4 9a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 6-8 11-8 11z"/>', '<path d="M4 5h16v11H11l-4 4v-4H4z"/>', '<path d="M4 5l16 1-9 14-2-8z"/>', '<path d="M6 4h12v16l-6-5-6 5z"/>']


def html():
    p = (ROOT / "images/photos").as_uri()
    icons = "".join(f'<svg viewBox="0 0 24 24">{i}</svg>' for i in IC)
    return (f'<meta charset="utf-8"><style>{CSS}</style><div class="top"></div><div class="h"><i></i><div>一棟貸し ひより浜<small>広告</small></div></div>'
            f'<img class="im" src="{p}/u-shoji-light.jpg"><div class="cta"><span>空いている日を見る</span><span>›</span></div><div class="ic">{icons}</div><p>夕食のあとも、みんな一緒。</p>'
            f'<div class="h"><i class="b"></i><div>炭と魚 つゆくさ<small>広告</small></div></div><img class="im" src="{p}/u-kaisendon.jpg">')


def screen(tmp):
    (tmp / "s.html").write_text(html(), "utf-8")
    js = f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:1170,height:2532}}}});await p.goto('{(tmp / 's.html').as_uri()}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{tmp}/s.png'}});await b.close()}})()"
    subprocess.run(["node", "-e", js], check=True, cwd=ROOT)
    return cv2.imread(str(tmp / "s.png"))


def corners(mask):
    """画面の四隅。角の丸みと切り欠きを避け、四辺に直線を当てて交点を取る"""
    c = max(cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0].astype(float)
    box = cv2.boxPoints(cv2.minAreaRect(c.astype(np.float32)))
    box = box[np.argsort(box[:, 1])]  # 上から順。左に傾いた画面では、上の2点が画面の上辺
    tl, tr = sorted(box[:2], key=lambda q: q[0]); bl, br = sorted(box[2:], key=lambda q: q[0])
    lines = []
    for a, b in ((tl, tr), (tr, br), (br, bl), (bl, tl)):
        d = (b - a) / np.linalg.norm(b - a); n = np.array([-d[1], d[0]]); t = (c - a) @ d / np.linalg.norm(b - a); e = np.abs((c - a) @ n)
        pts = c[(t > .12) & (t < .88) & (e < 22)]
        vx, vy, x, y = cv2.fitLine(pts.astype(np.float32), cv2.DIST_HUBER, 0, .01, .01).ravel(); lines.append(np.cross([x, y, 1], [x + vx, y + vy, 1]))
    return np.float32([(lambda p: p[:2] / p[2])(np.cross(lines[i - 1], lines[i])) for i in range(4)])


def main(src):
    im = cv2.imread(src); f = im.astype(np.float32); b, g, r = cv2.split(f)
    k = g - np.maximum(b, r); alpha = np.clip((k - 25) / 70, 0, 1)
    quad = corners((alpha > .5).astype(np.uint8))
    with tempfile.TemporaryDirectory() as t:
        s = screen(Path(t))
    h, w = s.shape[:2]
    warp = cv2.warpPerspective(s, cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad), (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    f[..., 1] = np.minimum(g, np.maximum(b, r) + 4)  # 縁に残る緑の映り込みを消す
    out = f * (1 - alpha[..., None]) + warp * .97 * alpha[..., None]
    out = out[40:2290] / 255
    out = np.clip(out / .9, 0, 1) ** .86  # 露出だけを上げる
    img = Image.fromarray((out[..., ::-1] * 255).round().astype(np.uint8)).resize((2000, 1500), Image.LANCZOS)
    img.save(ROOT / "images/photos/px-phone-ad-desk.jpg", quality=90)
    for n in (800, 1200, 1600, 2000):
        img.resize((n, n * 3 // 4), Image.LANCZOS).save(ROOT / f"images/photos/w/px-phone-ad-desk-{n}.webp", quality=82, method=6)


main(sys.argv[1])
