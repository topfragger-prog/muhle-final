/**
 * Impressum und Datenschutz. Übernommen aus praxis-final/_build/content_recht.py.
 * RECHTLICH ZU PRÜFEN vor dem Livegang. Mit [NEU] kommentierte Absätze mussten an die neue Website
 * angepasst werden (Formular, Doctolib, Schriften, Software, keine Karte, kein Sitzungsspeicher).
 */
export type Block = { h?: string; h3?: string; id?: string; p?: string[]; ul?: string[] };

const ANSCHRIFT = 'Privatpraxis Dr. med. Hildegard Muhle, Ludwig-Wilhelm-Platz 7, 76530 Baden-Baden';

export const IMPRESSUM: Block[] = [
  { h: 'Angaben gemäß § 5 DDG', p: [ANSCHRIFT] },
  { h: 'Kontakt', p: ['Telefon 07221 - 3 579 543', 'Fax 07221 - 3 579 544', 'E-Mail praxis@drmuhle.com'] },
  {
    h: 'Berufsbezeichnung und berufsrechtliche Angaben',
    p: [
      'Gesetzliche Berufsbezeichnung: Ärztin, verliehen in der Bundesrepublik Deutschland (Approbationsland: Deutschland)',
      'Facharztbezeichnung: Fachärztin für Allgemeinmedizin',
      'Zuständige Kammer: Bezirksärztekammer Karlsruhe, 【Anschrift der Kammer】',
      'Landesärztekammer: Landesärztekammer Baden-Württemberg',
      'Zuständige Aufsichtsbehörde: 【Behörde und Anschrift】',
      'Berufsrechtliche Regelungen: Berufsordnung der Landesärztekammer Baden-Württemberg und Heilberufe-Kammergesetz Baden-Württemberg, einsehbar bei der Landesärztekammer Baden-Württemberg (www.aerztekammer-bw.de).',
    ],
  },
  { h: 'Berufshaftpflichtversicherung', p: ['Versicherer: 【Name und Anschrift des Versicherers】', 'Räumlicher Geltungsbereich: 【z. B. Deutschland】'] },
  { h: 'Umsatzsteuer', p: ['Ärztliche Heilbehandlungen sind in der Regel nach § 4 Nr. 14 UStG von der Umsatzsteuer befreit. Umsatzsteuer-Identifikationsnummer: 【falls vorhanden】'] },
  { h: 'Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV', p: ['Dr. med. Hildegard Muhle, Anschrift wie oben'] },
  { h: 'Hinweis zur Bezeichnung „Funktionelle Medizin“', p: ['„Funktionelle Medizin“ ist keine geschützte Bezeichnung und keine Facharzt- oder Zusatzbezeichnung nach der Weiterbildungsordnung. Sie beschreibt auf dieser Website eine Arbeitsweise der Praxis, keine zusätzliche Qualifikation. Dasselbe gilt für „Longevity“.'] },
  // [NEU] Bildwelt und Software dieser Fassung
  { h: 'Bildnachweise', p: ['Videos und Standbilder: Pexels (pexels.com). Matthias Groeneveld, Kampus Production, Yan Krukau, Ivan S, Videogrammer.com, Jomin Thach. Bearbeitet. Die Aufnahmen zeigen weder die Praxis noch Patientinnen oder Patienten der Praxis.'] },
  { h: 'Schriften und Software', p: ['Die Schrift Inter steht unter der SIL Open Font License und wird von dieser Website selbst ausgeliefert. Next.js, React und Framer Motion stehen unter der MIT-Lizenz.'] },
  { h: 'Verbraucherstreitbeilegung', p: ['Die Praxis ist nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.'] },
  {
    h: 'Haftungsausschluss', id: 'haftung',
    p: [
      'Die Inhalte dieser Website dienen der allgemeinen Information über die Praxis und ihre Arbeitsweise. Sie ersetzen keine persönliche ärztliche Untersuchung, Diagnose oder Behandlung und sind keine Empfehlung, Arzneimittel einzunehmen, abzusetzen oder zu verändern.',
      'Leitliniengerechte Diagnostik und Behandlung werden durch die beschriebenen ergänzenden Verfahren weder ersetzt noch verzögert. Für einzelne Verfahren ist die wissenschaftliche Evidenz begrenzt.',
      'Im Notfall rufen Sie 112. Den ärztlichen Bereitschaftsdienst erreichen Sie unter 116117.',
    ],
  },
  { h3: 'Praxis-Assistent', p: ['Der KI-gestützte Praxis-Assistent beantwortet ausschließlich organisatorische Fragen und nimmt Terminwünsche auf. Er gibt keine medizinischen Auskünfte. Seine Antworten können fehlerhaft sein; verbindlich sind die Angaben der Praxis. Ein Terminwunsch ist erst nach Bestätigung durch die Praxis ein Termin.'] },
  { h3: 'Haftung für Inhalte', p: ['Die Inhalte wurden mit Sorgfalt erstellt. Für Richtigkeit, Vollständigkeit und Aktualität kann keine Gewähr übernommen werden. Nach §§ 7 bis 10 DDG ist die Praxis für eigene Inhalte nach den allgemeinen Gesetzen verantwortlich, aber nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen.'] },
  { h3: 'Haftung für Links', p: ['Diese Website enthält Links zu externen Websites, auf deren Inhalte die Praxis keinen Einfluss hat. Für diese Inhalte ist der jeweilige Anbieter verantwortlich. Bei Bekanntwerden von Rechtsverletzungen werden entsprechende Links entfernt.'] },
  { h3: 'Urheberrecht', p: ['Texte, Bilder, Logo und Gestaltung dieser Website unterliegen dem Urheberrecht. Eine Verwendung außerhalb der Grenzen des Urheberrechts bedarf der Zustimmung. Die Formulare im Bereich Flugmedizin stammen von 【Herausgeber der Formulare, z. B. Luftfahrt-Bundesamt】.'] },
];

export const DATENSCHUTZ: Block[] = [
  { h: 'Verantwortliche Stelle', p: [ANSCHRIFT, 'Telefon 07221 - 3 579 543, E-Mail praxis@drmuhle.com', 'Datenschutzbeauftragte Person: 【falls benannt: Name und Kontakt】'] },
  {
    h: 'Das Wichtigste vorab',
    ul: [
      'Diese Website setzt keine Cookies und nutzt kein Tracking und keine Analyse-Werkzeuge.',
      'Schriften, Skripte, Bilder und Videos werden ausschließlich von dieser Website geladen.',
      // [NEU]
      'Daten werden nur übertragen, wenn Sie es auslösen: beim Absenden des Kontaktformulars, beim Nutzen des Praxis-Assistenten oder wenn Sie einem Link zu einem anderen Anbieter folgen.',
    ],
  },
  {
    h: 'Hosting und Server-Logfiles',
    p: [
      'Die Website wird bei 【Name und Anschrift des Hosters, geplant: Vercel】 gehostet. Beim Aufruf verarbeitet der Server technisch notwendige Daten: IP-Adresse, Datum und Uhrzeit, aufgerufene Adresse, übertragene Datenmenge, Referrer und Browserkennung. Zweck ist die sichere Auslieferung der Website; Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Die Logfiles werden nach 【Anzahl Tage】 gelöscht.',
      'Mit dem Hoster besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO: 【abgeschlossen am …】. Grundlage einer möglichen Übermittlung in die USA: 【prüfen】',
    ],
  },
  { h: 'Kontaktaufnahme per Telefon und E-Mail', p: ['Wenn Sie die Praxis kontaktieren, werden Ihre Angaben zur Bearbeitung der Anfrage und zur Terminvereinbarung verarbeitet (Art. 6 Abs. 1 lit. b DSGVO, bei Gesundheitsdaten Art. 9 Abs. 2 lit. h DSGVO). Bitte senden Sie keine ausführlichen Gesundheitsangaben per unverschlüsselter E-Mail.'] },
  // [NEU]
  {
    h: 'Kontaktformular', id: 'formular',
    p: [
      'Über das Formular übermitteln Sie Name, E-Mail-Adresse oder Telefonnummer und ein kurzes Anliegen. Die Angaben werden verschlüsselt an den Server der Website übertragen, per E-Mail an die Praxis weitergeleitet (【E-Mail-Anbieter】) und auf dem Server der Website nicht gespeichert. Rechtsgrundlage ist Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), die Sie jederzeit mit Wirkung für die Zukunft widerrufen können. Bitte geben Sie keine Gesundheitsdaten ein.',
      'Zum Schutz vor Missbrauch wird Ihre IP-Adresse höchstens zehn Minuten im Arbeitsspeicher des Servers vorgehalten (Art. 6 Abs. 1 lit. f DSGVO). Löschfrist der E-Mails: 【Löschfrist】.',
    ],
  },
  { h: 'Praxis-Assistent (KI-Chat)', id: 'chat', p: ['Der Praxis-Assistent beantwortet Fragen zur Praxis und nimmt Terminwünsche auf. Er gibt keine medizinischen Ratschläge und bucht keine Termine selbst. Er wird erst geladen, wenn Sie ihn öffnen; Nachrichten werden erst übertragen, nachdem Sie dem Hinweis im Fenster aktiv zugestimmt haben.'] },
  { h3: 'Welche Daten verarbeitet werden', p: ['Ihre eingegebenen Nachrichten und der bisherige Gesprächsverlauf, die Sprache der Seite, technisch notwendige Verbindungsdaten (IP-Adresse, Zeitpunkt) sowie, wenn Sie einen Terminwunsch äußern, Name, Telefonnummer oder E-Mail-Adresse, ein Stichwort zum Anliegen und der Wunschzeitraum.'] },
  { h3: 'Wie die Daten fließen', p: ['Ihr Browser sendet die Nachrichten an den Server der Praxis (【Hoster des Praxis-Servers】). Dieser leitet sie zur Beantwortung an den KI-Anbieter Anthropic weiter (【Vertragspartner und Anschrift】), der als Auftragsverarbeiter tätig wird. Vollständige Terminwünsche werden per E-Mail an die Praxis übermittelt (【E-Mail-Anbieter】). Der Gesprächsverlauf wird in Ihrem Browser nur im Arbeitsspeicher gehalten und beim Schließen der Seite verworfen.'] },
  { h3: 'Zweck und Rechtsgrundlage', p: ['Beantwortung Ihrer Fragen und Weiterleitung von Terminwünschen. Rechtsgrundlage ist Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), für Terminwünsche zusätzlich Art. 6 Abs. 1 lit. b DSGVO. Bitte geben Sie im Chat keine Gesundheitsdetails ein. Sie können die Einwilligung jederzeit mit Wirkung für die Zukunft widerrufen, indem Sie den Assistenten nicht weiter nutzen und die Praxis informieren.'] },
  { h3: 'Übermittlung in Drittländer', p: ['Eine Verarbeitung in den USA ist möglich. Grundlage: 【z. B. Angemessenheitsbeschluss / Standardvertragsklauseln, prüfen】'] },
  { h3: 'Speicherdauer', p: ['Server der Praxis: 【Löschfrist】. KI-Anbieter: 【Aufbewahrung laut Vertrag】. Terminwünsche per E-Mail: 【Löschfrist】.'] },
  { h3: 'Auftragsverarbeitung', p: ['Vertrag zur Auftragsverarbeitung mit Anthropic: 【abgeschlossen am …】'] },
  // [NEU]
  { h: 'Terminbuchung über Doctolib', id: 'termin', p: ['Die Schaltflächen zur Terminbuchung verweisen auf Doctolib (【Vertragspartner und Anschrift】). Erst mit Ihrem Klick wird Doctolib in einem neuen Tab geöffnet und eine Verbindung aufgebaut. Dort gelten die Datenschutzhinweise von Doctolib. Vertrag zur Auftragsverarbeitung: 【prüfen】'] },
  { h: 'Externe Links', p: ['Diese Website verlinkt auf andere Anbieter, zum Beispiel auf Google Maps für die Anfahrt. Erst wenn Sie einem Link folgen, verlassen Sie diese Website; dort gelten die Datenschutzhinweise des jeweiligen Anbieters.'] },
  { h: 'Ärztliche Schweigepflicht', p: ['Alle Angaben, die Sie der Praxis anvertrauen, unterliegen zusätzlich der ärztlichen Schweigepflicht (§ 203 StGB).'] },
  {
    h: 'Ihre Rechte',
    p: [
      'Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch (Art. 21) sowie das Recht, erteilte Einwilligungen zu widerrufen (Art. 7 Abs. 3). Gesetzliche Aufbewahrungspflichten für Behandlungsunterlagen bleiben unberührt.',
      'Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren, etwa beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit Baden-Württemberg (【Anschrift】).',
    ],
  },
  { h: 'Stand', p: ['【MM/JJJJ】'] },
];
