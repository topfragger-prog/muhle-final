# Bilder und Videos

## Videos

Je Motiv vier Dateien in `public/film/`: `<name>.mp4` (quer), `<name>-hoch.mp4` (hoch) und zu jeder ein Standbild `.jpg`. Alle ohne Ton, unter 4 MB, als weiche Schleife, einheitlich dunkel und leicht entsättigt.

| Name | Verwendung | Quelle | Urheber | Anmerkung |
|---|---|---|---|---|
| `hero` | Startseite, erste Szene | [Morning Walk in a Sunlit Forest Path](https://www.pexels.com/video/morning-walk-in-a-sunlit-forest-path-31807948/) | Matthias Groeneveld | im Auftrag vorgegeben |
| `longevity` | Longevity | [Couple Hiking Together](https://www.pexels.com/video/couple-hiking-together-7786505/) | Kampus Production | im Auftrag vorgegeben. Personen von hinten |
| `orthopaedie` | Orthopädie | [Professional Fixing a Person's Posture](https://www.pexels.com/video/professional-fixing-a-person-s-posture-5793440/) | Yan Krukau | selbst gesucht. Auf Hand und Schulter beschnitten, kein Gesicht im Bild |
| `funktionell` | Funktionelle Medizin | [Person Pouring Liquid from the Test Tube](https://www.pexels.com/video/person-pouring-liquid-from-the-test-tube-8486033/) | Ivan S | selbst gesucht. Nur eine Hand im Handschuh |
| `wasser` | Leistungen, Seitenhintergrund | [Water](https://www.pexels.com/video/water-5814602/) | Videogrammer.com | im Auftrag vorgegeben |
| `gold` | Schluss, „Ihr Termin“ | [Golden Sunlight Reflected on the Water](https://www.pexels.com/video/golden-sunlight-reflected-on-the-water-5814479/) | Videogrammer.com | im Auftrag vorgegeben |
| `flug` | Flugmedizin | [Aerial View of Airplane Wing Over Clouds](https://www.pexels.com/video/aerial-view-of-airplane-wing-over-clouds-33299649/) | Jomin Thach | selbst gesucht, ersetzt das 3D-Bild. Auf Wolken beschnitten, keine Airline erkennbar |

**Lizenz:** [Pexels-Lizenz](https://www.pexels.com/license/): kostenlos, auch gewerblich, Bearbeitung erlaubt, Namensnennung nicht nötig. Erkennbare Personen dürfen nicht in schlechtem Licht, etwa als krank, gezeigt werden, und es darf nicht so wirken, als empfehlen sie die Praxis. Deshalb: keine Bildunterschriften wie „unsere Patienten“.

**Vor dem Livegang bitte prüfen:** Die Pexels-Seiten ließen sich hier nicht automatisch öffnen (Status 403). Titel und Urheber stammen aus der Websuche, die Videos aus dem normalen Download-Link. Bitte jede Quelle einmal aufrufen und Name und Lizenz abgleichen.

Entfernt: alle 3D-Bilder und das Baden-Baden-Video mit ungeklärten Rechten.

## Weitere Dateien

| Datei (`public/…`) | Verwendung | Quelle | Lizenz |
|---|---|---|---|
| `bilder/grund.jpg` | fester Hintergrund | Standbild aus `wasser`, abgedunkelt | wie oben |
| `bilder/og.jpg` | Vorschaubild beim Teilen | Standbild aus `hero` mit Name | wie oben |
| `logo/logo-a.svg` | Logo im Einsatz | Neuzeichnung | eigene Arbeit |
| `logo/logo-b.svg` | zweite Variante, nicht eingesetzt | Neuzeichnung | eigene Arbeit |
| `fonts/inter-*.woff2` | Schrift | Inter | SIL Open Font License 1.1 (`fonts/`) |
| `downloads/*.pdf` | Flugmedizin-Formulare | aus `praxis-final` | **【Herausgeber und Stand prüfen】** |

Die Standbilder sind Ausgangsmaterial. An Besucher liefert `next/image` AVIF oder WebP in passender Größe.

## Fehlt: Porträt

Platzhalter auf „Über mich“. Einbau:

1. `public/bilder/portrait.jpg` ablegen: Hochformat 4:5, mindestens 1200 × 1500 px, helles ruhiges Licht, neutraler Hintergrund.
2. In `components/Bausteine.tsx` die Funktion `Portrait` ersetzen:

```tsx
import portrait from '@/public/bilder/portrait.jpg';

export function Portrait(_: { text: string }) {
  return <div className={s.portrait}><Image src={portrait} alt={PRAXIS.name} fill placeholder="blur" sizes="(min-width: 56rem) 480px, 100vw" style={{ objectFit: 'cover' }} /></div>;
}
```

Bitte ein echtes Foto von Dr. med. Hildegard Muhle, kein Stockfoto.

## Austauschen

Gleiche Dateinamen verwenden, stumm, 5 bis 12 Sekunden, nahtlose Schleife, unter 4 MB, Standbild aus dem ersten Bild. Videos werden ein Jahr lang im Browser gespeichert: Nach dem Livegang neue Namen vergeben und in `lib/film.ts` eintragen.
