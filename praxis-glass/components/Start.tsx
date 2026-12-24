'use client';
import { m, type MotionStyle, type MotionValue, useMotionValueEvent, useScroll, useTransform } from 'framer-motion';
import Link from 'next/link';
import { type CSSProperties, type ReactNode, useRef, useState } from 'react';
import type { FilmName } from '@/lib/film';
import { Film } from './Film';
import { Reflex, glasKlasse } from './Glas';
import s from './Start.module.css';

/** Werte gehen als CSS-Variablen hinaus. Nur die bewegte Fassung im Stylesheet nutzt sie, die ruhige bleibt immer sichtbar. */
const werte = (w: Record<`--${string}`, MotionValue<number>>) => w as MotionStyle;
/** Bringt per Tastatur angesteuerte, gerade ausgeblendete Links ins Bild. */
const hin = (abschnitt: HTMLElement | null, anteil: number) => {
  if (abschnitt) scrollTo({ top: abschnitt.getBoundingClientRect().top + scrollY + (abschnitt.offsetHeight - innerHeight) * anteil, behavior: 'instant' });
};
/** Länge des längsten Worts, danach richtet sich die Schriftgröße. */
const laenge = (text: string) => ({ '--n': Math.max(5, ...text.split(/\s+/).map((w) => w.length)) }) as CSSProperties;
const Zeilen = ({ text }: { text: string }) => <>{text.split(/(?<=[.。，])\s*/).filter(Boolean).map((z) => <span key={z}>{z} </span>)}</>;

/** a und b: Vollbild-Film, der beim Scrollen in seine Glasfläche schrumpft. */
export function Auftakt({ titel, satz, name, fach, children }: { titel: string; satz: string; name: string; fach: string; children: ReactNode }) {
  const ref = useRef<HTMLElement>(null);
  const { scrollYProgress: p } = useScroll({ target: ref, offset: ['start start', 'end end'] });
  const q = useTransform(p, [0.04, 0.72], [0, 1], { ease: (t) => t * t * (3 - 2 * t) });
  const o = useTransform(p, [0.05, 0.34], [1, 0]);
  const y = useTransform(p, [0.05, 0.34], [0, -60]);
  const c = useTransform(p, [0.56, 0.72], [0, 1]);
  const [weg, setWeg] = useState(false);
  useMotionValueEvent(p, 'change', (v) => setWeg(v > 0.3));
  return (
    <m.section ref={ref} className={s.auftakt} style={werte({ '--q': q, '--o': o, '--y': y, '--c': c })} aria-labelledby="start">
      <div className={s.buehne}>
        <div className={s.leinwand}><Film name="hero" zuerst /></div>
        <div className={`${s.titel} ${s.rand}`} data-weg={weg ? '' : undefined} onFocus={() => weg && hin(ref.current, 0)}>
          <h1 id="start" className={s.riesig}><Zeilen text={titel} /></h1>
          <i className={s.gold} aria-hidden="true" />
          <p className={s.satz}>{satz}</p>
          <div>{children}</div>
        </div>
        <div className={glasKlasse({ stufe: 'klar' }, s.rahmen)} data-glas=""><Reflex /><div className={s.schild}><h2>{name}</h2><p>{fach}</p></div></div>
      </div>
    </m.section>
  );
}

type Kapitel = { titel: string; satz: string; href: string; film: FilmName };
/** Halbe Dauer der Überblendung als Anteil des Scrollwegs: Film und Text. */
const BLENDE = 0.075, SCHWENK = 0.03;

function KapitelFilm({ k, i, n, p }: { k: Kapitel; i: number; n: number; p: MotionValue<number> }) {
  const nah = (v: number) => v > i / n - BLENDE - 0.03 && v < (i + 1) / n + BLENDE + 0.03;
  const [spielt, setSpielt] = useState(i === 0);
  useMotionValueEvent(p, 'change', (v) => setSpielt(nah(v)));
  // Der neue Film legt sich über den vorigen: Die Helligkeit bleibt gleich, rückwärts wie vorwärts.
  const o = useTransform(p, i ? [i / n - BLENDE, i / n + BLENDE] : [0, 1], i ? [0, 1] : [1, 1]);
  const z = useTransform(p, [(i - 0.3) / n, (i + 1.3) / n], [1.14, 1]);
  return <m.div className={s.kapitelFilm} style={werte({ '--o': o })}><m.div className={s.zoom} style={werte({ '--z': z })}><Film name={k.film} spielt={spielt} /></m.div></m.div>;
}

function KapitelText({ k, i, n, p, mehr, zeige }: { k: Kapitel; i: number; n: number; p: MotionValue<number>; mehr: string; zeige: () => void }) {
  const a = i / n, b = (i + 1) / n, erstes = i === 0, letztes = i === n - 1;
  const wo = [erstes ? -1 : a, erstes ? -0.5 : a + SCHWENK, letztes ? 1.5 : b - SCHWENK, letztes ? 2 : b];
  const o = useTransform(p, wo, [0, 1, 1, 0]);
  const y = useTransform(p, wo, [50, 0, 0, -50]);
  const [da, setDa] = useState(erstes);
  useMotionValueEvent(o, 'change', (v) => setDa(v > 0.5));
  return (
    <m.div className={s.kapitelText} style={werte({ '--o': o, '--y': y })} data-weg={da ? undefined : ''} onFocus={() => !da && zeige()}>
      <h2 className={s.riesig} style={laenge(k.titel)}>{k.titel}</h2>
      <p className={s.satz}>{k.satz}</p>
      <Link href={k.href} className={glasKlasse({ stufe: 'mittel', fest: true }, s.mehr)} data-glas=""><Reflex /><span>{mehr}<span className="nur-vorlesen">: {k.titel}</span></span></Link>
    </m.div>
  );
}

/** c: fixierte Sequenz. */
export function Sequenz({ titel, kapitel, mehr }: { titel: string; kapitel: Kapitel[]; mehr: string }) {
  const ref = useRef<HTMLElement>(null);
  const { scrollYProgress: p } = useScroll({ target: ref, offset: ['start start', 'end end'] });
  const n = kapitel.length;
  return (
    <section ref={ref} className={s.sequenz} id="schwerpunkte" aria-label={titel}>
      <div className={s.buehne}>
        {kapitel.map((k, i) => (
          <div key={k.film} className={s.kapitel}>
            <KapitelFilm k={k} i={i} n={n} p={p} />
            <KapitelText k={k} i={i} n={n} p={p} mehr={mehr} zeige={() => hin(ref.current, (i + 0.5) / n)} />
          </div>
        ))}
        <div className={s.weg} aria-hidden="true"><m.i style={{ scaleX: p }} /></div>
      </div>
    </section>
  );
}

/** d: große Glaskacheln, nur Titel, über stehendem Wasserfilm. Die Spalten laufen leicht versetzt. */
export function Kacheln({ titel, kacheln }: { titel: string; kacheln: { titel: string; href: string }[] }) {
  const ref = useRef<HTMLElement>(null);
  const { scrollYProgress: p } = useScroll({ target: ref, offset: ['start end', 'end start'] });
  const v = useTransform(p, [0, 0.45, 1], [1, 0, -0.35]);
  return (
    <m.section ref={ref} className={s.kachelOrt} id="leistungen" style={werte({ '--v': v })} aria-labelledby="leistungen-t">
      <div className={s.hinten}><div><Film name="wasser" /></div></div>
      <div className={s.rand}>
        <h2 id="leistungen-t" className={s.riesig} style={laenge(titel)}>{titel}</h2>
        <ul className={s.kacheln}>
          {kacheln.map((k) => <li key={k.titel}><Link href={k.href} className={glasKlasse({ stufe: 'klar', fest: true }, s.kachel)} data-glas="" data-linse=""><Reflex /><span>{k.titel}</span></Link></li>)}
        </ul>
      </div>
    </m.section>
  );
}

/** e: Schluss. */
export function Schluss({ titel, children }: { titel: string; children: ReactNode }) {
  const ref = useRef<HTMLElement>(null);
  const { scrollYProgress: p } = useScroll({ target: ref, offset: ['start end', 'end end'] });
  const z = useTransform(p, [0, 1], [1.2, 1]);
  const y = useTransform(p, [0.2, 1], [90, 0]);
  return (
    <m.section ref={ref} className={s.schluss} id="termin" style={werte({ '--z': z, '--y': y })} aria-labelledby="termin-t">
      <div className={s.schlussFilm}><Film name="gold" /></div>
      <div className={`${s.rand} ${s.schlussText}`}>
        <h2 id="termin-t" className={s.riesig} style={laenge(titel)}>{titel}</h2>
        <i className={s.gold} aria-hidden="true" />
        <div className={s.knoepfe}>{children}</div>
      </div>
    </m.section>
  );
}
