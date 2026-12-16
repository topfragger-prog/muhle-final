# -*- coding: utf-8 -*-
"""Über mich, Team, Kontakt, Flugmedizin."""
import os
import urllib.parse

import config as C
import logo_paths as L
import vorlage as V
from vorlage import (page, begin_page, img, band, details, confirm, abbinder, phero, todo, termin_btn,
                     tel_link, mail_link, esc)

P = C.PRAXIS
HOME = ("index.html", "Startseite")


# ---------------------------------------------------------------------------
def ueber_mich():
    slug = "ueber-mich.html"
    begin_page(slug)
    stationen = [
        ("Studium und Promotion", "Medizinstudium an der RWTH Aachen und der LMU München, Promotion am Klinikum "
                                  "Großhadern in der Gynäkologie und Geburtshilfe."),
        ("Naturheilkunde", "Im Münchener Modell von TU und LMU früh zur Naturheilkunde gekommen, später selbst "
                           "Dozentin für Naturheilverfahren."),
        ("NIH, Washington", "Mitarbeit in einer Expertenkommission zur Fiebertherapie des Krebses."),
        ("Memorial Sloan-Kettering, New York", "Station an einem großen onkologischen Zentrum der USA."),
        ("Indien und China", "Studienaufenthalte zu traditionellen Medizinsystemen."),
        ("Klinik und Notarztdienst", "Chirurgie und Orthopädie, Notarztdienst und Klinik für Naturheilverfahren, "
                                     "zuletzt als Oberärztin an der Max Grundig Klinik Bühlerhöhe."),
        ("Privatpraxis in Baden-Baden", "Schulmedizin, funktionelle Ursachensuche und Naturheilverfahren unter einem Dach."),
    ]
    st = "".join("<li><h3>%s</h3><p>%s</p></li>" % s for s in stationen)
    body = """%s
%s
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div class="prose">
      <h2 class="h2">Haltung</h2>
      <p class="lede">Wer lange in Klinik, Notarztdienst und Praxis gearbeitet hat, kennt beide Erfahrungen: die Medizin, die Leben rettet, und die Sprechstunde, in der alle Befunde unauffällig sind und der Mensch trotzdem nicht gesund ist.</p>
      <p>Für die zweite Situation braucht es keinen neuen Glauben, sondern mehr Systematik.</p>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">Werdegang</h2><p>Von Aachen über Washington nach Baden-Baden.</p></div>
      <ol class="path">%s</ol>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
%s
<section class="sec">
  <div class="wrap split">
    <div class="frame">
      <h2 class="h3">Qualifikationen</h2>
      <ul class="rows quali-list">
        <li><p><strong>Fachärztin für Allgemeinmedizin</strong></p></li>
        <li><p><strong>Zusatzbezeichnungen</strong><br>Naturheilverfahren, Homöopathie, Akupunktur, Sportmedizin, Chirotherapie</p></li>
        <li><p><strong>Osteopathie</strong><br>Diplom der DAAO, auch Kinderosteopathie</p></li>
        <li><p><strong>Akupunktur</strong><br>B-Diplom der DÄGfA</p></li>
      </ul>
    </div>
    %s
  </div>
</section>
%s""" % (
        confirm(slug, "Werdegang (Stationen, Funktionen, Zeiträume) und alle Qualifikationen: Facharzt Allgemeinmedizin, "
                      "Zusatzbezeichnungen, DAAO-Diplom, Kinderosteopathie, DÄGfA-B-Diplom"),
        phero("Dr. med. Hildegard Muhle",
              "Fachärztin für Allgemeinmedizin. Schulmedizin, funktionelle Ursachensuche und ärztliche "
              "Naturheilverfahren in einer Privatpraxis in Baden-Baden.", "portrait"),
        img("portrait2", ratio="r-43"), st,
        img("stadt3", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
        band("allee"),
        img("detail", ratio="r-43"),
        abbinder())
    ld = [{"@type": "Physician", "@id": C.DOMAIN + "/ueber-mich.html#aerztin", "name": P["name"],
           "medicalSpecialty": "PrimaryCare", "worksFor": {"@id": C.DOMAIN + "/#praxis"},
           "alumniOf": [{"@type": "CollegeOrUniversity", "name": "RWTH Aachen"},
                        {"@type": "CollegeOrUniversity", "name": "Ludwig-Maximilians-Universität München"}],
           "knowsAbout": ["Funktionelle Medizin", "Longevity", "Naturheilverfahren", "Osteopathie", "Akupunktur",
                          "Flugmedizin"]}]
    html = page(slug, "Dr. med. Hildegard Muhle – Werdegang | Baden-Baden",
                "Dr. med. Hildegard Muhle, Fachärztin für Allgemeinmedizin: Werdegang von der RWTH Aachen und LMU "
                "München über das NIH in Washington bis zur Privatpraxis in Baden-Baden.",
                body, crumbs=[HOME, (slug, "Über mich")], extra_ld=ld)
    return (slug, html, {"prio": "0.8"})


# ---------------------------------------------------------------------------
def team():
    slug = "team.html"
    begin_page(slug)
    members = ""
    for i in (1, 2, 3):
        members += """<article>
  %s
  <h3>%s</h3>
  <p>%s</p>
</article>""" % (img("team%d" % i, ratio="r-45", sizes="(min-width: 48rem) 30vw, 100vw"),
                 todo("Name der Mitarbeiterin"), todo("Funktion, z. B. Empfang und Terminplanung"))
    body = """%s
%s
<section class="sec sec-surface">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">Am Telefon, am Empfang, in der Sprechstunde</h2>
      <p>Drei Mitarbeiterinnen begleiten Ihren Termin von der ersten Anfrage bis zur Nachsorge.</p></div>
    <div class="team">%s</div>
  </div>
</section>
%s""" % (confirm(slug, "Team: Namen, Funktionen und Fotos der drei Mitarbeiterinnen; Einverständnis zur Veröffentlichung"),
         phero("Das Team der Praxis", "Freundlich am Telefon, sorgfältig in der Organisation, ruhig am Empfang.", "empfang"),
         members, abbinder())
    html = page(slug, "Team | Dr. med. Hildegard Muhle, Baden-Baden",
                "Das Team der Privatpraxis Dr. med. Hildegard Muhle in Baden-Baden: drei Mitarbeiterinnen für Telefon, "
                "Empfang, Terminplanung und Organisation.",
                body, crumbs=[HOME, (slug, "Team")], noindex=not C.TEAM_SICHTBAR)
    return (slug, html, {"noindex": not C.TEAM_SICHTBAR, "prio": "0.5"})


# ---------------------------------------------------------------------------
def map_box():
    q = P["maps_query"]
    ext = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)
    return """<div class="map" data-map="%s">
  <div class="map-c">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>
    <p><strong>Karte von Google Maps</strong></p>
    <p>Die Karte wird erst nach Ihrem Klick geladen. Dabei werden Daten, unter anderem Ihre IP-Adresse, an Google übertragen. Mehr dazu in der <a class="lnk" href="datenschutz.html#maps">Datenschutzerklärung</a>.</p>
    <button class="btn btn-line" type="button" data-map-load hidden><span>Karte laden</span></button>
    <a class="lnk" href="%s" rel="noopener" target="_blank">In Google Maps öffnen<span class="sr-only"> (externe Seite, neues Fenster)</span></a>
  </div>
</div>""" % (esc(q), esc(ext))


def kontakt():
    slug = "kontakt.html"
    begin_page(slug)
    parken = "".join("<li><h3>%s</h3><p>%s, wenige Gehminuten zur Praxis</p></li>" % p for p in P["parken"])
    chat = ""
    if C.CHAT_AKTIV:
        chat = ('<li><h3>Praxis-Assistent</h3><p>Nimmt Ihren Terminwunsch auf und leitet ihn an die Praxis weiter. '
                'Die Praxis meldet sich zur Bestätigung.</p>'
                '<p><button class="btn btn-line btn-sm" type="button" data-chat-open><span>Assistent öffnen</span></button></p></li>')
    body = """%s
<section class="sec sec-surface" id="termin">
  <div class="wrap split top">
    <div>
      <h2 class="h2">Termin vereinbaren</h2>
      <p class="lede termin-lede">%s. Für das Erstgespräch wird ausreichend Zeit eingeplant.</p>
      <ul class="rows termin-wege">
        <li><h3>Telefon</h3><p>%s</p><p class="small muted">%s</p></li>
        <li><h3>E-Mail</h3><p>%s</p><p class="small muted">Bitte keine ausführlichen Gesundheitsangaben per E-Mail.</p></li>
        %s
      </ul>
    </div>
    <div class="frame">
      <h2 class="h3">Praxis</h2>
      <dl class="contact-list">
        <div><dt>Anschrift</dt><dd>%s<br>%s<br>%s %s</dd></div>
        <div><dt>Telefon</dt><dd>%s</dd></div>
        <div><dt>Fax</dt><dd>%s</dd></div>
        <div><dt>E-Mail</dt><dd>%s</dd></div>
        <div><dt>Sprechzeiten</dt><dd>%s<br>%s</dd></div>
        <div><dt>Abrechnung</dt><dd class="small">%s</dd></div>
      </dl>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div>
      <div class="sec-head"><h2 class="h2">Anfahrt und Parken</h2>
        <p>Die Praxis liegt mitten in der Innenstadt, wenige Schritte von der Lichtentaler Allee.</p></div>
      <ul class="rows">
        %s
        <li><h3>Bus</h3><p>Haltestelle Augustaplatz, wenige Gehminuten</p></li>
        <li><h3>Barrierefreiheit</h3><p>%s</p></li>
      </ul>
    </div>
    %s
  </div>
</section>
<section class="sec sec-tight">
  <div class="wrap">
    <aside class="frame med-note" aria-label="Notfall">
      <h2 class="h4">Im Notfall</h2>
      <p>Rufen Sie bei lebensbedrohlichen Beschwerden sofort 112. Außerhalb der Sprechzeiten erreichen Sie den ärztlichen Bereitschaftsdienst unter 116117.</p>
    </aside>
  </div>
</section>
%s""" % (
        phero("Kontakt und Anfahrt", "%s, %s %s. %s." % (P["strasse"], P["plz"], P["ort"], P["termine"]), "stadt4",
              cta=False),
        P["termine"], tel_link(), P["sprechzeiten_lang"], mail_link(), chat,
        P["praxis"], P["strasse"], P["plz"], P["ort"], tel_link(), P["fax"], mail_link(),
        P["sprechzeiten_lang"], P["termine"], P["abrechnung"],
        parken, todo("Zugang, Stockwerk, Aufzug – bitte ergänzen"), map_box(),
        band("stadt"))
    html = page(slug, "Kontakt und Anfahrt | Dr. med. Hildegard Muhle",
                "Privatpraxis Dr. med. Hildegard Muhle, Ludwig-Wilhelm-Platz 7, 76530 Baden-Baden: Telefon 07221 3579543, "
                "Sprechzeiten Mo–Fr 9–17 Uhr, Parkhäuser in der Nähe.",
                body, crumbs=[HOME, (slug, "Kontakt")])
    return (slug, html, {"prio": "0.9"})


# ---------------------------------------------------------------------------
PLANE = L.PLANE
CLOUD = "M0 44 a22 22 0 0 1 34 -20 a30 30 0 0 1 56 -8 a20 20 0 0 1 34 14 h70"


def _sky():
    return """<div class="fm-sky" aria-hidden="true">
  <svg viewBox="0 0 1440 600" preserveAspectRatio="xMidYMid slice">
    <g data-cloud="2" transform="translate(1080 60) scale(1.2)"><path class="cloud" d="%s"/></g>
    <g data-cloud="1.5" transform="translate(760 470) scale(.8)"><path class="cloud" d="%s"/></g>
  </svg>
</div>""" % (CLOUD, CLOUD)


def _arc():
    d = "M40 300 C 200 300, 380 230, 556 70"
    return """<svg class="fm-arc" viewBox="0 0 600 340" aria-hidden="true">
  <path class="trail-ghost" d="%s"/>
  <path class="trail" id="fm-trail" d="%s"/>
  <circle class="dot" cx="40" cy="300" r="5"/>
  <text x="40" y="328">Baden-Baden</text>
  <g id="fm-plane" transform="translate(556 70) rotate(-42)"><path class="plane" d="%s" transform="scale(2.2)"/></g>
</svg>""" % (d, d, PLANE)


def _pdf_meta(name):
    return os.path.getsize(os.path.join(V.ROOT, "downloads", "flugmedizin", name)) // 1024


def flugmedizin():
    slug = "flugmedizin.html"
    begin_page(slug)
    klassen = "".join("<li>%s</li>" % k for k in ("Klasse 1", "Klasse 2", "LAPL", "Kabinenpersonal"))
    unters = [
        ("Erstuntersuchung", "Erste Tauglichkeitsuntersuchung für eine Klasse, auch beim Wechsel in eine höhere "
                             "Klasse, etwa von LAPL auf Klasse 2."),
        ("Verlängerung", "Untersuchung, solange das Tauglichkeitszeugnis der gleichen Klasse noch gültig ist."),
        ("Erneuerung", "Untersuchung, wenn die Gültigkeit des Tauglichkeitszeugnisses bereits abgelaufen ist."),
        ("Beratung bei Veränderungen", "Neue Befunde, Medikamente oder Operationen werden flugmedizinisch eingeordnet."),
    ]
    u = "".join("<li><h3>%s</h3><p>%s</p></li>" % x for x in unters)
    steps = [
        ("Termin und Antrag", "Termin vereinbaren und den Antrag auf ein Tauglichkeitszeugnis vorab ausfüllen."),
        ("Untersuchung", "Gespräch, körperliche Untersuchung und Sehtest; der Umfang richtet sich nach Klasse und Anlass."),
        ("Befund und nächste Schritte", "Das Ergebnis wird besprochen. Ob weitere fachärztliche Unterlagen nötig sind, wird gemeinsam geklärt."),
    ]
    st = "".join('<li><span class="wp" aria-hidden="true"></span><h3>%s</h3><p>%s</p></li>' % s for s in steps)
    downloads = [
        ("Antrag", "Antrag auf ein Tauglichkeitszeugnis", "antrag-tauglichkeitszeugnis.pdf", "1 Seite"),
        ("Fragebogen", "„Mental Health“-Fragebogen", "mental-health-fragebogen-flugmedizin.pdf", "2 Seiten"),
        ("Anleitung", "Augenärztlicher Untersuchungsbericht", "anleitung-augenaerztlicher-untersuchungsbericht.pdf", "1 Seite"),
    ]
    passes = "".join("""<a class="pass" href="downloads/flugmedizin/%s" target="_blank" rel="noopener">
  <span class="pass-top"><span class="k">%s</span><b>%s</b><span class="small muted">PDF · %s · %d KB</span></span>
  <span class="pass-bot"><span>Stand: %s</span><span class="dl">Öffnen<span class="sr-only"> (PDF, neues Fenster)</span></span></span>
</a>""" % (f, k, t, pg, _pdf_meta(f), todo("MM/JJJJ")) for k, t, f, pg in downloads)
    unterlagen = [
        "Gültiger Personalausweis oder Reisepass",
        "Das zuletzt ausgestellte Tauglichkeitszeugnis (Medical) und die Lizenz, falls vorhanden",
        "Aktuelle Medikamentenliste sowie relevante Befunde und Arztberichte",
        "Brille oder Kontaktlinsen und, wenn vorhanden, die aktuelle Brillenverordnung",
        "Den vorab ausgefüllten Antrag (Download unten)",
    ]
    faqs = [
        ("Gibt es einen Fliegerarzt in Baden-Baden?",
         "Die Privatpraxis Dr. Muhle am Ludwig-Wilhelm-Platz 7 bietet eine flugmedizinische Sprechstunde an. "
         "Welche Tauglichkeitsklassen untersucht werden, steht oben auf dieser Seite."),
        ("Wie verlängere ich mein Medical Klasse 2?",
         "Vereinbaren Sie rechtzeitig vor Ablauf einen Termin. Bringen Sie das aktuelle Medical, die Lizenz, eine "
         "Medikamentenliste und gegebenenfalls Ihre Sehhilfe mit. Die Verlängerungsuntersuchung erfolgt, solange das "
         "Zeugnis der gleichen Klasse noch gültig ist."),
        ("Was ist der Unterschied zwischen Verlängerung und Erneuerung?",
         "Eine Verlängerung erfolgt bei einem noch gültigen Tauglichkeitszeugnis der gleichen Klasse, eine Erneuerung "
         "nach Ablauf der Gültigkeit."),
        ("Was gilt beim Wechsel in eine höhere Klasse?",
         "Wird erstmals ein Tauglichkeitszeugnis einer höheren Klasse beantragt, etwa von LAPL auf Klasse 2, gilt das "
         "als Erstuntersuchung für diese Klasse."),
        ("Welche Formulare sollte ich vorab ausfüllen?",
         "Den Antrag auf ein Tauglichkeitszeugnis und, falls angefordert, den „Mental Health“-Fragebogen. Beide stehen "
         "oben als PDF bereit."),
        ("Darf ich mit neuen Medikamenten oder nach einer Operation fliegen?",
         "Das lässt sich nur individuell beurteilen. Bringen Sie Befunde und Medikamentenliste mit; die Einordnung "
         "erfolgt in der Sprechstunde."),
    ]
    faq_html = "".join(details(q, "<p>%s</p>" % a, cls="sub") for q, a in faqs)
    shield = ('<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true">'
              '<path d="M20 4 34 9v10c0 9-6 15-14 17C12 34 6 28 6 19V9z"/><path d="M11 20h18M20 14l4 6-4 6"/></svg>')
    body = """%s
<section class="phero fm-hero">
  %s
  <div class="wrap phero-in">
    <div class="phero-t">
      <svg class="fm-cloud-side" data-cloud="1" viewBox="-2 -6 198 52" aria-hidden="true" focusable="false"><path class="cloud" d="M0 44 a22 22 0 0 1 34 -20 a30 30 0 0 1 56 -8 a20 20 0 0 1 34 14 h70"/></svg>
      <h1 class="h1" data-split>Flugmedizin in Baden-Baden</h1>
      <p class="lede">Fliegerärztliche Untersuchungen und Beratung für die Tauglichkeitsklassen:</p>
      <ul class="classes" aria-label="Tauglichkeitsklassen">%s</ul>
      <div class="trust">%s<p><strong>Anerkennung beim Luftfahrt-Bundesamt</strong><br>Flugmedizinische Sachverständige (AME), %s</p></div>
      <p class="phero-cta">%s</p>
    </div>
    %s
  </div>
</section>
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div>
      <div class="sec-head"><h2 class="h2">Untersuchungen</h2>
        <p>Art und Umfang richten sich nach Klasse und Anlass.</p></div>
      <ul class="rows wide">%s</ul>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">Ablauf eines Termins</h2><p>In drei Etappen vom Antrag zum Befund.</p></div>
    <div class="route-wrap" data-route>
      <svg class="route" aria-hidden="true" style="visibility:hidden"><path class="rline"/><g class="plane"><path d="%s" transform="scale(1.8)"/></g></svg>
      <ol class="steps">%s</ol>
    </div>
  </div>
</section>
%s
<section class="sec sec-surface">
  <div class="wrap">
    <div class="split top">
      <div class="frame">
        <h2 class="h3">Mitzubringen</h2>
        <ul class="bul">%s</ul>
      </div>
      <div>
        <h2 class="h3 dl-h">Formulare zum Herunterladen</h2>
        <div class="passes">%s</div>
      </div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">Häufige Fragen</h2></div>
    <div class="accs faq-fm">%s</div>
  </div>
</section>
%s""" % (
        confirm(slug, "Flugmedizin: AME-Anerkennung beim LBA (Nummer, Umfang), untersuchte Klassen (1, 2, LAPL, Kabinenpersonal), "
                      "Stand der drei Formulare, Angebot Reisemedizin und offizielle Gelbfieberimpfstelle"),
        _sky(), klassen, shield, "Anerkennungsnummer und Umfang", termin_btn(), _arc(),
        img("cockpit", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), u,
        PLANE, st,
        band("flug"),
        "".join("<li>%s</li>" % x for x in unterlagen), passes,
        faq_html,
        abbinder("Termin für die flugmedizinische Sprechstunde.",
                 "Vereinbaren Sie den Termin rechtzeitig vor Ablauf Ihres Medicals. Bei Fragen zum passenden Termin hilft die Praxis telefonisch weiter."))
    html = page(slug, "Fliegerarzt Baden-Baden | Dr. med. Hildegard Muhle",
                "Flugmedizin in Baden-Baden: fliegerärztliche Untersuchung, Medical verlängern oder erneuern, Ablauf, "
                "mitzubringende Unterlagen und Formulare zum Herunterladen.",
                body, crumbs=[HOME, (slug, "Flugmedizin")], faqs=faqs,
                og_img="assets/img/%s.jpg" % ("flug" if V.has_img("flug") else "stadt"))
    return (slug, html, {"prio": "0.8"})


def pages():
    return [ueber_mich(), team(), kontakt(), flugmedizin()]
