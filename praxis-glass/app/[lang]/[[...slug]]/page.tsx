import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { Fusszeile } from '@/components/Fusszeile';
import { SeiteInhalt } from '@/components/Seiten';
import { SEITEN, SPRACHEN, SPRACHNAMEN, istSeite, istSprache, pfad, type Seite } from '@/lib/i18n';
import { DOMAIN, PRAXIS } from '@/lib/praxis';
import { TEXTE } from '@/texte';

export const dynamicParams = false;
export const dynamic = 'force-static';
export const generateStaticParams = () => SPRACHEN.flatMap((lang) => SEITEN.map((s) => ({ lang, slug: s ? [s] : [] })));

type Props = { params: Promise<{ lang: string; slug?: string[] }> };
const META = {
  '': 'start', longevity: 'longevity', orthopaedie: 'orthopaedie', 'funktionelle-medizin': 'funktionell', leistungen: 'leistungen',
  'ueber-mich': 'ueber', flugmedizin: 'flug', kontakt: 'kontakt', impressum: 'impressum', datenschutz: 'datenschutz',
} as const satisfies Record<Seite, string>;

async function lies(params: Props['params']) {
  const { lang, slug } = await params; const seite = slug?.join('/') ?? '';
  if (!istSprache(lang) || !istSeite(seite)) notFound();
  return { lang, seite, t: TEXTE[lang] };
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { lang, seite, t } = await lies(params);
  const m = t.meta[META[seite]]; const url = pfad(lang, seite);
  return {
    metadataBase: new URL(DOMAIN), title: m.titel, description: m.text,
    alternates: { canonical: url, languages: { ...Object.fromEntries(SPRACHEN.map((l) => [SPRACHNAMEN[l].html, pfad(l, seite)])), 'x-default': pfad('de', seite) } },
    openGraph: { type: 'website', title: m.titel, description: m.text, url, siteName: PRAXIS.name, locale: SPRACHNAMEN[lang].og, images: [{ url: '/bilder/og.jpg', width: 1200, height: 630, alt: PRAXIS.name }] },
    twitter: { card: 'summary_large_image' },
  };
}

export default async function Page({ params }: Props) {
  const { lang, seite, t } = await lies(params);
  const ld = {
    '@context': 'https://schema.org', '@type': 'MedicalClinic', '@id': `${DOMAIN}/#praxis`, name: `Privatpraxis ${PRAXIS.name}`, url: DOMAIN,
    telephone: PRAXIS.telSchema, email: PRAXIS.mail, image: `${DOMAIN}/bilder/og.jpg`,
    address: { '@type': 'PostalAddress', streetAddress: PRAXIS.strasse, postalCode: PRAXIS.plz, addressLocality: PRAXIS.ort, addressCountry: 'DE' },
    openingHoursSpecification: { '@type': 'OpeningHoursSpecification', dayOfWeek: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], opens: '09:00', closes: '17:00' },
  };
  return (
    <>
      <main id="inhalt" tabIndex={-1}><SeiteInhalt lang={lang} seite={seite} t={t} /></main>
      <Fusszeile lang={lang} seite={seite} t={t} />
      {(seite === '' || seite === 'kontakt') && <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />}
    </>
  );
}
