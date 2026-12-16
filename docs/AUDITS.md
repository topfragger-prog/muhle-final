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

## Phase 8 – Prüfung

### 8.1 web-design-guidelines (Vercel, Regeln frisch geladen)

Geprüft per Code-Durchsicht und Suche über `assets/css/*.css`, `assets/js/*.js`, `_build/*.py` und alle erzeugten HTML-Dateien.

```text
## assets/css/main.css
assets/css/main.css – kein touch-action/-webkit-tap-highlight-color gesetzt → ergänzt für a, button, summary, label, [role=tab]
assets/css/main.css – Menü ohne overscroll-behavior: contain → ergänzt
assets/css/main.css – Chat-Starter/Menü ohne env(safe-area-inset-*) → ergänzt
assets/css/main.css – main:focus { outline: none } → begründet: Ziel des Skip-Links, kein Bedienelement
assets/css/main.css – Hero-Video lief ohne JS auch bei reduzierter Bewegung → per CSS ausgeblendet, Standbild darunter

## assets/css/chat.css
assets/css/chat.css – Verlauf/Hinweis ohne overscroll-behavior: contain → ergänzt
assets/css/chat.css – lange Wörter/URLs in Nachrichten → overflow-wrap: anywhere
assets/css/chat.css – Vollbild-Panel mobil ohne Safe-Area → ergänzt

## assets/js/chat.js
assets/js/chat.js – Textfeld ohne name/autocomplete → name="nachricht" autocomplete="off"

## _build/vorlage.py
_build/vorlage.py – theme-color (#22332B) passte nicht zum Seitengrund → #F4F2ED
_build/vorlage.py – Markenname ohne translate="no" → an Logo-Links ergänzt

## alle HTML-Seiten
✓ kein transition: all · kein user-scalable/maximum-scale · alle <img> mit width/height, unter dem Falz lazy, Hero mit fetchpriority
✓ Icon-Knöpfe mit aria-label (Chat schließen), dekorative SVGs aria-hidden, Skip-Link, Überschriften ohne Sprung
✓ „…“ statt „...“, typografische Anführungszeichen, Ladezustand „Antwort wird geschrieben …“
✓ Fonts vorgeladen mit font-display: swap; Video autoplay muted loop playsinline mit Standbild + Pause-Knopf
```

Begründet nicht umgesetzt: „Title Case für Überschriften“ und „& statt and“ gelten fürs Englische; Deutsch folgt der Satzschreibung. „URL spiegelt Zustand“ (Hero-Modus) – bewusst nur im Sitzungsspeicher, weil der Modus eine Ansichtsvorliebe ist und keine Seite. „Absenden bleibt aktiv bis zur Anfrage“: „Assistent starten“ ist bis zur Zustimmung deaktiviert – das ist die verlangte aktive Einwilligung, kein Formular-Absenden.

### 8.2 impeccable detect

| Lauf | Werkzeug | Ergebnis |
|---|---|---|
| 1 | `detect .` (Ordner, statisch) | 94 Treffer: 92× cramped-padding (statischer Scan löst `calc()/var()/clamp()` nicht auf), 1× low-contrast und 1× buried-raster auf der Startseite (Text über Video, ausgeblendeter Modus 2) |
| 2 | nach Umstellung von `.wrap`, Abständen, Rahmen (ENTSCHEIDUNGEN P3) und begründeten Ausnahmen (P4) | **0 Treffer** |
| 3 | gerendert, alle 18 Seiten | Lauf 1: line-length auf Impressum/Datenschutz/Haftungsausschluss (> 80 Zeichen) → Spalte 38rem; Lauf 2: **0 Treffer auf allen Seiten** |

`npx impeccable detect .` selbst konnte nicht laufen (Paket-Download abgelehnt, ENTSCHEIDUNGEN P1); verwendet wurde der identische Detektor aus dem installierten Skill.

### 8.3 webapp-testing (Browsertest, `_pruefung/browsertest.cjs`)

- 18 Seiten × 390 px und 1440 px = **36 Prüfungen, 0 Befunde** im letzten Lauf (Lauf 1: 3 px Überlauf Hormon-Seite 390 px, H1 Onkologie > 3 Zeilen – behoben; ein abgebrochener Video-Request war ein Seitenwechsel-Abbruch `ERR_ABORTED`, Video lädt mit 200).
- Screenshots aller Seiten nach Durchscrollen: Kontaktbögen `_pruefung/uebersicht-1440.jpg`, `_pruefung/uebersicht-390.jpg`.
- Chat: geöffnet, Hinweis + Zustimmung erzwungen, Testfrage gestellt (`_pruefung/chat-hinweis-390.jpg`, `_pruefung/chat-antwort-390.jpg`). Ohne API-Schlüssel nur gegen ein **simuliertes** Backend; Live-Test steht aus (OFFENE-PUNKTE 6).
- Maps-Zwei-Klick: vor dem Klick 0 externe Anfragen, nach Klick iframe `google.com/maps` (`_pruefung/maps-nach-klick.jpg`, Antwort im Test simuliert).

### 8.4 Prüfliste Abschnitt 9

**Technisch**
- [x] alle internen Links und Pfade auflösbar – `_pruefung/links.py`: 959 Verweise, 0 Fehler
- [x] keine Konsolenfehler auf keiner Seite (36/36)
- [x] kein horizontales Überlaufen bei 390 und 1440 px (`scrollWidth − clientWidth = 0`, zusätzlich 320 und 768 px)
- [x] berechnete `font-family` geprüft: H1 „Bodoni Moda“, Text „Jost“ auf allen 36; beide Schriften laut `document.fonts` geladen
- [x] Network: ohne Klick nur eigene Domain (36/36); extern nur Maps nach Klick und Chat nach Zustimmung + Senden
- [x] ohne JavaScript lesbar (H1 sichtbar, keine verdeckten Bilder, Aufklapper als `<details>`, Umschalter verborgen); `prefers-reduced-motion` getestet (kein Intro, nichts verdeckt, Video steht, Pause-Knopf aus)
- [x] Hauptinhalt < 1,5 s: Erstbesuch mit Logo-Intro **1,18 s**, Folgeaufruf **0,36 s**, Unterseite **0,06 s**; Intro nur beim ersten Besuch (zweiter Aufruf ohne `has-intro`)
- [x] vor Screenshots durchgescrollt

**Inhalt**
- [x] keine internen Notizen im sichtbaren Text (Suche nach „VOR VERÖFFENTLICHUNG/BESTÄTIGEN/TODO“: 0)
- [x] keine Zähl-Labels; keine Überschrift über drei Zeilen (36/36)
- [x] kein Abschnitt über 50 Wörter ohne Bild, Rahmen oder Liste daneben (Skriptprüfung 36/36; Rechtsseiten ausgenommen, dort verlangt der Auftrag die schmale Textspalte)
- [x] HWG-Formulierungen durchgesehen (Phase 4, Skript + Kontextprüfung); SplitText-Überschriften behalten alle Leerzeichen (13 geprüft, 0 Abweichungen)

**SEO**
- [x] Titel < 65 Zeichen (43–60), Beschreibung 110–175 Zeichen (137–168) – zusätzlich als Build-Abbruchbedingung in `vorlage.page()`
- [x] Canonical, Open Graph, JSON-LD aus `config.DOMAIN`

**Automatisch**
- [x] web-design-guidelines: alle Befunde behoben oder begründet (8.1)
- [x] impeccable detect: 0 offene Treffer (8.2; mit dem Skill-eigenen Detektor statt `npx`)
- [x] webapp-testing: alle Seiten 390/1440, Screenshots, Chat geöffnet + Testfrage (simuliert), Maps-Zwei-Klick getestet
