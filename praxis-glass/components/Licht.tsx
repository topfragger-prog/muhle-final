'use client';
import { useEffect } from 'react';

/**
 * Eine Stelle für alle Glasflächen:
 * 1. Reflex folgt dem Zeiger, auf Touch-Geräten dem Scrollen (nur transform).
 * 2. Lichtbrechung per SVG-Filter als Zusatz für Chromium mit Maus. Safari und iPhone bleiben beim CSS-Glas.
 */
export function Licht() {
  useEffect(() => {
    const ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const zeiger = matchMedia('(hover: hover) and (pointer: fine)').matches;
    const ab: (() => void)[] = [];

    if (!ruhig) {
      let bild = 0;
      if (zeiger) {
        const stand = new Map<HTMLElement, { x: number; y: number; zx: number; zy: number }>();
        const lauf = () => {
          bild = 0;
          stand.forEach((p, el) => {
            p.x += (p.zx - p.x) * 0.16; p.y += (p.zy - p.y) * 0.16;
            el.style.transform = `translate3d(${p.x.toFixed(1)}px,${p.y.toFixed(1)}px,0)`;
            if (Math.abs(p.zx - p.x) + Math.abs(p.zy - p.y) < 0.5) stand.delete(el);
          });
          if (stand.size) bild = requestAnimationFrame(lauf);
        };
        const bewegt = (e: PointerEvent) => {
          let g = (e.target as Element | null)?.closest?.<HTMLElement>('[data-glas]');
          while (g) {
            const i = g.querySelector<HTMLElement>(':scope > [aria-hidden] > i');
            if (i) {
              const r = g.getBoundingClientRect(); const zx = e.clientX - r.left, zy = e.clientY - r.top;
              const p = stand.get(i);
              if (p) { p.zx = zx; p.zy = zy; } else {
                const m = new DOMMatrixReadOnly(getComputedStyle(i).transform);
                stand.set(i, { x: m.m41, y: m.m42, zx, zy });
              }
            }
            g = g.parentElement?.closest<HTMLElement>('[data-glas]');
          }
          if (!bild) bild = requestAnimationFrame(lauf);
        };
        addEventListener('pointermove', bewegt, { passive: true });
        ab.push(() => removeEventListener('pointermove', bewegt));
      } else {
        const setze = () => {
          bild = 0; const h = innerHeight;
          const lage: [HTMLElement, number, number][] = [];
          document.querySelectorAll<HTMLElement>('[data-glas]').forEach((g) => {
            const r = g.getBoundingClientRect();
            if (r.bottom < 0 || r.top > h || !r.width) return;
            const i = g.querySelector<HTMLElement>(':scope > [aria-hidden] > i');
            if (i) { const t = (r.top + r.height / 2) / h; lage.push([i, r.width * (1.05 - t), r.height * t * 0.6]); }
          });
          lage.forEach(([i, x, y]) => { i.style.transform = `translate3d(${x.toFixed(0)}px,${y.toFixed(0)}px,0)`; });
        };
        const rollt = () => { if (!bild) bild = requestAnimationFrame(setze); };
        addEventListener('scroll', rollt, { passive: true }); rollt();
        ab.push(() => removeEventListener('scroll', rollt));
      }
      ab.push(() => cancelAnimationFrame(bild));
    }

    const marken = (navigator as Navigator & { userAgentData?: { brands: { brand: string }[] } }).userAgentData?.brands;
    const chromium = !!marken?.some((b) => b.brand === 'Chromium');
    if (chromium && zeiger && !matchMedia('(prefers-reduced-transparency: reduce)').matches) ab.push(linsen());
    return () => ab.forEach((f) => f());
  }, []);
  return null;
}

/** Legt je [data-linse]-Fläche einen Verschiebungsfilter in genau ihrer Größe an. */
function linsen() {
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('aria-hidden', 'true');
  svg.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
  document.body.append(svg);
  const filter = new Map<Element, SVGFilterElement>(); let nr = 0;

  const zeichne = (el: HTMLElement) => {
    const w = Math.round(el.offsetWidth), h = Math.round(el.offsetHeight);
    if (!w || !h) return;
    let f = filter.get(el);
    if (f?.dataset.mass === `${w}x${h}`) return;
    if (!f) {
      f = document.createElementNS(NS, 'filter'); f.id = `linse-${nr++}`;
      f.setAttribute('color-interpolation-filters', 'sRGB');
      for (const [k, v] of Object.entries({ x: '0', y: '0', width: '100%', height: '100%' })) f.setAttribute(k, v);
      svg.append(f); filter.set(el, f);
    }
    f.dataset.mass = `${w}x${h}`;
    const r = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 28, h / 2), rand = Math.min(20, h / 4);
    const karte = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><defs><linearGradient id="a" x1="1" x2="0"><stop stop-color="#000"/><stop offset="1" stop-color="red"/></linearGradient><linearGradient id="b" x2="0" y2="1"><stop stop-color="#000"/><stop offset="1" stop-color="#00f"/></linearGradient></defs><rect width="${w}" height="${h}"/><rect width="${w}" height="${h}" rx="${r}" fill="url(#a)"/><rect width="${w}" height="${h}" rx="${r}" fill="url(#b)" style="mix-blend-mode:difference"/><rect x="${rand / 2}" y="${rand / 2}" width="${w - rand}" height="${h - rand}" rx="${r}" fill="hsl(0 0% 50% / .96)" style="filter:blur(${rand / 2}px)"/></svg>`;
    f.innerHTML = `<feImage href="data:image/svg+xml,${encodeURIComponent(karte)}" x="0" y="0" width="${w}" height="${h}" result="k"/><feDisplacementMap in="SourceGraphic" in2="k" scale="-70" xChannelSelector="R" yChannelSelector="B"/>`;
    el.style.setProperty('backdrop-filter', `url(#${f.id}) blur(var(--blur)) saturate(var(--satt)) brightness(var(--hell))`);
  };
  const groesse = new ResizeObserver((e) => e.forEach((x) => zeichne(x.target as HTMLElement)));
  const suche = () => {
    filter.forEach((f, el) => { if (!el.isConnected) { groesse.unobserve(el); f.remove(); filter.delete(el); } });
    document.querySelectorAll<HTMLElement>('[data-linse]').forEach((el) => { if (!filter.has(el)) groesse.observe(el); });
  };
  suche();
  const baum = new MutationObserver(suche);
  baum.observe(document.getElementById('inhalt') ?? document.body, { childList: true, subtree: true });
  return () => { groesse.disconnect(); baum.disconnect(); filter.forEach((_, el) => (el as HTMLElement).style.removeProperty('backdrop-filter')); svg.remove(); };
}
