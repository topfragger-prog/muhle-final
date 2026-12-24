import 'server-only';

/** Zugangsdaten nur aus Umgebungsvariablen. Fehlt eine, ist das Formular abgeschaltet. */
export function versandDaten() {
  const { SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, KONTAKT_VON, KONTAKT_AN } = process.env;
  if (!SMTP_HOST || !SMTP_USER || !SMTP_PASS || !KONTAKT_VON || !KONTAKT_AN) return null;
  const port = Number(SMTP_PORT) || 587;
  return { host: SMTP_HOST, port, user: SMTP_USER, pass: SMTP_PASS, von: KONTAKT_VON, an: KONTAKT_AN };
}
export const formularAktiv = () => versandDaten() !== null;
