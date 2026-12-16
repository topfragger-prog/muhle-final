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
| D6 | **Aktualisiert (Branch startseite-ueberarbeitung):** Text wird nie per Animation versteckt oder verschoben; animiert werden nur Bilder (`opacity`, `transform`, `clip-path`). Das gilt auch für das Storytelling nach dem Hero: Kapiteltexte stehen immer lesbar im Dokument, nur die Bildbühne blendet über. Bei `prefers-reduced-motion`, ohne JavaScript und unter 64 rem entfällt die Bühne, die Kapitel stehen untereinander mit eigenem Bild. Der Hero-Wechsel zwischen den drei Modi blendet Headline und Knopf per `opacity` ein, ohne Layoutänderung. | taste verbietet Einblenden beim Scrollen; Auftrag verlangt Bild-Reveals, Selbstheilung und Lesbarkeit ohne Bewegung | Text-Reveals mit Timeout; Texte der inaktiven Kapitel abdunkeln |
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


## Chatbot und Backend (Phase 7)

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| B1 | Widget-Skript und -Stil werden erst beim ersten Klick geladen (`assets/js/chat.js`, `assets/css/chat.css`, eigene Domain) | Auftrag: ohne Klick nichts laden, keine Verbindung | Widget immer laden, nur Verbindung verzögern |
| B2 | Zustimmung per Checkbox + „Assistent starten“; gilt nur für die aktuelle Seite (nicht gespeichert) | keine zusätzliche Speicherung im Browser, Datenschutzerklärung bleibt schlank | Zustimmung in sessionStorage merken |
| B3 | `CHAT_ENDPOINT` in `_build/config.py` leer gelassen | Backend-Adresse ist noch unbekannt; leer = Assistent öffnet, sendet nichts und verweist auf Telefon/E-Mail | erfundene Adresse eintragen |
| B4 | Kein blinkender Tipp-Indikator, stattdessen Text „Antwort wird geschrieben …“ | impeccable markierte „pulsing-dot“ im alten Stand; ruhiger | animierte Punkte |
| B5 | Terminziel bleibt `kontakt` (kontakt.html#termin); Umstellung auf `chat`, `telefon` oder `extern` in `config.py` | Auftrag: Doctolib nur nach Freigabe | Doctolib-Link |

### Prüfung `praxis-backend` (Stand Commit `940e131`, nur gelesen, nichts committet)

**Verhalten laut Auftrag – vorhanden und nicht abgeschwächt** (`src/chat/practice-context.ts`, `chat.service.ts`):
- beantwortet nur Praxisfragen (Leistungen, Sprechzeiten, Adresse, Parken) ✔
- sammelt Name, Kontakt, Anliegen, Wunschzeitraum und ruft erst dann `submit_appointment_request` → E-Mail an `PRACTICE_EMAIL`; „Erfinde KEINE konkreten Termine … du buchst nicht selbst“ ✔
- keine medizinischen Ratschläge, bietet stattdessen Termin an ✔
- erfindet nichts, verweist bei Unwissen auf Anruf; Platzhalter `[ … ]` gelten als unbekannt ✔
- Notfall → 112, dann keinen Termin aufnehmen ✔
- API-Schlüssel nur aus `process.env.ANTHROPIC_API_KEY`; `.env` steht in `.gitignore` ✔; im Frontend kein Schlüssel (geprüft per Suche) ✔

**Nötige Konfigurationsänderungen – bitte im Backend-Repo übernehmen:**

1. **`.env.example` anlegen** (ohne Werte, damit klar ist, was gesetzt werden muss):
   ```
   ANTHROPIC_API_KEY=
   PORT=3000
   CORS_ORIGIN=https://www.drmuhle.com,https://drmuhle.com
   SMTP_HOST=【…】
   SMTP_PORT=587
   SMTP_SECURE=false
   SMTP_USER=【…】
   SMTP_PASS=【…】
   SMTP_FROM=【…】
   PRACTICE_EMAIL=praxis@drmuhle.com
   ```
   Der echte Schlüssel kommt ausschließlich in `praxis-backend/.env`.
2. **CORS geschlossen starten** (`src/main.ts`). Heute: `app.enableCors({ origin: process.env.CORS_ORIGIN })` – ist die Variable nicht gesetzt, erlaubt das `cors`-Paket **jede** Herkunft (`*`), und fremde Seiten könnten das Backend auf Kosten der Praxis nutzen. Vorschlag:
   ```ts
   const origins = (process.env.CORS_ORIGIN ?? '').split(',').map((s) => s.trim()).filter(Boolean);
   app.enableCors({ origin: origins.length ? origins : false, methods: ['POST'], allowedHeaders: ['Content-Type'] });
   ```
3. **Backend-URL im Frontend**: eine Stelle, `praxis-final/_build/config.py` → `CHAT_ENDPOINT = "https://<backend-host>/chat"`, danach `python3 _build/build.py`. Muss zu `CORS_ORIGIN` passen.

**Empfehlungen (nicht zwingend, keine Umbauten vorgenommen):**
- Modellkennung prüfen: `MODEL = 'claude-sonnet-5'` in `chat.service.ts`; aktuelle Kennungen sind z. B. `claude-sonnet-5-5` oder (günstiger) `claude-haiku-5-5`.
- Missbrauchsschutz: `@nestjs/throttler` (z. B. 20 Anfragen/10 min je IP), Begrenzung von Nachrichtenlänge und Verlauf im Controller (das Widget sendet höchstens 20 Nachrichten à 1 000 Zeichen).
- `practice-context.ts` bereinigen: zwei verirrte Zeichenfolgen `"]` (Öffentliche Verkehrsmittel, Termin absagen), Tippfehler „abgeholt abhol bereit“, doppeltes `@Injectable()` in `chat.service.ts`.
- **HWG-Abgleich des Bot-Wissens mit der Website**: Der Prompt nennt „Detox & F.X. Mayr-Kur“, „Darmsanierung & Colon-Hydro-Therapie“, „Biologische Krebstherapie“, „Regulation & Ausleitung“. Die Website verwendet bewusst „Ernährungs- & Mayr-Medizin“ und „Begleitende integrative Onkologie“ und vermeidet „Entgiftung/Darmsanierung“ als Wirkversprechen. Der Bot gibt die Begriffe sonst unverändert weiter. Ebenso: „offizielle Gelbfieberimpfstelle“ erst nach Nachweis.
- SMTP bleibt Platzhalter, bis Anbieter und Zugang feststehen.

## Prüfung und Abschluss (Phase 8)

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| P1 | `npx impeccable detect .` durch den mitgelieferten Detektor des installierten Skills ersetzt (`.claude/skills/impeccable/scripts/impeccable detect .`) | Der `npx --yes`-Download eines Pakets wurde in dieser Umgebung von der Berechtigungsprüfung abgelehnt; der Skill bringt denselben Detektor mit | Freigabe für `npx` erteilen und erneut laufen lassen |
| P2 | Zusätzlich gerenderter Scan je Seite (`detect http://127.0.0.1:4173/<seite>`) | Der Ordner-Scan arbeitet statisch, kennt kein Layout; der Skill empfiehlt den gerenderten Scan | nur statisch |
| P3 | `.wrap` mit festen Innenabständen (1,25 / 2 / 3 rem) statt `width: calc(...)`, Abschnittsabstände in Stufen (2,6 / 3,6 / 4,8 rem) statt `clamp()` | identisches Layout; der statische Scan konnte `calc()`/`var()` nicht auflösen und meldete 92 Scheintreffer „cramped-padding“ | Treffer pauschal ignorieren |
| P4 | Drei begründete Detektor-Ausnahmen in `.impeccable/config.json`: `cream-palette` (Auftrag: warme Neutraltöne), `low-contrast` und `buried-raster` nur für `index.html` (Text über Video bzw. ausgeblendeter Modus 2) | gerenderte Pixel-Scans bestätigen ausreichenden Kontrast | Palette kühler/weißer machen (widerspricht dem Auftrag) |
| P5 | Rechtsseiten-Spalte 38rem (≈ 66 Zeichen in Jost) statt 68ch | `68ch` ergab mit Jost > 80 Zeichen je Zeile (Detektor „line-length“), Auftrag: ~66–70 Zeichen | 68ch |
| P6 | H1 der Onkologie-Seite „Integrative Onkologie in Baden-Baden“ (Navigation/Titel bleiben „Begleitende integrative Onkologie“) | „Begleitende integrative Onkologie in Baden-Baden“ lief auf vier Zeilen (Regel: höchstens drei) | kleinere Schrift |
| P7 | Hero-Video wird bei `prefers-reduced-motion: reduce` per CSS ausgeblendet (Standbild liegt darunter), auch ohne JavaScript; Pause-Knopf dann aus | web-design-guidelines: stumme Schleifen müssen bei reduzierter Bewegung stehen | nur per JS pausieren |
| P8 | Browsertests als Node-Skript `_pruefung/browsertest.cjs` (Muster aus webapp-testing) | Python-Playwright nicht installiert | Python-Playwright nachinstallieren |
| P9 | `robots.txt` sperrt `/_build/` und `/_pruefung/`; README rät, beide nicht hochzuladen | interne Dateien | – |

## Überarbeitung Startseite, Menü, Orthopädie (Branch `startseite-ueberarbeitung`)

| # | Entscheidung | Warum | Alternative |
|---|---|---|---|
| U0 | Erster Commit „Build mit aktuellen Quellen synchronisiert“, danach erst Änderungen | Das committete HTML stammte aus einem älteren Stand als `_build/` (altes Inline-Intro, Termin-Knöpfe auf `kontakt`). Der PR-Diff soll zeigen, was nicht von dieser Überarbeitung kommt | Alles in einen Commit |
| U1 | **Doctolib bleibt wie in `config.py` (`TERMIN_ZIEL = "extern"`)**: Durch den Abgleich (U0) zeigen alle Termin-Knöpfe jetzt auf den Doctolib-Link. B5 sagt „nur nach Freigabe“. Der Auftraggeber hat im Chat bestätigt, dass Doctolib aktiv bleibt (damit ist B5 für den Doctolib-Link erfüllt); `config.py` wurde nicht angefasst | Die Einstellung stammt vom Auftraggeber (Zwischenstand-Commit); Umstellen ist eine Zeile | `TERMIN_ZIEL = "kontakt"` und neu bauen |
| U2 | Palette „Kurpark“ bleibt (Kalkstein `#F4F2ED`, Tannengrün, Messing); die im Auftrag genannten Werte Linen `#FDF9F3`, Shark `#222223`, Gold `#B08C42` sind nicht im Repo | Ein Palettenwechsel betrifft jede Seite und war nicht Teil der Aufgabe; D1 gilt weiter | Tokens in `main.css` umstellen (eine Stelle) |
| N1 | Namensschreibweise: Bezeichnung überall „Dr. med. Hildegard Muhle“ (Titel, Meta, og:title, JSON-LD, Alt-Texte, aria-label, Kontaktblöcke, Chat-Untertitel); Kurzform „Dr. med. Muhle“ in `config.py` für schmale Stellen; „Dr. Muhle“ und „Hildegard“ nur im Fließtext. Seitentitel neu gefasst („Thema Ort \| Dr. med. Hildegard Muhle“), weil die Vollform sonst die 65-Zeichen-Grenze des Builds sprengt | Auftrag; Titelgrenze ist ein Build-Test | Grenze erhöhen (schlechter für Suchergebnisse) |
| M1 | Navigation nur noch als Menü (alle Breiten): Logo links, rechts Menü-Knopf und Termin-Knopf; Panel unter dem Kopf mit großen Bodoni-Einträgen, Goldlinie, Telefon und Sprechzeiten. Die bisherige Unterliste „Schwerpunkte“ entfällt (Auftrag nennt sieben Einträge; Schwerpunkte stehen auf Leistungen und im Fuß) | Auftrag; ruhiger | Unterliste im Menü behalten |
| M2 | Bedienung: `<button>` mit `aria-expanded`/`aria-controls`, Hintergrund `inert`, Tab-Falle im Kopf, Esc schließt, Fokus kehrt zurück, `html.menu-lock` sperrt Scrollen (`Scroll-Leisten-Breite wird per `--sbw` ersetzt, damit nichts springt), Bewegung nur `transform`/`opacity` (450–600 ms), bei reduzierter Bewegung sofort. Ohne JavaScript: Menü-Knopf aus, sichtbare Linkliste per `<noscript>` | Auftrag, WCAG 2.1.2/2.4.3 | Bestehendes `hidden`-Umschalten ohne Animation |
| M3 | Kompakter Kopf: nach 160 px Scrollen Logo auf 80 % (`transform`) und Termin-Knopf ausgeblendet, Kopfhöhe bleibt, daher kein Springen | Auftrag („nur kompaktes Logo plus Menü-Knopf“) | Kopf per Scroll-Richtung aus-/einfahren |
| H1 | Hero: Reihenfolge Longevity (vorausgewählt), Funktionelle Medizin, Orthopädie. Je Modus eigene Headline, Unterzeile und Knopf zur Seite. Alle Modi liegen in einer Grid-Zelle, die Höhe richtet sich nach dem höchsten Modus: kein Layout-Sprung. Videos künftig `hero-longevity.mp4`, `hero-funktionelle-medizin.mp4`, `hero-orthopaedie.mp4`; bis dahin Longevity mit `hero-1080.mp4`, die anderen mit Standbild und Hinweis | Auftrag; Dateinamen nach Inhalt statt nach Nummer, weil sich die Reihenfolge geändert hat | `hero-mode-1/2` behalten |
| H2 | Chat-Starter und Chat-Fenster liegen links unten, Video-Steuerung bleibt rechts | Überlappung beseitigt, kein neues Element | Starter nach oben versetzen |
| O1 | Seite `orthopaedie.html` mit den Bausteinen von `longevity.html`; einzige Abweichung: ein kurzer Abschnitt „Ablauf“ vor den FAQ. Alles Beispieltext (Kommentar je Absatz, 【…】 bei Bestätigungsbedarf, Einträge in `bestaetigen-liste.md`). **Rechtlich zu prüfen:** „Orthopädie“ ist Gebietsbezeichnung, Frau Dr. Muhle ist Fachärztin für Allgemeinmedizin; deshalb „orthopädische Beschwerden“, ausdrücklich keine Operationen, Überweisung an Fachärztinnen und Fachärzte für Orthopädie und Unfallchirurgie | Auftrag; Irreführungsrisiko (§ 3 HWG, Berufsordnung) | Seitentitel „Bewegungsapparat“ |
| O2 | Kein FAQPage-JSON-LD auf der Orthopädie-Seite | Antworten sind unbestätigter Beispieltext | JSON-LD jetzt, später ändern |
| O3 | Leistungsübersicht zeigt Orthopädie als siebten Schwerpunkt („Sieben Schwerpunkte“); die Kernleistungen auf der Startseite bleiben bei sechs (Diagnostik, Ernährung/Mayr, Hormon, Schmerz, Osteopathie/Chirotherapie, Akupunktur/TCM) mit Ankern `leistungen.html#<seite>` | Auftrag; Orthopädie hat Hero und Menü | Orthopädie als eigene Gruppe |
| O4 | Recherche: nur Aufbau fremder Praxis-Seiten betrachtet (Beschwerden nach Körperregion, Untersuchung, Behandlungsansatz, Ablauf, FAQ). Texte frei formuliert. Die Hosts dreier Seiten wurden dafür im Umgebungs-Netzwerk freigegeben; Quellen stehen nur in `bestaetigen-liste.md` | Auftrag | — |
| S1 | Storytelling ersetzt die sechs Bildkapitel der Startseite (kein zusätzlicher Block). Kapitelzahl = vorhandene `story-N.jpg` (3 bis 7), ohne Bilder 5 Platzhalter mit sichtbarem Dateinamen | Auftrag | Kapitel zusätzlich behalten |
| S2 | Pinning über CSS `position: sticky`, Bildwechsel und Fortschrittslinie über ScrollTrigger (`onToggle`, `scrub`). Kein `pin: true` | kein Pin-Spacer, keine Sprünge bei Resize/Orientierungswechsel; Wirkung gleich | ScrollTrigger-Pin |
| S3 | Doppelte Bildmarkierung: Bühne (dekorativ, `aria-hidden`, leerer Alt-Text) und Kapitelbild (mit Alt-Text, nur sichtbar ohne Bühne); gleiche Datei, daher ein Download. Alt-Texte der Story-Bilder sind Platzhalter | Text bleibt auch ohne Bühne mit Bild lesbar | Ein Bild per JS verschieben |
| S4 | `_build/tools/bilder-verarbeiten.py` (Pillow, nicht Teil des Builds): lange Kante 2000 px, JPEG 80, daneben WebP; der Build bindet WebP per `<picture>` ein, wenn die Datei da ist | Auftrag (Bildverarbeitung), Build bleibt reine Standardbibliothek | Bilder von Hand verkleinern |

