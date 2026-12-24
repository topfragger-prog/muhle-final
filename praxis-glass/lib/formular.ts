/** Prüfregeln, gemeinsam für Browser und Server. */
export const GRENZEN = { name: 100, kontakt: 160, anliegen: 600 } as const;
export type Feld = 'name' | 'kontakt' | 'anliegen' | 'einwilligung';
export type Eingabe = Record<Feld, string>;

const MAIL = /^[^\s@<>"',;]+@[^\s@<>"',;]+\.[^\s@<>"',;]{2,}$/;
export const istMail = (s: string) => MAIL.test(s);
const istTelefon = (s: string) => /^[+\d][\d\s()/.-]{5,24}$/.test(s) && s.replace(/\D/g, '').length >= 6;

export function pruefe(e: Eingabe): Feld[] {
  const f: Feld[] = [];
  const name = e.name.trim(), kontakt = e.kontakt.trim(), anliegen = e.anliegen.trim();
  if (name.length < 2 || name.length > GRENZEN.name || /[\r\n]/.test(name)) f.push('name');
  if (kontakt.length > GRENZEN.kontakt || !(istMail(kontakt) || istTelefon(kontakt))) f.push('kontakt');
  if (anliegen.length < 3 || anliegen.length > GRENZEN.anliegen) f.push('anliegen');
  if (e.einwilligung !== 'ja') f.push('einwilligung');
  return f;
}
