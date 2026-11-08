# Bildplätze

Jeder Bildplatz entspricht **genau einer Datei** unter `assets/img/`. Fehlt die Datei,
zeigt die Seite einen deutlich erkennbaren Platzhalter mit Motiv und Dateipfad.

**Befüllen:** Foto als JPG unter genau diesem Namen ablegen, dann `python3 _build/build.py`
ausführen (setzt Breite/Höhe und ersetzt den Platzhalter). Empfohlen: 2000 px Breite,
Qualität 80, möglichst unter 400 KB. Keine externen Bild-URLs, keine Stockfotos ohne Bezug.

| Datei | Motiv | Alternativtext | verwendet auf | Status |
|---|---|---|---|---|
| `assets/img/akupunktur.jpg` | Akupunktur, Nadeln und Behandlung | Akupunkturnadeln in sterilen Verpackungen | leistungen.html, akupunktur-tcm.html | **fehlt** |
| `assets/img/allee.jpg` | Baden-Baden, Lichtentaler Allee | Lichtentaler Allee im Herbst | akupunktur-tcm.html | **fehlt** |
| `assets/img/bewegung.jpg` | Longevity, Bewegung | Spaziergang in der Natur | index.html, longevity.html, schmerzmedizin.html | **fehlt** |
| `assets/img/detail.jpg` | Praxis, Detail (Material, Licht) | Detail der Praxisräume | funktionelle-medizin.html, osteopathie.html | **fehlt** |
| `assets/img/empfang.jpg` | Praxis, Empfang | Empfang der Praxis | funktionelle-medizin.html | **fehlt** |
| `assets/img/ernaehrung.jpg` | Ernährung, Mahlzeit | Ausgewogene Mahlzeit | ernaehrungsmedizin.html | **fehlt** |
| `assets/img/flug.jpg` | Flugmedizin, Wolken | Flugzeug über den Wolken | index.html | **fehlt** |
| `assets/img/gespraech.jpg` | Sprechstunde, Gespräch am Schreibtisch | Ärztliches Gespräch in der Praxis | index.html, funktionelle-medizin.html, ernaehrungsmedizin.html, hormonmedizin.html, schmerzmedizin.html, osteopathie.html, akupunktur-tcm.html, integrative-onkologie.html | **fehlt** |
| `assets/img/haende.jpg` | Osteopathie, Hände | Hände bei einer manuellen Untersuchung | leistungen.html, osteopathie.html | **fehlt** |
| `assets/img/hormone.jpg` | Hormonmedizin, Diagnostik | Laborröhrchen für die Hormondiagnostik | leistungen.html, hormonmedizin.html | **fehlt** |
| `assets/img/kraeuter.jpg` | Naturheilkunde, Kräuter | Getrocknete Heilkräuter | akupunktur-tcm.html | **fehlt** |
| `assets/img/labor.jpg` | Diagnostik, Labor | Blutprobe im Labor | funktionelle-medizin.html, hormonmedizin.html | **fehlt** |
| `assets/img/labor2.jpg` | Diagnostik, Laborarbeitsplatz | Laborarbeitsplatz | leistungen.html | **fehlt** |
| `assets/img/mayr.jpg` | Mayr-Medizin, Gemüse | Frisches Gemüse | leistungen.html, ernaehrungsmedizin.html | **fehlt** |
| `assets/img/mikrobiom.jpg` | Ernährung, frische Lebensmittel | Frische Lebensmittel auf einem Tisch | leistungen.html | **fehlt** |
| `assets/img/onko.jpg` | Onkologie, Mistel | Mistelzweig | leistungen.html, integrative-onkologie.html | **fehlt** |
| `assets/img/portrait.jpg` | Porträt Dr. Muhle, hochformatig | Dr. Hildegard Muhle | index.html | **fehlt** |
| `assets/img/praxis-raum.jpg` | Praxis, Behandlungsraum | Behandlungsraum der Praxis | index.html, leistungen.html | **fehlt** |
| `assets/img/schlaf.jpg` | Longevity, Schlaf und Regeneration | Ruhiger Rückzugsort mit Leinen | longevity.html | **fehlt** |
| `assets/img/schmerz.jpg` | Schmerzmedizin, Untersuchung | Ruhige Behandlungssituation | leistungen.html, schmerzmedizin.html | **fehlt** |
| `assets/img/stadt.jpg` | Baden-Baden, Luftbild | Baden-Baden aus der Luft | index.html | vorhanden |
| `assets/img/stadt2.jpg` | Baden-Baden, Dächer | Blick über die Dächer von Baden-Baden | schmerzmedizin.html, 404.html | vorhanden |
| `assets/img/stadt3.jpg` | Baden-Baden, Lage | Baden-Baden zwischen den Schwarzwaldhügeln | funktionelle-medizin.html, integrative-onkologie.html | vorhanden |
| `assets/img/stadt4.jpg` | Baden-Baden, Stadt | Baden-Baden mit Stiftskirche | osteopathie.html | vorhanden |
| `assets/img/wald.jpg` | Natur, Schwarzwald | Lichtdurchfluteter Schwarzwald | longevity.html, leistungen.html, hormonmedizin.html | **fehlt** |
| `assets/img/wald2.jpg` | Natur, Nebel | Nebel über den Schwarzwaldhügeln | integrative-onkologie.html | **fehlt** |
| `assets/img/wasser.jpg` | Regulation, Wasser | Ruhige Wasseroberfläche | leistungen.html, ernaehrungsmedizin.html | **fehlt** |

## Videos

| Datei | Zweck | Status |
|---|---|---|
| `assets/video/hero-1080.mp4` | Hero, Modus „Funktionelle Medizin“ (Baden-Baden, 1920×1080, ohne Ton) | vorhanden, Platzhalter für `hero-mode-1.mp4` |
| `assets/video/hero-mode-1.mp4` | Hero, Modus „Funktionelle Medizin“ | **fehlt** – bis dahin `hero-1080.mp4` |
| `assets/video/hero-mode-2.mp4` | Hero, Modus „Longevity“ | **fehlt** – bis dahin Standbild `stadt3.jpg` mit Hinweis |

Video ablegen und `python3 _build/build.py` ausführen; der Build bindet vorhandene Dateien automatisch ein.
