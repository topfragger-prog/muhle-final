'use client';
import Image from 'next/image';
import { type ReactNode, useEffect, useRef, useState } from 'react';
import poster from '@/public/bilder/hero-poster.jpg';
import { Glas } from './Glas';
import { Knopf } from './Knopf';
import s from './Hero.module.css';

type Props = { titel: string; satz: string; pause: string; abspielen: string; children: ReactNode };

/** Standbild sofort, Video erst nach dem Laden der Seite. Ohne JavaScript, bei reduzierter Bewegung und im Datensparmodus bleibt das Standbild. */
export function Hero({ titel, satz, pause, abspielen, children }: Props) {
  const video = useRef<HTMLVideoElement>(null);
  const [quelle, setQuelle] = useState<'breit' | 'hoch' | null>(null);
  const [da, setDa] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const gewollt = useRef(true);

  useEffect(() => {
    const spart = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData;
    if (spart || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let warte = 0;
    const los = () => { warte = window.setTimeout(() => setQuelle(matchMedia('(max-aspect-ratio: 4/5)').matches ? 'hoch' : 'breit'), 600); };
    if (document.readyState === 'complete') los(); else addEventListener('load', los, { once: true });
    return () => { clearTimeout(warte); removeEventListener('load', los); };
  }, []);

  // Außerhalb des Sichtfelds anhalten: schont Akku und Rechenzeit.
  useEffect(() => {
    const v = video.current; if (!v || !quelle) return;
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) v.pause(); else if (gewollt.current) v.play().catch(() => setLaeuft(false));
    });
    io.observe(v); return () => io.disconnect();
  }, [quelle]);

  const schalte = () => {
    const v = video.current; if (!v) return;
    gewollt.current = v.paused;
    if (v.paused) v.play().catch(() => {}); else v.pause();
  };

  return (
    <section className={s.hero}>
      <div className={s.medien} aria-hidden="true">
        <Image src={poster} alt="" fill sizes="(max-aspect-ratio: 4/5) 75vh, 100vw" preload fetchPriority="high" quality={60} />
        {quelle && (
          <video ref={video} muted loop playsInline preload="auto" tabIndex={-1} data-da={da ? '' : undefined}
            onPlaying={() => { setDa(true); setLaeuft(true); }} onPause={() => setLaeuft(false)}>
            <source src={`/video/hero-${quelle}.webm`} type="video/webm" />
            <source src={`/video/hero-${quelle}.mp4`} type="video/mp4" />
          </video>
        )}
      </div>
      <div className={`${s.inhalt} huelle`}>
        <Glas stufe="dicht" linse className={s.platte}>
          <h1>{titel.split(/(?<=[.。])\s*/).filter(Boolean).map((z) => <span key={z}>{z} </span>)}</h1>
          <p className={s.satz}>{satz}</p>
          <div className={s.knoepfe}>
            {children}
            {da && (
              <div className={s.pause}>
                <Knopf rund innen onClick={schalte} aria-label={laeuft ? pause : abspielen}>
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">
                    {laeuft ? <path d="M4 2.500h2.500v11H4zM9.500 2.500H12v11H9.500z" /> : <path d="M4.500 2.200v11.600L13.500 8z" />}
                  </svg>
                </Knopf>
              </div>
            )}
          </div>
        </Glas>
      </div>
    </section>
  );
}
