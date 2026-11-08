# -*- coding: utf-8 -*-
"""Inhalte: Schwerpunkte, Leistungsspektrum, Systeme, FAQ.
Übernommen aus praxis-neu/_quellcode/data.py (HWG-geprüfte Fassung),
Rechtschreibung auf ß umgestellt. Gestraffte Kurzfassungen in KURZ unten."""

# --------------------------------------------------------------------------- #
#  Die sieben Systeme der funktionellen Medizin
# --------------------------------------------------------------------------- #
SYSTEME = [
    ("Assimilation", "Verdauung, Aufnahme, Mikrobiom",
     "Was der Körper aufnimmt und verwertet, entscheidet mit über alles Weitere."),
    ("Energie", "Zellstoffwechsel, Belastbarkeit, Erschöpfung",
     "Anhaltende Erschöpfung ist ein Symptom, keine Diagnose."),
    ("Abwehr & Entzündung", "Immunsystem, stille Entzündung, Allergie",
     "Entzündung ist eine sinnvolle Reaktion, bis sie bleibt."),
    ("Biotransformation", "Leber, Nieren, Ausscheidung, Umwelt",
     "Leber und Nieren verarbeiten und scheiden selbst aus. Die Frage ist, was sie dabei stört."),
    ("Kommunikation", "Hormone, Botenstoffe, Regelkreise",
     "Hormone wirken in Regelkreisen, nie als Einzelwert."),
    ("Transport", "Herz, Kreislauf, Gefäße, Lymphe",
     "Blutdruck, Lipide und Blutzucker bleiben die Basis jeder Beurteilung."),
    ("Struktur & Psyche", "Bewegungsapparat, Schlaf, Stress",
     "Körper, Schlaf und Belastung lassen sich nicht getrennt behandeln."),
]

# --------------------------------------------------------------------------- #
#  Prinzipien
# --------------------------------------------------------------------------- #
PRINZIPIEN = [
    ("Ursache vor Symptom", "Ein Symptom ist ein Hinweis, keine Erklärung."),
    ("System vor Organ", "Beschwerden halten sich selten an Fachgebietsgrenzen."),
    ("Zeit vor Takt", "Die ausführliche Vorgeschichte ist der wichtigste Befund."),
    ("Messen vor Vermuten", "Diagnostik wird begründet ausgewählt, nicht als Paket."),
    ("Ergänzen statt ersetzen", "Leitliniengerechte Medizin bleibt vorrangig."),
    ("Beteiligung statt Verordnung", "Ziele werden gemeinsam festgelegt und überprüft."),
]

# --------------------------------------------------------------------------- #
#  Ablauf
# --------------------------------------------------------------------------- #
ABLAUF = [
    ("Erstgespräch",
     "Verlauf, Vorgeschichte, Medikamente und vorhandene Befunde, ausführlich und in Ruhe.",
     ["Zeitachse", "Vorbefunde", "Medikamente", "Ziele"]),
    ("Untersuchung und Diagnostik",
     "Untersuchung nach Beschwerdebild, Labor und weitere Abklärung nur mit klarer Fragestellung.",
     ["Untersuchung", "Begründetes Labor", "Warnzeichen ausschließen"]),
    ("Befundbesprechung",
     "Was die Ergebnisse zeigen, was sie nicht zeigen und wie sicher die Aussage ist.",
     ["Befunde im Kontext", "Offene Fragen"]),
    ("Behandlungsplan",
     "Wenige, überprüfbare Schritte, mit Nutzen, Risiken und Alternativen vorab besprochen.",
     ["Klare Schritte", "Nutzen-Risiko", "Alltagstauglich"]),
    ("Verlauf",
     "Wirkung und Ziel werden regelmäßig neu bewertet, notfalls auch die Diagnose.",
     ["Kontrolle", "Anpassung"]),
]

# --------------------------------------------------------------------------- #
#  Sechs Schwerpunkte (Detailseiten)
# --------------------------------------------------------------------------- #
SERVICES = [
    # ------------------------------------------------------------------ 1 ---
    dict(
        slug="ernaehrungsmedizin.html",
        nav="Ernährungs- & Mayr-Medizin",
        short="Assimilation",
        photo="mayr",
        photo2="ernaehrung",
        card="Ernährung, Verdauung und Mikrobiom als eigenes System: ärztlich begleitet, ohne Entgiftungsversprechen.",
        subtitle="Ernährung und Verdauung",
        title="Ernährungs- & Mayr-Medizin in Baden-Baden | Dr. Muhle",
        desc="Ärztlich begleitete Ernährungs- und F.X. Mayr-Medizin in Baden-Baden: Verdauung, Mikrobiom und Nährstoffe funktionell einordnen, ohne Detox-Versprechen.",
        keywords="Ernährungsmedizin Baden-Baden, F.X. Mayr Kur, funktionelle Medizin Darm, "
                 "Mikrobiom, Ernährungstherapie Privatpraxis",
        eyebrow="Ernährung & Verdauung",
        h1="Ernährungs- und Mayr-Medizin in Baden-Baden",
        lede="Eine ärztliche Begleitung ordnet Ernährung, Verdauung und persönliche Risiken ein. Eine garantierte Entgiftung oder Gewichtsabnahme lässt sich daraus nicht ableiten.",
        intro=[
            ("Der funktionelle Blick auf die Verdauung",
             "Funktionelle Medizin betrachtet die Verdauung als Kette: Essverhalten, "
             "Kauen, Magensäure, Enzyme, Gallefluss, Schleimhaut, Mikrobiom und "
             "Ausscheidung. Störungen an einer Stelle können sich weiter oben oder "
             "weiter unten bemerkbar machen. Diese Betrachtung ersetzt keine Diagnose, "
             "sie hilft, gezielter zu fragen, welche Abklärung sinnvoll ist."),
            ("Was bedeutet „Detox“?",
             "„Detox“ ist kein einheitlich definierter medizinischer Behandlungsbegriff. "
             "Häufig werden damit Fasten, eine eingeschränkte Lebensmittelauswahl oder "
             "andere Ernährungsprogramme bezeichnet. Für die Behauptung, solche Programme "
             "entfernten pauschal nicht näher benannte „Gifte“, gibt es keine belastbare "
             "wissenschaftliche Grundlage."),
            ("Was ist eine F.X. Mayr-Kur?",
             "Das historische Konzept nach Franz Xaver Mayr richtet den Blick auf "
             "Essverhalten, Verdauung und eine zeitweise angepasste Ernährung. Welche "
             "Elemente medizinisch sinnvoll und verträglich sind, muss individuell geprüft "
             "werden. Der Begriff allein beschreibt noch keinen verbindlichen oder "
             "nachgewiesen wirksamen Therapieplan."),
        ],
        confirm="Konkrete Bestandteile, Zielgruppe, Diagnostik, Dauer, Vorbereitung und "
                "Nachsorge des tatsächlichen Praxisangebots sind noch ärztlich zu bestätigen. "
                "Hier werden deshalb keine Kurprogramme oder Zeitangaben genannt.",
        ablauf_h="Ärztliche Untersuchung und möglicher Ablauf",
        ablauf=[
            ("Vorgespräch und Untersuchung",
             "Vor einer stark veränderten Ernährung sollten Beschwerden, Vorerkrankungen, "
             "Gewichtsentwicklung, Essverhalten, Medikamente und vorhandene Befunde besprochen "
             "werden. Je nach Situation kann weitere Diagnostik erforderlich sein."),
            ("Individuelle Planung",
             "Erst nach der medizinischen Einordnung kann entschieden werden, ob und in "
             "welcher Form eine Ernährungsumstellung vertretbar ist. Verlauf und Verträglichkeit "
             "müssen beobachtet werden. Ein pauschales Vorgehen ist nicht für alle Menschen geeignet."),
        ],
        anwendung_h="Rolle von Ernährung und Verdauung",
        anwendung=[
            "Eine ausgewogene Ernährung, ausreichende Flüssigkeitszufuhr und ein angepasstes "
            "Essverhalten können die Gesundheit unterstützen. Beschwerden des Verdauungssystems "
            "können jedoch viele Ursachen haben und benötigen bei anhaltendem oder ungewöhnlichem "
            "Verlauf eine medizinische Abklärung.",
            "Der Körper verfügt vor allem über Leber, Nieren, Lunge und Darm über eigene "
            "Stoffwechsel- und Ausscheidungsprozesse. Eine Ernährungskur kann diese Organe nicht "
            "pauschal „reinigen“ und ersetzt keine Behandlung einer Organerkrankung.",
        ],
        anwendung_note=("Realistische Einordnung",
                        "Es gibt weder eine Garantie auf Gewichtsverlust noch auf eine Besserung "
                        "chronischer Beschwerden. Ziele und Risiken müssen individuell besprochen werden."),
        prep_h="Vorbereitung und Nachsorge",
        prep=[
            ("Vor einer Ernährungsumstellung", [
                "Vorerkrankungen, Schwangerschaft, Essstörungen und frühere Kreislaufprobleme angeben.",
                "Alle Medikamente und Nahrungsergänzungsmittel vollständig nennen.",
                "Bei Diabetes oder Erkrankungen von Leber, Nieren oder Herz vorab ärztlichen Rat einholen.",
            ]),
            ("Im Verlauf und danach", [
                "Ausreichendes Trinken und die vereinbarte Nährstoffzufuhr beachten.",
                "Beschwerden und Kreislaufreaktionen beobachten und melden.",
                "Eine eingeschränkte Ernährung nicht ohne Rücksprache verlängern oder verschärfen.",
            ]),
        ],
        risk_h="Mögliche Risiken",
        risks=[
            ("Fasten und eingeschränkte Ernährung",
             "Möglich sind Hunger, Kopfschmerz, Schwäche, Schwindel, Konzentrationsprobleme, "
             "Muskelabbau, Verstopfung oder Durchfall. Eine unzureichende Nährstoffzufuhr kann "
             "gesundheitlich relevant werden."),
            ("Kreislauf, Elektrolyte und Medikamente",
             "Flüssigkeits- und Elektrolytverschiebungen können den Kreislauf belasten. Veränderte "
             "Nahrungsaufnahme und Gewichtsentwicklung können die Wirkung oder Dosierung von "
             "Medikamenten beeinflussen, besonders bei Diabetes oder Blutdruckerkrankungen."),
        ],
        contra_h="Gegenanzeigen und besondere Vorsicht",
        contra=[
            "Strenges Fasten oder stark eingeschränkte Ernährung kann unter anderem bei "
            "Schwangerschaft und Stillzeit, im Kindes- und Jugendalter, bei Essstörungen, "
            "Untergewicht, Gebrechlichkeit sowie bestimmten Stoffwechsel-, Leber-, Nieren- oder "
            "Herzerkrankungen ungeeignet sein.",
            "Ohnmacht, Verwirrtheit, anhaltendes Erbrechen, starke Schwäche, Herzrhythmusstörungen, "
            "Brustschmerz oder ausgeprägte Austrocknung erfordern eine rasche medizinische Abklärung.",
        ],
        contra_note=("Medikamente nicht selbst ändern",
                     "Verordnete Arzneimittel dürfen wegen einer Kur weder abgesetzt noch "
                     "eigenmächtig angepasst werden. Änderungen gehören in ärztliche Hand."),
        evidence_h="Wissenschaftliche Grenzen",
        evidence="Für kommerzielle Detox- oder Reinigungsprogramme fehlen überzeugende Belege für "
                 "die Entfernung angeblicher Giftstoffe. Kurzfristige Gewichtsveränderungen belegen "
                 "keine Entgiftung und sind nicht automatisch dauerhaft. Eine medizinisch begründete "
                 "Ernährungsintervention muss von allgemeinen Detox-Versprechen unterschieden werden.",
        sources=[("NCCIH: Detoxes and cleanses", "https://www.nccih.nih.gov/health/detoxes-and-cleanses"),
                 ("DGE: Entgiftungsdiäten", "https://www.dge.de/")],
        faqs=[
            ("Entgiftet eine F.X. Mayr-Kur den Körper?",
             "Eine pauschale Entfernung nicht näher bezeichneter „Gifte“ ist wissenschaftlich nicht "
             "belegt. Der Körper besitzt eigene Stoffwechsel- und Ausscheidungsorgane."),
            ("Ist Fasten für alle geeignet?",
             "Nein. Vorerkrankungen, Medikamente, Alter, Ernährungszustand und persönliche Risiken "
             "müssen berücksichtigt werden."),
            ("Kann ich damit sicher abnehmen?",
             "Nein. Eine Gewichtsabnahme und deren Dauerhaftigkeit können nicht garantiert werden."),
            ("Brauche ich einen Mikrobiom-Test?",
             "Nicht automatisch. Kommerzielle Stuhltests liefern häufig Werte ohne klare "
             "Behandlungskonsequenz. Ob eine Untersuchung sinnvoll ist, hängt von der konkreten "
             "Fragestellung ab."),
            ("Wie lange dauert die Kur?",
             "Ohne bestätigtes Praxisangebot und individuelle medizinische Prüfung ist keine "
             "seriöse Zeitangabe möglich."),
        ],
        closing="Diese Informationen ersetzen keine Untersuchung, Diagnose oder persönliche "
                "Ernährungs- und Behandlungsempfehlung. Stark eingeschränkte Ernährung sollte bei "
                "gesundheitlichen Risiken nur ärztlich begleitet erfolgen. Die medizinischen Inhalte "
                "müssen vor der Veröffentlichung durch die Praxisinhaberin geprüft und freigegeben werden.",
    ),

    # ------------------------------------------------------------------ 2 ---
    dict(
        slug="hormonmedizin.html",
        nav="Hormon- & Stoffwechselmedizin",
        short="Kommunikation",
        photo="hormone",
        photo2="labor",
        card="Hormone wirken in Regelkreisen. Beurteilt wird das Zusammenspiel, nicht der Einzelwert.",
        subtitle="Hormone und Stoffwechsel",
        title="Hormon- & Stoffwechselmedizin Baden-Baden | Dr. Muhle",
        desc="Hormon- und Stoffwechselmedizin in Baden-Baden: Regelkreise verstehen, Laborwerte im Zusammenhang beurteilen, bioidentische Hormone nur bei klarer Indikation.",
        keywords="Hormontherapie Baden-Baden, bioidentische Hormone, Wechseljahre Privatpraxis, "
                 "Schilddrüse, funktionelle Medizin Hormone",
        eyebrow="Hormone & Stoffwechsel",
        h1="Hormon- und Stoffwechselmedizin in Baden-Baden",
        lede="Hormone werden im Zusammenhang beurteilt: mit Beschwerden, Lebensphase und Risiken. „Bioidentisch“ sagt nichts über Notwendigkeit oder Sicherheit.",
        intro=[
            ("Regelkreise statt Einzelwerte",
             "Schilddrüse, Nebenniere, Geschlechtshormone, Insulin und Stoffwechsel stehen "
             "in Wechselwirkung. Ein einzelner auffälliger Wert erlaubt selten eine "
             "Entscheidung. Messzeitpunkt, natürliche Schwankungen, Medikamente und "
             "klinische Beschwerden beeinflussen seine Bedeutung."),
            ("Was sind bioidentische Hormone?",
             "Bioidentische Hormone besitzen dieselbe molekulare Struktur wie entsprechende "
             "Hormone des menschlichen Körpers. Sie können Bestandteil zugelassener Arzneimittel "
             "oder individuell hergestellter Rezepturen sein. „Bioidentisch“ und „natürlich“ "
             "bedeuten nicht automatisch besser verträglich oder sicherer."),
            ("Zugelassene Arzneimittel und Rezepturen",
             "Zugelassene Präparate wurden hinsichtlich Qualität, Wirksamkeit und Sicherheit in "
             "einem geregelten Verfahren bewertet und besitzen festgelegte Produktinformationen. "
             "Individuell hergestellte Rezepturen können in besonderen Situationen ärztlich "
             "verordnet werden, verfügen aber nicht automatisch über dieselbe Zulassungsgrundlage "
             "für die konkrete Mischung."),
        ],
        confirm="Indikationen, verwendete zugelassene Präparate oder Rezepturen, Diagnostik, "
                "Laborstrategie, Verordnung und Verlaufskontrollen des tatsächlichen Praxisangebots "
                "müssen ärztlich bestätigt werden. Konkrete Produkte oder Dosierungen werden hier "
                "nicht behauptet.",
        ablauf_h="Anamnese und geeignete Diagnostik",
        ablauf=[
            ("Ärztliche Anamnese",
             "Besprochen werden Beschwerden, Zyklus oder Menopause, Vorerkrankungen, Operationen, "
             "familiäre Risiken, bisherige Hormonbehandlungen und alle Medikamente. Besonders "
             "wichtig sind Angaben zu Thrombosen sowie Brust-, Gebärmutter-, Leber- und "
             "Herz-Kreislauf-Erkrankungen."),
            ("Diagnostische Einordnung",
             "Die notwendige Untersuchung richtet sich nach Beschwerden, Lebensphase und möglicher "
             "Indikation. Einzelne Laborwerte dürfen nicht isoliert behandelt werden. Messzeitpunkt, "
             "natürliche Schwankungen, Medikamente und klinische Beschwerden beeinflussen ihre Bedeutung."),
        ],
        anwendung_h="Mögliche Anwendung nur bei medizinischer Indikation",
        anwendung=[
            "Eine Hormontherapie kann bei bestimmten, ärztlich diagnostizierten Beschwerden oder "
            "Hormonausfällen erwogen werden. Ob sie geeignet ist, hängt von Nutzen, Risiken, Alter, "
            "Zeitpunkt, Begleiterkrankungen und persönlichen Präferenzen ab.",
            "Es werden keine Wirkungen zur Verjüngung, sicheren Gewichtsabnahme, allgemeinen "
            "Leistungssteigerung oder Verbesserung der Sexualität versprochen.",
        ],
        anwendung_note=("Gemeinsame Entscheidung",
                        "Behandlungsziel, Alternativen, Darreichungsform, niedrigste geeignete Dosis "
                        "und Dauer gehören in ein persönliches ärztliches Gespräch. Diese Seite gibt "
                        "keine individuelle Empfehlung."),
        prep_h="Vor dem Termin und im Verlauf",
        prep=[
            ("Zum ersten Termin mitbringen", [
                "Aktuelle Befunde, Arztbriefe und frühere Hormonlaborwerte.",
                "Vollständige Liste aller Medikamente und Nahrungsergänzungsmittel.",
                "Angaben zu Thrombosen, Krebserkrankungen und familiären Risiken.",
            ]),
            ("Verlaufskontrollen", [
                "Wirksamkeit, Beschwerden und Nebenwirkungen regelmäßig neu bewerten.",
                "Behandlungsziel und Dauer wiederholt überprüfen.",
                "Pauschale Testpakete ersetzen keine klinische Beurteilung.",
            ]),
        ],
        risk_h="Mögliche Nebenwirkungen und Risiken",
        risks=[
            ("Mögliche Beschwerden",
             "Je nach Hormon und Anwendung können unter anderem Blutungen, Brustspannen, Kopfschmerz, "
             "Hautreaktionen, Stimmungsschwankungen, Flüssigkeitseinlagerungen oder Übelkeit auftreten."),
            ("Ernsthafte Risiken",
             "Abhängig von Präparat, Dosis, Darreichungsform und persönlichem Risikoprofil können etwa "
             "Thrombosen, Schlaganfall, Herz-Kreislauf-Ereignisse sowie Veränderungen des Brust- oder "
             "Gebärmutterkrebsrisikos relevant sein. Die Einordnung ist individuell."),
        ],
        contra_h="Gegenanzeigen und besondere Vorsicht",
        contra=[
            "Eine Hormonbehandlung kann unter anderem bei bestimmten hormonabhängigen Krebserkrankungen, "
            "ungeklärten Blutungen, früheren Thrombosen, schweren Lebererkrankungen oder bestimmten "
            "Herz-Kreislauf-Risiken ungeeignet sein. Welche Gegenanzeigen gelten, hängt vom konkreten "
            "Hormon und der Anwendungsform ab.",
            "Neue starke Kopfschmerzen, einseitige Beinschwellung, Atemnot, Brustschmerz, neurologische "
            "Ausfälle oder ungewöhnlich starke Blutungen müssen rasch medizinisch abgeklärt werden.",
        ],
        contra_note=("Nicht selbst dosieren",
                     "Hormone dürfen nicht eigenmächtig begonnen, kombiniert, erhöht, reduziert oder "
                     "abgesetzt werden. Auch individuell hergestellte Rezepturen benötigen eine "
                     "ärztliche Verordnung und Kontrolle."),
        evidence_h="Wissenschaftliche Grenzen",
        evidence="Für zugelassene Hormontherapien existieren je nach Indikation Leitlinien und geprüfte "
                 "Produktinformationen. Für individuell gemischte Rezepturen fehlen häufig vergleichbare "
                 "Daten zu Wirksamkeit, Dosierungsgenauigkeit und Langzeitsicherheit. Der Begriff "
                 "„bioidentisch“ ist deshalb kein eigener Qualitäts- oder Sicherheitsnachweis.",
        sources=[("AWMF: S3-Leitlinie Peri- und Postmenopause", "https://register.awmf.org/de/leitlinien"),
                 ("ACOG: Compounded bioidentical hormone therapy", "https://www.acog.org/"),
                 ("NICE: Menopause recommendations", "https://www.nice.org.uk/guidance/ng23")],
        faqs=[
            ("Sind bioidentische Hormone grundsätzlich sicherer?",
             "Nein. Sicherheit hängt von Wirkstoff, Dosis, Darreichungsform, Behandlungsdauer und "
             "persönlichem Risikoprofil ab."),
            ("Reicht ein Hormontest für die Therapieentscheidung?",
             "Nein. Laborwerte sind nur ein Teil der Diagnostik und müssen zusammen mit Beschwerden, "
             "Lebensphase und medizinischen Risiken bewertet werden."),
            ("Sind individuell hergestellte Rezepturen besser?",
             "Das lässt sich nicht pauschal sagen. Sie sind nicht automatisch wirksamer oder sicherer "
             "als zugelassene Arzneimittel und benötigen eine klare medizinische Begründung."),
            ("Wie lange wird behandelt?",
             "Eine pauschale Dauer ist nicht seriös. Indikation, Nutzen und Risiken müssen regelmäßig "
             "neu beurteilt werden."),
        ],
        closing="Diese Informationen ersetzen keine persönliche Untersuchung oder individuelle "
                "Therapieentscheidung. Eine Hormonbehandlung erfordert eine bestätigte medizinische "
                "Indikation, Aufklärung und regelmäßige Nutzen-Risiko-Abwägung. Die medizinischen "
                "Inhalte müssen vor der Veröffentlichung durch die Praxisinhaberin geprüft und "
                "freigegeben werden.",
    ),

    # ------------------------------------------------------------------ 3 ---
    dict(
        slug="schmerzmedizin.html",
        nav="Schmerzmedizin",
        short="Struktur & Psyche",
        photo="schmerz",
        photo2="bewegung",
        card="Sorgfältige Diagnostik, realistische Ziele und die Faktoren, die tatsächlich veränderbar sind.",
        subtitle="Schmerz verstehen",
        title="Schmerzmedizin in Baden-Baden | Privatpraxis Dr. Muhle",
        desc="Ärztliche Schmerzmedizin in Baden-Baden: sorgfältige Diagnostik, biopsychosoziale Einordnung und realistische Ziele statt Heilsversprechen.",
        keywords="Schmerztherapie Baden-Baden, chronische Schmerzen, Rückenschmerzen Privatpraxis, "
                 "funktionelle Schmerzmedizin",
        eyebrow="Schmerz & Funktion",
        h1="Schmerzmedizin in Baden-Baden",
        lede="Schmerz hat viele mögliche Ursachen. Sorgfältige Diagnostik und realistische Ziele stehen vor jeder Behandlung.",
        intro=[
            ("Akute und chronische Schmerzen",
             "Akute Schmerzen entstehen meist zeitnah zu Verletzung, Entzündung oder Erkrankung "
             "und können eine wichtige Warnfunktion haben. Chronische Schmerzen bestehen über die "
             "erwartete Heilungszeit hinaus oder treten wiederkehrend auf. Häufig wird eine Dauer "
             "von mehr als drei Monaten als Orientierung verwendet."),
            ("Biopsychosoziales Verständnis",
             "Bei chronischen Schmerzen beeinflussen sich körperliche Befunde, Nervensystem, Schlaf, "
             "Bewegung, Stimmung, Stress und soziale Belastungen gegenseitig. Das bedeutet nicht, "
             "Beschwerden seien „nur psychisch“. Es erweitert den Blick auf behandelbare Faktoren "
             "und persönliche Ziele."),
            ("Was der funktionelle Blick ergänzt",
             "Zusätzlich betrachtet werden Schlafqualität, Bewegungsmuster, Ernährung, "
             "Stoffwechsel- und Entzündungsbefunde sowie Medikamentenwirkungen, soweit sie "
             "für das konkrete Beschwerdebild überprüfbar relevant sind. Nicht jeder Baustein "
             "ist für jede Person sinnvoll."),
        ],
        confirm="Die konkret verfügbaren diagnostischen und therapeutischen Bausteine, Kooperationen "
                "und Überweisungswege der Praxis müssen ärztlich bestätigt werden. Es werden deshalb "
                "keine Injektionen, Infusionen, Medikamente oder speziellen Verfahren als Angebot behauptet.",
        ablauf_h="Anamnese, Untersuchung und Diagnostik",
        ablauf=[
            ("Ausführliches Gespräch",
             "Erfasst werden Ort, Stärke, Qualität, zeitlicher Verlauf, Auslöser, Begleitsymptome und "
             "Auswirkungen auf Schlaf, Alltag und Bewegung. Frühere Diagnosen, Behandlungen, Medikamente "
             "und deren Nutzen oder Nebenwirkungen gehören ebenfalls dazu."),
            ("Körperliche Untersuchung",
             "Die Untersuchung richtet sich nach dem Beschwerdebild und kann Beweglichkeit, Kraft, Gefühl, "
             "Reflexe und weitere Organ- oder Funktionsbefunde einbeziehen. Labor, Bildgebung oder "
             "fachärztliche Diagnostik werden gezielt und nicht automatisch eingesetzt."),
        ],
        anwendung_h="Mögliche Behandlungsbausteine",
        anwendung=[
            "Je nach gesicherter Diagnose können verständliche Aufklärung, angepasste Aktivität, "
            "Bewegungstherapie, Selbstmanagement, psychologische Verfahren sowie medikamentöse oder "
            "andere nichtmedikamentöse Maßnahmen erwogen werden. Nicht jeder Baustein ist für jede "
            "Person geeignet.",
            "Ergänzende Methoden dürfen notwendige Diagnostik und Behandlung nicht ersetzen. Die "
            "konkrete Auswahl muss gemeinsam, nachvollziehbar und unter Berücksichtigung von Risiken erfolgen.",
        ],
        anwendung_note=("Realistische Ziele",
                        "Mögliche Ziele sind mehr Beweglichkeit, besserer Schlaf, sicherer Umgang mit "
                        "Beschwerden und mehr Teilhabe am Alltag. Vollständige Schmerzfreiheit kann nicht "
                        "garantiert werden."),
        prep_h="Medikamentöse und nichtmedikamentöse Möglichkeiten",
        prep=[
            ("Medikamentöse Behandlung", [
                "Arzneimittel können je nach Schmerzart zeitweise oder längerfristig sinnvoll sein.",
                "Nutzen, Nebenwirkungen, Wechselwirkungen und Abhängigkeitsrisiken werden regelmäßig geprüft.",
                "Mehr oder stärker ist nicht automatisch besser.",
            ]),
            ("Nichtmedikamentöse Behandlung", [
                "Aktivität, Physiotherapie, Entspannungs- und psychologische Verfahren können eine Rolle spielen.",
                "Eignung und Evidenz unterscheiden sich nach Beschwerdebild.",
                "Schlaf, Belastung und Alltagsstruktur werden mitbetrachtet.",
            ]),
        ],
        risk_h="Risiken und Grenzen",
        risks=[
            ("Risiken von Behandlungen",
             "Medikamente können Organfunktionen, Reaktionsfähigkeit und Abhängigkeit beeinflussen. "
             "Körperliche oder manuelle Verfahren können Beschwerden vorübergehend verstärken. Jede "
             "Maßnahme benötigt eine eigene Aufklärung."),
            ("Grenzen der Schmerztherapie",
             "Chronische Schmerzen lassen sich häufig nicht mit einer einzigen Ursache oder Methode "
             "erklären. Bleibt der Nutzen aus oder entstehen neue Symptome, müssen Diagnose und "
             "Behandlungsplan neu geprüft werden."),
        ],
        contra_h="Warnzeichen für dringende Abklärung",
        contra=[
            "Plötzlich stärkster Schmerz, Brustschmerz, Atemnot, Bewusstseinsstörung, neue Lähmung oder "
            "Sprachstörung, Taubheit im Schritt, Verlust der Blasen- oder Darmkontrolle, hohes Fieber, "
            "schwere Verletzung oder rasche Verschlechterung müssen sofort medizinisch abgeklärt werden.",
            "Auch neue Schmerzen bei bekannter Tumorerkrankung, ausgeprägtem Gewichtsverlust, Immunschwäche "
            "oder nächtlich zunehmenden Beschwerden benötigen eine zeitnahe ärztliche Einordnung.",
        ],
        contra_note=("Im Notfall 112",
                     "Bei lebensbedrohlichen Symptomen rufen Sie 112. Verordnete Medikamente dürfen nicht "
                     "selbstständig begonnen, erhöht, reduziert oder abgesetzt werden."),
        evidence_h="Wissenschaftliche Orientierung",
        evidence="Leitlinien empfehlen bei chronischen Schmerzen meist eine individuelle, aktive und bei "
                 "Bedarf fachübergreifende Behandlung. Die Evidenz hängt von Schmerzursache und Maßnahme ab. "
                 "Ziele, Wirkung und Nebenwirkungen sollten regelmäßig überprüft werden.",
        sources=[("AWMF und DEGAM: Chronischer Schmerz", "https://register.awmf.org/de/leitlinien"),
                 ("NICE: Chronic pain recommendations", "https://www.nice.org.uk/guidance/ng193"),
                 ("WHO: Chronic pain", "https://www.who.int/")],
        faqs=[
            ("Bedeutet chronischer Schmerz, dass weiterhin Gewebe geschädigt wird?",
             "Nicht immer. Schmerzintensität und Gewebeschaden können sich bei länger bestehenden "
             "Beschwerden voneinander lösen. Neue Warnzeichen müssen dennoch untersucht werden."),
            ("Ist Bewegung bei Schmerzen gefährlich?",
             "Das hängt von Ursache und Situation ab. Nach ärztlicher Einordnung ist angepasste Aktivität "
             "bei vielen chronischen Beschwerden ein wichtiger Bestandteil, muss aber individuell dosiert werden."),
            ("Kann Schmerzfreiheit garantiert werden?",
             "Nein. Realistische Ziele werden gemeinsam festgelegt und können auch Funktion, Schlaf und "
             "Alltag betreffen."),
            ("Darf ich Schmerzmittel selbst reduzieren?",
             "Nein. Besonders länger eingenommene Medikamente müssen ärztlich überprüft und gegebenenfalls "
             "schrittweise angepasst werden."),
        ],
        closing="Diese Seite stellt keine Diagnose und keine persönliche Behandlungsempfehlung dar. Neue, "
                "starke oder ungewöhnliche Schmerzen und neurologische Ausfälle benötigen eine zeitnahe oder "
                "notfallmäßige medizinische Abklärung. Die medizinischen Inhalte müssen vor der "
                "Veröffentlichung durch die Praxisinhaberin geprüft und freigegeben werden.",
    ),

    # ------------------------------------------------------------------ 4 ---
    dict(
        slug="osteopathie.html",
        nav="Osteopathie & manuelle Medizin",
        short="Struktur",
        photo="haende",
        photo2="detail",
        card="Manuelle Untersuchung und Behandlung mit klarer Indikation und klaren Sicherheitsgrenzen.",
        subtitle="Manuelle Medizin",
        title="Osteopathie & manuelle Medizin Baden-Baden | Dr. Muhle",
        desc="Ärztliche Osteopathie und manuelle Medizin in Baden-Baden: Untersuchung, Mobilisation und Chirotherapie mit klarer Indikation und Sicherheitsprüfung.",
        keywords="Osteopathie Baden-Baden, ärztliche Osteopathie, Chirotherapie, manuelle Medizin, "
                 "Kinderosteopathie",
        eyebrow="Manuelle Medizin",
        h1="Osteopathie und manuelle Medizin in Baden-Baden",
        lede="Manuelle Verfahren brauchen eine medizinische Einordnung, realistische Ziele und klare Sicherheitsgrenzen.",
        intro=[
            ("Was ist Osteopathie?",
             "Osteopathie umfasst manuelle Untersuchungs- und Behandlungsmethoden. Beweglichkeit, "
             "Gewebe und funktionelle Zusammenhänge werden mit den Händen beurteilt. Das Verfahren "
             "darf Beschwerden nicht pauschal mit angeblichen Blockaden erklären und ersetzt keine "
             "notwendige Diagnostik."),
            ("Manuelle Techniken",
             "Je nach Befund können sanfte Mobilisationen, Weichteil- und Dehntechniken oder gezielte "
             "Impulse erwogen werden. Die Auswahl richtet sich nach Diagnose, Beschwerden und "
             "persönlichen Risiken. Ein hörbares Geräusch ist weder Behandlungsziel noch Erfolgsnachweis."),
            ("Einordnung in die funktionelle Medizin",
             "Struktur und Funktion werden gemeinsam betrachtet: Belastung im Alltag, Bewegungsmuster, "
             "Schlafposition, Arbeitsplatz und Regeneration gehören zur Beurteilung. Das ersetzt keine "
             "Bildgebung oder fachärztliche Abklärung, sondern ergänzt sie."),
        ],
        confirm="Die Angaben „Diplom DAAO“ und „auch für Kinder“ müssen anhand aktueller "
                "Qualifikationsnachweise und des tatsächlichen Praxisangebots fachlich bestätigt werden.",
        ablauf_h="Vorgespräch, Untersuchung und Ablauf",
        ablauf=[
            ("Ärztliches Vorgespräch und Untersuchung",
             "Besprochen werden Beginn und Verlauf der Beschwerden, Verletzungen, Operationen, "
             "Erkrankungen, Medikamente und vorhandene Befunde. Je nach Situation können Beweglichkeit, "
             "Kraft, Gefühl und weitere körperliche Befunde geprüft werden."),
            ("Möglicher Behandlungsablauf",
             "Nach Aufklärung und Einwilligung wird eine passende manuelle Technik ausgewählt. Reaktion "
             "und Verträglichkeit werden beobachtet. Dauer, Umfang und Wiederholung lassen sich nicht "
             "pauschal festlegen."),
        ],
        anwendung_h="Mögliche Anwendungsbereiche",
        anwendung=[
            "Manuelle Verfahren werden vor allem bei ausgewählten Beschwerden des Bewegungsapparats "
            "untersucht, etwa bei bestimmten Formen von Rücken- oder Nackenschmerz. Ob eine "
            "osteopathische Behandlung geeignet ist, hängt von Diagnose, Verlauf und individuellen Risiken ab.",
            "Für Wirkungen auf innere Erkrankungen oder allgemeine Gesundheitsprobleme gibt es keine "
            "pauschal belastbare Grundlage. Heilung oder sicherer Behandlungserfolg werden nicht versprochen.",
        ],
        anwendung_note=("Medizinische Grenze",
                        "Osteopathie ersetzt keine notwendige Bildgebung, Labordiagnostik, fachärztliche "
                        "Beurteilung oder Akutbehandlung."),
        prep_h="Vorbereitung und Verhalten danach",
        prep=[
            ("Vor dem Termin", [
                "Aktuelle Befunde, Diagnosen und Medikamente vollständig angeben.",
                "Unfälle, Operationen, Osteoporose, Blutungsrisiken und Gefäßerkrankungen mitteilen.",
                "Neue oder rasch zunehmende Beschwerden vorab ärztlich abklären lassen.",
            ]),
            ("Nach der Behandlung", [
                "Vorübergehende Beschwerden und deren Verlauf beobachten.",
                "Belastung entsprechend der persönlichen ärztlichen Empfehlung anpassen.",
                "Ungewöhnlich starke, anhaltende oder neurologische Symptome rasch abklären lassen.",
            ]),
        ],
        risk_h="Nebenwirkungen und Risiken",
        risks=[
            ("Vorübergehende Reaktionen",
             "Möglich sind Schmerzen, Druckempfindlichkeit, Steifigkeit, Kopfschmerz, Müdigkeit oder Schwindel."),
            ("Seltene ernste Ereignisse",
             "Bei Wirbelsäulenmanipulation wurden selten neurologische, knöcherne oder gefäßbezogene "
             "Komplikationen beschrieben. Das persönliche Risiko muss vorab geprüft werden."),
        ],
        contra_h="Gegenanzeigen und Warnzeichen",
        contra=[
            "Akute Verletzungen, Frakturen, schwere Osteoporose, Infektionen, Tumorerkrankungen im "
            "Behandlungsgebiet, erhöhte Blutungsrisiken oder bestimmte Gefäßerkrankungen können "
            "manuelle Techniken ausschließen oder verändern.",
            "Neue Lähmungen, Taubheit im Schritt, Verlust der Blasen- oder Darmkontrolle, Brustschmerz, "
            "Atemnot, Bewusstseinsstörung, hohes Fieber oder Beschwerden nach einem schweren Unfall "
            "müssen zuerst dringend medizinisch abgeklärt werden.",
        ],
        contra_note=("Osteopathie bei Kindern",
                     "Kinder sind keine kleinen Erwachsenen. Diagnose, Einwilligung und manuelle Technik "
                     "müssen altersgerecht sein. Für viele Anwendungen bei Kindern ist die Datenlage zu "
                     "Wirksamkeit und Sicherheit begrenzt. Kinderärztliche Diagnostik, Vorsorge und "
                     "notwendige Behandlung dürfen nicht ersetzt oder verzögert werden."),
        evidence_h="Wissenschaftliche Evidenz und Grenzen",
        evidence="Die Evidenz unterscheidet sich nach Beschwerdebild und angewendeter Technik. Für einige "
                 "muskuloskelettale Beschwerden gibt es Hinweise auf mögliche Vorteile. Viele weitergehende "
                 "Erklärungen und Anwendungsversprechen sind nicht ausreichend belegt.",
        sources=[("NCCIH: Spinal manipulation and safety", "https://www.nccih.nih.gov/health/spinal-manipulation-what-you-need-to-know"),
                 ("NCCIH: Complementary approaches for children", "https://www.nccih.nih.gov/health/children")],
        faqs=[
            ("Ist Osteopathie für jede Art von Schmerz geeignet?",
             "Nein. Schmerzen haben unterschiedliche Ursachen. Erst die medizinische Einordnung entscheidet, "
             "ob eine manuelle Behandlung sinnvoll und vertretbar ist."),
            ("Muss eine Behandlung knacken?",
             "Nein. Es gibt unterschiedliche manuelle Techniken. Ein Geräusch belegt keinen Behandlungserfolg."),
            ("Wie viele Termine sind nötig?",
             "Eine pauschale Zahl ist nicht seriös. Diagnose, Verlauf und Reaktion müssen individuell bewertet werden."),
            ("Kann Osteopathie eine Facharztbehandlung ersetzen?",
             "Nein. Erforderliche Diagnostik und Behandlung dürfen nicht verzögert oder ersetzt werden."),
        ],
        closing="Diese Informationen ersetzen keine Untersuchung, Diagnose oder persönliche "
                "Behandlungsempfehlung. Bei akuten Warnzeichen ist sofort medizinische Hilfe erforderlich. "
                "Die medizinischen Inhalte müssen vor der Veröffentlichung durch die Praxisinhaberin "
                "geprüft und freigegeben werden.",
    ),

    # ------------------------------------------------------------------ 5 ---
    dict(
        slug="akupunktur-tcm.html",
        nav="Akupunktur & TCM",
        short="Regulation",
        photo="akupunktur",
        photo2="kraeuter",
        card="Ein ärztlich eingeordnetes ergänzendes Verfahren mit offen benannten Grenzen.",
        subtitle="Akupunktur ärztlich",
        title="Akupunktur & TCM in Baden-Baden | Privatpraxis Dr. Muhle",
        desc="Ärztliche Akupunktur und TCM in Baden-Baden als ergänzendes Verfahren: Ablauf, Anwendungsbereiche, Risiken und die wissenschaftliche Einordnung.",
        keywords="Akupunktur Baden-Baden, TCM, ärztliche Akupunktur, Migräne, Rückenschmerz Akupunktur",
        eyebrow="Ergänzendes Verfahren",
        h1="Akupunktur und TCM in Baden-Baden",
        lede="Akupunktur kann bei ausgewählten Beschwerden ergänzend erwogen werden. Nutzen, Risiken und Grenzen werden vorab besprochen.",
        intro=[
            ("Was ist Akupunktur?",
             "Bei der Akupunktur werden feine Nadeln an ausgewählten Körperstellen gesetzt. Moderne "
             "Forschung untersucht dabei unter anderem Reaktionen des Nervensystems, des Gewebes und "
             "unspezifische Behandlungseffekte. Die genauen Wirkmechanismen sind nicht vollständig geklärt."),
            ("Was bedeutet TCM?",
             "Die Traditionelle Chinesische Medizin ist ein historisch gewachsenes Medizinsystem. Begriffe "
             "wie Qi oder Meridiane gehören zu seinem traditionellen Erklärungsmodell. Sie sind keine "
             "wissenschaftlich bestätigten anatomischen Strukturen."),
            ("Einordnung in die funktionelle Medizin",
             "Akupunktur wird hier nicht als eigenständiges Erklärungsmodell verwendet, sondern als ein "
             "mögliches ergänzendes Verfahren innerhalb eines ärztlich begründeten Behandlungsplans: "
             "erst nach Diagnostik, nie an ihrer Stelle."),
        ],
        confirm="Die bestehende Praxisangabe „B-Diplom der DÄGfA“ muss anhand eines aktuellen Nachweises "
                "fachlich bestätigt werden.",
        ablauf_h="Wie läuft ein Termin ab?",
        ablauf=[
            ("Ärztliches Vorgespräch und Untersuchung",
             "Besprochen werden Beschwerden, Vorerkrankungen, Medikamente, frühere Behandlungen und "
             "vorhandene Befunde. Eine Untersuchung hilft zu klären, ob weitere Diagnostik notwendig ist "
             "und ob Akupunktur medizinisch vertretbar erscheint."),
            ("Durchführung der Behandlung",
             "Nach Aufklärung und Einwilligung werden geeignete Punkte individuell ausgewählt. Fachgerechte "
             "Akupunktur verwendet sterile Einmalnadeln. Dauer und Häufigkeit werden nicht pauschal festgelegt."),
        ],
        anwendung_h="Mögliche medizinische Anwendungsbereiche",
        anwendung=[
            "Für einige Formen chronischer Schmerzen, etwa bestimmte Rücken-, Nacken- oder Knieschmerzen, "
            "sowie für Spannungskopfschmerz und die Vorbeugung von Migräne gibt es Hinweise auf einen "
            "möglichen Nutzen. Stärke und Sicherheit der Evidenz unterscheiden sich je nach Beschwerdebild.",
            "Ob Akupunktur im Einzelfall sinnvoll ist, lässt sich erst nach medizinischer Einordnung "
            "beurteilen. Ein Behandlungserfolg kann nicht vorhergesagt oder garantiert werden.",
        ],
        anwendung_note=("Ergänzend, nicht ersetzend",
                        "Akupunktur ersetzt keine notwendige leitliniengerechte Diagnostik oder Behandlung "
                        "und darf diese nicht verzögern."),
        prep_h="Vor und nach der Behandlung",
        prep=[
            ("Vorbereitung auf den Termin", [
                "Aktuelle Diagnosen, Befunde und Medikamente vollständig angeben.",
                "Blutungsneigung, gerinnungshemmende Medikamente, Schwangerschaft, Infektionen oder "
                "Kreislaufprobleme mitteilen.",
                "Bei Unsicherheit zur persönlichen Vorbereitung vorab die Praxis fragen.",
            ]),
            ("Verhalten nach der Behandlung", [
                "Auf ungewöhnlich starke oder anhaltende Beschwerden achten.",
                "Bei Schwindel zunächst hinsetzen oder hinlegen und nicht sofort am Straßenverkehr teilnehmen.",
                "Bei Atemnot, Brustschmerz, Lähmungszeichen oder schwerem Krankheitsgefühl sofort "
                "medizinische Hilfe suchen.",
            ]),
        ],
        risk_h="Mögliche Nebenwirkungen und Risiken",
        risks=[
            ("Häufiger und meist vorübergehend",
             "Möglich sind Schmerzen an der Einstichstelle, kleine Blutungen, Blutergüsse, Müdigkeit, "
             "Schwindel oder Kreislaufreaktionen."),
            ("Selten, aber ernst",
             "Bei unsachgemäßer Durchführung können Infektionen sowie Verletzungen von Nerven, Gefäßen "
             "oder Organen auftreten. Atemnot oder Brustschmerz nach einer Behandlung müssen sofort "
             "abgeklärt werden."),
        ],
        contra_h="Gegenanzeigen und besondere Vorsicht",
        contra=[
            "Eine individuelle Nutzen-Risiko-Prüfung ist besonders wichtig bei Blutgerinnungsstörungen, "
            "gerinnungshemmenden Medikamenten, akuten Infektionen, Hautveränderungen im Behandlungsgebiet, "
            "Schwangerschaft, ausgeprägter Kreislaufinstabilität oder schweren Grunderkrankungen.",
            "Akute Warnzeichen, rasch zunehmende Beschwerden oder neue neurologische Ausfälle gehören in "
            "die sofortige medizinische Abklärung.",
        ],
        contra_note=("Im Notfall",
                     "Bei lebensbedrohlichen Beschwerden rufen Sie 112. Für dringende, nicht "
                     "lebensbedrohliche Beschwerden ist der ärztliche Bereitschaftsdienst unter 116117 erreichbar."),
        evidence_h="Wissenschaftliche Grenzen",
        evidence="Studien zeigen je nach Erkrankung unterschiedliche Ergebnisse. Im Vergleich mit "
                 "Scheinakupunktur sind die Unterschiede teilweise klein. Daraus lässt sich weder eine "
                 "allgemeine Wirksamkeit noch ein sicherer persönlicher Nutzen ableiten. Traditionelle "
                 "TCM-Konzepte sind nicht mit naturwissenschaftlich bestätigten Wirkmechanismen gleichzusetzen.",
        sources=[("NCCIH: Acupuncture effectiveness and safety", "https://www.nccih.nih.gov/health/acupuncture-effectiveness-and-safety"),
                 ("NCCIH: Traditional Chinese Medicine", "https://www.nccih.nih.gov/health/traditional-chinese-medicine-what-you-need-to-know")],
        faqs=[
            ("Ist Akupunktur für jede Art von Schmerz geeignet?",
             "Nein. Schmerzen können unterschiedliche Ursachen haben. Vor einer ergänzenden Behandlung "
             "müssen Diagnose, Warnzeichen und mögliche Alternativen berücksichtigt werden."),
            ("Hilft Akupunktur garantiert?",
             "Nein. Für ausgewählte Beschwerden gibt es Hinweise auf einen möglichen Nutzen, aber keine "
             "Erfolgsgarantie."),
            ("Wie viele Termine sind nötig?",
             "Eine pauschale Zahl ist ohne persönliche Beurteilung nicht seriös. Umfang und Verlauf werden "
             "individuell besprochen."),
            ("Darf ich Medikamente absetzen?",
             "Nein. Verordnete Medikamente dürfen nicht eigenständig verändert oder abgesetzt werden."),
        ],
        closing="Diese Informationen dienen der allgemeinen Orientierung. Sie ersetzen keine ärztliche "
                "Untersuchung, Diagnose oder individuelle Behandlungsempfehlung. Bei neuen, starken oder "
                "unklaren Beschwerden ist eine persönliche medizinische Abklärung erforderlich. Die "
                "medizinischen Inhalte müssen vor der Veröffentlichung durch die Praxisinhaberin geprüft "
                "und freigegeben werden.",
    ),

    # ------------------------------------------------------------------ 6 ---
    dict(
        slug="integrative-onkologie.html",
        nav="Integrative Onkologie",
        short="Begleitung",
        photo="onko",
        photo2="wald2",
        card="Ergänzende Begleitung während und nach einer Krebserkrankung, abgestimmt mit der Onkologie.",
        subtitle="Begleitung in der Onkologie",
        title="Integrative Onkologie in Baden-Baden | Dr. Muhle",
        desc="Ergänzende ärztliche Begleitung bei Krebs in Baden-Baden: Lebensqualität, Ernährung und Sicherheitsprüfung, stets abgestimmt mit dem onkologischen Team.",
        keywords="integrative Onkologie Baden-Baden, komplementäre Krebsmedizin, Misteltherapie, "
                 "Begleitung Krebstherapie",
        eyebrow="Ergänzende Begleitung",
        h1="Begleitende integrative Onkologie in Baden-Baden",
        lede="Ergänzende Begleitung nimmt Beschwerden und Lebensqualität in den Blick. Sie ist nie eine Alternative zur onkologischen Behandlung.",
        intro=[
            ("Was bedeutet ergänzende Begleitung?",
             "Integrative Onkologie verbindet eine leitliniengerechte Krebsbehandlung mit sorgfältig "
             "ausgewählten ergänzenden Maßnahmen. Mögliche Ziele können der Umgang mit Beschwerden, "
             "die Unterstützung im Alltag und der Erhalt von Lebensqualität sein. Was sinnvoll ist, "
             "hängt von Krebsart, Therapiephase, Begleiterkrankungen und persönlichen Bedürfnissen ab."),
            ("Klare Abgrenzung zur Alternativtherapie",
             "„Komplementär“ bedeutet ergänzend. Alternative Verfahren, die an die Stelle einer wirksamen "
             "onkologischen Behandlung treten sollen, können Chancen verschlechtern und erhebliche Risiken "
             "verursachen. Für Heilung, Tumorverkleinerung, eine pauschale „Aktivierung des Immunsystems“ "
             "oder bessere Überlebenschancen werden hier keine Versprechen gemacht."),
            ("Der funktionelle Beitrag",
             "Ernährungszustand, Kraft, Schlaf, Verdauung und Belastbarkeit lassen sich strukturiert "
             "erfassen und begleiten. Diese Ziele betreffen unterstützende Versorgung und Lebensqualität; "
             "sie erlauben keine Aussage über Tumorwachstum, Heilung oder Überlebenszeit."),
        ],
        confirm="Die Kartenbezeichnung, Qualifikationen, Kooperationen und tatsächlich angebotenen "
                "begleitenden Leistungen müssen von der Praxis bestätigt werden. Es werden deshalb keine "
                "Infusionen, Präparate oder konkreten Therapieverfahren als Praxisangebot genannt.",
        ablauf_h="Abstimmung und ärztliche Einordnung",
        ablauf=[
            ("Onkologische Behandlung bleibt maßgeblich",
             "Diagnose, Therapieplan und Verlaufskontrollen gehören in die Hände des behandelnden "
             "onkologischen Teams. Befunde, Medikamente, Bestrahlung, Operationen und aktuelle Beschwerden "
             "müssen für eine ergänzende Beratung bekannt sein."),
            ("Gemeinsame Sicherheitsprüfung",
             "Jede ergänzende Maßnahme sollte vor Beginn mit der behandelnden Onkologie abgestimmt werden. "
             "Das gilt auch für frei verkäufliche Produkte, pflanzliche Mittel, hoch dosierte Vitamine und "
             "besondere Ernährungsformen."),
        ],
        anwendung_h="Mögliche unterstützende Ziele",
        anwendung=[
            "Je nach Situation können unterstützende Maßnahmen darauf ausgerichtet sein, Symptome und "
            "Nebenwirkungen besser einzuordnen, Bewegung und Ernährung passend zu gestalten oder den Umgang "
            "mit Belastungen zu unterstützen.",
            "Solche Ziele betreffen unterstützende Versorgung und Lebensqualität. Sie erlauben keine Aussage "
            "über Tumorwachstum, Heilung oder Überlebenszeit.",
        ],
        anwendung_note=("Individuelle Entscheidung",
                        "Auch eine gut gemeinte ergänzende Maßnahme kann ungeeignet sein. Nutzen, Risiken, "
                        "Aufwand und mögliche Wechselwirkungen müssen für die konkrete Situation abgewogen werden."),
        prep_h="Zum Gespräch mitbringen",
        prep=[
            ("Unterlagen", [
                "Aktuelle Arztbriefe und den onkologischen Therapieplan.",
                "Vollständige Medikamentenliste inklusive Bedarfsmedikation.",
                "Liste aller Nahrungsergänzungsmittel und Pflanzenprodukte.",
            ]),
            ("Fragen, die helfen", [
                "Welche Beschwerden belasten im Alltag am meisten?",
                "Welche Ziele sind realistisch und persönlich wichtig?",
                "Welche Maßnahmen sind mit dem onkologischen Team bereits besprochen?",
            ]),
        ],
        risk_h="Wechselwirkungen und besondere Risiken",
        risks=[
            ("Krebsmedikamente und andere Therapien",
             "Pflanzenstoffe, Nahrungsergänzungsmittel oder hohe Vitaminmengen können Aufnahme, Abbau oder "
             "Wirkung von Krebsmedikamenten beeinflussen. Manche Produkte können auch Blutungsrisiken, "
             "Leberwerte oder die Wirkung einer Bestrahlung verändern."),
            ("„Natürlich“ bedeutet nicht risikofrei",
             "Zusammensetzung und Dosierung können schwanken. Verunreinigungen, Nebenwirkungen und "
             "Wechselwirkungen sind möglich. Ein Produkt ist nicht allein deshalb sicher, weil es pflanzlich "
             "oder frei verkäuflich ist."),
        ],
        contra_h="Sicherheitsgrenzen und Warnzeichen",
        contra=[
            "Eine ergänzende Maßnahme kann bei Organfunktionsstörungen, Blutbildveränderungen, erhöhter "
            "Blutungsgefahr, Infektionen oder rund um Operationen ungeeignet sein. Die onkologische "
            "Einschätzung hat Vorrang.",
            "Fieber während einer Krebsbehandlung, Atemnot, Brustschmerz, Bewusstseinsstörung, starke "
            "Blutung, neue Lähmung, ausgeprägte Schwäche oder eine rasche Verschlechterung erfordern "
            "unverzügliche medizinische Hilfe.",
        ],
        contra_note=("Krebstherapie nie eigenmächtig ändern",
                     "Eine verordnete Operation, Bestrahlung oder medikamentöse Krebstherapie darf nicht "
                     "wegen eines ergänzenden Verfahrens abgesetzt, verschoben oder verändert werden. "
                     "Bei Notfällen gilt 112."),
        evidence_h="Wissenschaftliche Evidenz und Grenzen",
        evidence="Die Datenlage unterscheidet sich je nach Verfahren und Behandlungsziel erheblich. Für "
                 "einzelne unterstützende Maßnahmen können Empfehlungen oder Hinweise bestehen. Daraus folgt "
                 "keine allgemeine Wirksamkeit gegen Krebs. Aussagen müssen immer auf die konkrete Maßnahme, "
                 "Erkrankung und Therapiephase bezogen werden.",
        sources=[("Krebsinformationsdienst: Komplementäre und alternative Krebsmedizin", "https://www.krebsinformationsdienst.de/"),
                 ("Leitlinienprogramm Onkologie: Komplementärmedizin", "https://www.leitlinienprogramm-onkologie.de/"),
                 ("Krebsinformationsdienst: Nahrungsergänzungsmittel bei Krebs", "https://www.krebsinformationsdienst.de/")],
        faqs=[
            ("Kann die Begleitung meine Krebstherapie ersetzen?",
             "Nein. Sie darf eine notwendige onkologische Diagnostik oder Behandlung weder ersetzen noch verzögern."),
            ("Sind Nahrungsergänzungsmittel während der Therapie unbedenklich?",
             "Nein. Auch frei verkäufliche Produkte können Neben- und Wechselwirkungen haben. Das onkologische "
             "Team sollte sie vorab prüfen."),
            ("Wird mein Immunsystem dadurch gegen den Tumor aktiviert?",
             "Eine solche pauschale Wirkung darf nicht behauptet werden. Das Immunsystem und moderne "
             "Krebstherapien sind komplex; belastbare Aussagen müssen sich auf eine konkrete, geprüfte "
             "Maßnahme beziehen."),
            ("Was soll ich zum Gespräch mitbringen?",
             "Aktuelle Arztbriefe, Therapieplan, Medikamentenliste sowie eine Liste aller "
             "Nahrungsergänzungsmittel und Pflanzenprodukte helfen bei der Sicherheitsprüfung."),
        ],
        closing="Diese Informationen sind keine individuelle Krebsberatung. Die ergänzende Begleitung "
                "ersetzt oder verzögert niemals eine notwendige onkologische Diagnostik oder "
                "leitliniengerechte Behandlung. Alle Maßnahmen müssen mit der behandelnden Onkologie "
                "abgestimmt werden. Die medizinischen Inhalte müssen vor der Veröffentlichung durch die "
                "Praxisinhaberin geprüft und freigegeben werden.",
    ),
]

# --------------------------------------------------------------------------- #
#  Gesamtes Leistungsspektrum
# --------------------------------------------------------------------------- #
SPEKTRUM = [
    ("Diagnostik & Einordnung", "labor2", [
        ("Funktionelle Anamnese",
         "Am Anfang steht eine ausführliche Vorgeschichte: Verlauf der Beschwerden über die Zeit, "
         "Auslöser, Lebensphasen, Vorerkrankungen, Operationen, Medikamente, Nahrungsergänzungsmittel, "
         "Ernährung, Schlaf, Bewegung und Belastungen. Vorhandene Befunde werden gesichtet und "
         "eingeordnet. Diese Anamnese ist der wichtigste diagnostische Baustein und ersetzt keine "
         "körperliche Untersuchung oder apparative Diagnostik."),
        ("Gezielte Labordiagnostik",
         "Laboruntersuchungen werden begründet ausgewählt und auf die Fragestellung bezogen. Ein "
         "einzelner Wert erlaubt selten eine Entscheidung: Messzeitpunkt, natürliche Schwankungen, "
         "Medikamente und klinische Beschwerden beeinflussen seine Bedeutung. Pauschale Testpakete "
         "erzeugen häufig Befunde ohne Behandlungskonsequenz. Nicht validierte Testverfahren werden "
         "nicht als Diagnosegrundlage verwendet."),
        ("Ernährungs- und Nährstoffstatus",
         "Erfasst werden Essgewohnheiten, Verträglichkeiten, Gewichtsverlauf und mögliche Hinweise auf "
         "eine unzureichende Versorgung. Ein nachgewiesener Mangel kann gezielt behandelt werden. "
         "Daraus folgt kein allgemeiner Nutzen hoher Dosierungen, und auch frei verkäufliche Präparate "
         "können Nebenwirkungen und Wechselwirkungen verursachen."),
        ("Umweltmedizinische Einordnung",
         "Umweltmedizin untersucht, ob Beschwerden mit Einflüssen aus Wohnumfeld, Arbeitsplatz oder "
         "anderen Expositionen zusammenhängen könnten. Die Beratung umfasst eine genaue Krankheits- "
         "und Expositionsgeschichte, vorhandene Befunde und eine allgemeine medizinische Ursachenprüfung. "
         "Ursache und Wirkung lassen sich nicht immer eindeutig zuordnen. Nicht validierte Tests und "
         "pauschale Entgiftungsmaßnahmen sind kein Ersatz für nachvollziehbare Diagnostik."),
    ]),
    ("Ernährung, Verdauung & Regulation", "mikrobiom", [
        ("Ernährungstherapie",
         "Ernährungstherapie ist eine medizinisch begründete, individuell angepasste Beratung bei "
         "Erkrankungen, die durch Ernährung beeinflusst werden oder besondere Kostformen erfordern. "
         "Zu Beginn werden Diagnose, Essgewohnheiten, Beschwerden, Medikamente und vorhandene Befunde "
         "erfasst. Ernährung kann eine ärztliche Behandlung sinnvoll ergänzen, aber nicht jede "
         "Erkrankung heilen. Einseitige Diäten, nicht begründete Verbote und pauschale "
         "Unverträglichkeitstests sind zu vermeiden."),
        ("F.X. Mayr-Medizin und Fastenbegleitung",
         "Konzepte nach F.X. Mayr befassen sich unter anderem mit Essverhalten, Verdauung und zeitweise "
         "angepasster Ernährung. Vor einer möglichen Ernährungsumstellung werden Beschwerden, "
         "Vorerkrankungen und Medikamente geprüft. Strenges Fasten kann Kreislauf, Nährstoffversorgung, "
         "Elektrolyte und Arzneimittelwirkungen beeinflussen. Für eine pauschale Entfernung angeblicher "
         "Giftstoffe gibt es keine überzeugende wissenschaftliche Grundlage."),
        ("Darmgesundheit und Mikrobiom",
         "Der Begriff „Darmsanierung“ ist medizinisch nicht einheitlich definiert. Anhaltende "
         "Verdauungsbeschwerden benötigen zunächst eine ärztliche Ursachenklärung. Für allgemeine "
         "Reinigungs- oder Entgiftungsversprechen fehlt eine belastbare Evidenz. Kommerzielle "
         "Mikrobiom-Tests liefern häufig Werte ohne klare Behandlungskonsequenz; ob eine Untersuchung "
         "sinnvoll ist, hängt von der konkreten Fragestellung ab."),
        ("Colon-Hydro-Therapie",
         "Die Colon-Hydro-Therapie ist eine Darmspülung, bei der Flüssigkeit über den Enddarm "
         "eingebracht und wieder abgeleitet wird. Darmspülungen können Krämpfe, Kreislaufprobleme, "
         "Infektionen, Elektrolytverschiebungen und selten Verletzungen verursachen. Bei "
         "Darmerkrankungen, früheren Operationen sowie Herz- oder Nierenerkrankungen kann das Risiko "
         "erhöht sein."),
        ("Orthomolekulare Medizin",
         "Die orthomolekulare Medizin beschäftigt sich mit Vitaminen, Mineralstoffen und anderen "
         "körpereigenen oder ernährungsbezogenen Substanzen. Eine seriöse Beratung beginnt mit "
         "Ernährungsanamnese, Beschwerden, Medikamenten und bei begründetem Verdacht geeigneter "
         "Diagnostik. Für breit angelegte Hochdosisprogramme zur Vorbeugung oder Behandlung "
         "verschiedenster Krankheiten ist die Evidenz begrenzt. Eine Einnahme nach dem Prinzip "
         "„viel hilft viel“ ist nicht medizinisch begründet."),
        ("Hochdosierte Vitamintherapie",
         "Eine hochdosierte Vitamintherapie führt einzelne Vitamine in Mengen zu, die über der üblichen "
         "Ernährung liegen können. Vor einer möglichen Anwendung sind Indikation, Ernährung, Laborwerte, "
         "Organfunktion, Medikamente und weitere Präparate zu prüfen. Je nach Vitamin sind Überdosierung, "
         "Nieren- oder Leberschäden, Blutungsrisiken und Wechselwirkungen möglich. Während einer "
         "Krebsbehandlung dürfen hochdosierte Präparate nur nach Abstimmung mit dem onkologischen Team "
         "eingesetzt werden."),
    ]),
    ("Manuelle & regulative Verfahren", "haende", [
        ("Osteopathie",
         "Osteopathie umfasst manuelle Untersuchungs- und Behandlungstechniken, bei denen Beweglichkeit, "
         "Gewebe und funktionelle Zusammenhänge beurteilt werden. Ein Termin beginnt mit Anamnese und "
         "körperlicher Untersuchung; anschließend können passende Mobilisations- oder Weichteiltechniken "
         "erwogen werden. Mögliche Einsatzbereiche liegen vor allem bei ausgewählten Beschwerden des "
         "Bewegungsapparats. Akute Verletzungen, neurologische Ausfälle oder andere Warnzeichen müssen "
         "zuerst medizinisch abgeklärt werden."),
        ("Chirotherapie",
         "Chirotherapie bezeichnet ärztliche manuelle Techniken zur Untersuchung und Behandlung bestimmter "
         "Funktionsstörungen des Bewegungsapparats. Nach Gespräch und Untersuchung können kontrollierte "
         "Mobilisationen oder, sofern medizinisch vertretbar, gezielte Impulse eingesetzt werden. Vor allem "
         "Manipulationen an der Wirbelsäule können selten ernste Komplikationen verursachen. Frakturen, "
         "schwere Osteoporose, Gefäßerkrankungen oder neue neurologische Symptome erfordern besondere "
         "Vorsicht beziehungsweise eine andere Abklärung."),
        ("Akupunktur und TCM",
         "Bei der Akupunktur werden feine, sterile Nadeln an ausgewählten Körperstellen gesetzt. Akupunktur "
         "kann nach individueller ärztlicher Beurteilung beispielsweise bei bestimmten Schmerzsyndromen "
         "ergänzend erwogen werden. Die wissenschaftliche Evidenz ist je nach Beschwerdebild unterschiedlich "
         "und traditionelle TCM-Modelle sind nicht mit anatomisch bewiesenen Strukturen gleichzusetzen."),
        ("Neuraltherapie nach Dr. Huneke",
         "Bei der Neuraltherapie werden örtliche Betäubungsmittel an ausgewählte Haut-, Muskel- oder "
         "Nervenbereiche injiziert. Vor jeder möglichen Anwendung sind Diagnose, Medikamente, Allergien, "
         "Blutungsrisiken und die genaue Injektionsstelle zu prüfen. Als invasives Verfahren kann es unter "
         "anderem Blutungen, Infektionen, allergische Reaktionen, Nerven- oder Gefäßverletzungen und selten "
         "eine systemische Reaktion auf das Lokalanästhetikum verursachen."),
        ("Eigenbluttherapie",
         "Bei Formen der Eigenbluttherapie wird Blut entnommen und anschließend unverändert oder aufbereitet "
         "wieder verabreicht. Welche Variante gemeint ist, muss vorab eindeutig geklärt werden. Für viele "
         "beworbene Einsatzgebiete ist ein verlässlicher Nutzen wissenschaftlich nicht belegt. Mögliche "
         "Risiken sind Schmerzen, Blutergüsse, Infektionen, Verunreinigungen und Reaktionen auf zusätzlich "
         "verwendete Stoffe."),
        ("Ozon- und Sauerstofftherapie",
         "Unter Ozon- und Sauerstofftherapie werden unterschiedliche Anwendungen mit Sauerstoff oder einem "
         "Ozon-Sauerstoff-Gemisch zusammengefasst. Für pauschale Aussagen zur Behandlung chronischer "
         "Erkrankungen oder zur Leistungssteigerung fehlt eine belastbare wissenschaftliche Grundlage. "
         "Ozon darf nicht eingeatmet werden, und invasive Anwendungen können zusätzliche Risiken wie "
         "Infektion, Gefäßverletzung oder unerwünschte Reaktionen mit sich bringen."),
        ("Homöopathie",
         "Homöopathie beruht auf einem historischen Behandlungskonzept und verwendet meist stark verdünnte "
         "Zubereitungen, die nach einem ausführlichen Gespräch ausgewählt werden. Eine spezifische "
         "Wirksamkeit homöopathischer Mittel über Placeboeffekte hinaus ist wissenschaftlich nicht belegt. "
         "Homöopathie ersetzt weder Impfungen noch eine notwendige diagnostische, medikamentöse oder "
         "operative Behandlung."),
        ("Hypnotherapie und mentale Medizin",
         "Hypnotherapie nutzt einen Zustand fokussierter Aufmerksamkeit, um Vorstellungen, Wahrnehmungen und "
         "eingeübte Reaktionen therapeutisch zu bearbeiten. Zu Beginn werden Anliegen, gesundheitliche "
         "Vorgeschichte, Ziel und Grenzen besprochen; die betroffene Person bleibt ansprechbar und behält die "
         "Kontrolle. Die Studienlage unterscheidet sich deutlich nach Anwendungsgebiet. Sie ersetzt keine "
         "notwendige psychiatrische, psychotherapeutische oder körpermedizinische Diagnostik und Behandlung."),
    ]),
    ("Spezialisierte Sprechstunden", "wald", [
        ("Hormon- und Stoffwechselmedizin",
         "Bioidentische Hormone besitzen dieselbe molekulare Struktur wie entsprechende körpereigene Hormone. "
         "Vor einer möglichen Behandlung werden Beschwerden, Lebensphase, Vorerkrankungen, familiäre Risiken, "
         "Medikamente und geeignete Befunde eingeordnet. Eine Anwendung kommt nur bei bestätigter medizinischer "
         "Indikation und nach individueller Nutzen-Risiko-Abwägung infrage. „Bioidentisch“ oder „natürlich“ "
         "bedeutet nicht automatisch sicherer."),
        ("Begleitende integrative Onkologie",
         "Eine fachlich zu prüfende Sammelbezeichnung für mögliche ergänzende Maßnahmen während oder nach "
         "einer Krebserkrankung. Ein Beratungsgespräch muss Diagnose, onkologischen Therapieplan, Beschwerden, "
         "Medikamente und sämtliche Nahrungsergänzungsmittel einbeziehen. Ergänzende Verfahren heilen Krebs "
         "nicht nachweislich und dürfen Operation, Bestrahlung oder medikamentöse Standardtherapie niemals "
         "ersetzen oder verzögern."),
        ("Misteltherapie",
         "Bei der Misteltherapie werden Präparate aus Mistelextrakten meist durch Injektionen verabreicht. Vor "
         "einer möglichen ergänzenden Anwendung müssen Krebsart, Therapiephase, Blutwerte, Medikamente und "
         "besondere Risiken mit der behandelnden Onkologie abgestimmt werden. Die Studienlage zu Lebensqualität "
         "und Beschwerden ist uneinheitlich; eine krebsheilende oder tumorverkleinernde Wirkung ist nicht belegt."),
        ("Schmerzmedizin",
         "Schmerztherapie beginnt mit einer ausführlichen Anamnese, körperlichen Untersuchung und, falls "
         "erforderlich, weiterer Diagnostik. Nach ärztlicher Einordnung können medikamentöse und "
         "nichtmedikamentöse Bausteine sowie aktive Bewältigungsstrategien kombiniert werden. Ziele können "
         "bessere Funktion, Schlaf und Teilhabe sein, nicht zwingend vollständige Schmerzfreiheit. Neue "
         "Lähmungen, Brustschmerz, Atemnot oder andere Warnzeichen benötigen sofortige Abklärung."),
        ("Reise- und Flugmedizin",
         "Reise- und flugmedizinische Beratung richtet sich nach Reiseziel, Route, Dauer, Saison, geplanten "
         "Aktivitäten und individuellen Gesundheitsrisiken. Im persönlichen Gespräch werden Vorerkrankungen, "
         "Schwangerschaft, Medikamente, Allergien und der vollständige Impfstatus geprüft. Länderbestimmungen "
         "und medizinische Empfehlungen können sich ändern und müssen aktuell geprüft werden. Gelbfieberimpfungen "
         "dürfen nur an staatlich anerkannten Impfstellen erfolgen; die Bezeichnung der Praxis als offizielle "
         "Gelbfieberimpfstelle muss vor Veröffentlichung aktuell nachgewiesen werden."),
        ("Sportmedizinische Einordnung",
         "Belastbarkeit, Regeneration, Trainingsverträglichkeit und Beschwerden am Bewegungsapparat werden "
         "gemeinsam mit dem übrigen Gesundheitsbild betrachtet. Ob eine spezielle Untersuchung sinnvoll oder "
         "erforderlich ist, hängt von Alter, Vorerkrankungen, Risikofaktoren und geplanter Belastung ab. Eine "
         "pauschale Freigabe zur sportlichen Belastung ist ohne persönliche Beurteilung nicht möglich."),
    ]),
]

# --------------------------------------------------------------------------- #
#  FAQ (Startseite / Ansatz)
# --------------------------------------------------------------------------- #
FAQ_HOME = [
    ("Was ist funktionelle Medizin, und was ist sie nicht?",
     "<p>Funktionelle Medizin ist ein systemorientierter Arbeitsansatz: Beschwerden werden nicht nur "
     "einem Organ zugeordnet, sondern im Zusammenspiel von Ernährung, Verdauung, Hormonen, "
     "Stoffwechsel, Entzündung, Schlaf, Bewegung und Belastung betrachtet.</p>"
     "<p>Sie ist keine eigene Facharztbezeichnung, kein Ersatz für leitliniengerechte Medizin und kein "
     "Heilversprechen. Die Qualität der Evidenz unterscheidet sich je nach Fragestellung und Verfahren "
     "erheblich und wird im Gespräch offen benannt.</p>"),
    ("Ist die Praxis eine Privatpraxis?",
     "<p>Ja. Die Abrechnung erfolgt nach der Gebührenordnung für Ärzte (GOÄ) für Privatversicherte, "
     "Beihilfeberechtigte und Selbstzahler. Ob und in welchem Umfang ein Kostenträger erstattet, hängt "
     "vom jeweiligen Vertrag ab und sollte vorab geklärt werden.</p>"),
    ("Wie lange dauert ein Erstgespräch?",
     "<p>Eine funktionelle Anamnese braucht deutlich mehr Zeit als ein Routinetermin. Der konkrete "
     "Zeitrahmen wird bei der Terminvereinbarung besprochen, damit Vorgeschichte, Befunde und Ziele "
     "vollständig Platz haben.</p>"),
    ("Welche Unterlagen sollte ich mitbringen?",
     "<p>Aktuelle Arztbriefe und Befunde, frühere Laborwerte, eine vollständige Medikamentenliste sowie "
     "eine Liste aller Nahrungsergänzungsmittel und pflanzlichen Präparate. Je vollständiger die "
     "Vorgeschichte, desto gezielter kann die weitere Diagnostik ausfallen.</p>"),
    ("Ersetzt funktionelle Medizin meine bisherige Behandlung?",
     "<p>Nein. Notwendige Diagnostik und leitliniengerechte Behandlung dürfen weder ersetzt noch "
     "verzögert werden. Verordnete Medikamente dürfen nicht eigenmächtig verändert oder abgesetzt "
     "werden. Ergänzende Maßnahmen werden mit den behandelnden Ärztinnen und Ärzten abgestimmt.</p>"),
    ("Werden Laborwerte pauschal in großen Paketen bestimmt?",
     "<p>Nein. Diagnostik wird begründet und auf die Fragestellung bezogen ausgewählt. Pauschale "
     "Testpakete erzeugen häufig Befunde ohne Behandlungskonsequenz und neue Verunsicherung. Nicht "
     "validierte Testverfahren werden nicht als Diagnosegrundlage verwendet.</p>"),
]

# --------------------------------------------------------------------------- #
#  Longevity
# --------------------------------------------------------------------------- #
LONGEVITY_SAEULEN = [
    ("Kraft und Ausdauer", "Bewegung",
     "Muskelkraft und Ausdauer gehören zu den bestuntersuchten Einflussgrößen auf die Jahre danach."),
    ("Stoffwechsel und Ernährung", "Metabolik",
     "Blutdruck, Blutzucker und Fettstoffwechsel entscheiden mehr als jedes Nahrungsergänzungsmittel."),
    ("Schlaf und Regeneration", "Erholung",
     "Schlaf ist keine Restgröße, sondern ein eigener medizinischer Faktor."),
    ("Stress und Psyche", "Belastung",
     "Chronische Belastung verändert Verlauf und Behandelbarkeit vieler Beschwerden."),
    ("Prävention und Früherkennung", "Vorsorge",
     "Die wirksamsten Maßnahmen sind seit Jahrzehnten bekannt. Sie kommen zuerst."),
    ("Umwelt und Alltag", "Exposition",
     "Arbeitsplatz, Wohnumfeld und Bewegungsmuster gehören zur Vorgeschichte."),
    ("Beziehungen und Sinn", "Soziale Faktoren",
     "Soziale Einbindung zählt zu den konsistentesten Gesundheitsfaktoren überhaupt."),
]

LONGEVITY_MESSEN = [
    ("Kardiometabolisches Risiko",
     "Blutdruck, Lipide, Blutzucker, Nieren- und Leberwerte, Blutbild: die belastbarste Datengrundlage."),
    ("Körperzusammensetzung und Funktion",
     "Gewichtsverlauf, Kraft und Belastbarkeit sagen oft mehr aus als ein einzelner Laborwert."),
    ("Entzündung und Mikronährstoffe",
     "Nur bei konkreter Fragestellung. Ein Wert ohne klinischen Bezug erzeugt Verunsicherung."),
    ("Verlauf statt Momentaufnahme",
     "Aussagekraft entsteht durch Wiederholung unter vergleichbaren Bedingungen."),
]

LONGEVITY_NICHT = [
    ("Kein Anti-Aging-Versprechen",
     "Keine ärztliche Maßnahme kann eine Verlängerung der Lebenszeit im Einzelfall zusichern."),
    ("Keine Deutung des „biologischen Alters“",
     "Epigenetische Uhren sind für individuelle Behandlungsentscheidungen nicht validiert."),
    ("Keine Longevity-Medikamente ohne Indikation",
     "Verordnet wird nur bei bestätigter Indikation und nach Nutzen-Risiko-Abwägung."),
    ("Keine Hochdosis-Programme auf Verdacht",
     "Infusionen und Supplement-Protokolle ohne nachgewiesenen Mangel sind nicht begründet."),
]

FAQ_LONGEVITY = [
    ("Was bedeutet Longevity in der Medizin?",
     "<p>Longevity-Medizin richtet den Blick auf die Gesundheitsspanne, also auf die Jahre, "
     "die man funktionsfähig und selbstbestimmt verbringt, und nicht allein auf die "
     "Lebensdauer. Praktisch bedeutet das: Risikofaktoren früh erkennen, Funktion erhalten "
     "und Prävention konsequent umsetzen.</p>"),
    ("Kann eine Longevity-Sprechstunde mein Leben verlängern?",
     "<p>Eine solche Zusage wäre unseriös. Für einzelne Maßnahmen (etwa Blutdruck- und "
     "Lipidkontrolle, Nikotinverzicht, körperliche Aktivität und Krebsfrüherkennung) gibt es "
     "belastbare Daten auf Bevölkerungsebene. Ein individueller Verlauf lässt sich daraus "
     "nicht vorhersagen.</p>"),
    ("Wird mein biologisches Alter bestimmt?",
     "<p>Nein. Kommerzielle Tests zum biologischen Alter oder epigenetische Uhren sind für "
     "individuelle Behandlungsentscheidungen nicht ausreichend validiert und werden hier nicht "
     "als Therapiegrundlage verwendet.</p>"),
    ("Bekomme ich Infusionen oder hoch dosierte Vitamine?",
     "<p>Nur bei bestätigter medizinischer Indikation. Ein nachgewiesener Mangel kann gezielt "
     "behandelt werden. Daraus folgt kein allgemeiner Nutzen hoher Dosierungen; je nach "
     "Substanz sind Überdosierung und Wechselwirkungen möglich.</p>"),
    ("Wie unterscheidet sich das von einem Check-up?",
     "<p>Ein Check-up ist eine Momentaufnahme. Die Longevity-Sprechstunde ergänzt die "
     "Basisvorsorge um die funktionelle Vorgeschichte, um Funktion und Belastbarkeit sowie um "
     "einen Verlauf mit wenigen, überprüfbaren Zielen. Die gesetzlichen Vorsorge- und "
     "Früherkennungsangebote werden dadurch nicht ersetzt.</p>"),
    ("Für wen ist die Sprechstunde nicht geeignet?",
     "<p>Bei akuten Beschwerden, Warnzeichen oder einer ungeklärten Erkrankung steht zuerst die "
     "reguläre Abklärung. Prävention ersetzt keine Diagnostik und darf sie nicht verzögern.</p>"),
]
