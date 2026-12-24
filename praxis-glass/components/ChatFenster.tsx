'use client';
import { m } from 'framer-motion';
import Link from 'next/link';
import { type FormEvent, useEffect, useRef, useState } from 'react';
import { pfad, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import { useFokusfalle } from './Bewegung';
import type { ChatTexte } from './Chat';
import { Reflex, glasKlasse } from './Glas';
import { Knopf } from './Knopf';
import s from './Chat.module.css';

/* Verhalten wie praxis-final/assets/js/chat.js: Zustimmung je Seitenaufruf, höchstens 20 Nachrichten
   zu 1000 Zeichen, 30 s Zeitgrenze, keine Cookies, Verlauf nur im Arbeitsspeicher. Neu: `lang`. */
const ZIEL = process.env.NEXT_PUBLIC_CHAT_ENDPOINT ?? '';
const LAENGE = 1000, VERLAUF = 20, ZEIT = 30_000;
type Nachricht = { role: 'user' | 'assistant'; content: string };
type Eintrag = Nachricht & { art?: 'fehler' | 'aus' };

// Überlebt Schließen und Seitenwechsel innerhalb der Website, nicht das Neuladen.
const speicher = { ok: false, log: [] as Eintrag[], verlauf: [] as Nachricht[] };

export function ChatFenster({ lang, t, zu }: { lang: Sprache; t: ChatTexte; zu: () => void }) {
  const [ok, setOk] = useState(speicher.ok);
  const [haken, setHaken] = useState(false);
  const [log, setLog] = useState<Eintrag[]>(speicher.log);
  const [wartet, setWartet] = useState(false);
  const [leer, setLeer] = useState(false);
  const fenster = useRef<HTMLDivElement>(null);
  const rumpf = useRef<HTMLDivElement>(null);
  const eingabe = useRef<HTMLTextAreaElement>(null);
  const schmal = typeof window !== 'undefined' && matchMedia('(max-width: 39.99rem)').matches;
  useFokusfalle(fenster, true, zu, schmal);

  useEffect(() => { fenster.current?.querySelector<HTMLElement>(speicher.ok ? 'textarea' : 'input')?.focus({ preventScroll: true }); }, [ok]);
  useEffect(() => { rumpf.current?.scrollTo({ top: ok ? rumpf.current.scrollHeight : 0 }); }, [log, wartet, ok]);

  const dazu = (e: Eintrag) => { speicher.log = [...speicher.log, e]; setLog(speicher.log); };
  const beginne = () => { speicher.ok = true; if (!speicher.log.length) dazu({ role: 'assistant', content: t.gruss }); setOk(true); };

  async function sende(e?: FormEvent) {
    e?.preventDefault();
    const feld = eingabe.current; if (!feld || wartet) return;
    const text = feld.value.trim();
    if (!text) { setLeer(true); feld.focus(); return; }
    setLeer(false); feld.value = '';
    dazu({ role: 'user', content: text });
    if (!ZIEL) { dazu({ role: 'assistant', content: t.aus, art: 'aus' }); return; }
    speicher.verlauf = [...speicher.verlauf, { role: 'user' as const, content: text }].slice(-VERLAUF);
    while (speicher.verlauf[0]?.role === 'assistant') speicher.verlauf.shift();
    setWartet(true);
    try {
      const r = await fetch(ZIEL, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', referrerPolicy: 'no-referrer',
        body: JSON.stringify({ messages: speicher.verlauf, lang }), signal: AbortSignal.timeout(ZEIT),
      });
      if (!r.ok) throw new Error(String(r.status));
      const d: unknown = await r.json();
      const antwort = typeof (d as { reply?: unknown })?.reply === 'string' ? (d as { reply: string }).reply.trim() : '';
      if (!antwort) throw new Error('leer');
      speicher.verlauf.push({ role: 'assistant', content: antwort });
      dazu({ role: 'assistant', content: antwort });
    } catch { dazu({ role: 'assistant', content: t.fehler, art: 'fehler' }); }
    setWartet(false);
    requestAnimationFrame(() => eingabe.current?.focus({ preventScroll: true }));
  }

  return (
    <m.div ref={fenster} role="dialog" aria-modal={schmal} aria-labelledby="chat-titel" className={glasKlasse({ stufe: 'dicht' }, s.fenster)} data-glas=""
      initial={{ opacity: 0, scale: 0.35, y: 16 }} animate={{ opacity: 1, scale: 1, y: 0 }} exit={{ opacity: 0, scale: 0.5, y: 16 }}>
      <Reflex />
      <div className={s.kopf}>
        <div><h2 id="chat-titel">{t.titel}</h2><p className="leise">{t.unter}</p></div>
        <button type="button" className={s.zu} aria-label={t.schliessen} onClick={zu}>
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13" /></svg>
        </button>
      </div>
      {!ok ? (
        <div className={s.rumpf} ref={rumpf}>
          <h3>{t.vorab}</h3>
          <ul className={s.punkte}>{t.punkte.map((p) => <li key={p}>{p}</li>)}</ul>
          <label className={s.ok}><input type="checkbox" checked={haken} onChange={(e) => setHaken(e.target.checked)} /><span>{t.ok}</span></label>
          <div><Knopf art="gold" disabled={!haken} onClick={beginne}><span>{t.start}</span></Knopf></div>
          <p><Link className="link" href={pfad(lang, 'datenschutz', '#chat')} onClick={zu}>{t.datenschutz}</Link></p>
        </div>
      ) : (
        <>
          <div className={s.rumpf} ref={rumpf} role="log" aria-live="polite" aria-label={t.verlauf} tabIndex={0}>
            {log.map((e, i) => (
              <div key={i} className={`${s.msg} ${e.role === 'user' ? s.user : s.bot}`}>
                <span className="nur-vorlesen">{e.role === 'user' ? t.sie : t.bot}: </span>{e.content}
                {e.art && <><br /><a className="link" href={PRAXIS.telHref}>{PRAXIS.tel}</a></>}
                {e.art === 'aus' && <><br /><Link className="link" href={pfad(lang, 'kontakt', '#formular')} onClick={zu}>{t.zumFormular}</Link></>}
              </div>
            ))}
            {wartet && <p className={`${s.msg} ${s.bot} leise`}>{t.wartet}</p>}
          </div>
          <form className={s.eingabe} onSubmit={sende} noValidate>
            {leer && <p id="chat-fehler" className={s.fehler} role="alert">{t.leer}</p>}
            <div className={s.zeile}>
              <label className="nur-vorlesen" htmlFor="chat-eingabe">{t.eingabe}</label>
              <textarea id="chat-eingabe" ref={eingabe} rows={1} maxLength={LAENGE} autoComplete="off" placeholder={t.eingabe} aria-describedby={leer ? 'chat-fehler' : undefined}
                onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); void sende(); } }} />
              <Knopf type="submit" art="gold" rund disabled={wartet} aria-label={t.senden}>
                <svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M9 15V3M4 8l5-5 5 5" /></svg>
              </Knopf>
            </div>
            <p className={s.fuss}><a href="tel:112">{t.notfall}</a></p>
          </form>
        </>
      )}
    </m.div>
  );
}
