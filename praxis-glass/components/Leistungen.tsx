'use client';
import { LayoutGroup, m } from 'framer-motion';
import Link from 'next/link';
import { useId, useState } from 'react';
import { Reflex, glasKlasse } from './Glas';
import s from './Leistungen.module.css';

export type Kachel = { id: string; titel: string; text: string };
export type KachelGruppe = { id: string; titel: string; href: string; kacheln: Kachel[] };

/** Raster nach Schwerpunkten. Je Gruppe eine Glasplatte mit Weichzeichner, die Kacheln darauf sparen ihn. */
export function Leistungen({ gruppen, linkText, voll, ohneKopf, ebene = 3 }: { gruppen: KachelGruppe[]; linkText: string; voll?: boolean; ohneKopf?: boolean; ebene?: 2 | 3 }) {
  const Gruppe = ebene === 2 ? m.h2 : m.h3;
  const Kopf = ohneKopf || ebene === 2 ? 'h3' : 'h4';
  const [offen, setOffen] = useState<string | null>(null);
  const kennung = useId();
  return (
    <LayoutGroup id={kennung}>
      <div className={`${s.bento} ${voll ? s.voll : ''}`}>
        {gruppen.map((g) => (
          <m.div key={g.id} id={g.id} layout style={{ borderRadius: 40 }} className={glasKlasse({ stufe: 'klar' }, s.gruppe)} data-glas="">
            <Reflex />
            {!ohneKopf && <Gruppe layout="position"><Link href={g.href}>{g.titel}</Link></Gruppe>}
            <div className={s.kacheln}>
              {g.kacheln.map((k) => {
                const auf = offen === k.id; const ziel = `${kennung}-${k.id}`;
                return (
                  <m.div key={k.id} layout style={{ borderRadius: 20 }} className={glasKlasse({ innen: true }, s.kachel)} data-glas="">
                    <Reflex />
                    <m.div layout="position">
                      <Kopf style={{ margin: 0, letterSpacing: 'inherit' }}>
                        <button type="button" className={s.knopf} aria-expanded={auf} aria-controls={ziel} onClick={() => setOffen(auf ? null : k.id)}>
                          {k.titel}<span className={s.plus} aria-hidden="true" />
                        </button>
                      </Kopf>
                      <m.div id={ziel} hidden={!auf} data-ohne-js="" className={s.mehr} initial={false} animate={{ opacity: auf ? 1 : 0 }} transition={{ duration: 0.35, delay: auf ? 0.12 : 0 }}>
                        <p>{k.text}</p>
                        {!ohneKopf && <Link className="link" href={g.href}>{linkText}<span className="nur-vorlesen">: {g.titel}</span></Link>}
                      </m.div>
                    </m.div>
                  </m.div>
                );
              })}
            </div>
          </m.div>
        ))}
      </div>
    </LayoutGroup>
  );
}
