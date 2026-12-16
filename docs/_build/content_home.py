# -*- coding: utf-8 -*-
"""Startseite: verteilt, erklärt nicht.
Hero mit zwei Modi · sechs Bildkapitel · Qualifikationszeile · Abbinder.
Texte: i18n-Schlüssel home.*"""
import os

import config as C
import vorlage as V
from vorlage import page, begin_page, termin_btn, img, confirm, abbinder, t, is_de

P = C.PRAXIS
SLUG = "index.html"

# Hero-Modi: (Video-Datei, Ersatzbild) – Beschriftungen in home.modi
MODI = [("hero-mode-1", "hero-poster"), ("hero-mode-2", "stadt3")]

# Sechs Bildkapitel: (Ziel, Bild, gespiegelt) – Texte in home.kapitel
KAPITEL = [
    ("funktionelle-medizin.html", "gespraech", False),
    ("longevity.html", "bewegung", True),
    ("leistungen.html", "praxis-raum", False),
    ("ueber-mich.html", "portrait", True),
    ("flugmedizin.html", "flug", False),
    ("kontakt.html", "stadt", True),
]


def _video_exists(name):
    return os.path.exists(os.path.join(V.ROOT, "assets", "video", name + ".mp4"))


def hero():
    panes, tabs, titles, hints = [], [], [], []  # hints: je Modus ein Eintrag
    for i, ((vid, still), (label, l1, l2)) in enumerate(zip(MODI, t("home.modi"))):
        src = vid if _video_exists(vid) else ("hero-1080" if i == 0 else None)
        if src:
            media = ('<video autoplay muted loop playsinline preload="%s" poster="assets/img/%s.jpg" '
                     'aria-hidden="true" tabindex="-1"><source src="assets/video/%s.mp4" type="video/mp4"></video>'
                     % ("auto" if i == 0 else "none", still, src))
        else:
            media = '<img src="assets/img/%s.jpg" alt="" width="1200" height="676" decoding="async"%s>' % (
                still, ' fetchpriority="high"' if i == 0 else ' loading="lazy"')
            # interner Platzhalter-Hinweis für die Praxis: bleibt deutsch
            de_label = V.I.t_in("de", "home.modi")[i][0]
            hints.append('<p class="hero-ph" data-mode-ph%s%s>Videoplatzhalter für „%s“: Standbild, '
                         'bis das Video geliefert ist.<code>assets/video/%s.mp4</code></p>'
                         % ("" if i == 0 else " hidden", "" if is_de() else ' lang="de"', de_label, vid))
        if len(hints) < i + 1:
            hints.append('<span data-mode-ph hidden></span>')
        panes.append('<div class="hero-mode%s" id="hero-pane-%d" style="background-image:url(assets/img/%s.jpg)">%s</div>'
                     % (" is-on" if i == 0 else "", i + 1, still, media))
        tabs.append('<button type="button" role="tab" id="hero-tab-%d" aria-selected="%s" aria-controls="hero-panel"%s>%s</button>'
                    % (i + 1, "true" if i == 0 else "false", "" if i == 0 else ' tabindex="-1"', label))
        titles.append('<span data-mode-title%s>%s<span class="l2">%s</span></span>'
                      % ("" if i == 0 else " hidden", l1, l2))
    hint_html = "".join(hints)
    return """<section class="hero" data-hero aria-label="%s">
  <div class="hero-media">%s</div>
  <div class="hero-scrim" aria-hidden="true"></div>
  %s
  <div class="wrap hero-in" data-hero-in>
    <div class="hero-switch" role="tablist" aria-label="%s" hidden>%s</div>
    <div id="hero-panel" role="tabpanel" aria-labelledby="hero-tab-1">
      <h1 class="hero-title">%s</h1>
    </div>
    %s
  </div>
  <button class="hero-pause" type="button" aria-pressed="false" hidden>
    <svg class="i-pause" viewBox="0 0 14 14" aria-hidden="true"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg>
    <svg class="i-play" viewBox="0 0 14 14" aria-hidden="true" style="display:none"><path d="M3 1l10 6-10 6z"/></svg>
    <span>%s</span>
  </button>
</section>""" % (t("home.hero_aria"), "".join(panes), hint_html, t("home.switch_aria"), "".join(tabs),
                 "".join(titles), termin_btn(t("btn.termin"), "btn-light"), t("js.video_pause"))


LAYOUT = ["r-32", "tall", "r-32", "tall", "band", "r-43"]


def kapitel():
    out = []
    for n, ((href, key, flip), (cat, title, satz)) in enumerate(zip(KAPITEL, t("home.kapitel"))):
        lay = LAYOUT[n]
        text = """<div class="chap-t">
    <h2><a class="chap-a" href="%s">%s</a></h2>
    <p class="chap-cat">%s</p>
    <p>%s</p>
    <a class="more" href="%s" aria-label="%s">%s</a>
  </div>""" % (href, title, cat, satz, href, t("home.mehr_aria", title=title), t("home.mehr"))
        if lay == "band":
            out.append("""<article class="chap-band">
  <a class="fig-link" href="%s" tabindex="-1" aria-hidden="true">%s</a>
  <div class="wrap chap-band-t">%s</div>
</article>""" % (href, img(key, ratio="r-band", sizes="100vw"), text))
            continue
        ratio = "r-45" if lay == "tall" else lay
        out.append("""<article class="wrap chap%s%s">
  <a class="chap-img fig-link" href="%s" tabindex="-1" aria-hidden="true">%s</a>
  %s
</article>""" % (" flip" if flip else "", " tall" if lay == "tall" else "", href,
                 img(key, ratio=ratio, sizes="(min-width: 64rem) 55vw, 100vw"), text))
    return '<section class="sec chaps" aria-label="%s">%s</section>' % (t("home.chaps_aria"), "\n".join(out))


def quali():
    li = "".join("<li>%s</li>" % q for q in t("home.quali"))
    return """<section class="sec-tight sec-surface quali">
  %s
  <div class="wrap">
    <h2 class="sr-only">%s</h2>
    <ul class="quals">%s</ul>
  </div>
</section>""" % (confirm(SLUG, "Qualifikationszeile: Facharzt Allgemeinmedizin, Zusatzbezeichnungen Naturheilverfahren, "
                               "Akupunktur (DÄGfA-B-Diplom), Chirotherapie, Sportmedizin sowie Osteopathie (Diplom DAAO) "
                               "anhand aktueller Urkunden bestätigen"), t("home.quali_h"), li)


def pages():
    begin_page(SLUG)
    body = hero() + kapitel() + quali() + abbinder()
    html = page(SLUG, t("home.title"), t("home.desc"),
                body, crumbs=[("index.html", t("crumb.home"))], body_cls="", og_img="assets/img/hero-poster.jpg")
    return [(SLUG, html, {"prio": "1.0", "freq": "monthly"})]
