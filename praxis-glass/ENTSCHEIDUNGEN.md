# Entscheidungen

Getroffen ohne Zwischenfreigaben, wie beauftragt. `praxis-final/` wurde nicht verändert.

## Fachlich zu bestätigen

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| F1 | „Orthopädie“ bleibt Seitentitel und Menüpunkt, die Fragen sagen offen: Fachärztin für Allgemeinmedizin, Überweisung bei operativen Fragen | Auftrag. „Orthopädie“ ist aber eine Gebietsbezeichnung (Irreführungsrisiko, HWG/Berufsordnung). **Juristisch prüfen** | „Bewegungsapparat“ |
| F2 | Nicht aufgeführt: Colon-Hydro-Therapie, Eigenblut, Ozon, Homöopathie als Leistung, Hochdosis-Vitamine, Misteltherapie | Unbestätigt oder nur mit Risikohinweisen vertretbar. Homöopathie steht als Zusatzbezeichnung unter „Über mich“ | Nach Bestätigung in `lib/leistungen.ts` und `texte/` ergänzen |
| F3 | Keine Preise, auch kein Hinweis auf die GOÄ | Auftrag: keine Kosten | – |
| F4 | Keine FAQ-Daten für Suchmaschinen | Antworten sind noch nicht freigegeben | Nach Freigabe ergänzen |
| F5 | Teamseite und eingebettete Karte entfallen, stattdessen Link zu Google Maps | Nicht im Auftrag. Eine Karte lädt fremde Inhalte | – |
| F6 | Datenschutz und Impressum aus dem Bestand übernommen. Ergänzt um Formular, Doctolib, Hosting (in `texte/recht.ts` mit [NEU] markiert), Haftungsausschluss ins Impressum | Neue Funktionen brauchen neue Absätze. **Juristisch prüfen** | – |
| F7 | Rechtstexte in allen Sprachen nur auf Deutsch, mit Hinweis | Übersetzte Rechtstexte ohne Prüfung sind riskant | Geprüfte Übersetzungen |

## Aufbau

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| A1 | Deutsch ohne Kürzel, sonst `/en`, `/fr`, `/uk`, `/ru`, `/zh`. Gleiche Seitennamen in allen Sprachen | Kurze Hauptadresse, einfacher Sprachwechsel | Übersetzte Adressen |
| A2 | Übersetzungen werden vom Compiler gegen `de.ts` geprüft | Keine vergessenen Texte | – |
| A3 | Eine statische 404-Seite, Sprache kommt aus der Adresse | Braucht keinen Server | – |
| A4 | Alte `.html`-Adressen leiten weiter | Suchmaschinen und Lesezeichen | – |
| A5 | CSS Modules statt Tailwind | Glas braucht viele abgestimmte Eigenschaften an einer Stelle | – |
| A6 | Aufbau und Tonfall an sechs Praxen orientiert, nur Überschriften und Gliederung betrachtet: years.co, aeon.life, buchinger-wilhelmi.com, orthopassion.de, thelongevitypractice.com, dollenberg.de. Nichts übernommen | Auftrag | – |

## Gestaltung

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| G1 | Logo A „Gemeinsamer Stab“: H und M teilen sich einen goldenen Stamm. B „Stab und Bahn“ liegt bei | A bleibt auch bei 26 px lesbar | `public/logo/logo-b.svg` |
| G2 | Dunkle, einheitlich abgestimmte Pexels-Videos auf der ganzen Website statt heller 3D-Bilder | Auftrag. Glas mit 4 bis 30 % Weiß trägt nur helle Schrift, darum sind auch die Unterseiten dunkel | – |
| G3 | Glas auf Glas ohne eigene Unschärfe | Weniger Rechenlast, sonst ruckelt es auf älteren Geräten | – |
| G4 | Lichtbrechung am Rand nur in Chromium mit Maus | Safari kann es nicht. Das Grundglas ist überall gleich | – |
| G5 | Fester Hintergrund aus dunklem Wasser | Hinter jedem Glas liegt ein Bild | – |
| G6 | Einblendungen bewegen nur, sie blenden nie von unsichtbar ein | Text bleibt ohne JavaScript und bei Fehlern lesbar | – |
| G7 | Startseite ohne JavaScript und bei reduzierter Bewegung: dieselben Szenen untereinander mit Standbildern | Kein Inhalt geht verloren | – |
| G8 | Ein Pause-Knopf für alle Filme in der Kopfleiste | Bewegte Bilder müssen anhaltbar sein, auf dem Film selbst stört nichts | – |
| G9 | Glas: Weiß 0.04 / 0.10 / 0.30, Unschärfe 6 / 12 / 22 px wie beauftragt. Zusätzlich dunkelt ein Filter das Bild hinter dem Glas ab (`--hell`) | 4,5:1 ohne weiße Füllung | – |
| G10 | Schrumpft das Video, stehen Name und „Fachärztin für Allgemeinmedizin“ in der Glasfläche | Zeigt sofort, wer behandelt, und ordnet „Orthopädie“ ein | – |
| G11 | Sechs Kacheln, je zwei pro Schwerpunkt, ohne Text | Groß und ruhig. Alle 17 stehen auf „Leistungen“ | `start` in `lib/leistungen.ts` |
| G12 | Höchstens 4 Wörter je Überschrift und 8 je Satz, wird in allen Sprachen automatisch geprüft (`knapp`) | Auftrag | – |
| G13 | Von der alten Startseite umgezogen: Ablauf nach „Leistungen“, Kernqualifikationen und Erfahrung nach „Über mich“, Formular steht auf „Kontakt“ | Auftrag. Entfallen sind nur Kurzsätze, die auf den Unterseiten ausführlicher stehen | – |

## Funktionen

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| T1 | „Termin“ öffnet Doctolib direkt in neuem Tab | Kürzester Weg, keine Verbindung vor dem Klick | Sprung zum Terminbereich |
| T2 | Formular: Versand per SMTP, versteckte Bot-Falle, Herkunftsprüfung, 5 Nachrichten in 10 Minuten je IP. Keine Speicherung | Kein weiterer Dienst nötig, funktioniert ohne JavaScript | Versanddienst mit API |
| T3 | Chat wie `chat.js`: Zustimmung je Seitenaufruf, 1000 Zeichen, 20 Nachrichten, 30 Sekunden. Neu: Feld `lang` | Auftrag | – |
| T4 | Die Chatkugel weicht aus, wenn sie einen Knopf, Link oder ein Feld verdecken würde | Auftrag: nichts verdecken | Feste Position |
| T5 | Video lädt erst nach der Seite. Bei Datensparmodus und reduzierter Bewegung bleibt das Standbild | Schneller Start, Rücksicht | – |

## Während der Prüfung behoben

- Kapitel der Sequenz blieben bei reduzierter Bewegung und ohne JavaScript unsichtbar.
- Überstände bei 320 px in Impressum, Flugmedizin und den kyrillischen Fassungen.
- Hintergrundringe liefen als dunkle Linien durch Überschriften.
- Bilder der Sequenz waren am Handy unscharf.
- 404-Seite meldete Vorleseprogrammen immer Deutsch.
- Überschriften auf „Leistungen“ übersprangen eine Ebene.
