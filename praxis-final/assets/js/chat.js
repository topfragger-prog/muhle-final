/* ==========================================================================
   Praxis-Assistent (KI-Chat) – Privatpraxis Dr. med. Hildegard Muhle
   Wird erst geladen, wenn jemand den Assistenten öffnet (main.js).
   Vor der Zustimmung: keine Verbindung. Nach der Zustimmung: erst beim
   Senden eine Anfrage an CHAT_ENDPOINT (praxis-backend, POST /chat).
   Der API-Schlüssel liegt ausschließlich im Backend.
   Gesprächsverlauf nur im Arbeitsspeicher dieser Seite.
   ========================================================================== */
(function () {
  'use strict';
  if (window.HMChat) return;
  var CFG = window.HM_CONFIG || {};
  var doc = document;
  var MAX_LEN = 1000, MAX_HISTORY = 20, TIMEOUT = 30000;
  var TEL = CFG.tel || '07221 - 3 579 543';
  var history = [];
  var consented = false, busy = false, lastTrigger = null;

  var root = doc.createElement('div');
  root.className = 'hc';
  root.innerHTML =
    '<section class="hc-panel" role="dialog" aria-modal="false" aria-labelledby="hc-title" hidden>' +
      '<header class="hc-head">' +
        '<div><h2 class="hc-title" id="hc-title">Praxis-Assistent</h2>' +
        '<p class="hc-sub">Privatpraxis Dr. med. Hildegard Muhle: Fragen zur Praxis und Terminwünsche</p></div>' +
        '<button class="hc-close" type="button" aria-label="Assistent schließen">' +
          '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13"/></svg></button>' +
      '</header>' +
      '<div class="hc-consent">' +
        '<h3>Bevor es losgeht</h3>' +
        '<ul>' +
          '<li>Ihre Nachrichten werden zur Beantwortung an den KI-Anbieter Anthropic übermittelt.</li>' +
          '<li>Bitte geben Sie <strong>keine Gesundheitsdetails</strong> ein. Ein Stichwort zum Anliegen genügt.</li>' +
          '<li>Der Assistent gibt keine medizinischen Ratschläge und bucht keine Termine selbst; die Praxis bestätigt jeden Termin.</li>' +
          '<li>Im Notfall rufen Sie 112.</li>' +
        '</ul>' +
        '<p class="hc-more">Mehr dazu in der <a href="' + (CFG.privacyUrl || 'datenschutz.html#chat') + '">Datenschutzerklärung</a>.</p>' +
        '<label class="hc-check"><input type="checkbox" id="hc-ok"><span>Ich habe den Hinweis gelesen und bin einverstanden.</span></label>' +
        '<button class="btn hc-start" type="button" disabled><span>Assistent starten</span></button>' +
      '</div>' +
      '<div class="hc-chat" hidden>' +
        '<div class="hc-log" role="log" aria-live="polite" aria-relevant="additions" tabindex="0" aria-label="Gesprächsverlauf"></div>' +
        '<form class="hc-form" novalidate>' +
          '<label class="hc-label" for="hc-input">Ihre Nachricht</label>' +
          '<div class="hc-row">' +
            '<textarea id="hc-input" name="nachricht" autocomplete="off" rows="2" maxlength="' + MAX_LEN + '" aria-describedby="hc-hint hc-err"></textarea>' +
            '<button class="btn hc-send" type="submit"><span>Senden</span></button>' +
          '</div>' +
          '<p class="hc-hint" id="hc-hint">Enter sendet, Umschalt + Enter macht eine neue Zeile.</p>' +
          '<p class="hc-err" id="hc-err" hidden></p>' +
        '</form>' +
      '</div>' +
    '</section>';
  doc.body.appendChild(root);

  var panel = root.querySelector('.hc-panel');
  var closeBtn = root.querySelector('.hc-close');
  var consentBox = root.querySelector('.hc-consent');
  var ok = root.querySelector('#hc-ok');
  var start = root.querySelector('.hc-start');
  var chat = root.querySelector('.hc-chat');
  var log = root.querySelector('.hc-log');
  var form = root.querySelector('.hc-form');
  var input = root.querySelector('#hc-input');
  var send = root.querySelector('.hc-send');
  var err = root.querySelector('#hc-err');
  var launch = doc.querySelector('.chat-launch');

  function add(role, text) {
    var el = doc.createElement('p');
    el.className = 'hc-msg hc-' + role;
    var who = doc.createElement('span');
    who.className = 'sr-only';
    who.textContent = role === 'user' ? 'Sie: ' : 'Assistent: ';
    el.appendChild(who);
    el.appendChild(doc.createTextNode(text));
    log.appendChild(el);
    log.scrollTop = log.scrollHeight;
    return el;
  }
  function showError(msg) { err.textContent = msg; err.hidden = !msg; }

  function open(trigger) {
    lastTrigger = trigger || null;
    panel.hidden = false;
    root.classList.add('is-open');
    doc.body.classList.add('hc-open');
    if (launch) launch.setAttribute('aria-expanded', 'true');
    requestAnimationFrame(function () { panel.classList.add('is-in'); });
    (consented ? input : ok).focus();
  }
  function close() {
    panel.classList.remove('is-in');
    root.classList.remove('is-open');
    doc.body.classList.remove('hc-open');
    if (launch) launch.setAttribute('aria-expanded', 'false');
    panel.hidden = true;
    if (lastTrigger && lastTrigger.focus) lastTrigger.focus();
  }

  ok.addEventListener('change', function () { start.disabled = !ok.checked; });
  start.addEventListener('click', function () {
    if (!ok.checked) return;
    consented = true;
    consentBox.hidden = true;
    chat.hidden = false;
    add('bot', 'Guten Tag. Ich beantworte Fragen zur Praxis, etwa zu Sprechzeiten, Anfahrt oder Leistungen, und nehme Ihren Terminwunsch auf. Wie kann ich helfen?');
    input.focus();
  });

  function fallback() {
    return 'Das hat gerade nicht geklappt. Bitte versuchen Sie es später erneut oder rufen Sie die Praxis an: ' + TEL + '.';
  }

  function submit() {
    if (busy || !consented) return;
    var text = input.value.trim();
    if (!text) { showError('Bitte geben Sie eine Nachricht ein.'); input.focus(); return; }
    showError('');
    input.value = '';
    add('user', text);
    history.push({ role: 'user', content: text });
    if (history.length > MAX_HISTORY) history = history.slice(-MAX_HISTORY);

    if (!CFG.chatEndpoint) {
      add('bot', 'Der Assistent ist noch nicht mit dem Praxis-Server verbunden. Bitte rufen Sie die Praxis an (' + TEL + ') oder schreiben Sie an ' + (CFG.mail || 'praxis@drmuhle.com') + '.');
      return;
    }
    busy = true;
    send.disabled = true;
    var wait = add('bot', 'Antwort wird geschrieben …');
    wait.classList.add('hc-wait');
    var ctrl = 'AbortController' in window ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, TIMEOUT);
    fetch(CFG.chatEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ messages: history }),
      signal: ctrl ? ctrl.signal : undefined,
      credentials: 'omit',
      referrerPolicy: 'no-referrer'
    }).then(function (res) {
      if (!res.ok) throw new Error('HTTP ' + res.status);
      return res.json();
    }).then(function (data) {
      var reply = data && typeof data.reply === 'string' ? data.reply.trim() : '';
      wait.remove();
      if (reply) { add('bot', reply); history.push({ role: 'assistant', content: reply }); }
      else add('bot', fallback());
    }).catch(function () {
      wait.remove();
      add('bot', fallback());
    }).then(function () {
      clearTimeout(timer);
      busy = false;
      send.disabled = false;
      input.focus();
    });
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); submit(); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); submit(); }
  });
  closeBtn.addEventListener('click', close);
  doc.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && root.classList.contains('is-open')) close();
  });

  window.HMChat = { open: open, close: close };
})();
