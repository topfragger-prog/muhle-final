/* ==========================================================================
   Privatpraxis Dr. med. Hildegard Muhle – Bedienung (ohne Bewegungseffekte)
   Alles hier ist Zugabe: Ohne JavaScript bleibt jede Seite vollständig.
   ========================================================================== */
(function () {
  'use strict';
  var CFG = window.HM_CONFIG || {};

  // Intro-Video: ab dieser Sekunde wird ausgeblendet (danach nur noch Standbild). Hier nachjustieren.
  var INTRO_CUT_AT = 1.5;
  var doc = document;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- Homepage-Intro: Logo-Video (einmal pro Browser-Sitzung, Entscheidung im <head>) ---------- */
  var intro = doc.querySelector('[data-hm-intro]');
  if (intro && doc.documentElement.classList.contains('has-intro')) {
    var introVideo = intro.querySelector('video');
    var introDone = false;
    var introTimer;
    function removeIntro() {
      if (!intro.parentNode) return;
      intro.parentNode.removeChild(intro);
      doc.documentElement.classList.remove('has-intro', 'hm-lock');
    }
    function finishIntro() {
      if (introDone) return;
      introDone = true;
      window.clearTimeout(introTimer);
      doc.documentElement.classList.remove('hm-lock');
      doc.dispatchEvent(new Event('hm:intro-done'));
      intro.classList.add('is-leaving');
      intro.addEventListener('transitionend', function (e) {
        if (e.target === intro && e.propertyName === 'opacity') removeIntro();
      });
      window.setTimeout(removeIntro, 550);
    }
    // Originalgeschwindigkeit; gekuerzt wird nur die Standzeit am Ende
    introVideo.addEventListener('timeupdate', function () {
      if (introVideo.currentTime >= INTRO_CUT_AT) finishIntro();
    });
    // Sicherheits-Timeout: spaetestens nach 2,2 s ausblenden (Video laedt nicht, Autoplay blockiert, 'ended' bleibt aus)
    introTimer = window.setTimeout(finishIntro, 2200);
    introVideo.addEventListener('ended', finishIntro, { once: true });
    introVideo.addEventListener('error', finishIntro, { once: true });
    intro.addEventListener('click', finishIntro);
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') finishIntro(); });
    var introPlayback = introVideo.play();
    if (introPlayback && introPlayback.catch) introPlayback.catch(finishIntro);
  } else if (intro) {
    intro.parentNode.removeChild(intro);
  }

  /* ---------- Kopf: Linie/Fläche nach dem Scrollen, danach kompakt ---------- */
  var head = doc.querySelector('[data-head]');
  var launch = doc.querySelector('.chat-launch');
  function onScroll() {
    var y = window.scrollY || 0;
    if (head) {
      head.classList.toggle('is-solid', y > 24);
      head.classList.toggle('is-compact', y > 160);
    }
    if (launch) launch.classList.toggle('is-scrolled', y > window.innerHeight * 0.6);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- Menü: Panel mit Fokusfalle, Esc, Scroll-Sperre ---------- */
  var openBtn = doc.querySelector('[data-menu-open]');
  var menu = doc.querySelector('[data-menu]');
  var menuTimer = null;
  var FOCUSABLE = 'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])';
  function menuFocusables() {
    return [].filter.call(head.querySelectorAll(FOCUSABLE), function (el) {
      return el.offsetParent !== null && getComputedStyle(el).visibility !== 'hidden';
    });
  }
  function setBackgroundInert(on) {
    [].forEach.call(doc.body.children, function (el) {
      if (el === head || el.tagName === 'SCRIPT' || el.tagName === 'NOSCRIPT') return;
      if (on) el.setAttribute('inert', ''); else el.removeAttribute('inert');
    });
  }
  function setMenu(open) {
    if (!menu || !openBtn) return;
    window.clearTimeout(menuTimer);
    openBtn.setAttribute('aria-expanded', String(open));
    openBtn.querySelector('.menu-label').textContent = open ? 'Schließen' : 'Menü';
    if (open) doc.documentElement.style.setProperty('--sbw', Math.max(0, window.innerWidth - doc.documentElement.clientWidth) + 'px');
    doc.body.classList.toggle('menu-open', open);
    doc.documentElement.classList.toggle('menu-lock', open);
    setBackgroundInert(open);
    if (open) {
      menu.hidden = false;
      void menu.offsetWidth; // Reflow, damit die Einblendung läuft
      menu.classList.add('is-open');
      var first = menu.querySelector('a');
      if (first) first.focus({ preventScroll: true });
    } else {
      menu.classList.remove('is-open');
      var wait = reduce.matches ? 0 : 600;
      if (wait) menuTimer = window.setTimeout(function () { menu.hidden = true; }, wait);
      else menu.hidden = true;
    }
  }
  if (openBtn && menu && head) {
    openBtn.addEventListener('click', function () { setMenu(!menu.classList.contains('is-open')); });
    doc.addEventListener('keydown', function (e) {
      if (menu.hidden || !menu.classList.contains('is-open')) return;
      if (e.key === 'Escape') { setMenu(false); openBtn.focus(); return; }
      if (e.key === 'Tab') {
        var f = menuFocusables();
        if (!f.length) return;
        var firstEl = f[0], lastEl = f[f.length - 1];
        if (e.shiftKey && doc.activeElement === firstEl) { e.preventDefault(); lastEl.focus(); }
        else if (!e.shiftKey && doc.activeElement === lastEl) { e.preventDefault(); firstEl.focus(); }
        else if (!head.contains(doc.activeElement)) { e.preventDefault(); firstEl.focus(); }
      }
    });
    menu.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (a) setMenu(false);
    });
  }

  /* ---------- Hero: zwei Modi + Video-Pause ---------- */
  var hero = doc.querySelector('[data-hero]');
  if (hero) {
    var tabs = [].slice.call(hero.querySelectorAll('[role="tab"]'));
    var panes = [].slice.call(hero.querySelectorAll('.hero-mode'));
    var titles = [].slice.call(hero.querySelectorAll('[data-mode-title]'));
    var phs = [].slice.call(hero.querySelectorAll('[data-mode-ph]'));
    var ctas = [].slice.call(hero.querySelectorAll('[data-mode-cta]'));
    var pauseBtn = hero.querySelector('.hero-pause');
    var switcher = hero.querySelector('.hero-switch');
    var paused = reduce.matches;
    var current = 0;
    try { var saved = sessionStorage.getItem('hm-hero-modus'); if (saved) current = Math.min(tabs.length - 1, parseInt(saved, 10) || 0); } catch (e) {}

    function activeVideo() { var p = panes[current]; return p ? p.querySelector('video') : null; }
    function syncVideos() {
      panes.forEach(function (p, i) {
        var v = p.querySelector('video');
        if (!v) return;
        if (i === current && !paused) { var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); }
        else v.pause();
      });
      if (pauseBtn) {
        var hasVideo = !!activeVideo();
        pauseBtn.hidden = !hasVideo || reduce.matches;
        pauseBtn.setAttribute('aria-pressed', String(paused));
        pauseBtn.querySelector('span').textContent = paused ? 'Video abspielen' : 'Video anhalten';
        pauseBtn.querySelector('.i-pause').style.display = paused ? 'none' : '';
        pauseBtn.querySelector('.i-play').style.display = paused ? '' : 'none';
      }
    }
    function select(i, focus) {
      current = i;
      tabs.forEach(function (t, k) {
        var on = k === i;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        if (on && focus) t.focus();
      });
      panes.forEach(function (p, k) { p.classList.toggle('is-on', k === i); });
      titles.forEach(function (t, k) { t.hidden = k !== i; });
      ctas.forEach(function (t, k) { t.hidden = k !== i; });
      phs.forEach(function (t, k) { t.hidden = k !== i; });
      var panel = hero.querySelector('[role="tabpanel"]');
      if (panel && tabs[i]) panel.setAttribute('aria-labelledby', tabs[i].id);
      try { sessionStorage.setItem('hm-hero-modus', String(i)); } catch (e) {}
      syncVideos();
      doc.dispatchEvent(new CustomEvent('hm:hero-mode', { detail: i }));
    }
    if (switcher && tabs.length) {
      switcher.hidden = false;
      tabs.forEach(function (t, i) {
        t.addEventListener('click', function () { select(i, false); });
        t.addEventListener('keydown', function (e) {
          var n = null;
          if (e.key === 'ArrowRight') n = (i + 1) % tabs.length;
          if (e.key === 'ArrowLeft') n = (i - 1 + tabs.length) % tabs.length;
          if (e.key === 'Home') n = 0;
          if (e.key === 'End') n = tabs.length - 1;
          if (n !== null) { e.preventDefault(); select(n, true); }
        });
      });
    }
    if (pauseBtn) {
      pauseBtn.addEventListener('click', function () { paused = !paused; syncVideos(); });
    }
    reduce.addEventListener && reduce.addEventListener('change', function (e) { paused = e.matches; syncVideos(); });
    // Video, das nicht laden kann, zeigt sein Standbild (poster) – Pause-Knopf weg
    panes.forEach(function (p) {
      var v = p.querySelector('video');
      if (v) v.addEventListener('error', function () { if (pauseBtn) pauseBtn.hidden = true; }, true);
    });
    select(current, false);
  }

  /* ---------- Termin-Knöpfe: Ziel aus der Konfiguration ---------- */
  if (CFG.booking === 'extern' && CFG.bookingUrl) {
    [].forEach.call(doc.querySelectorAll('[data-booking]'), function (a) {
      a.href = CFG.bookingUrl;
      a.target = '_blank';
      a.rel = 'noopener';
    });
  } else if (CFG.booking === 'chat' && CFG.chatActive) {
    [].forEach.call(doc.querySelectorAll('[data-booking]'), function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); openChat(a); });
    });
  }

  /* ---------- Google Maps: Zwei-Klick ---------- */
  [].forEach.call(doc.querySelectorAll('[data-map]'), function (box) {
    var b = box.querySelector('[data-map-load]');
    if (!b) return;
    b.hidden = false;
    b.addEventListener('click', function () {
      var f = doc.createElement('iframe');
      f.src = 'https://www.google.com/maps?q=' + encodeURIComponent(box.getAttribute('data-map')) + '&output=embed';
      f.title = 'Karte: ' + box.getAttribute('data-map');
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      box.querySelector('.map-c').remove();
      box.appendChild(f);
      f.focus();
    });
  });

  /* ---------- Praxis-Assistent: lädt erst beim Öffnen ---------- */
  var chatLoading = null;
  function loadChat() {
    if (window.HMChat) return Promise.resolve(window.HMChat);
    if (chatLoading) return chatLoading;
    chatLoading = new Promise(function (resolve, reject) {
      var css = doc.createElement('link');
      css.rel = 'stylesheet'; css.href = 'assets/css/chat.css';
      doc.head.appendChild(css);
      var s = doc.createElement('script');
      s.src = 'assets/js/chat.js';
      s.onload = function () { resolve(window.HMChat); };
      s.onerror = function () { chatLoading = null; reject(new Error('chat.js')); };
      doc.body.appendChild(s);
    });
    return chatLoading;
  }
  function openChat(trigger) {
    loadChat().then(function (chat) { chat.open(trigger); }).catch(function () {
      window.location.href = 'kontakt.html#termin';
    });
  }
  window.HMOpenChat = openChat;
  [].forEach.call(doc.querySelectorAll('[data-chat-open]'), function (b) {
    b.addEventListener('click', function () { openChat(b); });
  });

  /* Starter weicht dem Fuß aus, damit nichts überdeckt wird */
  var foot = doc.querySelector('[data-foot]');
  if (launch && foot && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { launch.classList.toggle('is-docked', e.isIntersecting); });
    }, { rootMargin: '0px 0px -40px 0px' }).observe(foot);
  }
})();
