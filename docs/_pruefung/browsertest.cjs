/* Server: python -m http.server 4173 im Ordner praxis-final
   Aufruf: node _pruefung/browsertest.cjs <Screenshot-Ordner>
   Benötigt lokal installiertes Node-Playwright mit Chromium. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const BASE = process.env.HM_TEST_BASE || 'http://127.0.0.1:4173/';
const OUT = process.argv[2] || path.join(__dirname, 'screens');
const ROOT = path.join(__dirname, '..');
const LOCALES = {
  de: ['', 'de', 'Bodoni Moda', 'Jost'],
  en: ['en/', 'en', 'Bodoni Moda', 'Jost'],
  fr: ['fr/', 'fr', 'Bodoni Moda', 'Jost'],
  uk: ['uk/', 'uk', 'Playfair Display', 'Jost'],
  ru: ['ru/', 'ru', 'Playfair Display', 'Jost'],
  zh: ['zh/', 'zh-Hans', 'Songti SC', 'PingFang SC'],
};
const SLUGS = fs.readdirSync(ROOT).filter(file => file.endsWith('.html')).sort();
const SCREENSHOTS = new Set(['index.html', 'kontakt.html', 'funktionelle-medizin.html']);
const own = url => url.startsWith(BASE) || /^(data|blob):/.test(url);
const normalized = text => text.replace(/\s+/g, ' ').trim();

async function openPage(context, observed, url) {
  const page = await context.newPage();
  page.on('pageerror', error => observed.push(error.message));
  page.on('console', message => {
    if (message.type() === 'error') observed.push(message.text());
  });
  page.on('request', request => {
    if (!own(request.url())) observed.push('Externe Anfrage: ' + request.url());
    if (/cookie/i.test(Object.keys(request.headers()).join(' '))) observed.push('Cookie gesendet');
    if (request.url().endsWith('.woff2')) page.fontsRequested.add(request.url());
  });
  page.on('requestfailed', request => {
    if (request.failure()?.errorText !== 'net::ERR_ABORTED') {
      observed.push('Fehlgeschlagene Anfrage: ' + request.url());
    }
  });
  page.on('response', response => {
    if (response.status() >= 400) observed.push(response.status() + ' ' + response.url());
    if (response.headers()['set-cookie']) observed.push('Set-Cookie empfangen');
  });
  page.fontsRequested = new Set();
  try {
    const response = await page.goto(url, { waitUntil: 'load' });
    assert.ok(response.ok(), url);
    await page.evaluate(() => document.fonts.ready);
    return page;
  } catch (error) {
    await page.close();
    throw error;
  }
}

async function measure(page) {
  return page.evaluate(() => {
    const { clientWidth, scrollWidth, lang } = document.documentElement;
    const family = element => getComputedStyle(element).fontFamily.split(',')[0].replace(/["']/g, '');
    const main = document.querySelector('main');
    const h1 = main.querySelector('h1');
    // Breite interaktiver Elemente einzeln prüfen, da body overflow-x: clip nutzt.
    const outside = [...document.querySelectorAll('.head-in > *, .head-act > *, main .btn, main h1, footer .lnk')]
      .filter(el => el.checkVisibility() && (el.getBoundingClientRect().right > clientWidth + 1 || el.getBoundingClientRect().left < -1))
      .map(el => el.textContent.trim().slice(0, 60));
    const longHeadings = [...main.querySelectorAll('h1, h2, h3')].filter(el => {
      if (!el.checkVisibility()) return false;
      const lineHeight = parseFloat(getComputedStyle(el).lineHeight);
      return lineHeight > 0 && Math.round(el.getBoundingClientRect().height / lineHeight) > 3;
    }).map(el => el.textContent.trim());
    return {
      lang, title: document.title, heading: h1.textContent.trim(), h1Font: family(h1),
      bodyFont: family(main.querySelector('p') || main), overflow: scrollWidth - clientWidth,
      outside, longHeadings, visible: h1.checkVisibility({ opacityProperty: true }),
      hiddenReveals: [...main.querySelectorAll('[data-reveal]')].filter(el => getComputedStyle(el).clipPath !== 'none').length,
    };
  });
}

async function checkPages(context, width, report) {
  const queue = Object.entries(LOCALES).flatMap(([code, locale]) =>
    SLUGS.map(slug => ({ code, locale, slug })));
  async function worker() {
    for (let item; (item = queue.shift());) {
      const { code, locale: [prefix, lang, h1Font, bodyFont], slug } = item;
      const key = prefix + slug + '@' + width;
      const observed = [];
      let page;
      try {
        page = await openPage(context, observed, BASE + prefix + slug);
        const measured = await measure(page);
        const fonts = [...page.fontsRequested];
        report.pages[key] = { ...measured, fonts };
        assert.equal(measured.lang, lang);
        assert.equal(measured.h1Font, h1Font);
        assert.equal(measured.bodyFont, bodyFont);
        assert.equal(measured.overflow, 0);
        assert.deepEqual(measured.outside, []);
        assert.ok(measured.visible, 'H1 unsichtbar');
        assert.equal(measured.hiddenReveals, 0);
        if (code === 'zh') assert.deepEqual(fonts, [], 'Chinesische Seiten müssen Systemschriften nutzen');
        if (code === 'uk' || code === 'ru') {
          assert.ok(fonts.some(url => url.endsWith('/playfair-display-var-cyr.woff2')));
          assert.ok(fonts.some(url => url.endsWith('/jost-var-cyr.woff2')));
        }
        if (width !== 360 && SCREENSHOTS.has(slug)) {
          await page.screenshot({
            path: path.join(OUT, code, slug.replace('.html', '') + '-' + width + '.png'),
            fullPage: true,
          });
        }
      } catch (error) {
        report.issues.push(key + ': ' + error.message);
      } finally {
        report.issues.push(...observed.map(message => key + ': ' + message));
        if (page) await page.close();
      }
    }
  }
  await Promise.all([worker(), worker()]);
}

async function switchLanguage(context, width, report) {
  for (const [code, [prefix]] of Object.entries(LOCALES)) {
    const target = code === 'de' ? 'uk' : 'de';
    const observed = [];
    const page = await openPage(context, observed, BASE + prefix + 'osteopathie.html');
    try {
      let nav;
      if (width === 390) {
        const menu = page.locator('[data-menu-open]');
        await menu.focus();
        await page.keyboard.press('Enter');
        nav = page.locator('.menu-lang');
      } else {
        const summary = page.locator('[data-lang] summary');
        await summary.focus();
        await page.keyboard.press('Space');
        assert.ok(await page.locator('[data-lang]').evaluate(el => el.open));
        await page.keyboard.press('Escape');
        assert.ok(await summary.evaluate(el => document.activeElement === el));
        await page.keyboard.press('Enter');
        nav = page.locator('.lang-list');
      }
      assert.deepEqual(await nav.locator('a').allTextContents(),
        ['Deutsch', 'English', 'Français', 'Українська', 'Русский', '中文']);
      assert.equal(await nav.locator('[aria-current]').getAttribute('hreflang'), LOCALES[code][1]);
      await nav.locator('a[hreflang="' + LOCALES[target][1] + '"]').focus();
      await page.keyboard.press('Enter');
      await page.waitForURL(BASE + LOCALES[target][0] + 'osteopathie.html');
      assert.equal(await page.locator('html').getAttribute('lang'), LOCALES[target][1]);
      report.extra.switches.push(code + '@' + width);
    } finally {
      await page.close();
      report.issues.push(...observed);
    }
  }
}

async function checkChat(context, report) {
  for (const [code, [prefix, lang]] of Object.entries(LOCALES)) {
    const observed = [];
    const page = await openPage(context, observed, BASE + prefix + 'leistungen.html');
    try {
      assert.equal(await page.locator('script[src$="/chat.js"]').count(), 0);
      assert.equal(await page.locator('.hc').count(), 0);
      let payload;
      await page.route(BASE + 'mock-chat', async route => {
        payload = route.request().postDataJSON();
        await route.fulfill({ json: { reply: 'Lokale Testantwort' } });
      });
      await page.evaluate(() => { window.HM_CONFIG.chatEndpoint = '/mock-chat'; });
      await page.locator('.chat-launch').click();
      await page.locator('.hc-panel').waitFor();
      assert.ok(await page.locator('.hc-start').isDisabled());
      assert.equal(payload, undefined);
      assert.match(await page.locator('.hc-consent').innerText(), /112/);
      assert.equal(await page.locator('.hc-more a').getAttribute('href'), 'datenschutz.html#chat');
      assert.equal(await page.locator('.hc-title').innerText(), await page.evaluate(() => window.HM_LANG.chat_title));
      await page.locator('#hc-ok').check();
      await page.locator('.hc-start').click();
      assert.match(await page.locator('.hc-bot').first().innerText(), /\S/);
      await page.locator('.hc-send').click();
      assert.equal(await page.locator('.hc-err').innerText(), await page.evaluate(() => window.HM_LANG.chat_empty));
      await page.locator('#hc-input').fill('Test');
      await page.locator('#hc-input').dispatchEvent('keydown', { key: 'Enter', isComposing: true });
      assert.equal(payload, undefined);
      assert.equal(await page.locator('#hc-input').inputValue(), 'Test');
      await page.locator('#hc-input').press('Enter');
      await page.getByText('Lokale Testantwort', { exact: false }).waitFor();
      assert.deepEqual(payload, { messages: [{ role: 'user', content: 'Test' }], lang });
      await page.screenshot({ path: path.join(OUT, code, 'chat-390.png') });
      await page.keyboard.press('Escape');
      assert.ok(await page.locator('.hc-panel').isHidden());
      assert.deepEqual(await context.cookies(), []);
      report.extra.chat[code] = payload.lang;
    } finally {
      await page.close();
      report.issues.push(...observed);
    }
  }
}

async function checkChineseWrap(browser, report) {
  const ctx = await browser.newContext({ viewport: { width: 360, height: 844 } });
  const samples = [];
  try {
    for (const width of [360, 390, 1440]) {
      const observed = [];
      const page = await openPage(ctx, observed, BASE + 'zh/integrative-onkologie.html');
      try {
        await page.setViewportSize({ width, height: 844 });
        const h1 = page.locator('h1[data-split]');
        await h1.evaluate(el => {
          if (el.classList.contains('is-shown')) return;
          return new Promise(resolve => {
            const watch = new MutationObserver(() => {
              if (!el.classList.contains('is-shown')) return;
              watch.disconnect();
              resolve();
            });
            watch.observe(el, { attributes: true });
          });
        });
        const state = await h1.evaluate(el => {
          const style = getComputedStyle(el);
          return [el.textContent, el.children.length, Math.round(el.offsetHeight / parseFloat(style.lineHeight))];
        });
        assert.equal(state[1], 0);
        assert.ok(state[2] >= 1);
        samples.push({ width, text: normalized(state[0]), lines: state[2] });
      } finally {
        await page.close();
        report.issues.push(...observed);
      }
    }
    assert.equal(new Set(samples.map(sample => sample.text)).size, 1);
    report.extra.chineseWrap = samples;
  } finally {
    await ctx.close();
  }
}

async function checkWithoutScripts(browser, report) {
  const context = await browser.newContext({ javaScriptEnabled: false, reducedMotion: 'reduce', locale: 'fr-FR' });
  try {
    for (const [code, [prefix, lang]] of Object.entries(LOCALES)) {
      const page = await context.newPage();
      await page.goto(BASE + prefix);
      assert.equal(await page.locator('html').getAttribute('lang'), lang);
      await page.locator('[data-lang] summary').press('Enter');
      assert.equal(await page.locator('.lang-list a:visible').count(), 6);
      await page.goto(BASE + prefix + 'kontakt.html');
      const map = page.locator('.map a[href^="https://www.google.com/maps/"]');
      assert.equal(await map.getAttribute('rel'), 'noopener noreferrer');
      assert.equal(await page.locator('iframe').count(), 0);
      await page.close();
      report.extra.noScripts.push(code);
    }
  } finally {
    await context.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  const report = { pages: {}, issues: [], extra: { switches: [], chat: {}, noScripts: [] } };
  try {
    for (const code of Object.keys(LOCALES)) fs.mkdirSync(path.join(OUT, code), { recursive: true });
    for (const width of [360, 390, 1440]) {
      const context = await browser.newContext({
        viewport: { width, height: width < 600 ? 844 : 900 }, reducedMotion: 'reduce', deviceScaleFactor: 1,
      });
      // Auch bei fehlerhaftem Markup gehen keine Prüfdaten an Dritte.
      await context.route('**/*', route => own(route.request().url()) ? route.continue() : route.abort());
      try {
        await checkPages(context, width, report);
        if (width !== 360) await switchLanguage(context, width, report);
        if (width === 390) await checkChat(context, report);
      } catch (error) {
        report.issues.push(width + ': ' + error.message);
      } finally {
        await context.close();
      }
    }
    await checkChineseWrap(browser, report);
    await checkWithoutScripts(browser, report);
  } catch (error) {
    report.issues.push(error.message);
  } finally {
    fs.writeFileSync(path.join(OUT, 'bericht.json'), JSON.stringify(report, null, 2));
    console.log(JSON.stringify({ cases: Object.keys(report.pages).length, issues: report.issues, extra: report.extra }, null, 2));
    await browser.close();
  }
  process.exitCode = Number(report.issues.length > 0);
})().catch(error => { console.error(error); process.exitCode = 1; });
