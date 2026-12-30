"""Turn the original photos in ../Foto's and ../Foto's winter into web-sized WebP files.

Writes public/img/<n>-<width>.webp for every photo and a manifest
(src/data/photo-manifest.json) with the aspect ratio and an average colour
that the site uses as a placeholder while an image loads.
"""
import json
import re
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / "Foto's "
WINTER = ROOT.parent / "Foto's winter"  # numbered from 101 so the ids never clash
EDITED = ROOT.parent / "Foto's zomer bewerkt"  # retouched versions; same number replaces the original
OUT = ROOT / "public" / "img"
MANIFEST = ROOT / "src" / "data" / "photo-manifest.json"
WIDTHS = [640, 1280, 1920]

OUT.mkdir(parents=True, exist_ok=True)
old = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
manifest = {}


def best(path: Path) -> Path:
    """The retouched version of a photo if there is one, otherwise the original."""
    edited = EDITED / path.name
    return edited if edited.exists() else path


for path in sorted([*SRC.glob("*.jpg"), *WINTER.glob("*.jpg")], key=lambda p: int(re.sub(r"\D", "", p.stem) or 0)):
    n = path.stem
    path = best(path)
    targets = [OUT / f"{n}-{width}.webp" for width in WIDTHS]
    if n in old and all(t.exists() and t.stat().st_mtime > path.stat().st_mtime for t in targets):
        manifest[n] = old[n]  # nothing changed, skip the slow part
        continue
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    w, h = im.size
    avg = im.resize((1, 1), Image.LANCZOS).getpixel((0, 0))
    manifest[n] = {"w": w, "h": h, "color": "#%02x%02x%02x" % avg}
    for width in WIDTHS:
        target = OUT / f"{n}-{width}.webp"
        scaled = im.copy()
        scaled.thumbnail((width, width * 2), Image.LANCZOS)
        scaled.save(target, "WEBP", quality=78, method=6)
    print("photo", n, f"{w}x{h}", manifest[n]["color"])

# 1200x630 social previews, one per season
for source, name, centering in [
    (best(SRC / "1.jpg"), "og.jpg", (0.5, 0.55)),
    (WINTER / "102.jpg", "og-winter.jpg", (0.5, 0.45)),
]:
    hero = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
    og = ImageOps.fit(hero, (1200, 630), Image.LANCZOS, centering=centering)
    og.save(ROOT / "public" / name, "JPEG", quality=82)

MANIFEST.write_text(json.dumps(manifest, indent=1))
print("done:", len(manifest), "photos")
