/* ==========================================================================
   Praxis-Assistent (KI-Chat) – Privatpraxis Dr. Muhle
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
  var locale = window.HM_LANG;
  var doc = document;
  var MAX_LEN = 1000, MAX_HISTORY = 20, TIMEOUT = 30000;
  var TEL = CFG.tel || '07221 - 3 579 543';
  var history = [];
  var consented = false, busy = false, lastTrigger = null;

  function format(text, values) {
    return text.replace(/\{([a-z]+)\}/g, function (_, key) { return values[key]; });
  }

  var root = doc.createElement('div');
  root.className = 'hc';
  root.innerHTML =
    '<section class="hc-panel" role="dialog" aria-modal="false" aria-labelledby="hc-title" hidden>' +
      '<header class="hc-head">' +
        '<div><h2 class="hc-title" id="hc-title"></h2><p class="hc-sub"></p></div>' +
        '<button class="hc-close" type="button">' +
          '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13"/></svg></button>' +
      '</header>' +
      '<div class="hc-consent">' +
        '<h3></h3><ul></ul><p class="hc-more"></p>' +
        '<label class="hc-check"><input type="checkbox" id="hc-ok"><span></span></label>' +
        '<button class="btn hc-start" type="button" disabled><span></span></button>' +
      '</div>' +
      '<div class="hc-chat" hidden>' +
        '<div class="hc-log" role="log" aria-live="polite" aria-relevant="additions" tabindex="0"></div>' +
        '<form class="hc-form" novalidate>' +
          '<label class="hc-label" for="hc-input"></label>' +
          '<div class="hc-row">' +
            '<textarea id="hc-input" name="nachricht" autocomplete="off" rows="2" maxlength="' + MAX_LEN + '" aria-describedby="hc-hint hc-err"></textarea>' +
            '<button class="btn hc-send" type="submit"><span></span></button>' +
          '</div>' +
          '<p class="hc-hint" id="hc-hint"></p>' +
          '<p class="hc-err" id="hc-err" hidden></p>' +
        '</form>' +
      '</div>' +
    '</section>';
  Object.entries({
    '.hc-title': 'title',
    '.hc-sub': 'sub',
    '.hc-consent h3': 'consent_h',
    '.hc-check span': 'ok',
    '.hc-start span': 'start',
    '.hc-label': 'label',
    '.hc-send span': 'send',
    '.hc-hint': 'hint'
  }).forEach(function (entry) {
    root.querySelector(entry[0]).textContent = locale['chat_' + entry[1]];
  });
  // Nur Text aus den lokalen Sprachdateien enthält hier freigegebenes HTML.
  root.querySelector('.hc-consent ul').innerHTML = locale.chat_consent.map(function (line) {
    return '<li>' + line + '</li>';
  }).join('');
  root.querySelector('.hc-more').innerHTML = format(locale.chat_more, { url: locale.privacyUrl });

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
  closeBtn.setAttribute('aria-label', locale.chat_close);
  log.setAttribute('aria-label', locale.chat_log);
  doc.body.appendChild(root);

  function add(role, text) {
    var el = doc.createElement('p');
    el.className = 'hc-msg hc-' + role;
    var who = doc.createElement('span');
    who.className = 'sr-only';
    who.textContent = role === 'user' ? locale.chat_you : locale.chat_bot;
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
    add('bot', locale.chat_hello);
    input.focus();
  });

  function fallback() {
    return format(locale.chat_fail, { tel: TEL });
  }

  function submit() {
    if (busy || !consented) return;
    var text = input.value.trim();
    if (!text) { showError(locale.chat_empty); input.focus(); return; }
    showError('');
    input.value = '';
    add('user', text);
    history.push({ role: 'user', content: text });
    if (history.length > MAX_HISTORY) history = history.slice(-MAX_HISTORY);

    if (!CFG.chatEndpoint) {
      add('bot', format(locale.chat_offline, { tel: TEL, mail: CFG.mail }));
      return;
    }
    busy = true;
    send.disabled = true;
    var wait = add('bot', locale.chat_wait);
    wait.classList.add('hc-wait');
    var ctrl = 'AbortController' in window ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, TIMEOUT);
    fetch(CFG.chatEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ messages: history, lang: locale.lang }),
      signal: ctrl ? ctrl.signal : undefined,
      credentials: 'omit',
      mode: 'same-origin',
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
    if (e.key === 'Enter' && !e.shiftKey && !e.isComposing && e.keyCode !== 229) {
      e.preventDefault();
      submit();
    }
  });
  closeBtn.addEventListener('click', close);
  doc.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && root.classList.contains('is-open')) close();
  });

  window.HMChat = { open: open, close: close };
})();
