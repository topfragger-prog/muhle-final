# -*- coding: utf-8 -*-
"""Sprachen der Website und Zugriff auf die Texte.

Je Sprache eine Datei: de.py, en.py, fr.py, uk.py, ru.py, zh.py – jede enthält
ein Wörterbuch T. de.py ist die Referenz. Vor dem Bauen wird jede Sprache
gegen de.py geprüft (gleiche Schlüssel, gleich lange Listen, gleiche
Platzhalter). Fehlt etwas, bricht der Build mit einer klaren Meldung ab.

Schlüssel, die mit "DE_ONLY_" beginnen (Impressum, Datenschutz,
Haftungsausschluss), gibt es nur in de.py: Diese Texte bleiben bis zur
juristischen Prüfung in allen Sprachfassungen deutsch.
"""
import importlib
import re
import sys


class Sprache:
    def __init__(self, code, name, kurz, hreflang, og, ordner):
        self.code = code          # Dateiname in i18n/
        self.name = name          # Bezeichnung im Sprachumschalter (in eigener Sprache)
        self.kurz = kurz          # Kürzel im Kopf
        self.hreflang = hreflang  # lang-Attribut und hreflang
        self.og = og              # og:locale
        self.ordner = ordner      # Unterordner ("" = Wurzel)

    @property
    def rel(self):
        """Relativer Weg von einer Seite dieser Sprache zurück zur Wurzel."""
        return "../" if self.ordner else ""


SPRACHEN = [
    Sprache("de", "Deutsch", "DE", "de", "de_DE", ""),
    Sprache("en", "English", "EN", "en", "en_GB", "en/"),
    Sprache("fr", "Français", "FR", "fr", "fr_FR", "fr/"),
    Sprache("uk", "Українська", "УКР", "uk", "uk_UA", "uk/"),
    Sprache("ru", "Русский", "РУС", "ru", "ru_RU", "ru/"),
    Sprache("zh", "中文", "中文", "zh-Hans", "zh_CN", "zh/"),
]
BY_CODE = {s.code: s for s in SPRACHEN}
DE = BY_CODE["de"]

_cache = {}
_state = {"lang": DE, "T": None, "ctx": ""}


class Fehler(SystemExit):
    pass


def _abbruch(text):
    sys.stderr.write("\nFEHLER (Übersetzung): %s\n\n" % text)
    raise Fehler(1)


def _module(code):
    if code not in _cache:
        try:
            mod = importlib.import_module("i18n." + code)
        except ImportError as e:
            _abbruch("Sprachdatei _build/i18n/%s.py fehlt oder ist fehlerhaft (%s)" % (code, e))
        if not isinstance(getattr(mod, "T", None), dict):
            _abbruch("_build/i18n/%s.py enthält kein Wörterbuch T" % code)
        _cache[code] = mod.T
    return _cache[code]


_PH = re.compile(r"%(?:\([a-z_]+\))?s|\{[a-z_0-9]*\}")


def _vergleich(ref, val, pfad, fehler, code):
    if isinstance(ref, dict):
        if not isinstance(val, dict):
            fehler.append("%s: Wörterbuch erwartet" % pfad)
            return
        for k in ref:
            if isinstance(k, str) and k.startswith("DE_ONLY_"):
                continue
            if k not in val:
                fehler.append("%s: Schlüssel fehlt" % (pfad + "." + str(k) if pfad else k))
            else:
                _vergleich(ref[k], val[k], (pfad + "." + str(k)) if pfad else str(k), fehler, code)
        for k in val:
            if k not in ref:
                fehler.append("%s: Schlüssel gibt es in de.py nicht" % ((pfad + "." + str(k)) if pfad else k))
    elif isinstance(ref, (list, tuple)):
        if not isinstance(val, (list, tuple)):
            fehler.append("%s: Liste erwartet" % pfad)
            return
        if len(ref) != len(val):
            fehler.append("%s: %d Einträge statt %d wie in de.py" % (pfad, len(val), len(ref)))
            return
        for i, (r, v) in enumerate(zip(ref, val)):
            _vergleich(r, v, "%s[%d]" % (pfad, i), fehler, code)
    elif isinstance(ref, str):
        if not isinstance(val, str):
            fehler.append("%s: Text erwartet" % pfad)
            return
        if ref.strip() and not val.strip():
            fehler.append("%s: leer" % pfad)
        if sorted(_PH.findall(ref)) != sorted(_PH.findall(val)):
            fehler.append("%s: Platzhalter %s statt %s" % (pfad, _PH.findall(val), _PH.findall(ref)))
        for tag in ("<a ", "<strong", "<br", "<p>", "<span"):
            if ref.count(tag) != val.count(tag):
                fehler.append("%s: %d× %s statt %d× wie in de.py" % (pfad, val.count(tag), tag, ref.count(tag)))
    elif ref != val and not isinstance(ref, (bool, int, float, type(None))):
        fehler.append("%s: unerwarteter Typ" % pfad)


def pruefen():
    """Vergleicht alle Sprachen mit de.py. Bricht bei Abweichungen ab."""
    ref = _module("de")
    alle = []
    for s in SPRACHEN[1:]:
        fehler = []
        _vergleich(ref, _module(s.code), "", fehler, s.code)
        alle += ["%s.py → %s" % (s.code, f) for f in fehler]
    if alle:
        _abbruch("Sprachdateien passen nicht zu de.py (%d Abweichungen):\n  " % len(alle) + "\n  ".join(alle[:60])
                 + ("\n  …" if len(alle) > 60 else ""))


def set_lang(code):
    _state["lang"] = BY_CODE[code]
    _state["T"] = _module(code)


def lang():
    return _state["lang"]


def set_context(text):
    """Seite, die gerade gebaut wird (für Fehlermeldungen)."""
    _state["ctx"] = text


def fehlender_schluessel(key):
    _abbruch("Fehlender Schlüssel '%s' in _build/i18n/%s.py (benötigt von %s)"
             % (key, lang().code, _state["ctx"] or "?"))


def t(key, **kw):
    """Text zum Schlüssel in der aktuellen Sprache. Bricht ab, wenn er fehlt."""
    T = _state["T"]
    if key.startswith("DE_ONLY_"):
        T = _module("de")
    if key not in T:
        _abbruch("Fehlender Schlüssel '%s' in _build/i18n/%s.py (benötigt von %s)"
                 % (key, _state["lang"].code if not key.startswith("DE_ONLY_") else "de", _state["ctx"] or "?"))
    val = T[key]
    if kw:
        try:
            val = val.format(**kw)
        except (KeyError, IndexError) as e:
            _abbruch("Platzhalter %s fehlt im Schlüssel '%s' (%s.py)" % (e, key, _state["lang"].code))
    return val


def t_in(code, key):
    """Text in einer bestimmten Sprache (z. B. für die mehrsprachige 404-Seite)."""
    T = _module(code)
    if key not in T:
        _abbruch("Fehlender Schlüssel '%s' in _build/i18n/%s.py" % (key, code))
    return T[key]
