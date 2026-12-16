# -*- coding: utf-8 -*-
"""Deutsch – Referenz für alle Sprachdateien.

Jede andere Sprache (en.py, fr.py, uk.py, ru.py, zh.py) muss genau dieselben Schlüssel,
gleich lange Listen und dieselben Platzhalter ({name}, %s) enthalten; der Build prüft das.
Schlüssel mit DE_ONLY_ (Rechtstexte) gibt es nur hier: Sie bleiben bis zur juristischen
Prüfung in allen Sprachfassungen deutsch.
Änderungen an medizinischen Texten ziehen Änderungen in allen Sprachen nach sich
(siehe PRUEFLISTE.md)."""

T = {

    # ----------------------------------------------------------------------
    # Allgemein, Kopf, Menü, Fuß
    # ----------------------------------------------------------------------
    'maps_hl': 'de',
    'crumb.home': 'Startseite',
    'skip': 'Zum Inhalt springen',
    'brand.aria': 'Dr. Hildegard Muhle, zur Startseite',
    'nav.aria': 'Hauptnavigation',
    'menu.label': 'Menü',
    'menu.aria': 'Menü',
    'menu.schwerpunkte': 'Schwerpunkte',
    'lang.nav': 'Sprache',
    'lang.aria': 'Sprache wählen, aktuell: {name}',
    'btn.termin': 'Termin vereinbaren',
    'btn.termin_kurz': 'Termin<span class="lg"> vereinbaren</span>',
    'telefon': 'Telefon',
    'fax': 'Fax',
    'email': 'E-Mail',
    'sprechzeiten': 'Sprechzeiten',
    'anschrift': 'Anschrift',
    'faq_h': 'Häufige Fragen',
    'extern_link': ' (externer Link, neues Fenster)',
    'extern_seite': ' (externe Seite, neues Fenster)',
    'praxis.sprechzeiten': 'Mo–Fr 09:00–17:00 Uhr',
    'praxis.sprechzeiten_lang': 'Montag bis Freitag, 09:00 bis 17:00 Uhr',
    'praxis.termine': 'Termine nach Vereinbarung',
    'praxis.abrechnung': 'Reine Privatpraxis nach GOÄ: Privatversicherte, Beihilfeberechtigte und Selbstzahler.',
    'NAV': {'funktionelle-medizin.html': 'Funktionelle Medizin',
     'longevity.html': 'Longevity',
     'leistungen.html': 'Leistungen',
     'ueber-mich.html': 'Über mich',
     'team.html': 'Team',
     'flugmedizin.html': 'Flugmedizin',
     'kontakt.html': 'Kontakt'},
    'SCHWERPUNKTE': {'ernaehrungsmedizin.html': 'Ernährungs- & Mayr-Medizin',
     'hormonmedizin.html': 'Hormon- & Stoffwechselmedizin',
     'schmerzmedizin.html': 'Schmerzmedizin',
     'osteopathie.html': 'Osteopathie & manuelle Medizin',
     'akupunktur-tcm.html': 'Akupunktur & TCM',
     'integrative-onkologie.html': 'Begleitende integrative Onkologie'},
    'foot.claim': 'Privatpraxis für Funktionelle Medizin und Longevity in Baden-Baden.',
    'foot.h_praxis': 'Praxis',
    'foot.h_medizin': 'Medizin',
    'foot.h_aerztin': 'Praxis und Ärztin',
    'foot.h_recht': 'Rechtliches',
    'foot.alle_leistungen': 'Alle Leistungen',
    'foot.kontakt_anfahrt': 'Kontakt und Anfahrt',
    'foot.chat_btn': 'Praxis-Assistent öffnen',
    'foot.notfall': 'Im Notfall: 112 · Ärztlicher Bereitschaftsdienst: 116117',
    'chat.launch': 'Praxis-Assistent',
    'ld.payment': 'Privatliquidation nach GOÄ',
    'abb.h2': 'Ein Termin beginnt mit einem Gespräch.',
    'abb.text': ('Die Praxis vereinbart Termine telefonisch, per E-Mail oder über den Praxis-Assistenten. Für das Erstgespräch '
     'wird ausreichend Zeit eingeplant.'),
    'med.h': 'Medizinischer Hinweis',
    'med.notfall': 'Im Notfall rufen Sie 112. Den ärztlichen Bereitschaftsdienst erreichen Sie unter 116117.',

    # ----------------------------------------------------------------------
    # Skripte (main.js, chat.js) – landen in assets/js/lang/<sprache>.js
    # ----------------------------------------------------------------------
    'js.menu_open': 'Menü',
    'js.menu_close': 'Schließen',
    'js.video_pause': 'Video anhalten',
    'js.video_play': 'Video abspielen',
    'js.map_title': 'Karte: {ort}',
    'js.chat_title': 'Praxis-Assistent',
    'js.chat_sub': 'Fragen zur Praxis und Terminwünsche',
    'js.chat_close': 'Assistent schließen',
    'js.chat_consent_h': 'Bevor es losgeht',
    'js.chat_consent': ['Ihre Nachrichten werden zur Beantwortung an den KI-Anbieter Anthropic übermittelt.',
     'Bitte geben Sie <strong>keine Gesundheitsdetails</strong> ein. Ein Stichwort zum Anliegen genügt.',
     'Der Assistent gibt keine medizinischen Ratschläge und bucht keine Termine selbst; die Praxis bestätigt jeden '
     'Termin.',
     'Im Notfall rufen Sie 112.'],
    'js.chat_more': 'Mehr dazu in der <a href="{url}">Datenschutzerklärung</a>.',
    'js.chat_ok': 'Ich habe den Hinweis gelesen und bin einverstanden.',
    'js.chat_start': 'Assistent starten',
    'js.chat_log': 'Gesprächsverlauf',
    'js.chat_label': 'Ihre Nachricht',
    'js.chat_send': 'Senden',
    'js.chat_hint': 'Enter sendet, Umschalt + Enter macht eine neue Zeile.',
    'js.chat_you': 'Sie: ',
    'js.chat_bot': 'Assistent: ',
    'js.chat_hello': ('Guten Tag. Ich beantworte Fragen zur Praxis, etwa zu Sprechzeiten, Anfahrt oder Leistungen, und nehme Ihren '
     'Terminwunsch auf. Wie kann ich helfen?'),
    'js.chat_fail': 'Das hat gerade nicht geklappt. Bitte versuchen Sie es später erneut oder rufen Sie die Praxis an: {tel}.',
    'js.chat_empty': 'Bitte geben Sie eine Nachricht ein.',
    'js.chat_offline': ('Der Assistent ist noch nicht mit dem Praxis-Server verbunden. Bitte rufen Sie die Praxis an ({tel}) oder '
     'schreiben Sie an {mail}.'),
    'js.chat_wait': 'Antwort wird geschrieben …',

    # ----------------------------------------------------------------------
    # Startseite
    # ----------------------------------------------------------------------
    'home.title': 'Privatpraxis Dr. Muhle Baden-Baden | Funktionelle Medizin',
    'home.desc': ('Privatpraxis Dr. med. Hildegard Muhle am Ludwig-Wilhelm-Platz in Baden-Baden: Funktionelle Medizin, '
     'Longevity, Naturheilverfahren und Flugmedizin nach GOÄ.'),
    'home.hero_aria': 'Einstieg',
    'home.switch_aria': 'Schwerpunkt wählen',
    'home.modi': [('Funktionelle Medizin', 'Ursache, System, Zeit.', 'Funktionelle Medizin in Baden-Baden'),
     ('Longevity', 'Kraft, Schlaf, Stoffwechsel.', 'Longevity-Medizin in Baden-Baden')],
    'home.chaps_aria': 'Bereiche der Praxis',
    'home.kapitel': [('Ansatz',
      'Funktionelle Medizin',
      'Beschwerden werden im Zusammenspiel von Ernährung, Hormonen, Stoffwechsel, Schlaf und Belastung '
      'betrachtet.'),
     ('Vorsorge', 'Longevity', 'Im Mittelpunkt stehen die Jahre, die man belastbar und selbstbestimmt verbringt.'),
     ('Behandlung', 'Leistungen', 'Sechs Schwerpunkte, von der Ernährungsmedizin bis zur begleitenden Onkologie.'),
     ('Ärztin',
      'Dr. Hildegard Muhle',
      'Studium in Aachen und München, Stationen am NIH in Washington, heute Privatpraxis in Baden-Baden.'),
     ('Fliegerärztliche Sprechstunde',
      'Flugmedizin',
      'Gesundheitliche Fragen rund ums Fliegen, persönlich und mit den passenden Unterlagen geklärt.'),
     ('Anfahrt', 'Ludwig-Wilhelm-Platz 7', 'Mitten in Baden-Baden, zwei Parkhäuser in wenigen Gehminuten.')],
    'home.mehr': 'Entdecken',
    'home.mehr_aria': '{title} entdecken',
    'home.quali_h': 'Qualifikationen',
    'home.quali': ['Fachärztin für Allgemeinmedizin',
     'Naturheilverfahren',
     'Akupunktur',
     'Chirotherapie',
     'Sportmedizin',
     'Osteopathie'],

    # ----------------------------------------------------------------------
    # Funktionelle Medizin
    # ----------------------------------------------------------------------
    'fm.title': 'Funktionelle Medizin in Baden-Baden | Dr. Muhle',
    'fm.desc': ('Funktionelle Medizin in der Privatpraxis Dr. Muhle, Baden-Baden: Ursache vor Symptom, System vor Organ, '
     'begründete Diagnostik statt pauschaler Testpakete.'),
    'fm.h1': 'Funktionelle Medizin in Baden-Baden',
    'fm.lede': ('Beschwerden werden im Zusammenspiel betrachtet: Ernährung, Verdauung, Hormone, Stoffwechsel, Entzündung, '
     'Schlaf und Belastung.'),
    'fm.prinz_h': 'Sechs Prinzipien',
    'fm.prinz_p': 'Keine Weltanschauung, sondern eine Arbeitsweise.',
    'fm.sys_h': 'Sieben Systeme',
    'fm.sys_p': 'Beschwerden werden nach Funktionen des Körpers geordnet, nicht nach Fachgebieten.',
    'fm.ablauf_h': 'Ablauf',
    'fm.ablauf_p': 'Vom Erstgespräch bis zur Verlaufskontrolle, in Ruhe und nachvollziehbar.',
    'fm.diag_h': 'Diagnostik mit Begründung',
    'fm.diag_p': 'Untersucht wird, was eine Frage beantwortet. Pauschale Testpakete erzeugen oft Befunde ohne Konsequenz.',
    'fm.grenzen_h': 'Grenzen',
    'fm.grenzen_p': 'Was funktionelle Medizin ist, zeigt sich auch daran, was sie nicht ist.',
    'fm.grenzen': [('Keine Facharztbezeichnung',
      '„Funktionelle Medizin“ ist keine geschützte Bezeichnung. Sie beschreibt hier eine Arbeitsweise, keine '
      'Zusatzqualifikation.'),
     ('Kein Ersatz',
      'Leitliniengerechte Diagnostik und Behandlung bleiben vorrangig und werden weder ersetzt noch verzögert.'),
     ('Kein Heilversprechen',
      'Die Qualität der Evidenz unterscheidet sich je nach Verfahren und wird im Gespräch offen benannt.'),
     ('Keine Selbstbehandlung', 'Verordnete Medikamente werden nicht eigenmächtig verändert oder abgesetzt.')],

    # ----------------------------------------------------------------------
    # Longevity
    # ----------------------------------------------------------------------
    'lon.title': 'Longevity-Medizin in Baden-Baden | Privatpraxis Dr. Muhle',
    'lon.desc': ('Longevity-Sprechstunde in Baden-Baden: Gesundheitsspanne, Prävention und begründete Diagnostik – ohne '
     'Anti-Aging-Versprechen und ohne Deutung des biologischen Alters.'),
    'lon.h1': 'Longevity-Medizin in Baden-Baden',
    'lon.lede': 'Im Mittelpunkt steht die Gesundheitsspanne: die Jahre, die man funktionsfähig und selbstbestimmt verbringt.',
    'lon.saeulen_h': 'Sieben Säulen',
    'lon.saeulen_p': 'Die belastbarsten Einflussgrößen auf gesunde Jahre sind seit Langem bekannt. Sie kommen zuerst.',
    'lon.diag_h': 'Diagnostik',
    'lon.diag_p': 'Gemessen wird, was eine Entscheidung trägt. Aussagekraft entsteht durch den Verlauf.',
    'lon.abgr_h': 'Klare Abgrenzung',
    'lon.abgr_p': 'Longevity-Medizin verspricht keine Lebensjahre. Sie arbeitet an den Faktoren, die sich belegen lassen.',
    'lon.med': ('Die Longevity-Sprechstunde ergänzt die gesetzlichen Vorsorge- und Früherkennungsangebote und ersetzt sie '
     'nicht. Bei akuten Beschwerden steht zuerst die reguläre Abklärung.'),

    # ----------------------------------------------------------------------
    # Leistungen und Schwerpunktseiten
    # ----------------------------------------------------------------------
    'leist.title': 'Leistungen der Privatpraxis Dr. Muhle | Baden-Baden',
    'leist.desc': ('Leistungen der Privatpraxis Dr. Hildegard Muhle in Baden-Baden: sechs Schwerpunkte und das gesamte Spektrum '
     'mit Ablauf, Grenzen und Risiken je Verfahren.'),
    'leist.h1': 'Leistungen der Privatpraxis',
    'leist.lede': 'Sechs Schwerpunkte und das gesamte Spektrum, jeweils mit offen benannten Grenzen.',
    'leist.sp_h': 'Sechs Schwerpunkte',
    'leist.sp_p': 'Welcher Schwerpunkt im Vordergrund steht, entscheidet sich nach Anamnese und Befund.',
    'leist.mehr': 'Mehr erfahren',
    'leist.mehr_aria': '{name}: mehr erfahren',
    'leist.ges_h': 'Das gesamte Spektrum',
    'leist.ges_p': ('Jedes Verfahren mit Ablauf, Grenzen und Risiken. Angewendet wird nur, was nach ärztlicher Beurteilung '
     'begründet ist.'),
    'leist.med': ('Die Beschreibungen dienen der Orientierung und ersetzen keine Untersuchung, Diagnose oder persönliche '
     'Behandlungsempfehlung. Leitliniengerechte Medizin wird durch ergänzende Verfahren weder ersetzt noch '
     'verzögert.'),
    'det.einordnung_h': 'Einordnung',
    'det.sicherheit_h': 'Sicherheit und Grenzen',
    'det.sicherheit_p': 'Risiken, Gegenanzeigen und der Stand der Wissenschaft – vollständig, zum Aufklappen.',
    'det.quellen_h': 'Quellen zur Einordnung',

    # ----------------------------------------------------------------------
    # Über mich und Team
    # ----------------------------------------------------------------------
    'ueber.title': 'Dr. med. Hildegard Muhle – Werdegang | Baden-Baden',
    'ueber.desc': ('Dr. med. Hildegard Muhle, Fachärztin für Allgemeinmedizin: Werdegang von der RWTH Aachen und LMU München '
     'über das NIH in Washington bis zur Privatpraxis in Baden-Baden.'),
    'ueber.lede': ('Fachärztin für Allgemeinmedizin. Schulmedizin, funktionelle Ursachensuche und ärztliche Naturheilverfahren '
     'in einer Privatpraxis in Baden-Baden.'),
    'ueber.haltung_h': 'Haltung',
    'ueber.haltung_lede': ('Wer lange in Klinik, Notarztdienst und Praxis gearbeitet hat, kennt beide Erfahrungen: die Medizin, die '
     'Leben rettet, und die Sprechstunde, in der alle Befunde unauffällig sind und der Mensch trotzdem nicht '
     'gesund ist.'),
    'ueber.haltung_p': 'Für die zweite Situation braucht es keinen neuen Glauben, sondern mehr Systematik.',
    'ueber.werdegang_h': 'Werdegang',
    'ueber.werdegang_p': 'Von Aachen über Washington nach Baden-Baden.',
    'ueber.stationen': [('Studium und Promotion',
      'Medizinstudium an der RWTH Aachen und der LMU München, Promotion am Klinikum Großhadern in der Gynäkologie '
      'und Geburtshilfe.'),
     ('Naturheilkunde',
      'Im Münchener Modell von TU und LMU früh zur Naturheilkunde gekommen, später selbst Dozentin für '
      'Naturheilverfahren.'),
     ('NIH, Washington', 'Mitarbeit in einer Expertenkommission zur Fiebertherapie des Krebses.'),
     ('Memorial Sloan-Kettering, New York', 'Station an einem großen onkologischen Zentrum der USA.'),
     ('Indien und China', 'Studienaufenthalte zu traditionellen Medizinsystemen.'),
     ('Klinik und Notarztdienst',
      'Chirurgie und Orthopädie, Notarztdienst und Klinik für Naturheilverfahren, zuletzt als Oberärztin an der '
      'Max Grundig Klinik Bühlerhöhe.'),
     ('Privatpraxis in Baden-Baden',
      'Schulmedizin, funktionelle Ursachensuche und Naturheilverfahren unter einem Dach.')],
    'ueber.quali_h': 'Qualifikationen',
    'ueber.quali': [('Fachärztin für Allgemeinmedizin', ''),
     ('Zusatzbezeichnungen', 'Naturheilverfahren, Homöopathie, Akupunktur, Sportmedizin, Chirotherapie'),
     ('Osteopathie', 'Diplom der DAAO, auch Kinderosteopathie'),
     ('Akupunktur', 'B-Diplom der DÄGfA')],
    'ueber.knows': ['Funktionelle Medizin', 'Longevity', 'Naturheilverfahren', 'Osteopathie', 'Akupunktur', 'Flugmedizin'],
    'team.title': 'Team der Privatpraxis Dr. Muhle | Baden-Baden',
    'team.desc': ('Das Team der Privatpraxis Dr. Hildegard Muhle in Baden-Baden: drei Mitarbeiterinnen für Telefon, Empfang, '
     'Terminplanung und Organisation.'),
    'team.h1': 'Das Team der Praxis',
    'team.lede': 'Freundlich am Telefon, sorgfältig in der Organisation, ruhig am Empfang.',
    'team.h2': 'Am Telefon, am Empfang, in der Sprechstunde',
    'team.p': 'Drei Mitarbeiterinnen begleiten Ihren Termin von der ersten Anfrage bis zur Nachsorge.',

    # ----------------------------------------------------------------------
    # Kontakt und Karte
    # ----------------------------------------------------------------------
    'kontakt.title': 'Kontakt und Anfahrt | Privatpraxis Dr. Muhle Baden-Baden',
    'kontakt.desc': ('Privatpraxis Dr. Hildegard Muhle, Ludwig-Wilhelm-Platz 7, 76530 Baden-Baden: Telefon 07221 3579543, '
     'Sprechzeiten Mo–Fr 9–17 Uhr, Parkhäuser in der Nähe.'),
    'kontakt.h1': 'Kontakt und Anfahrt',
    'kontakt.lede': '{strasse}, {plz} {ort}. {termine}.',
    'kontakt.termin_lede': '{termine}. Für das Erstgespräch wird ausreichend Zeit eingeplant.',
    'kontakt.mail_hint': 'Bitte keine ausführlichen Gesundheitsangaben per E-Mail.',
    'kontakt.chat_p': 'Nimmt Ihren Terminwunsch auf und leitet ihn an die Praxis weiter. Die Praxis meldet sich zur Bestätigung.',
    'kontakt.chat_btn': 'Assistent öffnen',
    'kontakt.praxis_h': 'Praxis',
    'kontakt.sprachen': 'Sprachen',
    'kontakt.abrechnung': 'Abrechnung',
    'kontakt.anfahrt_h': 'Anfahrt und Parken',
    'kontakt.anfahrt_p': 'Die Praxis liegt mitten in der Innenstadt, wenige Schritte von der Lichtentaler Allee.',
    'kontakt.parken': '{adr}, wenige Gehminuten zur Praxis',
    'kontakt.bus_h': 'Bus',
    'kontakt.bus_p': 'Haltestelle Augustaplatz, wenige Gehminuten',
    'kontakt.barriere_h': 'Barrierefreiheit',
    'kontakt.notfall_h': 'Im Notfall',
    'kontakt.notfall_p': ('Rufen Sie bei lebensbedrohlichen Beschwerden sofort 112. Außerhalb der Sprechzeiten erreichen Sie den '
     'ärztlichen Bereitschaftsdienst unter 116117.'),
    'map.h': 'Karte von Google Maps',
    'map.p': ('Der Link öffnet Google Maps in einem neuen Fenster. Dabei werden Daten, unter anderem Ihre IP-Adresse, an Google '
     'übertragen. Mehr dazu in der <a class="lnk" href="datenschutz.html#maps">Datenschutzerklärung</a>.'),
    'map.load': 'Karte laden',
    'map.open': 'In Google Maps öffnen',

    # ----------------------------------------------------------------------
    # Flugmedizin
    # ----------------------------------------------------------------------
    'flug.title': 'Fliegerarzt Baden-Baden | Flugmedizin Dr. Muhle',
    'flug.desc': ('Flugmedizin in Baden-Baden: fliegerärztliche Untersuchung, Medical verlängern oder erneuern, Ablauf, '
     'mitzubringende Unterlagen und Formulare zum Herunterladen.'),
    'flug.h1': 'Flugmedizin in Baden-Baden',
    'flug.lede': 'Fliegerärztliche Untersuchungen und Beratung für die Tauglichkeitsklassen:',
    'flug.klassen_aria': 'Tauglichkeitsklassen',
    'flug.klassen': ['Klasse 1', 'Klasse 2', 'LAPL', 'Kabinenpersonal'],
    'flug.trust_h': 'Anerkennung beim Luftfahrt-Bundesamt',
    'flug.trust_p': 'Flugmedizinische Sachverständige (AME),',
    'flug.unt_h': 'Untersuchungen',
    'flug.unt_p': 'Art und Umfang richten sich nach Klasse und Anlass.',
    'flug.unters': [('Erstuntersuchung',
      'Erste Tauglichkeitsuntersuchung für eine Klasse, auch beim Wechsel in eine höhere Klasse, etwa von LAPL auf '
      'Klasse 2.'),
     ('Verlängerung', 'Untersuchung, solange das Tauglichkeitszeugnis der gleichen Klasse noch gültig ist.'),
     ('Erneuerung', 'Untersuchung, wenn die Gültigkeit des Tauglichkeitszeugnisses bereits abgelaufen ist.'),
     ('Beratung bei Veränderungen',
      'Neue Befunde, Medikamente oder Operationen werden flugmedizinisch eingeordnet.')],
    'flug.ablauf_h': 'Ablauf eines Termins',
    'flug.ablauf_p': 'In drei Etappen vom Antrag zum Befund.',
    'flug.steps': [('Termin und Antrag', 'Termin vereinbaren und den Antrag auf ein Tauglichkeitszeugnis vorab ausfüllen.'),
     ('Untersuchung',
      'Gespräch, körperliche Untersuchung und Sehtest; der Umfang richtet sich nach Klasse und Anlass.'),
     ('Befund und nächste Schritte',
      'Das Ergebnis wird besprochen. Ob weitere fachärztliche Unterlagen nötig sind, wird gemeinsam geklärt.')],
    'flug.mitbringen_h': 'Mitzubringen',
    'flug.unterlagen': ['Gültiger Personalausweis oder Reisepass',
     'Das zuletzt ausgestellte Tauglichkeitszeugnis (Medical) und die Lizenz, falls vorhanden',
     'Aktuelle Medikamentenliste sowie relevante Befunde und Arztberichte',
     'Brille oder Kontaktlinsen und, wenn vorhanden, die aktuelle Brillenverordnung',
     'Den vorab ausgefüllten Antrag (Download unten)'],
    'flug.formulare_h': 'Formulare zum Herunterladen',
    'flug.downloads': [('Antrag', 'Antrag auf ein Tauglichkeitszeugnis', '1 Seite'),
     ('Fragebogen', '„Mental Health“-Fragebogen', '2 Seiten'),
     ('Anleitung', 'Augenärztlicher Untersuchungsbericht', '1 Seite')],
    'flug.pdf_sprache': '',
    'flug.stand': 'Stand: {datum}',
    'flug.oeffnen': 'Öffnen',
    'flug.pdf_neu': ' (PDF, neues Fenster)',
    'flug.faqs': [('Gibt es einen Fliegerarzt in Baden-Baden?',
      'Die Privatpraxis Dr. Muhle am Ludwig-Wilhelm-Platz 7 bietet eine flugmedizinische Sprechstunde an. Welche '
      'Tauglichkeitsklassen untersucht werden, steht oben auf dieser Seite.'),
     ('Wie verlängere ich mein Medical Klasse 2?',
      'Vereinbaren Sie rechtzeitig vor Ablauf einen Termin. Bringen Sie das aktuelle Medical, die Lizenz, eine '
      'Medikamentenliste und gegebenenfalls Ihre Sehhilfe mit. Die Verlängerungsuntersuchung erfolgt, solange das '
      'Zeugnis der gleichen Klasse noch gültig ist.'),
     ('Was ist der Unterschied zwischen Verlängerung und Erneuerung?',
      'Eine Verlängerung erfolgt bei einem noch gültigen Tauglichkeitszeugnis der gleichen Klasse, eine Erneuerung '
      'nach Ablauf der Gültigkeit.'),
     ('Was gilt beim Wechsel in eine höhere Klasse?',
      'Wird erstmals ein Tauglichkeitszeugnis einer höheren Klasse beantragt, etwa von LAPL auf Klasse 2, gilt das '
      'als Erstuntersuchung für diese Klasse.'),
     ('Welche Formulare sollte ich vorab ausfüllen?',
      'Den Antrag auf ein Tauglichkeitszeugnis und, falls angefordert, den „Mental Health“-Fragebogen. Beide '
      'stehen oben als PDF bereit.'),
     ('Darf ich mit neuen Medikamenten oder nach einer Operation fliegen?',
      'Das lässt sich nur individuell beurteilen. Bringen Sie Befunde und Medikamentenliste mit; die Einordnung '
      'erfolgt in der Sprechstunde.')],
    'flug.abb_h2': 'Termin für die flugmedizinische Sprechstunde.',
    'flug.abb_text': ('Vereinbaren Sie den Termin rechtzeitig vor Ablauf Ihres Medicals. Bei Fragen zum passenden Termin hilft die '
     'Praxis telefonisch weiter.'),

    # ----------------------------------------------------------------------
    # Rechtsseiten (Titel und Hinweis übersetzt, Inhalt nur Deutsch) und 404
    # ----------------------------------------------------------------------
    'recht.impressum': 'Impressum',
    'recht.datenschutz': 'Datenschutz',
    'recht.haftung': 'Haftungsausschluss',
    'recht.hinweis': 'Diese Seite gibt es nur auf Deutsch. Maßgeblich ist der deutsche Text.',
    'recht.impressum_title': 'Impressum | Privatpraxis Dr. Hildegard Muhle',
    'recht.impressum_desc': ('Impressum der Privatpraxis Dr. med. Hildegard Muhle, Ludwig-Wilhelm-Platz 7, Baden-Baden: Angaben nach § 5 '
     'DDG, Kammer, Berufsordnung und Berufshaftpflicht.'),
    'recht.datenschutz_title': 'Datenschutz | Privatpraxis Dr. Hildegard Muhle',
    'recht.datenschutz_desc': ('Datenschutzerklärung der Privatpraxis Dr. Muhle, Baden-Baden: Praxis-Assistent, externer '
     'Google-Maps-Link und Ihre Rechte.'),
    'recht.haftung_title': 'Haftungsausschluss | Privatpraxis Dr. Muhle',
    'recht.haftung_desc': ('Haftungsausschluss der Privatpraxis Dr. Muhle, Baden-Baden: medizinischer Hinweis, Praxis-Assistent, Haftung '
     'für Inhalte und Links sowie Urheberrecht.'),
    'nf.title': 'Seite nicht gefunden | Privatpraxis Dr. Muhle',
    'nf.desc': ('Diese Adresse gibt es auf der Website der Privatpraxis Dr. Hildegard Muhle in Baden-Baden nicht. Hier geht '
     'es zur Startseite und zum Kontakt.'),
    'nf.h1': 'Diese Seite gibt es nicht.',
    'nf.lede': 'Vielleicht wurde sie verschoben. Von hier aus geht es weiter.',
    'nf.links': ['Zur Startseite', 'Leistungen', 'Kontakt und Anfahrt'],
    'nf.anrufen': 'Oder rufen Sie an: {tel}',
    'nf.sprache': 'Zur deutschen Startseite',

    # ----------------------------------------------------------------------
    # Alternativtexte der Bilder
    # ----------------------------------------------------------------------
    'ALT': {'gespraech': 'Ärztliches Gespräch in der Praxis',
     'praxis-raum': 'Behandlungsraum der Praxis',
     'empfang': 'Empfang der Praxis',
     'detail': 'Detail der Praxisräume',
     'labor': 'Blutprobe im Labor',
     'labor2': 'Laborarbeitsplatz',
     'mikrobiom': 'Frische Lebensmittel auf einem Tisch',
     'ernaehrung': 'Ausgewogene Mahlzeit',
     'mayr': 'Frisches Gemüse',
     'kraeuter': 'Getrocknete Heilkräuter',
     'wasser': 'Ruhige Wasseroberfläche',
     'haende': 'Hände bei einer manuellen Untersuchung',
     'akupunktur': 'Akupunkturnadeln in sterilen Verpackungen',
     'schmerz': 'Ruhige Behandlungssituation',
     'onko': 'Mistelzweig',
     'hormone': 'Laborröhrchen für die Hormondiagnostik',
     'bewegung': 'Spaziergang in der Natur',
     'schlaf': 'Ruhiger Rückzugsort mit Leinen',
     'wald': 'Lichtdurchfluteter Schwarzwald',
     'wald2': 'Nebel über den Schwarzwaldhügeln',
     'allee': 'Lichtentaler Allee im Herbst',
     'portrait': 'Dr. Hildegard Muhle',
     'portrait2': 'Dr. Hildegard Muhle im Gespräch',
     'team1': 'Mitarbeiterin der Praxis',
     'team2': 'Mitarbeiterin der Praxis',
     'team3': 'Mitarbeiterin der Praxis',
     'flug': 'Flugzeug über den Wolken',
     'cockpit': 'Blick aus dem Cockpit',
     'fliegerarzt': 'Flugmedizinische Untersuchung',
     'stadt': 'Baden-Baden aus der Luft',
     'stadt2': 'Blick über die Dächer von Baden-Baden',
     'stadt3': 'Baden-Baden zwischen den Schwarzwaldhügeln',
     'stadt4': 'Baden-Baden mit Stiftskirche',
     'hero-poster': ''},

    # ----------------------------------------------------------------------
    # Funktionelle Medizin: Systeme, Prinzipien, Ablauf, FAQ
    # ----------------------------------------------------------------------
    'SYSTEME': [('Assimilation',
      'Verdauung, Aufnahme, Mikrobiom',
      'Was der Körper aufnimmt und verwertet, entscheidet mit über alles Weitere.'),
     ('Energie',
      'Zellstoffwechsel, Belastbarkeit, Erschöpfung',
      'Anhaltende Erschöpfung ist ein Symptom, keine Diagnose.'),
     ('Abwehr & Entzündung',
      'Immunsystem, stille Entzündung, Allergie',
      'Entzündung ist eine sinnvolle Reaktion, bis sie bleibt.'),
     ('Biotransformation',
      'Leber, Nieren, Ausscheidung, Umwelt',
      'Leber und Nieren verarbeiten und scheiden selbst aus. Die Frage ist, was sie dabei stört.'),
     ('Kommunikation', 'Hormone, Botenstoffe, Regelkreise', 'Hormone wirken in Regelkreisen, nie als Einzelwert.'),
     ('Transport',
      'Herz, Kreislauf, Gefäße, Lymphe',
      'Blutdruck, Lipide und Blutzucker bleiben die Basis jeder Beurteilung.'),
     ('Struktur & Psyche',
      'Bewegungsapparat, Schlaf, Stress',
      'Körper, Schlaf und Belastung lassen sich nicht getrennt behandeln.')],
    'PRINZIPIEN': [('Ursache vor Symptom', 'Ein Symptom ist ein Hinweis, keine Erklärung.'),
     ('System vor Organ', 'Beschwerden halten sich selten an Fachgebietsgrenzen.'),
     ('Zeit vor Takt', 'Die ausführliche Vorgeschichte ist der wichtigste Befund.'),
     ('Messen vor Vermuten', 'Diagnostik wird begründet ausgewählt, nicht als Paket.'),
     ('Ergänzen statt ersetzen', 'Leitliniengerechte Medizin bleibt vorrangig.'),
     ('Beteiligung statt Verordnung', 'Ziele werden gemeinsam festgelegt und überprüft.')],
    'ABLAUF': [('Erstgespräch',
      'Verlauf, Vorgeschichte, Medikamente und vorhandene Befunde, ausführlich und in Ruhe.',
      ['Zeitachse', 'Vorbefunde', 'Medikamente', 'Ziele']),
     ('Untersuchung und Diagnostik',
      'Untersuchung nach Beschwerdebild, Labor und weitere Abklärung nur mit klarer Fragestellung.',
      ['Untersuchung', 'Begründetes Labor', 'Warnzeichen ausschließen']),
     ('Befundbesprechung',
      'Was die Ergebnisse zeigen, was sie nicht zeigen und wie sicher die Aussage ist.',
      ['Befunde im Kontext', 'Offene Fragen']),
     ('Behandlungsplan',
      'Wenige, überprüfbare Schritte, mit Nutzen, Risiken und Alternativen vorab besprochen.',
      ['Klare Schritte', 'Nutzen-Risiko', 'Alltagstauglich']),
     ('Verlauf',
      'Wirkung und Ziel werden regelmäßig neu bewertet, notfalls auch die Diagnose.',
      ['Kontrolle', 'Anpassung'])],
    'FAQ_HOME': [('Was ist funktionelle Medizin, und was ist sie nicht?',
      '<p>Funktionelle Medizin ist ein systemorientierter Arbeitsansatz: Beschwerden werden nicht nur einem Organ '
      'zugeordnet, sondern im Zusammenspiel von Ernährung, Verdauung, Hormonen, Stoffwechsel, Entzündung, Schlaf, '
      'Bewegung und Belastung betrachtet.</p><p>Sie ist keine eigene Facharztbezeichnung, kein Ersatz für '
      'leitliniengerechte Medizin und kein Heilversprechen. Die Qualität der Evidenz unterscheidet sich je nach '
      'Fragestellung und Verfahren erheblich und wird im Gespräch offen benannt.</p>'),
     ('Ist die Praxis eine Privatpraxis?',
      '<p>Ja. Die Abrechnung erfolgt nach der Gebührenordnung für Ärzte (GOÄ) für Privatversicherte, '
      'Beihilfeberechtigte und Selbstzahler. Ob und in welchem Umfang ein Kostenträger erstattet, hängt vom '
      'jeweiligen Vertrag ab und sollte vorab geklärt werden.</p>'),
     ('Wie lange dauert ein Erstgespräch?',
      '<p>Eine funktionelle Anamnese braucht deutlich mehr Zeit als ein Routinetermin. Der konkrete Zeitrahmen '
      'wird bei der Terminvereinbarung besprochen, damit Vorgeschichte, Befunde und Ziele vollständig Platz '
      'haben.</p>'),
     ('Welche Unterlagen sollte ich mitbringen?',
      '<p>Aktuelle Arztbriefe und Befunde, frühere Laborwerte, eine vollständige Medikamentenliste sowie eine '
      'Liste aller Nahrungsergänzungsmittel und pflanzlichen Präparate. Je vollständiger die Vorgeschichte, desto '
      'gezielter kann die weitere Diagnostik ausfallen.</p>'),
     ('Ersetzt funktionelle Medizin meine bisherige Behandlung?',
      '<p>Nein. Notwendige Diagnostik und leitliniengerechte Behandlung dürfen weder ersetzt noch verzögert '
      'werden. Verordnete Medikamente dürfen nicht eigenmächtig verändert oder abgesetzt werden. Ergänzende '
      'Maßnahmen werden mit den behandelnden Ärztinnen und Ärzten abgestimmt.</p>'),
     ('Werden Laborwerte pauschal in großen Paketen bestimmt?',
      '<p>Nein. Diagnostik wird begründet und auf die Fragestellung bezogen ausgewählt. Pauschale Testpakete '
      'erzeugen häufig Befunde ohne Behandlungskonsequenz und neue Verunsicherung. Nicht validierte Testverfahren '
      'werden nicht als Diagnosegrundlage verwendet.</p>')],

    # ----------------------------------------------------------------------
    # Longevity
    # ----------------------------------------------------------------------
    'LONGEVITY_SAEULEN': [('Kraft und Ausdauer',
      'Bewegung',
      'Muskelkraft und Ausdauer gehören zu den bestuntersuchten Einflussgrößen auf die Jahre danach.'),
     ('Stoffwechsel und Ernährung',
      'Metabolik',
      'Blutdruck, Blutzucker und Fettstoffwechsel entscheiden mehr als jedes Nahrungsergänzungsmittel.'),
     ('Schlaf und Regeneration',
      'Erholung',
      'Schlaf ist keine Restgröße, sondern ein eigener medizinischer Faktor.'),
     ('Stress und Psyche',
      'Belastung',
      'Chronische Belastung verändert Verlauf und Behandelbarkeit vieler Beschwerden.'),
     ('Prävention und Früherkennung',
      'Vorsorge',
      'Die wirksamsten Maßnahmen sind seit Jahrzehnten bekannt. Sie kommen zuerst.'),
     ('Umwelt und Alltag', 'Exposition', 'Arbeitsplatz, Wohnumfeld und Bewegungsmuster gehören zur Vorgeschichte.'),
     ('Beziehungen und Sinn',
      'Soziale Faktoren',
      'Soziale Einbindung zählt zu den konsistentesten Gesundheitsfaktoren überhaupt.')],
    'LONGEVITY_MESSEN': [('Kardiometabolisches Risiko',
      'Blutdruck, Lipide, Blutzucker, Nieren- und Leberwerte, Blutbild: die belastbarste Datengrundlage.'),
     ('Körperzusammensetzung und Funktion',
      'Gewichtsverlauf, Kraft und Belastbarkeit sagen oft mehr aus als ein einzelner Laborwert.'),
     ('Entzündung und Mikronährstoffe',
      'Nur bei konkreter Fragestellung. Ein Wert ohne klinischen Bezug erzeugt Verunsicherung.'),
     ('Verlauf statt Momentaufnahme', 'Aussagekraft entsteht durch Wiederholung unter vergleichbaren Bedingungen.')],
    'LONGEVITY_NICHT': [('Kein Anti-Aging-Versprechen',
      'Keine ärztliche Maßnahme kann eine Verlängerung der Lebenszeit im Einzelfall zusichern.'),
     ('Keine Deutung des „biologischen Alters“',
      'Epigenetische Uhren sind für individuelle Behandlungsentscheidungen nicht validiert.'),
     ('Keine Longevity-Medikamente ohne Indikation',
      'Verordnet wird nur bei bestätigter Indikation und nach Nutzen-Risiko-Abwägung.'),
     ('Keine Hochdosis-Programme auf Verdacht',
      'Infusionen und Supplement-Protokolle ohne nachgewiesenen Mangel sind nicht begründet.')],
    'FAQ_LONGEVITY': [('Was bedeutet Longevity in der Medizin?',
      '<p>Longevity-Medizin richtet den Blick auf die Gesundheitsspanne, also auf die Jahre, die man '
      'funktionsfähig und selbstbestimmt verbringt, und nicht allein auf die Lebensdauer. Praktisch bedeutet das: '
      'Risikofaktoren früh erkennen, Funktion erhalten und Prävention konsequent umsetzen.</p>'),
     ('Kann eine Longevity-Sprechstunde mein Leben verlängern?',
      '<p>Eine solche Zusage wäre unseriös. Für einzelne Maßnahmen (etwa Blutdruck- und Lipidkontrolle, '
      'Nikotinverzicht, körperliche Aktivität und Krebsfrüherkennung) gibt es belastbare Daten auf '
      'Bevölkerungsebene. Ein individueller Verlauf lässt sich daraus nicht vorhersagen.</p>'),
     ('Wird mein biologisches Alter bestimmt?',
      '<p>Nein. Kommerzielle Tests zum biologischen Alter oder epigenetische Uhren sind für individuelle '
      'Behandlungsentscheidungen nicht ausreichend validiert und werden hier nicht als Therapiegrundlage '
      'verwendet.</p>'),
     ('Bekomme ich Infusionen oder hoch dosierte Vitamine?',
      '<p>Nur bei bestätigter medizinischer Indikation. Ein nachgewiesener Mangel kann gezielt behandelt werden. '
      'Daraus folgt kein allgemeiner Nutzen hoher Dosierungen; je nach Substanz sind Überdosierung und '
      'Wechselwirkungen möglich.</p>'),
     ('Wie unterscheidet sich das von einem Check-up?',
      '<p>Ein Check-up ist eine Momentaufnahme. Die Longevity-Sprechstunde ergänzt die Basisvorsorge um die '
      'funktionelle Vorgeschichte, um Funktion und Belastbarkeit sowie um einen Verlauf mit wenigen, überprüfbaren '
      'Zielen. Die gesetzlichen Vorsorge- und Früherkennungsangebote werden dadurch nicht ersetzt.</p>'),
     ('Für wen ist die Sprechstunde nicht geeignet?',
      '<p>Bei akuten Beschwerden, Warnzeichen oder einer ungeklärten Erkrankung steht zuerst die reguläre '
      'Abklärung. Prävention ersetzt keine Diagnostik und darf sie nicht verzögern.</p>')],

    # ----------------------------------------------------------------------
    # Gesamtes Leistungsspektrum (Gruppe, [(Verfahren, Text)])
    # ----------------------------------------------------------------------
    'SPEKTRUM': [('Diagnostik & Einordnung',
      [('Funktionelle Anamnese',
        'Am Anfang steht eine ausführliche Vorgeschichte: Verlauf der Beschwerden über die Zeit, Auslöser, '
        'Lebensphasen, Vorerkrankungen, Operationen, Medikamente, Nahrungsergänzungsmittel, Ernährung, Schlaf, '
        'Bewegung und Belastungen. Vorhandene Befunde werden gesichtet und eingeordnet. Diese Anamnese ist der '
        'wichtigste diagnostische Baustein und ersetzt keine körperliche Untersuchung oder apparative Diagnostik.'),
       ('Gezielte Labordiagnostik',
        'Laboruntersuchungen werden begründet ausgewählt und auf die Fragestellung bezogen. Ein einzelner Wert '
        'erlaubt selten eine Entscheidung: Messzeitpunkt, natürliche Schwankungen, Medikamente und klinische '
        'Beschwerden beeinflussen seine Bedeutung. Pauschale Testpakete erzeugen häufig Befunde ohne '
        'Behandlungskonsequenz. Nicht validierte Testverfahren werden nicht als Diagnosegrundlage verwendet.'),
       ('Ernährungs- und Nährstoffstatus',
        'Erfasst werden Essgewohnheiten, Verträglichkeiten, Gewichtsverlauf und mögliche Hinweise auf eine '
        'unzureichende Versorgung. Ein nachgewiesener Mangel kann gezielt behandelt werden. Daraus folgt kein '
        'allgemeiner Nutzen hoher Dosierungen, und auch frei verkäufliche Präparate können Nebenwirkungen und '
        'Wechselwirkungen verursachen.'),
       ('Umweltmedizinische Einordnung',
        'Umweltmedizin untersucht, ob Beschwerden mit Einflüssen aus Wohnumfeld, Arbeitsplatz oder anderen '
        'Expositionen zusammenhängen könnten. Die Beratung umfasst eine genaue Krankheits- und '
        'Expositionsgeschichte, vorhandene Befunde und eine allgemeine medizinische Ursachenprüfung. Ursache und '
        'Wirkung lassen sich nicht immer eindeutig zuordnen. Nicht validierte Tests und pauschale '
        'Entgiftungsmaßnahmen sind kein Ersatz für nachvollziehbare Diagnostik.')]),
     ('Ernährung, Verdauung & Regulation',
      [('Ernährungstherapie',
        'Ernährungstherapie ist eine medizinisch begründete, individuell angepasste Beratung bei Erkrankungen, die '
        'durch Ernährung beeinflusst werden oder besondere Kostformen erfordern. Zu Beginn werden Diagnose, '
        'Essgewohnheiten, Beschwerden, Medikamente und vorhandene Befunde erfasst. Ernährung kann eine ärztliche '
        'Behandlung sinnvoll ergänzen, aber nicht jede Erkrankung heilen. Einseitige Diäten, nicht begründete '
        'Verbote und pauschale Unverträglichkeitstests sind zu vermeiden.'),
       ('F.X. Mayr-Medizin und Fastenbegleitung',
        'Konzepte nach F.X. Mayr befassen sich unter anderem mit Essverhalten, Verdauung und zeitweise angepasster '
        'Ernährung. Vor einer möglichen Ernährungsumstellung werden Beschwerden, Vorerkrankungen und Medikamente '
        'geprüft. Strenges Fasten kann Kreislauf, Nährstoffversorgung, Elektrolyte und Arzneimittelwirkungen '
        'beeinflussen. Für eine pauschale Entfernung angeblicher Giftstoffe gibt es keine überzeugende '
        'wissenschaftliche Grundlage.'),
       ('Darmgesundheit und Mikrobiom',
        'Der Begriff „Darmsanierung“ ist medizinisch nicht einheitlich definiert. Anhaltende Verdauungsbeschwerden '
        'benötigen zunächst eine ärztliche Ursachenklärung. Für allgemeine Reinigungs- oder Entgiftungsversprechen '
        'fehlt eine belastbare Evidenz. Kommerzielle Mikrobiom-Tests liefern häufig Werte ohne klare '
        'Behandlungskonsequenz; ob eine Untersuchung sinnvoll ist, hängt von der konkreten Fragestellung ab.'),
       ('Colon-Hydro-Therapie',
        'Die Colon-Hydro-Therapie ist eine Darmspülung, bei der Flüssigkeit über den Enddarm eingebracht und '
        'wieder abgeleitet wird. Darmspülungen können Krämpfe, Kreislaufprobleme, Infektionen, '
        'Elektrolytverschiebungen und selten Verletzungen verursachen. Bei Darmerkrankungen, früheren Operationen '
        'sowie Herz- oder Nierenerkrankungen kann das Risiko erhöht sein.'),
       ('Orthomolekulare Medizin',
        'Die orthomolekulare Medizin beschäftigt sich mit Vitaminen, Mineralstoffen und anderen körpereigenen oder '
        'ernährungsbezogenen Substanzen. Eine seriöse Beratung beginnt mit Ernährungsanamnese, Beschwerden, '
        'Medikamenten und bei begründetem Verdacht geeigneter Diagnostik. Für breit angelegte Hochdosisprogramme '
        'zur Vorbeugung oder Behandlung verschiedenster Krankheiten ist die Evidenz begrenzt. Eine Einnahme nach '
        'dem Prinzip „viel hilft viel“ ist nicht medizinisch begründet.'),
       ('Hochdosierte Vitamintherapie',
        'Eine hochdosierte Vitamintherapie führt einzelne Vitamine in Mengen zu, die über der üblichen Ernährung '
        'liegen können. Vor einer möglichen Anwendung sind Indikation, Ernährung, Laborwerte, Organfunktion, '
        'Medikamente und weitere Präparate zu prüfen. Je nach Vitamin sind Überdosierung, Nieren- oder '
        'Leberschäden, Blutungsrisiken und Wechselwirkungen möglich. Während einer Krebsbehandlung dürfen '
        'hochdosierte Präparate nur nach Abstimmung mit dem onkologischen Team eingesetzt werden.')]),
     ('Manuelle & regulative Verfahren',
      [('Osteopathie',
        'Osteopathie umfasst manuelle Untersuchungs- und Behandlungstechniken, bei denen Beweglichkeit, Gewebe und '
        'funktionelle Zusammenhänge beurteilt werden. Ein Termin beginnt mit Anamnese und körperlicher '
        'Untersuchung; anschließend können passende Mobilisations- oder Weichteiltechniken erwogen werden. '
        'Mögliche Einsatzbereiche liegen vor allem bei ausgewählten Beschwerden des Bewegungsapparats. Akute '
        'Verletzungen, neurologische Ausfälle oder andere Warnzeichen müssen zuerst medizinisch abgeklärt werden.'),
       ('Chirotherapie',
        'Chirotherapie bezeichnet ärztliche manuelle Techniken zur Untersuchung und Behandlung bestimmter '
        'Funktionsstörungen des Bewegungsapparats. Nach Gespräch und Untersuchung können kontrollierte '
        'Mobilisationen oder, sofern medizinisch vertretbar, gezielte Impulse eingesetzt werden. Vor allem '
        'Manipulationen an der Wirbelsäule können selten ernste Komplikationen verursachen. Frakturen, schwere '
        'Osteoporose, Gefäßerkrankungen oder neue neurologische Symptome erfordern besondere Vorsicht '
        'beziehungsweise eine andere Abklärung.'),
       ('Akupunktur und TCM',
        'Bei der Akupunktur werden feine, sterile Nadeln an ausgewählten Körperstellen gesetzt. Akupunktur kann '
        'nach individueller ärztlicher Beurteilung beispielsweise bei bestimmten Schmerzsyndromen ergänzend '
        'erwogen werden. Die wissenschaftliche Evidenz ist je nach Beschwerdebild unterschiedlich und '
        'traditionelle TCM-Modelle sind nicht mit anatomisch bewiesenen Strukturen gleichzusetzen.'),
       ('Neuraltherapie nach Dr. Huneke',
        'Bei der Neuraltherapie werden örtliche Betäubungsmittel an ausgewählte Haut-, Muskel- oder Nervenbereiche '
        'injiziert. Vor jeder möglichen Anwendung sind Diagnose, Medikamente, Allergien, Blutungsrisiken und die '
        'genaue Injektionsstelle zu prüfen. Als invasives Verfahren kann es unter anderem Blutungen, Infektionen, '
        'allergische Reaktionen, Nerven- oder Gefäßverletzungen und selten eine systemische Reaktion auf das '
        'Lokalanästhetikum verursachen.'),
       ('Eigenbluttherapie',
        'Bei Formen der Eigenbluttherapie wird Blut entnommen und anschließend unverändert oder aufbereitet wieder '
        'verabreicht. Welche Variante gemeint ist, muss vorab eindeutig geklärt werden. Für viele beworbene '
        'Einsatzgebiete ist ein verlässlicher Nutzen wissenschaftlich nicht belegt. Mögliche Risiken sind '
        'Schmerzen, Blutergüsse, Infektionen, Verunreinigungen und Reaktionen auf zusätzlich verwendete Stoffe.'),
       ('Ozon- und Sauerstofftherapie',
        'Unter Ozon- und Sauerstofftherapie werden unterschiedliche Anwendungen mit Sauerstoff oder einem '
        'Ozon-Sauerstoff-Gemisch zusammengefasst. Für pauschale Aussagen zur Behandlung chronischer Erkrankungen '
        'oder zur Leistungssteigerung fehlt eine belastbare wissenschaftliche Grundlage. Ozon darf nicht '
        'eingeatmet werden, und invasive Anwendungen können zusätzliche Risiken wie Infektion, Gefäßverletzung '
        'oder unerwünschte Reaktionen mit sich bringen.'),
       ('Homöopathie',
        'Homöopathie beruht auf einem historischen Behandlungskonzept und verwendet meist stark verdünnte '
        'Zubereitungen, die nach einem ausführlichen Gespräch ausgewählt werden. Eine spezifische Wirksamkeit '
        'homöopathischer Mittel über Placeboeffekte hinaus ist wissenschaftlich nicht belegt. Homöopathie ersetzt '
        'weder Impfungen noch eine notwendige diagnostische, medikamentöse oder operative Behandlung.'),
       ('Hypnotherapie und mentale Medizin',
        'Hypnotherapie nutzt einen Zustand fokussierter Aufmerksamkeit, um Vorstellungen, Wahrnehmungen und '
        'eingeübte Reaktionen therapeutisch zu bearbeiten. Zu Beginn werden Anliegen, gesundheitliche '
        'Vorgeschichte, Ziel und Grenzen besprochen; die betroffene Person bleibt ansprechbar und behält die '
        'Kontrolle. Die Studienlage unterscheidet sich deutlich nach Anwendungsgebiet. Sie ersetzt keine '
        'notwendige psychiatrische, psychotherapeutische oder körpermedizinische Diagnostik und Behandlung.')]),
     ('Spezialisierte Sprechstunden',
      [('Hormon- und Stoffwechselmedizin',
        'Bioidentische Hormone besitzen dieselbe molekulare Struktur wie entsprechende körpereigene Hormone. Vor '
        'einer möglichen Behandlung werden Beschwerden, Lebensphase, Vorerkrankungen, familiäre Risiken, '
        'Medikamente und geeignete Befunde eingeordnet. Eine Anwendung kommt nur bei bestätigter medizinischer '
        'Indikation und nach individueller Nutzen-Risiko-Abwägung infrage. „Bioidentisch“ oder „natürlich“ '
        'bedeutet nicht automatisch sicherer.'),
       ('Begleitende integrative Onkologie',
        'Sammelbezeichnung für mögliche ergänzende Maßnahmen während oder nach einer Krebserkrankung. Ein '
        'Beratungsgespräch bezieht Diagnose, onkologischen Therapieplan, Beschwerden, Medikamente und sämtliche '
        'Nahrungsergänzungsmittel ein. Ergänzende Verfahren heilen Krebs nicht nachweislich und dürfen Operation, '
        'Bestrahlung oder medikamentöse Standardtherapie niemals ersetzen oder verzögern.'),
       ('Misteltherapie',
        'Bei der Misteltherapie werden Präparate aus Mistelextrakten meist durch Injektionen verabreicht. Vor '
        'einer möglichen ergänzenden Anwendung müssen Krebsart, Therapiephase, Blutwerte, Medikamente und '
        'besondere Risiken mit der behandelnden Onkologie abgestimmt werden. Die Studienlage zu Lebensqualität und '
        'Beschwerden ist uneinheitlich; eine krebsheilende oder tumorverkleinernde Wirkung ist nicht belegt.'),
       ('Schmerzmedizin',
        'Schmerztherapie beginnt mit einer ausführlichen Anamnese, körperlichen Untersuchung und, falls '
        'erforderlich, weiterer Diagnostik. Nach ärztlicher Einordnung können medikamentöse und nichtmedikamentöse '
        'Bausteine sowie aktive Bewältigungsstrategien kombiniert werden. Ziele können bessere Funktion, Schlaf '
        'und Teilhabe sein, nicht zwingend vollständige Schmerzfreiheit. Neue Lähmungen, Brustschmerz, Atemnot '
        'oder andere Warnzeichen benötigen sofortige Abklärung.'),
       ('Reise- und Flugmedizin',
        'Reise- und flugmedizinische Beratung richtet sich nach Reiseziel, Route, Dauer, Saison, geplanten '
        'Aktivitäten und individuellen Gesundheitsrisiken. Im persönlichen Gespräch werden Vorerkrankungen, '
        'Schwangerschaft, Medikamente, Allergien und der vollständige Impfstatus geprüft. Länderbestimmungen und '
        'medizinische Empfehlungen können sich ändern und werden jeweils aktuell geprüft.'),
       ('Sportmedizinische Einordnung',
        'Belastbarkeit, Regeneration, Trainingsverträglichkeit und Beschwerden am Bewegungsapparat werden '
        'gemeinsam mit dem übrigen Gesundheitsbild betrachtet. Ob eine spezielle Untersuchung sinnvoll oder '
        'erforderlich ist, hängt von Alter, Vorerkrankungen, Risikofaktoren und geplanter Belastung ab. Eine '
        'pauschale Freigabe zur sportlichen Belastung ist ohne persönliche Beurteilung nicht möglich.')])],

    # ----------------------------------------------------------------------
    # Sechs Schwerpunktseiten (Schlüssel = Seite)
    # ----------------------------------------------------------------------
    'SERVICES': {'ernaehrungsmedizin.html': {'nav': 'Ernährungs- & Mayr-Medizin',
                                 'subtitle': 'Ernährung und Verdauung',
                                 'card': 'Ernährung, Verdauung und Mikrobiom als eigenes System: ärztlich '
                                         'begleitet, ohne Entgiftungsversprechen.',
                                 'title': 'Ernährungs- & Mayr-Medizin in Baden-Baden | Dr. Muhle',
                                 'desc': 'Ärztlich begleitete Ernährungs- und F.X. Mayr-Medizin in Baden-Baden: '
                                         'Verdauung, Mikrobiom und Nährstoffe funktionell einordnen, ohne '
                                         'Detox-Versprechen.',
                                 'h1': 'Ernährungs- und Mayr-Medizin in Baden-Baden',
                                 'lede': 'Eine ärztliche Begleitung ordnet Ernährung, Verdauung und persönliche '
                                         'Risiken ein. Eine garantierte Entgiftung oder Gewichtsabnahme lässt sich '
                                         'daraus nicht ableiten.',
                                 'kurz': [('Verdauung als Kette',
                                           'Essverhalten, Magensäure, Enzyme, Galle, Schleimhaut und Mikrobiom '
                                           'hängen zusammen. Der Blick auf die Kette hilft, gezielter zu fragen, '
                                           'welche Abklärung sinnvoll ist.'),
                                          ('„Detox“ ohne Versprechen',
                                           '„Detox“ ist kein definierter medizinischer Begriff. Für das pauschale '
                                           'Entfernen nicht benannter „Gifte“ gibt es keine belastbare Grundlage.'),
                                          ('F.X. Mayr, ärztlich eingeordnet',
                                           'Das Konzept nach Franz Xaver Mayr richtet den Blick auf Essverhalten '
                                           'und eine zeitweise angepasste Ernährung. Welche Elemente sinnvoll und '
                                           'verträglich sind, wird individuell geprüft.')],
                                 'ablauf_h': 'Ärztliche Untersuchung und möglicher Ablauf',
                                 'ablauf': [('Vorgespräch und Untersuchung',
                                             'Vor einer stark veränderten Ernährung sollten Beschwerden, '
                                             'Vorerkrankungen, Gewichtsentwicklung, Essverhalten, Medikamente und '
                                             'vorhandene Befunde besprochen werden. Je nach Situation kann weitere '
                                             'Diagnostik erforderlich sein.'),
                                            ('Individuelle Planung',
                                             'Erst nach der medizinischen Einordnung kann entschieden werden, ob '
                                             'und in welcher Form eine Ernährungsumstellung vertretbar ist. '
                                             'Verlauf und Verträglichkeit müssen beobachtet werden. Ein pauschales '
                                             'Vorgehen ist nicht für alle Menschen geeignet.')],
                                 'anwendung_h': 'Rolle von Ernährung und Verdauung',
                                 'anwendung': ['Eine ausgewogene Ernährung, ausreichende Flüssigkeitszufuhr und '
                                               'ein angepasstes Essverhalten können die Gesundheit unterstützen. '
                                               'Beschwerden des Verdauungssystems können jedoch viele Ursachen '
                                               'haben und benötigen bei anhaltendem oder ungewöhnlichem Verlauf '
                                               'eine medizinische Abklärung.',
                                               'Der Körper verfügt vor allem über Leber, Nieren, Lunge und Darm '
                                               'über eigene Stoffwechsel- und Ausscheidungsprozesse. Eine '
                                               'Ernährungskur kann diese Organe nicht pauschal „reinigen“ und '
                                               'ersetzt keine Behandlung einer Organerkrankung.'],
                                 'anwendung_note': ('Realistische Einordnung',
                                                    'Es gibt weder eine Garantie auf Gewichtsverlust noch auf eine '
                                                    'Besserung chronischer Beschwerden. Ziele und Risiken müssen '
                                                    'individuell besprochen werden.'),
                                 'prep_h': 'Vorbereitung und Nachsorge',
                                 'prep': [('Vor einer Ernährungsumstellung',
                                           ['Vorerkrankungen, Schwangerschaft, Essstörungen und frühere '
                                            'Kreislaufprobleme angeben.',
                                            'Alle Medikamente und Nahrungsergänzungsmittel vollständig nennen.',
                                            'Bei Diabetes oder Erkrankungen von Leber, Nieren oder Herz vorab '
                                            'ärztlichen Rat einholen.']),
                                          ('Im Verlauf und danach',
                                           ['Ausreichendes Trinken und die vereinbarte Nährstoffzufuhr beachten.',
                                            'Beschwerden und Kreislaufreaktionen beobachten und melden.',
                                            'Eine eingeschränkte Ernährung nicht ohne Rücksprache verlängern oder '
                                            'verschärfen.'])],
                                 'risk_h': 'Mögliche Risiken',
                                 'risks': [('Fasten und eingeschränkte Ernährung',
                                            'Möglich sind Hunger, Kopfschmerz, Schwäche, Schwindel, '
                                            'Konzentrationsprobleme, Muskelabbau, Verstopfung oder Durchfall. Eine '
                                            'unzureichende Nährstoffzufuhr kann gesundheitlich relevant werden.'),
                                           ('Kreislauf, Elektrolyte und Medikamente',
                                            'Flüssigkeits- und Elektrolytverschiebungen können den Kreislauf '
                                            'belasten. Veränderte Nahrungsaufnahme und Gewichtsentwicklung können '
                                            'die Wirkung oder Dosierung von Medikamenten beeinflussen, besonders '
                                            'bei Diabetes oder Blutdruckerkrankungen.')],
                                 'contra_h': 'Gegenanzeigen und besondere Vorsicht',
                                 'contra': ['Strenges Fasten oder stark eingeschränkte Ernährung kann unter '
                                            'anderem bei Schwangerschaft und Stillzeit, im Kindes- und '
                                            'Jugendalter, bei Essstörungen, Untergewicht, Gebrechlichkeit sowie '
                                            'bestimmten Stoffwechsel-, Leber-, Nieren- oder Herzerkrankungen '
                                            'ungeeignet sein.',
                                            'Ohnmacht, Verwirrtheit, anhaltendes Erbrechen, starke Schwäche, '
                                            'Herzrhythmusstörungen, Brustschmerz oder ausgeprägte Austrocknung '
                                            'erfordern eine rasche medizinische Abklärung.'],
                                 'contra_note': ('Medikamente nicht selbst ändern',
                                                 'Verordnete Arzneimittel dürfen wegen einer Kur weder abgesetzt '
                                                 'noch eigenmächtig angepasst werden. Änderungen gehören in '
                                                 'ärztliche Hand.'),
                                 'evidence_h': 'Wissenschaftliche Grenzen',
                                 'evidence': 'Für kommerzielle Detox- oder Reinigungsprogramme fehlen überzeugende '
                                             'Belege für die Entfernung angeblicher Giftstoffe. Kurzfristige '
                                             'Gewichtsveränderungen belegen keine Entgiftung und sind nicht '
                                             'automatisch dauerhaft. Eine medizinisch begründete '
                                             'Ernährungsintervention muss von allgemeinen Detox-Versprechen '
                                             'unterschieden werden.',
                                 'faqs': [('Entgiftet eine F.X. Mayr-Kur den Körper?',
                                           'Eine pauschale Entfernung nicht näher bezeichneter „Gifte“ ist '
                                           'wissenschaftlich nicht belegt. Der Körper besitzt eigene Stoffwechsel- '
                                           'und Ausscheidungsorgane.'),
                                          ('Ist Fasten für alle geeignet?',
                                           'Nein. Vorerkrankungen, Medikamente, Alter, Ernährungszustand und '
                                           'persönliche Risiken müssen berücksichtigt werden.'),
                                          ('Kann ich damit sicher abnehmen?',
                                           'Nein. Eine Gewichtsabnahme und deren Dauerhaftigkeit können nicht '
                                           'garantiert werden.'),
                                          ('Brauche ich einen Mikrobiom-Test?',
                                           'Nicht automatisch. Kommerzielle Stuhltests liefern häufig Werte ohne '
                                           'klare Behandlungskonsequenz. Ob eine Untersuchung sinnvoll ist, hängt '
                                           'von der konkreten Fragestellung ab.'),
                                          ('Wie lange dauert die Kur?',
                                           'Ohne bestätigtes Praxisangebot und individuelle medizinische Prüfung '
                                           'ist keine seriöse Zeitangabe möglich.')],
                                 'closing': 'Diese Informationen ersetzen keine Untersuchung, Diagnose oder '
                                            'persönliche Ernährungs- und Behandlungsempfehlung. Stark '
                                            'eingeschränkte Ernährung sollte bei gesundheitlichen Risiken nur '
                                            'ärztlich begleitet erfolgen.'},
     'hormonmedizin.html': {'nav': 'Hormon- & Stoffwechselmedizin',
                            'subtitle': 'Hormone und Stoffwechsel',
                            'card': 'Hormone wirken in Regelkreisen. Beurteilt wird das Zusammenspiel, nicht der '
                                    'Einzelwert.',
                            'title': 'Hormon- & Stoffwechselmedizin Baden-Baden | Dr. Muhle',
                            'desc': 'Hormon- und Stoffwechselmedizin in Baden-Baden: Regelkreise verstehen, '
                                    'Laborwerte im Zusammenhang beurteilen, bioidentische Hormone nur bei klarer '
                                    'Indikation.',
                            'h1': 'Hormon- und Stoffwechselmedizin in Baden-Baden',
                            'lede': 'Hormone werden im Zusammenhang beurteilt: mit Beschwerden, Lebensphase und '
                                    'Risiken. „Bioidentisch“ sagt nichts über Notwendigkeit oder Sicherheit.',
                            'kurz': [('Regelkreise statt Einzelwerte',
                                      'Schilddrüse, Nebenniere, Geschlechtshormone und Insulin wirken zusammen. '
                                      'Ein einzelner auffälliger Wert erlaubt selten eine Entscheidung.'),
                                     ('Was „bioidentisch“ bedeutet',
                                      'Bioidentische Hormone haben dieselbe Struktur wie körpereigene. '
                                      '„Bioidentisch“ oder „natürlich“ heißt nicht automatisch besser verträglich '
                                      'oder sicherer.'),
                                     ('Zulassung und Rezeptur',
                                      'Zugelassene Arzneimittel sind in einem geregelten Verfahren geprüft. '
                                      'Individuelle Rezepturen haben nicht automatisch dieselbe Datengrundlage.')],
                            'ablauf_h': 'Anamnese und geeignete Diagnostik',
                            'ablauf': [('Ärztliche Anamnese',
                                        'Besprochen werden Beschwerden, Zyklus oder Menopause, Vorerkrankungen, '
                                        'Operationen, familiäre Risiken, bisherige Hormonbehandlungen und alle '
                                        'Medikamente. Besonders wichtig sind Angaben zu Thrombosen sowie Brust-, '
                                        'Gebärmutter-, Leber- und Herz-Kreislauf-Erkrankungen.'),
                                       ('Diagnostische Einordnung',
                                        'Die notwendige Untersuchung richtet sich nach Beschwerden, Lebensphase '
                                        'und möglicher Indikation. Einzelne Laborwerte dürfen nicht isoliert '
                                        'behandelt werden. Messzeitpunkt, natürliche Schwankungen, Medikamente und '
                                        'klinische Beschwerden beeinflussen ihre Bedeutung.')],
                            'anwendung_h': 'Mögliche Anwendung nur bei medizinischer Indikation',
                            'anwendung': ['Eine Hormontherapie kann bei bestimmten, ärztlich diagnostizierten '
                                          'Beschwerden oder Hormonausfällen erwogen werden. Ob sie geeignet ist, '
                                          'hängt von Nutzen, Risiken, Alter, Zeitpunkt, Begleiterkrankungen und '
                                          'persönlichen Präferenzen ab.',
                                          'Es werden keine Wirkungen zur Verjüngung, sicheren Gewichtsabnahme, '
                                          'allgemeinen Leistungssteigerung oder Verbesserung der Sexualität '
                                          'versprochen.'],
                            'anwendung_note': ('Gemeinsame Entscheidung',
                                               'Behandlungsziel, Alternativen, Darreichungsform, niedrigste '
                                               'geeignete Dosis und Dauer gehören in ein persönliches ärztliches '
                                               'Gespräch. Diese Seite gibt keine individuelle Empfehlung.'),
                            'prep_h': 'Vor dem Termin und im Verlauf',
                            'prep': [('Zum ersten Termin mitbringen',
                                      ['Aktuelle Befunde, Arztbriefe und frühere Hormonlaborwerte.',
                                       'Vollständige Liste aller Medikamente und Nahrungsergänzungsmittel.',
                                       'Angaben zu Thrombosen, Krebserkrankungen und familiären Risiken.']),
                                     ('Verlaufskontrollen',
                                      ['Wirksamkeit, Beschwerden und Nebenwirkungen regelmäßig neu bewerten.',
                                       'Behandlungsziel und Dauer wiederholt überprüfen.',
                                       'Pauschale Testpakete ersetzen keine klinische Beurteilung.'])],
                            'risk_h': 'Mögliche Nebenwirkungen und Risiken',
                            'risks': [('Mögliche Beschwerden',
                                       'Je nach Hormon und Anwendung können unter anderem Blutungen, Brustspannen, '
                                       'Kopfschmerz, Hautreaktionen, Stimmungsschwankungen, '
                                       'Flüssigkeitseinlagerungen oder Übelkeit auftreten.'),
                                      ('Ernsthafte Risiken',
                                       'Abhängig von Präparat, Dosis, Darreichungsform und persönlichem '
                                       'Risikoprofil können etwa Thrombosen, Schlaganfall, '
                                       'Herz-Kreislauf-Ereignisse sowie Veränderungen des Brust- oder '
                                       'Gebärmutterkrebsrisikos relevant sein. Die Einordnung ist individuell.')],
                            'contra_h': 'Gegenanzeigen und besondere Vorsicht',
                            'contra': ['Eine Hormonbehandlung kann unter anderem bei bestimmten hormonabhängigen '
                                       'Krebserkrankungen, ungeklärten Blutungen, früheren Thrombosen, schweren '
                                       'Lebererkrankungen oder bestimmten Herz-Kreislauf-Risiken ungeeignet sein. '
                                       'Welche Gegenanzeigen gelten, hängt vom konkreten Hormon und der '
                                       'Anwendungsform ab.',
                                       'Neue starke Kopfschmerzen, einseitige Beinschwellung, Atemnot, '
                                       'Brustschmerz, neurologische Ausfälle oder ungewöhnlich starke Blutungen '
                                       'müssen rasch medizinisch abgeklärt werden.'],
                            'contra_note': ('Nicht selbst dosieren',
                                            'Hormone dürfen nicht eigenmächtig begonnen, kombiniert, erhöht, '
                                            'reduziert oder abgesetzt werden. Auch individuell hergestellte '
                                            'Rezepturen benötigen eine ärztliche Verordnung und Kontrolle.'),
                            'evidence_h': 'Wissenschaftliche Grenzen',
                            'evidence': 'Für zugelassene Hormontherapien existieren je nach Indikation Leitlinien '
                                        'und geprüfte Produktinformationen. Für individuell gemischte Rezepturen '
                                        'fehlen häufig vergleichbare Daten zu Wirksamkeit, Dosierungsgenauigkeit '
                                        'und Langzeitsicherheit. Der Begriff „bioidentisch“ ist deshalb kein '
                                        'eigener Qualitäts- oder Sicherheitsnachweis.',
                            'faqs': [('Sind bioidentische Hormone grundsätzlich sicherer?',
                                      'Nein. Sicherheit hängt von Wirkstoff, Dosis, Darreichungsform, '
                                      'Behandlungsdauer und persönlichem Risikoprofil ab.'),
                                     ('Reicht ein Hormontest für die Therapieentscheidung?',
                                      'Nein. Laborwerte sind nur ein Teil der Diagnostik und müssen zusammen mit '
                                      'Beschwerden, Lebensphase und medizinischen Risiken bewertet werden.'),
                                     ('Sind individuell hergestellte Rezepturen besser?',
                                      'Das lässt sich nicht pauschal sagen. Sie sind nicht automatisch wirksamer '
                                      'oder sicherer als zugelassene Arzneimittel und benötigen eine klare '
                                      'medizinische Begründung.'),
                                     ('Wie lange wird behandelt?',
                                      'Eine pauschale Dauer ist nicht seriös. Indikation, Nutzen und Risiken '
                                      'müssen regelmäßig neu beurteilt werden.')],
                            'closing': 'Diese Informationen ersetzen keine persönliche Untersuchung oder '
                                       'individuelle Therapieentscheidung. Eine Hormonbehandlung erfordert eine '
                                       'bestätigte medizinische Indikation, Aufklärung und regelmäßige '
                                       'Nutzen-Risiko-Abwägung.'},
     'schmerzmedizin.html': {'nav': 'Schmerzmedizin',
                             'subtitle': 'Schmerz verstehen',
                             'card': 'Sorgfältige Diagnostik, realistische Ziele und die Faktoren, die tatsächlich '
                                     'veränderbar sind.',
                             'title': 'Schmerzmedizin in Baden-Baden | Privatpraxis Dr. Muhle',
                             'desc': 'Ärztliche Schmerzmedizin in Baden-Baden: sorgfältige Diagnostik, '
                                     'biopsychosoziale Einordnung und realistische Ziele statt Heilsversprechen.',
                             'h1': 'Schmerzmedizin in Baden-Baden',
                             'lede': 'Schmerz hat viele mögliche Ursachen. Sorgfältige Diagnostik und realistische '
                                     'Ziele stehen vor jeder Behandlung.',
                             'kurz': [('Akut und chronisch',
                                       'Akuter Schmerz hat oft eine Warnfunktion. Chronischer Schmerz besteht über '
                                       'die erwartete Heilungszeit hinaus, häufig länger als drei Monate.'),
                                      ('Mehr als ein Befund',
                                       'Bei chronischen Schmerzen wirken Körper, Nervensystem, Schlaf, Bewegung '
                                       'und Belastung zusammen. Das heißt nicht, Beschwerden seien „nur '
                                       'psychisch“.'),
                                      ('Der funktionelle Blick',
                                       'Schlaf, Bewegungsmuster, Ernährung, Stoffwechsel und Medikamentenwirkungen '
                                       'werden einbezogen, soweit sie für das Beschwerdebild überprüfbar relevant '
                                       'sind.')],
                             'ablauf_h': 'Anamnese, Untersuchung und Diagnostik',
                             'ablauf': [('Ausführliches Gespräch',
                                         'Erfasst werden Ort, Stärke, Qualität, zeitlicher Verlauf, Auslöser, '
                                         'Begleitsymptome und Auswirkungen auf Schlaf, Alltag und Bewegung. '
                                         'Frühere Diagnosen, Behandlungen, Medikamente und deren Nutzen oder '
                                         'Nebenwirkungen gehören ebenfalls dazu.'),
                                        ('Körperliche Untersuchung',
                                         'Die Untersuchung richtet sich nach dem Beschwerdebild und kann '
                                         'Beweglichkeit, Kraft, Gefühl, Reflexe und weitere Organ- oder '
                                         'Funktionsbefunde einbeziehen. Labor, Bildgebung oder fachärztliche '
                                         'Diagnostik werden gezielt und nicht automatisch eingesetzt.')],
                             'anwendung_h': 'Mögliche Behandlungsbausteine',
                             'anwendung': ['Je nach gesicherter Diagnose können verständliche Aufklärung, '
                                           'angepasste Aktivität, Bewegungstherapie, Selbstmanagement, '
                                           'psychologische Verfahren sowie medikamentöse oder andere '
                                           'nichtmedikamentöse Maßnahmen erwogen werden. Nicht jeder Baustein ist '
                                           'für jede Person geeignet.',
                                           'Ergänzende Methoden dürfen notwendige Diagnostik und Behandlung nicht '
                                           'ersetzen. Die konkrete Auswahl muss gemeinsam, nachvollziehbar und '
                                           'unter Berücksichtigung von Risiken erfolgen.'],
                             'anwendung_note': ('Realistische Ziele',
                                                'Mögliche Ziele sind mehr Beweglichkeit, besserer Schlaf, sicherer '
                                                'Umgang mit Beschwerden und mehr Teilhabe am Alltag. Vollständige '
                                                'Schmerzfreiheit kann nicht garantiert werden.'),
                             'prep_h': 'Medikamentöse und nichtmedikamentöse Möglichkeiten',
                             'prep': [('Medikamentöse Behandlung',
                                       ['Arzneimittel können je nach Schmerzart zeitweise oder längerfristig '
                                        'sinnvoll sein.',
                                        'Nutzen, Nebenwirkungen, Wechselwirkungen und Abhängigkeitsrisiken werden '
                                        'regelmäßig geprüft.',
                                        'Mehr oder stärker ist nicht automatisch besser.']),
                                      ('Nichtmedikamentöse Behandlung',
                                       ['Aktivität, Physiotherapie, Entspannungs- und psychologische Verfahren '
                                        'können eine Rolle spielen.',
                                        'Eignung und Evidenz unterscheiden sich nach Beschwerdebild.',
                                        'Schlaf, Belastung und Alltagsstruktur werden mitbetrachtet.'])],
                             'risk_h': 'Risiken und Grenzen',
                             'risks': [('Risiken von Behandlungen',
                                        'Medikamente können Organfunktionen, Reaktionsfähigkeit und Abhängigkeit '
                                        'beeinflussen. Körperliche oder manuelle Verfahren können Beschwerden '
                                        'vorübergehend verstärken. Jede Maßnahme benötigt eine eigene Aufklärung.'),
                                       ('Grenzen der Schmerztherapie',
                                        'Chronische Schmerzen lassen sich häufig nicht mit einer einzigen Ursache '
                                        'oder Methode erklären. Bleibt der Nutzen aus oder entstehen neue '
                                        'Symptome, müssen Diagnose und Behandlungsplan neu geprüft werden.')],
                             'contra_h': 'Warnzeichen für dringende Abklärung',
                             'contra': ['Plötzlich stärkster Schmerz, Brustschmerz, Atemnot, Bewusstseinsstörung, '
                                        'neue Lähmung oder Sprachstörung, Taubheit im Schritt, Verlust der Blasen- '
                                        'oder Darmkontrolle, hohes Fieber, schwere Verletzung oder rasche '
                                        'Verschlechterung müssen sofort medizinisch abgeklärt werden.',
                                        'Auch neue Schmerzen bei bekannter Tumorerkrankung, ausgeprägtem '
                                        'Gewichtsverlust, Immunschwäche oder nächtlich zunehmenden Beschwerden '
                                        'benötigen eine zeitnahe ärztliche Einordnung.'],
                             'contra_note': ('Im Notfall 112',
                                             'Bei lebensbedrohlichen Symptomen rufen Sie 112. Verordnete '
                                             'Medikamente dürfen nicht selbstständig begonnen, erhöht, reduziert '
                                             'oder abgesetzt werden.'),
                             'evidence_h': 'Wissenschaftliche Orientierung',
                             'evidence': 'Leitlinien empfehlen bei chronischen Schmerzen meist eine individuelle, '
                                         'aktive und bei Bedarf fachübergreifende Behandlung. Die Evidenz hängt '
                                         'von Schmerzursache und Maßnahme ab. Ziele, Wirkung und Nebenwirkungen '
                                         'sollten regelmäßig überprüft werden.',
                             'faqs': [('Bedeutet chronischer Schmerz, dass weiterhin Gewebe geschädigt wird?',
                                       'Nicht immer. Schmerzintensität und Gewebeschaden können sich bei länger '
                                       'bestehenden Beschwerden voneinander lösen. Neue Warnzeichen müssen dennoch '
                                       'untersucht werden.'),
                                      ('Ist Bewegung bei Schmerzen gefährlich?',
                                       'Das hängt von Ursache und Situation ab. Nach ärztlicher Einordnung ist '
                                       'angepasste Aktivität bei vielen chronischen Beschwerden ein wichtiger '
                                       'Bestandteil, muss aber individuell dosiert werden.'),
                                      ('Kann Schmerzfreiheit garantiert werden?',
                                       'Nein. Realistische Ziele werden gemeinsam festgelegt und können auch '
                                       'Funktion, Schlaf und Alltag betreffen.'),
                                      ('Darf ich Schmerzmittel selbst reduzieren?',
                                       'Nein. Besonders länger eingenommene Medikamente müssen ärztlich überprüft '
                                       'und gegebenenfalls schrittweise angepasst werden.')],
                             'closing': 'Diese Seite stellt keine Diagnose und keine persönliche '
                                        'Behandlungsempfehlung dar. Neue, starke oder ungewöhnliche Schmerzen und '
                                        'neurologische Ausfälle benötigen eine zeitnahe oder notfallmäßige '
                                        'medizinische Abklärung.'},
     'osteopathie.html': {'nav': 'Osteopathie & manuelle Medizin',
                          'subtitle': 'Manuelle Medizin',
                          'card': 'Manuelle Untersuchung und Behandlung mit klarer Indikation und klaren '
                                  'Sicherheitsgrenzen.',
                          'title': 'Osteopathie & manuelle Medizin Baden-Baden | Dr. Muhle',
                          'desc': 'Ärztliche Osteopathie und manuelle Medizin in Baden-Baden: Untersuchung, '
                                  'Mobilisation und Chirotherapie mit klarer Indikation und Sicherheitsprüfung.',
                          'h1': 'Osteopathie und manuelle Medizin in Baden-Baden',
                          'lede': 'Manuelle Verfahren brauchen eine medizinische Einordnung, realistische Ziele '
                                  'und klare Sicherheitsgrenzen.',
                          'kurz': [('Was Osteopathie ist',
                                    'Manuelle Untersuchungs- und Behandlungsmethoden, mit denen Beweglichkeit und '
                                    'Gewebe beurteilt werden. Sie ersetzt keine notwendige Diagnostik.'),
                                   ('Manuelle Techniken',
                                    'Sanfte Mobilisation, Weichteil- und Dehntechniken oder gezielte Impulse, '
                                    'ausgewählt nach Diagnose und persönlichem Risiko. Ein Geräusch ist kein '
                                    'Erfolgsnachweis.'),
                                   ('Auch für Kinder',
                                    'Kinder brauchen eine altersgerechte Diagnose, Einwilligung und Technik. '
                                    'Kinderärztliche Vorsorge und Behandlung werden nicht ersetzt.')],
                          'ablauf_h': 'Vorgespräch, Untersuchung und Ablauf',
                          'ablauf': [('Ärztliches Vorgespräch und Untersuchung',
                                      'Besprochen werden Beginn und Verlauf der Beschwerden, Verletzungen, '
                                      'Operationen, Erkrankungen, Medikamente und vorhandene Befunde. Je nach '
                                      'Situation können Beweglichkeit, Kraft, Gefühl und weitere körperliche '
                                      'Befunde geprüft werden.'),
                                     ('Möglicher Behandlungsablauf',
                                      'Nach Aufklärung und Einwilligung wird eine passende manuelle Technik '
                                      'ausgewählt. Reaktion und Verträglichkeit werden beobachtet. Dauer, Umfang '
                                      'und Wiederholung lassen sich nicht pauschal festlegen.')],
                          'anwendung_h': 'Mögliche Anwendungsbereiche',
                          'anwendung': ['Manuelle Verfahren werden vor allem bei ausgewählten Beschwerden des '
                                        'Bewegungsapparats untersucht, etwa bei bestimmten Formen von Rücken- oder '
                                        'Nackenschmerz. Ob eine osteopathische Behandlung geeignet ist, hängt von '
                                        'Diagnose, Verlauf und individuellen Risiken ab.',
                                        'Für Wirkungen auf innere Erkrankungen oder allgemeine Gesundheitsprobleme '
                                        'gibt es keine pauschal belastbare Grundlage. Heilung oder sicherer '
                                        'Behandlungserfolg werden nicht versprochen.'],
                          'anwendung_note': ('Medizinische Grenze',
                                             'Osteopathie ersetzt keine notwendige Bildgebung, Labordiagnostik, '
                                             'fachärztliche Beurteilung oder Akutbehandlung.'),
                          'prep_h': 'Vorbereitung und Verhalten danach',
                          'prep': [('Vor dem Termin',
                                    ['Aktuelle Befunde, Diagnosen und Medikamente vollständig angeben.',
                                     'Unfälle, Operationen, Osteoporose, Blutungsrisiken und Gefäßerkrankungen '
                                     'mitteilen.',
                                     'Neue oder rasch zunehmende Beschwerden vorab ärztlich abklären lassen.']),
                                   ('Nach der Behandlung',
                                    ['Vorübergehende Beschwerden und deren Verlauf beobachten.',
                                     'Belastung entsprechend der persönlichen ärztlichen Empfehlung anpassen.',
                                     'Ungewöhnlich starke, anhaltende oder neurologische Symptome rasch abklären '
                                     'lassen.'])],
                          'risk_h': 'Nebenwirkungen und Risiken',
                          'risks': [('Vorübergehende Reaktionen',
                                     'Möglich sind Schmerzen, Druckempfindlichkeit, Steifigkeit, Kopfschmerz, '
                                     'Müdigkeit oder Schwindel.'),
                                    ('Seltene ernste Ereignisse',
                                     'Bei Wirbelsäulenmanipulation wurden selten neurologische, knöcherne oder '
                                     'gefäßbezogene Komplikationen beschrieben. Das persönliche Risiko muss vorab '
                                     'geprüft werden.')],
                          'contra_h': 'Gegenanzeigen und Warnzeichen',
                          'contra': ['Akute Verletzungen, Frakturen, schwere Osteoporose, Infektionen, '
                                     'Tumorerkrankungen im Behandlungsgebiet, erhöhte Blutungsrisiken oder '
                                     'bestimmte Gefäßerkrankungen können manuelle Techniken ausschließen oder '
                                     'verändern.',
                                     'Neue Lähmungen, Taubheit im Schritt, Verlust der Blasen- oder Darmkontrolle, '
                                     'Brustschmerz, Atemnot, Bewusstseinsstörung, hohes Fieber oder Beschwerden '
                                     'nach einem schweren Unfall müssen zuerst dringend medizinisch abgeklärt '
                                     'werden.'],
                          'contra_note': ('Osteopathie bei Kindern',
                                          'Kinder sind keine kleinen Erwachsenen. Diagnose, Einwilligung und '
                                          'manuelle Technik müssen altersgerecht sein. Für viele Anwendungen bei '
                                          'Kindern ist die Datenlage zu Wirksamkeit und Sicherheit begrenzt. '
                                          'Kinderärztliche Diagnostik, Vorsorge und notwendige Behandlung dürfen '
                                          'nicht ersetzt oder verzögert werden.'),
                          'evidence_h': 'Wissenschaftliche Evidenz und Grenzen',
                          'evidence': 'Die Evidenz unterscheidet sich nach Beschwerdebild und angewendeter '
                                      'Technik. Für einige muskuloskelettale Beschwerden gibt es Hinweise auf '
                                      'mögliche Vorteile. Viele weitergehende Erklärungen und '
                                      'Anwendungsversprechen sind nicht ausreichend belegt.',
                          'faqs': [('Ist Osteopathie für jede Art von Schmerz geeignet?',
                                    'Nein. Schmerzen haben unterschiedliche Ursachen. Erst die medizinische '
                                    'Einordnung entscheidet, ob eine manuelle Behandlung sinnvoll und vertretbar '
                                    'ist.'),
                                   ('Muss eine Behandlung knacken?',
                                    'Nein. Es gibt unterschiedliche manuelle Techniken. Ein Geräusch belegt keinen '
                                    'Behandlungserfolg.'),
                                   ('Wie viele Termine sind nötig?',
                                    'Eine pauschale Zahl ist nicht seriös. Diagnose, Verlauf und Reaktion müssen '
                                    'individuell bewertet werden.'),
                                   ('Kann Osteopathie eine Facharztbehandlung ersetzen?',
                                    'Nein. Erforderliche Diagnostik und Behandlung dürfen nicht verzögert oder '
                                    'ersetzt werden.')],
                          'closing': 'Diese Informationen ersetzen keine Untersuchung, Diagnose oder persönliche '
                                     'Behandlungsempfehlung. Bei akuten Warnzeichen ist sofort medizinische Hilfe '
                                     'erforderlich.'},
     'akupunktur-tcm.html': {'nav': 'Akupunktur & TCM',
                             'subtitle': 'Akupunktur ärztlich',
                             'card': 'Ein ärztlich eingeordnetes ergänzendes Verfahren mit offen benannten '
                                     'Grenzen.',
                             'title': 'Akupunktur & TCM in Baden-Baden | Privatpraxis Dr. Muhle',
                             'desc': 'Ärztliche Akupunktur und TCM in Baden-Baden als ergänzendes Verfahren: '
                                     'Ablauf, Anwendungsbereiche, Risiken und die wissenschaftliche Einordnung.',
                             'h1': 'Akupunktur und TCM in Baden-Baden',
                             'lede': 'Akupunktur kann bei ausgewählten Beschwerden ergänzend erwogen werden. '
                                     'Nutzen, Risiken und Grenzen werden vorab besprochen.',
                             'kurz': [('Was Akupunktur ist',
                                       'Feine, sterile Einmalnadeln an ausgewählten Körperstellen. Die genauen '
                                       'Wirkmechanismen sind nicht vollständig geklärt.'),
                                      ('Was TCM bedeutet',
                                       'Ein historisch gewachsenes Medizinsystem. Begriffe wie Qi oder Meridiane '
                                       'gehören zu seinem Erklärungsmodell, nicht zur bestätigten Anatomie.'),
                                      ('Ergänzend, nach Diagnostik',
                                       'Akupunktur kann innerhalb eines ärztlich begründeten Plans ergänzend '
                                       'erwogen werden: nach der Diagnostik, nie an ihrer Stelle.')],
                             'ablauf_h': 'Wie läuft ein Termin ab?',
                             'ablauf': [('Ärztliches Vorgespräch und Untersuchung',
                                         'Besprochen werden Beschwerden, Vorerkrankungen, Medikamente, frühere '
                                         'Behandlungen und vorhandene Befunde. Eine Untersuchung hilft zu klären, '
                                         'ob weitere Diagnostik notwendig ist und ob Akupunktur medizinisch '
                                         'vertretbar erscheint.'),
                                        ('Durchführung der Behandlung',
                                         'Nach Aufklärung und Einwilligung werden geeignete Punkte individuell '
                                         'ausgewählt. Fachgerechte Akupunktur verwendet sterile Einmalnadeln. '
                                         'Dauer und Häufigkeit werden nicht pauschal festgelegt.')],
                             'anwendung_h': 'Mögliche medizinische Anwendungsbereiche',
                             'anwendung': ['Für einige Formen chronischer Schmerzen, etwa bestimmte Rücken-, '
                                           'Nacken- oder Knieschmerzen, sowie für Spannungskopfschmerz und die '
                                           'Vorbeugung von Migräne gibt es Hinweise auf einen möglichen Nutzen. '
                                           'Stärke und Sicherheit der Evidenz unterscheiden sich je nach '
                                           'Beschwerdebild.',
                                           'Ob Akupunktur im Einzelfall sinnvoll ist, lässt sich erst nach '
                                           'medizinischer Einordnung beurteilen. Ein Behandlungserfolg kann nicht '
                                           'vorhergesagt oder garantiert werden.'],
                             'anwendung_note': ('Ergänzend, nicht ersetzend',
                                                'Akupunktur ersetzt keine notwendige leitliniengerechte Diagnostik '
                                                'oder Behandlung und darf diese nicht verzögern.'),
                             'prep_h': 'Vor und nach der Behandlung',
                             'prep': [('Vorbereitung auf den Termin',
                                       ['Aktuelle Diagnosen, Befunde und Medikamente vollständig angeben.',
                                        'Blutungsneigung, gerinnungshemmende Medikamente, Schwangerschaft, '
                                        'Infektionen oder Kreislaufprobleme mitteilen.',
                                        'Bei Unsicherheit zur persönlichen Vorbereitung vorab die Praxis fragen.']),
                                      ('Verhalten nach der Behandlung',
                                       ['Auf ungewöhnlich starke oder anhaltende Beschwerden achten.',
                                        'Bei Schwindel zunächst hinsetzen oder hinlegen und nicht sofort am '
                                        'Straßenverkehr teilnehmen.',
                                        'Bei Atemnot, Brustschmerz, Lähmungszeichen oder schwerem Krankheitsgefühl '
                                        'sofort medizinische Hilfe suchen.'])],
                             'risk_h': 'Mögliche Nebenwirkungen und Risiken',
                             'risks': [('Häufiger und meist vorübergehend',
                                        'Möglich sind Schmerzen an der Einstichstelle, kleine Blutungen, '
                                        'Blutergüsse, Müdigkeit, Schwindel oder Kreislaufreaktionen.'),
                                       ('Selten, aber ernst',
                                        'Bei unsachgemäßer Durchführung können Infektionen sowie Verletzungen von '
                                        'Nerven, Gefäßen oder Organen auftreten. Atemnot oder Brustschmerz nach '
                                        'einer Behandlung müssen sofort abgeklärt werden.')],
                             'contra_h': 'Gegenanzeigen und besondere Vorsicht',
                             'contra': ['Eine individuelle Nutzen-Risiko-Prüfung ist besonders wichtig bei '
                                        'Blutgerinnungsstörungen, gerinnungshemmenden Medikamenten, akuten '
                                        'Infektionen, Hautveränderungen im Behandlungsgebiet, Schwangerschaft, '
                                        'ausgeprägter Kreislaufinstabilität oder schweren Grunderkrankungen.',
                                        'Akute Warnzeichen, rasch zunehmende Beschwerden oder neue neurologische '
                                        'Ausfälle gehören in die sofortige medizinische Abklärung.'],
                             'contra_note': ('Im Notfall',
                                             'Bei lebensbedrohlichen Beschwerden rufen Sie 112. Für dringende, '
                                             'nicht lebensbedrohliche Beschwerden ist der ärztliche '
                                             'Bereitschaftsdienst unter 116117 erreichbar.'),
                             'evidence_h': 'Wissenschaftliche Grenzen',
                             'evidence': 'Studien zeigen je nach Erkrankung unterschiedliche Ergebnisse. Im '
                                         'Vergleich mit Scheinakupunktur sind die Unterschiede teilweise klein. '
                                         'Daraus lässt sich weder eine allgemeine Wirksamkeit noch ein sicherer '
                                         'persönlicher Nutzen ableiten. Traditionelle TCM-Konzepte sind nicht mit '
                                         'naturwissenschaftlich bestätigten Wirkmechanismen gleichzusetzen.',
                             'faqs': [('Ist Akupunktur für jede Art von Schmerz geeignet?',
                                       'Nein. Schmerzen können unterschiedliche Ursachen haben. Vor einer '
                                       'ergänzenden Behandlung müssen Diagnose, Warnzeichen und mögliche '
                                       'Alternativen berücksichtigt werden.'),
                                      ('Hilft Akupunktur garantiert?',
                                       'Nein. Für ausgewählte Beschwerden gibt es Hinweise auf einen möglichen '
                                       'Nutzen, aber keine Erfolgsgarantie.'),
                                      ('Wie viele Termine sind nötig?',
                                       'Eine pauschale Zahl ist ohne persönliche Beurteilung nicht seriös. Umfang '
                                       'und Verlauf werden individuell besprochen.'),
                                      ('Darf ich Medikamente absetzen?',
                                       'Nein. Verordnete Medikamente dürfen nicht eigenständig verändert oder '
                                       'abgesetzt werden.')],
                             'closing': 'Diese Informationen dienen der allgemeinen Orientierung. Sie ersetzen '
                                        'keine ärztliche Untersuchung, Diagnose oder individuelle '
                                        'Behandlungsempfehlung. Bei neuen, starken oder unklaren Beschwerden ist '
                                        'eine persönliche medizinische Abklärung erforderlich.'},
     'integrative-onkologie.html': {'nav': 'Integrative Onkologie',
                                    'subtitle': 'Begleitung in der Onkologie',
                                    'card': 'Ergänzende Begleitung während und nach einer Krebserkrankung, '
                                            'abgestimmt mit der Onkologie.',
                                    'title': 'Integrative Onkologie in Baden-Baden | Dr. Muhle',
                                    'desc': 'Ergänzende ärztliche Begleitung bei Krebs in Baden-Baden: '
                                            'Lebensqualität, Ernährung und Sicherheitsprüfung, stets abgestimmt '
                                            'mit dem onkologischen Team.',
                                    'h1': 'Integrative Onkologie in Baden-Baden',
                                    'lede': 'Ergänzende Begleitung nimmt Beschwerden und Lebensqualität in den '
                                            'Blick. Sie ist nie eine Alternative zur onkologischen Behandlung.',
                                    'kurz': [('Ergänzende Begleitung',
                                              'Mögliche Ziele sind der Umgang mit Beschwerden, Unterstützung im '
                                              'Alltag und Lebensqualität, abhängig von Krebsart und '
                                              'Therapiephase.'),
                                             ('Keine Alternative',
                                              'Verfahren, die eine wirksame onkologische Behandlung ersetzen '
                                              'sollen, können Chancen verschlechtern. Heilung oder '
                                              'Tumorverkleinerung werden nicht versprochen.'),
                                             ('Abgestimmt mit der Onkologie',
                                              'Jede ergänzende Maßnahme, auch frei verkäufliche Produkte und hoch '
                                              'dosierte Vitamine, wird vorab mit dem onkologischen Team '
                                              'abgestimmt.')],
                                    'ablauf_h': 'Abstimmung und ärztliche Einordnung',
                                    'ablauf': [('Onkologische Behandlung bleibt maßgeblich',
                                                'Diagnose, Therapieplan und Verlaufskontrollen gehören in die '
                                                'Hände des behandelnden onkologischen Teams. Befunde, Medikamente, '
                                                'Bestrahlung, Operationen und aktuelle Beschwerden müssen für eine '
                                                'ergänzende Beratung bekannt sein.'),
                                               ('Gemeinsame Sicherheitsprüfung',
                                                'Jede ergänzende Maßnahme sollte vor Beginn mit der behandelnden '
                                                'Onkologie abgestimmt werden. Das gilt auch für frei verkäufliche '
                                                'Produkte, pflanzliche Mittel, hoch dosierte Vitamine und '
                                                'besondere Ernährungsformen.')],
                                    'anwendung_h': 'Mögliche unterstützende Ziele',
                                    'anwendung': ['Je nach Situation können unterstützende Maßnahmen darauf '
                                                  'ausgerichtet sein, Symptome und Nebenwirkungen besser '
                                                  'einzuordnen, Bewegung und Ernährung passend zu gestalten oder '
                                                  'den Umgang mit Belastungen zu unterstützen.',
                                                  'Solche Ziele betreffen unterstützende Versorgung und '
                                                  'Lebensqualität. Sie erlauben keine Aussage über Tumorwachstum, '
                                                  'Heilung oder Überlebenszeit.'],
                                    'anwendung_note': ('Individuelle Entscheidung',
                                                       'Auch eine gut gemeinte ergänzende Maßnahme kann ungeeignet '
                                                       'sein. Nutzen, Risiken, Aufwand und mögliche '
                                                       'Wechselwirkungen müssen für die konkrete Situation '
                                                       'abgewogen werden.'),
                                    'prep_h': 'Zum Gespräch mitbringen',
                                    'prep': [('Unterlagen',
                                              ['Aktuelle Arztbriefe und den onkologischen Therapieplan.',
                                               'Vollständige Medikamentenliste inklusive Bedarfsmedikation.',
                                               'Liste aller Nahrungsergänzungsmittel und Pflanzenprodukte.']),
                                             ('Fragen, die helfen',
                                              ['Welche Beschwerden belasten im Alltag am meisten?',
                                               'Welche Ziele sind realistisch und persönlich wichtig?',
                                               'Welche Maßnahmen sind mit dem onkologischen Team bereits '
                                               'besprochen?'])],
                                    'risk_h': 'Wechselwirkungen und besondere Risiken',
                                    'risks': [('Krebsmedikamente und andere Therapien',
                                               'Pflanzenstoffe, Nahrungsergänzungsmittel oder hohe Vitaminmengen '
                                               'können Aufnahme, Abbau oder Wirkung von Krebsmedikamenten '
                                               'beeinflussen. Manche Produkte können auch Blutungsrisiken, '
                                               'Leberwerte oder die Wirkung einer Bestrahlung verändern.'),
                                              ('„Natürlich“ bedeutet nicht risikofrei',
                                               'Zusammensetzung und Dosierung können schwanken. Verunreinigungen, '
                                               'Nebenwirkungen und Wechselwirkungen sind möglich. Ein Produkt ist '
                                               'nicht allein deshalb sicher, weil es pflanzlich oder frei '
                                               'verkäuflich ist.')],
                                    'contra_h': 'Sicherheitsgrenzen und Warnzeichen',
                                    'contra': ['Eine ergänzende Maßnahme kann bei Organfunktionsstörungen, '
                                               'Blutbildveränderungen, erhöhter Blutungsgefahr, Infektionen oder '
                                               'rund um Operationen ungeeignet sein. Die onkologische Einschätzung '
                                               'hat Vorrang.',
                                               'Fieber während einer Krebsbehandlung, Atemnot, Brustschmerz, '
                                               'Bewusstseinsstörung, starke Blutung, neue Lähmung, ausgeprägte '
                                               'Schwäche oder eine rasche Verschlechterung erfordern unverzügliche '
                                               'medizinische Hilfe.'],
                                    'contra_note': ('Krebstherapie nie eigenmächtig ändern',
                                                    'Eine verordnete Operation, Bestrahlung oder medikamentöse '
                                                    'Krebstherapie darf nicht wegen eines ergänzenden Verfahrens '
                                                    'abgesetzt, verschoben oder verändert werden. Bei Notfällen '
                                                    'gilt 112.'),
                                    'evidence_h': 'Wissenschaftliche Evidenz und Grenzen',
                                    'evidence': 'Die Datenlage unterscheidet sich je nach Verfahren und '
                                                'Behandlungsziel erheblich. Für einzelne unterstützende Maßnahmen '
                                                'können Empfehlungen oder Hinweise bestehen. Daraus folgt keine '
                                                'allgemeine Wirksamkeit gegen Krebs. Aussagen müssen immer auf die '
                                                'konkrete Maßnahme, Erkrankung und Therapiephase bezogen werden.',
                                    'faqs': [('Kann die Begleitung meine Krebstherapie ersetzen?',
                                              'Nein. Sie darf eine notwendige onkologische Diagnostik oder '
                                              'Behandlung weder ersetzen noch verzögern.'),
                                             ('Sind Nahrungsergänzungsmittel während der Therapie unbedenklich?',
                                              'Nein. Auch frei verkäufliche Produkte können Neben- und '
                                              'Wechselwirkungen haben. Das onkologische Team sollte sie vorab '
                                              'prüfen.'),
                                             ('Wird mein Immunsystem dadurch gegen den Tumor aktiviert?',
                                              'Eine solche pauschale Wirkung darf nicht behauptet werden. Das '
                                              'Immunsystem und moderne Krebstherapien sind komplex; belastbare '
                                              'Aussagen müssen sich auf eine konkrete, geprüfte Maßnahme '
                                              'beziehen.'),
                                             ('Was soll ich zum Gespräch mitbringen?',
                                              'Aktuelle Arztbriefe, Therapieplan, Medikamentenliste sowie eine '
                                              'Liste aller Nahrungsergänzungsmittel und Pflanzenprodukte helfen '
                                              'bei der Sicherheitsprüfung.')],
                                    'closing': 'Diese Informationen sind keine individuelle Krebsberatung. Die '
                                               'ergänzende Begleitung ersetzt oder verzögert niemals eine '
                                               'notwendige onkologische Diagnostik oder leitliniengerechte '
                                               'Behandlung. Alle Maßnahmen müssen mit der behandelnden Onkologie '
                                               'abgestimmt werden.'}},

    # ----------------------------------------------------------------------
    # NUR DEUTSCH: Rechtstexte (bleiben in allen Sprachfassungen deutsch)
    # ----------------------------------------------------------------------
    'DE_ONLY_vorlage': ('<p class="legal-note">Diese Seite ist eine Vorlage. Sie wird vor dem Livegang juristisch geprüft und an die '
     'tatsächlichen Verhältnisse der Praxis angepasst.</p>'),
    'DE_ONLY_impressum_lede': 'Anbieterkennzeichnung und berufsrechtliche Angaben.',
    'DE_ONLY_datenschutz_lede': 'Welche Daten die Website verarbeitet, und wann nicht.',
    'DE_ONLY_haftung_lede': 'Medizinischer Hinweis und Haftung.',
    'DE_ONLY_impressum': """%s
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
<p>Die Praxis ist nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>""",
    'DE_ONLY_datenschutz': """%s
<h2>Verantwortliche Stelle</h2>
<p>%s<br>Telefon %s · E-Mail %s</p>
<p>Datenschutzbeauftragte Person: %s</p>

<h2>Das Wichtigste vorab</h2>
<ul>
  <li>Diese Website setzt keine Cookies und nutzt kein Tracking und keine Analyse-Werkzeuge.</li>
  <li>Schriften, Skripte, Bilder und Videos werden ausschließlich von dieser Website geladen.</li>
  <li>Google Maps öffnet sich erst, wenn Sie dem externen Link folgen. Beim Nutzen des Praxis-Assistenten kann der Praxis-Server Ihre Nachrichten an Anthropic weiterleiten.</li>
</ul>

<h2>Hosting und Server-Logfiles</h2>
<p>Die Website wird bei %s gehostet. Beim Aufruf verarbeitet der Server technisch notwendige Daten: IP-Adresse, Datum und Uhrzeit, aufgerufene Adresse, übertragene Datenmenge, Referrer und Browserkennung. Zweck ist die sichere Auslieferung der Website; Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Die Logfiles werden nach %s gelöscht.</p>
<p>Mit dem Hoster besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO: %s</p>

<h2>Speicherung im Browser (Sitzungsspeicher)</h2>
<p>Die Website legt im Sitzungsspeicher Ihres Browsers (sessionStorage) zwei Einträge ab: <code>hm-intro-video</code> merkt sich, ob das Logo-Intro bereits gezeigt wurde; <code>hm-hero-modus</code> merkt sich, welchen Bereich der Startseite Sie gewählt haben. Es werden keine personenbezogenen Daten gespeichert und nichts an den Server übertragen. Beide Einträge werden gelöscht, wenn Sie den Browser-Tab schließen. Rechtsgrundlage ist § 25 Abs. 2 Nr. 2 TDDDG.</p>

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

<h2 id="maps">Externer Link zu Google Maps</h2>
<p>Auf der Kontaktseite führt ein externer Link zu Google Maps (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland). Erst beim Öffnen des Links verbindet sich Ihr Browser mit Google. Dabei wird unter anderem Ihre IP-Adresse übertragen; eine Übermittlung in die USA ist möglich. Dort gelten die Datenschutzhinweise des Anbieters.</p>

<h2 id="termin">Terminbuchung</h2>
<p>Termine können telefonisch, per E-Mail oder über den Praxis-Assistenten angefragt werden. Die Schaltflächen zur Online-Terminbuchung führen zu einem externen Anbieter: %s</p>

<h2>Externe Links</h2>
<p>Die Website verlinkt auf Quellen wie Fachgesellschaften und Leitlinien. Erst wenn Sie einem Link folgen, verlassen Sie diese Website; dort gelten die Datenschutzhinweise des jeweiligen Anbieters.</p>

<h2>Ärztliche Schweigepflicht</h2>
<p>Alle Angaben, die Sie der Praxis anvertrauen, unterliegen zusätzlich der ärztlichen Schweigepflicht (§ 203 StGB).</p>

<h2>Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch (Art. 21) sowie das Recht, erteilte Einwilligungen zu widerrufen (Art. 7 Abs. 3). Gesetzliche Aufbewahrungspflichten für Behandlungsunterlagen bleiben unberührt.</p>
<p>Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren, etwa beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit Baden-Württemberg (%s).</p>

<h2>Stand</h2>
<p>%s</p>""",
    'DE_ONLY_haftung': """<h2>Medizinischer Hinweis</h2>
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
<p>Texte, Bilder, Logo und Gestaltung dieser Website unterliegen dem Urheberrecht. Eine Verwendung außerhalb der Grenzen des Urheberrechts bedarf der Zustimmung. Die Formulare im Bereich Flugmedizin stammen von %s.</p>""",
    'kontakt.sprachen_platzhalter': 'Sprachen in der Sprechstunde',
    'kontakt.barriere_platzhalter': 'Zugang, Stockwerk, Aufzug – bitte ergänzen',
    'bild.platzhalter': 'Bildplatzhalter: {motiv}',
    'team.name_platzhalter': 'Name der Mitarbeiterin',
    'team.rolle_platzhalter': 'Funktion, z. B. Empfang und Terminplanung',
    'flug.ame_platzhalter': 'Anerkennungsnummer und Umfang',
    'flug.datum_platzhalter': 'MM/JJJJ',
    'quellen.ernaehrungsmedizin.html': ('NCCIH: Detoxes and cleanses', 'DGE: Entgiftungsdiäten'),
    'quellen.hormonmedizin.html': ('AWMF: S3-Leitlinie Peri- und Postmenopause', 'ACOG: Compounded bioidentical hormone therapy', 'NICE: Menopause recommendations'),
    'quellen.schmerzmedizin.html': ('AWMF und DEGAM: Chronischer Schmerz', 'NICE: Chronic pain recommendations', 'WHO: Chronic pain'),
    'quellen.osteopathie.html': ('NCCIH: Spinal manipulation and safety', 'NCCIH: Complementary approaches for children'),
    'quellen.akupunktur-tcm.html': ('NCCIH: Acupuncture effectiveness and safety', 'NCCIH: Traditional Chinese Medicine'),
    'quellen.integrative-onkologie.html': ('Krebsinformationsdienst: Komplementäre und alternative Krebsmedizin', 'Leitlinienprogramm Onkologie: Komplementärmedizin', 'Krebsinformationsdienst: Nahrungsergänzungsmittel bei Krebs'),
}
