# -*- coding: utf-8 -*-
"""Baut die komplette Website in allen Sprachen aus den gemeinsamen Vorlagen.

    cd praxis-final
    python3 _build/build.py

Erzeugt: alle *.html (Deutsch in der Wurzel, die anderen Sprachen in en/, fr/,
uk/, ru/, zh/), sitemap.xml, robots.txt, assets/js/config.js,
assets/js/lang/<sprache>.js, assets/BILDER.md, _build/bestaetigen-liste.md und
die Prüflisten _build/i18n/PRUEFLISTE*.md.
Texte: _build/i18n/<sprache>.py. Nur Python-Standardbibliothek.
"""
import json
import os
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import config as C  # noqa: E402
import i18n as I  # noqa: E402
import vorlage as S  # noqa: E402
import pruefliste  # noqa: E402

MODULES = ["content_home", "content_ansatz", "content_leistungen", "content_praxis", "content_recht"]


def write(rel, text):
    path = os.path.join(S.ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    I.pruefen()   # alle Sprachen gegen de.py: Schlüssel, Listenlängen, Platzhalter
    mods = [__import__(name) for name in MODULES]

    pages = []    # (sprache, slug, html, meta)
    locale_scripts = {}
    for sp in I.SPRACHEN:
        I.set_lang(sp.code)
        for mod in mods:
            try:
                pages.extend((sp, slug, html, meta) for slug, html, meta in mod.pages())
            except KeyError as error:
                I.fehlender_schluessel(error.args[0])

        # assets/js/lang/<sprache>.js – Texte für main.js und chat.js
        T = I._module(sp.code)
        js = {k[3:]: v for k, v in T.items() if k.startswith("js.")}
        js.update({"lang": sp.hreflang, "base": sp.rel, "privacyUrl": "datenschutz.html#chat",
                   "contactUrl": "kontakt.html#termin"})
        locale_scripts[sp.code] = (
            "/* Erzeugt von _build/build.py aus _build/i18n/%s.py – hier nicht bearbeiten. */\n"
            "window.HM_LANG = %s;\n" % (sp.code, json.dumps(js, ensure_ascii=False, indent=2, sort_keys=True))
        )

    for sp, slug, html, _ in pages:
        write(sp.ordner + slug, html)
    for code, script in locale_scripts.items():
        write("assets/js/lang/%s.js" % code, script)

    # assets/js/config.js – Laufzeitwerte aus config.py (sprachunabhängig)
    cfg = {
        "booking": C.TERMIN_ZIEL,
        "bookingUrl": C.TERMIN_EXTERN_URL,
        "chatActive": C.CHAT_AKTIV,
        "chatEndpoint": C.CHAT_ENDPOINT,
        "tel": C.PRAXIS["tel"],
        "telHref": C.PRAXIS["tel_href"],
        "mail": C.PRAXIS["mail"],
    }
    write("assets/js/config.js",
          "/* Erzeugt von _build/build.py aus _build/config.py – hier nicht bearbeiten. */\n"
          "window.HM_CONFIG = %s;\n" % json.dumps(cfg, ensure_ascii=False, indent=2))

    # sitemap.xml (mit allen Sprachfassungen als xhtml:link) + robots.txt
    urls = []
    for sp, slug, _, meta in pages:
        if sp.code != "de" or meta.get("noindex") or slug == "404.html":
            continue
        alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (x.hreflang, S.page_url(slug, x))
                       for x in I.SPRACHEN)
        alts += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % S.page_url(slug, I.DE)
        for x in I.SPRACHEN:
            urls.append("  <url><loc>%s</loc>%s\n    <changefreq>%s</changefreq><priority>%s</priority></url>"
                        % (S.page_url(slug, x), alts, meta.get("freq", "monthly"), meta.get("prio", "0.7")))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          '%s\n</urlset>\n' % "\n".join(urls))
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /_pruefung/\nDisallow: /_backup/\n\nSitemap: %s/sitemap.xml\n" % C.DOMAIN)

    # assets/BILDER.md
    rows = []
    for key in sorted(S.MOTIVE):
        if key not in S.USED:
            continue
        alt, motif = S.alt_text(key, "de"), S.MOTIVE[key]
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
| `assets/video/HM_Logo_Animation_3.mp4` | Homepage-Intro, einmal pro Browser-Sitzung | vorhanden |
| `assets/video/hero-1080.mp4` | Hero, Modus „Funktionelle Medizin“ (Baden-Baden, 1920×1080, ohne Ton) | vorhanden, Platzhalter für `hero-mode-1.mp4` |
| `assets/video/hero-mode-1.mp4` | Hero, Modus „Funktionelle Medizin“ | **fehlt** – bis dahin `hero-1080.mp4` |
| `assets/video/hero-mode-2.mp4` | Hero, Modus „Longevity“ | **fehlt** – bis dahin Standbild `stadt3.jpg` mit Hinweis |

Video ablegen und `python3 _build/build.py` ausführen; der Build bindet vorhandene Dateien automatisch ein.
""" % "\n".join(rows))

    # Liste der Bestätigungs-Vermerke (aus der deutschen Fassung)
    lines = ["# Bestätigungs-Vermerke (automatisch erzeugt)", "",
             "Diese Angaben stehen auf der Website **nur als HTML-Kommentar** "
             "`<!-- VOR VERÖFFENTLICHUNG BESTÄTIGEN: … -->`. Vor dem Livegang prüfen.", ""]
    seen = set()
    for page_, text in S.BESTAETIGEN:
        if (page_, text) in seen:
            continue
        seen.add((page_, text))
        lines.append("- **%s** – %s" % (page_, text))
    write("_build/bestaetigen-liste.md", "\n".join(lines) + "\n")

    # Prüflisten für die muttersprachliche Prüfung der medizinischen Texte
    n_med = pruefliste.schreiben(write)

    n_de = sum(1 for sp, *_ in pages if sp.code == "de")
    print("%d Seiten in %d Sprachen gebaut (%d je Sprache), %d Bildplätze (%d fehlen), "
          "%d Bestätigungs-Vermerke, %d medizinische Textstellen je Sprache in der Prüfliste."
          % (len(pages), len(I.SPRACHEN), n_de, len(S.USED), sum(1 for k in S.USED if not S.has_img(k)),
             len(seen), n_med))


if __name__ == "__main__":
    main()
