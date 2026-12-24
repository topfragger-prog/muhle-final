import Link from 'next/link';
import { SPRACHEN, SPRACHNAMEN, pfad, type Seite, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import type { Texte } from '@/texte/typ';
import { Glas } from './Glas';
import { Zeichen } from './Logo';
import s from './Fusszeile.module.css';

export function Fusszeile({ lang, seite, t }: { lang: Sprache; seite: Seite; t: Texte }) {
  const links: [Seite, string][][] = [
    [['longevity', t.nav.longevity], ['orthopaedie', t.nav.orthopaedie], ['funktionelle-medizin', t.nav.funktionell], ['leistungen', t.nav.leistungen]],
    [['ueber-mich', t.nav.ueber], ['flugmedizin', t.nav.flug], ['kontakt', t.nav.kontakt], ['impressum', t.nav.impressum], ['datenschutz', t.nav.datenschutz]],
  ];
  return (
    <footer className={`${s.fuss} huelle`} aria-label={t.nav.fuss}>
      <Glas stufe="mittel" className={s.platte}>
        <div className={s.marke}>
          <Zeichen groesse={36} />
          <strong>{PRAXIS.name}</strong>
          <address style={{ fontStyle: 'normal' }}>{PRAXIS.strasse}<br />{PRAXIS.plz} {PRAXIS.ort}</address>
          <p><a className="link" href={PRAXIS.telHref}>{PRAXIS.tel}</a></p>
        </div>
        {links.map((gruppe, i) => (
          <ul key={i} className={s.liste}>
            {gruppe.map(([z, n]) => <li key={z}><Link href={pfad(lang, z)} aria-current={z === seite ? 'page' : undefined}>{n}</Link></li>)}
          </ul>
        ))}
        <div className={s.unten}>
          <ul className={`${s.liste} ${s.sprachen}`} aria-label={t.nav.sprache}>
            {SPRACHEN.map((l) => <li key={l}><Link href={pfad(l, seite)} lang={SPRACHNAMEN[l].html} hrefLang={SPRACHNAMEN[l].html} aria-current={l === lang ? 'true' : undefined}>{SPRACHNAMEN[l].name}</Link></li>)}
          </ul>
          <p>{t.allgemein.notfall}</p>
          {lang !== 'de' && <p>{t.allgemein.entwurf}</p>}
        </div>
      </Glas>
    </footer>
  );
}
