/** Filme liegen als public/film/<name>.mp4 und <name>-hoch.mp4, dazu je ein Standbild (.jpg). Quellen: BILDER.md */
export type FilmName = 'hero' | 'longevity' | 'orthopaedie' | 'funktionell' | 'wasser' | 'gold' | 'flug';

/** Ein Schalter für alle Filme der Seite. */
let an = true, zahl = 0;
const hoerer = new Set<() => void>();
const melde = () => hoerer.forEach((h) => h());
export const filme = {
  hoere: (h: () => void) => { hoerer.add(h); return () => { hoerer.delete(h); }; },
  an: () => an,
  gibt: () => zahl > 0,
  schalte: () => { an = !an; melde(); },
  dazu: () => { zahl++; melde(); return () => { zahl--; melde(); }; },
};
