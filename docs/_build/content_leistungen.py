# -*- coding: utf-8 -*-
"""Leistungen (Übersicht) und die sechs Schwerpunkt-Seiten.
Lange Texte (Risiken, Gegenanzeigen, Evidenz, FAQ) vollständig in Aufklappern.
Texte: i18n-Schlüssel SERVICES (je Seite), SPEKTRUM, leist.*, det.*"""
import config as C
import vorlage as V
from vorlage import (page, begin_page, img, band, details, confirm, abbinder, phero, med_hinweis,
                     termin_btn, esc, t)


def _home():
    return ("index.html", t("crumb.home"))


# Sprachunabhängiger Aufbau der sechs Schwerpunkt-Seiten
SERVICES = [
    dict(slug="ernaehrungsmedizin.html", photo="mayr", photo2="ernaehrung", band="wasser",
         sources=["https://www.nccih.nih.gov/health/detoxes-and-cleanses", "https://www.dge.de/"],
         confirm="Mayr-Angebot: konkrete Bestandteile, Zielgruppe, Diagnostik, Dauer, Vorbereitung und Nachsorge"),
    dict(slug="hormonmedizin.html", photo="hormone", photo2="labor", band="wald",
         sources=["https://register.awmf.org/de/leitlinien", "https://www.acog.org/",
                  "https://www.nice.org.uk/guidance/ng23"],
         confirm="Hormonmedizin: Indikationen, verwendete zugelassene Präparate oder Rezepturen, Laborstrategie und Verlaufskontrollen"),
    dict(slug="schmerzmedizin.html", photo="schmerz", photo2="bewegung", band="stadt2",
         sources=["https://register.awmf.org/de/leitlinien", "https://www.nice.org.uk/guidance/ng193",
                  "https://www.who.int/"],
         confirm="Schmerzmedizin: verfügbare Bausteine, Kooperationen und Überweisungswege"),
    dict(slug="osteopathie.html", photo="haende", photo2="detail", band="stadt4",
         sources=["https://www.nccih.nih.gov/health/spinal-manipulation-what-you-need-to-know",
                  "https://www.nccih.nih.gov/health/children"],
         confirm="Osteopathie: Diplom DAAO und Angebot Kinderosteopathie anhand aktueller Nachweise"),
    dict(slug="akupunktur-tcm.html", photo="akupunktur", photo2="kraeuter", band="allee",
         sources=["https://www.nccih.nih.gov/health/acupuncture-effectiveness-and-safety",
                  "https://www.nccih.nih.gov/health/traditional-chinese-medicine-what-you-need-to-know"],
         confirm="Akupunktur: B-Diplom der DÄGfA anhand eines aktuellen Nachweises"),
    dict(slug="integrative-onkologie.html", photo="onko", photo2="wald2", band="stadt3",
         sources=["https://www.krebsinformationsdienst.de/", "https://www.leitlinienprogramm-onkologie.de/",
                  "https://www.krebsinformationsdienst.de/"],
         confirm="Integrative Onkologie: Qualifikationen, Kooperationen und tatsächlich angebotene begleitende Leistungen"),
]

# Bild je Gruppe des Gesamtspektrums (Texte in SPEKTRUM)
SPEKTRUM_BILD = ["labor2", "mikrobiom", "wasser", "wald"]


def _paras(xs):
    return "".join("<p>%s</p>" % x for x in xs)


def detail(s, idx):
    slug = s["slug"]
    begin_page(slug)
    x = t("SERVICES")[slug]
    crumbs = [_home(), ("leistungen.html", t("NAV")["leistungen.html"]), (slug, x["nav"])]
    kurz = "".join("<li><h3>%s</h3><p>%s</p></li>" % tuple(k) for k in x["kurz"])
    ablauf = "".join('<div class="frame"><h3>%s</h3><p>%s</p></div>' % tuple(a) for a in x["ablauf"])
    prep = "".join('<div class="frame"><h3>%s</h3><ul class="bul">%s</ul></div>'
                   % (h, "".join("<li>%s</li>" % y for y in ys)) for h, ys in x["prep"])
    risks = "".join("<h3>%s</h3><p>%s</p>" % tuple(r) for r in x["risks"])
    contra = _paras(x["contra"]) + '<p class="note"><strong>%s.</strong> %s</p>' % tuple(x["contra_note"])
    names = t("quellen." + slug)
    if len(names) != len(s["sources"]):
        V.I._abbruch("Anzahl der Quellenbezeichnungen stimmt nicht: %s (%s)" % (slug, V.lang().code))
    sources = "".join('<li><a href="%s" rel="noopener noreferrer" target="_blank">%s<span class="sr-only">%s</span></a></li>'
                      % (u, esc(n), t("extern_link")) for u, n in zip(s["sources"], names))
    evidence = "<p>%s</p><h3>%s</h3><ul class=\"sources\">%s</ul>" % (x["evidence"], t("det.quellen_h"), sources)
    faqs = "".join(details(q, "<p>%s</p>" % a, cls="sub") for q, a in x["faqs"])
    body = """%s
%s
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2></div>
      <ul class="rows">%s</ul>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2></div>
    <div class="cols-2">%s</div>
  </div>
</section>
%s
<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <h2 class="h2">%s</h2>
      %s
      <p class="note-line"><strong>%s.</strong> %s</p>
    </div>
    %s
  </div>
</section>
<section class="sec sec-surface">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2></div>
    <div class="cols-2">%s</div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky">
      <h2 class="h2">%s</h2>
      <p>%s</p>
    </div>
    <div>
      <div class="accs">%s%s%s</div>
      <h2 class="h3 faq-h">%s</h2>
      <div class="accs">%s</div>
    </div>
  </div>
</section>
%s
%s""" % (
        confirm(slug, s["confirm"]),
        phero(x["h1"], x["lede"], s["photo"]),
        img(s["photo2"], ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), t("det.einordnung_h"), kurz,
        x["ablauf_h"], ablauf,
        band(s["band"]),
        x["anwendung_h"], _paras(x["anwendung"]), x["anwendung_note"][0], x["anwendung_note"][1],
        img("gespraech", ratio="r-43"),
        x["prep_h"], prep,
        t("det.sicherheit_h"), t("det.sicherheit_p"),
        details(x["risk_h"], risks), details(x["contra_h"], contra), details(x["evidence_h"], evidence),
        t("faq_h"), faqs,
        med_hinweis(x["closing"]),
        abbinder())
    html = page(slug, x["title"], x["desc"], body, crumbs=crumbs, faqs=x["faqs"],
                og_img="assets/img/%s.jpg" % (s["photo"] if V.has_img(s["photo"]) else "stadt"))
    return (slug, html, {"prio": "0.8"})


def leistungen():
    slug = "leistungen.html"
    begin_page(slug)
    crumbs = [_home(), (slug, t("NAV")[slug])]
    rows = []
    texts = t("SERVICES")
    for i, s in enumerate(SERVICES):
        x = texts[s["slug"]]
        rows.append("""<article class="focus%s">
  <a class="fig-link" href="%s" tabindex="-1" aria-hidden="true">%s</a>
  <div class="focus-t">
    <h3 class="h2"><a class="chap-a" href="%s">%s</a></h3>
    <p class="chap-cat">%s</p>
    <p>%s</p>
    <a class="more" href="%s" aria-label="%s">%s</a>
  </div>
</article>""" % (" flip" if i % 2 else "", s["slug"], img(s["photo"], ratio="r-32"), s["slug"], x["nav"],
                 x["subtitle"], x["card"], s["slug"], t("leist.mehr_aria", name=x["nav"]), t("leist.mehr")))
    groups = []
    for gi, ((gname, items), gimg) in enumerate(zip(t("SPEKTRUM"), SPEKTRUM_BILD)):
        accs = "".join(details(a, "<p>%s</p>" % y) for a, y in items)
        groups.append("""<div class="group">
  <div class="split top%s">
    <div class="sticky">%s</div>
    <div><h3 class="h3 group-h">%s</h3><div class="accs">%s</div></div>
  </div>
</div>""" % (" rev" if gi % 2 else "", img(gimg, ratio="r-43"), gname, accs))
    body = """%s
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2>
      <p>%s</p></div>
    %s
  </div>
</section>
<section class="sec sec-surface">
  %s
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2>
      <p>%s</p></div>
    %s
  </div>
</section>
%s
%s""" % (phero(t("leist.h1"), t("leist.lede"), "praxis-raum"),
         t("leist.sp_h"), t("leist.sp_p"),
         "\n".join(rows),
         confirm(slug, "Leistungsspektrum (u. a. Colon-Hydro-Therapie, Eigenbluttherapie, Ozon- und Sauerstofftherapie, "
                       "Homöopathie, Hochdosis-Vitamine, Misteltherapie, Neuraltherapie) als tatsächliches Praxisangebot; "
                       "Reise-/Flugmedizin und Gelbfieberimpfstelle"),
         t("leist.ges_h"), t("leist.ges_p"),
         "\n".join(groups),
         med_hinweis(t("leist.med")),
         abbinder())
    html = page(slug, t("leist.title"), t("leist.desc"), body, crumbs=crumbs)
    return (slug, html, {"prio": "0.9"})


def pages():
    out = [leistungen()]
    for i, s in enumerate(SERVICES):
        out.append(detail(s, i))
    return out
