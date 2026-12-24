import type { NextConfig } from 'next';
import { SEITEN, STANDARD } from './lib/i18n';

const seiten = SEITEN.filter(Boolean).join('|');
const chat = (() => {
  try { return new URL(process.env.NEXT_PUBLIC_CHAT_ENDPOINT ?? '').origin; } catch { return ''; }
})();
const dev = process.env.NODE_ENV !== 'production';

const csp = [
  "default-src 'self'",
  `script-src 'self' 'unsafe-inline'${dev ? " 'unsafe-eval'" : ''}`,
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data:",
  "media-src 'self'",
  "font-src 'self'",
  `connect-src 'self'${chat ? ` ${chat}` : ''}${dev ? ' ws:' : ''}`,
  "frame-ancestors 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  "object-src 'none'",
].join('; ');

const config: NextConfig = {
  poweredByHeader: false,
  reactStrictMode: true,
  turbopack: { root: __dirname },
  experimental: { globalNotFound: true },
  images: {
    formats: ['image/avif', 'image/webp'],
    qualities: [60, 75],
    deviceSizes: [420, 640, 828, 1080, 1440, 1920],
  },
  // Deutsch liegt intern unter /de, öffentlich ohne Kürzel.
  async rewrites() {
    return {
      beforeFiles: [
        { source: '/', destination: `/${STANDARD}` },
        { source: `/:seite(${seiten})`, destination: `/${STANDARD}/:seite` },
      ],
      afterFiles: [],
      fallback: [],
    };
  },
  async redirects() {
    return [
      { source: `/${STANDARD}`, destination: '/', permanent: true },
      { source: `/${STANDARD}/:seite(${seiten})`, destination: '/:seite', permanent: true },
      // Adressen der bisherigen statischen Website
      { source: '/index.html', destination: '/', permanent: true },
      { source: `/:seite(${seiten}).html`, destination: '/:seite', permanent: true },
      { source: '/haftungsausschluss.html', destination: '/impressum#haftung', permanent: true },
      { source: '/:alt(ernaehrungsmedizin|hormonmedizin|schmerzmedizin|osteopathie|akupunktur-tcm|integrative-onkologie).html', destination: '/leistungen', permanent: true },
    ];
  },
  async headers() {
    return [
      {
        source: '/:pfad*',
        headers: [
          { key: 'Content-Security-Policy', value: csp },
          { key: 'X-Content-Type-Options', value: 'nosniff' },
          { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
          { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=(), browsing-topics=()' },
        ],
      },
      { source: '/:ordner(fonts|video)/:datei*', headers: [{ key: 'Cache-Control', value: 'public, max-age=31536000, immutable' }] },
    ];
  },
};
export default config;
