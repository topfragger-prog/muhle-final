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
