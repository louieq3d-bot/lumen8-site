/* Screening calculators on the keyword guide pages (tools/calculators.py renders the forms and the default results).
   The formulas match tools/calculators.py; keep the two in step. No external libraries, no network calls. */
(function () {
  'use strict';
  var F = {
    minigrid: function (v) {
      var solar = v.kwp * v.pv_cost, batt = v.kwh * v.batt_cost, net = v.conn * v.net_cost;
      var sub = solar + batt + net, total = sub * (1 + v.other_pct / 100);
      return { solar: solar, batt: batt, net: net, other: total - sub, total: total,
        per_conn: v.conn > 0 ? total / v.conn : null, per_kwp: v.kwp > 0 ? total / v.kwp : null };
    },
    emissions: function (v) {
      var kg = v.kwh * v.factor;
      return { kg: kg, t: kg / 1000 };
    },
    telecom: function (v) {
      var load = v.load * 8760;
      var gs = Math.min(Math.max(v.grid_h, 0), 24) / 24;
      var eGrid = load * gs, eDiesel = load * (1 - gs);
      var solar = Math.min(v.kwp * v.yield, load);
      var dDiesel = Math.min(solar, eDiesel), dGrid = Math.min(solar - dDiesel, eGrid);
      var litres = dDiesel * v.sfc, usdD = litres * v.diesel, usdG = dGrid * v.tariff;
      var net = usdD + usdG - v.om;
      return { litres: litres, usd_d: usdD, usd_g: usdG, gross: usdD + usdG, net: net,
        payback: net > 0 ? v.capex / net : null };
    }
  };

  function fmt(x, dp) {
    var q = Math.pow(10, dp), r = Math.round(Math.abs(x) * q) / q;
    var s = r.toLocaleString('en-US', { minimumFractionDigits: dp, maximumFractionDigits: dp });
    return (x < 0 && r ? '-' : '') + s;
  }

  // Where a capex per connection sits against the cited averages (tools/calculators.py bench_position, same sentence)
  function benchPos(x, refs) {
    x = Math.round(x); // compare the figure the page shows, not the unrounded one
    function items(sel) {
      var t = [];
      for (var i = 0; i < refs.length; i++) if (sel(refs[i][0])) t.push('USD ' + fmt(refs[i][0], 0) + ' (' + refs[i][1] + ')');
      return t.length > 1 ? t.slice(0, -1).join(', ') + ' and ' + t[t.length - 1] : t.join('');
    }
    var parts = [], groups = [['above', function (v) { return x > v; }], ['equal to', function (v) { return x === v; }],
      ['below', function (v) { return x < v; }]];
    for (var g = 0; g < groups.length; g++) { var s = items(groups[g][1]); if (s) parts.push(groups[g][0] + ' ' + s); }
    return 'Your capex per connection against published averages (nominal USD; different years, regions and cost scopes, ' +
      'see table below): ' + parts.join('; ') + '.';
  }

  function init(box) {
    var kind = box.getAttribute('data-calc'), fn = F[kind];
    var form = box.querySelector('form'), msg = box.querySelector('.calc-msg');
    if (!fn || !form) return;
    var inputs = form.querySelectorAll('input[type=number]');
    var pick = form.querySelector('select[data-pick]');
    var bench = box.querySelector('[data-bench]'), refs = bench ? JSON.parse(bench.getAttribute('data-bench')) : null;
    var say = box.querySelector('[data-say]'), sayT = 0, first = true;
    if (msg && !msg.id) msg.id = 'calc-msg-' + kind;
    // Screen readers hear the headline result once typing pauses, not every output on every keystroke
    function announce() {
      if (!say || first) { first = false; return; }
      clearTimeout(sayT);
      sayT = setTimeout(function () {
        var main = box.querySelector('.calc-main');
        if (main) say.textContent = main.querySelector('dt').textContent + ': ' + main.querySelector('dd').textContent.replace(/\s+/g, ' ').trim();
      }, 900);
    }

    function run() {
      var v = {}, bad = [];
      for (var i = 0; i < inputs.length; i++) {
        var el = inputs[i], n = parseFloat(el.value), min = parseFloat(el.min);
        var ok = el.value.trim() !== '' && isFinite(n) && !(isFinite(min) && n < min);
        el.setAttribute('aria-invalid', ok ? 'false' : 'true');
        var desc = (el.getAttribute('aria-describedby') || '').split(' ').filter(function (x) { return x && x !== msg.id; });
        el.setAttribute('aria-describedby', (ok ? desc : desc.concat(msg.id)).join(' '));
        if (!ok) {
          var u = document.getElementById(el.id + '-u'), unit = u ? u.textContent : '';
          unit = unit === 'number' ? '' : unit.charAt(0) === '%' ? '%' : unit;   // "enter 1 or more", "enter 0 % or more"
          bad.push(el.closest('label').querySelector('span').textContent + ': ' + (isFinite(min) ? 'enter ' + fmt(min, (String(min).split('.')[1] || '').length) +
            (unit ? ' ' + unit : '') + ' or more' : 'enter a number'));
        }
        v[el.name] = n;
      }
      var outs = box.querySelectorAll('output[data-out]');
      if (bad.length) {
        for (var j = 0; j < outs.length; j++) outs[j].textContent = '–';
        var m = 'Check ' + bad.join('; ') + '.';
        if (msg.textContent !== m) msg.textContent = m;
        msg.hidden = false;
        if (bench) bench.hidden = true;
        clearTimeout(sayT);
        return;
      }
      msg.hidden = true;
      var r = fn(v);
      for (var k = 0; k < outs.length; k++) {
        var o = outs[k], val = r[o.getAttribute('data-out')];
        var dp = parseInt(o.getAttribute('data-dp'), 10) || 0, usd = o.getAttribute('data-usd') === '1';
        if (val === null || !isFinite(val)) {
          o.textContent = o.getAttribute('data-out') === 'payback' ? 'no payback: savings do not cover the operating cost' : 'n/a';
        } else {
          o.textContent = (usd ? 'USD ' : '') + fmt(val, dp);
        }
      }
      if (bench) {
        var pc = r.per_conn;
        bench.hidden = pc === null || !isFinite(pc);
        if (!bench.hidden) bench.textContent = benchPos(pc, refs);
      }
      announce();
    }

    if (pick) {
      var target = form.querySelector('input[name=' + pick.getAttribute('data-pick') + ']');
      pick.addEventListener('change', function () {
        if (pick.value !== '') { target.value = pick.value; run(); } else { target.focus(); }
      });
      target.addEventListener('input', function () {
        var match = '';
        for (var i = 0; i < pick.options.length; i++) {
          if (pick.options[i].value !== '' && parseFloat(pick.options[i].value) === parseFloat(target.value)) { match = pick.options[i].value; break; }
        }
        if (pick.value !== match) pick.value = match;
      });
    }
    form.addEventListener('input', run);
    form.addEventListener('submit', function (e) { e.preventDefault(); run(); });
    run();
  }

  var boxes = document.querySelectorAll('.calc[data-calc]');
  for (var i = 0; i < boxes.length; i++) init(boxes[i]);
  if (typeof module !== 'undefined') module.exports = { F: F, fmt: fmt, benchPos: benchPos };
})();
