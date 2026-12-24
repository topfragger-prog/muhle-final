import type { ReactNode } from 'react';
import Link from 'next/link';
import type { StaticImageData } from 'next/image';
import flugBild from '@/public/bilder/flug.jpg';
import funktionellBild from '@/public/bilder/funktionell.jpg';
import longevityBild from '@/public/bilder/longevity.jpg';
import orthopaedieBild from '@/public/bilder/orthopaedie.jpg';
import stadtBild from '@/public/bilder/stadt.jpg';
import zusammenBild from '@/public/bilder/zusammen.jpg';
import { GRUPPEN, GRUPPEN_SEITE, LEISTUNGEN, type Gruppe } from '@/lib/leistungen';
import { pfad, type Seite, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import { DATENSCHUTZ, IMPRESSUM, type Block } from '@/texte/recht';
import type { Texte } from '@/texte/typ';
import { Abschnitt, Aerztin, Formulare, GrosseKacheln, Hinweis, Kern, Klassen, Portrait, Saetze, Schritte, Seitenkopf, Termin, Zeilen, Zwei } from './Bausteine';
import { Faq } from './Faq';
import { Glas } from './Glas';
import { Hero } from './Hero';
import { KnopfLink, TerminKnopf } from './Knopf';
import { Leistungen, type KachelGruppe } from './Leistungen';
import { Sequenz } from './Sequenz';
import s from './Bausteine.module.css';

type P = { lang: Sprache; t: Texte };
const FORMULARE = ['antrag-tauglichkeitszeugnis.pdf', 'mental-health-fragebogen-flugmedizin.pdf', 'anleitung-augenaerztlicher-untersuchungsbericht.pdf'];
const BILD: Record<Gruppe, StaticImageData> = { longevity: longevityBild, orthopaedie: orthopaedieBild, funktionell: funktionellBild };

function gruppen({ lang, t }: P, auswahl: readonly Gruppe[] = GRUPPEN, nurStart = false): KachelGruppe[] {
  return auswahl.map((g) => ({
    id: `leistungen-${g}`, titel: t.nav[g], href: pfad(lang, GRUPPEN_SEITE[g]),
    kacheln: LEISTUNGEN.filter((l) => l.gruppe === g && (!nurStart || l.start)).map((l) => ({ id: l.id, ...t.leistungen.liste[l.id] })),
  }));
}
const Buchen = ({ t }: { t: Texte }) => <TerminKnopf text={t.allgemein.terminOnline} neuerTab={t.allgemein.neuerTab} />;

function Start({ lang, t }: P) {
  const x = t.start, k = x.kacheln, bilder = [longevityBild, orthopaedieBild, zusammenBild, funktionellBild];
  return (
    <>
      <Hero titel={x.hero.titel} satz={x.hero.satz} pause={t.allgemein.pause} abspielen={t.allgemein.abspielen}>
        <TerminKnopf text={t.allgemein.termin} neuerTab={t.allgemein.neuerTab} />
        <KnopfLink href="#schwerpunkte" innen>{t.allgemein.mehr}</KnopfLink>
      </Hero>
      <Abschnitt id="schwerpunkte" titel={k.titel}>
        <GrosseKacheln kacheln={[
          { ...k.longevity, href: pfad(lang, 'longevity'), bild: longevityBild, mehr: t.allgemein.mehr, lage: '50% 50%' },
          { ...k.orthopaedie, href: pfad(lang, 'orthopaedie'), bild: orthopaedieBild, mehr: t.allgemein.mehr, lage: '50% 50%' },
        ]} />
      </Abschnitt>
      <Sequenz titel={x.sequenz.titel} kapitel={x.sequenz.kapitel.map((c, i) => ({ ...c, bild: bilder[i] }))} />
      <Abschnitt id="leistungen" titel={x.leistungen.titel} satz={x.leistungen.satz}>
        <Leistungen gruppen={gruppen({ lang, t }, GRUPPEN, true)} linkText={t.allgemein.zurSeite} />
        <p style={{ marginTop: 'var(--s4)' }}><KnopfLink href={pfad(lang, 'leistungen')}>{t.allgemein.alle}</KnopfLink></p>
      </Abschnitt>
      <section className="abschnitt huelle" aria-labelledby="aerztin">
        <Aerztin links={<Portrait text={t.allgemein.portraitPlatzhalter} />} rechts={
          <><h2 id="aerztin">{x.aerztin.titel}</h2><p className="gross" style={{ marginTop: 'var(--s3)' }}>{x.aerztin.satz}</p><Kern punkte={t.ueber.kern} />
            <KnopfLink href={pfad(lang, 'ueber-mich')}>{t.nav.ueber}</KnopfLink></>} />
      </section>
      <Abschnitt id="ablauf" titel={x.ablauf.titel}><Schritte schritte={x.ablauf.schritte} /></Abschnitt>
      <Termin lang={lang} t={t} mitFormular />
    </>
  );
}

function Schwerpunkt({ lang, t, g }: P & { g: Gruppe }) {
  const x = t.schwerpunkt[g], a = t.allgemein;
  return (
    <>
      <Seitenkopf titel={x.titel} satz={x.satz} bild={BILD[g]}><Buchen t={t} /></Seitenkopf>
      <Zwei id="fuer-wen" titel={a.fuerWen}><Saetze saetze={x.fuerWen} /></Zwei>
      <Zwei id="ansatz" titel={a.ansatz}><Zeilen punkte={x.ansatz} /></Zwei>
      <Abschnitt id="ablauf" titel={a.ablauf}><Schritte schritte={x.ablauf} /></Abschnitt>
      <Abschnitt id="leistungen" titel={a.leistungen}><Leistungen voll gruppen={gruppen({ lang, t }, [g])} linkText={a.zurSeite} ohneKopf /></Abschnitt>
      <Zwei id="faq" titel={a.faq}><Faq fragen={x.faq} gruppe={g} /><Hinweis>{x.hinweis}</Hinweis></Zwei>
      <Termin lang={lang} t={t} />
    </>
  );
}

function LeistungenSeite({ lang, t }: P) {
  const l = t.leistungen;
  return (
    <>
      <Seitenkopf titel={l.titel} satz={l.satz} bild={zusammenBild} />
      <section className="abschnitt huelle" aria-label={l.titel}><Leistungen voll ebene={2} gruppen={gruppen({ lang, t })} linkText={t.allgemein.zurSeite} /></section>
      <Zwei id="flug" titel={l.flugTitel}>
        <Glas className={s.zeilen}><ul><li><h3>{t.flug.titel}</h3><p>{t.flug.satz}</p><p><Link className="link" href={pfad(lang, 'flugmedizin')}>{t.allgemein.mehr}<span className="nur-vorlesen">: {t.flug.titel}</span></Link></p></li></ul></Glas>
      </Zwei>
      <Termin lang={lang} t={t} />
    </>
  );
}

function Ueber({ lang, t }: P) {
  const u = t.ueber;
  return (
    <>
      <Seitenkopf titel={u.titel} satz={u.satz} />
      <section className="abschnitt huelle" aria-labelledby="haltung">
        <Aerztin links={<Portrait text={t.allgemein.portraitPlatzhalter} />} rechts={<><h2 id="haltung">{u.haltungTitel}</h2><p className="gross" style={{ marginTop: 'var(--s3)' }}>{u.haltung}</p></>} />
      </section>
      <Zwei id="qualifikationen" titel={u.qualiTitel}><Zeilen punkte={u.quali} /></Zwei>
      <Zwei id="werdegang" titel={u.wegTitel}><Zeilen weg punkte={u.weg} /></Zwei>
      <Termin lang={lang} t={t} />
    </>
  );
}

function Flug({ lang, t }: P) {
  const f = t.flug;
  return (
    <>
      <Seitenkopf titel={f.titel} satz={f.satz} bild={flugBild} lage="70% 50%"><Buchen t={t} /></Seitenkopf>
      <Zwei id="klassen" titel={f.klassenTitel}><Klassen klassen={f.klassen} /><Hinweis>{f.anerkennung}</Hinweis></Zwei>
      <Zwei id="anlass" titel={f.anlassTitel}><Zeilen weg punkte={f.anlass} /></Zwei>
      <Abschnitt id="ablauf" titel={t.allgemein.ablauf}><Schritte schritte={f.ablauf} /></Abschnitt>
      <Zwei id="mitbringen" titel={f.mitTitel}><Saetze saetze={f.mit} /></Zwei>
      <Abschnitt id="formulare" titel={f.formulareTitel}><Formulare liste={f.formulare.map((titel, i) => ({ titel, datei: FORMULARE[i] }))} stand={f.stand} neuerTab={t.allgemein.neuerTab} oeffnen={t.allgemein.oeffnen} /></Abschnitt>
      <Termin lang={lang} t={t} />
    </>
  );
}

function Kontakt({ lang, t }: P) {
  const k = t.kontakt;
  const zeilen: { titel: string; inhalt: ReactNode }[] = [
    ...PRAXIS.parken.map((p) => ({ titel: k.parken, inhalt: <>{p.name}, {p.adresse}</> })),
    { titel: k.bus, inhalt: k.busText }, { titel: k.zugang, inhalt: k.zugangText },
    { titel: k.adresse, inhalt: <>{PRAXIS.strasse}, {PRAXIS.plz} {PRAXIS.ort}<br /><a className="link" href={PRAXIS.karte} target="_blank" rel="noopener noreferrer">{k.karte} <span className="nur-vorlesen">{t.allgemein.neuerTab}</span></a></> },
    { titel: k.email, inhalt: <a className="link" href={`mailto:${PRAXIS.mail}`}>{PRAXIS.mail}</a> }, { titel: k.fax, inhalt: PRAXIS.fax },
  ];
  return (
    <>
      <Seitenkopf titel={k.titel} satz={k.satz} />
      <Termin lang={lang} t={t} mitFormular />
      <Zwei id="anfahrt" titel={k.anfahrt}>
        <Glas className={`${s.zeilen} ${s.weg}`}><ul>{zeilen.map((z, i) => <li key={i}><h3>{z.titel}</h3><p>{z.inhalt}</p></li>)}</ul></Glas>
        <Hinweis>{k.vereinbarung}. {k.patienten} {t.allgemein.notfall}</Hinweis>
      </Zwei>
    </>
  );
}

function Recht({ lang, t, titel, bloecke }: P & { titel: string; bloecke: Block[] }) {
  return (
    <>
      <Seitenkopf titel={titel} />
      <section className="abschnitt huelle">
        <Glas stufe="dicht" className={s.recht}>
          <p className={s.pruefen}>{t.recht.hinweis}{lang !== 'de' && <><br />{t.recht.nurDeutsch}</>}</p>
          <div lang="de" style={{ display: 'contents' }}>
            {bloecke.map((b, i) => (
              <div key={i} id={b.id} style={{ display: 'grid', gap: '.75rem' }}>
                {b.h && <h2>{b.h}</h2>}{b.h3 && <h3>{b.h3}</h3>}
                {b.p?.map((x) => <p key={x}>{x}</p>)}{b.ul && <ul>{b.ul.map((x) => <li key={x}>{x}</li>)}</ul>}
              </div>
            ))}
          </div>
        </Glas>
      </section>
    </>
  );
}

export function SeiteInhalt({ lang, t, seite }: P & { seite: Seite }) {
  switch (seite) {
    case '': return <Start lang={lang} t={t} />;
    case 'longevity': return <Schwerpunkt lang={lang} t={t} g="longevity" />;
    case 'orthopaedie': return <Schwerpunkt lang={lang} t={t} g="orthopaedie" />;
    case 'funktionelle-medizin': return <Schwerpunkt lang={lang} t={t} g="funktionell" />;
    case 'leistungen': return <LeistungenSeite lang={lang} t={t} />;
    case 'ueber-mich': return <Ueber lang={lang} t={t} />;
    case 'flugmedizin': return <Flug lang={lang} t={t} />;
    case 'kontakt': return <Kontakt lang={lang} t={t} />;
    case 'impressum': return <Recht lang={lang} t={t} titel={t.nav.impressum} bloecke={IMPRESSUM} />;
    case 'datenschutz': return <Recht lang={lang} t={t} titel={t.nav.datenschutz} bloecke={DATENSCHUTZ} />;
  }
}
