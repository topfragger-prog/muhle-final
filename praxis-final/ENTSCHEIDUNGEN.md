# ENTSCHEIDUNGEN

Offene Punkte, die ohne Rückfrage entschieden wurden: was, warum, welche Alternative es gab. Fortlaufend ergänzt.

## Quellen und Arbeitsumgebung

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| E1 | `praxis-neu/` = Repo `topfragger-prog/neue-muhle` | Ordner fehlt in `vermittleract`; Freigabe des Auftraggebers liegt vor | Arbeit nur mit `praxis/` (zu dünn) |
| E2 | Leitfaden B4/B5 rekonstruiert (PLAN.md Abschnitt 4) | Datei existiert in keiner Quelle; der Anhang enthielt nur den Auftrag | Warten auf die Datei (widerspricht „in einem Lauf“) |
| E3 | `_to_delete/` nicht genutzt | nur alte ZIP-Stände, Duplikate der Stadtfotos und unscharfe Verläufe (`ph-*.jpg`), die der Auftrag als Platzhalter ausdrücklich verbietet | Verläufe als Bildersatz |
| E4 | Arbeitsbranch `claude/gallant-davinci-4rhe7x`, kein `feat/praxis-final` | Anweisung des Auftraggebers in der Sitzung | `feat/praxis-final` laut ursprünglichem Auftrag |
| E5 | Pfade: Arbeitsverzeichnis ist `/home/user/muhle-final` (Cloud-Klon von `C:\Users\nette\muhle finale website\`) | Cloud-Sitzung | — |
| E6 | Browsertests mit Node-Playwright statt Python-Playwright | nur Node-Playwright + Chromium installiert | `pip install playwright` + eigener Browser-Download (gegen die Umgebungsregeln) |

## Gestaltung

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| D1 | Palette V2 „Kurpark“ (Tannengrün, Kalkstein, mattes Messing) | ortsbezogen, ärztlich-ruhig, alle Paare AA; weg vom generischen Creme+Schwarz+Gold | V1 Stein & Messing, V3 Nachtblau — beide als Tokensatz hinterlegt |
| D2 | Bodoni Moda + Jost | ui-ux-pro-max liefert keine Empfehlung, die frontend-design/taste standhält (Playfair/Inter, Cormorant/Montserrat) | Cormorant + Montserrat |
| D3 | Kein Filmkorn | taste („kein Korn bei service“) und impeccable („feTurbulence-Korn wirkt amateurhaft“) empfehlen dagegen; Auftrag macht Korn davon abhängig | Korn 4,5 % — Token `--grain` vorbereitet |
| D4 | Logo als echtes Vektor-SVG aus den Glyphen der lokalen Bodoni Moda / Jost nachgebaut (`_build/tools/make_logo.py`) | Quelle hatte nur PNGs; Auftrag verlangt einheitliches SVG + helle Variante | PNG weiterverwenden oder Bitmap nachzeichnen |
| D5 | Kategorie der Bildkapitel unter dem Titel statt als Eyebrow darüber | impeccable bannt Eyebrows ausnahmslos; Auftrag verlangt die Kategorie, nicht deren Position | Eyebrow über dem Titel |
| D6 | Text wird nie per Animation versteckt, nur Bilder werden aufgedeckt | taste verbietet Einblenden beim Scrollen; Auftrag verlangt Bild-Reveals und Selbstheilung | Text-Reveals mit Timeout |
| D7 | Kein Lenis | accessible-animation: Smooth-Scroll ist Tier 1; ScrollTrigger braucht ihn nicht | Lenis nur bei `no-preference` |
| D8 | Logo-Intro nur 1× pro Sitzung; danach View-Transition-Überblendung 250 ms | Auftrag (≤ 300 ms) + page-transition-animation (MPA: View Transitions, ohne JS) | GSAP-Vorhang bei jedem Wechsel (alter Fehler) |
| D9 | Video bekommt einen sichtbaren Pause-Knopf | WCAG 2.2.2 (accessible-animation): Bewegung > 5 s braucht Stopp | nur `prefers-reduced-motion` |

## Inhalte

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| I1 | Keine Zahlen-Kacheln („40+ Therapieverfahren“, „3 Kontinente“, „Vierzig Jahre Medizin“) | nicht in den Quellen belegt; Auftrag: nur belegte Zahlen | als `【…】` setzen — wirkt auf der Startseite unfertig |
| I2 | Zitat „Es gibt nicht die eine Medizin …“ entfällt | keine Quelle, dass Dr. Muhle das gesagt hat | als `【…】` |
| I3 | „Vor Veröffentlichung bestätigen“ nur als HTML-Kommentar `<!-- BESTÄTIGEN: … -->` + `OFFENE-PUNKTE.md` | Auftrag | sichtbarer Kasten (alter Fehler) |
| I4 | Schweizer „ss“ aus praxis-neu in „ß“ korrigiert | deutsche Rechtschreibung | übernehmen |

(Wird in den folgenden Phasen fortgesetzt.)
