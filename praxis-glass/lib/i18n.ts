export const SPRACHEN = ['de', 'en', 'fr', 'uk', 'ru', 'zh'] as const;
export type Sprache = (typeof SPRACHEN)[number];
export const STANDARD: Sprache = 'de';

/** Name jeder Sprache in ihr selbst und Kürzel für den Umschalter. */
export const SPRACHNAMEN: Record<Sprache, { name: string; kurz: string; html: string; og: string }> = {
  de: { name: 'Deutsch', kurz: 'DE', html: 'de', og: 'de_DE' },
  en: { name: 'English', kurz: 'EN', html: 'en', og: 'en_GB' },
  fr: { name: 'Français', kurz: 'FR', html: 'fr', og: 'fr_FR' },
  uk: { name: 'Українська', kurz: 'UK', html: 'uk', og: 'uk_UA' },
  ru: { name: 'Русский', kurz: 'RU', html: 'ru', og: 'ru_RU' },
  zh: { name: '中文', kurz: '中文', html: 'zh-Hans', og: 'zh_CN' },
};

/** '' ist die Startseite. Die Adressen sind in allen Sprachen gleich (siehe ENTSCHEIDUNGEN.md). */
export const SEITEN = [
  '', 'longevity', 'orthopaedie', 'funktionelle-medizin', 'leistungen', 'ueber-mich',
  'flugmedizin', 'kontakt', 'impressum', 'datenschutz',
] as const;
export type Seite = (typeof SEITEN)[number];

export const istSprache = (s: string): s is Sprache => (SPRACHEN as readonly string[]).includes(s);
export const istSeite = (s: string): s is Seite => (SEITEN as readonly string[]).includes(s);

/** Öffentliche Adresse: Deutsch ohne Kürzel, alle anderen mit. */
export function pfad(lang: Sprache, seite: Seite = '', anker = ''): string {
  const teile = [lang === STANDARD ? '' : lang, seite].filter(Boolean).join('/');
  return `/${teile}${anker}`;
}
