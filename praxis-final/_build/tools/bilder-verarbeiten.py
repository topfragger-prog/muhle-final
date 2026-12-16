# -*- coding: utf-8 -*-
"""Bilder für die Website aufbereiten (nicht Teil des Builds, braucht Pillow).

    python3 _build/tools/bilder-verarbeiten.py <Zielname-Präfix> <bild1> <bild2> ...
    z. B.   python3 _build/tools/bilder-verarbeiten.py story ~/Downloads/a.png ~/Downloads/b.jpg

Schreibt assets/img/<präfix>-1.jpg, -2.jpg, ...: lange Kante höchstens 2000 px, JPEG Qualität 80,
EXIF-Drehung angewendet, und wenn möglich daneben <präfix>-N.webp. Originale werden nicht kopiert.
Danach: python3 _build/build.py (setzt Breite/Höhe, bindet WebP per <picture> ein)."""
import os
import sys

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow fehlt (pip install pillow). Alternativ Bilder von Hand auf 2000 px verkleinern.")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img")


def main(prefix, files):
    for n, src in enumerate(files, 1):
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        im.thumbnail((2000, 2000), Image.LANCZOS)
        base = os.path.join(OUT, "%s-%d" % (prefix, n))
        im.save(base + ".jpg", "JPEG", quality=80, optimize=True, progressive=True)
        try:
            im.save(base + ".webp", "WEBP", quality=80, method=6)
        except Exception:  # WebP nicht verfügbar
            pass
        print("%s -> %s.jpg (%dx%d, %d KB)" % (os.path.basename(src), os.path.basename(base), im.width, im.height,
                                                os.path.getsize(base + ".jpg") // 1024))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
