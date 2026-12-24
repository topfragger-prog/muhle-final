import type { MetadataRoute } from 'next';
import { DOMAIN } from '@/lib/praxis';
export default (): MetadataRoute.Robots => ({ rules: { userAgent: '*', allow: '/', disallow: '/api/' }, sitemap: `${DOMAIN}/sitemap.xml` });
