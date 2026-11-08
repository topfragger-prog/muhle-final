# Bildplätze

Jeder Bildplatz entspricht **genau einer Datei** unter `assets/img/`. Fehlt die Datei,
zeigt die Seite einen deutlich erkennbaren Platzhalter mit Motiv und Dateipfad.

**Befüllen:** Foto als JPG unter genau diesem Namen ablegen, dann `python3 _build/build.py`
ausführen (setzt Breite/Höhe und ersetzt den Platzhalter). Empfohlen: 2000 px Breite,
Qualität 80, möglichst unter 400 KB. Keine externen Bild-URLs, keine Stockfotos ohne Bezug.

| Datei | Motiv | Alternativtext | verwendet auf | Status |
|---|---|---|---|---|
| `assets/img/bewegung.jpg` | Longevity, Bewegung | Spaziergang in der Natur | index.html | **fehlt** |
| `assets/img/flug.jpg` | Flugmedizin, Wolken | Flugzeug über den Wolken | index.html | **fehlt** |
| `assets/img/gespraech.jpg` | Sprechstunde, Gespräch am Schreibtisch | Ärztliches Gespräch in der Praxis | index.html | **fehlt** |
| `assets/img/portrait.jpg` | Porträt Dr. Muhle, hochformatig | Dr. Hildegard Muhle | index.html | **fehlt** |
| `assets/img/praxis-raum.jpg` | Praxis, Behandlungsraum | Behandlungsraum der Praxis | index.html | **fehlt** |
| `assets/img/stadt.jpg` | Baden-Baden, Luftbild | Baden-Baden aus der Luft | index.html | vorhanden |
| `assets/img/stadt2.jpg` | Baden-Baden, Dächer | Blick über die Dächer von Baden-Baden | 404.html | vorhanden |

## Videos

| Datei | Zweck | Status |
|---|---|---|
| `assets/video/hero-1080.mp4` | Hero, Modus „Funktionelle Medizin“ (Baden-Baden, 1920×1080, ohne Ton) | vorhanden, Platzhalter für `hero-mode-1.mp4` |
| `assets/video/hero-mode-1.mp4` | Hero, Modus „Funktionelle Medizin“ | **fehlt** – bis dahin `hero-1080.mp4` |
| `assets/video/hero-mode-2.mp4` | Hero, Modus „Longevity“ | **fehlt** – bis dahin Standbild `stadt3.jpg` mit Hinweis |

Video ablegen und `python3 _build/build.py` ausführen; der Build bindet vorhandene Dateien automatisch ein.
