# Auftrag: Neue Website für die Privatpraxis Dr. med. Hildegard Muhle

Du baust eine neue Website für eine Privatpraxis in Baden-Baden. Sie entsteht in einem neuen Ordner, aufbauend auf allem, was in den bisherigen Durchgängen gelernt wurde. Lies diesen Auftrag vollständig, bevor du irgendetwas anlegst.

---

## 0. Arbeitsweise — zuerst lesen, nicht verhandelbar

1. **Skills zuerst laden.** Bevor du Markup oder CSS schreibst, liest du die installierten Skills (Abschnitt 0a). Prüfe zu Beginn in `.claude/skills/` bzw. `~/.claude/skills/`, welche tatsächlich installiert sind und wie ihre Ordner heißen, und nenne sie mir im Plan. Fehlt einer, sag es, statt ihn zu ersetzen. Du baust nach den Skills, nicht aus dem Gedächtnis.
2. **Alles in einem Lauf.** Du arbeitest alle Phasen (Abschnitt 8) nacheinander durch, ohne auf Freigaben zu warten und ohne Rückfragen. Wo eine Entscheidung offen ist, triffst du die naheliegendste im Sinne dieses Auftrags und dokumentierst sie in `praxis-final/ENTSCHEIDUNGEN.md` (was, warum, welche Alternative es gab). Hörst du mittendrin auf, ist die Arbeit nicht fertig — mach weiter bis Phase 8 abgeschlossen ist.
3. **Erst planen, dann bauen — aber ohne Pause.** Schreib den Plan aus Phase 1 (Struktur, Navigation, Designsystem, Kontrastwerte, Skill-Konflikte) zuerst nach `praxis-final/PLAN.md` und halte dich danach daran. Nutze die Aufgabenliste, damit der Fortschritt sichtbar ist.
4. **Scope eng halten.** Neue Arbeit nur in `praxis-final/`. Die Ordner `praxis/` und `praxis-neu/` werden **nur gelesen**, nie verändert. In `praxis-backend/` nur die Konfiguration anpassen, die für den Chatbot nötig ist (Abschnitt 6), keine Umbauten.
5. **Nichts behaupten, was nicht belegt ist.** Wenn eine Angabe, Zahl oder Qualifikation nicht sicher aus den Quellen hervorgeht, wird sie als sichtbarer Platzhalter `【…】` gesetzt, nicht erfunden.

---

## 0a. Die Skills und wofür du sie einsetzt

| Skill | Einsatz | Phase |
|---|---|---|
| **frontend-design** (Anthropic) | Grundhaltung, ästhetische Richtung, Typografie-Entscheidung, Premium-Anmutung. Ziel: Grandhotel, nicht Agentur-Showreel | 1–5 |
| **design-taste-frontend** | Anti-Slop-Prüfung. Regler für diese Seite: **Variance mittel, Motion niedrig bis mittel, Density niedrig** (ruhig, viel Weißraum, Arztpraxis) | 1, 2, nach jeder Seite |
| **ui-ux-pro-max** | Farbpaletten und Schriftpaare aus der Datenbank (braucht Python). Damit leitest du die Palette ab: warm, elegant, hochwertig, medizinisch-seriös | 1 |
| **bencium-controlled-ux-designer** | Spezifikation für WCAG, Responsive und Motion — Grundlage für das Designsystem im Plan | 1, 2 |
| **impeccable** | Befehle `audit` (auch auf `praxis/` und `praxis-neu/` in Phase 1: was übernehmen, was nicht), `polish`, `animate`, `adapt` gezielt pro Seite | 1, 3–5, 8 |
| **gsap-core**, **gsap-timeline**, **gsap-scrolltrigger**, **gsap-plugins**, **gsap-performance**, **gsap-utils** | Alle Scroll- und Reveal-Animationen; gsap-plugins für MotionPath (Flugmedizin) und SplitText (Headlines) | 2–5 |
| **page-transition-animation** | Übergänge zwischen den Seiten inkl. Logo-Intro | 2 |
| **accessible-animation** | `prefers-reduced-motion`, Selbstheilungspfade, keine versteckten Inhalte | 2–5 |
| **60fps-animation** | Performance-Prüfung aller Animationen | 2, 8 |
| **svg-animation** | Flugzeug-Linie, Kondensstreifen (`stroke-dashoffset`), Kompassrose, Logo | 2, 5 |
| **micro-interaction** | Hover-Zustände, Aufklapper, Buttons, Chat-Widget — dezent | 3–5, 7 |
| **web-design-guidelines** (Vercel) | Regel-Audit vor Abschluss | 8 |
| **webapp-testing** (Anthropic) | Seite im Browser öffnen, durchklicken, Screenshots bei 390 px und 1440 px, Konsole und Netzwerk prüfen | 8 |
| `npx impeccable detect .` | Statischer Scan der fertigen Seite in `praxis-final/` (kein Skill, direkt ausführen) | 8 |

**Nicht verwenden**, obwohl installiert: `glassmorphism`, `ascii-animation`, `lottie-animation` (passen nicht zur ruhigen, matten Anmutung bzw. bräuchten externe Abhängigkeiten), `gsap-react`, `gsap-frameworks`, `gsap-web` nur soweit für Vanilla-JS relevant (die Seite hat kein Framework).

**Rangfolge bei Widersprüchen:** Die Skills geben Geschmack und Handwerk vor. Wenn ein Skill etwas empfiehlt, das gegen die Projektregeln in diesem Auftrag verstößt, gilt der Auftrag. Fest stehen:
1. Datenschutz (keine externen Ressourcen, Schriften und GSAP lokal),
2. Heilmittelwerbegesetz,
3. WCAG AA,
4. mattes Gold nur als Akzent, kein Glanz,
5. ruhige Bewegung, Inhalt in < 1,5 s sichtbar.

Halte jeden solchen Konflikt in `PLAN.md` fest, mit der Lösung, für die du dich entschieden hast.

**GSAP:** Da die gsap-Skills (gsap-core, gsap-scrolltrigger, gsap-plugins …) genutzt werden, läuft die Animation über GSAP + ScrollTrigger (+ MotionPathPlugin, SplitText falls nötig). Die Dateien werden **lokal** in `praxis-final/assets/vendor/` abgelegt, nicht per CDN. Lenis nur, wenn die Skills es für sinnvoll halten und es `prefers-reduced-motion` respektiert.

---

## 1. Ausgangslage und Quellen

**Arbeitsverzeichnis:** `C:\Users\nette\muhle finale website\` — hier liegen die Skills (`.claude/skills/`), und hier entsteht die neue Website im Unterordner `praxis-final/`. Dieser Ordner wird nicht verschoben.

**Quellen** liegen außerhalb, im Repo `topfragger-prog/vermittleract` unter `C:\Users\nette\vermittler\vermittleract\`. Du liest sie über absolute Pfade. Kopiere benötigte Dateien (Fotos, Videos, Schriften, Logo, PDFs) nach `praxis-final/`, statt auf die Quellen zu verlinken — die fertige Seite muss für sich allein lauffähig sein. Prüfe zu Beginn, ob alle Quellordner existieren; fehlt einer, notiere es in `ENTSCHEIDUNGEN.md` und arbeite mit dem Rest weiter.

| Ordner (unter `C:\Users\nette\vermittler\vermittleract\`) | Rolle für dich |
|---|---|
| `praxis/` | Alter Stand (Multi-Page mit GSAP/ScrollTrigger/Lenis, Chatbot-Widget `chatbot.css`/`chatbot.js`). Nur lesen: Chatbot-Einbindung, Rechtsseiten, Downloads. |
| `praxis-neu/` | Zwischenstand mit 18 Seiten, Ausrichtung Funktionelle Medizin & Longevity. **Hauptquelle für Inhalte**: `_quellcode/data.py` (HWG-sichere Texte), `_quellcode/layout.py` (Stammdaten), `assets/` (Fotos, Videos, Schriften, Logo), `downloads/flugmedizin/`, `UEBERGABE-UND-DESIGN-LEITFADEN.md`. Nur lesen. |
| `praxis-backend/` | NestJS-Proxy zur Claude-API für den Chatbot (eigenes Repo). Nur Konfiguration anfassen. |
| `praxis-final/` (unter `C:\Users\nette\muhle finale website\`) | **Neu. Hier entsteht die Website.** |

Lies `praxis-neu/UEBERGABE-UND-DESIGN-LEITFADEN.md` vollständig, besonders das Fehlerprotokoll (Teil B4). Diese Fehler darfst du nicht wiederholen.

---

## 2. Praxisdaten (fest)

- **Name:** Dr. med. Hildegard Muhle, Privatpraxis
- **Adresse:** Ludwig-Wilhelm-Platz 7, 76530 Baden-Baden
- **Telefon:** 07221 - 3 579 543 · **Fax:** 07221 - 3 579 544
- **E-Mail:** praxis@drmuhle.com
- **Sprechzeiten:** Mo–Fr 09:00–17:00 Uhr, Termine nach Vereinbarung
- **Abrechnung:** reine Privatpraxis nach GOÄ (Privatversicherte, Beihilfeberechtigte, Selbstzahler). Keine KV-Angabe.
- **Parken:** Parkhäuser Augustaplatz 3 und Lichtentaler Straße 41
- **Domain:** `https://www.drmuhle.com` als zentral änderbarer Platzhalter (eine einzige Stelle im Code)

---

## 3. Inhaltliche Ausrichtung

**Positionierung:** Funktionelle Medizin & Longevity — als *Arbeitsweise* beschrieben (Ursache vor Symptom, System vor Organ, begründete statt pauschaler Diagnostik), nicht als Qualifikation. „Funktionelle Medizin" ist keine geschützte Bezeichnung; das steht auf der Ansatzseite und im Impressum.

**Seiten** (Inhalte aus `praxis-neu/_quellcode/data.py` übernehmen und im Ton der Skills straffen):

| Seite | Inhalt |
|---|---|
| `index.html` | Hero mit Umschalter *Funktionelle Medizin* / *Longevity* (je eigenes Video + Schlagzeile, kein Fließtext, ein Knopf) · sechs Bildkapitel (Kategorie, kurzer Titel, **ein** Satz, „Entdecken") · Qualifikationszeile · Abbinder mit Termin und Sprechzeiten |
| `funktionelle-medizin.html` | Prinzipien, sieben Systeme, Ablauf, Diagnostikauswahl, Grenzen |
| `longevity.html` | Säulen, Diagnostik, klare Abgrenzung: kein Anti-Aging-Versprechen, keine Deutung des „biologischen Alters", keine Medikamente ohne Indikation |
| `leistungen.html` | Sechs Schwerpunkte + gesamtes Spektrum in Aufklappern |
| Sechs Detailseiten | Ernährungs- & Mayr-Medizin · Hormon- & Stoffwechselmedizin · Schmerzmedizin · Osteopathie & manuelle Medizin (auch Kinder) · Akupunktur & TCM · Begleitende integrative Onkologie |
| `ueber-mich.html` | Werdegang (Aachen → NIH → Baden-Baden) |
| `team.html` | Drei Mitarbeiterinnen, Namen als `【…】`. Die Seite wird gebaut, steht aber vorerst **nicht** in der Navigation. Sie wird über eine einzige Stelle in der Konfiguration eingeblendet. |
| `flugmedizin.html` | Neubau nach Abschnitt 5 |
| `kontakt.html` | Kontakt, Anfahrt, Parken, Google Maps per Zwei-Klick |
| `impressum.html`, `datenschutz.html`, `haftungsausschluss.html` | Rechtsseiten, Abschnitt 7 |
| `404.html` | Fehlerseite |
| `sitemap.xml`, `robots.txt` | SEO |

**Textregeln (aus Badrutt's Palace und mercuryo.io abgeleitet):**
- Startseite erklärt nicht, sie verteilt.
- Pro Abschnitt unter ~50 Wörter, Beschreibungen ein Satz lang.
- Kurze, substantivische Schlagzeilen, kein Adjektivstau. Hero-Schlagzeile darf dem Muster „drei Begriffe — Ortsbezug" folgen.
- Keine Zähl-Labels („SYSTEM 01", „SCHRITT 03"). Die Sache beim Namen nennen.
- Lange Strecken (Risiken, Gegenanzeigen, Evidenz) in Aufklappern, vollständig im HTML.
- Deutsche Anführungszeichen „…".

**Heilmittelwerbegesetz (HWG) und Berufsordnung — gilt für jeden Satz:**
- Verboten: „hilft bei", „wirkt gegen", „heilt", Erfolgsquoten, pauschale Dauer-/Mengenangaben, „Entgiftung", „Darmsanierung", „Immunsystem aktivieren" als Wirkversprechen, Vorher-Nachher, Dankschreiben.
- Stattdessen: „kann ergänzend erwogen werden", „nach individueller ärztlicher Beurteilung", Evidenzgrenzen offen benennen, Risiken und Gegenanzeigen je Verfahren, Hinweis dass leitliniengerechte Medizin weder ersetzt noch verzögert wird, Notrufnummern 112 und 116117 wo passend.
- Besonders vorsichtig bei Onkologie, Misteltherapie, Hochdosis-Vitamin, Ozon/Sauerstoff, Homöopathie.
- Zahlen wie „7 Zusatzbezeichnungen", „38+ Therapieverfahren" nur, wenn sie in den Quellen stehen; sonst `【…】`.

**Nachweispflichtige Angaben** bekommen einen Kasten „Vor Veröffentlichung bestätigen" — aber **nicht im sichtbaren Seitentext**, sondern als HTML-Kommentar plus Eintrag in `praxis-final/OFFENE-PUNKTE.md`. Betrifft: DÄGfA-B-Diplom, DAAO-Diplom und Kinderosteopathie, Mayr-Angebot, Hormon-Indikationen und Präparate, Schmerz-Kooperationen, Onkologie-Qualifikationen, Flugmedizin-Umfang und Gelbfieberimpfstelle.

---

## 4. Design

**Schriften und Farben kommen aus den Skills.** Richtung aus frontend-design, konkrete Werte aus ui-ux-pro-max, Prüfung mit design-taste-frontend und bencium-controlled-ux-designer. Ziel: **elegant, hochwertig, ruhig — „seriöse Privatärztin", nie „Beauty-Salon", nie „Software-Startup".** Vorbild für Anmutung und Rhythmus: badruttspalace.com.

- **Schriften:** Schlag ein Schriftpaar aus ui-ux-pro-max vor, das frontend-design und design-taste-frontend standhält. Es muss frei lizenziert und lokal hostbar sein. Gibt es keine eindeutige Empfehlung, gilt der Stand aus `praxis-neu`: **Bodoni Moda Variable** für Überschriften (mit `opsz`-Achse) und **Jost Variable** für den Lauftext, lokal aus `praxis-neu/assets/fonts/` übernommen.
- **Farben:** Leite über ui-ux-pro-max 2–3 Paletten-Varianten mit Kontrastwerten ab und notiere sie in `PLAN.md`. Wähle selbst die eleganteste aus, die alle Regeln erfüllt, und begründe die Wahl. Lege alle Werte als Tokens an, damit ich später mit wenig Aufwand auf eine andere Variante wechseln kann. Rahmenbedingungen aus dem bisherigen Projekt:
  - warme Neutraltöne, **kein reines Schwarz, kein reines Weiß**
  - Gold bzw. Metallakzent nur als **Akzent** (Haarlinien, Labels, Rahmen, Knöpfe), nie als Fläche
  - **matt, kein Glanz**: keine Gold-Gradients, kein Shimmer, keine Sweep-Effekte auf Buttons — das wurde getestet und wirkte kitschig
  - alle Farben als Tokens in `:root`, keine Einzelwerte im Code
- **Kontrast WCAG AA** ist Pflicht (≥ 4,5:1 Fließtext, ≥ 3:1 Großschrift). Älteres Publikum. Kein kleiner Goldtext auf hellem Grund. Rechne die Werte nach und liste sie im Plan auf.
- **Layout:** viel Weißraum, aber Text steht nie allein in einer leeren Fläche — jeder Block hat ein Bild daneben oder einen Rahmen. Ganzflächige Bildbänder als Rhythmus. Wechselnde Raster statt gleichförmiger Dreierreihen. Abschnittsabstände moderat (Richtwert aus praxis-neu: `clamp(2.6rem, 4.2vw, 4.8rem)`), nicht die „großzügigen" Werte aus Designartikeln.
- **Materialität:** dezentes Filmkorn-Overlay (~4,5 %), falls der Skill nichts anderes empfiehlt.
- **Logo:** ein einheitliches SVG (HM-Monogramm bzw. Wortmarke aus `praxis-neu/assets/logo/`) auf allen Seiten, plus helle Variante für dunkle Flächen. Kein Kasten hinter dem Logo.

**Animationen:**
- Nur `transform`, `opacity`, `clip-path`, `filter` animieren.
- Eigene Kurven (z. B. `cubic-bezier(.22,1,.36,1)`), kein `ease-in-out`.
- Abwechslungsreiche Bild-Reveals (Katalog aus praxis-neu, Abschnitt B5, als Orientierung), nie zwei gleiche hintereinander.
- **Alles hinter `@media (prefers-reduced-motion: no-preference)`.**
- **Loader/Logo-Intro nur beim ersten Besuch pro Session** (`sessionStorage`), danach höchstens ~300 ms Überblendung. Hauptinhalt und Termin-Button in **unter 1,5 s** sichtbar. Hero-Elemente gemeinsam einblenden, nicht gestaffelt.
- Jede Regel, die Inhalt versteckt, braucht einen Selbstheilungspfad (Timeout), damit die Seite bei JS-Fehler nicht unsichtbar bleibt.
- Headline-Animationen dürfen keine Leerzeichen verlieren (Fehler „undsicher" / „derLuft" aus dem alten Stand).

**Hero-Videos:** `assets/video/hero-mode-1.mp4` (Funktionelle Medizin) und `hero-mode-2.mp4` (Longevity). Bis zur Lieferung das vorhandene Baden-Baden-Video (`hero-1080.mp4`) als Modus 1. `<video autoplay muted loop playsinline>`, **keine Ken-Burns-Animation auf dem Video**, immer die Originalqualität, nie die WhatsApp-Fassung. Standbild als Fallback.

**Bilder:** Keine Stockfotos ohne Bezug, keine externen Bild-URLs. Jeder Bildplatz entspricht genau einer Datei in `assets/img/`. Fehlt die Datei, erscheint ein **deutlich erkennbarer** Platzhalter (getönte Fläche, feiner Rahmen, Bildsymbol, Motivname, erwarteter Dateipfad) — niemals ein blasser Verlauf, der wie Leerraum aussieht. Liste aller Bildplätze mit Motiv und Alt-Text in `assets/BILDER.md`. Vorhandene Fotos aus `praxis-neu/assets/img/` übernehmen.

---

## 5. Flugmedizin-Seite

Edel statt verspielt — Teil einer Arztpraxis, nicht einer Airline. Flugmotive nur als feine Liniengrafik im Akzentton.

**Struktur:**
1. Hero mit klarer Aussage, welche Tauglichkeitsklassen untersucht werden (Klasse 1 / 2 / LAPL / Kabinenpersonal) — als `【…】`, bis bestätigt
2. AME-Anerkennung beim Luftfahrt-Bundesamt als Vertrauenselement oben — `【…】`
3. Untersuchungen als Übersicht
4. Ablauf eines Termins (drei Schritte als Flugroute)
5. Mitzubringende Unterlagen
6. Downloads (die drei PDFs aus `praxis-neu/downloads/flugmedizin/`) mit „Stand: MM/JJJJ"-Vermerk
7. Häufige Fragen (gut für Suche: „Fliegerarzt Baden-Baden", „Medical Klasse 2 verlängern")
8. Terminvereinbarung

**Animationen (alle mit reduced-motion-Fallback):** Flugzeug als Goldlinie auf einem Bogen mit per `stroke-dashoffset` gezeichnetem Kondensstreifen · Ablauf-Schritte, bei denen das Flugzeug beim Scrollen von Wegpunkt zu Wegpunkt zieht · Downloads als Boarding-Pass-Karten mit Perforationslinie · sehr dezente Wolkenschichten mit leichter Parallaxe.

---

## 6. KI-Chatbot

Der Chatbot wird eingebunden. Frontend-Widget in `praxis-final/`, Server ist das bestehende `praxis-backend/` (NestJS-Proxy, Wissen aus `practice-context.ts`).

**Verhalten (im Backend bereits so angelegt — prüfen, nicht abschwächen):**
- beantwortet Fragen zur Praxis (Leistungen, Sprechzeiten, Adresse, Parken)
- nimmt Terminwünsche auf (Name, Kontakt, Anliegen, Wunschzeitraum) und leitet sie per E-Mail weiter; **bucht nicht selbst**
- gibt **keine medizinischen Ratschläge**, bietet stattdessen einen Termin an
- erfindet nichts, verweist bei Unwissen auf einen Anruf
- verweist bei Notfällen auf 112

**Datenschutz-Umsetzung:**
- Das Widget lädt **nichts** und baut **keine Verbindung** auf, bevor jemand es aktiv öffnet. Ohne Klick keine externe Anfrage.
- Beim ersten Öffnen ein kurzer, gut lesbarer Hinweis (Daten gehen an den KI-Anbieter, keine Gesundheitsdetails eingeben, Link zur Datenschutzerklärung) mit aktiver Zustimmung, bevor die erste Nachricht gesendet werden kann.
- Widget übernimmt die Design-Tokens der Seite über `var(--…)`. Es darf auf kurzen Seiten den Footer nicht überdecken.
- Backend-URL zentral konfigurierbar (eine Stelle). Im Backend nur `CORS_ORIGIN` und SMTP-Werte als Umgebungsvariablen vorsehen; SMTP bleibt Platzhalter.
- **API-Schlüssel ausschließlich in `praxis-backend/.env`**, nie im Frontend, nie im Repo, nie in Ausgaben oder Screenshots.

**Terminbuchung:** Ob Doctolib bleibt, der Chatbot Kalenderzugriff bekommt oder beides parallel läuft, ist noch offen. Baue den Termin-Button so, dass das Ziel an einer Stelle umgestellt werden kann. Keine Doctolib-Einbindung ohne meine Freigabe.

---

## 7. Rechtsseiten

- **Impressum** nach **§ 5 DDG** (nicht TMG) mit ärztlichen Zusatzangaben: Berufsbezeichnung, Approbationsland, Bezirksärztekammer Karlsruhe, Berufsordnung. Platzhalter `【…】` für: Anschrift der Kammer, Aufsichtsbehörde, Berufshaftpflicht (Versicherer + Geltungsbereich), Umsatzsteuer (i. d. R. keine, § 4 Nr. 14 UStG), Bildnachweise. Hinweis, dass „Funktionelle Medizin" keine geschützte Bezeichnung ist.
- **Datenschutz** mit Abschnitten zu: Hosting `【…】`, AVV mit dem Hoster `【…】`, **Chatbot** (Anbieter Anthropic als Auftragsverarbeiter, welche Eingaben verarbeitet werden, Zweck, Löschfristen `【…】`, AVV `【…】`), Google Maps (Zwei-Klick), Terminbuchung `【…】`, Sitzungsspeicher (Loader-Flag, Hero-Modus).
- **Haftungsausschluss** inkl. medizinischem Hinweis.
- Jede Rechtsseite: schmale Textspalte (~66–70 Zeichen), dezenter Hinweis, dass es sich um Vorlagen handelt, die vor dem Livegang juristisch geprüft werden müssen. **Ich bin kein Anwalt und du auch nicht — nichts als „rechtssicher" bezeichnen.**

**Weitere Datenschutzregeln für die ganze Seite:** Schriften lokal (kein Google Fonts, kein `preconnect` zu Google), keine externen Bilder, Skripte oder Tracking, kein Cookie-Banner nötig, Google Maps lädt erst nach Klick. Einzige externe Verbindungen: Maps nach Klick, Chatbot nach Öffnen und Zustimmung.

---

## 8. Technik und Phasen

**Technik:** statisches HTML/CSS/JS ohne Framework. Kopf, Navigation und Footer dürfen nicht pro Seite auseinanderlaufen (alter Fehler: Flugmedizin fehlte im Footer, Team nur auf der Team-Seite) — also entweder ein kleiner Build-Schritt mit gemeinsamen Vorlagen oder ein gleichwertiger Mechanismus. Schlag im Plan vor, was du nimmst. Keine Abhängigkeit, die die Praxis später nicht selbst bedienen kann. Seite muss ohne JavaScript lesbar sein. `lang="de"`, `hyphens: auto`, `text-wrap: balance` für Überschriften.

**Phasen** (in einem Durchlauf, jede Phase als eigener Commit, keine Pausen dazwischen):
1. **Plan:**
   - Installierte Skills auflisten.
   - `impeccable audit` auf `praxis/` und `praxis-neu/` anwenden (was übernehmen, was nicht).
   - Palette und Schriftpaar aus `ui-ux-pro-max` ableiten (2–3 Varianten).
   - Spezifikation für WCAG, Responsive und Motion mit `bencium-controlled-ux-designer` erstellen.
   - Gegenprüfung mit `design-taste-frontend`.
   - Struktur, Navigation, Designsystem, Kontrastwerte und Skill-Konflikte in `PLAN.md` festhalten.
   - Danach direkt weiter mit Phase 2.
2. **Grundgerüst:** Tokens, Schriften, GSAP lokal, gemeinsame Vorlagen, Header, Footer, Logo, Loader, Seitenübergänge (`page-transition-animation`, `accessible-animation`, `60fps-animation`), Platzhalter-System.
3. **Startseite**, danach `impeccable audit` und `impeccable polish`.
4. **Ansatz-, Longevity-, Leistungs- und Detailseiten**, je Seite `impeccable audit`.
5. **Über mich, Team, Kontakt, Flugmedizin.** Animationen der Flugmedizin-Seite mit `gsap-plugins` (MotionPath), `svg-animation` und `impeccable animate`. Danach `impeccable adapt` für Mobilgeräte.
6. **Rechtsseiten**, 404, Sitemap, robots, strukturierte Daten.
7. **Chatbot**: Einbindung und Backend-Konfiguration.
8. **Prüfung und Abschlussbericht** in dieser Reihenfolge:
   1. `web-design-guidelines`-Audit
   2. `npx impeccable detect .` in `praxis-final/`
   3. `webapp-testing` (Browsertest aller Seiten)
   4. Prüfliste aus Abschnitt 9
   5. Gefundene Fehler beheben und erneut testen

**Git:**
- Gearbeitet wird im Git-Repo von `C:\Users\nette\muhle finale website\` (eigenes GitHub-Repo `topfragger-prog/muhle-final`). Im Repo `vermittleract` wird nichts committet.
- Branch `feat/praxis-final` anlegen, nicht direkt auf `main`.
- Vor jedem Commit `git status`; gezielt `git add praxis-final/`, nie `git add .`.
- Änderungen an der Backend-Konfiguration in `praxis-backend` committest du **nicht** selbst, sondern listest sie in `ENTSCHEIDUNGEN.md` auf, damit ich sie dort übernehme.
- `.env` bleibt in `.gitignore`.
- Bei „rejected / fetch first": `git pull --rebase`, dann erneut pushen.
- `LF will be replaced by CRLF`-Warnungen ignorieren.

---

## 9. Prüfliste vor Abschluss

**Technisch**
- [ ] alle internen Links und Pfade auflösbar (per Skript prüfen)
- [ ] keine Konsolenfehler auf keiner Seite
- [ ] kein horizontales Überlaufen bei 390 px und 1440 px (`scrollWidth − clientWidth = 0`)
- [ ] berechnete `font-family` geprüft, nicht nur die CSS-Regel
- [ ] Network-Tab: ohne Klick nur eigene Domain
- [ ] ohne JavaScript lesbar, `prefers-reduced-motion` getestet
- [ ] Hauptinhalt < 1,5 s sichtbar, Loader nur beim ersten Besuch
- [ ] vor Screenshots einmal durchscrollen (Lazy-Loading), dann erst bewerten

**Inhalt**
- [ ] keine internen Notizen im sichtbaren Text
- [ ] keine Zähl-Labels, keine Überschrift über drei Zeilen
- [ ] kein Abschnitt über 50 Wörter ohne Bild daneben
- [ ] HWG-Formulierungen durchgesehen

**SEO**
- [ ] Titel < 65 Zeichen, Beschreibung 110–175 Zeichen
- [ ] Canonical, Open Graph, JSON-LD auf die zentrale Domain-Variable

**Automatisch**
- [ ] `web-design-guidelines`: alle Befunde behoben oder begründet
- [ ] `npx impeccable detect .`: ohne offene Treffer
- [ ] `webapp-testing`: alle Seiten bei 390 px und 1440 px geprüft, Screenshots, Chatbot geöffnet und Testfrage gestellt, Maps-Zwei-Klick getestet

**Abschlussbericht:** was gebaut wurde, Kontrastwerte, Ergebnisse der drei Audits, und `OFFENE-PUNKTE.md` mit allem, was Frau Dr. Muhle liefern oder bestätigen muss (Fotos, Videos, `【…】`-Angaben, medizinische Freigaben, Flugmedizin-Details, Terminbuchung, SMTP, AVV mit Anthropic und Hoster, juristische Prüfung).

---

**Start:** Arbeite alle Phasen von 1 bis 8 in einem Lauf ab:

1. Skills lesen.
2. Quellen auditieren.
3. `PLAN.md` schreiben.
4. Bauen.
5. Testen und Fehler beheben, bis die Prüfliste erfüllt ist.

Am Ende commitest und pushst du den Branch `feat/praxis-final`. Merge nicht nach `main`, das mache ich nach der Durchsicht selbst. Erst danach gibst du mir den Abschlussbericht. Er soll auf `PLAN.md`, `ENTSCHEIDUNGEN.md` und `OFFENE-PUNKTE.md` verweisen.
