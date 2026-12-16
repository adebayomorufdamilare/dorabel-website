// Dorabel International: small behaviours only. The site works without this file.
(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // UK postcode: loose check, enough to catch typos without rejecting real ones
  var POSTCODE = /^[A-Z]{1,2}[0-9][A-Z0-9]?\s*[0-9][A-Z]{2}$/i;
  function tidyPostcode(v) {
    v = v.trim().toUpperCase().replace(/\s+/g, '');
    return v.length > 3 ? v.slice(0, -3) + ' ' + v.slice(-3) : v;
  }

  function check(field) {
    var input = field.querySelector('input, select, textarea');
    var out = field.querySelector('.error');
    if (!input || !out) return true;
    var v = input.value.trim();
    if (input.type === 'radio') {
      var picked = field.querySelector('input:checked');
      v = picked ? picked.value : '';
      input = field.querySelector('input:checked') || input;
    }
    var msg = '';
    if (input.required && !v) msg = input.dataset.empty || field.dataset.empty || 'Please fill this in.';
    else if (v && input.dataset.kind === 'postcode') {
      if (!POSTCODE.test(v)) msg = 'That doesn’t look like a UK postcode. Try something like YO51 9RX.';
      else input.value = tidyPostcode(v);
    } else if (v && input.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) {
      msg = 'Check the email address. It needs an @ and a domain, like name@company.co.uk.';
    } else if (v && input.type === 'tel' && v.replace(/[^\d]/g, '').length < 10) {
      msg = 'Add the full number with area code, like 07949 937023.';
    }
    out.textContent = msg;
    field.classList.toggle('invalid', !!msg);
    input.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  }

  document.querySelectorAll('form[data-validate]').forEach(function (form) {
    var fields = form.querySelectorAll('.field');
    fields.forEach(function (f) {
      var input = f.querySelector('input, select, textarea');
      if (input) input.addEventListener('blur', function () { if (input.value.trim() || f.classList.contains('invalid')) check(f); });
    });
    form.addEventListener('submit', function (e) {
      var ok = true, first = null;
      fields.forEach(function (f) { if (!check(f)) { ok = false; if (!first) first = f.querySelector('input, select, textarea'); } });
      if (!ok) { e.preventDefault(); first.focus(); return; }
      if (form.dataset.mode === 'email') { e.preventDefault(); sendByEmail(form); }
      if (form.dataset.mode === 'web3forms') { e.preventDefault(); sendOnline(form); }
    });
  });

  // Fill the quote form from the home page strip (?from=...&to=...)
  var params = new URLSearchParams(location.search);
  ['from', 'to', 'service'].forEach(function (k) {
    var el = document.getElementById('q-' + k);
    if (el && params.get(k)) el.value = params.get(k);
  });

  // Until the client picks a form service, the quote opens a ready-written email.
  function fieldLines(form) {
    var lines = [];
    form.querySelectorAll('.field').forEach(function (f) {
      var l = f.querySelector('label, legend'), i = f.querySelector('input:checked') || f.querySelector('input:not([type=radio]), select, textarea');
      if (f.tagName === 'FIELDSET') l = f.querySelector('legend');
      if (l && i && i.value.trim()) lines.push(l.textContent.replace(/\s*\(optional\)/, '').trim() + ': ' + i.value.trim());
    });
    return lines;
  }
  function subjectFor(form) {
    var from = form.querySelector('#q-from'), to = form.querySelector('#q-to'), name = form.querySelector('[name=name]');
    if (from && to) return 'Price request: ' + from.value + ' to ' + to.value;
    return (form.dataset.subject || 'Message') + (name && name.value ? ' from ' + name.value.trim() : '');
  }
  function showDone(form) {
    var done = form.querySelector('.done');
    if (done) { done.hidden = false; done.focus(); }
  }

  // Web3Forms emails the form to Dorabel. If it fails, say so and give the phone number.
  function sendOnline(form) {
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent;
    btn.disabled = true; btn.style.width = btn.offsetWidth + 'px'; btn.textContent = 'Sending…';
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = v; });
    data.subject = subjectFor(form);
    data.message = fieldLines(form).join('\n');
    fetch('https://api.web3forms.com/submit', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data)
    }).then(function (r) { return r.json(); }).then(function (res) {
      if (!res.success) throw new Error(res.message || 'failed');
      form.querySelectorAll('input:not([type=hidden]), select, textarea').forEach(function (i) { if (i.type === 'radio') i.checked = false; else i.value = ''; });
      showDone(form);
    }).catch(function () {
      var err = form.querySelector('.send-error') || document.createElement('p');
      err.className = 'error send-error'; err.setAttribute('role', 'alert');
      err.textContent = 'That didn’t send. Please try again, or call 07949 937023.';
      btn.insertAdjacentElement('afterend', err);
    }).finally(function () {
      btn.disabled = false; btn.textContent = label; btn.style.width = '';
    });
  }

  function sendByEmail(form) {
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent;
    btn.disabled = true; btn.style.width = btn.offsetWidth + 'px'; btn.textContent = 'Opening email…';
    location.href = 'mailto:info@dorabel.co.uk?subject=' + encodeURIComponent(subjectFor(form)) + '&body=' + encodeURIComponent(fieldLines(form).join('\n'));
    setTimeout(function () {
      btn.disabled = false; btn.textContent = label; btn.style.width = '';
      showDone(form);
    }, 900);
  }

  // Live chat, the same Tawk.to account the old site used.
  var cfg = window.DORABEL || {};
  if (cfg.tawk) {
    window.Tawk_API = window.Tawk_API || {}; window.Tawk_LoadStart = new Date();
    var t = document.createElement('script');
    t.async = true; t.src = 'https://embed.tawk.to/' + cfg.tawk; t.charset = 'UTF-8'; t.setAttribute('crossorigin', '*');
    document.head.appendChild(t);
  }

  // Google Analytics runs only after the visitor presses Accept.
  var KEY = 'dorabel-cookies';
  var bar = document.getElementById('consent');
  function loadAnalytics() {
    if (!cfg.ga || window.gtag) return;
    var g = document.createElement('script');
    g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + cfg.ga;
    document.head.appendChild(g);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date()); window.gtag('config', cfg.ga, { anonymize_ip: true });
  }
  var choice = null;
  try { choice = localStorage.getItem(KEY); } catch (e) {}
  if (choice === 'yes') loadAnalytics();
  else if (!choice && bar) bar.hidden = false;
  document.querySelectorAll('[data-consent]').forEach(function (b) {
    b.addEventListener('click', function () {
      try { localStorage.setItem(KEY, b.dataset.consent); } catch (e) {}
      if (b.dataset.consent === 'yes') loadAnalytics();
      bar.hidden = true;
    });
  });
  document.querySelectorAll('[data-consent-reset]').forEach(function (b) {
    b.addEventListener('click', function () {
      try { localStorage.removeItem(KEY); } catch (e) {}
      if (bar) { bar.hidden = false; bar.querySelector('button').focus(); }
    });
  });
})();
