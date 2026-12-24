# Bilder und Videos

Im Auftrag war Material angekündigt, es lag aber keines bei. Unsplash und Pexels ließen sich aus der Arbeitsumgebung nicht automatisch abrufen (Bot-Schutz). Das wurde nicht umgangen.
Darum: eigene 3D-Darstellungen und das vorhandene Baden-Baden-Video.

## Vorhanden

| Datei (`public/…`) | Verwendung | Quelle | Lizenz |
|---|---|---|---|
| `video/hero-breit.mp4`, `.webm` (1920 breit, 3,3 MB / 3,4 MB) | Hero, Querformat | Ausschnitt aus `vermittleract/praxis/video/badenbaden.mp4`, neu geschnitten und aufgehellt | **【Urheber und Nutzungsrechte klären】** |
| `video/hero-hoch.mp4`, `.webm` (1,7 MB / 1,7 MB) | Hero, Hochformat | wie oben | **【wie oben】** |
| `bilder/hero-poster.jpg` | Standbild des Hero-Videos | wie oben | **【wie oben】** |
| `bilder/stadt.jpg` | Hintergrund „Ihr Termin“ | Standbild aus demselben Video | **【wie oben】** |
| `bilder/og.jpg` | Vorschaubild beim Teilen | aus eigenen Darstellungen | eigene Arbeit |
| `bilder/longevity.jpg` | Longevity (Jahresringe) | eigene 3D-Darstellung (Blender) | eigene Arbeit |
| `bilder/orthopaedie.jpg` | Orthopädie (Säule) | eigene 3D-Darstellung | eigene Arbeit |
| `bilder/zusammen.jpg` | Kapitel 3, Leistungen | eigene 3D-Darstellung | eigene Arbeit |
| `bilder/funktionell.jpg` | Funktionelle Medizin (verbundene Kugeln) | eigene 3D-Darstellung | eigene Arbeit |
| `bilder/flug.jpg` | Flugmedizin (Flügel und Bahn) | eigene 3D-Darstellung | eigene Arbeit |
| `bilder/licht.jpg` | ruhiger Seitenhintergrund | eigene 3D-Darstellung, weichgezeichnet | eigene Arbeit |
| `logo/logo-a.svg` | Logo im Einsatz | Neuzeichnung | eigene Arbeit |
| `logo/logo-b.svg` | zweite Variante, nicht eingesetzt | Neuzeichnung | eigene Arbeit |
| `fonts/inter-*.woff2` | Schrift | Inter | SIL Open Font License 1.1 (`fonts/`) |
| `downloads/*.pdf` | Flugmedizin-Formulare | aus `praxis-final` | **【Herausgeber und Stand prüfen】** |

Die JPG-Dateien sind Ausgangsmaterial. An Besucher liefert `next/image` AVIF oder WebP in passender Größe.

## Fehlt: Porträt

Platzhalter auf Startseite und „Über mich“. Einbau:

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

- **Hero-Video:** gleiche Dateinamen verwenden, stumm, 8 bis 12 Sekunden, nahtlose Schleife, je Datei unter 4 MB. Dazu `hero-poster.jpg` aus dem ersten Bild. Videos werden ein Jahr lang im Browser gespeichert: Nach dem Livegang neue Dateinamen vergeben und in `components/Hero.tsx` anpassen.
- **Schwerpunktbilder:** gleicher Dateiname, 2000 × 1250 px, hell, viel Ruhe im unteren linken Drittel (dort liegt das Glas).
- **Lizenzfreie Ergänzung** (Pexels, Unsplash): Quelle, Urheber und Lizenz hier eintragen.
