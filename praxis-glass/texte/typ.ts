import type { de } from './de';

type Weit<T> = T extends string ? string
  : T extends readonly (infer U)[] ? Weit<U>[]
  : { [K in keyof T]: Weit<T[K]> };

/** Aufbau jeder Sprachdatei. Fehlt in einer Übersetzung ein Eintrag, bricht der Build ab. */
export type Texte = Weit<typeof de>;
export type Schwerpunkt = Texte['schwerpunkt']['longevity'];
