/* Prüfung Menü, Hero-Umschalter, Storytelling, Orthopädie (Node-Playwright, Chromium).
   Aufruf (Server muss laufen, z. B. mit dem Unterpfad wie bei GitHub Pages):
     BASE=http://127.0.0.1:4173/muhle-final/praxis-final/ node _pruefung/startseite.cjs <Ordner-für-Screenshots>
   Ohne BASE: http://127.0.0.1:4173/ (Server im Ordner praxis-final).
   Prüft bei 390 und 1440 px: Konsole, 4xx-Antworten, Menü (aria-expanded, Fokus, Fokusfalle, Esc, Fokus-Rückkehr,
   Scroll-Sperre), kompakten Kopf, Hero-Umschalter (aria-selected, Pfeiltasten, kein Layout-Sprung, eigener Knopf),
   Storytelling (Bildwechsel, Fortschritt, Mobil ohne Pinning, reduzierte Bewegung, ohne JavaScript),
   Überlappung Chat-Starter/Video-Steuerung. Beendet mit Exit-Code 1 bei Fehlern. */
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = process.env.BASE || 'http://127.0.0.1:4173/';
const OUT = process.argv[2] || 'startseite-screens';
fs.mkdirSync(OUT, { recursive: true });
const fails = [];
const ok = (c, msg) => { console.log((c ? 'ok    ' : 'FEHLER') + ' ' + msg); if (!c) fails.push(msg); };
const inter = (a, b) => a && b && !(a.x + a.width <= b.x || b.x + b.width <= a.x || a.y + a.height <= b.y || b.y + b.height <= a.y);

(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[390, 844], [1440, 900]]) {
    const tag = w + ': ';
    const ctx = await b.newContext({ viewport: { width: w, height: h } });
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', e => errs.push(e.message));
    p.on('response', r => { if (r.status() >= 400 && r.url().startsWith(BASE.slice(0, 22))) errs.push(r.status() + ' ' + r.url()); });

    // ---------- Startseite ----------
    await p.goto(BASE + 'index.html', { waitUntil: 'networkidle' });
    await p.waitForTimeout(6000); // Logo-Intro (einmal pro Sitzung)
    await p.screenshot({ path: OUT + '/startseite-' + w + '.png' });
    ok(await p.locator('nav.nav, .nav').count() === 0, tag + 'keine offene Linkleiste im Kopf');

    // Hero-Umschalter
    const tabs = p.locator('[role=tab]');
    ok(await tabs.count() === 3, tag + 'Hero hat 3 Modi');
    ok((await tabs.nth(0).textContent()) === 'Longevity' && (await tabs.nth(0).getAttribute('aria-selected')) === 'true', tag + 'Longevity vorausgewählt');
    const geo = () => p.evaluate(() => ['.hero-switch', '.hero-title', '.hero-ctas'].map(s => Math.round(document.querySelector(s).getBoundingClientRect().top)).join(','));
    const g0 = await geo();
    const targets = [];
    for (let i = 0; i < 3; i++) {
      await tabs.nth(i).click(); await p.waitForTimeout(600);
      ok((await tabs.nth(i).getAttribute('aria-selected')) === 'true', tag + 'Modus ' + (i + 1) + ' aria-selected');
      ok(await geo() === g0, tag + 'Modus ' + (i + 1) + ' ohne Layout-Sprung (' + g0 + ')');
      targets.push(await p.locator('[data-mode-cta]:not([hidden])').getAttribute('href'));
    }
    ok(targets.join() === 'longevity.html,funktionelle-medizin.html,orthopaedie.html', tag + 'Hero-Knöpfe führen zu den drei Seiten');
    await tabs.nth(0).focus(); await p.keyboard.press('ArrowRight');
    ok((await tabs.nth(1).getAttribute('aria-selected')) === 'true', tag + 'Pfeiltaste wechselt den Modus');
    await tabs.nth(0).click(); await p.waitForTimeout(400);

    // Chat-Starter und Video-Steuerung dürfen sich nie überlappen (Hero und weiter unten)
    for (const y of [0, Math.round(h * 0.7), Math.round(h * 1.2)]) {
      await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(500);
      const r = await p.evaluate(() => {
        const bb = s => { const e = document.querySelector(s); if (!e || e.hidden) return null; const c = getComputedStyle(e); if (c.display === 'none' || +c.opacity === 0) return null; const x = e.getBoundingClientRect(); return { x: x.x, y: x.y, width: x.width, height: x.height }; };
        return { l: bb('.chat-launch'), v: bb('.hero-pause') };
      });
      ok(!inter(r.l, r.v), tag + 'Chat-Starter überlappt Video-Steuerung nicht (scrollY ' + y + ')');
    }
    await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(400);

    // Kernleistungen
    const core = await p.evaluate(() => [...document.querySelectorAll('.core-a')].map(a => ({ href: a.getAttribute('href'), h: a.getBoundingClientRect().height })));
    ok(core.length === 8 && core.every(c => c.h >= 44), tag + '8 Leistungen, Tippfläche ≥ 44 px');
    ok(core[1].href === 'flugmedizin.html' && core.filter(c => /^leistungen\.html#[a-z-]+$/.test(c.href)).length === 6, tag + 'Flugmedizin an Stelle 2, Anker auf leistungen.html');

    // Menü
    const btn = p.locator('[data-menu-open]');
    ok((await btn.getAttribute('aria-expanded')) === 'false' && (await btn.getAttribute('aria-controls')) === 'menu', tag + 'Menü-Knopf: aria-expanded=false, aria-controls');
    await btn.click(); await p.waitForTimeout(800);
    await p.screenshot({ path: OUT + '/menue-offen-' + w + '.png' });
    ok((await btn.getAttribute('aria-expanded')) === 'true', tag + 'Menü öffnet (aria-expanded=true)');
    ok(await p.evaluate(() => document.documentElement.classList.contains('menu-lock')), tag + 'Hintergrund-Scroll gesperrt');
    const entries = await p.locator('.menu-main a').allTextContents();
    ok(entries.map(s => s.trim()).join('|') === 'Longevity|Funktionelle Medizin|Orthopädie|Leistungen|Über mich|Flugmedizin|Kontakt', tag + 'Menüeinträge in der vorgegebenen Reihenfolge');
    ok(await p.locator('.menu-foot a[href^="tel:"]').count() === 1 && /Mo–Fr/.test(await p.locator('.menu-foot').textContent()), tag + 'Telefon und Sprechzeiten im Menü');
    ok(await p.evaluate(() => document.querySelector('.menu').contains(document.activeElement)), tag + 'Fokus liegt im geöffneten Menü');
    let trapped = true;
    for (let i = 0; i < 25; i++) { await p.keyboard.press('Tab'); if (!(await p.evaluate(() => document.querySelector('[data-head]').contains(document.activeElement)))) trapped = false; }
    ok(trapped, tag + 'Fokusfalle hält Tab im Kopf/Menü');
    let back = true;
    for (let i = 0; i < 3; i++) { await p.keyboard.press('Shift+Tab'); if (!(await p.evaluate(() => document.querySelector('[data-head]').contains(document.activeElement)))) back = false; }
    ok(back, tag + 'Fokusfalle gilt auch rückwärts');
    await p.keyboard.press('Escape'); await p.waitForTimeout(800);
    ok((await btn.getAttribute('aria-expanded')) === 'false', tag + 'Esc schließt das Menü');
    ok(await p.evaluate(() => document.activeElement.hasAttribute('data-menu-open')), tag + 'Fokus kehrt zum Menü-Knopf zurück');
    ok(!(await p.evaluate(() => document.documentElement.classList.contains('menu-lock'))), tag + 'Scroll-Sperre aufgehoben');

    // Kompakter Kopf
    await p.evaluate(() => scrollTo(0, 800)); await p.waitForTimeout(700);
    const cta = await p.evaluate(() => getComputedStyle(document.querySelector('.head-cta')).visibility);
    ok(cta === 'hidden' && await p.evaluate(() => document.querySelector('[data-head]').classList.contains('is-compact')), tag + 'Kopf nach dem Scrollen kompakt (nur Logo + Menü)');
    await p.evaluate(() => scrollTo(0, 0));

    // Storytelling (Desktop: Bühne, Mobil: ohne Pinning)
    const story = await p.evaluate(() => {
      const on = document.documentElement.classList.contains('story-on');
      const n = document.querySelectorAll('[data-story-chap]').length;
      return { on, n, stage: getComputedStyle(document.querySelector('.story-stage')).display };
    });
    ok(story.n >= 3 && story.n <= 7, tag + 'Storytelling hat ' + story.n + ' Kapitel');
    if (w >= 1024) {
      ok(story.on && story.stage === 'block', tag + 'Bühne aktiv (gepinnt)');
      const top = await p.evaluate(() => document.querySelector('[data-story]').getBoundingClientRect().top + scrollY);
      const ch = await p.evaluate(() => document.querySelector('[data-story-chap]').getBoundingClientRect().height);
      for (const k of [0, 1, 2]) {
        await p.evaluate(y => scrollTo(0, y), top + k * ch + 40); await p.waitForTimeout(1500);
        const o = await p.evaluate(() => [...document.querySelectorAll('[data-story-img]')].map(f => +getComputedStyle(f).opacity));
        ok(o[k] > 0.95 && o.filter((v, i) => i !== k).every(v => v < 0.05), tag + 'Kapitel ' + (k + 1) + ' zeigt sein Bild');
      }
      ok(await p.evaluate(() => [...document.querySelectorAll('.story-chap .chap-t')].every(t => +getComputedStyle(t).opacity === 1 && getComputedStyle(t).visibility === 'visible')), tag + 'Kapiteltexte immer sichtbar');
    } else {
      ok(!story.on && story.stage === 'none', tag + 'Mobil: kein Pinning, Kapitel untereinander');
    }
    ok(await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth) <= 0, tag + 'Startseite ohne horizontales Überlaufen');

    // ---------- Orthopädie ----------
    await p.goto(BASE + 'orthopaedie.html', { waitUntil: 'networkidle' });
    await p.waitForTimeout(1500);
    await p.screenshot({ path: OUT + '/orthopaedie-' + w + '.png', fullPage: true });
    ok(await p.locator('h1').textContent() !== '', tag + 'Orthopädie: H1 vorhanden');
    ok(await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth) <= 0, tag + 'Orthopädie ohne horizontales Überlaufen');
    ok(!(await p.evaluate(() => /FAQPage/.test(document.querySelector('script[type="application/ld+json"]').textContent))), tag + 'Orthopädie ohne FAQPage-Strukturdaten');

    ok(errs.length === 0, tag + 'Konsole und Netzwerk ohne Fehler ' + (errs.length ? JSON.stringify(errs) : ''));
    await ctx.close();
  }

  // Reduzierte Bewegung und ohne JavaScript: normale Kapitel untereinander, Menü als Linkliste
  let ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  let p = await ctx.newPage();
  await p.goto(BASE + 'index.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(1200);
  ok(!(await p.evaluate(() => document.documentElement.classList.contains('story-on'))), 'reduzierte Bewegung: keine Bühne, Kapitel untereinander');
  ok(await p.evaluate(() => getComputedStyle(document.querySelector('.story-chap-img')).display) !== 'none', 'reduzierte Bewegung: Kapitelbilder sichtbar');
  await ctx.close();
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, javaScriptEnabled: false });
  p = await ctx.newPage();
  await p.goto(BASE + 'index.html', { waitUntil: 'load' });
  ok(await p.locator('.nav-plain a').count() === 7, 'ohne JavaScript: sichtbare Linkliste mit 7 Einträgen');
  ok(!(await p.locator('[data-menu-open]').isVisible()), 'ohne JavaScript: Menü-Knopf ausgeblendet');
  ok(await p.evaluate(() => getComputedStyle(document.querySelector('.story-chap-img')).display) !== 'none', 'ohne JavaScript: Kapitelbilder sichtbar');
  await ctx.close();

  await b.close();
  console.log(fails.length ? '\n' + fails.length + ' Fehler' : '\nalles in Ordnung');
  process.exit(fails.length ? 1 : 0);
})();
