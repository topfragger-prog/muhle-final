# -*- coding: utf-8 -*-
"""Startseite: verteilt, erklärt nicht.
Hero mit drei Modi · Kernleistungen · Storytelling · Qualifikationszeile · Abbinder."""
import os

import config as C
import vorlage as V
from vorlage import page, begin_page, termin_btn, img, confirm, abbinder

P = C.PRAXIS
SLUG = "index.html"

# Hero-Modi: (Beschriftung Schalter, Video-Datei, Ersatzbild, Headline, Unterzeile, Ziel, Knopf)
# Longevity ist vorausgewählt. Fehlt die Video-Datei, zeigt der Modus sein Standbild (Longevity: hero-1080.mp4).
MODI = [
    ("Longevity", "hero-longevity", "hero-poster",
     "Kraft, Schlaf, Stoffwechsel.", "Longevity-Medizin für gesunde, selbstbestimmte Jahre.",
     "longevity.html", "Longevity entdecken"),
    ("Funktionelle Medizin", "hero-funktionelle-medizin", "stadt3",
     "Ursache, System, Zeit.", "Funktionelle Medizin betrachtet Beschwerden im Zusammenhang.",
     "funktionelle-medizin.html", "Funktionelle Medizin entdecken"),
    ("Orthopädie", "hero-orthopaedie", "stadt2",
     "Haltung, Gelenke, Belastung.", "Beschwerden des Bewegungsapparats ärztlich eingeordnet.",
     "orthopaedie.html", "Orthopädie entdecken"),
]

# Storytelling: bis zu sieben Kapitel (Kategorie, Titel, ein Satz unter 30 Wörtern, Ziel). Bild je Kapitel:
# assets/img/story-N.jpg. Die Zahl der Kapitel folgt den vorhandenen Dateien (3 bis 7); ohne Dateien 5 Platzhalter.
STORY = [
    ("Longevity", "Gesunde Jahre",
     "Im Mittelpunkt stehen die Jahre, die man belastbar und selbstbestimmt verbringt: Prävention und Diagnostik mit Begründung.",
     "longevity.html"),
    ("Funktionelle Medizin", "Ursache, System, Zeit",
     "Beschwerden werden im Zusammenspiel von Ernährung, Hormonen, Stoffwechsel, Schlaf und Belastung betrachtet.",
     "funktionelle-medizin.html"),
    ("Orthopädie", "Bewegung und Belastung",
     "Rücken, Gelenke und Sportverletzungen werden ärztlich eingeordnet, manuell und sportmedizinisch begleitet.",
     "orthopaedie.html"),
    ("Flugmedizin", "Fliegerärztliche Sprechstunde",
     "Gesundheitliche Fragen rund ums Fliegen, persönlich und mit den passenden Unterlagen geklärt.",
     "flugmedizin.html"),
    ("Praxis", "Ludwig-Wilhelm-Platz 7",
     "Mitten in Baden-Baden gelegen, zwei Parkhäuser in wenigen Gehminuten. Für das Erstgespräch wird ausreichend Zeit eingeplant.",
     "kontakt.html"),
    ("Ärztin", "Dr. med. Hildegard Muhle",
     "Studium in Aachen und München, Stationen am NIH in Washington, heute Privatpraxis in Baden-Baden.",
     "ueber-mich.html"),
    ("Leistungen", "Sieben Schwerpunkte",
     "Von der Ernährungsmedizin bis zur Orthopädie, jeweils mit offen benannten Grenzen.",
     "leistungen.html"),
]


# Sechs Kernleistungen: (Titel, ein Satz unter 15 Wörtern, Anker auf leistungen.html)
KERN = [
    ("Diagnostik und Einordnung", "Ausführliche Vorgeschichte, begründetes Labor, Befunde im Zusammenhang gelesen.", "diagnostik"),
    ("Ernährungs- und Mayr-Medizin", "Ernährung, Verdauung und Mikrobiom ärztlich begleitet, ohne Detox-Versprechen.", "ernaehrungsmedizin"),
    ("Hormonmedizin", "Hormone als Regelkreise betrachtet, nie als Einzelwert.", "hormonmedizin"),
    ("Schmerzmedizin", "Sorgfältige Diagnostik und realistische Ziele statt Heilsversprechen.", "schmerzmedizin"),
    ("Osteopathie und Chirotherapie", "Manuelle Untersuchung und Behandlung mit klarer Indikation und Sicherheitsprüfung.", "osteopathie"),
    ("Akupunktur und TCM", "Sterile Einmalnadeln, ergänzend und nach ärztlicher Diagnostik.", "akupunktur-tcm"),
]

QUALI = ["Fachärztin für Allgemeinmedizin", "Naturheilverfahren", "Akupunktur", "Chirotherapie",
         "Sportmedizin", "Osteopathie"]


def _video_exists(name):
    return os.path.exists(os.path.join(V.ROOT, "assets", "video", name + ".mp4"))


def hero():
    panes, tabs, titles, ctas, hints = [], [], [], [], []
    for i, (label, vid, still, l1, l2, href, cta) in enumerate(MODI):
        src = vid if _video_exists(vid) else ("hero-1080" if i == 0 else None)
        if src:
            media = ('<video autoplay muted loop playsinline preload="%s" poster="assets/img/%s.jpg" '
                     'aria-hidden="true" tabindex="-1"><source src="assets/video/%s.mp4" type="video/mp4"></video>'
                     % ("auto" if i == 0 else "none", still, src))
        else:
            media = '<img src="assets/img/%s.jpg" alt="" width="1200" height="676" decoding="async"%s>' % (
                still, ' fetchpriority="high"' if i == 0 else ' loading="lazy"')
            hints.append('<p class="hero-ph" data-mode-ph%s>Videoplatzhalter für „%s“: Standbild, '
                         'bis das Video geliefert ist.<code>assets/video/%s.mp4</code></p>' % ("" if i == 0 else " hidden", label, vid))
        if len(hints) < i + 1:
            hints.append('<span data-mode-ph hidden></span>')
        panes.append('<div class="hero-mode%s" id="hero-pane-%d" style="background-image:url(assets/img/%s.jpg)">%s</div>'
                     % (" is-on" if i == 0 else "", i + 1, still, media))
        tabs.append('<button type="button" role="tab" id="hero-tab-%d" aria-selected="%s" aria-controls="hero-panel"%s>%s</button>'
                    % (i + 1, "true" if i == 0 else "false", "" if i == 0 else ' tabindex="-1"', label))
        titles.append('<span data-mode-title%s>%s<span class="l2">%s</span></span>'
                      % ("" if i == 0 else " hidden", l1, l2))
        ctas.append(V.btn(href, cta, "btn-light", ' data-mode-cta%s' % ("" if i == 0 else " hidden")))
    hint_html = "".join(hints)
    return """<section class="hero" data-hero aria-label="Einstieg">
  <div class="hero-media">%s</div>
  <div class="hero-scrim" aria-hidden="true"></div>
  %s
  <div class="wrap hero-in" data-hero-in>
    <div class="hero-switch" role="tablist" aria-label="Schwerpunkt wählen" hidden>%s</div>
    <div id="hero-panel" role="tabpanel" aria-labelledby="hero-tab-1">
      <h1 class="hero-title">%s</h1>
    </div>
    <div class="hero-ctas">%s</div>
  </div>
  <button class="hero-pause" type="button" aria-pressed="false" hidden>
    <svg class="i-pause" viewBox="0 0 14 14" aria-hidden="true"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg>
    <svg class="i-play" viewBox="0 0 14 14" aria-hidden="true" style="display:none"><path d="M3 1l10 6-10 6z"/></svg>
    <span>Video anhalten</span>
  </button>
</section>""" % ("".join(panes), hint_html, "".join(tabs), "".join(titles), "".join(ctas))


def story_count():
    """Kapitelzahl = vorhandene story-N.jpg ab 1 ohne Lücke (3 bis 7); sonst 5 Platzhalter."""
    n = 0
    while n < len(STORY) and V.has_img("story-%d" % (n + 1)):
        n += 1
    return n if n >= 3 else 5


def story():
    n = story_count()
    stage, chaps = [], []
    for i, (cat, title, satz, href) in enumerate(STORY[:n]):
        key = "story-%d" % (i + 1)
        stage.append(img(key, ratio="r-45", reveal=False, quiet=True, decorative=True, lazy=(i > 0), cls="story-fig",
                         sizes="(min-width: 64rem) 42vw, 100vw", extra=" data-story-img"))
        chaps.append("""<article class="story-chap" data-story-chap id="kapitel-%d">
  <a class="story-chap-img fig-link" href="%s" tabindex="-1" aria-hidden="true">%s</a>
  <div class="chap-t">
    <h2><a class="chap-a" href="%s">%s</a></h2>
    <p class="chap-cat">%s</p>
    <p>%s</p>
    <a class="more" href="%s" aria-label="%s entdecken">Entdecken</a>
  </div>
</article>""" % (i + 1, href, img(key, ratio="r-43", quiet=True, lazy=(i > 0), sizes="(min-width: 64rem) 50vw, 100vw"),
                 href, title, cat, satz, href, title))
    return """<section class="sec story" data-story aria-label="Bereiche der Praxis">
  <!-- ALT-TEXTE DER STORY-BILDER SIND PLATZHALTER (assets/img/story-N.jpg): nach Lieferung der Fotos ersetzen -->
  <div class="wrap story-in">
    <div class="story-stage" aria-hidden="true">
      <div class="story-frame">%s</div>
      <div class="story-meta"><span class="story-line"><i data-story-line></i></span><span class="story-count" data-story-count>1 / %d</span></div>
    </div>
    <div class="story-chaps">%s</div>
  </div>
</section>""" % ("".join(stage), n, "\n".join(chaps))


def kern():
    li = "".join('<li><a class="core-a" href="leistungen.html#%s"><h3>%s</h3><p>%s</p></a></li>' % (a, t, s)
                 for t, s, a in KERN)
    return """<section class="sec core" aria-labelledby="core-h">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2" id="core-h">Kernleistungen</h2>
      <p>Sechs Schwerpunkte der ärztlichen Arbeit, jeweils mit Einordnung, Ablauf und Grenzen.</p></div>
    <ul class="core-list">%s</ul>
    <p class="core-all"><a class="more" href="leistungen.html">Alle Leistungen</a></p>
  </div>
</section>""" % li


def quali():
    li = "".join("<li>%s</li>" % q for q in QUALI)
    return """<section class="sec-tight sec-surface quali">
  %s
  <div class="wrap">
    <h2 class="sr-only">Qualifikationen</h2>
    <ul class="quals">%s</ul>
  </div>
</section>""" % (confirm(SLUG, "Qualifikationszeile: Facharzt Allgemeinmedizin, Zusatzbezeichnungen Naturheilverfahren, "
                               "Akupunktur (DÄGfA-B-Diplom), Chirotherapie, Sportmedizin sowie Osteopathie (Diplom DAAO) "
                               "anhand aktueller Urkunden bestätigen"), li)


def pages():
    begin_page(SLUG)
    body = hero() + kern() + story() + quali() + abbinder()
    html = page(SLUG, "Dr. med. Hildegard Muhle | Privatpraxis Baden-Baden",
                "Privatpraxis Dr. med. Hildegard Muhle am Ludwig-Wilhelm-Platz in Baden-Baden: Funktionelle "
                "Medizin, Longevity, Naturheilverfahren und Flugmedizin nach GOÄ.",
                body, crumbs=[("index.html", "Startseite")], body_cls="", og_img="assets/img/hero-poster.jpg")
    return [(SLUG, html, {"prio": "1.0", "freq": "monthly"})]
