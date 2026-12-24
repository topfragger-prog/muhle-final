import type { ComponentPropsWithoutRef, ElementType, ReactNode } from 'react';
import s from './Glas.module.css';

export type Stufe = 'klar' | 'mittel' | 'dicht';
export type GlasOptionen = {
  /** klar: Bild bleibt erkennbar. mittel: Kacheln mit Text. dicht: Text über Video. */
  stufe?: Stufe;
  /** Liegt auf einer anderen Glasfläche: eigener Weichzeichner entfällt (Leistung). */
  innen?: boolean;
  /** Gibt beim Antippen leicht nach. */
  fest?: boolean;
};

export function glasKlasse({ stufe = 'mittel', innen, fest }: GlasOptionen, mehr?: string) {
  return [s.glas, s[stufe], innen && s.innen, fest && s.fest, mehr].filter(Boolean).join(' ');
}

/** Lichtreflex. Die Position setzt Licht.tsx für alle Flächen gemeinsam. */
export const Reflex = () => <span className={s.reflex} aria-hidden="true"><i /></span>;

type Props<T extends ElementType> = GlasOptionen & {
  als?: T;
  /** Lichtbrechung am Rand, nur Chromium mit Maus. */
  linse?: boolean;
  className?: string;
  children?: ReactNode;
} & Omit<ComponentPropsWithoutRef<T>, 'className' | 'children'>;

/** Zentrale Glasfläche der Website. */
export function Glas<T extends ElementType = 'div'>({ als, stufe, innen, fest, linse, className, children, ...rest }: Props<T>) {
  const Tag: ElementType = als ?? 'div';
  return (
    <Tag className={glasKlasse({ stufe, innen, fest }, className)} data-glas="" data-linse={linse ? '' : undefined} {...rest}>
      <Reflex />
      {children}
    </Tag>
  );
}
