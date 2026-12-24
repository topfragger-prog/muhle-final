import type { Metadata } from 'next';
import Image from 'next/image';
import './globals.css';
import { Fehlt } from '@/components/Fehlt';
import { Glas } from '@/components/Glas';
import { Licht } from '@/components/Licht';
import { Zeichen } from '@/components/Logo';
import { SPRACHEN, type Sprache } from '@/lib/i18n';
import { PRAXIS } from '@/lib/praxis';
import licht from '@/public/bilder/licht.jpg';
import { TEXTE } from '@/texte';
import type { Texte } from '@/texte/typ';

export const metadata: Metadata = { title: `404 | ${PRAXIS.name}`, robots: { index: false } };

export default function NichtGefunden() {
  const t = Object.fromEntries(SPRACHEN.map((l) => [l, TEXTE[l].fehlt])) as Record<Sprache, Texte['fehlt']>;
  return (
    <html lang="de"><body>
      <div className="grund" aria-hidden="true"><Image src={licht} alt="" fill sizes="100vw" quality={60} preload /></div>
      <main id="inhalt" className="huelle" style={{ minHeight: '100svh', display: 'grid', placeItems: 'center start' }}>
        <Glas stufe="mittel" linse style={{ padding: 'clamp(1.75rem,5vw,4rem)', borderRadius: 'var(--r-gross)', maxWidth: '44rem' }}>
          <div style={{ display: 'grid', gap: '2rem' }}>
            <a href="/" aria-label={PRAXIS.name} style={{ justifySelf: 'start' }}><Zeichen groesse={40} /></a>
            <Fehlt t={t} />
            <p><a className="link" href={PRAXIS.telHref}>{PRAXIS.tel}</a></p>
          </div>
        </Glas>
      </main>
      <Licht />
    </body></html>
  );
}
