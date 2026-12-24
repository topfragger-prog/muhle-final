'use client';
import { AnimatePresence, m, useMotionValueEvent, useScroll } from 'framer-motion';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useCallback, useEffect, useRef, useState } from 'react';
import { SPRACHEN, SPRACHNAMEN, istSeite, istSprache, pfad, type Seite, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import type { Texte } from '@/texte/typ';
import { FEDER, useFokusfalle } from './Bewegung';
import { Reflex, glasKlasse } from './Glas';
import { FilmSchalter } from './Film';
import { TerminKnopf } from './Knopf';
import { Zeichen } from './Logo';
import s from './Kopfleiste.module.css';

type Props = { lang: Sprache; nav: Texte['nav']; termin: string; neuerTab: string; pause: string; abspielen: string };

export function Kopfleiste({ lang, nav, termin, neuerTab, pause, abspielen }: Props) {
  const [klein, setKlein] = useState(false);
  const [offen, setOffen] = useState(false);
  const kopf = useRef<HTMLElement>(null);
  const knopf = useRef<HTMLButtonElement>(null);
  const { scrollY } = useScroll();
  useMotionValueEvent(scrollY, 'change', (y) => setKlein(y > 80));

  const teile = (usePathname() ?? '/').split('/').filter(Boolean);
  const roh = istSprache(teile[0] ?? '') ? teile[1] : teile[0];
  const seite: Seite = istSeite(roh ?? '') ? (roh as Seite) : '';

  const zu = useCallback(() => { setOffen(false); knopf.current?.focus(); }, []);
  useFokusfalle(kopf, offen, zu);
  useEffect(() => {
    const rest = [...document.querySelectorAll<HTMLElement>('main,footer,[data-chat]')];
    rest.forEach((x) => { x.inert = offen; });
    return () => rest.forEach((x) => { x.inert = false; });
  }, [offen]);

  const eintraege: [Seite, string][] = [
    ['longevity', nav.longevity], ['orthopaedie', nav.orthopaedie], ['funktionelle-medizin', nav.funktionell],
    ['leistungen', nav.leistungen], ['ueber-mich', nav.ueber], ['flugmedizin', nav.flug], ['kontakt', nav.kontakt],
  ];
  const link = (z: Seite, t: string) => (
    <Link key={z} href={pfad(lang, z)} aria-current={z === seite ? 'page' : undefined} onClick={() => setOffen(false)}>{t}</Link>
  );

  return (
    <header className={s.kopf} ref={kopf}>
      <m.nav layout transition={FEDER} style={{ borderRadius: 999 }} aria-label={nav.haupt} data-klein={klein ? '' : undefined}
        className={glasKlasse({ stufe: offen ? 'dicht' : 'mittel' }, s.leiste)} data-glas="">
        <Reflex />
        <m.div layout="position">
          <Link href={pfad(lang)} className={s.logo} aria-label={`${PRAXIS.name}, ${nav.start}`} onClick={() => setOffen(false)}>
            <Zeichen groesse={26} /><span className={s.name}>{PRAXIS.name}</span>
          </Link>
        </m.div>
        <m.div layout="position" className={s.links}>{eintraege.slice(0, 3).map(([z, t]) => link(z, t))}</m.div>
        <m.div layout="position" className={s.rechts}>
          <FilmSchalter pause={pause} abspielen={abspielen} className={s.film} />
          <TerminKnopf text={termin} neuerTab={neuerTab} kompakt />
          <button ref={knopf} type="button" className={s.menueKnopf} data-nur-js="" aria-expanded={offen} aria-controls="menue" onClick={() => setOffen((o) => !o)}>
            <span className={s.menueWort}>{offen ? nav.schliessen : nav.menue}</span>
            <span className={s.striche} aria-hidden="true"><i /><i /></span>
          </button>
        </m.div>
      </m.nav>
      <AnimatePresence>
        {offen && (
          <m.div key="schleier" className={s.schleier} initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={zu} />
        )}
        {offen && (
          <m.div key="panel" id="menue" className={glasKlasse({ stufe: 'dicht' }, s.panel)} data-glas=""
            initial={{ opacity: 0, y: -14, scale: 0.97 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: -10, scale: 0.98 }}>
            <div className={s.innenraum}>
              <div className={s.gross}>{eintraege.map(([z, t]) => link(z, t))}</div>
              <div className={s.neben}>
                <div>
                  <h2 id="sprachwahl">{nav.sprache}</h2>
                  <ul className={s.sprachen} aria-labelledby="sprachwahl">
                    {SPRACHEN.map((l) => (
                      <li key={l}><Link href={pfad(l, seite)} lang={SPRACHNAMEN[l].html} hrefLang={SPRACHNAMEN[l].html}
                        aria-current={l === lang ? 'true' : undefined} onClick={() => setOffen(false)}>{SPRACHNAMEN[l].name}</Link></li>
                    ))}
                  </ul>
                </div>
                <div><h2>{nav.telefon}</h2><a className={s.tel} href={PRAXIS.telHref}>{PRAXIS.tel}</a></div>
              </div>
            </div>
          </m.div>
        )}
      </AnimatePresence>
    </header>
  );
}
