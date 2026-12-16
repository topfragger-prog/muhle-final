# -*- coding: utf-8 -*-
"""Funktionelle Medizin (Ansatz) und Longevity."""
import vorlage as V
from vorlage import page, begin_page, img, band, details, confirm, abbinder, phero, med_hinweis
from data import (SYSTEME, PRINZIPIEN, ABLAUF, SPEKTRUM, FAQ_HOME, LONGEVITY_SAEULEN, LONGEVITY_MESSEN,
                  LONGEVITY_NICHT, FAQ_LONGEVITY)

HOME = ("index.html", "Startseite")


def _rows(items, fmt="<li><h3>%s</h3><p>%s</p></li>"):
    return "".join(fmt % it for it in items)


def funktionelle_medizin():
    slug = "funktionelle-medizin.html"
    begin_page(slug)
    prinz = _rows(PRINZIPIEN)
    syst = "".join("<li><h3>%s</h3><p><span class=\"sub\">%s.</span> %s</p></li>" % s for s in SYSTEME)
    ablauf = "".join('<li><h3>%s</h3><p>%s</p><p class="tags">%s</p></li>' % (t, x, " · ".join(tags))
                     for t, x, tags in ABLAUF)
    diag = "".join(details(t, "<p>%s</p>" % x) for t, x in SPEKTRUM[0][2])
    faqs = "".join(details(q, a, cls="sub") for q, a in FAQ_HOME)
    body = """%s
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div>
      <div class="sec-head"><h2 class="h2">Sechs Prinzipien</h2><p>Keine Weltanschauung, sondern eine Arbeitsweise.</p></div>
      <ul class="rows">%s</ul>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">Sieben Systeme</h2>
        <p>Beschwerden werden nach Funktionen des Körpers geordnet, nicht nach Fachgebieten.</p></div>
      <ul class="rows wide systems">%s</ul>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
%s
<section class="sec sec-surface">
  <div class="wrap split rev top">
    <div class="sticky">%s</div>
    <div>
      <div class="sec-head"><h2 class="h2">Ablauf</h2><p>Vom Erstgespräch bis zur Verlaufskontrolle, in Ruhe und nachvollziehbar.</p></div>
      <ol class="path">%s</ol>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky">
      <h2 class="h2">Diagnostik mit Begründung</h2>
      <p>Untersucht wird, was eine Frage beantwortet. Pauschale Testpakete erzeugen oft Befunde ohne Konsequenz.</p>
    </div>
    <div class="accs">%s</div>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap split top">
    <div class="sec-head"><h2 class="h2">Grenzen</h2>
      <p>Was funktionelle Medizin ist, zeigt sich auch daran, was sie nicht ist.</p></div>
    <ul class="rows">
      <li><h3>Keine Facharztbezeichnung</h3><p>„Funktionelle Medizin“ ist keine geschützte Bezeichnung. Sie beschreibt hier eine Arbeitsweise, keine Zusatzqualifikation.</p></li>
      <li><h3>Kein Ersatz</h3><p>Leitliniengerechte Diagnostik und Behandlung bleiben vorrangig und werden weder ersetzt noch verzögert.</p></li>
      <li><h3>Kein Heilversprechen</h3><p>Die Qualität der Evidenz unterscheidet sich je nach Verfahren und wird im Gespräch offen benannt.</p></li>
      <li><h3>Keine Selbstbehandlung</h3><p>Verordnete Medikamente werden nicht eigenmächtig verändert oder abgesetzt.</p></li>
    </ul>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">Häufige Fragen</h2></div>
    <div class="accs">%s</div>
  </div>
</section>
%s""" % (phero("Funktionelle Medizin in Baden-Baden",
               "Beschwerden werden im Zusammenspiel betrachtet: Ernährung, Verdauung, Hormone, Stoffwechsel, "
               "Entzündung, Schlaf und Belastung.", "gespraech"),
         img("detail", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), prinz,
         syst, img("labor", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
         band("stadt3"),
         img("empfang", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), ablauf,
         diag, faqs, abbinder())
    html = page(slug, "Funktionelle Medizin Baden-Baden | Dr. med. Hildegard Muhle",
                "Funktionelle Medizin in der Privatpraxis Dr. med. Hildegard Muhle, Baden-Baden: Ursache vor Symptom, System vor Organ, "
                "begründete Diagnostik statt pauschaler Testpakete.",
                body, crumbs=[HOME, (slug, "Funktionelle Medizin")], faqs=FAQ_HOME)
    return (slug, html, {"prio": "0.9"})


def longevity():
    slug = "longevity.html"
    begin_page(slug)
    saeulen = "".join("<li><h3>%s</h3><p><span class=\"sub\">%s.</span> %s</p></li>" % s for s in LONGEVITY_SAEULEN)
    messen = "".join('<div class="frame"><h3>%s</h3><p>%s</p></div>' % m for m in LONGEVITY_MESSEN)
    nicht = _rows(LONGEVITY_NICHT)
    faqs = "".join(details(q, a, cls="sub") for q, a in FAQ_LONGEVITY)
    body = """%s
<section class="sec sec-surface">
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">Sieben Säulen</h2>
        <p>Die belastbarsten Einflussgrößen auf gesunde Jahre sind seit Langem bekannt. Sie kommen zuerst.</p></div>
      <ul class="rows wide">%s</ul>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">Diagnostik</h2>
      <p>Gemessen wird, was eine Entscheidung trägt. Aussagekraft entsteht durch den Verlauf.</p></div>
    <div class="cols-2">%s</div>
  </div>
</section>
%s
<section class="sec sec-dark">
  <div class="wrap split top">
    <div class="sec-head"><h2 class="h2">Klare Abgrenzung</h2>
      <p>Longevity-Medizin verspricht keine Lebensjahre. Sie arbeitet an den Faktoren, die sich belegen lassen.</p></div>
    <ul class="rows">%s</ul>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">Häufige Fragen</h2></div>
    <div class="accs">%s</div>
  </div>
</section>
%s
%s""" % (phero("Longevity-Medizin in Baden-Baden",
               "Im Mittelpunkt steht die Gesundheitsspanne: die Jahre, die man funktionsfähig und selbstbestimmt verbringt.",
               "bewegung"),
         saeulen, img("schlaf", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
         messen, band("wald"), nicht, faqs,
         med_hinweis("Die Longevity-Sprechstunde ergänzt die gesetzlichen Vorsorge- und Früherkennungsangebote und "
                     "ersetzt sie nicht. Bei akuten Beschwerden steht zuerst die reguläre Abklärung."),
         abbinder())
    html = page(slug, "Longevity-Medizin Baden-Baden | Dr. med. Hildegard Muhle",
                "Longevity-Sprechstunde in Baden-Baden: Gesundheitsspanne, Prävention und begründete Diagnostik – ohne "
                "Anti-Aging-Versprechen und ohne Deutung des biologischen Alters.",
                body, crumbs=[HOME, (slug, "Longevity")], faqs=FAQ_LONGEVITY)
    return (slug, html, {"prio": "0.9"})


def pages():
    return [funktionelle_medizin(), longevity()]
