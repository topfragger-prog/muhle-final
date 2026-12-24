import type { Viewport } from 'next';
import Image from 'next/image';
import { notFound } from 'next/navigation';
import type { ReactNode } from 'react';
import '../globals.css';
import { BewegungRahmen } from '@/components/Bewegung';
import { Chat } from '@/components/Chat';
import { Kopfleiste } from '@/components/Kopfleiste';
import { Licht } from '@/components/Licht';
import { SPRACHEN, SPRACHNAMEN, istSprache } from '@/lib/i18n';
import grund from '@/public/bilder/grund.jpg';
import { TEXTE } from '@/texte';

export const dynamicParams = false;
export const generateStaticParams = () => SPRACHEN.map((lang) => ({ lang }));
export const viewport: Viewport = { themeColor: '#07090c', width: 'device-width', initialScale: 1, viewportFit: 'cover' };

export default async function Rahmen({ children, params }: { children: ReactNode; params: Promise<{ lang: string }> }) {
  const { lang } = await params;
  if (!istSprache(lang)) notFound();
  const t = TEXTE[lang];
  return (
    <html lang={SPRACHNAMEN[lang].html} data-scroll-behavior="smooth">
      <body>
        <noscript><style>{'[data-nur-js]{display:none!important}[data-ohne-js]{display:grid!important;opacity:1!important}'}</style></noscript>
        <a className="sprung" href="#inhalt">{t.nav.inhalt}</a>
        {/* Feststehendes, dunkles Wasser: Jedes Glas hat ein Bild hinter sich */}
        <div className="grund" aria-hidden="true"><Image src={grund} alt="" fill sizes="100vw" /></div>
        <BewegungRahmen>
          <Kopfleiste lang={lang} nav={t.nav} termin={t.allgemein.termin} neuerTab={t.allgemein.neuerTab} pause={t.allgemein.pause} abspielen={t.allgemein.abspielen} />
          {children}
          <Chat lang={lang} t={{ ...t.chat, datenschutz: t.formular.datenschutz }} />
        </BewegungRahmen>
        <Licht />
      </body>
    </html>
  );
}
