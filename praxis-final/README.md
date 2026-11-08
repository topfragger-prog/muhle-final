# Website Privatpraxis Dr. med. Hildegard Muhle

Statische Website (HTML, CSS, JavaScript), kein Framework, keine externen Ressourcen.
Einfach den Ordner auf den Webspace legen; `index.html` ist die Startseite.
Die Ordner `_build/` und `_pruefung/` gehören **nicht** auf den Server.

## Ändern

1. Einstellungen (Domain, Team ein/aus, Ziel der Termin-Knöpfe, Chat-Adresse, Farbvariante):
   **`_build/config.py`** – die eine Stelle.
2. Texte: `_build/data.py` (Fachinhalte) und `_build/content_*.py` (Seiten).
3. Bilder: Datei nach `assets/img/<name>.jpg` legen, Liste in `assets/BILDER.md`.
4. Danach im Ordner `praxis-final`:
   ```
   python3 _build/build.py
   ```
   (nur Python 3, keine Zusatzpakete). Erzeugt alle Seiten, `sitemap.xml`, `robots.txt`,
   `assets/js/config.js` und `assets/BILDER.md`.

Wer lieber direkt im HTML arbeitet, kann das tun – dann den Build nicht mehr laufen lassen,
sonst überschreibt er die Änderungen.

## Lokal ansehen

```
python3 -m http.server 4173
```
und `http://127.0.0.1:4173` öffnen.

## Prüfen

```
python3 _pruefung/links.py
node _pruefung/browsertest.cjs <ordner-für-screenshots>
```
(Browsertest braucht Node mit Playwright und einen laufenden lokalen Server.)

## Dokumente

- `PLAN.md` – Designsystem, Kontraste, Skill-Konflikte
- `ENTSCHEIDUNGEN.md` – getroffene Entscheidungen, Backend-Prüfung
- `OFFENE-PUNKTE.md` – was vor dem Livegang fehlt
- `AUDITS.md` – Ergebnisse aller Prüfläufe
