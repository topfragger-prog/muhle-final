/* Prüft eine laufende Website im Browser.
   Aufruf:  npm run pruefung                     (http://localhost:3000, ohne Umgebungsvariablen gebaut)
            BASIS=http://localhost:4200 AKTIV=1 npm run pruefung   (mit Formular und Chat gebaut)
   Bei AKTIV=1 werden Formular und Chat im Browser abgefangen. Es geht nichts an echte Empfänger. */
const { chromium } = require('playwright');
const BASIS = process.env.BASIS || 'http://localhost:3000';
const AKTIV = !!process.env.AKTIV;
const SPRACHEN = ['de', 'en', 'fr', 'uk', 'ru', 'zh'];
const SEITEN = ['', 'longevity', 'orthopaedie', 'funktionelle-medizin', 'leistungen', 'ueber-mich', 'flugmedizin', 'kontakt', 'impressum', 'datenschutz'];
const pfad = (l, s) => '/' + [l === 'de' ? '' : l, s].filter(Boolean).join('/');
const NUR = process.argv.slice(2); // z. B. node pruefung/pruefung.cjs seiten menue
const will = (n) => !NUR.length || NUR.includes(n);
const fehler = []; let gut = 0;
const ist = (ok, was) => { if (ok) gut++; else { fehler.push(was); console.log('  FEHLER  ' + was); } };

/** Führt Aufgaben mit höchstens n gleichzeitig aus. */
async function parallel(n, liste, tu) { const l = [...liste]; await Promise.all(Array.from({ length: n }, async () => { while (l.length) await tu(l.shift()); })); }

async function main() {
  const b = await chromium.launch();
  const kontext = async (o = {}) => { const c = await b.newContext({ viewport: { width: 1440, height: 900 }, ...o }); c.setDefaultTimeout(8000); return c; };
  const links = new Set(); const anker = [];

  // 1. Jede Seite in jeder Sprache: Status, Überlauf, Meldungen, fremde Verbindungen, Cookies, hreflang, Links
  const alle = SPRACHEN.flatMap((l) => SEITEN.map((s) => [l, s]));
  await parallel(5, will('seiten') ? alle : [], async ([l, s]) => {
    const p = pfad(l, s); const c = await kontext({ viewport: { width: 390, height: 844 } }); const seite = await c.newPage();
    seite.on('request', (r) => { if (!r.url().startsWith(BASIS) && !/^(data|blob):/.test(r.url())) ist(false, `${p}: fremde Verbindung ${r.url()}`); });
    seite.on('console', (m) => m.type() === 'error' && ist(false, `${p}: Konsole ${m.text().slice(0, 160)}`));
    seite.on('pageerror', (e) => ist(false, `${p}: Skriptfehler ${e.message.slice(0, 160)}`));
    const r = await seite.goto(BASIS + p, { waitUntil: 'load' }); ist(r.status() === 200, `${p}: Status ${r.status()}`);
    for (const w of [320, 390, 768, 1024, 1440]) {
      await seite.setViewportSize({ width: w, height: 844 }); await seite.waitForTimeout(80);
      const zu = await seite.evaluate(() => {
        const W = document.documentElement.clientWidth;
        const raus = [...document.querySelectorAll('h1,h2,h3,h4,p,a,button,dd,li,label')].filter((e) => {
          if (e.closest('.nur-vorlesen,[aria-hidden=true],[hidden],.sprung')) return false;
          const q = e.getBoundingClientRect(); return q.width && (q.right > W + 1 || q.left < -1 || e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline');
        }).filter((e) => !e.className.includes?.('nur-vorlesen') && !e.className.includes?.('sprung')).map((e) => `${e.tagName} "${e.textContent.trim().slice(0, 40)}"`);
        const leiste = document.querySelector('header nav'); const t = [...leiste.children].slice(1).map((x) => x.getBoundingClientRect()).filter((x) => x.width);
        const eng = t.some((x, i) => i && x.left - t[i - 1].right < 8);
        return { breit: document.documentElement.scrollWidth > W, raus: raus.slice(0, 3), eng };
      });
      ist(!zu.breit, `${p} ${w}px: Seite breiter als das Fenster`); ist(!zu.raus.length, `${p} ${w}px: Überstand ${zu.raus.join(' | ')}`); ist(!zu.eng, `${p} ${w}px: Kopfleiste zu eng`);
    }
    const d = await seite.evaluate(() => ({
      lang: document.documentElement.lang, h1: document.querySelectorAll('h1').length, titel: document.title, text: document.querySelector('meta[name=description]')?.content,
      kanon: document.querySelector('link[rel=canonical]')?.getAttribute('href'), alt: [...document.querySelectorAll('link[rel=alternate][hreflang]')].map((x) => x.hreflang),
      links: [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')), ids: [...document.querySelectorAll('[id]')].map((x) => x.id),
      klein: [...document.querySelectorAll('main p,main li,main a,main dd,footer a,footer p')].filter((e) => parseFloat(getComputedStyle(e).fontSize) < 17).length,
      speicher: localStorage.length + sessionStorage.length,
    }));
    ist(d.h1 === 1, `${p}: ${d.h1} h1`); ist(d.titel && d.text, `${p}: Titel oder Beschreibung fehlt`); ist(d.lang === (l === 'zh' ? 'zh-Hans' : l), `${p}: lang ${d.lang}`);
    ist(d.alt.length === 7, `${p}: hreflang ${d.alt.length}`); ist(d.kanon && new URL(d.kanon).pathname === p, `${p}: canonical ${d.kanon}`);
    ist(!d.klein, `${p}: ${d.klein} Texte unter 17 px`); ist(new Set(d.ids).size === d.ids.length, `${p}: doppelte id`);
    ist(!(await c.cookies()).length && !d.speicher, `${p}: Cookies oder Speicher`);
    d.links.forEach((h) => { if (h.startsWith('#')) ist(h === '#' ? false : d.ids.includes(h.slice(1)), `${p}: Anker ${h}`); else if (h.startsWith('/')) { links.add(h.split('#')[0]); if (h.includes('#')) anker.push([p, h]); } else ist(/^(https:|tel:|mailto:)/.test(h), `${p}: Link ${h}`); });
    await c.close();
  });
  console.log(`Seiten geprüft: ${alle.length}, interne Ziele: ${links.size}`);

  if (will('seiten')) {
  // 2. Ziele, Weiterleitungen, Dateien, 404
  const html = {};
  await parallel(8, links, async (h) => { const r = await fetch(BASIS + h); ist(r.status === 200, `Ziel ${h}: ${r.status}`); if (r.headers.get('content-type')?.includes('html')) html[h] = await r.text(); });
  for (const [von, h] of anker) { const [z, a] = h.split('#'); if (!html[z]?.includes(`id="${a}"`)) ist(false, `${von}: Anker ${h} fehlt`); else gut++; }
  for (const [von, nach] of [['/index.html', '/'], ['/longevity.html', '/longevity'], ['/de/kontakt', '/kontakt'], ['/osteopathie.html', '/leistungen']]) { const r = await fetch(BASIS + von, { redirect: 'manual' }); ist([301, 308].includes(r.status) && new URL(r.headers.get('location'), BASIS).pathname === nach, `Weiterleitung ${von}`); }
  for (const z of ['/sitemap.xml', '/robots.txt']) ist((await fetch(BASIS + z)).status === 200, z);
  ist(((await (await fetch(BASIS + '/sitemap.xml')).text()).match(/<loc>/g) || []).length === 60, 'Sitemap hat nicht 60 Adressen');
  for (const [z, w] of [['/gibt-es-nicht', 'de'], ['/fr/inconnu', 'fr']]) { const c = await kontext(); const q = await c.newPage(); const r = await q.goto(BASIS + z); await q.waitForTimeout(300); ist(r.status() === 404, `404 ${z}: ${r.status()}`); ist((await q.locator('html').getAttribute('lang')) === w, `404 ${z}: Sprache`); ist(await q.locator('a').count() > 0, `404 ${z}: kein Ausweg`); await c.close(); }

  }

  const teile = {
    async menue() {
      const c = await kontext(); const s = await c.newPage(); await s.goto(BASIS + '/'); await s.waitForTimeout(400);
      await s.keyboard.press('Tab'); ist(await s.evaluate(() => document.activeElement.classList.contains('sprung')), 'Sprunglink ist nicht das erste Ziel');
      const k = s.locator('button[aria-controls=menue]'); await k.focus(); await s.keyboard.press('Enter'); await s.locator('#menue').waitFor();
      ist((await k.getAttribute('aria-expanded')) === 'true', 'Menü: aria-expanded');
      const aus = []; for (let i = 0; i < 40; i++) { await s.keyboard.press('Tab'); if (!(await s.evaluate(() => !!document.activeElement.closest('header')))) aus.push(i); }
      ist(!aus.length, 'Menü: Fokus verlässt das Menü'); await s.keyboard.press('Shift+Tab'); ist(await s.evaluate(() => !!document.activeElement.closest('header')), 'Menü: Fokusfalle rückwärts');
      await s.keyboard.press('Escape'); await s.locator('#menue').waitFor({ state: 'detached' }); ist(await k.evaluate((e) => e === document.activeElement), 'Menü: Fokus nach Esc');
      await k.click(); await s.locator('#menue a[hreflang=fr]').click(); await s.waitForURL('**/fr'); ist((await s.locator('html').getAttribute('lang')) === 'fr', 'Sprachwechsel');
      await k.click(); await s.locator('#menue a[href="/fr/orthopaedie"]').click(); await s.waitForURL('**/fr/orthopaedie'); await s.locator('#menue').waitFor({ state: 'detached' });
      await k.click(); await s.locator('#menue a[hreflang="zh-Hans"]').click(); await s.waitForURL('**/zh/orthopaedie'); gut++; await c.close();
    },
    async tastatur() {
      const c = await kontext(); const s = await c.newPage(); await s.goto(BASIS + '/'); await s.addStyleTag({ content: 'html{scroll-behavior:auto!important}' }); await s.waitForTimeout(2500); let n = 0, ohne = 0, verdeckt = 0; const namen = [];
      for (; n < 90; n++) { await s.keyboard.press('Tab'); await s.waitForTimeout(25); const f = await s.evaluate(() => { const e = document.activeElement; if (e === document.body) return null; const g = getComputedStyle(e); const r = e.getBoundingClientRect(); return { name: (e.getAttribute('aria-label') || e.textContent).trim().slice(0, 30), ring: g.outlineStyle !== 'none' && parseFloat(g.outlineWidth) >= 2, da: r.width > 0 && r.bottom > 0 && r.top < innerHeight }; }); if (!f) break; namen.push(f.name); if (!f.ring) ohne++; if (!f.da) verdeckt++; }
      ist(n > 25 && n < 90, `Tastatur: ${n} Halte`); ist(!ohne, `Tastatur: ${ohne} ohne sichtbaren Rahmen`); ist(verdeckt <= 1, `Tastatur: ${verdeckt} außerhalb des Fensters (${namen})`);
      await s.goto(BASIS + '/leistungen'); await s.waitForTimeout(800); const l = s.locator('main button[aria-expanded]').first(); await l.focus(); await s.keyboard.press('Enter'); ist((await l.getAttribute('aria-expanded')) === 'true', 'Leistung per Tastatur öffnen'); await c.close();
    },
    async video() {
      for (const [w, h, art] of [[1440, 900, ''], [390, 844, '-hoch']]) {
        const c = await kontext({ viewport: { width: w, height: h } }); const s = await c.newPage(); await s.goto(BASIS + '/'); await s.addStyleTag({ content: 'html{scroll-behavior:auto!important}' }); await s.waitForFunction(() => { const v = document.querySelector('video'); return v && !v.paused && v.readyState > 2; });
        ist((await s.locator('video').first().getAttribute('src')) === `/film/hero${art}.mp4`, `Film ${w}: Fassung`); ist(await s.locator('video').first().evaluate((x) => x.muted && x.loop && x.playsInline && !x.controls), 'Film: stumm und Schleife');
        const knopf = s.locator('header button[aria-label*="ideo"]'); await knopf.click(); ist(await s.evaluate(() => [...document.querySelectorAll('video')].every((v) => v.paused)), 'Film: Pause-Knopf'); await knopf.click();
        // Sequenz vorwärts und rückwärts: Es läuft der richtige Film und genau ein Text ist zu sehen
        const lies = async (anteil) => { await s.evaluate((a) => { const e = document.getElementById('schwerpunkte'); scrollTo(0, e.offsetTop + (e.offsetHeight - innerHeight) * a); }, anteil); await s.waitForTimeout(900); return s.evaluate(() => ({ text: [...document.querySelectorAll('#schwerpunkte h2')].filter((x) => +getComputedStyle(x.parentElement).opacity > 0.9).map((x) => x.textContent).join(), film: [...document.querySelectorAll('#schwerpunkte video')].filter((v) => !v.paused).map((v) => v.getAttribute('src')).join() })); };
        for (const [a, text, film] of [[0.16, 'Longevity', 'longevity'], [0.5, 'Orthopädie', 'orthopaedie'], [0.84, 'Funktionelle Medizin', 'funktionell'], [0.5, 'Orthopädie', 'orthopaedie'], [0.16, 'Longevity', 'longevity']]) { const x = await lies(a); ist(x.text === text && x.film === `/film/${film}${art}.mp4`, `Sequenz ${w} bei ${a}: ${x.text} / ${x.film}`); }
        await c.close();
      }
    },
    async knapp() {
      // Startseite: Überschriften höchstens 4 Wörter, Sätze höchstens 8, keine Listen mit Text, kein Formular, keine FAQ
      const c = await kontext(); const s = await c.newPage();
      for (const l of SPRACHEN) { await s.goto(BASIS + pfad(l, '')); const x = await s.evaluate(() => { const w = (e) => e.textContent.trim().split(/\s+/).length; return { h: [...document.querySelectorAll('main :is(h1,h2)')].filter((e) => w(e) > 4).map((e) => e.textContent), p: [...document.querySelectorAll('main p')].filter((e) => w(e) > 8).map((e) => e.textContent), rest: document.querySelectorAll('main :is(form,details,input,h3)').length }; }); ist(!x.h.length && !x.p.length && !x.rest, `Startseite ${l} zu lang: ${JSON.stringify(x)}`); }
      await c.close();
    },
    async ruhig() {
      const c = await kontext({ reducedMotion: 'reduce' }); const s = await c.newPage(); await s.goto(BASIS + '/'); await s.waitForTimeout(1500);
      ist(!(await s.locator('video').count()), 'Reduzierte Bewegung: Film geladen'); const u = await s.evaluate(() => [...document.querySelectorAll('main :is(h1,h2,p)')].map((x) => { let o = 1; for (let e = x; e; e = e.parentElement) o *= +getComputedStyle(e).opacity; return o; })); ist(u.length === 12 && u.every((o) => o === 1), `Reduzierte Bewegung: Texte sichtbar ${u}`); await c.close();
    },
    async ohneSkript() {
      const c = await kontext({ javaScriptEnabled: false }); const s = await c.newPage();
      for (const z of ['/', '/longevity', '/ru/leistungen']) { await s.goto(BASIS + z); const t = await s.locator('main :is(h1,h2,h3,h4,p):not(.nur-vorlesen)').evaluateAll((l) => l.filter((x) => { if (x.closest('details:not([open])') || /ziel/i.test(x.className)) return false; for (let e = x; e; e = e.parentElement) { const g = getComputedStyle(e); if (+g.opacity < 1 || g.display === 'none' || g.visibility === 'hidden') return true; } return false; }).map((x) => x.textContent.slice(0, 40))).catch(() => ['?']); ist(!t.length, `Ohne JavaScript ${z}: unsichtbar ${t.slice(0, 4)}`); }
      await c.close();
    },
    async faq() { const c = await kontext(); const s = await c.newPage(); for (const z of ['/longevity', '/orthopaedie', '/funktionelle-medizin']) { await s.goto(BASIS + z); const n = await s.locator('details').count(); ist(n > 0 && n <= 5, `FAQ ${z}: ${n}`); await s.locator('summary').first().click(); ist(await s.locator('details').first().evaluate((d) => d.open), `FAQ ${z} öffnet`); } await c.close(); },
    async chat() {
      for (const [w, h] of [[390, 844], [1440, 900]]) {
        const c = await kontext({ viewport: { width: w, height: h } }); const s = await c.newPage(); const gesendet = [];
        await s.route('**/chat', async (r) => { if (r.request().method() === 'OPTIONS') return r.fulfill({ status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*' } }); gesendet.push(r.request().postDataJSON()); await r.fulfill({ status: gesendet.length > 1 ? 500 : 200, headers: { 'Access-Control-Allow-Origin': '*' }, json: { reply: 'Probeantwort' } }); });
        await s.goto(BASIS + '/en/kontakt'); await s.waitForTimeout(500); await s.locator('[data-chat] button').first().click({ force: true }); const d = s.locator('[role=dialog]'); await d.waitFor(); await s.waitForTimeout(500);
        ist(await d.locator('button[disabled]').count() === 1, 'Chat: Start ohne Zustimmung möglich'); await d.locator('input[type=checkbox]').check(); await d.locator('button:not([aria-label])').click(); await d.locator('textarea').fill('Hello'); await s.keyboard.press('Enter');
        if (AKTIV) {
          await d.getByText('Probeantwort').waitFor(); const g = gesendet[0]; ist(g.lang === 'en' && g.messages.length === 1 && g.messages[0].role === 'user' && g.messages[0].content === 'Hello', `Chat: Anfrage ${JSON.stringify(g)}`);
          await d.locator('textarea').fill('Again'); await s.keyboard.press('Enter'); await d.locator('a[href^="tel:07"],a[href^="tel:+49"]').first().waitFor(); ist(gesendet[1].messages.length === 3, 'Chat: Verlauf wird mitgesendet');
        } else { await d.locator('a[href="/en/kontakt#formular"]').waitFor(); ist(await d.locator('a[href^="tel:"]').count() >= 2, 'Chat ohne Endpunkt: Telefon'); ist(!gesendet.length, 'Chat ohne Endpunkt sendet'); }
        const r = await d.boundingBox(); ist(r.x >= 0 && r.y >= 0 && r.x + r.width <= w && r.y + r.height <= h, `Chat ${w}: Fenster ragt hinaus`); if (w === 390) ist(r.width > 340 && r.height > 650, `Chat mobil zu klein ${r.width}x${r.height}`);
        await s.keyboard.press('Escape'); await d.waitFor({ state: 'detached' }); await s.waitForTimeout(150); ist(await s.evaluate(() => !!document.activeElement.closest('[data-chat]')), 'Chat: Fokus nach Esc'); await c.close();
      }
    },
    async kugel() {
      const c = await kontext({ viewport: { width: 390, height: 844 } }); const s = await c.newPage(); let zu = 0;
      for (const z of ['/', '/kontakt', '/leistungen', '/ru/orthopaedie']) { await s.goto(BASIS + z); await s.waitForTimeout(1500); const H = await s.evaluate(() => document.documentElement.scrollHeight);
        for (let y = 0; y < H; y += 420) { await s.evaluate((t) => scrollTo({ top: t, behavior: 'instant' }), y); await s.waitForTimeout(260);
          zu += await s.evaluate(() => { const k = document.querySelector('[data-chat] button'); if (k.hasAttribute('data-weicht')) return 0; const r = k.getBoundingClientRect(); return [...document.querySelectorAll('main a,main button,main input,main textarea,main summary,footer a')].some((e) => { const q = e.getBoundingClientRect(); return q.width && Math.min(q.right, r.right) - Math.max(q.left, r.left) > 6 && Math.min(q.bottom, r.bottom) - Math.max(q.top, r.top) > 6; }) ? 1 : 0; }); } }
      ist(!zu, `Chatkugel verdeckt ${zu}-mal ein Bedienelement`); await c.close();
    },
    async formular() {
      const c = await kontext(); const s = await c.newPage(); await s.goto(BASIS + '/kontakt'); await s.waitForTimeout(600); const f = s.locator('#formular form');
      if (!AKTIV) { ist(!(await f.count()), 'Formular ohne Zugangsdaten sichtbar'); ist(await s.locator('#formular a[href^="tel:"]').count() === 1, 'Formular aus: Telefon'); const r = await fetch(BASIS + '/api/kontakt', { method: 'POST', headers: { Accept: 'application/json' }, body: new URLSearchParams({ name: 'Test', kontakt: 'test@example.org', anliegen: 'Rückruf bitte', einwilligung: 'ja' }) }); ist(r.status === 503, `Formular aus: Status ${r.status}`); return c.close(); }
      await s.route('**/api/kontakt', (r) => r.fulfill({ json: { ok: true } })); await f.evaluate((x) => { x.noValidate = true; }); await f.locator('button[type=submit]').click(); ist(await f.locator('[aria-invalid=true]').count() === 4, 'Formular: Fehlerhinweise'); ist(await s.evaluate(() => document.activeElement.name) === 'name', 'Formular: Fokus auf erstem Fehler');
      await f.locator('[name=name]').fill('Probe'); await f.locator('[name=kontakt]').fill('test@example.org'); await f.locator('[name=anliegen]').fill('Bitte um Rückruf'); await f.locator('[name=einwilligung]').check(); await f.locator('button[type=submit]').click(); await s.locator('#formular [role=status]').waitFor(); gut++; await c.close();
    },
  };
  await parallel(3, Object.entries(teile).filter(([n]) => will(n)), async ([n, t]) => { try { await t(); console.log(`${n}: durchlaufen`); } catch (e) { ist(false, `${n}: ${e.message.split('\n')[0]}`); } });
  await b.close(); console.log(`\n${gut} Prüfungen bestanden, ${fehler.length} Fehler`); process.exit(fehler.length ? 1 : 0);
}
main().catch((e) => { console.error(e); process.exit(1); });
