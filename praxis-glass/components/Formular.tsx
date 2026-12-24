'use client';
import Link from 'next/link';
import { type FormEvent, useRef, useState } from 'react';
import { GRENZEN, pruefe, type Eingabe, type Feld } from '@/lib/formular';
import { pfad, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import type { Texte } from '@/texte/typ';
import { Glas } from './Glas';
import { Knopf } from './Knopf';
import s from './Formular.module.css';

export function Formular({ lang, t, aktiv }: { lang: Sprache; t: Texte['formular']; aktiv: boolean }) {
  const [stand, setStand] = useState<'frei' | 'sendet' | 'danke' | 'fehler'>('frei');
  const [falsch, setFalsch] = useState<Feld[]>([]);
  const form = useRef<HTMLFormElement>(null);
  const danke = useRef<HTMLParagraphElement>(null);
  const meldungen: Record<Feld, string> = { name: t.fehlerName, kontakt: t.fehlerKontakt, anliegen: t.fehlerAnliegen, einwilligung: t.fehlerEinwilligung };

  const zeige = (f: Feld[]) => { setFalsch(f); if (f[0]) (form.current?.elements.namedItem(f[0]) as HTMLElement | null)?.focus(); };

  async function sende(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (stand === 'sendet') return;
    const daten = new FormData(e.currentTarget);
    const wert = (n: Feld) => String(daten.get(n) ?? '');
    const eingabe: Eingabe = { name: wert('name'), kontakt: wert('kontakt'), anliegen: wert('anliegen'), einwilligung: wert('einwilligung') };
    const f = pruefe(eingabe);
    if (f.length) return zeige(f);
    setFalsch([]); setStand('sendet');
    try {
      const r = await fetch('/api/kontakt', { method: 'POST', body: daten, headers: { Accept: 'application/json' }, signal: AbortSignal.timeout(30_000) });
      const a = (await r.json()) as { ok: boolean; felder?: Feld[] };
      if (a.ok) { setStand('danke'); requestAnimationFrame(() => danke.current?.focus()); return; }
      setStand(a.felder?.length ? 'frei' : 'fehler'); if (a.felder?.length) zeige(a.felder);
    } catch { setStand('fehler'); }
  }

  const feld = (n: Exclude<Feld, 'einwilligung'>, label: string, mehr: { autoComplete?: string; mehrzeilig?: boolean }) => {
    const p = {
      id: `f-${n}`, name: n, required: true, maxLength: GRENZEN[n], autoComplete: mehr.autoComplete,
      'aria-invalid': falsch.includes(n) || undefined,
      'aria-describedby': [falsch.includes(n) ? `f-${n}-fehler` : '', n === 'anliegen' ? 'f-hinweis' : ''].filter(Boolean).join(' ') || undefined,
    };
    return (
      <div className={s.feld}>
        <label htmlFor={p.id}>{label}</label>
        {mehr.mehrzeilig ? <textarea rows={3} {...p} /> : <input type="text" {...p} />}
        {n === 'anliegen' && <p id="f-hinweis" className="leise">{t.hinweis}</p>}
        {falsch.includes(n) && <p id={`f-${n}-fehler`} className={s.fehler}>{meldungen[n]}</p>}
      </div>
    );
  };

  return (
    <Glas stufe="mittel" className={s.platte}>
      <div className={s.form}>
        <h3>{t.titel}</h3>
        {!aktiv ? (
          <>
            <p>{t.aus}</p>
            <p><a className="link" href={PRAXIS.telHref}>{PRAXIS.tel}</a><br /><a className="link" href={`mailto:${PRAXIS.mail}`}>{PRAXIS.mail}</a></p>
          </>
        ) : stand === 'danke' ? (
          <p ref={danke} tabIndex={-1} role="status" className={s.meldung}>{t.danke}</p>
        ) : (
          <form ref={form} className={s.form} method="post" action="/api/kontakt" onSubmit={sende}>
            <p id="gesendet" className={`${s.meldung} ${s.ziel}`}>{t.danke}</p>
            <p id="fehler" className={`${s.meldung} ${s.ziel}`}>{t.fehler} {PRAXIS.tel}</p>
            <input type="hidden" name="lang" value={lang} />
            {feld('name', t.name, { autoComplete: 'name' })}
            {feld('kontakt', t.kontakt, { autoComplete: 'email' })}
            {feld('anliegen', t.anliegen, { mehrzeilig: true })}
            <div className={s.honig} aria-hidden="true"><label>{t.honig}<input name="website" tabIndex={-1} autoComplete="off" /></label></div>
            <div className={s.feld}>
              <label className={s.haken} style={{ fontWeight: 400 }}>
                <input type="checkbox" name="einwilligung" value="ja" required aria-invalid={falsch.includes('einwilligung') || undefined} aria-describedby={falsch.includes('einwilligung') ? 'f-einw-fehler' : undefined} />
                <span>{t.einwilligung}</span>
              </label>
              {falsch.includes('einwilligung') && <p id="f-einw-fehler" className={s.fehler}>{t.fehlerEinwilligung}</p>}
              <p><Link className="link" href={pfad(lang, 'datenschutz')}>{t.datenschutz}</Link></p>
            </div>
            <div aria-live="polite">{stand === 'fehler' && <p className={`${s.meldung} ${s.fehler}`}>{t.fehler} <a className="link" href={PRAXIS.telHref}>{PRAXIS.tel}</a></p>}</div>
            <div><Knopf type="submit" art="gold" disabled={stand === 'sendet'}><span>{stand === 'sendet' ? t.sendet : t.senden}</span></Knopf></div>
          </form>
        )}
      </div>
    </Glas>
  );
}
