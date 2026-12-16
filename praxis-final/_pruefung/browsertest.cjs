/* Browsertest nach webapp-testing (Node-Playwright, Chromium).
   Aufruf (Server muss laufen: python3 -m http.server 4173 im Ordner praxis-final):
     node _pruefung/browsertest.cjs <Ausgabeordner-für-Screenshots>
   Prüft je Seite bei 390 und 1440 px: Konsole, fehlgeschlagene und externe Anfragen,
   horizontales Überlaufen, berechnete Schriften, Überschriften > 3 Zeilen,
   Zähl-Labels, interne Notizen, Abschnitte > 50 Wörter ohne Bild/Rahmen;
   außerdem: ohne JavaScript, reduzierte Bewegung, Ladezeit, Maps-Zwei-Klick, Chat. */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const BASE = process.env.BASE || 'http://127.0.0.1:4173/';
const OUT = process.argv[2] || 'pruefung-screens';
fs.mkdirSync(OUT, { recursive: true });
const PAGES = fs.readdirSync(path.join(__dirname, '..')).filter(f => f.endsWith('.html')).sort();
const own = u => u.startsWith(BASE) || u.startsWith('data:') || u.startsWith('blob:');

async function scrollThrough(p) {
  const h = await p.evaluate(() => document.body.scrollHeight);
  for (let y = 0; y < h; y += 450) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(90); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(700);
}

(async () => {
  const b = await chromium.launch();
  const report = { pages: {}, extra: {} };

  for (const w of [390, 1440]) {
    const ctx = await b.newContext({ viewport: { width: w, height: w < 600 ? 844 : 900 }, deviceScaleFactor: 1 });
    for (const pg of PAGES) {
      const p = await ctx.newPage();
      const errs = [], ext = [], failed = [];
      p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      p.on('pageerror', e => errs.push(e.message));
      p.on('request', r => { if (!own(r.url())) ext.push(r.url()); });
      p.on('requestfailed', r => { if (!/ERR_ABORTED/.test(r.failure() && r.failure().errorText)) failed.push(r.url() + ' ' + (r.failure() && r.failure().errorText)); });
      p.on('response', r => { if (r.status() >= 400 && own(r.url())) failed.push(r.status() + ' ' + r.url()); });
      await p.goto(BASE + pg, { waitUntil: 'networkidle' });
      await scrollThrough(p);
      const r = await p.evaluate(() => {
        const out = {};
        out.overflow = document.documentElement.scrollWidth - document.documentElement.clientWidth;
        const h1 = document.querySelector('h1'), body = document.querySelector('main p');
        out.fontH1 = h1 ? getComputedStyle(h1).fontFamily.split(',')[0] : null;
        out.fontBody = body ? getComputedStyle(body).fontFamily.split(',')[0] : null;
        out.fontsLoaded = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '')).filter((v, i, a) => a.indexOf(v) === i);
        out.longHeadings = [...document.querySelectorAll('main h1, main h2, main h3')].filter(h => {
          if (!h.offsetParent) return false;
          const lh = parseFloat(getComputedStyle(h).lineHeight) || 1;
          return Math.round(h.getBoundingClientRect().height / lh) > 3;
        }).map(h => h.textContent.trim().slice(0, 40));
        const vis = document.body.innerText;
        out.countLabels = (vis.match(/\b(SYSTEM|SCHRITT|STEP|KAPITEL)\s*0?\d\b|^\s*0\d\s*$/gm) || []).slice(0, 3);
        out.notes = (vis.match(/VOR VERÖFFENTLICHUNG|BESTÄTIGEN|TODO|FIXME|Lorem/g) || []).slice(0, 3);
        out.hiddenText = [...document.querySelectorAll('main h1, main h2, main p')].filter(e => e.offsetParent && +getComputedStyle(e).opacity < 0.5).length;
        out.textOnlyBlocks = [...document.querySelectorAll('main section')].filter(s => {
          if (s.closest('.legal') || s.querySelector('.legal')) return false;
          const clone = s.cloneNode(true);
          clone.querySelectorAll('details .acc-b').forEach(x => x.remove());
          const words = clone.textContent.trim().split(/\s+/).length;
          return words > 50 && !s.querySelector('figure, .frame, .rows, .path, .steps, .accs, video, svg.fm-arc, .abb-d, .passes, .quals, .map, .core-list') && !s.classList.contains('sec-dark');
        }).map(s => s.textContent.trim().slice(0, 40));
        return out;
      });
      r.consoleErrors = errs; r.external = [...new Set(ext)]; r.failed = failed;
      await p.screenshot({ path: path.join(OUT, pg.replace('.html', '') + '-' + w + '.png'), fullPage: true });
      report.pages[pg + '@' + w] = r;
      await p.close();
    }
    await ctx.close();
  }

  // Ladezeit / Loader nur beim ersten Besuch
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
    const p = await ctx.newPage();
    const t = async (u) => { const t0 = Date.now(); await p.goto(BASE + u);
      for (let i = 0; i < 80; i++) { const ok = await p.evaluate(() => { const ie = document.querySelector('.hm-intro, .intro'); const io = ie && getComputedStyle(ie);
          const gone = !ie || io.display === 'none' || io.visibility === 'hidden' || +io.opacity < .05;
          const m = document.querySelector('[data-hero-in], [data-split], main h1'); const btn = document.querySelector('main [data-booking], .head-cta');
          return gone && +getComputedStyle(m).opacity > .95 && btn && btn.getBoundingClientRect().bottom > 0; });
        if (ok) return Date.now() - t0; await p.waitForTimeout(40); } return -1; };
    report.extra.loadFirstVisitMs = await t('index.html');
    report.extra.loadSecondVisitMs = await t('index.html');
    report.extra.introOnSecond = await p.evaluate(() => document.documentElement.classList.contains('has-intro'));
    report.extra.loadSubpageMs = await t('longevity.html');
    await ctx.close();
  }

  // Ohne JavaScript
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, javaScriptEnabled: false });
    const res = {};
    for (const pg of ['index.html', 'flugmedizin.html', 'kontakt.html', 'akupunktur-tcm.html']) {
      const p = await ctx.newPage(); await p.goto(BASE + pg); await p.waitForTimeout(1600);
      res[pg] = await p.evaluate(() => ({
        h1Visible: +getComputedStyle(document.querySelector('h1')).opacity === 1 || +getComputedStyle(document.querySelector('[data-hero-in], h1')).opacity === 1,
        hiddenImgs: [...document.querySelectorAll('[data-reveal]')].filter(e => getComputedStyle(e).clipPath !== 'none' || +getComputedStyle(e).opacity < 1).length,
        detailsWork: !!document.querySelector('details'),
        switchHidden: !document.querySelector('.hero-switch') || document.querySelector('.hero-switch').hidden,
        textLen: document.querySelector('main').innerText.length,
      }));
      await p.close();
    }
    report.extra.noJs = res; await ctx.close();
  }

  // Reduzierte Bewegung
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
    const res = {};
    for (const pg of ['index.html', 'flugmedizin.html', 'longevity.html']) {
      const p = await ctx.newPage(); await p.goto(BASE + pg, { waitUntil: 'networkidle' }); await scrollThrough(p);
      res[pg] = await p.evaluate(() => ({
        intro: (document.querySelector('.hm-intro, .intro') ? getComputedStyle(document.querySelector('.hm-intro, .intro')).display : 'entfernt'),
        hiddenReveals: [...document.querySelectorAll('[data-reveal]')].filter(e => (e.style.clipPath && e.style.clipPath !== 'inset(0% 0% 0% 0%)') || +getComputedStyle(e).opacity < 1).length,
        videoPlaying: [...document.querySelectorAll('video')].some(v => !v.paused && getComputedStyle(v).display !== 'none'),
        pauseBtnHidden: !document.querySelector('.hero-pause') || document.querySelector('.hero-pause').hidden,
      }));
      await p.close();
    }
    report.extra.reducedMotion = res; await ctx.close();
  }

  // Leerzeichen in geteilten Überschriften (alter Fehler „undsicher“)
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
    const p = await ctx.newPage(); const res = {};
    for (const pg of PAGES.filter(f => !['index.html', '404.html'].includes(f))) {
      await p.goto(BASE + pg); await p.waitForTimeout(900);
      res[pg] = await p.evaluate(() => { const h = document.querySelector('h1'); return { aria: h.getAttribute('aria-label'), text: h.textContent.replace(/\s+/g, ' ').trim(), lines: h.querySelectorAll('.ln').length }; });
    }
    report.extra.splitHeadings = Object.fromEntries(Object.entries(res).filter(([, v]) => v.aria && v.aria.replace(/\s+/g, ' ').trim() !== v.text));
    report.extra.splitCount = Object.values(res).filter(v => v.lines > 0).length;
    await ctx.close();
  }

  // Google Maps Zwei-Klick
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
    const p = await ctx.newPage(); const ext = [];
    p.on('request', r => { if (!own(r.url())) ext.push(r.url()); });
    await p.route(/google\./, route => route.fulfill({ status: 200, contentType: 'text/html', body: '<html><body>Karte (Test)</body></html>' }));
    await p.goto(BASE + 'kontakt.html', { waitUntil: 'networkidle' });
    const before = ext.length;
    await p.click('[data-map-load]'); await p.waitForTimeout(800);
    report.extra.maps = { externalBeforeClick: before, iframe: await p.$eval('.map iframe', f => f.src).catch(() => null), externalAfterClick: [...new Set(ext)].map(u => u.split('?')[0]) };
    await p.locator('.map').screenshot({ path: path.join(OUT, 'maps-nach-klick.png') });
    await ctx.close();
  }

  // Chat: öffnen, Zustimmung, Testfrage (simuliertes Backend – kein API-Schlüssel in dieser Umgebung)
  {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
    const p = await ctx.newPage(); const ext = [];
    p.on('request', r => { if (!own(r.url())) ext.push(r.url()); });
    await p.goto(BASE + 'leistungen.html', { waitUntil: 'networkidle' });
    const before = { external: ext.length, chatScript: await p.evaluate(() => !!document.querySelector('script[src*="chat.js"]')) };
    await p.evaluate(() => window.scrollTo(0, 1500)); await p.waitForTimeout(400);
    await p.click('.chat-launch');
    await p.waitForSelector('.hc-panel:not([hidden])');
    const gate = { startDisabled: await p.$eval('.hc-start', e => e.disabled), chatHidden: await p.$eval('.hc-chat', e => e.hidden), externalAfterOpen: ext.length };
    await p.screenshot({ path: path.join(OUT, 'chat-hinweis-390.png') });
    await p.check('#hc-ok'); await p.click('.hc-start');
    await p.route('https://chat.example.test/chat', r => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ reply: 'Die Praxis hat Montag bis Freitag von 9 bis 17 Uhr geöffnet. (simulierte Antwort)' }) }));
    await p.evaluate(() => { window.HM_CONFIG.chatEndpoint = 'https://chat.example.test/chat'; });
    await p.fill('#hc-input', 'Wann ist die Praxis geöffnet?'); await p.keyboard.press('Enter'); await p.waitForTimeout(700);
    const answer = await p.$$eval('.hc-msg', e => e.map(x => x.textContent).slice(-1)[0]);
    await p.screenshot({ path: path.join(OUT, 'chat-antwort-390.png') });
    report.extra.chat = { before, gate, answer, externalTotal: [...new Set(ext)] };
    await ctx.close();
  }

  // Zusammenfassung
  const issues = [];
  for (const [k, r] of Object.entries(report.pages)) {
    if (r.overflow > 0) issues.push(k + ' Überlauf ' + r.overflow);
    if (r.consoleErrors.length) issues.push(k + ' Konsole: ' + r.consoleErrors.join(' | '));
    if (r.external.length) issues.push(k + ' extern ohne Klick: ' + r.external.join(', '));
    if (r.failed.length) issues.push(k + ' fehlgeschlagen: ' + r.failed.join(', '));
    if (r.fontH1 && !/Bodoni/.test(r.fontH1)) issues.push(k + ' H1-Schrift ' + r.fontH1);
    if (r.fontBody && !/Jost/.test(r.fontBody)) issues.push(k + ' Textschrift ' + r.fontBody);
    if (r.longHeadings.length) issues.push(k + ' Überschrift > 3 Zeilen: ' + r.longHeadings.join(' | '));
    if (r.countLabels.length) issues.push(k + ' Zähl-Label: ' + r.countLabels.join(', '));
    if (r.notes.length) issues.push(k + ' interne Notiz sichtbar: ' + r.notes.join(', '));
    if (r.hiddenText) issues.push(k + ' versteckter Text: ' + r.hiddenText);
    if (r.textOnlyBlocks.length) issues.push(k + ' Abschnitt > 50 Wörter ohne Bild/Rahmen: ' + r.textOnlyBlocks.join(' | '));
  }
  report.issues = issues;
  fs.writeFileSync(path.join(OUT, 'bericht.json'), JSON.stringify(report, null, 2));
  console.log(JSON.stringify({ seitenGeprueft: Object.keys(report.pages).length, issues, extra: report.extra }, null, 1));
  await b.close();
})();
