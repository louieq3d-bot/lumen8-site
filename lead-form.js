/* lumen8.ai lead forms ("Request a study", "Request a production key"; L8-L-17): post JSON to /api/lead, answered by
   the lumen8-site-edge Worker (_edge/worker.js), which stores the lead and mails it to sales@lumen8.ai (Mothership Mail).
   Success is shown only on a 2xx; anything else points the visitor at the email address so no request is lost.
   The visit's first utm tags, referrer and landing page are kept in sessionStorage so the lead records its source.
   Wave 4 (flood resilience): when the form appears it fetches a signed ticket (/api/lead/ticket); on submit it does a
   small proof of work over the ticket and the email (a few hundred ms). Leads that carry both are counted in a reserved
   share of the daily cap, so a flood of scripted submissions cannot lock real people out. Without them (an old browser,
   a blocked request) the lead is still sent and counted in the ordinary share.
   A "What do you need?" choice of "api" files the lead as an API key request. */
(function () {
  'use strict';
  var KEY = 'l8-src';
  try {
    if (!sessionStorage.getItem(KEY)) {
      var q = new URLSearchParams(location.search), utm = [];
      ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach(function (k) {
        if (q.get(k)) utm.push(k.slice(4) + '=' + q.get(k).slice(0, 60));
      });
      var ref = '';
      try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) { /* bad referrer */ }
      if (ref === location.hostname) ref = '';
      sessionStorage.setItem(KEY, JSON.stringify({ utm: utm.join('&'), ref: ref, landing: location.pathname }));
    }
  } catch (e) { /* storage blocked: the lead simply has no source */ }

  var form = document.querySelector('form.lead-form');
  if (!form) return;
  var shown = Date.now();   // the Worker drops submits faster than a person can fill the form (fill_ms)
  var status = form.querySelector('.form-status');
  var button = form.querySelector('button[type=submit]');
  /* messages can be translated on the form: data-msg-ok, data-msg-sending, data-msg-fail */
  var MSG = { ok: form.dataset.msgOk || 'Thank you. We will reply within two working days.',
    sending: form.dataset.msgSending || 'Sending…',
    fail: form.dataset.msgFail || 'Sorry, that did not go through. Please email sales@lumen8.ai instead.' };
  function say(msg, ok) { status.textContent = msg; status.className = 'form-status ' + (ok ? 'ok' : 'err'); }

  /* the ticket: fetched once, when the form appears; a failure only means the lead goes in the ordinary share */
  var ticket = null;
  try {
    fetch('/api/lead/ticket', { credentials: 'same-origin', cache: 'no-store' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.ticket) ticket = { t: String(j.ticket), bits: Number(j.bits) || 13 }; })
      .catch(function () { /* no ticket */ });
  } catch (e) { /* no fetch */ }

  function zeroBits(buf) {
    var b = new Uint8Array(buf), n = 0;
    for (var i = 0; i < b.length; i++) {
      if (b[i] === 0) { n += 8; continue; }
      return n + Math.clz32(b[i]) - 24;
    }
    return n;
  }
  /* a nonce for which SHA-256("<ticket>|<email>|<nonce>") starts with `bits` zero bits; null after 6 s or without
     WebCrypto. Hashes run in batches of 64 so a phone stays responsive. */
  function work(t, email, bits) {
    if (!window.crypto || !crypto.subtle || !window.TextEncoder) return Promise.resolve(null);
    var enc = new TextEncoder(), start = Date.now(), base = 0;
    function batch() {
      if (Date.now() - start > 6000) return Promise.resolve(null);
      var list = [];
      for (var i = 0; i < 64; i++) list.push(crypto.subtle.digest('SHA-256', enc.encode(t + '|' + email + '|' + (base + i))));
      return Promise.all(list).then(function (out) {
        for (var k = 0; k < out.length; k++) if (zeroBits(out[k]) >= bits) return String(base + k);
        base += 64;
        return batch();
      });
    }
    return batch().catch(function () { return null; });
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (!form.reportValidity()) return;
    var data = { kind: form.dataset.kind || 'study' };
    new FormData(form).forEach(function (v, k) { data[k] = String(v).trim(); });
    if (data.website) { say(MSG.ok, true); form.reset(); return; } // honeypot
    delete data.website;
    if (data.need === 'api') data.kind = 'api';
    data.fill_ms = Date.now() - shown;
    try {
      var src = JSON.parse(sessionStorage.getItem(KEY) || '{}');
      data.src_utm = src.utm || ''; data.src_ref = src.ref || ''; data.src_landing = src.landing || '';
    } catch (e) { /* no source */ }
    button.disabled = true; say(MSG.sending, true);
    var proof = ticket ? work(ticket.t, String(data.email || '').toLowerCase(), ticket.bits) : Promise.resolve(null);
    proof.then(function (nonce) {
      if (nonce !== null && ticket) { data.ticket = ticket.t; data.pow = nonce; }
      return fetch('/api/lead', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) });
    })
      .then(function (r) {
        if (!r.ok) throw new Error(String(r.status));
        say(MSG.ok, true);
        form.reset();
        try { if (window.posthog && window.posthog.capture) window.posthog.capture('lead_submitted', { kind: data.kind }); } catch (e) { /* analytics optional */ }
      })
      .catch(function () {
        say(MSG.fail, false);
      })
      .then(function () { button.disabled = false; });
  });
})();
