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

## Phase 4 – Ansatz, Longevity, Leistungen, sechs Schwerpunkte

### impeccable detect je Seite (gerendert)

| Seite | Lauf 1 | Maßnahme | Lauf 2 |
|---|---|---|---|
| funktionelle-medizin, longevity, osteopathie, akupunktur-tcm | nur cream-palette | – | nur cream-palette |
| leistungen, ernaehrungsmedizin, hormonmedizin, schmerzmedizin, integrative-onkologie | line-length ~94 Zeichen (Medizinischer Hinweis) | Maß auf 62ch, Hinweis begrenzt | nur cream-palette |

### design-taste-frontend `copy-lint` (kind: service)

- Lauf 1: funktionelle-medizin 4, longevity 6 Gedankenstriche über Budget (2) → in `data.py` durch Komma, Doppelpunkt, Klammer ersetzt.
- Lauf 2: alle Seiten **0 FAIL, 0 WARN**.

### HWG-Scan (Skript über alle Seiten)

Gesucht: hilft, wirkt gegen, heilt/Heilung, Entgiftung, Darmsanierung, Immunsystem, Erfolgsquote, garantiert, Detox, Anti-Aging, Verjüngung, Vorher/Nachher, Dank. Alle Treffer stehen in verneinenden oder abgrenzenden Sätzen („… kann nicht garantiert werden“, „Der Begriff „Darmsanierung“ ist medizinisch nicht einheitlich definiert“). Geändert: „Der Körper entgiftet selbst“ → „Leber und Nieren verarbeiten und scheiden selbst aus“. Interne Sätze („Die medizinischen Inhalte müssen vor der Veröffentlichung … freigegeben werden“, „fachlich zu prüfende Sammelbezeichnung“, Gelbfieber-Nachweis) aus dem sichtbaren Text entfernt und als HTML-Kommentar geführt.

### impeccable audit (Score, alle Phase-4-Seiten)

Accessibility 4 · Performance 4 · Theming 4 · Responsive 4 · Implementation Integrity 3 (viele Bildplätze noch Platzhalter, bewusst) – **19/20**.
