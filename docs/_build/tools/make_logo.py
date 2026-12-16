# -*- coding: utf-8 -*-
"""Erzeugt das Vektor-Logo (HM-Monogramm + Wortmarke) aus den lokal
mitgelieferten Schriften Bodoni Moda und Jost (beide OFL).
Nur einmal noetig; Ergebnis: assets/logo/*.svg und _build/logo_paths.py.
Benoetigt: pip install fonttools brotli
"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONTS = os.path.join(ROOT, "assets", "fonts")

def text_path(font, text, size, x0=0.0, y0=0.0, tracking=0.0):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
    s = size / upm; pen = SVGPathPen(gs); x = x0
    for ch in text:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, x, y0))
        gs[g].draw(tp)
        x += gs[g].width * s + tracking
    import re
    cmd = re.sub(r'-?\d+\.\d+', lambda m: ('%.1f' % float(m.group())).rstrip('0').rstrip('.'), pen.getCommands())
    return cmd, x - tracking - x0

def bounds(font, text, size, tracking=0.0):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
    s = size / upm; bp = BoundsPen(gs); x = 0
    for ch in text:
        g = cmap[ord(ch)]
        tp = TransformPen(bp, (s, 0, 0, -s, x, 0)); gs[g].draw(tp)
        x += gs[g].width * s + tracking
    return bp.bounds

bodoni = instantiateVariableFont(TTFont(os.path.join(FONTS, "bodoni-moda-var.woff2")), {"wght": 520, "opsz": 30})
jost = instantiateVariableFont(TTFont(os.path.join(FONTS, "jost-var.woff2")), {"wght": 420})

# Monogramm
hm, hm_w = text_path(bodoni, "HM", 120, 0, 120)
b = bounds(bodoni, "HM", 120)
# Wortmarke
WM = "DR. HILDEGARD MUHLE"
wm_size, wm_track = 15.5, 4.2
wb = bounds(jost, WM, wm_size, wm_track)
wm_w = wb[2] - wb[0]

W = max(hm_w + 90, wm_w + 40)
hm_x = (W - hm_w) / 2 - 14
hm, _ = text_path(bodoni, "HM", 120, hm_x, 122)
wm, _ = text_path(jost, WM, wm_size, (W - wm_w) / 2 - wb[0], 178, wm_track)
H = 190

# Schwung (Flugbahn) mit kleinem Flugzeug am Ende, wie in der Bildmarke
x_a = hm_x - 22; x_e = hm_x + hm_w + 40
swoosh = "M%.1f 146 C%.1f 168 %.1f 142 %.1f 24" % (x_a, hm_x + hm_w * .55, x_e - 26, x_e)
plane_x, plane_y = x_e + 1, 22
# schlanke Flugzeugsilhouette (Geometrie), Nase zeigt entlang der Bahn
plane = ("M-8 0 L1 -1.1 L3.5 -4.6 L5 -4.6 L4 -0.6 L9 0 L4 0.6 L5 4.6 L3.5 4.6 L1 1.1 Z")

def svg(ink, accent, title="Dr. Hildegard Muhle"):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %d" role="img" aria-label="%s">'
            '<title>%s</title>'
            '<path d="%s" fill="%s"/>'
            '<path d="%s" fill="none" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>'
            '<path d="%s" fill="%s" transform="translate(%.1f %.1f) rotate(-78)"/>'
            '<path d="%s" fill="%s"/></svg>'
            % (W, H, title, title, hm, ink, swoosh, accent, plane, accent, plane_x, plane_y, wm, ink))

os.makedirs(os.path.join(ROOT, "assets", "logo"), exist_ok=True)
open(os.path.join(ROOT, "assets", "logo", "logo.svg"), "w").write(svg("#1E2622", "#977638"))
open(os.path.join(ROOT, "assets", "logo", "logo-hell.svg"), "w").write(svg("#F0ECE2", "#C6A766"))

# Monogramm allein (Favicon)
mb = bounds(bodoni, "HM", 34)
fx = 32 - (mb[0] + mb[2]) / 2; fy = 30 - (mb[1] + mb[3]) / 2
mono, _ = text_path(bodoni, "HM", 34, fx, fy)
fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
       '<rect width="64" height="64" rx="12" fill="#F5F2EA"/>'
       '<path d="%s" fill="#1E2622"/>'
       '<path d="M15 50h34" stroke="#977638" stroke-width="2"/></svg>' % mono)
open(os.path.join(ROOT, "assets", "logo", "favicon.svg"), "w").write(fav)

# Pfade fuer das Inline-Logo im Build (currentColor / Akzent per CSS)
with open(os.path.join(ROOT, "_build", "logo_paths.py"), "w") as f:
    f.write("# erzeugt von tools/make_logo.py\n")
    f.write("VIEWBOX = '0 0 %.0f %d'\n" % (W, H))
    f.write("HM = %r\nSWOOSH = %r\nPLANE = %r\nPLANE_T = %r\nWORDMARK = %r\n"
            % (hm, swoosh, plane, "translate(%.1f %.1f) rotate(-78)" % (plane_x, plane_y), wm))
print("ok", W, H)

# ---------------------------------------------------------------------------
# Quer-Variante fuer die Kopfzeile: gleiches Monogramm + Bahn, Wortmarke rechts
# ---------------------------------------------------------------------------
q_size, q_track = 40, 7.5
qb = bounds(jost, WM, q_size, q_track)
q_x = x_e + 30
q_base = 92
q_wm, q_w = text_path(jost, WM, q_size, q_x - qb[0], q_base, q_track)
QW = q_x + (qb[2] - qb[0]) + 6
q_vb = "%.0f 14 %.0f 160" % (x_a - 4, QW - (x_a - 4))
def svg_quer(ink, accent):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" role="img" aria-label="Dr. Hildegard Muhle">'
            '<title>Dr. Hildegard Muhle</title><path d="%s" fill="%s"/>'
            '<path d="%s" fill="none" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>'
            '<path d="%s" fill="%s" transform="translate(%.1f %.1f) rotate(-78)"/>'
            '<path d="%s" fill="%s"/></svg>' % (q_vb, hm, ink, swoosh, accent, plane, accent, plane_x, plane_y, q_wm, ink))
open(os.path.join(ROOT, "assets", "logo", "logo-quer.svg"), "w").write(svg_quer("#1E2622", "#977638"))
open(os.path.join(ROOT, "assets", "logo", "logo-quer-hell.svg"), "w").write(svg_quer("#F0ECE2", "#C6A766"))
with open(os.path.join(ROOT, "_build", "logo_paths.py"), "a") as f:
    f.write("QUER_VIEWBOX = %r\nQUER_WORDMARK = %r\n" % (q_vb, q_wm))
    f.write("MONO_VIEWBOX = %r\n" % ("%.0f 14 %.0f 160" % (x_a - 4, x_e + 18 - (x_a - 4))))
print("quer", q_vb)
