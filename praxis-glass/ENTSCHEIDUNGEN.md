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
| G2 | Eigene 3D-Bilder aus Glas und Gold, für jeden Schwerpunkt eine Form | Kein Material im Auftrag, keine Stock-Ärzte. Passt zum Glas | Eigene Fotos, siehe `BILDER.md` |
| G3 | Glas auf Glas ohne eigene Unschärfe | Weniger Rechenlast, sonst ruckelt es auf älteren Geräten | – |
| G4 | Lichtbrechung am Rand nur in Chromium mit Maus | Safari kann es nicht. Das Grundglas ist überall gleich | – |
| G5 | Fester heller Hintergrund mit weichen Ringen | Glas braucht etwas, das durchscheint | – |
| G6 | Einblendungen bewegen nur, sie blenden nie von unsichtbar ein | Text bleibt ohne JavaScript und bei Fehlern lesbar | – |
| G7 | Sequenz ohne JavaScript, bei reduzierter Bewegung und in älteren Browsern als ruhige Übersicht mit vier Bildern | Kein Inhalt geht verloren | – |
| G8 | Am Handy liegt der Pause-Knopf unter der Hero-Platte links, die Chatkugel rechts | Nichts überdeckt sich | – |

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
