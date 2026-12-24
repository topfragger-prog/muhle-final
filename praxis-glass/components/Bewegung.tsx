'use client';
import { LazyMotion, MotionConfig, m } from 'framer-motion';
import { type ReactNode, type RefObject, useEffect } from 'react';

const laden = () => import('./motion-funktionen').then((r) => r.default);

/** Weiche Feder ohne Überschwingen, gilt überall. */
export const FEDER = { type: 'spring', stiffness: 210, damping: 30, mass: 0.9 } as const;

export function BewegungRahmen({ children }: { children: ReactNode }) {
  return (
    <LazyMotion features={laden} strict>
      <MotionConfig reducedMotion="user" transition={FEDER}>{children}</MotionConfig>
    </LazyMotion>
  );
}

/** Rückt beim Scrollen sanft an seinen Platz. Nur transform: Text ist nie unsichtbar, auch ohne JavaScript. */
export function Ankommen({ children, className, stufe = 0 }: { children: ReactNode; className?: string; stufe?: number }) {
  return (
    <m.div className={className} initial={{ y: 36 }} whileInView={{ y: 0 }} viewport={{ once: true, margin: '0px 0px -6% 0px' }}
      transition={{ type: 'spring', stiffness: 90, damping: 22, delay: stufe * 0.07 }}>
      {children}
    </m.div>
  );
}

/** Hält den Tab-Fokus in `ref`, Esc ruft `zu` auf. */
export function useFokusfalle(ref: RefObject<HTMLElement | null>, aktiv: boolean, zu: () => void, falle = true) {
  useEffect(() => {
    if (!aktiv) return;
    const taste = (e: KeyboardEvent) => {
      if (e.key === 'Escape') { e.preventDefault(); zu(); return; }
      if (e.key !== 'Tab' || !falle || !ref.current) return;
      const alle = [...ref.current.querySelectorAll<HTMLElement>('a[href],button:not([disabled]),input:not([disabled]),textarea,[tabindex="0"]')]
        .filter((x) => x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden');
      if (!alle.length) return;
      const erst = alle[0], letzt = alle[alle.length - 1], hier = document.activeElement;
      if (e.shiftKey && (hier === erst || !ref.current.contains(hier))) { e.preventDefault(); letzt.focus(); }
      else if (!e.shiftKey && (hier === letzt || !ref.current.contains(hier))) { e.preventDefault(); erst.focus(); }
    };
    document.addEventListener('keydown', taste);
    return () => document.removeEventListener('keydown', taste);
  }, [ref, aktiv, zu, falle]);
}
