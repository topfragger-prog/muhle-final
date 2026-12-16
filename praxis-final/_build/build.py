# -*- coding: utf-8 -*-
"""Baut die komplette Website aus den gemeinsamen Vorlagen.

    cd praxis-final
    python3 _build/build.py

Erzeugt: alle *.html, sitemap.xml, robots.txt, assets/js/config.js,
assets/BILDER.md und _build/bestaetigen-liste.md.
Nur Python-Standardbibliothek.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import config as C  # noqa: E402
import vorlage as S  # noqa: E402

MODULES = ["content_home", "content_ansatz", "content_leistungen", "content_orthopaedie", "content_praxis", "content_recht"]


def write(rel, text):
    path = os.path.join(S.ROOT, rel)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    pages = []
    for name in MODULES:
        try:
            mod = __import__(name)
        except ImportError:
            continue
        pages += mod.pages()

    for slug, html, meta in pages:
        write(slug, html)

    # assets/js/config.js – Laufzeitwerte aus config.py
    cfg = {
        "booking": C.TERMIN_ZIEL,
        "bookingUrl": C.TERMIN_EXTERN_URL,
        "chatActive": C.CHAT_AKTIV,
        "chatEndpoint": C.CHAT_ENDPOINT,
        "privacyUrl": "datenschutz.html#chat",
        "tel": C.PRAXIS["tel"],
        "telHref": C.PRAXIS["tel_href"],
        "mail": C.PRAXIS["mail"],
    }
    write("assets/js/config.js",
          "/* Erzeugt von _build/build.py aus _build/config.py – hier nicht bearbeiten. */\n"
          "window.HM_CONFIG = %s;\n" % json.dumps(cfg, ensure_ascii=False, indent=2))

    # sitemap.xml + robots.txt
    urls = []
    for slug, _, meta in pages:
        if meta.get("noindex") or slug == "404.html":
            continue
        loc = C.DOMAIN + "/" + ("" if slug == "index.html" else slug)
        urls.append("  <url><loc>%s</loc><changefreq>%s</changefreq><priority>%s</priority></url>"
                    % (loc, meta.get("freq", "monthly"), meta.get("prio", "0.7")))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % "\n".join(urls))
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /_pruefung/\n\nSitemap: %s/sitemap.xml\n" % C.DOMAIN)

    # assets/BILDER.md
    rows = []
    for key in sorted(S.PHOTOS):
        if key not in S.USED:
            continue
        alt, motif = S.PHOTOS[key]
        rows.append("| `assets/img/%s.jpg` | %s | %s | %s | %s |" % (
            key, motif, alt or "(dekorativ, leer)", ", ".join(S.USED[key]),
            "vorhanden" if S.has_img(key) else "**fehlt**"))
    write("assets/BILDER.md", """# Bildplätze

Jeder Bildplatz entspricht **genau einer Datei** unter `assets/img/`. Fehlt die Datei,
zeigt die Seite einen deutlich erkennbaren Platzhalter mit Motiv und Dateipfad.

**Befüllen:** Foto als JPG unter genau diesem Namen ablegen, dann `python3 _build/build.py`
ausführen (setzt Breite/Höhe und ersetzt den Platzhalter). Empfohlen: 2000 px Breite,
Qualität 80, möglichst unter 400 KB. Keine externen Bild-URLs, keine Stockfotos ohne Bezug.

| Datei | Motiv | Alternativtext | verwendet auf | Status |
|---|---|---|---|---|
%s

## Videos

| Datei | Zweck | Status |
|---|---|---|
| `assets/video/intro-logo.mp4` | Homepage-Intro, einmal pro Browser-Sitzung (1920×1080, ohne Ton) | vorhanden |
| `assets/video/hero-1080.mp4` | Hero, Modus „Longevity“, bis `hero-longevity.mp4` geliefert ist (Baden-Baden, 1920×1080, ohne Ton) | vorhanden |
| `assets/video/hero-longevity.mp4` | Hero, Modus „Longevity“ (vorausgewählt) | **fehlt** – bis dahin `hero-1080.mp4` |
| `assets/video/hero-funktionelle-medizin.mp4` | Hero, Modus „Funktionelle Medizin“ | **fehlt** – bis dahin Standbild `stadt3.jpg` mit Hinweis |
| `assets/video/hero-orthopaedie.mp4` | Hero, Modus „Orthopädie“ | **fehlt** – bis dahin Standbild `stadt2.jpg` mit Hinweis |

Video ablegen und `python3 _build/build.py` ausführen; der Build bindet vorhandene Dateien automatisch ein.
""" % "\n".join(rows))

    # Liste der Bestätigungs-Vermerke
    lines = ["# Bestätigungs-Vermerke (automatisch erzeugt)", "",
             "Diese Angaben stehen auf der Website **nur als HTML-Kommentar** "
             "`<!-- VOR VERÖFFENTLICHUNG BESTÄTIGEN: … -->`. Vor dem Livegang prüfen.", ""]
    seen = set()
    for page_, text in S.BESTAETIGEN:
        if (page_, text) in seen:
            continue
        seen.add((page_, text))
        lines.append("- **%s** – %s" % (page_, text))
    if S.RECHERCHE:
        lines += ["", "## Quellen der Strukturrecherche (nur intern)", "",
                  "Nur Aufbau und typische Abschnitte betrachtet; keine Formulierungen übernommen. "
                  "Im öffentlichen Text werden die Quellen nicht genannt.", ""]
        lines += ["- **%s** – %s" % r for r in S.RECHERCHE]
    write("_build/bestaetigen-liste.md", "\n".join(lines) + "\n")

    print("%d Seiten gebaut, %d Bildplätze (%d fehlen), %d Bestätigungs-Vermerke."
          % (len(pages), len(S.USED), sum(1 for k in S.USED if not S.has_img(k)), len(seen)))


if __name__ == "__main__":
    main()
