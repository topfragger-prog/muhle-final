export const GRUPPEN = ['longevity', 'orthopaedie', 'funktionell'] as const;
export type Gruppe = (typeof GRUPPEN)[number];

export const GRUPPEN_SEITE = {
  longevity: 'longevity', orthopaedie: 'orthopaedie', funktionell: 'funktionelle-medizin',
} as const;

/** Zuordnung und Reihenfolge. `start`: auf der Startseite sichtbar (höchstens 8 insgesamt). */
export const LEISTUNGEN = [
  { id: 'praevention', gruppe: 'longevity', start: true },
  { id: 'labor', gruppe: 'longevity', start: true },
  { id: 'hormone', gruppe: 'longevity', start: true },
  { id: 'ernaehrung', gruppe: 'longevity', start: false },
  { id: 'osteopathie', gruppe: 'orthopaedie', start: true },
  { id: 'chirotherapie', gruppe: 'orthopaedie', start: true },
  { id: 'schmerz', gruppe: 'orthopaedie', start: true },
  { id: 'akupunktur', gruppe: 'orthopaedie', start: false },
  { id: 'sport', gruppe: 'orthopaedie', start: false },
  { id: 'neural', gruppe: 'orthopaedie', start: false },
  { id: 'anamnese', gruppe: 'funktionell', start: true },
  { id: 'darm', gruppe: 'funktionell', start: true },
  { id: 'naehrstoffe', gruppe: 'funktionell', start: false },
  { id: 'mayr', gruppe: 'funktionell', start: false },
  { id: 'umwelt', gruppe: 'funktionell', start: false },
  { id: 'hypnose', gruppe: 'funktionell', start: false },
  { id: 'onkologie', gruppe: 'funktionell', start: false },
] as const satisfies readonly { id: string; gruppe: Gruppe; start: boolean }[];
export type LeistungId = (typeof LEISTUNGEN)[number]['id'];
