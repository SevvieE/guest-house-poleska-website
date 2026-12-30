"""Crop the winter photos to 3:4 (1080x1440) for Instagram, next to the first series.

Only the width is cropped. `cx` is the horizontal centre of the crop as a fraction of
the photo's width (0 = far left, 1 = far right).
"""
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent.parent
WINTER = ROOT / "Foto's winter"
SUMMER = ROOT / "Foto's "
OUT = ROOT / "Instagram" / "Winter"
OUT.mkdir(parents=True, exist_ok=True)

POSTS = [
    ("W1 - cabin in de winterzon", WINTER / "104.jpg", 0.40),
    ("W2 - besneeuwde vallei", WINTER / "101.jpg", 0.66),
    ("W3 - sauna", SUMMER / "28.jpg", 0.72),
    ("W4 - bevroren zwembad", WINTER / "103.jpg", 0.40),
    ("W5 - buitenkeuken in de sneeuw", WINTER / "106.jpg", 0.66),
    ("W6 - voetsporen naar de cabin", WINTER / "105.jpg", 0.36),
    ("extra - cabin met besneeuwd dak", WINTER / "102.jpg", 0.62),
]

for name, path, cx in POSTS:
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    w, h = im.size
    cw = round(h * 3 / 4)
    left = min(max(round(w * cx - cw / 2), 0), w - cw)
    crop = im.crop((left, 0, left + cw, h)).resize((1080, 1440), Image.LANCZOS)
    crop = crop.filter(ImageFilter.UnsharpMask(radius=1.2, percent=50, threshold=3))
    crop.save(OUT / f"{name}.jpg", "JPEG", quality=92, optimize=True)
