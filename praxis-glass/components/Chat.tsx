'use client';
import { AnimatePresence } from 'framer-motion';
import dynamic from 'next/dynamic';
import { useCallback, useEffect, useRef, useState } from 'react';
import type { Sprache } from '@/lib/i18n';
import type { Texte } from '@/texte/typ';
import { Reflex, glasKlasse } from './Glas';
import s from './Chat.module.css';

const Fenster = dynamic(() => import('./ChatFenster').then((r) => r.ChatFenster), { ssr: false });
export type ChatTexte = Texte['chat'] & { datenschutz: string };

/** Glaskugel unten rechts. Das Fenster wird erst beim Öffnen geladen, vorher entsteht keine Verbindung. */
export function Chat({ lang, t }: { lang: Sprache; t: ChatTexte }) {
  const [offen, setOffen] = useState(false);
  const [geladen, setGeladen] = useState(false);
  const [weicht, setWeicht] = useState(false);
  const kugel = useRef<HTMLButtonElement>(null);
  const zu = useCallback(() => { setOffen(false); requestAnimationFrame(() => kugel.current?.focus({ preventScroll: true })); }, []);

  // Die Kugel weicht aus, sobald sie einen Knopf, Link oder ein Eingabefeld verdecken würde.
  useEffect(() => {
    let uhr = 0;
    const pruefe = () => {
      uhr = 0; const el = kugel.current?.parentElement; if (!el) return;
      const r = el.getBoundingClientRect();
      const treffer = [[.5, .5], [.02, .02], [.98, .02], [.02, .98], [.98, .98], [.5, .02], [.02, .5]].some(([x, y]) =>
        document.elementsFromPoint(r.left + r.width * x, r.top + r.height * y).some((z) => !el.contains(z) && z.closest('main,footer') && z.closest('a,button,input,textarea,summary,label')));
      setWeicht(treffer);
    };
    const plane = () => { if (!uhr) uhr = window.setTimeout(pruefe, 120); };
    addEventListener('scroll', plane, { passive: true }); addEventListener('resize', plane);
    document.addEventListener('click', plane); plane();
    return () => { clearTimeout(uhr); removeEventListener('scroll', plane); removeEventListener('resize', plane); document.removeEventListener('click', plane); };
  }, []);

  return (
    <div data-chat="" data-nur-js="">
      <div className={s.ort} style={{ width: '3.75rem', height: '3.75rem', pointerEvents: 'none' }}>
        <button ref={kugel} type="button" hidden={offen} style={{ pointerEvents: weicht ? undefined : 'auto', display: offen ? 'none' : undefined }} data-weicht={weicht ? '' : undefined}
          className={glasKlasse({ stufe: 'klar', fest: !weicht }, s.kugel)} data-glas="" aria-label={t.oeffnen} aria-expanded={offen} onClick={() => { setGeladen(true); setOffen(true); }}>
          <Reflex />
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M4 11.500C4 7.900 7.600 5 12 5s8 2.900 8 6.500S16.400 18 12 18c-.9 0-1.800-.1-2.600-.35L5.500 19.500l.8-3.300A6 6 0 0 1 4 11.500Z" /></svg>
        </button>
      </div>
      {geladen && <AnimatePresence>{offen && <Fenster key="chat" lang={lang} t={t} zu={zu} />}</AnimatePresence>}
    </div>
  );
}
