# AUDITS

Protokoll aller Prüfläufe (impeccable, web-design-guidelines, Browsertests).

## Phase 3 – Startseite (`index.html`)

### impeccable detect (gerendert, http://127.0.0.1:4173/index.html)

| Lauf | Befund | Bewertung | Maßnahme |
|---|---|---|---|
| 1 | low-contrast: Navigation über hellem Himmel im Video 2,5–2,9 : 1 | **echt** | Schleier im Kopfbereich auf 82 % → 62 % verstärkt |
| 1 | oversized-h1 (81 px, 29 vh) | Gestaltung, aber zu groß | Hero-Schrift auf max. 5rem, Zeile 2 feste Größe |
| 1 | tiny-text 6,72 px (nur statischer Scan) | Fehlmessung: `.42em` wurde gegen 16 px gerechnet | Zeile 2 auf feste `clamp()`-Größe umgestellt |
| 1 | cramped-padding (nur statischer Scan) | Fehlmessung: Innenabstand liegt auf `.wrap` | keine |
| 2 | cream-palette (#F4F2ED) | vom Auftrag verlangt („warme Neutraltöne, kein reines Weiß“) | begründete Ausnahme |

### impeccable audit (Score)

| # | Dimension | Score | Befund |
|---|---|---|---|
| 1 | Accessibility | 4 | Skip-Link zuerst, Tabs mit Pfeiltasten, Pause-Knopf fürs Video, Kontraste nachgerechnet und gemessen |
| 2 | Performance | 3 | Video 4,3 MB (`preload="auto"` nur Modus 1), Fonts vorgeladen; Video ist der größte Posten |
| 3 | Theming | 4 | nur Tokens, drei Paletten umschaltbar |
| 4 | Responsive | 4 | 390/1440 ohne Überlauf, Knöpfe volle Breite mobil |
| 5 | Implementation Integrity | 4 | keine Eyebrows, keine Zahlenkacheln, keine erfundenen Angaben |
| | **Gesamt** | **19/20** | Excellent |

### impeccable polish – Pfad geprüft

- Erster Besuch (mit Logo-Intro): Hauptinhalt + Termin-Knopf sichtbar nach **1,19 s**; Folgeaufruf **0,37 s**.
- Tab 1 = „Zum Inhalt springen“; Kopf wird beim Scrollen hell mit Haarlinie; Modus 2 zeigt Standbild + Platzhalter-Hinweis, Pause-Knopf blendet sich aus.
- Bindestrich-Haarlinie der Bodoni („Baden Baden“) behoben: Striche kommen per `unicode-range` aus Jost.
- Bildkapitel variiert: Quer, Hoch, Quer, Hoch, ganzflächiges Band, 4:3.

## Phase 4 – Ansatz, Longevity, Leistungen, sechs Schwerpunkte

### impeccable detect je Seite (gerendert)

| Seite | Lauf 1 | Maßnahme | Lauf 2 |
|---|---|---|---|
| funktionelle-medizin, longevity, osteopathie, akupunktur-tcm | nur cream-palette | – | nur cream-palette |
| leistungen, ernaehrungsmedizin, hormonmedizin, schmerzmedizin, integrative-onkologie | line-length ~94 Zeichen (Medizinischer Hinweis) | Maß auf 62ch, Hinweis begrenzt | nur cream-palette |

### design-taste-frontend `copy-lint` (kind: service)

- Lauf 1: funktionelle-medizin 4, longevity 6 Gedankenstriche über Budget (2) → in `data.py` durch Komma, Doppelpunkt, Klammer ersetzt.
- Lauf 2: alle Seiten **0 FAIL, 0 WARN**.

### HWG-Scan (Skript über alle Seiten)

Gesucht: hilft, wirkt gegen, heilt/Heilung, Entgiftung, Darmsanierung, Immunsystem, Erfolgsquote, garantiert, Detox, Anti-Aging, Verjüngung, Vorher/Nachher, Dank. Alle Treffer stehen in verneinenden oder abgrenzenden Sätzen („… kann nicht garantiert werden“, „Der Begriff „Darmsanierung“ ist medizinisch nicht einheitlich definiert“). Geändert: „Der Körper entgiftet selbst“ → „Leber und Nieren verarbeiten und scheiden selbst aus“. Interne Sätze („Die medizinischen Inhalte müssen vor der Veröffentlichung … freigegeben werden“, „fachlich zu prüfende Sammelbezeichnung“, Gelbfieber-Nachweis) aus dem sichtbaren Text entfernt und als HTML-Kommentar geführt.

### impeccable audit (Score, alle Phase-4-Seiten)

Accessibility 4 · Performance 4 · Theming 4 · Responsive 4 · Implementation Integrity 3 (viele Bildplätze noch Platzhalter, bewusst) – **19/20**.

## Phase 5 – Über mich, Team, Kontakt, Flugmedizin

### impeccable detect + copy-lint

Alle vier Seiten: nur `cream-palette` (begründet); copy-lint 0 FAIL, 0 WARN.

### impeccable animate (Flugmedizin)

- Fokusmoment: Kondensstreifen zeichnet sich (`stroke-dashoffset`), Flugzeug folgt per MotionPath dem Bogen (2,2 s, einmal).
- Ablauf: Flugzeug zieht beim Scrollen über drei Wegpunkte (ScrollTrigger `scrub: .6`). Lauf 1: Linie lief hinter den Karten → Wegpunkte in eigenen Streifen über den Karten (Desktop) bzw. links daneben (Mobil) verlegt; Bogenhöhe reduziert.
- Wolkenlinien mit sehr leichter Parallaxe (yPercent −8 bis −16).
- Boarding-Pass-Karten: Lauf 1 Überlauf 115 px (3 Spalten in schmaler Spalte) → gestapelt, Abriss rechts mit Perforation; untere Kerbe wurde von späterer Regel überschrieben → Reihenfolge korrigiert.
- Reduced Motion geprüft: kein Intro, Linie vollständig gezeichnet, Flugzeug am Ziel, Routenflugzeug aus, H1 sofort sichtbar, kein Bild verdeckt.

### impeccable adapt (320 / 390 / 768 px, Skript)

- Lauf 1: kein Überlauf; Klickflächen < 44 px: Fußlinks (32 px), Quellenlinks (23 px), „In Google Maps öffnen“ (31 px).
- Lauf 2 nach Korrektur: **0 Klickflächen unter 44 px**, kein Überlauf auf allen Seiten.

## Phase 6 – Rechtsseiten, 404, Sitemap, robots, strukturierte Daten

- Impressum nach § 5 DDG mit ärztlichen Angaben; Datenschutz mit Hosting, Sitzungsspeicher, Chatbot (Anthropic als Auftragsverarbeiter), Google Maps (Zwei-Klick), Terminbuchung; Haftungsausschluss mit medizinischem Hinweis. Alle offenen Angaben als `【…】`, Vorlagen-Hinweis auf jeder Rechtsseite, nirgends „rechtssicher“.
- copy-lint: Impressum, Datenschutz, Haftungsausschluss, 404 – 0 FAIL, 0 WARN.
- SEO-Skript: alle Titel < 65 Zeichen (43–60), alle Beschreibungen 110–175 Zeichen (137–168); Canonical auf allen indexierten Seiten aus `config.DOMAIN`; Team und 404 `noindex`, nicht in der Sitemap.
- JSON-LD je Seite: `MedicalClinic`+`Physician` (Praxis), `WebSite`, `MedicalWebPage`/`WebPage`, `BreadcrumbList`; `FAQPage` auf allen Seiten mit Fragen; `Physician` (Ärztin) auf Über mich. Geo-Koordinaten bewusst weggelassen, bis geprüft.
- 404 mit `<base href="/">`, damit Pfade auch unter tieferen Adressen auflösen.
