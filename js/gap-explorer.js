/* Electrification-gap explorer (/data/electrification-gap-explorer/). tools/gap_explorer.py renders the page with the
   default results; this file loads gap.json next to the page and makes the picker, the table sort and the
   "what would it take" screen live. Formulas match tools/gap_explorer.py; keep the two in step.
   No external libraries; the only network call is gap.json on the same origin. */
(function () {
  'use strict';

  function fmt(x, dp) {
    var q = Math.pow(10, dp), r = Math.round(Math.abs(x) * q) / q;
    var s = r.toLocaleString('en-US', { minimumFractionDigits: dp, maximumFractionDigits: dp });
    return (x < 0 && r ? '-' : '') + s;
  }

  function figures(nat, villages, unelec) {
    return { villages: villages, unelectrified: unelec, share_v: villages / nat.villages * 100,
      share_h: unelec / nat.unelectrified * 100, avg: villages > 0 ? unelec / villages : 0 };
  }

  function screen(villages, hh, cost) {
    var conn = villages * hh;
    return { connections: conn, investment: conn * cost };
  }

  var api = { fmt: fmt, figures: figures, screen: screen };
  if (typeof module !== 'undefined') module.exports = api;
  if (typeof document === 'undefined') return;

  var box = document.getElementById('explorer');
  if (!box) return;
  var prov = document.getElementById('gap-prov');
  var table = document.getElementById('gap-table');
  var form = document.getElementById('gap-screen');
  var msg = form && form.parentNode.querySelector('.calc-msg');
  var DP = { villages: 0, unelectrified: 0, share_v: 1, share_h: 1, avg: 1 };

  function selection(d) {
    var v = prov.value, n = d.register;
    if (v === 'all') return figures(n, n.villages, n.unelectrified);
    if (v === 'rest') return figures(n, d.rest.villages, d.rest.unelectrified);
    var p = d.provinces[parseInt(v, 10)];
    return figures(n, p.villages, p.unelectrified);
  }

  function runScreen() {
    var inputs = form.querySelectorAll('input[type=number]'), v = {}, bad = [];
    for (var i = 0; i < inputs.length; i++) {
      var el = inputs[i], n = parseFloat(el.value), min = parseFloat(el.min);
      var ok = el.value.trim() !== '' && isFinite(n) && !(isFinite(min) && n < min);
      el.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok) bad.push(el.closest('label').querySelector('span').textContent);
      v[el.name] = n;
    }
    var outs = form.parentNode.querySelectorAll('output[data-out]');
    if (bad.length) {
      for (var j = 0; j < outs.length; j++) outs[j].textContent = '–';
      msg.textContent = 'Check: ' + bad.join(', ') + ' (a number of zero or more is needed).';
      msg.hidden = false;
      return;
    }
    msg.hidden = true;
    var r = screen(v.villages, v.hh, v.cost);
    for (var k = 0; k < outs.length; k++) {
      var key = outs[k].getAttribute('data-out');
      outs[k].textContent = (key === 'investment' ? 'USD ' : '') + fmt(r[key], 0);
    }
    /* screen readers hear the headline once typing pauses, not both outputs on every keystroke */
    var say = form.parentNode.querySelector('[data-say]');
    if (say) { clearTimeout(runScreen.t); runScreen.t = setTimeout(function () { say.textContent = 'Indicative investment: USD ' + fmt(r.investment, 0); }, 900); }
  }

  function showProvince(d) {
    var f = selection(d);
    var outs = box.querySelectorAll('output[data-fig]');
    for (var i = 0; i < outs.length; i++) {
      var k = outs[i].getAttribute('data-fig');
      outs[i].textContent = fmt(f[k], DP[k]);
    }
    form.elements.villages.value = f.villages;
    form.elements.hh.value = Math.round(f.avg);
    runScreen();
  }

  function sortTable(key) {
    var th = table.querySelector('th[data-key="' + key + '"]');
    var cur = th.getAttribute('aria-sort');
    var dir = cur ? (cur === 'descending' ? 'ascending' : 'descending') : (key === 'name' ? 'ascending' : 'descending');
    var heads = table.querySelectorAll('thead th[data-key]');
    for (var i = 0; i < heads.length; i++) heads[i].removeAttribute('aria-sort');
    th.setAttribute('aria-sort', dir);
    var col = Array.prototype.indexOf.call(th.parentNode.children, th);
    var body = table.tBodies[0], rows = Array.prototype.slice.call(body.rows);
    rows.sort(function (a, b) {
      var x = a.cells[col].textContent, y = b.cells[col].textContent, c;
      if (key === 'name') c = x.localeCompare(y);
      else c = parseFloat(x.replace(/[^0-9.]/g, '')) - parseFloat(y.replace(/[^0-9.]/g, ''));
      return dir === 'ascending' ? c : -c;
    });
    for (var j = 0; j < rows.length; j++) { rows[j].cells[0].textContent = String(j + 1); body.appendChild(rows[j]); }
  }

  // Sortable headers become buttons here (the static page ranks by unelectrified households without them).
  var sortable = table.querySelectorAll('thead th[data-sort]');
  for (var b = 0; b < sortable.length; b++) {
    var th = sortable[b], btn = document.createElement('button'), ind = document.createElement('span');
    btn.type = 'button'; btn.className = 'gap-sort'; btn.setAttribute('data-key', th.getAttribute('data-key'));
    btn.textContent = th.textContent; ind.setAttribute('aria-hidden', 'true'); btn.appendChild(ind);
    th.textContent = ''; th.appendChild(btn);
    btn.addEventListener('click', function () { sortTable(this.getAttribute('data-key')); });
  }
  form.addEventListener('input', runScreen);
  form.addEventListener('submit', function (e) { e.preventDefault(); runScreen(); });

  fetch('/data/electrification-gap-explorer/gap.json', { credentials: 'same-origin' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      prov.addEventListener('change', function () { showProvince(d); });
      if (prov.value !== 'all') showProvince(d);
    })
    .catch(function () {
      prov.disabled = true;
      msg.textContent = 'The province data could not be loaded; the national figures and the table above still apply.';
      msg.hidden = false;
    });
})();
