# -*- coding: utf-8 -*-
"""Orthopädie (Beispieltext). Aufbau wie longevity.html:
phero · Beschwerdebilder (Säulen-Muster) · Untersuchung (Rahmen) · Bildband · Behandlungsansatz (dunkel) ·
Ablauf · Häufige Fragen · Medizinischer Hinweis · Abbinder.

ALLES HIER IST BEISPIELTEXT. Jeder Absatz trägt einen HTML-Kommentar; Aussagen, die Frau Dr. Muhle
bestätigen muss, stehen in 【…】. Qualifikationsgrundlage nur: Fachärztin für Allgemeinmedizin mit
Zusatzbezeichnungen Chirotherapie, Sportmedizin, Naturheilverfahren, Akupunktur; Osteopathie (DAAO).
Keine Facharztbezeichnung „Orthopädie“ behaupten (geschützte Gebietsbezeichnung)."""
import vorlage as V
from vorlage import page, begin_page, img, band, details, confirm, abbinder, phero, med_hinweis, todo

HOME = ("index.html", "Startseite")
SLUG = "orthopaedie.html"

BT = "<!-- BEISPIELTEXT – VOR VERÖFFENTLICHUNG VON FRAU DR. MUHLE BESTÄTIGEN -->"


def p(text, cls=""):
    """Absatz mit Beispieltext-Kommentar."""
    return '%s<p%s>%s</p>' % (BT, (' class="%s"' % cls) if cls else "", text)


# Beschwerdebilder: (Titel, Bereich, Text) – allgemein gehalten, keine Heilversprechen
BESCHWERDEN = [
    ("Rücken", "Lendenwirbelsäule, Kreuz, Becken",
     "Rückenschmerzen sind häufig und haben meist keinen gefährlichen Befund. Wichtig ist, Warnzeichen sicher auszuschließen."),
    ("Nacken und Schulter", "Halswirbelsäule, Schultergürtel, Arm",
     "Verspannungen, eingeschränkte Beweglichkeit und ausstrahlende Beschwerden werden zusammen mit Haltung und Belastung betrachtet."),
    ("Knie und Hüfte", "Gelenkführung, Muskulatur, Belastung",
     "Schmerzen bei Bewegung oder nach Belastung werden nach Ursache, Alter und Aktivität eingeordnet."),
    ("Sportverletzungen", "Zerrung, Verstauchung, Überlastung",
     "Nach einer Verletzung und bei wiederkehrender Überlastung stellt sich die Frage, was belastbar ist und was Schonung braucht."),
    ("Haltung und Bewegungsmuster", "Arbeitsplatz, Alltag, Training",
     "Wiederkehrende Beschwerden hängen oft mit Haltung, Bewegungsgewohnheiten und der Belastung im Alltag zusammen."),
]

# Untersuchung: (Titel, Text)
UNTERSUCHUNG = [
    ("Gespräch und Vorgeschichte",
     "Beginn und Verlauf der Beschwerden, Auslöser, bisherige Behandlungen, Medikamente sowie Alltag und Sport."),
    ("Körperliche Untersuchung",
     "Haltung, Gang, Beweglichkeit, Kraft und Nervenfunktion, nach Beschwerdebild geordnet. %s" %
     todo("Umfang der Untersuchung bestätigen")),
    ("Bildgebung nur mit Frage",
     "Röntgen, Ultraschall oder MRT werden veranlasst, wenn das Ergebnis die Behandlung verändert. %s" %
     todo("Ob Ultraschall in der Praxis selbst erfolgt oder überwiesen wird, bestätigen")),
    ("Warnzeichen zuerst",
     "Lähmungen, Taubheit im Genitalbereich, Fieber oder starke Schmerzen nach einem Unfall brauchen sofortige Abklärung."),
]

# Behandlungsansatz und Grenzen: (Titel, Text)
ANSATZ = [
    ("Beratung und Belastungssteuerung",
     "Erklären, was der Befund bedeutet, und gemeinsam festlegen, was Bewegung und Belastung im Alltag zulassen."),
    ("Manuelle Medizin",
     "Chirotherapie und osteopathische Techniken kommen nur nach Untersuchung und Sicherheitsprüfung infrage. %s" %
     todo("Angewendete Techniken bestätigen")),
    ("Schmerzmedizinische Begleitung",
     "Schmerzlinderung ist ein Baustein und ersetzt nicht die Suche nach der Ursache. %s" %
     todo("Verfügbare Verfahren bestätigen")),
    ("Sportmedizinische Einordnung",
     "Die Rückkehr zu Training und Wettkampf richtet sich nach der Belastbarkeit und nicht nach dem Kalender."),
    ("Überweisung, wenn nötig",
     "Operative Fragen und Spezialdiagnostik gehören zu Fachärztinnen und Fachärzten für Orthopädie und Unfallchirurgie. "
     "Die Praxis ist kein operatives Zentrum. %s" % todo("Kooperationen und Überweisungswege bestätigen")),
]

# Ablauf: (Titel, Text)
ABLAUF = [
    ("Erstgespräch",
     "Für das erste Gespräch wird ausreichend Zeit eingeplant. %s" % todo("Dauer bestätigen")),
    ("Untersuchung",
     "Körperliche Untersuchung nach Beschwerdebild, bei Bedarf Veranlassung weiterer Diagnostik."),
    ("Besprechung",
     "Was die Befunde zeigen, was sie nicht zeigen und welche nächsten Schritte sinnvoll sind."),
    ("Plan und Verlauf",
     "Wenige, überprüfbare Schritte. Ob sie helfen, wird gemeinsam kontrolliert und der Plan bei Bedarf angepasst."),
]

FAQ = [
    ("Brauche ich eine Überweisung?",
     "Für die Privatpraxis ist in der Regel keine Überweisung nötig. %s Vorhandene Befunde und Bilder bringen Sie bitte mit." %
     todo("Bestätigen")),
    ("Was sollte ich zum Termin mitbringen?",
     "Arztbriefe, Befunde, Bildgebung (Bilddatenträger oder Bericht) und eine Liste Ihrer Medikamente. "
     "Bequeme Kleidung erleichtert die Untersuchung."),
    ("Wird bei jeder Beschwerde geröntgt oder ein MRT gemacht?",
     "Nein. Bildgebung wird nur veranlasst, wenn sie die Entscheidung über die Behandlung beeinflusst."),
    ("Ersetzt die Sprechstunde die fachärztliche Orthopädie?",
     "Nein. Sie ergänzt die fachärztliche Versorgung. Bei Operationsfragen oder besonderer Spezialdiagnostik "
     "wird an entsprechende Fachärztinnen und Fachärzte überwiesen."),
    ("Welche Rolle spielen Chirotherapie und Osteopathie?",
     "Sie können nach einer Untersuchung als Baustein erwogen werden. Eine Garantie für den Erfolg gibt es nicht, "
     "und nicht jede Beschwerde eignet sich für manuelle Techniken."),
    ("Wie lange dauert ein Termin?",
     "Das Erstgespräch ist länger als ein Routinetermin. %s" % todo("Konkrete Dauer bestätigen")),
]

# Quellen der Strukturrecherche (nur Aufbau, keine Formulierungen übernommen) – nur in bestaetigen-liste.md
RECHERCHE = [
    "https://www.dr-gumpert.de/html/symptome_in_der_orthopaedie.html (Gliederung der Beschwerden nach Körperregion; Überschriften gelesen)",
    "https://www.dr-hannich.de/index.php/klassische-orthopaedie (Leistungsübersicht einer orthopädischen Praxis; Seite abgerufen, Inhalt nicht auswertbar; nur Suchergebnis)",
    "https://www.uni-potsdam.de/de/sportmedizin/hochschulambulanz/orthopaedie (Sportorthopädie, Untersuchungsumfang; Seitenüberschrift gelesen)",
    "https://www.apotheken.de/krankheiten/hintergrundwissen/4446-anamnese-und-klinische-untersuchung-in-der-orthopadie (Ablauf Anamnese und Untersuchung; nur Suchergebnis gesehen)",
    "https://www.klinikum-oberberg.de/standorte/mvz-medizinisches-versorgungszentrum-oberberg-gmbh/orthopaedische-facharztpraxis/leistungsspektrum (Aufbau Leistungsspektrum; nur Suchergebnis gesehen)",
    "https://www.arzt-auskunft.de/orthopaedie/ (Verzeichnis, typische Beschwerdebilder; nur Suchergebnis gesehen)",
]


def orthopaedie():
    begin_page(SLUG)
    for q in RECHERCHE:
        V.RECHERCHE.append((SLUG, q))
    beschwerden = "".join('<li><h3>%s</h3>%s</li>' % (t, p('<span class="sub">%s.</span> %s' % (b, x)))
                          for t, b, x in BESCHWERDEN)
    untersuchung = "".join('<div class="frame"><h3>%s</h3>%s</div>' % (t, p(x)) for t, x in UNTERSUCHUNG)
    ansatz = "".join('<li><h3>%s</h3>%s</li>' % (t, p(x)) for t, x in ANSATZ)
    ablauf = "".join('<li><h3>%s</h3>%s</li>' % (t, p(x)) for t, x in ABLAUF)
    faqs = "".join(details(q, p(a), cls="sub") for q, a in FAQ)
    body = """%s
%s
%s
<section class="sec sec-surface">
  %s
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">Beschwerdebilder</h2>
        %s</div>
      <ul class="rows wide">%s</ul>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
<section class="sec">
  %s
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">Untersuchung</h2>
      %s</div>
    <div class="cols-2">%s</div>
  </div>
</section>
%s
<section class="sec sec-dark">
  %s
  <div class="wrap split top">
    <div class="sec-head"><h2 class="h2">Behandlungsansatz und Grenzen</h2>
      %s</div>
    <ul class="rows">%s</ul>
  </div>
</section>
<section class="sec sec-surface">
  %s
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">Ablauf</h2>
      %s</div>
    <ol class="path">%s</ol>
  </div>
</section>
<section class="sec">
  %s
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">Häufige Fragen</h2></div>
    <div class="accs">%s</div>
  </div>
</section>
%s
%s""" % (
        confirm(SLUG, "Orthopädie (gesamte Seite ist Beispieltext): Seitentitel „Orthopädie“ rechtlich prüfen, weil es sich um "
                      "eine Gebietsbezeichnung handelt und Frau Dr. Muhle Fachärztin für Allgemeinmedizin ist; Formulierungen so "
                      "halten, dass keine Facharztqualifikation Orthopädie nahegelegt wird"),
        BT,
        phero("Orthopädische Beschwerden in Baden-Baden",
              "Beschwerden an Rücken, Gelenken und Muskulatur werden ärztlich eingeordnet: manuell, sportmedizinisch und mit Blick auf den Alltag.",
              "ortho-untersuchung"),
        confirm(SLUG, "Abschnitt Beschwerdebilder: Auswahl der Körperregionen als tatsächlicher Schwerpunkt der Sprechstunde"),
        p("Beschwerden werden nach Körperregion geordnet."), beschwerden,
        img("ortho-bewegung", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
        confirm(SLUG, "Abschnitt Untersuchung: Umfang der körperlichen Untersuchung, eigene Ultraschalldiagnostik oder Überweisung, Röntgen/MRT nur auf Überweisung"),
        p("Am Anfang stehen das Gespräch und die körperliche Untersuchung. Weitere Diagnostik folgt nur, wenn sie eine Entscheidung trägt."),
        untersuchung,
        band("stadt4"),
        confirm(SLUG, "Abschnitt Behandlungsansatz: angewendete manuelle Techniken (Chirotherapie, Osteopathie), verfügbare schmerzmedizinische Verfahren, Kooperationen und Überweisungswege"),
        p("Konservativ vor operativ, manuell wo sinnvoll, überweisen wo nötig."), ansatz,
        confirm(SLUG, "Abschnitt Ablauf: Dauer des Erstgesprächs, Reihenfolge von Untersuchung und Besprechung, Verlaufskontrollen"),
        p("Vom ersten Gespräch bis zur Verlaufskontrolle, in Ruhe und nachvollziehbar."), ablauf,
        confirm(SLUG, "Abschnitt Häufige Fragen: Überweisung nötig oder nicht, Termindauer, Mitbringliste. FAQPage-Strukturdaten bewusst weggelassen, bis alle Antworten bestätigt sind"),
        faqs,
        med_hinweis("Die Sprechstunde ergänzt die fachärztliche Versorgung und ersetzt sie nicht. Nach einem Unfall, bei Lähmungen, "
                    "Taubheitsgefühlen, Fieber oder starken Schmerzen zuerst ärztlich abklären lassen."),
        abbinder())
    html = page(SLUG, "Orthopädie Baden-Baden | Dr. med. Hildegard Muhle",
                "Orthopädische Beschwerden in Baden-Baden: Rücken, Nacken, Gelenke und Sportverletzungen ärztlich eingeordnet, "
                "mit manueller Medizin und Sportmedizin. Dr. med. Hildegard Muhle.",
                body, crumbs=[HOME, (SLUG, "Orthopädie")], og_img="assets/img/stadt4.jpg")
    return (SLUG, html, {"prio": "0.8"})


def pages():
    return [orthopaedie()]
