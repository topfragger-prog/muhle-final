import Image, { type StaticImageData } from 'next/image';
import Link from 'next/link';
import type { CSSProperties, ReactNode } from 'react';
import stadt from '@/public/bilder/stadt.jpg';
import { pfad, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import { formularAktiv } from '@/lib/versand';
import type { Texte } from '@/texte/typ';
import { Ankommen } from './Bewegung';
import { Formular } from './Formular';
import { Glas, Reflex, glasKlasse } from './Glas';
import { TerminKnopf } from './Knopf';
import { Zeichen } from './Logo';
import s from './Bausteine.module.css';

export type Punkt = { titel: string; text: string };

export function Seitenkopf({ titel, satz, bild, lage, children }: { titel: string; satz?: string; bild?: StaticImageData; lage?: string; children?: ReactNode }) {
  return (
    <section className={`${s.seitenkopf} ${bild ? '' : s.schmal}`}>
      {bild && <div className={s.bild}><Image src={bild} alt="" fill sizes="(max-aspect-ratio: 4/5) 75vh, 100vw" preload fetchPriority="high" quality={60} style={{ objectPosition: lage }} /></div>}
      <div className={`${s.kopfInhalt} huelle`}>
        <Glas stufe="mittel" linse className={s.kopfPlatte}><h1>{titel}</h1>{satz && <p>{satz}</p>}{children && <div>{children}</div>}</Glas>
      </div>
    </section>
  );
}

export function Abschnitt({ titel, satz, id, children }: { titel: string; satz?: string; id: string; children: ReactNode }) {
  return (
    <section className="abschnitt huelle" id={id} aria-labelledby={`${id}-t`}>
      <Ankommen className="kopf"><h2 id={`${id}-t`}>{titel}</h2>{satz && <p className="gross">{satz}</p>}</Ankommen>
      {children}
    </section>
  );
}

/** Überschrift bleibt links stehen, rechts eine Glasfläche mit Zeilen. */
export function Zwei({ titel, id, children }: { titel: string; id: string; children: ReactNode }) {
  return (
    <section className="abschnitt huelle" id={id} aria-labelledby={`${id}-t`}>
      <div className={s.zwei}><h2 id={`${id}-t`}>{titel}</h2><Ankommen>{children}</Ankommen></div>
    </section>
  );
}

export const Zeilen = ({ punkte, weg }: { punkte: Punkt[]; weg?: boolean }) => (
  <Glas className={`${s.zeilen} ${weg ? s.weg : ''}`}><ul>{punkte.map((p) => <li key={p.titel}><h3>{p.titel}</h3><p>{p.text}</p></li>)}</ul></Glas>
);
export const Saetze = ({ saetze }: { saetze: string[] }) => (
  <Glas className={`${s.zeilen} ${s.wen}`}><ul>{saetze.map((x) => <li key={x}>{x}</li>)}</ul></Glas>
);
export const Hinweis = ({ children }: { children: ReactNode }) => <p className={s.hinweis}>{children}</p>;

export function Schritte({ schritte }: { schritte: Punkt[] }) {
  return (
    <Ankommen><Glas className={s.schritte}><ol>
      {schritte.map((x, i) => <li key={x.titel} style={{ '--anteil': `${Math.round(((i + 1) / schritte.length) * 100)}%` } as CSSProperties}><h3>{x.titel}</h3><p className="leise">{x.text}</p></li>)}
    </ol></Glas></Ankommen>
  );
}

export function GrosseKacheln({ kacheln }: { kacheln: { titel: string; satz: string; href: string; bild: StaticImageData; mehr: string; lage?: string }[] }) {
  return (
    <div className={s.paar}>
      {kacheln.map((k, i) => (
        <Ankommen key={k.href} stufe={i}>
          <Link href={k.href} className={s.gross}>
            <span><Image src={k.bild} alt="" fill sizes="(min-width: 48rem) 600px, 100vw" style={{ objectPosition: k.lage }} /></span>
            <Glas stufe="klar" linse className={s.schild}><h3>{k.titel}</h3><p>{k.satz}</p><span className="link" style={{ justifySelf: 'start' }}>{k.mehr}</span></Glas>
          </Link>
        </Ankommen>
      ))}
    </div>
  );
}

/** Porträt: Datei public/bilder/portrait.jpg ablegen und hier einbinden (BILDER.md). */
export function Portrait({ text }: { text: string }) {
  return <Glas stufe="klar" className={s.portrait} role="img" aria-label={`${PRAXIS.name}: ${text}`}><div><Zeichen groesse={64} /><p>{text}<br /><code>portrait.jpg</code></p></div></Glas>;
}
export const Aerztin = ({ links, rechts }: { links: ReactNode; rechts: ReactNode }) => <div className={s.aerztin}><Ankommen>{links}</Ankommen><Ankommen stufe={1}>{rechts}</Ankommen></div>;
export const Kern = ({ punkte }: { punkte: string[] }) => <ul className={s.kern}>{punkte.map((x) => <li key={x}>{x}</li>)}</ul>;

export function Termin({ lang, t, mitFormular }: { lang: Sprache; t: Texte; mitFormular?: boolean }) {
  const k = t.kontakt;
  return (
    <section className={`${s.terminOrt} abschnitt`} id="termin" aria-labelledby="termin-t">
      <div className={s.terminBild}><Image src={stadt} alt="" fill sizes="(max-aspect-ratio: 4/5) 75vh, 100vw" quality={60} /></div>
      <div className="huelle"><div className={s.termin} data-paar={mitFormular ? '' : undefined}>
        <Glas stufe="dicht" className={s.terminPlatte}>
          <div className={s.buchen}>
          <h2 id="termin-t">{t.start.termin.titel}</h2>
          <p className="gross">{t.start.termin.satz}</p>
          <div><TerminKnopf text={t.allgemein.terminOnline} neuerTab={t.allgemein.neuerTab} /></div>
          <p className="leise">{t.allgemein.doctolibHinweis}</p>
          {!mitFormular && <p><Link className="link" href={pfad(lang, 'kontakt', '#formular')}>{t.formular.titel}</Link></p>}
          </div>
          <dl className={s.daten}>
            <div><dt>{t.nav.telefon}</dt><dd><a className="link" href={PRAXIS.telHref}>{PRAXIS.tel}</a></dd></div>
            <div><dt>{k.adresse}</dt><dd>{PRAXIS.strasse}, {PRAXIS.plz} {PRAXIS.ort}</dd></div>
            <div><dt>{k.sprechzeiten}</dt><dd>{k.tage}, {PRAXIS.zeiten}</dd></div>
          </dl>
        </Glas>
        {mitFormular && <div id="formular"><Formular lang={lang} t={t.formular} aktiv={formularAktiv()} /></div>}
      </div></div>
    </section>
  );
}

export const Klassen = ({ klassen }: { klassen: string[] }) => <ul className={s.klassen}>{klassen.map((x) => <li key={x} className={glasKlasse({ innen: true })}>{x}</li>)}</ul>;

export function Formulare({ liste, stand, neuerTab, oeffnen }: { liste: { titel: string; datei: string }[]; stand: string; neuerTab: string; oeffnen: string }) {
  return (
    <ul className={s.formulare}>
      {liste.map((f) => (
        <li key={f.datei}><a className={glasKlasse({ stufe: 'mittel', fest: true })} data-glas="" href={`/downloads/${f.datei}`} target="_blank" rel="noopener">
          <Reflex /><b>{f.titel}</b><span className="leise">PDF, {stand}<br /><span className="link">{oeffnen}</span> <span className="nur-vorlesen">{neuerTab}</span></span>
        </a></li>
      ))}
    </ul>
  );
}
