'use client';
import { useEffect, useSyncExternalStore } from 'react';
import { SPRACHNAMEN, istSprache, pfad, type Sprache } from '@/lib/i18n';
import type { Texte } from '@/texte/typ';
import { knopfKlasse } from './Knopf';

/** 404 ist eine einzige statische Seite: Sprache kommt aus der Adresse. */
export function Fehlt({ t }: { t: Record<Sprache, Texte['fehlt']> }) {
  const lang = useSyncExternalStore<Sprache>(() => () => {}, () => { const l = location.pathname.split('/')[1]; return istSprache(l) ? l : 'de'; }, () => 'de');
  useEffect(() => { document.documentElement.lang = SPRACHNAMEN[lang].html; }, [lang]);
  return (
    <div lang={SPRACHNAMEN[lang].html} style={{ display: 'grid', gap: '1.5rem' }}>
      <h1 style={{ fontSize: 'var(--t-h2)' }}>{t[lang].titel}</h1>
      <p className="gross">{t[lang].satz}</p>
      <p><a className={knopfKlasse({ art: 'gold' })} href={pfad(lang)}><span>{t[lang].start}</span></a></p>
    </div>
  );
}
