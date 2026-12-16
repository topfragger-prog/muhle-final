# OFFENE PUNKTE – was Frau Dr. Muhle liefern oder bestätigen muss

Stand: Abschluss Phase 8. Alles hier ist auf der Website entweder als sichtbarer Platzhalter `【…】`, als gestalteter Bildplatzhalter oder als HTML-Kommentar `<!-- VOR VERÖFFENTLICHUNG BESTÄTIGEN: … -->` markiert. Vor dem Livegang muss jeder Punkt erledigt sein.

Nach jeder Änderung an Texten, Bildern oder Einstellungen: im Ordner `praxis-final` einmal `python3 _build/build.py` ausführen.

---

## 1. Fotos (28 Bildplätze fehlen)

Vollständige Liste mit Motiv, Alternativtext und Seiten: `assets/BILDER.md`. Datei unter genau dem Namen in `assets/img/` ablegen, neu bauen – fertig. Vorhanden sind nur die vier Baden-Baden-Luftbilder und das Standbild aus dem Video.

Wichtigste zuerst:
- [ ] `portrait.jpg` (hoch) und `portrait2.jpg` (quer) – Dr. Muhle
- [ ] `gespraech.jpg`, `praxis-raum.jpg`, `empfang.jpg`, `detail.jpg` – Praxisräume
- [ ] `team1.jpg`–`team3.jpg` – nur nötig, wenn die Team-Seite eingeblendet wird
- [ ] Fachbilder: `akupunktur`, `haende`, `hormone`, `labor`, `labor2`, `mayr`, `ernaehrung`, `mikrobiom`, `kraeuter`, `schmerz`, `onko`, `bewegung`, `schlaf`
- [ ] Stimmungsbilder: `wald`, `wald2`, `wasser`, `allee`, `flug`, `cockpit`
- [ ] Nutzungsrechte für alle Fotos und das Baden-Baden-Video klären (→ Bildnachweise im Impressum)

## 2. Videos

- [ ] `assets/video/hero-mode-1.mp4` – Startseite, Modus „Funktionelle Medizin“ (bis dahin läuft `hero-1080.mp4`, Baden-Baden). Hinweis: Im alten Ordner `praxis/video/badenbaden.mp4` liegt eine 4K-Fassung (86 MB) – zu groß für die Website, aber eine bessere Quelle für eine neu kodierte 1080p-Datei.
- [ ] `assets/video/hero-mode-2.mp4` – Modus „Longevity“ (bis dahin Standbild mit sichtbarem Hinweis)
- Empfehlung: 1920 × 1080, ohne Ton, 15–30 s, unter 5 MB, H.264.

## 3. Sichtbare Platzhalter `【…】`

| Seite | Angabe |
|---|---|
| Flugmedizin | untersuchte Tauglichkeitsklassen (Klasse 1, Klasse 2, LAPL, Kabinenpersonal) · AME-Anerkennung beim LBA: Nummer und Umfang · „Stand: MM/JJJJ“ der drei Formulare (Dateidaten: Antrag 09/2025, Mental-Health-Fragebogen 06/2021, Anleitung unbekannt – amtlichen Stand prüfen) |
| Kontakt | Barrierefreiheit: Zugang, Stockwerk, Aufzug |
| Team | Namen und Funktionen der drei Mitarbeiterinnen |
| Impressum | Anschrift der Kammer · Aufsichtsbehörde · Berufshaftpflicht (Versicherer, Geltungsbereich) · USt-IdNr. falls vorhanden · Bildnachweise |
| Datenschutz | Hoster und AVV · Logfile-Löschfrist · Datenschutzbeauftragte Person · Hoster des Chat-Servers · Anthropic-Vertragspartner, Anschrift, AVV · Drittlandgrundlage · Löschfristen (Server, Anbieter, E-Mail) · E-Mail-Anbieter (SMTP) · Online-Terminbuchung · Anschrift der Aufsichtsbehörde · Stand |
| Haftungsausschluss | Herausgeber der Flugmedizin-Formulare |

## 4. Medizinische Freigaben (HTML-Kommentare)

Automatisch gepflegte Liste: `_build/bestaetigen-liste.md`. Inhalt:
- [ ] **Qualifikationen** (Startseite, Über mich): Fachärztin für Allgemeinmedizin; Zusatzbezeichnungen Naturheilverfahren, Homöopathie, Akupunktur, Sportmedizin, Chirotherapie; **DÄGfA-B-Diplom**; **Diplom DAAO** und **Kinderosteopathie** – anhand aktueller Urkunden
- [ ] **Werdegang**: Stationen RWTH Aachen, LMU München, Promotion Großhadern, Dozentin Naturheilverfahren, NIH (Expertenkommission Fiebertherapie), Memorial Sloan-Kettering, Indien/China, Bühlerhöhe (Oberärztin)
- [ ] **Mayr-Angebot**: Bestandteile, Zielgruppe, Diagnostik, Dauer, Vorbereitung, Nachsorge
- [ ] **Hormonmedizin**: Indikationen, Präparate oder Rezepturen, Laborstrategie, Verlaufskontrollen
- [ ] **Schmerzmedizin**: Bausteine, Kooperationen, Überweisungswege
- [ ] **Integrative Onkologie**: Qualifikationen, Kooperationen, tatsächlich angebotene Leistungen
- [ ] **Leistungsspektrum**: ob Colon-Hydro-Therapie, Eigenbluttherapie, Ozon-/Sauerstofftherapie, Homöopathie, Hochdosis-Vitamine, Misteltherapie, Neuraltherapie tatsächlich angeboten werden – sonst Eintrag in `_build/data.py` (SPEKTRUM) löschen
- [ ] **Flugmedizin**: Umfang, Anerkennung, **Gelbfieberimpfstelle** (steht nur im Chatbot-Wissen, nicht auf der Website)
- [ ] Alle medizinischen Texte (Fachseiten, FAQ, Risiken, Gegenanzeigen) einmal ärztlich lesen und freigeben

## 5. Terminbuchung

- [ ] Entscheiden: Telefon/E-Mail (heute), Chat-Terminwunsch, Doctolib oder parallel. Umstellung an **einer** Stelle: `_build/config.py` → `TERMIN_ZIEL` (`kontakt` | `telefon` | `chat` | `extern` + `TERMIN_EXTERN_URL`). Doctolib wird erst nach Freigabe eingebunden; dann Datenschutz-Abschnitt „Terminbuchung“ ergänzen.

## 6. Praxis-Assistent (Chatbot) und Backend

- [ ] Backend (`praxis-backend`) hosten und Adresse in `_build/config.py` → `CHAT_ENDPOINT` eintragen (bis dahin sendet der Assistent nichts und verweist auf Telefon/E-Mail)
- [ ] `praxis-backend/.env` anlegen: `ANTHROPIC_API_KEY` (nur dort!), `CORS_ORIGIN=https://www.drmuhle.com`, `PRACTICE_EMAIL`
- [ ] **SMTP**: Anbieter, Host, Port, Benutzer, Passwort, Absender (`SMTP_*` in `.env`)
- [ ] CORS-Änderung und `.env.example` übernehmen (Vorschlag in `ENTSCHEIDUNGEN.md`, Abschnitt „Prüfung praxis-backend“)
- [ ] Modellkennung im Backend prüfen (`claude-sonnet-5` → z. B. `claude-sonnet-5-5`)
- [ ] Wissen des Bots (`practice-context.ts`) an die HWG-Formulierungen der Website angleichen; Platzhalter `[NOCH AUSFÜLLEN …]` (Barrierefreiheit) füllen; Tippfehler beheben
- [ ] Live-Test mit echtem Schlüssel: Testfrage, Terminwunsch bis zur E-Mail, medizinische Frage (muss abgelehnt werden), Notfall-Frage (muss auf 112 verweisen)

## 7. Verträge zur Auftragsverarbeitung

- [ ] AVV mit dem **Website-Hoster**
- [ ] AVV mit **Anthropic** (bzw. dem zuständigen Vertragspartner) für den Chatbot; Drittlandgrundlage prüfen
- [ ] AVV mit dem Hoster des Chat-Backends und dem **E-Mail-Anbieter**

## 8. Juristische Prüfung

- [ ] Impressum, Datenschutzerklärung und Haftungsausschluss sind **Vorlagen** und müssen vor dem Livegang juristisch geprüft werden (Hinweis steht auf jeder Rechtsseite)
- [ ] Kammerbezeichnung prüfen: Der Auftrag nennt „Bezirksärztekammer Karlsruhe“; die offizielle Bezeichnung lautet möglicherweise „Bezirksärztekammer Nordbaden“ (Sitz Karlsruhe)
- [ ] Erklärung zur Verbraucherstreitbeilegung bestätigen
- [ ] HWG-Prüfung der Fachseiten durch eine fachkundige Stelle (die Texte sind vorsichtig formuliert, aber nicht juristisch geprüft)

## 9. Technik vor dem Livegang

- [ ] Domain bestätigen: `_build/config.py` → `DOMAIN` (heute `https://www.drmuhle.com`), neu bauen – Canonical, Open Graph, JSON-LD, Sitemap und robots.txt übernehmen sie automatisch
- [ ] Optional Geo-Koordinaten der Praxis in `config.py` (`geo`) eintragen – erst wenn geprüft
- [ ] Server so einrichten, dass unbekannte Adressen `404.html` ausliefern und `/_build/` sowie `/_pruefung/` nicht öffentlich sind
- [ ] Team-Seite einblenden, sobald Namen und Fotos da sind: `TEAM_SICHTBAR = True`
