# -*- coding: utf-8 -*-
"""Rechtsseiten (Vorlagen – vor dem Livegang juristisch prüfen) und 404."""
import config as C
import vorlage as V
from vorlage import page, begin_page, tel_link, mail_link, todo, confirm

P = C.PRAXIS
HOME = ("index.html", "Startseite")

VORLAGE = ('<p class="legal-note">Diese Seite ist eine Vorlage. Sie wird vor dem Livegang juristisch geprüft '
           'und an die tatsächlichen Verhältnisse der Praxis angepasst.</p>')


def _legal(slug, h1, lede, inner):
    return """<section class="phero legal-hero">
  <div class="wrap">
    <h1 class="h1">%s</h1>
    <p class="lede">%s</p>
    %s
  </div>
</section>
<section class="sec">
  <div class="wrap"><div class="legal">%s</div></div>
</section>""" % (h1, lede, VORLAGE, inner)


def _anschrift():
    return "%s<br>%s<br>%s %s" % (P["praxis"], P["strasse"], P["plz"], P["ort"])


# ---------------------------------------------------------------------------
def impressum():
    slug = "impressum.html"
    begin_page(slug)
    inner = """%s
<h2>Angaben gemäß § 5 DDG</h2>
<p>%s</p>

<h2>Kontakt</h2>
<p>Telefon %s<br>Fax %s<br>E-Mail %s</p>

<h2>Berufsbezeichnung und berufsrechtliche Angaben</h2>
<p><strong>Gesetzliche Berufsbezeichnung:</strong> Ärztin, verliehen in der Bundesrepublik Deutschland (Approbationsland: Deutschland)<br>
<strong>Facharztbezeichnung:</strong> Fachärztin für Allgemeinmedizin</p>
<p><strong>Zuständige Kammer:</strong> Bezirksärztekammer Karlsruhe, %s<br>
<strong>Landesärztekammer:</strong> Landesärztekammer Baden-Württemberg</p>
<p><strong>Zuständige Aufsichtsbehörde:</strong> %s</p>
<p><strong>Berufsrechtliche Regelungen:</strong> Berufsordnung der Landesärztekammer Baden-Württemberg und Heilberufe-Kammergesetz Baden-Württemberg, einsehbar bei der <a href="https://www.aerztekammer-bw.de" rel="noopener" target="_blank">Landesärztekammer Baden-Württemberg<span class="sr-only"> (externe Seite, neues Fenster)</span></a>.</p>

<h2>Berufshaftpflichtversicherung</h2>
<p><strong>Versicherer:</strong> %s<br><strong>Räumlicher Geltungsbereich:</strong> %s</p>

<h2>Umsatzsteuer</h2>
<p>Ärztliche Heilbehandlungen sind in der Regel nach § 4 Nr. 14 UStG von der Umsatzsteuer befreit. Umsatzsteuer-Identifikationsnummer: %s</p>

<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>%s, Anschrift wie oben</p>

<h2>Hinweis zur Bezeichnung „Funktionelle Medizin“</h2>
<p>„Funktionelle Medizin“ ist keine geschützte Bezeichnung und keine Facharzt- oder Zusatzbezeichnung nach der Weiterbildungsordnung. Sie beschreibt auf dieser Website eine Arbeitsweise der Praxis, keine zusätzliche Qualifikation. Dasselbe gilt für „Longevity“.</p>

<h2>Bildnachweise</h2>
<p>%s</p>

<h2>Schriften und Software</h2>
<p>Die Schriften Bodoni Moda und Jost stehen unter der SIL Open Font License und werden von dieser Website selbst ausgeliefert. Animationen nutzen GSAP (GreenSock) unter der GSAP-Standardlizenz, ebenfalls lokal ausgeliefert.</p>

<h2>Verbraucherstreitbeilegung</h2>
<p>Die Praxis ist nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>""" % (
        confirm(slug, "Impressum: Approbationsland, offizielle Kammerbezeichnung (ggf. Bezirksärztekammer Nordbaden, Sitz Karlsruhe) "
                      "und Anschrift, Aufsichtsbehörde, Berufshaftpflicht, USt-IdNr., Bildnachweise, Erklärung zur Verbraucherstreitbeilegung"),
        _anschrift(), tel_link(), P["fax"], mail_link(),
        todo("Anschrift der Kammer"), todo("Behörde und Anschrift"),
        todo("Name und Anschrift des Versicherers"), todo("Geltungsbereich, z. B. Deutschland"),
        todo("falls vorhanden"), P["name"],
        todo("Fotografinnen und Fotografen, Bildagenturen, Video Baden-Baden"))
    html = page(slug, "Impressum | Privatpraxis Dr. Hildegard Muhle",
                "Impressum der Privatpraxis Dr. med. Hildegard Muhle, Ludwig-Wilhelm-Platz 7, Baden-Baden: Angaben nach "
                "§ 5 DDG, Kammer, Berufsordnung und Berufshaftpflicht.",
                _legal(slug, "Impressum", "Anbieterkennzeichnung und berufsrechtliche Angaben.", inner),
                crumbs=[HOME, (slug, "Impressum")])
    return (slug, html, {"prio": "0.3", "freq": "yearly"})


# ---------------------------------------------------------------------------
def datenschutz():
    slug = "datenschutz.html"
    begin_page(slug)
    inner = """%s
<h2>Verantwortliche Stelle</h2>
<p>%s<br>Telefon %s · E-Mail %s</p>
<p>Datenschutzbeauftragte Person: %s</p>

<h2>Das Wichtigste vorab</h2>
<ul>
  <li>Diese Website setzt keine Cookies und nutzt kein Tracking und keine Analyse-Werkzeuge.</li>
  <li>Schriften, Skripte, Bilder und Videos werden ausschließlich von dieser Website geladen.</li>
  <li>Verbindungen zu Dritten entstehen nur, wenn Sie es auslösen: beim Laden der Google-Karte und beim Nutzen des Praxis-Assistenten.</li>
</ul>

<h2>Hosting und Server-Logfiles</h2>
<p>Die Website wird bei %s gehostet. Beim Aufruf verarbeitet der Server technisch notwendige Daten: IP-Adresse, Datum und Uhrzeit, aufgerufene Adresse, übertragene Datenmenge, Referrer und Browserkennung. Zweck ist die sichere Auslieferung der Website; Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Die Logfiles werden nach %s gelöscht.</p>
<p>Mit dem Hoster besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO: %s</p>

<h2>Speicherung im Browser (Sitzungsspeicher)</h2>
<p>Die Website legt im Sitzungsspeicher Ihres Browsers (sessionStorage) zwei Einträge ab: <code>hm-intro</code> merkt sich, dass das Logo-Intro bereits gezeigt wurde, damit es nur einmal pro Sitzung erscheint; <code>hm-hero-modus</code> merkt sich, welchen Bereich der Startseite Sie gewählt haben. Es werden keine personenbezogenen Daten gespeichert und nichts an den Server übertragen. Beide Einträge werden gelöscht, wenn Sie den Browser-Tab schließen. Rechtsgrundlage ist § 25 Abs. 2 Nr. 2 TDDDG.</p>

<h2>Kontaktaufnahme per Telefon und E-Mail</h2>
<p>Wenn Sie die Praxis kontaktieren, werden Ihre Angaben zur Bearbeitung der Anfrage und zur Terminvereinbarung verarbeitet (Art. 6 Abs. 1 lit. b DSGVO, bei Gesundheitsdaten Art. 9 Abs. 2 lit. h DSGVO). Bitte senden Sie keine ausführlichen Gesundheitsangaben per unverschlüsselter E-Mail.</p>

<h2 id="chat">Praxis-Assistent (KI-Chat)</h2>
<p>Der Praxis-Assistent beantwortet Fragen zur Praxis und nimmt Terminwünsche auf. Er gibt keine medizinischen Ratschläge und bucht keine Termine selbst. Er wird erst geladen, wenn Sie ihn öffnen; Nachrichten werden erst übertragen, nachdem Sie dem Hinweis im Fenster aktiv zugestimmt haben.</p>
<h3>Welche Daten verarbeitet werden</h3>
<p>Ihre eingegebenen Nachrichten und der bisherige Gesprächsverlauf, technisch notwendige Verbindungsdaten (IP-Adresse, Zeitpunkt) sowie – wenn Sie einen Terminwunsch äußern – Name, Telefonnummer oder E-Mail-Adresse, ein Stichwort zum Anliegen und der Wunschzeitraum.</p>
<h3>Wie die Daten fließen</h3>
<p>Ihr Browser sendet die Nachrichten an den Server der Praxis (%s). Dieser leitet sie zur Beantwortung an den KI-Anbieter Anthropic weiter (%s), der als Auftragsverarbeiter tätig wird. Vollständige Terminwünsche werden per E-Mail an die Praxis übermittelt (%s). Der Gesprächsverlauf wird in Ihrem Browser nur im Arbeitsspeicher gehalten und beim Schließen der Seite verworfen.</p>
<h3>Zweck und Rechtsgrundlage</h3>
<p>Beantwortung Ihrer Fragen und Weiterleitung von Terminwünschen. Rechtsgrundlage ist Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), für Terminwünsche zusätzlich Art. 6 Abs. 1 lit. b DSGVO. Bitte geben Sie im Chat keine Gesundheitsdetails ein. Sie können die Einwilligung jederzeit mit Wirkung für die Zukunft widerrufen, indem Sie den Assistenten nicht weiter nutzen und die Praxis informieren.</p>
<h3>Übermittlung in Drittländer</h3>
<p>Eine Verarbeitung in den USA ist möglich. Grundlage: %s</p>
<h3>Speicherdauer</h3>
<p>Server der Praxis: %s. KI-Anbieter: %s. Terminwünsche per E-Mail: %s.</p>
<h3>Auftragsverarbeitung</h3>
<p>Vertrag zur Auftragsverarbeitung mit Anthropic: %s</p>

<h2 id="maps">Google Maps (Zwei-Klick-Lösung)</h2>
<p>Auf der Kontaktseite können Sie eine Karte von Google Maps laden. Erst nach Ihrem Klick auf „Karte laden“ wird eine Verbindung zu Google aufgebaut (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland). Dabei werden unter anderem Ihre IP-Adresse und die aufgerufene Seite übertragen; eine Übermittlung in die USA ist möglich. Rechtsgrundlage ist Ihre Einwilligung durch den Klick (Art. 6 Abs. 1 lit. a DSGVO, § 25 Abs. 1 TDDDG). Ohne Klick findet keine Verbindung statt.</p>

<h2 id="termin">Terminbuchung</h2>
<p>Termine werden derzeit telefonisch, per E-Mail oder über den Praxis-Assistenten vereinbart. Online-Terminbuchung über einen externen Anbieter: %s</p>

<h2>Externe Links</h2>
<p>Die Website verlinkt auf Quellen wie Fachgesellschaften und Leitlinien. Erst wenn Sie einem Link folgen, verlassen Sie diese Website; dort gelten die Datenschutzhinweise des jeweiligen Anbieters.</p>

<h2>Ärztliche Schweigepflicht</h2>
<p>Alle Angaben, die Sie der Praxis anvertrauen, unterliegen zusätzlich der ärztlichen Schweigepflicht (§ 203 StGB).</p>

<h2>Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch (Art. 21) sowie das Recht, erteilte Einwilligungen zu widerrufen (Art. 7 Abs. 3). Gesetzliche Aufbewahrungspflichten für Behandlungsunterlagen bleiben unberührt.</p>
<p>Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren, etwa beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit Baden-Württemberg (%s).</p>

<h2>Stand</h2>
<p>%s</p>""" % (
        confirm(slug, "Datenschutz: Hoster und AVV, Logfile-Löschfrist, Datenschutzbeauftragte Person, Backend-Hosting, "
                      "Anthropic-Vertragspartner und AVV, Drittlandgrundlage, Löschfristen Chat, SMTP-Anbieter, "
                      "Terminbuchung, Anschrift der Aufsichtsbehörde, Stand"),
        _anschrift(), tel_link(), mail_link(), todo("falls benannt: Name und Kontakt"),
        todo("Name und Anschrift des Hosters"), todo("Anzahl Tage"), todo("abgeschlossen am …"),
        todo("Hoster des Praxis-Servers"), todo("Vertragspartner und Anschrift"), todo("E-Mail-Anbieter"),
        todo("z. B. Angemessenheitsbeschluss / Standardvertragsklauseln – prüfen"),
        todo("Löschfrist"), todo("Aufbewahrung laut Vertrag"), todo("Löschfrist"),
        todo("abgeschlossen am …"),
        todo("Anbieter, falls eingeführt"),
        todo("Anschrift"), todo("MM/JJJJ"))
    html = page(slug, "Datenschutz | Privatpraxis Dr. Hildegard Muhle",
                "Datenschutzerklärung der Privatpraxis Dr. Muhle, Baden-Baden: keine Cookies, keine externen Ressourcen, "
                "Praxis-Assistent, Google Maps per Zwei-Klick, Ihre Rechte.",
                _legal(slug, "Datenschutz", "Welche Daten die Website verarbeitet, und wann nicht.", inner),
                crumbs=[HOME, (slug, "Datenschutz")])
    return (slug, html, {"prio": "0.3", "freq": "yearly"})


# ---------------------------------------------------------------------------
def haftung():
    slug = "haftungsausschluss.html"
    begin_page(slug)
    inner = """<h2>Medizinischer Hinweis</h2>
<p>Die Inhalte dieser Website dienen der allgemeinen Information über die Praxis und ihre Arbeitsweise. Sie ersetzen keine persönliche ärztliche Untersuchung, Diagnose oder Behandlung und sind keine Empfehlung, Arzneimittel einzunehmen, abzusetzen oder zu verändern.</p>
<p>Leitliniengerechte Diagnostik und Behandlung werden durch die beschriebenen ergänzenden Verfahren weder ersetzt noch verzögert. Für einzelne Verfahren ist die wissenschaftliche Evidenz begrenzt; darauf weisen die jeweiligen Seiten hin.</p>
<p>Im Notfall rufen Sie 112. Den ärztlichen Bereitschaftsdienst erreichen Sie unter 116117.</p>

<h2>Praxis-Assistent</h2>
<p>Der KI-gestützte Praxis-Assistent beantwortet ausschließlich organisatorische Fragen und nimmt Terminwünsche auf. Er gibt keine medizinischen Auskünfte. Seine Antworten können fehlerhaft sein; verbindlich sind die Angaben der Praxis. Ein Terminwunsch ist erst nach Bestätigung durch die Praxis ein Termin.</p>

<h2>Haftung für Inhalte</h2>
<p>Die Inhalte wurden mit Sorgfalt erstellt. Für Richtigkeit, Vollständigkeit und Aktualität kann keine Gewähr übernommen werden. Nach §§ 7 bis 10 DDG ist die Praxis für eigene Inhalte nach den allgemeinen Gesetzen verantwortlich, aber nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen.</p>

<h2>Haftung für Links</h2>
<p>Diese Website enthält Links zu externen Websites, auf deren Inhalte die Praxis keinen Einfluss hat. Für diese Inhalte ist der jeweilige Anbieter verantwortlich. Bei Bekanntwerden von Rechtsverletzungen werden entsprechende Links entfernt.</p>

<h2>Urheberrecht</h2>
<p>Texte, Bilder, Logo und Gestaltung dieser Website unterliegen dem Urheberrecht. Eine Verwendung außerhalb der Grenzen des Urheberrechts bedarf der Zustimmung. Die Formulare im Bereich Flugmedizin stammen von %s.</p>"""
    inner = inner % todo("Herausgeber der Formulare, z. B. Luftfahrt-Bundesamt")
    html = page(slug, "Haftungsausschluss | Privatpraxis Dr. Muhle",
                "Haftungsausschluss der Privatpraxis Dr. Muhle, Baden-Baden: medizinischer Hinweis, Praxis-Assistent, "
                "Haftung für Inhalte und Links sowie Urheberrecht.",
                _legal(slug, "Haftungsausschluss", "Medizinischer Hinweis und Haftung.", inner),
                crumbs=[HOME, (slug, "Haftungsausschluss")])
    return (slug, html, {"prio": "0.3", "freq": "yearly"})


# ---------------------------------------------------------------------------
def nf():
    begin_page("404.html")
    body = """<section class="sec nf">
  <div class="wrap split">
    <div class="phero-t">
      <h1 class="h1">Diese Seite gibt es nicht.</h1>
      <p class="lede">Vielleicht wurde sie verschoben. Von hier aus geht es weiter.</p>
      <ul class="rows nf-links">
        <li><a class="more" href="index.html">Zur Startseite</a></li>
        <li><a class="more" href="leistungen.html">Leistungen</a></li>
        <li><a class="more" href="kontakt.html">Kontakt und Anfahrt</a></li>
      </ul>
      <p>Oder rufen Sie an: %s</p>
    </div>
    %s
  </div>
</section>""" % (tel_link(), V.img("stadt2", ratio="r-43", reveal=False))
    html = page("404.html", "Seite nicht gefunden | Privatpraxis Dr. Muhle",
                "Diese Adresse gibt es auf der Website der Privatpraxis Dr. Hildegard Muhle in Baden-Baden nicht. "
                "Hier geht es zur Startseite und zum Kontakt.",
                body, noindex=True, base="/")
    return ("404.html", html, {"noindex": True})


def pages():
    return [impressum(), datenschutz(), haftung(), nf()]
