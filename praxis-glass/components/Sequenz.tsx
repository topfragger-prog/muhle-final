'use client';
import { m, type MotionStyle, type MotionValue, useScroll, useTransform } from 'framer-motion';
import Image, { type StaticImageData } from 'next/image';
import { useRef } from 'react';
import { Glas } from './Glas';
import s from './Sequenz.module.css';

type Kapitel = { titel: string; satz: string; bild: StaticImageData };

/** Die Werte gehen als CSS-Variablen hinaus. Nur die bewegte Fassung im Stylesheet nutzt sie, die ruhige Fassung bleibt immer sichtbar. */
const werte = (w: Record<`--${string}`, MotionValue<number>>) => w as MotionStyle;

/** Anteil des Scrollwegs, in dem Kapitel i zu sehen ist. Überblendung um die Grenze herum. */
function spanne(i: number, n: number, halb: number): [number[], number[]] {
  const a = i / n, b = (i + 1) / n;
  if (i === 0) return [[0, b - halb, b + halb], [1, 1, 0]];
  if (i === n - 1) return [[a - halb, a + halb, 1], [0, 1, 1]];
  return [[a - halb, a + halb, b - halb, b + halb], [0, 1, 1, 0]];
}

function Bild({ k, i, n, p }: { k: Kapitel; i: number; n: number; p: MotionValue<number> }) {
  // Das neue Bild legt sich über das vorige, so bleibt die Helligkeit konstant.
  const opacity = useTransform(p, i ? [i / n - 0.055, i / n + 0.055] : [0, 1], i ? [0, 1] : [1, 1]);
  const scale = useTransform(p, [(i - 0.3) / n, (i + 1.3) / n], [1.09, 1]);
  return (
    <m.div className={s.bild} style={werte({ '--o': opacity })}>
      <m.div className={s.zoom} style={werte({ '--z': scale })}><Image src={k.bild} alt="" fill sizes="(max-aspect-ratio: 4/5) 75vh, 100vw" /></m.div>
    </m.div>
  );
}

/** Halbe Dauer des Textwechsels als Anteil des Scrollwegs. */
const SCHWENK = 0.018;

function Text({ k, i, n, p }: { k: Kapitel; i: number; n: number; p: MotionValue<number> }) {
  const [wo, was] = spanne(i, n, SCHWENK);
  // Erst geht der alte Text, dann kommt der neue.
  const punkte = i === 0 ? [0, wo[1], wo[2] - SCHWENK] : i === n - 1 ? [wo[0] + SCHWENK, wo[1], 1] : [wo[0] + SCHWENK, wo[1], wo[2], wo[3] - SCHWENK];
  const opacity = useTransform(p, punkte, was);
  const y = useTransform(p, punkte, was.map((w, j): number => (w ? 0 : j === 0 ? 18 : -18)));
  return <m.div className={s.text} style={werte({ '--o': opacity, '--y': y })}><h3>{k.titel}</h3><p>{k.satz}</p></m.div>;
}

export function Sequenz({ titel, kapitel }: { titel: string; kapitel: Kapitel[] }) {
  const ref = useRef<HTMLElement>(null);
  const { scrollYProgress: p } = useScroll({ target: ref, offset: ['start start', 'end end'] });
  const n = kapitel.length;
  return (
    <section className={s.sequenz} ref={ref} aria-labelledby="sequenz">
      <div className={s.feld}>
        <h2 id="sequenz" className="nur-vorlesen">{titel}</h2>
        {kapitel.map((k, i) => <div key={i} className={s.kapitel}><Bild k={k} i={i} n={n} p={p} /></div>)}
        <Glas stufe="mittel" linse className={s.tafel}>
          <div className={s.stapel}>{kapitel.map((k, i) => <Text key={i} k={k} i={i} n={n} p={p} />)}</div>
          <div className={s.linie} aria-hidden="true"><m.i style={{ scaleX: p }} /></div>
        </Glas>
      </div>
    </section>
  );
}
