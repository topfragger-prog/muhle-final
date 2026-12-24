import type { ReactNode } from 'react';
import Link from 'next/link';
import type { FilmName } from '@/lib/film';
import { GRUPPEN, GRUPPEN_SEITE, LEISTUNGEN, type Gruppe } from '@/lib/leistungen';
import { pfad, type Seite, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import { DATENSCHUTZ, IMPRESSUM, type Block } from '@/texte/recht';
import type { Texte } from '@/texte/typ';
import { Abschnitt, Aerztin, Formulare, Hinweis, Kern, Klassen, Portrait, Saetze, Schritte, Seitenkopf, Termin, Zeilen, Zwei } from './Bausteine';
import { Faq } from './Faq';
import { Glas, Reflex } from './Glas';
import { TerminKnopf, knopfKlasse } from './Knopf';
import { Leistungen, type KachelGruppe } from './Leistungen';
import { Auftakt, Kacheln, Schluss, Sequenz } from './Start';
import s from './Bausteine.module.css';

type P = { lang: Sprache; t: Texte };
const FORMULARE = ['antrag-tauglichkeitszeugnis.pdf', 'mental-health-fragebogen-flugmedizin.pdf', 'anleitung-augenaerztlicher-untersuchungsbericht.pdf'];

function gruppen({ lang, t }: P, auswahl: readonly Gruppe[] = GRUPPEN): KachelGruppe[] {
  return auswahl.map((g) => ({
    id: `leistungen-${g}`, titel: t.nav[g], href: pfad(lang, GRUPPEN_SEITE[g]),
    kacheln: LEISTUNGEN.filter((l) => l.gruppe === g).map((l) => ({ id: l.id, ...t.leistungen.liste[l.id] })),
  }));
}
const Buchen = ({ t }: { t: Texte }) => <TerminKnopf text={t.allgemein.terminOnline} neuerTab={t.allgemein.neuerTab} />;

/** Nur Blickfang. Alles zum Lesen steht auf den Unterseiten. */
function Start({ lang, t }: P) {
  const x = t.start, a = t.allgemein;
  return (
    <>
      <Auftakt titel={x.hero} satz={a.privatpraxis} name={PRAXIS.name} fach={t.ueber.satz.replace(/[.。]$/, '')}>
        <TerminKnopf text={a.termin} neuerTab={a.neuerTab} innen={false} />
      </Auftakt>
      <Sequenz titel={x.sequenz.titel} mehr={a.mehr} kapitel={x.sequenz.kapitel.map((k, i) => ({ ...k, film: GRUPPEN[i] as FilmName, href: pfad(lang, GRUPPEN_SEITE[GRUPPEN[i]]) }))} />
      <Kacheln titel={a.leistungen} kacheln={LEISTUNGEN.filter((l) => l.start).map((l) => ({ titel: t.leistungen.liste[l.id].titel, href: pfad(lang, 'leistungen', `#leistungen-${l.gruppe}`) }))} />
      <Schluss titel={x.buchen}>
        <TerminKnopf text="Doctolib" neuerTab={a.neuerTab} innen={false} />
        <a className={knopfKlasse({})} data-glas="" href={PRAXIS.telHref}><Reflex /><span>{PRAXIS.tel}</span></a>
      </Schluss>
    </>
  );
}

function Schwerpunkt({ lang, t, g }: P & { g: Gruppe }) {
  const x = t.schwerpunkt[g], a = t.allgemein;
  return (
    <>
      <Seitenkopf titel={x.titel} satz={x.satz} film={g}><Buchen t={t} /></Seitenkopf>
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
      <Seitenkopf titel={l.titel} satz={l.satz} film="wasser" />
      <section className="abschnitt huelle" aria-label={l.titel}><Leistungen voll ebene={2} gruppen={gruppen({ lang, t })} linkText={t.allgemein.zurSeite} /></section>
      <Abschnitt id="ablauf" titel={t.start.ablauf.titel}><Schritte schritte={t.start.ablauf.schritte} /></Abschnitt>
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
        <Aerztin links={<Portrait text={t.allgemein.portraitPlatzhalter} />} rechts={<><h2 id="haltung">{u.haltungTitel}</h2><p className="gross" style={{ marginTop: 'var(--s3)' }}>{u.haltung}</p><Kern punkte={u.kern} /><p className="leise">{t.start.aerztin.satz}</p></>} />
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
      <Seitenkopf titel={f.titel} satz={f.satz} film="flug"><Buchen t={t} /></Seitenkopf>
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
