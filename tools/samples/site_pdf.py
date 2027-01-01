"""ホームページの見本6ページを1つの PDF にまとめる（「サンプルを保存」で渡すもの）。shoot.js で撮り直したあとに実行する。使い方: python3 tools/samples/site_pdf.py"""
import os
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../images/samples")
for name, pages in {"s-top-all": ["s-top", "s-service", "s-company", "s-contact", "s-faq", "s-privacy"],
                    "s-r-top-all": ["s-r-top", "s-r-work", "s-r-people", "s-r-terms", "s-r-faq", "s-r-form"]}.items():
    im = [Image.open(f"{OUT}/{p}.webp").convert("RGB") for p in pages]
    im[0].save(f"{OUT}/{name}.pdf", save_all=True, append_images=im[1:], resolution=192, quality=88)
