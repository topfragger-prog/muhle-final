# -*- coding: utf-8 -*-
"""Erzeugt die Prüflisten für die muttersprachliche Prüfung der medizinischen Texte:

  _build/i18n/PRUEFLISTE.md          Übersicht: je Sprache und Seite ein Ankreuzfeld
  _build/i18n/PRUEFLISTE-<xx>.md     je Sprache alle medizinischen Textstellen,
                                     Deutsch und Übersetzung untereinander

Welche Schlüssel als medizinisch gelten, steht in MEDIZINISCH (Präfixe)."""
import re

import i18n as I

# Präfix des Schlüssels -> Seite(n), auf denen der Text steht
MEDIZINISCH = [
    ("home.kapitel", "index.html"),
    ("home.modi", "index.html"),
    ("home.quali", "index.html"),
    ("foot.notfall", "Fußzeile"),
    ("SCHWERPUNKTE", "Navigation, Fußzeile, Leistungen"),
    ("fm.", "funktionelle-medizin.html"),
    ("SYSTEME", "funktionelle-medizin.html"),
    ("PRINZIPIEN", "funktionelle-medizin.html"),
    ("ABLAUF", "funktionelle-medizin.html"),
    ("FAQ_HOME", "funktionelle-medizin.html"),
    ("lon.", "longevity.html"),
    ("LONGEVITY_", "longevity.html"),
    ("FAQ_LONGEVITY", "longevity.html"),
    ("leist.", "leistungen.html"),
    ("SPEKTRUM", "leistungen.html, funktionelle-medizin.html"),
    ("SERVICES.ernaehrungsmedizin.html", "ernaehrungsmedizin.html"),
    ("SERVICES.hormonmedizin.html", "hormonmedizin.html"),
    ("SERVICES.schmerzmedizin.html", "schmerzmedizin.html"),
    ("SERVICES.osteopathie.html", "osteopathie.html"),
    ("SERVICES.akupunktur-tcm.html", "akupunktur-tcm.html"),
    ("SERVICES.integrative-onkologie.html", "integrative-onkologie.html"),
    ("det.", "alle Schwerpunktseiten"),
    ("ueber.", "ueber-mich.html"),
    ("flug.", "flugmedizin.html"),
    ("kontakt.notfall", "kontakt.html"),
    ("med.", "alle Seiten mit medizinischem Hinweis"),
    ("abb.", "alle Seiten (Abschluss)"),
    ("js.chat_", "Praxis-Assistent (chat.js)"),
    ("ALT", "Alternativtexte der Bilder"),
]


def _flach(obj, pfad=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str) and k.startswith("DE_ONLY_"):
                continue
            yield from _flach(v, (pfad + "." + k) if pfad else k)
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            yield from _flach(v, "%s[%d]" % (pfad, i))
    elif isinstance(obj, str) and obj.strip():
        yield pfad, obj


def _seite(pfad):
    for pre, seite in MEDIZINISCH:
        if pfad.startswith(pre):
            return seite
    return None


def _plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def schreiben(write):
    de = dict(_flach(I._module("de")))
    gruppen = {}   # seite -> [pfad]
    for pfad in de:
        seite = _seite(pfad)
        if seite:
            gruppen.setdefault(seite, []).append(pfad)
    n = sum(len(v) for v in gruppen.values())

    over = ["# Prüfliste: medizinische Texte in den Übersetzungen", "",
            "Automatisch erzeugt von `_build/build.py` – nicht von Hand bearbeiten, Haken bitte in einer Kopie setzen.", "",
            "Jede Übersetzung der medizinischen Inhalte muss vor der Veröffentlichung von einer muttersprachlichen "
            "Fachperson (Medizin) geprüft werden. Maßstab: sinngetreu zum deutschen Original, keine neuen Aussagen, "
            "kein Heilversprechen (HWG), förmliche Anrede (you / vous / Ви / Вы / 您), Eigennamen und Adressen unverändert.", "",
            "Die vollständigen Texte (Deutsch und Übersetzung untereinander) stehen je Sprache in "
            "`PRUEFLISTE-<sprache>.md`. Impressum, Datenschutz und Haftungsausschluss sind nicht übersetzt "
            "(bleiben bis zur juristischen Prüfung deutsch).", "",
            "%d medizinische Textstellen je Sprache." % n, ""]
    for sp in I.SPRACHEN:
        over.append("## %s (%s) – `PRUEFLISTE-%s.md`" % (sp.name, sp.code, sp.code))
        over.append("")
        over.append("Prüfende Person: ______________________  Datum: __________")
        over.append("")
        for seite, pfade in gruppen.items():
            over.append("- [ ] %s (%d Textstellen)" % (seite, len(pfade)))
        over.append("")
        T = dict(_flach(I._module(sp.code)))
        lines = ["# Prüfliste %s (%s): medizinische Texte" % (sp.name, sp.code), "",
                 "Automatisch erzeugt von `_build/build.py`. Je Textstelle: Schlüssel, deutsches Original, Übersetzung.",
                 "Korrekturen bitte in `_build/i18n/%s.py` beim angegebenen Schlüssel eintragen." % sp.code, ""]
        for seite, pfade in gruppen.items():
            lines.append("## %s" % seite)
            lines.append("")
            for p in pfade:
                lines.append("- [ ] `%s`" % p)
                lines.append("  - **DE:** %s" % _plain(de[p]))
                if sp is not I.DE:
                    lines.append("  - **%s:** %s" % (sp.code.upper(), _plain(T[p])))
            lines.append("")
        write("_build/i18n/PRUEFLISTE-%s.md" % sp.code, "\n".join(lines) + "\n")
    write("_build/i18n/PRUEFLISTE.md", "\n".join(over) + "\n")
    return n
