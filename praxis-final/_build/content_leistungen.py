# -*- coding: utf-8 -*-
"""Leistungen (Übersicht) und die Schwerpunkt-Seiten.
Lange Texte (Risiken, Gegenanzeigen, Evidenz, FAQ) vollständig in Aufklappern."""
import config as C
import vorlage as V
from vorlage import (page, begin_page, img, band, details, confirm, abbinder, phero, med_hinweis,
                     termin_btn, esc)
from data import SERVICES, SPEKTRUM

HOME = ("index.html", "Startseite")

# Gestraffte Einordnung je Seite (3 Punkte, je höchstens zwei Sätze)
KURZ = {
    "ernaehrungsmedizin.html": [
        ("Verdauung als Kette", "Essverhalten, Magensäure, Enzyme, Galle, Schleimhaut und Mikrobiom hängen zusammen. "
         "Der Blick auf die Kette hilft, gezielter zu fragen, welche Abklärung sinnvoll ist."),
        ("„Detox“ ohne Versprechen", "„Detox“ ist kein definierter medizinischer Begriff. Für das pauschale Entfernen "
         "nicht benannter „Gifte“ gibt es keine belastbare Grundlage."),
        ("F.X. Mayr, ärztlich eingeordnet", "Das Konzept nach Franz Xaver Mayr richtet den Blick auf Essverhalten und eine "
         "zeitweise angepasste Ernährung. Welche Elemente sinnvoll und verträglich sind, wird individuell geprüft."),
    ],
    "hormonmedizin.html": [
        ("Regelkreise statt Einzelwerte", "Schilddrüse, Nebenniere, Geschlechtshormone und Insulin wirken zusammen. "
         "Ein einzelner auffälliger Wert erlaubt selten eine Entscheidung."),
        ("Was „bioidentisch“ bedeutet", "Bioidentische Hormone haben dieselbe Struktur wie körpereigene. "
         "„Bioidentisch“ oder „natürlich“ heißt nicht automatisch besser verträglich oder sicherer."),
        ("Zulassung und Rezeptur", "Zugelassene Arzneimittel sind in einem geregelten Verfahren geprüft. "
         "Individuelle Rezepturen haben nicht automatisch dieselbe Datengrundlage."),
    ],
    "schmerzmedizin.html": [
        ("Akut und chronisch", "Akuter Schmerz hat oft eine Warnfunktion. Chronischer Schmerz besteht über die "
         "erwartete Heilungszeit hinaus, häufig länger als drei Monate."),
        ("Mehr als ein Befund", "Bei chronischen Schmerzen wirken Körper, Nervensystem, Schlaf, Bewegung und Belastung "
         "zusammen. Das heißt nicht, Beschwerden seien „nur psychisch“."),
        ("Der funktionelle Blick", "Schlaf, Bewegungsmuster, Ernährung, Stoffwechsel und Medikamentenwirkungen werden "
         "einbezogen, soweit sie für das Beschwerdebild überprüfbar relevant sind."),
    ],
    "osteopathie.html": [
        ("Was Osteopathie ist", "Manuelle Untersuchungs- und Behandlungsmethoden, mit denen Beweglichkeit und Gewebe "
         "beurteilt werden. Sie ersetzt keine notwendige Diagnostik."),
        ("Manuelle Techniken", "Sanfte Mobilisation, Weichteil- und Dehntechniken oder gezielte Impulse, ausgewählt nach "
         "Diagnose und persönlichem Risiko. Ein Geräusch ist kein Erfolgsnachweis."),
        ("Auch für Kinder", "Kinder brauchen eine altersgerechte Diagnose, Einwilligung und Technik. Kinderärztliche "
         "Vorsorge und Behandlung werden nicht ersetzt."),
    ],
    "akupunktur-tcm.html": [
        ("Was Akupunktur ist", "Feine, sterile Einmalnadeln an ausgewählten Körperstellen. Die genauen Wirkmechanismen "
         "sind nicht vollständig geklärt."),
        ("Was TCM bedeutet", "Ein historisch gewachsenes Medizinsystem. Begriffe wie Qi oder Meridiane gehören zu seinem "
         "Erklärungsmodell, nicht zur bestätigten Anatomie."),
        ("Ergänzend, nach Diagnostik", "Akupunktur kann innerhalb eines ärztlich begründeten Plans ergänzend erwogen "
         "werden: nach der Diagnostik, nie an ihrer Stelle."),
    ],
    "integrative-onkologie.html": [
        ("Ergänzende Begleitung", "Mögliche Ziele sind der Umgang mit Beschwerden, Unterstützung im Alltag und "
         "Lebensqualität, abhängig von Krebsart und Therapiephase."),
        ("Keine Alternative", "Verfahren, die eine wirksame onkologische Behandlung ersetzen sollen, können Chancen "
         "verschlechtern. Heilung oder Tumorverkleinerung werden nicht versprochen."),
        ("Abgestimmt mit der Onkologie", "Jede ergänzende Maßnahme, auch frei verkäufliche Produkte und hoch dosierte "
         "Vitamine, wird vorab mit dem onkologischen Team abgestimmt."),
    ],
}

BAND = {"ernaehrungsmedizin.html": "wasser", "hormonmedizin.html": "wald", "schmerzmedizin.html": "stadt2",
        "osteopathie.html": "stadt4", "akupunktur-tcm.html": "allee", "integrative-onkologie.html": "stadt3"}

CONFIRM = {
    "ernaehrungsmedizin.html": "Mayr-Angebot: konkrete Bestandteile, Zielgruppe, Diagnostik, Dauer, Vorbereitung und Nachsorge",
    "hormonmedizin.html": "Hormonmedizin: Indikationen, verwendete zugelassene Präparate oder Rezepturen, Laborstrategie und Verlaufskontrollen",
    "schmerzmedizin.html": "Schmerzmedizin: verfügbare Bausteine, Kooperationen und Überweisungswege",
    "osteopathie.html": "Osteopathie: Diplom DAAO und Angebot Kinderosteopathie anhand aktueller Nachweise",
    "akupunktur-tcm.html": "Akupunktur: B-Diplom der DÄGfA anhand eines aktuellen Nachweises",
    "integrative-onkologie.html": "Integrative Onkologie: Qualifikationen, Kooperationen und tatsächlich angebotene begleitende Leistungen",
}

# Spektrum: Sätze, die interne Prüfvermerke enthielten, werden ersetzt (Vermerk → Kommentar)
SPEKTRUM_FIX = {
    "Begleitende integrative Onkologie":
        "Sammelbezeichnung für mögliche ergänzende Maßnahmen während oder nach einer Krebserkrankung. Ein "
        "Beratungsgespräch bezieht Diagnose, onkologischen Therapieplan, Beschwerden, Medikamente und sämtliche "
        "Nahrungsergänzungsmittel ein. Ergänzende Verfahren heilen Krebs nicht nachweislich und dürfen Operation, "
        "Bestrahlung oder medikamentöse Standardtherapie niemals ersetzen oder verzögern.",
    "Reise- und Flugmedizin":
        "Reise- und flugmedizinische Beratung richtet sich nach Reiseziel, Route, Dauer, Saison, geplanten Aktivitäten "
        "und individuellen Gesundheitsrisiken. Im persönlichen Gespräch werden Vorerkrankungen, Schwangerschaft, "
        "Medikamente, Allergien und der vollständige Impfstatus geprüft. Länderbestimmungen und medizinische "
        "Empfehlungen können sich ändern und werden jeweils aktuell geprüft.",
}


def _paras(xs):
    return "".join("<p>%s</p>" % x for x in xs)


def _strip_internal(text):
    """Entfernt den internen Satz „Die medizinischen Inhalte müssen … freigegeben werden.“"""
    cut = text.find(" Die medizinischen Inhalte müssen")
    return text[:cut] if cut > 0 else text


def detail(s, idx):
    slug = s["slug"]
    begin_page(slug)
    crumbs = [HOME, ("leistungen.html", "Leistungen"), (slug, s["nav"])]
    kurz = "".join("<li><h3>%s</h3><p>%s</p></li>" % k for k in KURZ[slug])
    ablauf = "".join('<div class="frame"><h3>%s</h3><p>%s</p></div>' % a for a in s["ablauf"])
    prep = "".join('<div class="frame"><h3>%s</h3><ul class="bul">%s</ul></div>'
                   % (h, "".join("<li>%s</li>" % x for x in xs)) for h, xs in s["prep"])
    risks = "".join("<h3>%s</h3><p>%s</p>" % r for r in s["risks"])
    contra = _paras(s["contra"]) + '<p class="note"><strong>%s.</strong> %s</p>' % s["contra_note"]
    sources = "".join('<li><a href="%s" rel="noopener" target="_blank">%s<span class="sr-only"> (externer Link, neues Fenster)</span></a></li>'
                      % (u, esc(t)) for t, u in s["sources"])
    evidence = "<p>%s</p><h3>Quellen zur Einordnung</h3><ul class=\"sources\">%s</ul>" % (s["evidence"], sources)
    faqs = "".join(details(q, "<p>%s</p>" % a, cls="sub") for q, a in s["faqs"])
    body = """%s
%s
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div>
      <div class="sec-head"><h2 class="h2">Einordnung</h2></div>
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
      <h2 class="h2">Sicherheit und Grenzen</h2>
      <p>Risiken, Gegenanzeigen und der Stand der Wissenschaft – vollständig, zum Aufklappen.</p>
    </div>
    <div>
      <div class="accs">%s%s%s</div>
      <h2 class="h3 faq-h">Häufige Fragen</h2>
      <div class="accs">%s</div>
    </div>
  </div>
</section>
%s
%s""" % (
        confirm(slug, CONFIRM[slug]),
        phero(s["h1"], s["lede"], s["photo"]),
        img(s["photo2"], ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), kurz,
        s["ablauf_h"], ablauf,
        band(BAND[slug]),
        s["anwendung_h"], _paras(s["anwendung"]), s["anwendung_note"][0], s["anwendung_note"][1],
        img("gespraech", ratio="r-43"),
        s["prep_h"], prep,
        details(s["risk_h"], risks), details(s["contra_h"], contra), details(s["evidence_h"], evidence),
        faqs,
        med_hinweis(_strip_internal(s["closing"])),
        abbinder())
    html = page(slug, s["title"], s["desc"], body, crumbs=crumbs, faqs=s["faqs"],
                og_img="assets/img/%s.jpg" % (s["photo"] if V.has_img(s["photo"]) else "stadt"))
    return (slug, html, {"prio": "0.8"})


def leistungen():
    slug = "leistungen.html"
    begin_page(slug)
    crumbs = [HOME, (slug, "Leistungen")]
    rows = []
    for i, s in enumerate(SERVICES):
        rows.append("""<article class="focus%s" id="%s">
  <a class="fig-link" href="%s" tabindex="-1" aria-hidden="true">%s</a>
  <div class="focus-t">
    <h3 class="h2"><a class="chap-a" href="%s">%s</a></h3>
    <p class="chap-cat">%s</p>
    <p>%s</p>
    <a class="more" href="%s" aria-label="%s: mehr erfahren">Mehr erfahren</a>
  </div>
</article>""" % (" flip" if i % 2 else "", s["slug"].replace(".html", ""), s["slug"], img(s["photo"], ratio="r-32"), s["slug"], s["nav"],
                 s["subtitle"], s["card"], s["slug"], s["nav"]))
    rows.append("""<article class="focus%s" id="orthopaedie">
  <a class="fig-link" href="orthopaedie.html" tabindex="-1" aria-hidden="true">%s</a>
  <div class="focus-t">
    <h3 class="h2"><a class="chap-a" href="orthopaedie.html">Orthopädie</a></h3>
    <p class="chap-cat">Bewegungsapparat</p>
    <p>Rücken, Gelenke und Sportverletzungen: ärztlich eingeordnet, manuell und sportmedizinisch begleitet.</p>
    <a class="more" href="orthopaedie.html" aria-label="Orthopädie: mehr erfahren">Mehr erfahren</a>
  </div>
</article>""" % (" flip" if len(SERVICES) % 2 else "", img("ortho-untersuchung", ratio="r-32")))
    groups = []
    GIMG = {"haende": "wasser"}  # Hände stehen schon bei Osteopathie
    for gi, (gname, gimg, items) in enumerate(SPEKTRUM):
        gimg = GIMG.get(gimg, gimg)
        accs = "".join(details(t, "<p>%s</p>" % SPEKTRUM_FIX.get(t, x)) for t, x in items)
        groups.append("""<div class="group"%s>
  <div class="split top%s">
    <div class="sticky">%s</div>
    <div><h3 class="h3 group-h">%s</h3><div class="accs">%s</div></div>
  </div>
</div>""" % (' id="diagnostik"' if gi == 0 else "", " rev" if gi % 2 else "", img(gimg, ratio="r-43"), gname, accs))
    body = """%s
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">Sieben Schwerpunkte</h2>
      <p>Welcher Schwerpunkt im Vordergrund steht, entscheidet sich nach Anamnese und Befund.</p></div>
    %s
  </div>
</section>
<section class="sec sec-surface">
  %s
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">Das gesamte Spektrum</h2>
      <p>Jedes Verfahren mit Ablauf, Grenzen und Risiken. Angewendet wird nur, was nach ärztlicher Beurteilung begründet ist.</p></div>
    %s
  </div>
</section>
%s
%s""" % (phero("Leistungen der Privatpraxis", "Sieben Schwerpunkte und das gesamte Spektrum, jeweils mit offen benannten Grenzen.",
               "praxis-raum"),
         "\n".join(rows),
         confirm(slug, "Leistungsspektrum (u. a. Colon-Hydro-Therapie, Eigenbluttherapie, Ozon- und Sauerstofftherapie, "
                       "Homöopathie, Hochdosis-Vitamine, Misteltherapie, Neuraltherapie) als tatsächliches Praxisangebot; "
                       "Reise-/Flugmedizin und Gelbfieberimpfstelle"),
         "\n".join(groups),
         med_hinweis("Die Beschreibungen dienen der Orientierung und ersetzen keine Untersuchung, Diagnose oder "
                     "persönliche Behandlungsempfehlung. Leitliniengerechte Medizin wird durch ergänzende Verfahren "
                     "weder ersetzt noch verzögert."),
         abbinder())
    html = page(slug, "Leistungen | Dr. med. Hildegard Muhle, Baden-Baden",
                "Leistungen der Privatpraxis Dr. med. Hildegard Muhle in Baden-Baden: sieben Schwerpunkte und das gesamte "
                "Spektrum mit Ablauf, Grenzen und Risiken je Verfahren.",
                body, crumbs=crumbs)
    return (slug, html, {"prio": "0.9"})


def pages():
    out = [leistungen()]
    for i, s in enumerate(SERVICES):
        out.append(detail(s, i))
    return out
