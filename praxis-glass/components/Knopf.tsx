import Link from 'next/link';
import type { ComponentPropsWithoutRef, ReactNode } from 'react';
import { PRAXIS } from '@/lib/praxis';
import { glasKlasse, Reflex } from './Glas';
import s from './Knopf.module.css';

type Art = 'gold' | 'glas';
type Basis = { art?: Art; kompakt?: boolean; rund?: boolean; innen?: boolean; children: ReactNode };

export const knopfKlasse = ({ art = 'glas', kompakt, rund, innen }: Omit<Basis, 'children'>, mehr = '') =>
  glasKlasse({ stufe: 'mittel', fest: true, innen },
    `${s.knopf} ${art === 'gold' ? s.gold : ''} ${kompakt ? s.kompakt : ''} ${rund ? s.rund : ''} ${mehr}`);

export function Knopf({ art, kompakt, rund, innen, children, ...rest }: Basis & ComponentPropsWithoutRef<'button'>) {
  return <button type="button" {...rest} className={knopfKlasse({ art, kompakt, rund, innen }, rest.className)} data-glas=""><Reflex />{children}</button>;
}

export function KnopfLink({ art, kompakt, innen, href, children }: Basis & { href: string }) {
  return <Link href={href} className={knopfKlasse({ art, kompakt, innen })} data-glas=""><Reflex /><span>{children}</span></Link>;
}

const Pfeil = () => (
  <svg className={s.pfeil} viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M2 10 10 2M4 2h6v6" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" /></svg>
);

/** Einziger Weg zu Doctolib: neuer Tab, nichts wird vorab geladen. */
export function TerminKnopf({ text, neuerTab, kompakt, innen = true }: { text: string; neuerTab: string; kompakt?: boolean; /** Liegt auf einer Glasfläche */ innen?: boolean }) {
  return (
    <a href={PRAXIS.doctolib} target="_blank" rel="noopener noreferrer" className={knopfKlasse({ art: 'gold', kompakt, innen })} data-glas="">
      <Reflex /><span>{text}</span><span className="nur-vorlesen">Doctolib {neuerTab}</span>{!kompakt && <Pfeil />}
    </a>
  );
}
