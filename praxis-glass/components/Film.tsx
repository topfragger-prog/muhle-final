'use client';
import { getImageProps } from 'next/image';
import { useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { filme, type FilmName } from '@/lib/film';
import s from './Film.module.css';

const HOCH = '(max-aspect-ratio: 4/5)';
type Props = { name: FilmName; /** Erstes Bild der Seite */ zuerst?: boolean; /** false: steht still, etwa weil ein anderer Film darüberliegt */ spielt?: boolean; ruhe?: boolean };

/** Standbild sofort, Film erst danach und nur in Sichtweite. Bei reduzierter Bewegung, im Datensparmodus und ohne JavaScript bleibt das Standbild. */
export function Film({ name, zuerst, spielt = true, ruhe }: Props) {
  const ort = useRef<HTMLDivElement>(null);
  const video = useRef<HTMLVideoElement>(null);
  const [quelle, setQuelle] = useState('');
  const [da, setDa] = useState(false);
  const [sichtbar, setSichtbar] = useState(false);
  const an = useSyncExternalStore(filme.hoere, filme.an, () => true);

  useEffect(() => {
    const spart = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData;
    if (ruhe || spart || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const el = ort.current!; let uhr = 0; let ab = () => {};
    const lade = () => { setQuelle(`/film/${name}${matchMedia(HOCH).matches ? '-hoch' : ''}.mp4`); ab = filme.dazu(); };
    const nah = new IntersectionObserver(([e]) => { if (e.isIntersecting) { nah.disconnect(); uhr = window.setTimeout(lade, zuerst ? 300 : 0); } }, { rootMargin: '90% 0px' });
    const los = () => nah.observe(el);
    if (document.readyState === 'complete') los(); else addEventListener('load', los, { once: true });
    const io = new IntersectionObserver(([e]) => setSichtbar(e.isIntersecting)); io.observe(el);
    return () => { clearTimeout(uhr); removeEventListener('load', los); nah.disconnect(); io.disconnect(); ab(); };
  }, [name, zuerst, ruhe]);

  useEffect(() => {
    const v = video.current; if (!v || !quelle) return;
    if (an && spielt && sichtbar) v.play().catch(() => {}); else v.pause();
  }, [an, spielt, sichtbar, quelle]);

  const bild = (hoch: boolean) => getImageProps({ src: `/film/${name}${hoch ? '-hoch' : ''}.jpg`, alt: '', width: hoch ? 900 : 1920, height: hoch ? 1600 : 1080, sizes: '100vw', quality: 60, ...(zuerst ? { loading: 'eager', fetchPriority: 'high' } as const : {}) }).props;
  const quer = bild(false), hoch = bild(true);
  return (
    <div className={s.film} ref={ort} aria-hidden="true">
      <picture><source media={HOCH} srcSet={hoch.srcSet} sizes="100vw" /><img {...quer} alt="" /></picture>
      {quelle && <video ref={video} src={quelle} muted loop playsInline preload="auto" tabIndex={-1} disablePictureInPicture data-da={da ? '' : undefined} onPlaying={() => setDa(true)} />}
    </div>
  );
}

/** Hält alle Filme an. Steht in der Kopfleiste, damit nichts auf dem Bild liegt. */
export function FilmSchalter({ pause, abspielen, className }: { pause: string; abspielen: string; className?: string }) {
  const an = useSyncExternalStore(filme.hoere, filme.an, () => true);
  const gibt = useSyncExternalStore(filme.hoere, filme.gibt, () => false);
  if (!gibt) return null;
  return (
    <button type="button" className={className} onClick={filme.schalte} aria-label={an ? pause : abspielen}>
      <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">
        {an ? <path d="M4.500 3h1.750v10H4.500zM9.750 3h1.750v10H9.750z" /> : <path d="M4.500 2.200v11.600L13.500 8z" />}
      </svg>
    </button>
  );
}
