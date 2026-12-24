import type { MetadataRoute } from 'next';
import { SEITEN, SPRACHEN, SPRACHNAMEN, pfad } from '@/lib/i18n';
import { DOMAIN } from '@/lib/praxis';

export default function sitemap(): MetadataRoute.Sitemap {
  return SEITEN.flatMap((seite) => SPRACHEN.map((l) => ({
    url: DOMAIN + pfad(l, seite), priority: seite === '' ? 1 : seite === 'impressum' || seite === 'datenschutz' ? 0.2 : 0.8,
    alternates: { languages: { ...Object.fromEntries(SPRACHEN.map((x) => [SPRACHNAMEN[x].html, DOMAIN + pfad(x, seite)])), 'x-default': DOMAIN + pfad('de', seite) } },
  })));
}
