# -*- coding: utf-8 -*-
"""Prüft alle internen Links, Bild-/Skript-/Stilpfade und Sprungmarken.  python3 _pruefung/links.py"""
import glob, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
os.chdir(ROOT)
ids = {}
for f in glob.glob("*.html"):
    ids[f] = set(re.findall(r'\sid="([^"]+)"', open(f, encoding="utf-8").read()))
bad, n = [], 0
for f in sorted(glob.glob("*.html")):
    t = open(f, encoding="utf-8").read()
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    for attr, url in re.findall(r'\s(href|src|poster)="([^"]+)"', t):
        if re.match(r"^(https?:|mailto:|tel:|data:)", url):
            continue
        n += 1
        path, _, frag = url.partition("#")
        target = path or f
        if not os.path.exists(target):
            bad.append("%s: %s=%s (Datei fehlt)" % (f, attr, url))
        elif frag and target.endswith(".html") and frag not in ids.get(target, set()):
            bad.append("%s: %s=%s (Sprungmarke fehlt)" % (f, attr, url))
    for css in re.findall(r"url\(([^)]+)\)", t):
        n += 1
        if not os.path.exists(css.strip("'\"")):
            bad.append("%s: url(%s) fehlt" % (f, css))
for c in glob.glob("assets/css/*.css"):
    for u in re.findall(r'url\("?([^")]+)"?\)', open(c).read()):
        n += 1
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(c), u))):
            bad.append("%s: %s fehlt" % (c, u))
print("%d interne Verweise geprüft, %d Fehler" % (n, len(bad)))
for b in bad:
    print("  " + b)
sys.exit(1 if bad else 0)
