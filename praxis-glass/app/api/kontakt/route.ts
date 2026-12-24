import nodemailer from 'nodemailer';
import { istMail, pruefe, type Eingabe } from '@/lib/formular';
import { istSprache, pfad } from '@/lib/i18n';
import { versandDaten } from '@/lib/versand';

export const runtime = 'nodejs';

/** Einfache Bremse je Server-Instanz. Ergänzend empfohlen: Vercel Firewall (README). */
const versuche = new Map<string, number[]>();
function zuOft(ip: string) {
  const jetzt = Date.now();
  if (versuche.size > 5000) versuche.clear();
  const liste = (versuche.get(ip) ?? []).filter((t) => jetzt - t < 600_000);
  liste.push(jetzt); versuche.set(ip, liste);
  return liste.length > 5;
}

export async function POST(anfrage: Request) {
  const perSkript = anfrage.headers.get('accept')?.includes('application/json');
  let lang = 'de';
  const antwort = (ok: boolean, status: number, felder?: string[]) => {
    if (perSkript) return Response.json({ ok, felder }, { status, headers: { 'Cache-Control': 'no-store' } });
    // Ohne JavaScript: zurück zur Kontaktseite mit sichtbarer Meldung (:target)
    const ziel = pfad(istSprache(lang) ? lang : 'de', 'kontakt', ok ? '#gesendet' : '#fehler');
    return new Response(null, { status: 303, headers: { Location: ziel } });
  };

  const herkunft = anfrage.headers.get('origin');
  const host = anfrage.headers.get('x-forwarded-host') ?? anfrage.headers.get('host');
  try { if (herkunft && new URL(herkunft).host !== host) return antwort(false, 403); } catch { return antwort(false, 403); }
  if (Number(anfrage.headers.get('content-length') ?? 0) > 20_000) return antwort(false, 413);

  let daten: FormData;
  try { daten = await anfrage.formData(); } catch { return antwort(false, 400); }
  const feld = (n: string) => { const w = daten.get(n); return typeof w === 'string' ? w : ''; };
  lang = feld('lang');

  // Honeypot: gefüllt heißt Bot. Freundlich antworten, nichts senden.
  if (feld('website')) return antwort(true, 200);

  const eingabe: Eingabe = { name: feld('name'), kontakt: feld('kontakt'), anliegen: feld('anliegen'), einwilligung: feld('einwilligung') };
  const felder = pruefe(eingabe);
  if (felder.length) return antwort(false, 422, felder);

  const v = versandDaten();
  if (!v) return antwort(false, 503);
  if (zuOft((anfrage.headers.get('x-forwarded-for') ?? 'lokal').split(',')[0].trim())) return antwort(false, 429);

  try {
    const post = nodemailer.createTransport({
      host: v.host, port: v.port, secure: v.port === 465, requireTLS: v.port !== 465,
      auth: { user: v.user, pass: v.pass }, connectionTimeout: 10_000, greetingTimeout: 10_000, socketTimeout: 15_000,
    });
    const kontakt = eingabe.kontakt.trim();
    await post.sendMail({
      from: v.von, to: v.an, replyTo: istMail(kontakt) ? kontakt : undefined,
      subject: 'Nachricht über die Website',
      text: `Name: ${eingabe.name.trim()}\nKontakt: ${kontakt}\nSprache: ${istSprache(lang) ? lang : 'de'}\n\nAnliegen:\n${eingabe.anliegen.trim()}\n\nEinwilligung zur Beantwortung: erteilt`,
    });
    return antwort(true, 200);
  } catch (e) {
    // Keine personenbezogenen Daten ins Protokoll
    console.error('Kontaktformular: Versand fehlgeschlagen', (e as { code?: string }).code ?? 'unbekannt');
    return antwort(false, 502);
  }
}
