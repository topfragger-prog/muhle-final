/* ==========================================================================
   Bewegung – GSAP 3.13 + ScrollTrigger (+ SplitText, MotionPath)
   Regeln: nur transform/opacity/clip-path/filter, eigene Kurven,
   alles nur bei prefers-reduced-motion: no-preference (gsap.matchMedia),
   Text wird nie dauerhaft versteckt (CSS-Selbstheilung nach 1,4 s).
   ========================================================================== */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;

  function reveal(el) { el.classList.add('is-in'); el.style.clipPath = ''; el.style.filter = ''; el.style.opacity = ''; }
  function healAll() {
    [].forEach.call(doc.querySelectorAll('[data-split], [data-hero-in]'), function (el) { el.classList.add('is-shown'); el.style.opacity = ''; });
    [].forEach.call(doc.querySelectorAll('[data-reveal]'), reveal);
  }
  if (!window.gsap || !window.ScrollTrigger) { healAll(); return; }

  var gsap = window.gsap, ST = window.ScrollTrigger;
  var plugins = [ST];
  if (window.SplitText) plugins.push(window.SplitText);
  if (window.MotionPathPlugin) plugins.push(window.MotionPathPlugin);
  gsap.registerPlugin.apply(gsap, plugins);

  /* Eigene Kurven als cubic-bezier (kein ease-in-out) */
  function bezier(x1, y1, x2, y2) {
    function a(p1, p2) { return 1 - 3 * p2 + 3 * p1; }
    function b(p1, p2) { return 3 * p2 - 6 * p1; }
    function c(p1) { return 3 * p1; }
    function calc(t, p1, p2) { return ((a(p1, p2) * t + b(p1, p2)) * t + c(p1)) * t; }
    function slope(t, p1, p2) { return 3 * a(p1, p2) * t * t + 2 * b(p1, p2) * t + c(p1); }
    function tForX(x) {
      var t = x;
      for (var i = 0; i < 8; i++) { var s = slope(t, x1, x2); if (s === 0) break; t -= (calc(t, x1, x2) - x) / s; }
      return Math.min(1, Math.max(0, t));
    }
    return function (x) { return x <= 0 ? 0 : x >= 1 ? 1 : calc(tForX(x), y1, y2); };
  }
  var EASE_OUT = bezier(.22, 1, .36, 1);
  var EASE_REVEAL = bezier(.65, .05, .2, 1);

  // Bei Logo-Intro (1x pro Sitzung): Animationen anhalten, bis das Intro endet oder uebersprungen wird
  var introDelay = 0;
  if (root.classList.contains('has-intro') && window.gsap) {
    introDelay = 0.15;
    gsap.globalTimeline.pause();
    var resumeMotion = function () { gsap.globalTimeline.resume(); };
    doc.addEventListener('hm:intro-done', resumeMotion, { once: true });
    window.setTimeout(resumeMotion, 4500);
  }

  window.addEventListener('error', healAll);

  var mm = gsap.matchMedia();
  mm.add({ ok: '(prefers-reduced-motion: no-preference)', reduce: '(prefers-reduced-motion: reduce)' }, function (ctx) {
    if (ctx.conditions.reduce) { healAll(); return; }
    root.classList.add('motion-ready');

    /* ---------- Startseite: Hero gemeinsam einblenden ---------- */
    var heroIn = doc.querySelector('[data-hero-in]');
    if (heroIn) {
      gsap.fromTo(heroIn, { autoAlpha: 0, y: 18 }, {
        autoAlpha: 1, y: 0, duration: 0.6, delay: introDelay, ease: EASE_OUT,
        onStart: function () { heroIn.classList.add('is-shown'); }
      });
      doc.addEventListener('hm:hero-mode', function () {
        var t = heroIn.querySelectorAll('[data-mode-title]:not([hidden]), [data-mode-cta]:not([hidden])');
        if (t.length) gsap.fromTo(t, { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: 0.45, ease: EASE_OUT, clearProps: 'opacity,visibility,transform' });
      });
    }

    /* ---------- Unterseiten: H1 zeilenweise aus der Maske ---------- */
    var h1 = doc.querySelector('[data-split]');
    if (h1 && window.SplitText) {
      var original = h1.textContent.replace(/\s+/g, ' ').trim();
      var companions = h1.parentNode.querySelectorAll('.lede, .phero-cta, .classes, .trust');
      window.SplitText.create(h1, {
        type: 'lines,words', mask: 'lines', linesClass: 'ln', autoSplit: true, aria: 'auto',
        onSplit: function (self) {
          h1.classList.add('is-shown');
          // Leerzeichen-Prüfung (alter Fehler „undsicher“): bei Abweichung zurück zum Original
          if (h1.textContent.replace(/\s+/g, ' ').trim() !== original) { self.revert(); return null; }
          var tl = gsap.timeline({ delay: introDelay });
          tl.from(self.lines, { yPercent: 105, duration: 0.6, ease: EASE_OUT, stagger: 0.06 }, 0);
          if (companions.length) tl.from(companions, { autoAlpha: 0, y: 12, duration: 0.5, ease: EASE_OUT }, 0.05);
          return tl;
        }
      });
    } else if (h1) { h1.classList.add('is-shown'); }

    /* ---------- Bild-Aufdeckungen, reihum, einmalig ---------- */
    var FROM = {
      'curtain': { clipPath: 'inset(0% 50% 0% 50%)' },
      'rise':    { clipPath: 'inset(100% 0% 0% 0%)' },
      'wipe-l':  { clipPath: 'inset(0% 100% 0% 0%)' },
      'wipe-r':  { clipPath: 'inset(0% 0% 0% 100%)' },
      'focus':   { filter: 'blur(12px)', opacity: 0.35 }
    };
    gsap.utils.toArray('[data-reveal]').forEach(function (el) {
      // Storytelling auf breiten Bildschirmen: die Bühne übernimmt, die Kapitelbilder bleiben ausgeblendet
      if (el.closest('.story-chap-img') && window.matchMedia('(min-width: 64rem)').matches) return;
      var kind = el.getAttribute('data-reveal');
      var from = FROM[kind] || FROM.rise;
      var to = kind === 'focus' ? { filter: 'blur(0px)', opacity: 1 } : { clipPath: 'inset(0% 0% 0% 0%)' };
      var media = el.querySelector('img, .ph');
      var tl = gsap.timeline({
        scrollTrigger: { trigger: el, start: 'top 88%', once: true },
        onComplete: function () { reveal(el); }
      });
      tl.fromTo(el, from, Object.assign({ duration: 0.9, ease: EASE_REVEAL }, to), 0);
      if (media && kind !== 'focus') tl.fromTo(media, { scale: 1.06 }, { scale: 1, duration: 1.1, ease: EASE_OUT, clearProps: 'transform' }, 0);
    });

    /* ---------- Flugmedizin ---------- */
    if (doc.body.classList.contains('p-flugmedizin') && window.MotionPathPlugin) flight();

    // Selbstheilung: was nach 4 s im Bild steht, muss sichtbar sein
    var healTimer = setTimeout(function () {
      [].forEach.call(doc.querySelectorAll('[data-reveal]:not(.is-in)'), function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight && r.bottom > 0) { gsap.set(el, { clearProps: 'clipPath,filter,opacity' }); reveal(el); }
      });
    }, 4000);

    return function () { clearTimeout(healTimer); healAll(); };
  });

  /* ---------- Storytelling: gepinnte Bildbühne, Bilder blenden beim Scrollen über ----------
     Nur ab 64rem und ohne reduzierte Bewegung. Sonst bleiben die Kapitel einfach untereinander
     (Reveals der Kapitelbilder laufen über das allgemeine [data-reveal]). Text wird nie angefasst. */
  var story = doc.querySelector('[data-story]');
  if (story) {
    gsap.matchMedia().add('(min-width: 64rem) and (prefers-reduced-motion: no-preference)', function () {
      var figs = gsap.utils.toArray('[data-story-img]', story);
      var chaps = gsap.utils.toArray('[data-story-chap]', story);
      if (figs.length < 2 || figs.length !== chaps.length) return;
      var line = story.querySelector('[data-story-line]');
      var count = story.querySelector('[data-story-count]');
      var cur = 0;
      root.classList.add('story-on');
      gsap.set(figs, { autoAlpha: 0, scale: 1.06 });
      gsap.set(figs[0], { autoAlpha: 1, scale: 1 });
      function show(i) {
        if (i === cur) return;
        gsap.to(figs[cur], { autoAlpha: 0, duration: 0.7, ease: 'none', overwrite: 'auto' });
        gsap.fromTo(figs[i], { autoAlpha: 0, scale: 1.06 }, { autoAlpha: 1, scale: 1, duration: 1.1, ease: EASE_OUT, overwrite: 'auto' });
        cur = i;
        if (count) count.textContent = (i + 1) + ' / ' + figs.length;
      }
      chaps.forEach(function (chap, i) {
        ST.create({
          trigger: chap, start: 'top 60%', end: 'bottom 60%',
          onToggle: function (self) { if (self.isActive) show(i); }
        });
      });
      if (line) {
        gsap.to(line, { scaleX: 1, ease: 'none',
          scrollTrigger: { trigger: story.querySelector('.story-chaps'), start: 'top 60%', end: 'bottom 60%', scrub: true } });
      }
      // Ganz nach oben gescrollt: wieder das erste Bild
      ST.create({ trigger: story, start: 'top 80%', onLeaveBack: function () { show(0); } });
      return function () {
        root.classList.remove('story-on');
        if (count) count.textContent = '1 / ' + figs.length;
      };
    });
    ['resize', 'orientationchange'].forEach(function (ev) {
      window.addEventListener(ev, function () { window.setTimeout(function () { ST.refresh(); }, ev === 'resize' ? 150 : 400); });
    });
  }

  function flight() {
    /* 1) Hero: Kondensstreifen zeichnet sich, Flugzeug folgt dem Bogen */
    var trail = doc.querySelector('#fm-trail');
    var plane = doc.querySelector('#fm-plane');
    if (trail && plane) {
      var len = trail.getTotalLength();
      gsap.set(trail, { strokeDasharray: len, strokeDashoffset: len });
      var tl = gsap.timeline({ delay: introDelay + 0.2 });
      tl.to(trail, { strokeDashoffset: 0, duration: 2.2, ease: EASE_REVEAL }, 0)
        .fromTo(plane, { motionPath: { path: trail, align: trail, alignOrigin: [0.5, 0.5], autoRotate: 180, start: 0, end: 0 } },
          { motionPath: { path: trail, align: trail, alignOrigin: [0.5, 0.5], autoRotate: 180, start: 0, end: 1 }, duration: 2.2, ease: EASE_REVEAL }, 0);
    }

    /* 2) Ablauf: Flugzeug zieht beim Scrollen von Wegpunkt zu Wegpunkt */
    var wrap = doc.querySelector('[data-route]');
    if (wrap) {
      var svg = wrap.querySelector('.route');
      var line = svg.querySelector('.rline');
      var rplane = svg.querySelector('.plane');
      function build() {
        var box = wrap.getBoundingClientRect();
        var pts = [].map.call(wrap.querySelectorAll('.wp'), function (w) {
          var r = w.getBoundingClientRect();
          return [r.left + r.width / 2 - box.left, r.top + r.height / 2 - box.top];
        });
        svg.setAttribute('viewBox', '0 0 ' + Math.round(box.width) + ' ' + Math.round(box.height));
        var d = 'M' + pts[0][0] + ' ' + pts[0][1];
        for (var i = 1; i < pts.length; i++) {
          var p0 = pts[i - 1], p1 = pts[i];
          var horizontal = Math.abs(p1[0] - p0[0]) > Math.abs(p1[1] - p0[1]);
          var lift = horizontal ? -26 : 0, side = horizontal ? 0 : -26;
          d += ' C' + (p0[0] + (p1[0] - p0[0]) * .35 + side) + ' ' + (p0[1] + lift + (p1[1] - p0[1]) * .1) + ' ' +
               (p0[0] + (p1[0] - p0[0]) * .65 + side) + ' ' + (p1[1] + lift - (p1[1] - p0[1]) * .1) + ' ' + p1[0] + ' ' + p1[1];
        }
        line.setAttribute('d', d);
      }
      build();
      svg.style.visibility = 'visible';
      var tween = gsap.fromTo(rplane,
        { motionPath: { path: line, align: line, alignOrigin: [0.5, 0.5], autoRotate: 180, start: 0, end: 0 } },
        { motionPath: { path: line, align: line, alignOrigin: [0.5, 0.5], autoRotate: 180, start: 0, end: 1 }, ease: 'none',
          scrollTrigger: { trigger: wrap, start: 'top 70%', end: 'bottom 55%', scrub: 0.6, invalidateOnRefresh: true } });
      ST.addEventListener('refreshInit', build);
    }

    /* 3) Wolkenlinien: sehr leichte Parallaxe */
    gsap.utils.toArray('[data-cloud]').forEach(function (c) {
      var depth = parseFloat(c.getAttribute('data-cloud')) || 1;
      gsap.to(c, { yPercent: -8 * depth, xPercent: 2 * depth, ease: 'none',
        scrollTrigger: { trigger: c.closest('section'), start: 'top top', end: 'bottom top', scrub: true } });
    });
  }

  if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(function () { ST.refresh(); });
  window.addEventListener('load', function () { ST.refresh(); });
})();
