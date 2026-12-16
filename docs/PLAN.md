# PLAN — Website Privatpraxis Dr. med. Hildegard Muhle (`praxis-final/`)

Stand: Phase 1, vor Baubeginn. Alles, was danach anders entschieden wurde, steht in `ENTSCHEIDUNGEN.md`.

---

## 1. Installierte Skills

Geprüft in `.claude/skills/` (Projekt). `~/.claude/skills/` enthält nur den Sitzungs-Skill `session-start-hook`, keinen der Design-Skills.

| Ordner | Version / Quelle | gelesen | Einsatz hier |
|---|---|---|---|
| `frontend-design` | anthropics/skills | ja | Richtung, Typografie, „Spend boldness in one place“ |
| `design-taste-frontend` | tasteskill 2.5.1 (Leonxlnx) | ja | Anti-Slop-Gegenprüfung, `copy-lint` |
| `ui-ux-pro-max` | Python-Datenbank | ja, Suchen ausgeführt | Paletten, Schriftpaare |
| `bencium-controlled-ux-designer` | bencium | ja (SKILL, MOTION-SPEC, ACCESSIBILITY) | WCAG-, Responsive-, Motion-Spezifikation |
| `impeccable` | 4.8.1 | ja (SKILL, craft-floor, audit) | `audit`, `polish`, `animate`, `adapt`, `detect` |
| `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-performance`, `gsap-utils` | greensock | ja | alle JS-Animationen |
| `page-transition-animation` | iart-ai | ja | Seitenübergang (View Transitions) |
| `accessible-animation` | iart-ai | ja | Reduced-Motion-Tiers, Pause-Knopf fürs Video |
| `60fps-animation` | iart-ai | ja | nur transform/opacity/clip-path, kein Layout-Thrashing |
| `svg-animation` | iart-ai | ja | Kondensstreifen, Flugroute, Logo |
| `micro-interaction` | iart-ai | ja | Hover, Aufklapper, Chat |
| `web-design-guidelines` | vercel | ja, Regeln geladen | Regel-Audit Phase 8 |
| `webapp-testing` | anthropics | ja | Browsertests Phase 8 |
| `gsap-web` | iart-ai | überflogen | nur Vanilla-Teile |
| nicht verwendet: `glassmorphism`, `ascii-animation`, `lottie-animation`, `gsap-react`, `gsap-frameworks` | | | laut Auftrag ausgeschlossen |

**Fehlend:** keiner der im Auftrag genannten Skills fehlt.
**Abweichung Werkzeug:** `webapp-testing` setzt Python-Playwright voraus; in dieser Umgebung ist nur Node-Playwright mit Chromium installiert. Die Tests werden deshalb als Node-Skripte nach demselben Muster (Aufklärung → Aktion, Konsole/Netzwerk mitschneiden) geschrieben.

---

## 2. Quellenlage

| Quelle laut Auftrag | Befund | Lösung |
|---|---|---|
| `vermittleract/praxis/` | vorhanden | nur gelesen (Chatbot-Widget, Rechtsseiten, Downloads, Video) |
| `vermittleract/praxis-neu/` | **fehlt** im Repo | ersetzt durch Repo `topfragger-prog/neue-muhle` (Freigabe durch Auftraggeber) |
| `praxis-neu/UEBERGABE-UND-DESIGN-LEITFADEN.md` | **nicht vorhanden**, auch nicht in den ZIPs unter `_to_delete/`; der Anhang „Leitfaden und Review“ enthielt nur erneut den Auftrag | Fehlerprotokoll B4 und Katalog B5 aus Auftrag, README von neue-muhle und eigenem Audit rekonstruiert (Abschnitt 4) |
| `praxis-backend/` | eigenes Repo `topfragger-prog/praxis-backend`, geklont | nur geprüft; Änderungsvorschläge in `ENTSCHEIDUNGEN.md` |
| `neue-muhle/_to_delete/` | drei ältere ZIP-Stände, Geist-Schrift, `ph-*.jpg` (unscharfe Farbverläufe) und `pfr*.jpg` (Duplikate der Stadtfotos) | nichts übernommen: die Verläufe sind genau die „blassen Platzhalter“, die der Auftrag verbietet |

---

## 3. Audit der Vorgänger (`impeccable audit` + `impeccable detect`)

### 3.1 `praxis/` (alter Stand)

| # | Dimension | Score | Befund |
|---|---|---|---|
| 1 | Accessibility | 2 | 16× Kontrast < 4,5:1 (z. B. #9b958e auf #f5f0e8 = 2,6:1), Kicker-Chip über H1 |
| 2 | Performance | 1 | Video 86 MB (4K) direkt eingebunden; GSAP/Lenis per CDN |
| 3 | Theming | 2 | Tokens vorhanden, aber Inter als Primärschrift („overused-font“) |
| 4 | Responsive | 2 | 29× „cramped padding“, kleine UI-Texte |
| 5 | Implementation Integrity | 1 | `picsum.photos`-Bilder (extern), CDN-Skripte, Zahlen wie „15+ Jahre“, „500+ Patienten“ ohne Beleg, Phosphor-Icons extern |
| | **Gesamt** | **8/20** | **Poor** |

**Übernehmen:** Chatbot-Protokoll (`POST /chat {messages}` → `{reply}`), Verlauf nur im Speicher, Escape schließt, Telefon-Rückfall bei Fehler; Werdegangs-Text (Aachen/LMU → Großhadern → NIH → MSKCC → Bühlerhöhe); die drei PDFs.
**Nicht übernehmen:** CDN-Skripte, externe Bilder, Inter, belegfreie Zahlen, `side-tab`-Borders, blinkende Tipp-Punkte, Chat-Widget, das sofort beim Seitenladen DOM und Icons baut.

### 3.2 `praxis-neu` (= `neue-muhle`)

| # | Dimension | Score | Befund |
|---|---|---|---|
| 1 | Accessibility | 2 | 31× niedriger Kontrast, u. a. Grau #4f4f52 auf Gold #b08c42 = 2,6:1; 39× UI-Text < 11 px |
| 2 | Performance | 3 | lokal, Speculation Rules, aber Endlos-Marquee und Filmkorn-Animation |
| 3 | Theming | 3 | Tokens, lokale Schriften |
| 4 | Responsive | 2 | 38× „cramped padding“ |
| 5 | Implementation Integrity | 2 | Eyebrow über fast jeder Überschrift, Zähl-Labels „01–07“ in der Navigation, Statistik-Kacheln „40+ Therapieverfahren / 3 Kontinente“ ohne Beleg, ein Zitat von Dr. Muhle ohne Quelle, Bestätigungskästen sichtbar im Seitentext, Gold-Lichtstrahl über Bildern |
| | **Gesamt** | **12/20** | **Acceptable** |

**Übernehmen:** HWG-sichere Texte aus `data.py` (Systeme, Prinzipien, Ablauf, sechs Schwerpunkte mit Risiken/Gegenanzeigen/Evidenz/FAQ, Spektrum, Longevity), Stammdaten aus `layout.py`, Bildplatz-Prinzip „ein Schlüssel = eine Datei“, Startseiten-Dramaturgie (Hero mit zwei Modi → sechs Bildkapitel → Qualifikationszeile → Abbinder), Bodoni Moda + Jost (lokal, OFL), Stadtfotos, `hero-1080.mp4`, PDFs.
**Nicht übernehmen:** Eyebrows und Zähl-Labels, Statistik-Kacheln, Marquee, Filmkorn-Animation, Gold-Lichtstrahl/Sweep, kursive Display-Headline mit einzeln hervorgehobenem Wort, sichtbare „Vor Veröffentlichung bestätigen“-Kästen, Schweizer „ss“ statt „ß“, Logo-Vorhang bei *jedem* Seitenwechsel.

---

## 4. Rekonstruiertes Fehlerprotokoll (Ersatz für B4) — darf nicht wiederkehren

1. Headline-Splitting verschluckt Leerzeichen („undsicher“, „derLuft“) → SplitText mit `type: "lines,words"`, Test prüft `textContent` gegen das Original.
2. Flugmedizin fehlte im Footer, Team nur auf der Team-Seite → Kopf/Navi/Fuß aus *einer* Vorlage, Team über einen Schalter.
3. Gold-Verläufe, Shimmer, Sweep auf Knöpfen wirkten kitschig → Gold nur als matte Linie/Rahmen/Label.
4. Hero-Video in WhatsApp-Qualität → nur `hero-1080.mp4` (Originalschnitt 1920×1080), kein Ken-Burns; das kurze Logo-Intro nutzt `intro-hm.mp4`.
5. Langsamer Loader bei Seitenwechsel → kurzes Introvideo nur auf der Startseite, sonst 250 ms Überblendung; reduzierte Bewegung überspringt das Intro.
6. Inhalte blieben bei JS-Fehler unsichtbar → Text wird nie versteckt; nur Bilder werden per `clip-path` aufgedeckt, mit Selbstheilung nach Timeout.
7. Blasse Verlaufsflächen statt Platzhalter → getönte Fläche mit Rahmen, Bildsymbol, Motiv und Dateipfad.
8. Interne Notizen im sichtbaren Text → Bestätigungsbedarf nur als HTML-Kommentar + `OFFENE-PUNKTE.md`.
9. Kleiner Goldtext auf hellem Grund → Goldtext nur in der dunklen Variante `--brass-ink` (≥ 5,9:1).

**Bild-Aufdeckungen (Ersatz für B5, aus der README von praxis-neu):** Kammervorhang aus der Mitte, Vorhang von unten, Wischer von links, Weichzeichner, Wischer von rechts — reihum zugeteilt, nie zweimal hintereinander. Weggelassen: Drehung aus der Tiefe (3D, vestibulär), Jalousie (viele Ebenen), Lichtstrahl (Glanz).

---

## 5. Gestaltungsrichtung (frontend-design)

**Thema:** Ärztin in Baden-Baden. Kurstadt, Lichtentaler Allee, Schwarzwaldtannen, Belle-Époque-Fassaden, ärztliche Sorgfalt. Publikum eher älter, liest gründlich, will Vertrauen statt Effekte.

**Das eine Erinnerbare:** die Typografie — große Bodoni-Moda-Schlagzeilen mit optischer Größe, gesetzt wie ein Grandhotel-Briefkopf, dazu die Messinglinie aus dem Logo (Flugbahn), die als Haarlinie durch die Seiten läuft. Alles andere bleibt ruhig.

**Gegencheck gegen generische Muster:** Die erste Fassung (Creme + Serif + Terrakotta) entspricht Muster 1 aus frontend-design. Geändert: Akzent ist mattes Messing, die dunklen Flächen sind ein tiefes Tannengrün statt Schwarz; Grund ist ein kühleres Kalksteinweiß. Keine Eyebrows, keine Zähl-Labels, keine „→“ an Knöpfen, keine Meta-Zeilen mit Mittelpunkten als Schmuck, keine Karten-Raster aus gleichen Kacheln.

**Layout:** linksbündig, Textspalte max. 66 Zeichen; wechselnde Raster (Bild links/rechts, 7/5 und 5/7, ganzflächige Bildbänder); jeder Textblock hat ein Bild oder einen Rahmen neben sich. Abschnittsabstand `clamp(2.6rem, 4.2vw, 4.8rem)`.

```
Startseite (1440)                         Unterseite (1440)
┌──────────────────────────────────┐      ┌──────────────────────────────────┐
│ Logo        Navigation    Termin │      │ Logo        Navigation    Termin │
│                                  │      │ H1 (Bodoni, 2 Zeilen)  │ Bild    │
│  VIDEO (ganzflächig)             │      │ ein Satz, ein Knopf    │ 4:5     │
│  [FM | Longevity]                │      ├──────────────────────────────────┤
│  Schlagzeile                     │      │ Text 5 │ Bild 7  (wechselnd)     │
│  [Termin vereinbaren]            │      │ ganzflächiges Bildband           │
├──────────────────────────────────┤      │ Rahmen │ Aufklapper (Risiken…)   │
│ Bild 7 │ Kapitel 5   (×6, wechselnd)    │ Abbinder Termin (dunkel)         │
│ Qualifikationszeile (Haarlinien) │      │ Fuß                              │
│ Abbinder Termin + Sprechzeiten   │      └──────────────────────────────────┘
│ Fuß                              │
└──────────────────────────────────┘
```

---

## 6. Schriften (ui-ux-pro-max → frontend-design → taste)

`ui-ux-pro-max` (Suchen „elegant classic editorial serif luxury“, „medical trustworthy elegant serif“, Design-System „private medical practice luxury elegant warm“) lieferte: Cormorant/Montserrat, Playfair Display/Inter, Cormorant Garamond/Libre Baskerville, Figtree/Noto Sans.

- Playfair/Inter und Montserrat sind die Standardpaare, die frontend-design ausdrücklich als „default families“ ablehnt; Inter wurde im alten Stand als „overused-font“ markiert.
- Cormorant hat für ein älteres Publikum zu feine Strichstärken in kleinen Größen.
- Figtree/Noto ist medizinisch, aber „Software-Startup“.

→ **Keine eindeutige Empfehlung, die den Skills standhält.** Es gilt der Stand aus praxis-neu: **Bodoni Moda Variable** (Überschriften, `opsz` 6–96, `wght` 400–900) und **Jost Variable** (Lauftext, `wght` 100–900), beide OFL, lokal aus `assets/fonts/`. Bodoni mit `font-optical-sizing: auto` (große Größen = feine Haarstriche, kleine = robust), Jost Lauftext 400 bei 1.125rem/1.65.

**Skala (Major Third 1,25, fluide):** Text 1.125rem · klein 0.9375rem (nie unter 15 px für Inhalt, 14 px für Fußnoten) · H3 1.5rem · H2 clamp(2rem, 3.4vw, 3rem) · H1 clamp(2.5rem, 5.6vw, 4.75rem) · Hero clamp(2.75rem, 6.8vw, 5.75rem). Tracking Überschriften −0.015em, `text-wrap: balance`, `hyphens: auto` im Lauftext.

---

## 7. Farbe (ui-ux-pro-max → drei Varianten, nachgerechnet)

Ausgangszeilen der Datenbank: **Luxury/Premium Brand** (Primary #1C1917, Secondary #44403C, Accent #A16207, Background #FAFAF9) und **Hotel/Hospitality** (Primary #1E3A8A, Accent #A16207). „Medical Clinic“ (Türkis/Grün) und „Beauty/Spa“ (Pink/Lavendel) passen nicht zu „seriöse Privatärztin“. Angepasst an die Regeln: kein Reinweiß, kein Reinschwarz, Gold matt und dunkler, damit es als Text taugt.

Kontrast nach WCAG 2.1 (relative Luminanz), berechnet mit Skript:

| Paarung | V1 Stein & Messing | V2 **Kurpark** (gewählt) | V3 Nachtblau |
|---|---|---|---|
| Text auf Grund | #1F1B18/#F7F4EE 15,58 | #1E2622/#F4F2ED **13,85** | #1C2130/#F6F4EF 14,59 |
| Text auf Fläche | 14,03 | #1E2622/#EAE6DE **12,45** | 13,34 |
| Sekundärtext auf Grund | 8,56 | #48514B **7,35** | 7,32 |
| Sekundärtext auf Fläche | 7,71 | **6,61** | 6,69 |
| Goldlabel klein auf Grund | 6,62 | #6B5222 **6,57** | 6,56 |
| Goldlabel klein auf Fläche | 5,96 | **5,91** | 6,00 |
| Goldlinie/Rahmen (UI, ≥ 3) | 3,81 | #977638 **3,78** | 3,68 |
| Text auf Dunkel | 13,75 | #F0ECE2/#22332B **11,29** | 12,63 |
| Sekundär auf Dunkel | 8,97 | #C5C9BE **7,91** | 8,67 |
| Gold auf Dunkel | 7,15 | #C6A766 **5,79** | 6,60 |
| Platzhalter-Text auf Platzhalterfläche #DCD5C7 | — | #48514B **5,63** / Gold #6B5222 **5,04** | — |
| Knopftext Grund auf Tannengrün | — | #F4F2ED/#22332B **11,91** | — |

Alle drei Varianten bestehen AA (≥ 4,5 Text, ≥ 3 Großschrift/UI). **Gewählt: V2 „Kurpark“** — Tannengrün und Kalkstein sind ortsbezogen (Schwarzwald, Kurpark, Lichtentaler Allee), wirken ärztlich-ruhig statt modisch, und unterscheiden die Seite von Creme+Schwarz+Gold, das jede Luxusmarke trägt. V1 bleibt als Tokensatz `[data-palette="stein"]`, V3 als `[data-palette="nacht"]` hinterlegt; Umschalten = ein Attribut am `<html>` in `_build/config.py`.

Hero-Text über Video: Schlagzeile #F0ECE2 auf Video mit Tannengrün-Schleier (unten 72 %, oben 30 %). Schlechtester Fall heller Himmel #E0E0E0 unter 72 % Schleier → Mischfarbe ≈ #505955 → **6,14 : 1** (bei nur 65 % Schleier noch 4,94 : 1).

---

## 8. Spezifikation nach bencium-controlled-ux-designer

**WCAG 2.1 AA**
- Kontrast laut Tabelle; Fokusring 2 px `--brass-ink` + 2 px Abstand, nie entfernt; `:focus-visible`.
- Landmarks `header/nav/main/footer`, Skip-Link als erstes Fokusziel, eine H1 pro Seite, Überschriften ohne Sprung.
- Klickflächen ≥ 44 × 44 px außerhalb von Fließtext.
- Aufklapper als `<details>/<summary>` (ohne JS bedienbar, Inhalt vollständig im HTML).
- Hero-Umschalter als Tablist mit Pfeiltasten; Video mit sichtbarem Pause-Knopf (WCAG 2.2.2, Video > 5 s).
- Formulare (Chat) mit sichtbaren Labels, Fehlermeldung am Feld, `aria-live` für Antworten.
- `lang="de"`, Abkürzungen ausgeschrieben, deutsche Anführungszeichen.

**Responsive** (mobile first, Breakpoints nach Inhalt): 390 · 720 · 1024 · 1280 · 1440+. Container `min(100% - 2×Rand, 76rem)`, Rand `clamp(1.25rem, 4vw, 3rem)`. Unter 720 px: eine Spalte, Text vor Bild, Knöpfe volle Breite, Vollbild-Menü. Kein horizontales Überlaufen bei 320/390/1440.

**Motion** (Profile aus MOTION-SPEC, Kurven auftragsgemäß eigen):
| Rolle | Dauer | Kurve |
|---|---|---|
| Hover/Press | 150 ms | `--ease-out: cubic-bezier(.22,1,.36,1)` |
| Aufklapper | 300 ms | `--ease-out` |
| Bild-Aufdeckung | 900 ms | `--ease-reveal: cubic-bezier(.65,.05,.2,1)` |
| Seitenübergang | 250 ms Überblendung | `--ease-out` |
| Logo-Intro (1× pro Sitzung) | 900 ms + 300 ms Ausblendung | `--ease-out` |
Tiers (accessible-animation): Tier 1 entfällt bei `reduce` (Parallaxe, MotionPath, Bild-Wischer, Intro, Video-Autoplay); Tier 2 wird zur kurzen Überblendung; Tier 3 bleibt (Fokus, Farbe). Alle Bewegungen stehen hinter `@media (prefers-reduced-motion: no-preference)` bzw. `gsap.matchMedia()`.

---

## 9. Gegenprüfung design-taste-frontend

Art: **service** (Arztpraxis, „People are hired“). Hauptaktion: **Termin vereinbaren**. Regler laut Auftrag: Variance mittel, Motion niedrig–mittel, Density niedrig.

Geprüft und eingehalten: eine Hauptaktion je Bildschirm, gleiche linke/rechte Kanten, keine Bildunterschriften unter Fotos, Fotos statt Effekte, Hero tritt einmal auf, ein „dealt moment“ je Seite (Startseite: Modus-Umschalter; Flugmedizin: Flugroute), keine Kacheln/Zeilen, die beim Scrollen einblenden, kein Violett, Hover: Fotos zoomen 1,02 im Rahmen, Unterstreichungen zeichnen sich, Knöpfe geben beim Drücken nach. Konflikte siehe Abschnitt 12.

---

## 10. Struktur und Navigation

**Hauptnavigation (Kopf):** Funktionelle Medizin · Longevity · Leistungen · Über mich · Flugmedizin · Kontakt · Knopf „Termin vereinbaren“. Team erscheint dort, sobald `TEAM_SICHTBAR = True`.
**Fuß (alle Seiten identisch, aus einer Vorlage):** Praxis (Anschrift, Telefon, Fax, E-Mail, Sprechzeiten) · Medizin (Funktionelle Medizin, Longevity, Leistungen, sechs Schwerpunkte) · Praxis (Über mich, [Team], Flugmedizin, Kontakt) · Rechtliches (Impressum, Datenschutz, Haftungsausschluss) · Praxis-Assistent (öffnet Chat).

Seiten: `index` · `funktionelle-medizin` · `longevity` · `leistungen` · `ernaehrungsmedizin` · `hormonmedizin` · `schmerzmedizin` · `osteopathie` · `akupunktur-tcm` · `integrative-onkologie` · `ueber-mich` · `team` (nicht verlinkt, `noindex` solange verborgen) · `flugmedizin` · `kontakt` · `impressum` · `datenschutz` · `haftungsausschluss` · `404` · `sitemap.xml` · `robots.txt`.

---

## 11. Technik

**Gemeinsame Vorlagen:** kleiner Build in Python (nur Standardbibliothek) unter `_build/`:
- `config.py` — **die eine Stelle** für Domain, Team-Schalter, Terminziel, Chat-Backend-URL, Palette.
- `site.py` — Kopf, Navigation, Fuß, Logo, Bildplatz-Funktion, SEO-Kopf, JSON-LD.
- `content_*.py` — Texte je Seitengruppe.
- `build.py` — schreibt alle HTML-Dateien, `sitemap.xml`, `robots.txt`, `assets/js/config.js`, `assets/BILDER.md`.
Aufruf: `python3 _build/build.py`. Die erzeugten HTML-Dateien liegen fertig im Repo; ohne Python kann man sie auch direkt bearbeiten (dann nicht neu bauen). Alternative (Eleventy/Astro) verworfen: Node-Abhängigkeit, die die Praxis nicht selbst bedienen kann.

**Bilder:** Schlüssel → `assets/img/<schlüssel>.jpg`. Fehlt die Datei beim Bauen, entsteht ein deutlicher Platzhalter (getönte Fläche `--paper-3`, 1 px Messingrahmen, Bildsymbol, Motiv, Dateipfad). `assets/BILDER.md` wird mit Status erzeugt.

**JS:** `assets/js/main.js` (Menü, Hero-Modi, Video-Pause, Maps-Zwei-Klick, Chat-Starter), `assets/js/motion.js` (alle GSAP-Animationen hinter `gsap.matchMedia`), `assets/js/chat.js` + `assets/css/chat.css` (erst nach Klick dynamisch geladen). GSAP 3.13.0 lokal in `assets/vendor/`. **Kein Lenis**: accessible-animation stuft Smooth-Scroll als Tier 1 ein, ScrollTrigger braucht ihn nicht, der Gewinn steht in keinem Verhältnis zum Risiko für ältere Nutzer.

**Seitenübergänge:** View Transitions für Mehrseiten-Navigation (`@view-transition { navigation: auto }`, 250 ms Überblendung) — reines CSS, ohne JS lauffähig, bei `reduce` aus. **Logo-Intro** nur beim ersten Seitenaufruf der Sitzung (`sessionStorage`), Logo zeichnet sich per `stroke-dashoffset`, verschwindet spätestens nach 1,2 s; CSS-Animation beendet es auch ohne JS (Selbstheilung).

**Ohne JS:** alle Inhalte sichtbar, Aufklapper funktionieren, Hero zeigt Modus 1, Umschalter wird erst mit JS eingeblendet, Maps-Platzhalter verlinkt auf Google Maps in neuem Tab.

**Chatbot:** Starter-Knopf statisch im HTML. Klick → lädt `chat.js`/`chat.css` von der eigenen Domain → Hinweis + Checkbox „Ich habe den Hinweis gelesen“ → erst dann Eingabefeld aktiv → erst beim Senden `fetch` an `CHAT_ENDPOINT`. Starter weicht aus, sobald der Fuß sichtbar ist (im Fuß steht ein eigener Knopf), damit nichts überdeckt wird.

**Termin-Knopf:** alle Termin-Knöpfe tragen `data-booking`; Ziel aus `config.py` (`kontakt` | `telefon` | `chat` | `extern`). Voreinstellung `kontakt` (→ `kontakt.html#termin`). Doctolib nur nach Freigabe.

---

## 12. Skill-Konflikte und Lösung (Auftrag hat Vorrang)

| Skill sagt | Auftrag sagt | Lösung |
|---|---|---|
| taste: Hausregel 9 — keine Hausnummer, keine echte Telefonnummer, Kontakte auf `.example` | feste Praxisdaten | echte Praxisdaten; Regel gilt für Demo-Seiten, nicht für eine echte Praxis |
| taste: keine Platzhalter/Notizen sichtbar, nie leere Bildfläche | fehlende Bilder als **deutlich erkennbare** Platzhalter | Platzhalter sichtbar, aber gestaltet (Rahmen, Symbol, Motiv, Pfad) |
| taste: lizenzierte Stockfotos per Live-Suche als Ersatz | keine Stockfotos ohne Bezug, keine externen Bilder | keine Stockfotos |
| taste: kein Korn/Print für „service“; impeccable: `feTurbulence`-Korn wirkt amateurhaft | Filmkorn ~4,5 % **falls der Skill nichts anderes empfiehlt** | **kein Filmkorn** (die Skills empfehlen anderes); Token `--grain` vorbereitet, Wert 0 |
| taste: keine Elemente, die beim Scrollen einblenden | abwechslungsreiche Bild-Reveals | nur **Bilder** werden aufgedeckt (`clip-path`), Text nie; Reveals einmalig, nicht scroll-gekoppelt |
| taste: eine Sektion pro Bildschirm (Höhen-Gate) | moderate Abstände, kurze Texte | Rhythmus nach Inhalt, Abstand laut Auftrag; Gate wird nicht als Pflicht gefahren |
| frontend-design/impeccable: keine Eyebrows/Labels über Überschriften, keine Versalien-Labels | Bildkapitel mit „Kategorie“ | Kategorie steht **unter** dem Titel als normale Textzeile in `--brass-ink`, gemischte Schreibung, kein Tracking |
| bencium: Entscheidungen erst erfragen | „ohne Rückfragen, alles in einem Lauf“ | Entscheidungen dokumentiert in `ENTSCHEIDUNGEN.md` |
| impeccable `init`: PRODUCT.md per Interview | keine Rückfragen | PRODUCT.md aus dem Auftrag abgeleitet, Annahmen markiert |
| ui-ux-pro-max: Stil „Liquid Glass“, Google-Fonts-URLs, `back.out`-Stagger | Datenschutz, matt, ruhig | ignoriert; Schriften lokal, eigene Kurven, kein Glas |
| bencium MOTION-SPEC: `ease-in-out` für Übergänge | kein `ease-in-out` | nur eigene `cubic-bezier`-Kurven |
| accessible-animation: Autoplay > 5 s braucht Pause | `<video autoplay muted loop>` | Autoplay bleibt, plus sichtbarer Pause-Knopf; bei `reduce` startet das Video nicht |
| web-design-guidelines: Links sollen `→` nicht als Ersatz nutzen etc. | — | kein Konflikt |

---

## 13. Animationsplan je Seite

| Seite | Moment | Technik | Reduced Motion |
|---|---|---|---|
| alle | Logo-Intro (1× Sitzung), Seitenübergang | CSS + View Transitions | entfällt |
| alle Unterseiten | H1 in Zeilen aus Maske (SplitText `lines,words`, 70 ms versetzt), Lede+Knopf zeitgleich | GSAP | sofort sichtbar |
| alle | Bild-Aufdeckungen reihum (5 Varianten) | GSAP + ScrollTrigger `once` | sofort sichtbar |
| Startseite | Hero-Modus-Umschalter: Video/Schlagzeile überblenden (400 ms), Hero gemeinsam eingeblendet | GSAP | Wechsel ohne Überblendung, Video pausiert |
| Flugmedizin | Kondensstreifen per `stroke-dashoffset` + Flugzeug per MotionPath auf dem Bogen; Flugzeug zieht beim Scrollen über drei Wegpunkte; Wolkenlinien mit leichter Parallaxe; Boarding-Pass-Karten mit Perforation | GSAP MotionPath, ScrollTrigger `scrub` | Linie fertig gezeichnet, Flugzeug am Ziel, keine Parallaxe |
| Hover | Foto 1,02 im Rahmen, Linie zeichnet sich unter Links, Knopf drückt 0,98 | CSS | Farbe bleibt, keine Bewegung |
