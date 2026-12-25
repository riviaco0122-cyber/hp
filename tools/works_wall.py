# -*- coding: utf-8 -*-
"""アキヤドの記事の表紙を並べた1枚（images/works/akiyado-wall.webp）をつくる。service-seo.html の「自社のメディア」に載せる。

使い方: python3 tools/works_wall.py   （表紙が増えたら作り直す。公開した記事の表紙だけを並べる）
"""
import glob
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS, ROWS, W, H, GAP = 8, 5, 240, 126, 0


def main():
    pages = {os.path.basename(p)[:-5] for p in glob.glob(f"{ROOT}/pages/media/*.html")}
    covers = [p for p in sorted(glob.glob(f"{ROOT}/images/eyecatch/*.jpg")) if re.sub(r"\.jpg$", "", os.path.basename(p)) in pages]
    step = len(covers) / (COLS * ROWS)
    picks = [covers[int(i * step)] for i in range(COLS * ROWS)]
    wall = Image.new("RGB", (COLS * W, ROWS * H))
    for i, p in enumerate(picks):
        wall.paste(Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS), (i % COLS * W, i // COLS * H))
    wall.save(f"{ROOT}/images/works/akiyado-wall.webp", quality=72, method=6)
    print(wall.size, len(covers))


if __name__ == "__main__":
    main()
