/* Lumen8 interactive demo (/demo/ and /<lang>/demo/): two illustrative sample sites stepped through
   site -> resource -> layout -> energy yield -> finance. Vanilla JS, no libraries, no network calls: the model is
   js/demo-model.js and the words come from the page (<script type="application/json" id="demo-i18n">).
   Charts are inline SVG coloured by CSS variables, so day and night themes both work. */
(function () {
  'use strict';
  var M = window.L8DemoModel;
  var app = document.getElementById('demo-app');
  var src = document.getElementById('demo-i18n');
  if (!M || !app || !src) return;
  var I = JSON.parse(src.textContent), T = I.t, LANG = I.lang;
  var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ------------------------------------------------------------------------------------------------ formatting */
  function t(key, vars) {
    var s = T[key] != null ? T[key] : key;
    if (vars) s = s.replace(/\{(\w+)\}/g, function (m, k) { return vars[k] != null ? vars[k] : m; });
    return s;
  }
  var NF = {};
  function n(v, dp) {
    dp = dp || 0;
    if (!NF[dp]) NF[dp] = new Intl.NumberFormat(LANG, { minimumFractionDigits: dp, maximumFractionDigits: dp });
    return NF[dp].format(v);
  }
  function usd(v, dp) {
    return new Intl.NumberFormat(LANG, { style: 'currency', currency: 'USD', minimumFractionDigits: dp || 0,
      maximumFractionDigits: dp || 0 }).format(v);
  }
  function usdBig(v) {
    if (Math.abs(v) >= 1e6) return new Intl.NumberFormat(LANG, { style: 'currency', currency: 'USD', notation: 'compact',
      maximumFractionDigits: 1, minimumFractionDigits: 1 }).format(v);
    return usd(Math.round(v / 1000) * 1000);
  }
  function pct(v, dp) { return new Intl.NumberFormat(LANG, { style: 'percent', minimumFractionDigits: dp || 0, maximumFractionDigits: dp || 0 }).format(v); }
  var MONTHS = [], MONTHS_LONG = [];
  for (var mi = 0; mi < 12; mi++) {
    var dt = new Date(Date.UTC(2026, mi, 15));
    MONTHS.push(dt.toLocaleString(LANG, { month: 'short', timeZone: 'UTC' }).replace('.', ''));
    MONTHS_LONG.push(dt.toLocaleString(LANG, { month: 'long', timeZone: 'UTC' }));
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ----------------------------------------------------------------------------------------------------- state */
  var state = { scen: 'village', step: 0, month: 0, input: { village: {}, utility: {} } };
  var STEPS = ['site', 'resource', 'layout', 'yield', 'finance'];
  var m = /^#(village|utility)-([1-5])$/.exec(location.hash);
  if (m) { state.scen = m[1]; state.step = +m[2] - 1; }
  var result = {};
  function compute() { result[state.scen] = M.run(state.scen, state.input[state.scen]); return result[state.scen]; }
  function R() { return result[state.scen] || compute(); }
  function S() { return M.SITES[state.scen]; }
  function V() { return state.scen === 'village'; }
  // the month shown on the day chart: the dullest month, where the design is tested
  function dullest() { var g = S().ghi, k = 0; for (var i = 1; i < 12; i++) if (g[i] < g[k]) k = i; return k; }
  function brightest() { var g = S().ghi, k = 0; for (var i = 1; i < 12; i++) if (g[i] > g[k]) k = i; return k; }
  state.month = V() ? dullest() : brightest();

  /* -------------------------------------------------------------------------------------------- the skeleton */
  app.innerHTML =
    '<div class="dm-top">' +
      '<div class="dm-scen" role="tablist" aria-label="' + esc(t('scen_label')) + '">' +
        scenTab('village') + scenTab('utility') +
      '</div>' +
      '<p class="dm-badge"><span aria-hidden="true">◆</span> ' + esc(t('illustrative')) + '</p>' +
    '</div>' +
    '<ol class="dm-steps" aria-label="' + esc(t('steps_label')) + '">' +
      STEPS.map(function (s, i) {
        return '<li><button type="button" data-step="' + i + '"><b>0' + (i + 1) + '</b><span>' + esc(t('s' + (i + 1))) + '</span></button></li>';
      }).join('') +
    '</ol>' +
    '<div class="dm-stage" id="dm-panel" role="tabpanel">' +
      '<figure class="dm-fig"><div class="dm-svg"></div><div class="dm-legend"></div><figcaption class="dm-cap"></figcaption></figure>' +
      '<div class="dm-side">' +
        '<p class="dm-k"></p><h2 class="dm-h" tabindex="-1"></h2><p class="dm-p"></p>' +
        '<div class="dm-ctrl"></div>' +
        '<dl class="dm-kpis" aria-live="polite"></dl>' +
        '<div class="dm-nav"><button type="button" class="btn ghost sm" data-go="-1"><span>' + esc(t('prev')) +
        '</span></button><span class="dm-count"></span><button type="button" class="btn primary sm" data-go="1"><span>' +
        esc(t('next')) + '</span></button><a class="btn primary sm dm-run" href="' + esc(I.study || '/studies.html#request') + '"><span>' +
        esc(t('cta_run')) + '</span></a></div>' +
      '</div>' +
    '</div>' +
    '<p class="dm-note">' + esc(t('note')) + '</p>';
  app.classList.add('is-live');

  function scenTab(s) {
    var p = s === 'village' ? 'v' : 'u';
    return '<button type="button" role="tab" id="dm-tab-' + s + '" aria-controls="dm-panel" data-scen="' + s + '">' +
      '<b>' + esc(t(p + '_title')) + '</b><small>' + esc(t(p + '_sub')) + '</small></button>';
  }

  var $ = function (sel) { return app.querySelector(sel); };
  var svgBox = $('.dm-svg'), legend = $('.dm-legend'), cap = $('.dm-cap'), kpis = $('.dm-kpis'), ctrl = $('.dm-ctrl');

  /* ------------------------------------------------------------------------------------------- svg helpers */
  var W = 640, H = 400;
  function svg(inner, label) {
    return '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(label) + '" focusable="false">' + inner + '</svg>';
  }
  function txt(x, y, s, cls, anchor) {
    return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" class="' + (cls || 'dm-t') + '"' +
      (anchor ? ' text-anchor="' + anchor + '"' : '') + '>' + esc(s) + '</text>';
  }
  function rnd(seed) { var s = seed; return function () { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; }
  function legendHtml(items) {
    legend.innerHTML = items.map(function (it) {
      return '<span><i class="sw ' + it[0] + '" aria-hidden="true"></i>' + esc(it[1]) + '</span>';
    }).join('');
  }
  function niceStep(v) {
    var p = Math.pow(10, Math.floor(Math.log10(v || 1))), f = v / p;
    return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
  }

  /* ---------------------------------------------------------------------------------------- village drawings */
  var HOUSES = (function () {
    var r = rnd(4242), out = [];
    var clusters = [[250, 175, 62, 80], [405, 150, 48, 60], [335, 275, 52, 50]];
    clusters.forEach(function (c) {
      for (var i = 0; i < c[3]; i++) {
        var a = r() * Math.PI * 2, d = Math.sqrt(r()) * c[2];
        out.push([c[0] + Math.cos(a) * d * 1.25, c[1] + Math.sin(a) * d * 0.8, r() > 0.5 ? 0 : 1]);
      }
    });
    return out;
  })();
  var PH = [318, 200];   // powerhouse, by the school

  function villageBase(withLayout) {
    var s = '';
    s += '<rect class="dm-land" x="0" y="0" width="' + W + '" height="' + H + '"/>';
    s += '<path class="dm-sea" d="M640 250 C 590 270 560 330 520 360 C 490 382 470 400 455 400 L640 400 Z"/>';
    s += txt(585, 375, t('m_sea'), 'dm-t dm-t-sea', 'middle');
    s += '<path class="dm-river" d="M150 0 C 165 80 135 140 175 210 C 205 262 190 330 230 400"/>';
    s += '<path class="dm-road" d="M0 120 C 120 130 200 195 300 205 C 380 212 450 185 560 120 L640 90"/>';
    s += txt(590, 84, t('m_road'), 'dm-t dm-t-dim', 'middle');
    // the medium-voltage line is 22 km away: drawn as an arrow off the map
    s += '<path class="dm-mv" d="M175 140 L 26 70"/><path class="dm-mv-head" d="M26 70 l14 1 l-6 9 z"/>';
    s += txt(18, 52, t('m_mv', { km: n(S().gridKm) }), 'dm-t dm-t-mv');
    HOUSES.forEach(function (h) {
      s += '<rect class="dm-house' + (h[2] ? ' b' : '') + '" x="' + (h[0] - 2.6).toFixed(1) + '" y="' + (h[1] - 2.2).toFixed(1) + '" width="5.2" height="4.4" rx=".8"/>';
    });
    s += poi(300, 214, 'dm-poi-s', t('m_school'), 'end', -10, 18);
    s += poi(420, 172, 'dm-poi-c', t('m_clinic'), 'start', 10, 4);
    s += poi(232, 206, 'dm-poi-m', t('m_mill'), 'end', -8, 4);
    if (withLayout) {
      var r = R(), side = Math.sqrt(r.input.pv) * 3.1, bw = Math.max(6, Math.sqrt(r.input.batt) * 1.4);
      // low-voltage feeders from the powerhouse to the three clusters
      var feeders = ['M318 200 C 290 190 270 180 250 175 C 230 168 215 150 205 132', 'M250 175 C 240 200 230 215 212 226',
        'M318 200 C 350 190 380 165 405 150 C 425 140 440 128 448 118', 'M318 200 C 325 230 330 255 335 275 C 345 300 360 312 372 318',
        'M335 275 C 315 285 300 290 290 300'];
      feeders.forEach(function (d, i) { s += '<path class="dm-lv dm-draw" pathLength="1" style="--d:' + (i * 0.12) + 's" d="' + d + '"/>'; });
      s += '<g class="dm-pop">';
      s += '<rect class="dm-pv" x="' + (PH[0] + 14) + '" y="' + (PH[1] + 10) + '" width="' + side.toFixed(1) + '" height="' + (side * 0.62).toFixed(1) + '"/>';
      for (var g = 1; g < 6; g++) s += '<line class="dm-pv-l" x1="' + (PH[0] + 14) + '" x2="' + (PH[0] + 14 + side).toFixed(1) + '" y1="' + (PH[1] + 10 + side * 0.62 * g / 6).toFixed(1) + '" y2="' + (PH[1] + 10 + side * 0.62 * g / 6).toFixed(1) + '"/>';
      if (r.input.batt) s += '<rect class="dm-batt" x="' + (PH[0] - 4 - bw) + '" y="' + (PH[1] + 12) + '" width="' + bw.toFixed(1) + '" height="10" rx="1.5"/>';
      s += '<rect class="dm-ph" x="' + (PH[0] - 6) + '" y="' + (PH[1] - 6) + '" width="12" height="12" rx="2"/>';
      s += '</g>';
      s += txt(PH[0] + 14, PH[1] + 22 + side * 0.62, t('m_power'), 'dm-t dm-t-hi');
    }
    return s;
  }
  function poi(x, y, cls, label, anchor, dx, dy) {
    return '<circle class="dm-poi ' + cls + '" cx="' + x + '" cy="' + y + '" r="5"/>' + txt(x + dx, y + dy, label, 'dm-t', anchor);
  }

  /* ---------------------------------------------------------------------------------------- utility drawings */
  var PARCEL = 'M120 70 L 400 52 L 470 120 L 492 250 L 430 345 L 205 352 L 120 300 L 96 180 Z';
  function utilityBase(withLayout) {
    var s = '<defs><clipPath id="dm-clip"><path d="' + PARCEL + '"/></clipPath>' +
      '<pattern id="dm-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" class="dm-hatch-l"/></pattern></defs>';
    s += '<rect class="dm-land" x="0" y="0" width="' + W + '" height="' + H + '"/>';
    for (var c = 0; c < 9; c++) {   // contour lines
      var y = 30 + c * 44;
      s += '<path class="dm-contour" d="M0 ' + y + ' C 160 ' + (y - 18) + ' 300 ' + (y + 22) + ' 460 ' + (y - 6) + ' S 600 ' + (y + 10) + ' 640 ' + (y - 4) + '"/>';
    }
    s += '<path class="dm-road" d="M0 330 C 90 320 110 300 120 300 M205 352 C 220 380 260 400 280 400"/>';
    var r = R();
    if (withLayout) {
      // module rows run east-west (the racks face north at this latitude); filled from the north until the land is used
      var share = Math.min(1, r.energy.landHa / S().buildableHa), rows = '', top = 56, bottom = 350, yEnd = top + (bottom - top) * share;
      for (var yy = top + 4; yy < yEnd; yy += 5.2) rows += '<line class="dm-row" x1="90" x2="500" y1="' + yy.toFixed(1) + '" y2="' + yy.toFixed(1) + '"/>';
      s += '<g clip-path="url(#dm-clip)" class="dm-rows">' + rows + '</g>';
      for (var k = 0; k < 8; k++) {
        var iy = top + 22 + k * 38; if (iy > yEnd) break;
        s += '<rect class="dm-inv" x="' + (k % 2 ? 300 : 230) + '" y="' + iy.toFixed(1) + '" width="7" height="7" rx="1"/>';
      }
    }
    // exclusions: a stream with its buffer, and a steep corner
    s += '<path class="dm-buffer" d="M240 40 C 260 120 300 160 290 230 C 282 290 320 330 330 400" />';
    s += '<path class="dm-river" d="M240 40 C 260 120 300 160 290 230 C 282 290 320 330 330 400"/>';
    s += '<path class="dm-steep" d="M400 52 L 470 120 L 480 175 C 440 170 410 120 395 60 Z" fill="url(#dm-hatch)"/>';
    s += '<path class="dm-parcel" d="' + PARCEL + '"/>';
    s += txt(128, 92, t('m_parcel', { ha: n(S().parcelHa) }), 'dm-t dm-t-hi');
    s += txt(474, 196, t('m_steep'), 'dm-t dm-t-dim');
    s += txt(306, 384, t('m_stream'), 'dm-t dm-t-dim');
    // the substation 8 km to the east, off the map
    s += '<path class="dm-mv" d="M492 250 L 616 250"/><path class="dm-mv-head" d="M616 250 l-12 -6 l0 12 z"/>';
    s += txt(630, 236, t('m_sub', { km: n(S().gridKm) }), 'dm-t dm-t-mv', 'end');
    if (withLayout && r.input.bess) {
      var cont = Math.max(1, Math.round(r.input.bess / 4)), cols = 8, b = '';
      for (var i = 0; i < cont; i++) b += '<rect class="dm-batt" x="' + (500 + (i % cols) * 12) + '" y="' + (268 + Math.floor(i / cols) * 9) + '" width="10" height="6" rx="1"/>';
      s += '<g class="dm-pop">' + b + '</g>' + txt(500, 268 + Math.ceil(cont / cols) * 9 + 14, t('m_bess'), 'dm-t dm-t-hi');   // under the containers, clear of the grid label
    }
    return s;
  }

  /* --------------------------------------------------------------------------------------------- the charts */
  function resourceChart() {
    var g = S().ghi, max = 7, x0 = 48, x1 = W - 16, y0 = 24, y1 = H - 44, bw = (x1 - x0) / 12, s = '';
    for (var k = 0; k <= max; k++) {
      var y = y1 - (y1 - y0) * k / max;
      s += '<line class="dm-grid" x1="' + x0 + '" x2="' + x1 + '" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '"/>' + txt(x0 - 8, y + 4, n(k), 'dm-t dm-t-ax', 'end');
    }
    var hi = brightest(), lo = dullest();
    g.forEach(function (v, i) {
      var h = (y1 - y0) * v / max, x = x0 + i * bw + bw * 0.18;
      s += '<rect class="dm-bar' + (i === hi ? ' hi' : i === lo ? ' lo' : '') + '" style="--d:' + (i * 0.03) + 's" x="' + x.toFixed(1) + '" y="' + (y1 - h).toFixed(1) +
        '" width="' + (bw * 0.64).toFixed(1) + '" height="' + h.toFixed(1) + '"><title>' + esc(MONTHS_LONG[i] + ': ' + n(v, 1) + ' kWh/m²') + '</title></rect>';
      s += txt(x + bw * 0.32, y1 - h - 6, n(v, 1), 'dm-t dm-t-val', 'middle');
      s += txt(x + bw * 0.32, y1 + 18, MONTHS[i], 'dm-t dm-t-ax', 'middle');
    });
    s += txt(x0, 14, 'kWh/m² · ' + t('ax_day'), 'dm-t dm-t-ax');
    legendHtml([['c-bar', t('l_ghi')], ['c-hi', t('k_best')], ['c-lo', t('k_worst')]]);
    return svg(s, t('cap_res', { year: n(R().ghiYear) }));
  }

  /* stacked area chart of an average day; series: [class, values(24), sign] */
  function dayChart(series, lines, unit, rightAxis, capY) {
    var x0 = 52, x1 = rightAxis ? W - 48 : W - 16, y0 = 20, y1 = H - 40, pos = new Array(24).fill(0), neg = new Array(24).fill(0);
    series.forEach(function (sr) { for (var h = 0; h < 24; h++) { if (sr[2] < 0) neg[h] += sr[1][h]; else pos[h] += sr[1][h]; } });
    var top = Math.max.apply(null, pos.concat(lines.filter(function (l) { return l[2] !== 'right'; }).map(function (l) { return Math.max.apply(null, l[1]); }), [capY || 0]));
    var bot = Math.max.apply(null, neg);
    var step = niceStep(Math.max(top, bot) * 1.06 / 4);
    var ymax = Math.ceil(top * 1.04 / step) * step, ymin = bot > 0 ? Math.ceil(bot * 1.04 / step) * step : 0;
    var Y = function (v) { return y1 - (y1 - y0) * (v + ymin) / (ymax + ymin); };
    var X = function (h) { return x0 + (x1 - x0) * h / 24; };
    var s = '';
    for (var v = -ymin; v <= ymax + 1e-9; v += step) {
      s += '<line class="dm-grid' + (Math.abs(v) < 1e-9 ? ' z' : '') + '" x1="' + x0 + '" x2="' + x1 + '" y1="' + Y(v).toFixed(1) + '" y2="' + Y(v).toFixed(1) + '"/>' +
        txt(x0 - 8, Y(v) + 4, n(Math.abs(v) < 1e-9 ? 0 : v, step < 1 ? 1 : 0), 'dm-t dm-t-ax', 'end');
    }
    for (var hh = 0; hh <= 24; hh += 3) s += txt(X(hh), y1 + 20, (hh < 10 ? '0' : '') + hh + ':00', 'dm-t dm-t-ax', hh === 0 ? 'start' : hh === 24 ? 'end' : 'middle');
    s += txt(x0, 12, unit, 'dm-t dm-t-ax');
    // steps: each hour is a flat block, which is what an hourly simulation is
    var accP = new Array(24).fill(0), accN = new Array(24).fill(0), paths = '';
    series.forEach(function (sr, si) {
      var acc = sr[2] < 0 ? accN : accP, sign = sr[2] < 0 ? -1 : 1, up = '', down = '';
      for (var h = 0; h < 24; h++) {
        var a = acc[h] * sign, b = (acc[h] + sr[1][h]) * sign;
        up += (h ? ' L' : 'M') + X(h).toFixed(1) + ' ' + Y(b).toFixed(1) + ' L' + X(h + 1).toFixed(1) + ' ' + Y(b).toFixed(1);
        down = ' L' + X(h + 1).toFixed(1) + ' ' + Y(a).toFixed(1) + ' L' + X(h).toFixed(1) + ' ' + Y(a).toFixed(1) + down;
        acc[h] += sr[1][h];
      }
      paths += '<path class="dm-area ' + sr[0] + '" style="--d:' + (si * 0.08) + 's" d="' + up + down + ' Z"/>';
    });
    s += '<g class="dm-areas">' + paths + '</g>';
    if (capY) s += '<line class="dm-cap-l" x1="' + x0 + '" x2="' + x1 + '" y1="' + Y(capY).toFixed(1) + '" y2="' + Y(capY).toFixed(1) + '"/>' +
      txt(x1 - 4, Y(capY) - 6, t('l_cap') + ' ' + n(capY) + ' MW', 'dm-t dm-t-hi', 'end');
    lines.forEach(function (l) {
      var d = '', yv = l[2] === 'right' ? function (v) { return y1 - (y1 - y0) * v; } : Y;
      for (var h = 0; h < 24; h++) d += (h ? ' L' : 'M') + X(h + 0.5).toFixed(1) + ' ' + yv(l[1][h]).toFixed(1);
      s += '<path class="dm-line ' + l[0] + ' dm-draw" pathLength="1" d="' + d + '"/>';
    });
    if (rightAxis) for (var q = 0; q <= 4; q++) s += txt(x1 + 8, y1 - (y1 - y0) * q / 4 + 4, pct(q / 4), 'dm-t dm-t-ax dm-t-soc');
    return s;
  }

  function villageDay() {
    var r = R(), p = r.profiles, mo = state.month;
    var s = dayChart([['c-pv', p.pvDirect[mo], 1], ['c-bo', p.battOut[mo], 1], ['c-dg', p.diesel[mo], 1],
      ['c-cu', p.curtail[mo], 1], ['c-bi', p.battIn[mo], -1]],
    [['c-load', p.load[mo]], ['c-soc', p.soc[mo], 'right']], 'kW', true);
    legendHtml([['c-pv', t('l_pv_direct')], ['c-bo', t('l_batt_out')], ['c-dg', t('l_diesel')], ['c-cu', t('l_curt')],
      ['c-bi', t('l_batt_in')], ['c-load', t('l_load')], ['c-soc', t('l_soc')]]);
    var sum = function (a) { return a.reduce(function (x, y) { return x + y; }, 0); };
    return svg(s, t('cap_day_v', { month: MONTHS_LONG[mo], load: n(sum(p.load[mo])), pv: n(sum(p.pvDirect[mo])),
      batt: n(sum(p.battOut[mo])), gen: n(sum(p.diesel[mo])) }));
  }
  function utilityDay() {
    var r = R(), p = r.profiles, mo = state.month;
    var s = dayChart([['c-pv', p.toGrid[mo], 1], ['c-bo', p.battOut[mo], 1], ['c-cu', p.clip[mo], 1], ['c-bi', p.battIn[mo], -1]],
      [['c-load', p.pvAC[mo]]], 'MW', false, S().exportMW);
    legendHtml([['c-pv', t('l_pv_grid')], ['c-bo', t('l_batt_out')], ['c-cu', t('l_clip')], ['c-bi', t('l_batt_in')], ['c-load', t('l_pv_total')]]);
    var sum = function (a, f, to) { var x = 0; for (var h = f || 0; h < (to || 24); h++) x += a[h]; return x; };
    return svg(s, t('cap_day_u', { month: MONTHS_LONG[mo], exp: n(sum(p.export[mo])), eve: n(sum(p.export[mo], S().eveningFrom, S().eveningTo)) }));
  }

  function financeChart() {
    var r = R(), c = r.capex, v = V();
    var items = v ? [['pv', 'x_pv'], ['batt', 'x_batt'], ['pcs', 'x_pcs'], ['genset', 'x_gen'], ['lv', 'x_lv'], ['conn', 'x_conn'], ['bos', 'x_bos'], ['dev', 'x_dev']]
      : [['pv', 'x_pv'], ['bess', 'x_bess'], ['grid', 'x_grid'], ['dev', 'x_dev']];
    var cls = ['c-pv', 'c-bo', 'c-f3', 'c-dg', 'c-f5', 'c-f6', 'c-f7', 'c-f8'];
    var x0 = 16, x1 = W - 16, s = '', total = r.capexTotal, x = x0, y = 46, hBar = 34;
    s += txt(x0, 28, t('k_capex') + ': ' + (v ? usd(Math.round(total / 1000) * 1000) : usdBig(total)), 'dm-t dm-t-big');
    items.forEach(function (it, i) {
      var w = (x1 - x0) * (c[it[0]] || 0) / total;
      if (w > 0) s += '<rect class="dm-seg ' + cls[i] + '" style="--d:' + (i * 0.05) + 's" x="' + x.toFixed(1) + '" y="' + y + '" width="' + Math.max(0, w - 1.5).toFixed(1) + '" height="' + hBar + '"><title>' + esc(t(it[1]) + ': ' + (v ? usd(c[it[0]]) : usdBig(c[it[0]]))) + '</title></rect>';
      x += w;
    });
    // the itemised list under the bar, two columns
    items.forEach(function (it, i) {
      var col = i % 2, row = Math.floor(i / 2), lx = x0 + col * (W / 2), ly = y + hBar + 30 + row * 24;
      s += '<rect class="dm-seg ' + cls[i] + '" x="' + lx + '" y="' + (ly - 10) + '" width="10" height="10" rx="2"/>' +
        txt(lx + 16, ly, t(it[1]), 'dm-t') + txt(lx + W / 2 - 40, ly, v ? usd(Math.round((c[it[0]] || 0) / 100) * 100) : usdBig(c[it[0]] || 0), 'dm-t dm-t-val', 'end');
    });
    // comparison bars
    var by = y + hBar + 30 + Math.ceil(items.length / 2) * 24 + 26, bars;
    if (v) bars = [[t('l_minigrid'), total, 'c-pv', usd(Math.round(total / 1000) * 1000)], [t('l_gridext', { km: n(S().gridKm) }), r.gridExtension, 'c-f7', usd(Math.round(r.gridExtension / 1000) * 1000)]];
    else bars = [[t('k_lcoe_pv'), r.lcoePV, 'c-pv', usd(r.lcoePV) + '/MWh'], [t('k_lcoe_all'), r.lcoe, 'c-bo', usd(r.lcoe) + '/MWh']];
    var bmax = Math.max(bars[0][1], bars[1][1]) * 1.05;
    s += txt(x0, by - 8, v ? t('k_cmp_v') : t('k_cmp_u'), 'dm-t dm-t-hi');
    bars.forEach(function (b, i) {
      var yy = by + i * 40, w = (x1 - x0 - 190 - 96) * b[1] / bmax;
      s += txt(x0, yy + 20, b[0], 'dm-t') + '<rect class="dm-seg ' + b[2] + '" style="--d:' + (0.3 + i * 0.08) + 's" x="' + (x0 + 190) + '" y="' + (yy + 6) + '" width="' + w.toFixed(1) + '" height="20" rx="3"/>' +
        txt(x0 + 196 + w, yy + 21, b[3], 'dm-t dm-t-val');
    });
    legend.innerHTML = '';
    return svg(s, v ? t('cap_fin_v', { capex: usd(Math.round(total / 1000) * 1000), lcoe: usd(r.lcoe, 2), grid: usd(Math.round(r.gridExtension / 1000) * 1000) })
      : t('cap_fin_u', { capex: usdBig(total), pv: usd(r.lcoePV), all: usd(r.lcoe) }));
  }

  /* ----------------------------------------------------------------------------------------------- the KPIs */
  function kpiList() {
    var r = R(), e = r.energy, s = S(), v = V(), st = state.step;
    if (v) {
      if (st === 0) return [[t('k_households'), n(s.households)], [t('k_connections'), n(s.connections)], [t('k_grid'), n(s.gridKm) + ' km'],
        [t('k_demand'), n(e.demand / 365) + ' kWh'], [t('k_peak'), n(e.peakKW) + ' kW']];
      if (st === 1) return [[t('k_ghi'), n(r.ghiYear) + ' kWh/m²'], [t('k_best'), MONTHS_LONG[brightest()] + ' · ' + n(s.ghi[brightest()], 1)], [t('k_worst'), MONTHS_LONG[dullest()] + ' · ' + n(s.ghi[dullest()], 1)]];
      if (st === 2) return [[t('k_pv'), n(r.input.pv) + ' ' + t('u_kwp')], [t('k_batt'), n(r.input.batt) + ' kWh'], [t('k_inv'), n(s.inverterKW) + ' kW'],
        [t('k_gen'), n(s.gensetKW) + ' kW'], [t('k_lv'), n(s.lvKm, 1) + ' km']];
      if (st === 3) return [[t('k_ren'), pct(e.renewableShare, 1)], [t('k_unmet'), pct(e.unmetShare, 1)], [t('k_curt'), pct(e.curtailShare)],
        [t('k_cycles'), n(e.cycles)], [t('k_fuel'), t('py', { v: n(Math.round(e.fuelL / 10) * 10) + ' L' })]];
      return [[t('k_lcoe'), usd(r.lcoe, 2) + '/kWh', 'big'], [t('k_capex'), usd(Math.round(r.capexTotal / 1000) * 1000)], [t('k_perconn'), usd(Math.round(r.perConnection / 10) * 10)],
        [t('k_opex'), t('py', { v: usd(Math.round(r.opex / 100) * 100) })], [t('k_gridext'), usd(Math.round(r.gridExtension / 1000) * 1000)]];
    }
    if (st === 0) return [[t('k_parcel'), n(s.parcelHa) + ' ha'], [t('k_buildable'), n(s.buildableHa) + ' ha'], [t('k_grid'), n(s.gridKm) + ' km · 150 kV'], [t('k_export'), n(s.exportMW) + ' MW']];
    if (st === 1) return [[t('k_ghi'), n(r.ghiYear) + ' kWh/m²'], [t('k_best'), MONTHS_LONG[brightest()] + ' · ' + n(s.ghi[brightest()], 1)], [t('k_worst'), MONTHS_LONG[dullest()] + ' · ' + n(s.ghi[dullest()], 1)]];
    if (st === 2) return [[t('k_pv'), n(r.input.pv) + ' ' + t('u_mwp')], [t('k_land'), n(e.landHa) + ' ha'], [t('k_bess'), n(r.bessMW) + ' MW · ' + n(r.input.bess) + ' MWh'],
      [t('k_dcac'), n(r.input.pv / s.exportMW, 2)]];
    if (st === 3) return [[t('k_energy'), t('py', { v: n(e.exported / 1000) + ' GWh' })], [t('k_spec'), n(e.specificYield) + ' kWh/' + t('u_kwp')], [t('k_cf'), pct(e.capacityFactor, 1)],
      [t('k_evening'), pct(e.eveningShare)], [t('k_cycles'), n(e.cycles)]];
    return [[t('k_lcoe_all'), usd(r.lcoe) + '/MWh', 'big'], [t('k_lcoe_pv'), usd(r.lcoePV) + '/MWh'], [t('k_capex'), usdBig(r.capexTotal)],
      [t('k_shift'), r.input.bess ? usd(r.shiftCost) + '/MWh' : '–'], [t('k_opex'), t('py', { v: usdBig(r.opex) })]];
  }

  /* --------------------------------------------------------------------------------------------- the controls */
  function slider(key, label, unit, fmt) {
    var s = S(), rg = s.ranges[key], val = state.input[state.scen][key] != null ? state.input[state.scen][key] : s.defaults[key];
    return '<label class="dm-sl"><span>' + esc(label) + '<output>' + esc(fmt(val) + unit) + '</output></span>' +
      '<input type="range" data-k="' + key + '" min="' + rg[0] + '" max="' + rg[1] + '" step="' + rg[2] + '" value="' + val + '"></label>';
  }
  var FMT = { pv: function (v) { return n(v); }, batt: function (v) { return n(v); }, bess: function (v) { return n(v); },
    wacc: function (v) { return pct(v, 1); } };
  var UNIT = { village: { pv: ' ' + t('u_kwp'), batt: ' kWh' }, utility: { pv: ' ' + t('u_mwp'), bess: ' MWh' } };
  function controls() {
    var st = state.step, out = '', v = V();
    if (st === 3) {
      out += '<div class="dm-months" role="group" aria-label="' + esc(t('month_label')) + '"><span>' + esc(t('month_label')) + '</span>' +
        MONTHS.map(function (mn, i) { return '<button type="button" data-month="' + i + '" aria-pressed="' + (i === state.month) + '" aria-label="' + esc(MONTHS_LONG[i]) + '">' + esc(mn) + '</button>'; }).join('') + '</div>';
    }
    if (st >= 2) {
      out += slider('pv', t('c_pv'), UNIT[state.scen].pv, FMT.pv);
      out += v ? slider('batt', t('c_batt'), UNIT.village.batt, FMT.batt) : slider('bess', t('c_bess'), UNIT.utility.bess, FMT.bess);
    }
    if (st === 4) out += slider('wacc', t('c_wacc'), '', FMT.wacc);
    if (st >= 2) out += '<button type="button" class="dm-reset">' + esc(t('reset')) + '</button>';
    ctrl.innerHTML = out;
  }

  /* -------------------------------------------------------------------------------------------------- render */
  function draw(animate) {
    var v = V(), st = state.step, html;
    if (st === 0 || st === 2) {
      html = svg(v ? villageBase(st === 2) : utilityBase(st === 2), t((st === 0 ? 'cap_site_' : 'cap_layout_') + (v ? 'v' : 'u')));
      legendHtml(st === 0 ? (v ? [['c-house', t('m_homes')], ['c-poi', t('m_public')], ['c-mv', t('m_mvl')]] : [['c-parcel', t('m_parcel_l')], ['c-excl', t('m_excl')], ['c-mv', t('m_mvl')]])
        : (v ? [['c-pv', t('k_pv')], ['c-batt', t('k_batt')], ['c-lv', t('m_lv')], ['c-house', t('m_homes')]] : [['c-row', t('m_rows')], ['c-inv', t('m_inv')], ['c-batt', t('m_bess')], ['c-excl', t('m_excl')]]));
    } else if (st === 1) html = resourceChart();
    else if (st === 3) html = v ? villageDay() : utilityDay();
    else html = financeChart();
    svgBox.innerHTML = html;
    var lbl = svgBox.querySelector('svg').getAttribute('aria-label');
    cap.textContent = lbl;
    if (animate && !REDUCED) {
      svgBox.classList.remove('go'); void svgBox.offsetWidth; svgBox.classList.add('go');
    } else svgBox.classList.add('go', 'still');
    kpis.innerHTML = kpiList().map(function (k) {
      return '<div' + (k[2] ? ' class="' + k[2] + '"' : '') + '><dt>' + esc(k[0]) + '</dt><dd>' + esc(k[1]) + '</dd></div>';
    }).join('');
  }

  function render(focus) {
    var p = V() ? 'v' : 'u', st = state.step;
    app.querySelectorAll('[data-scen]').forEach(function (b) {
      var on = b.dataset.scen === state.scen;
      b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1;
    });
    $('#dm-panel').setAttribute('aria-labelledby', 'dm-tab-' + state.scen);
    app.querySelectorAll('[data-step]').forEach(function (b) {
      var i = +b.dataset.step;
      if (i === st) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current');
      b.classList.toggle('done', i < st);
    });
    app.style.setProperty('--prog', ((st + 1) / 5).toFixed(2));
    $('.dm-k').textContent = '0' + (st + 1) + ' · ' + t('s' + (st + 1));
    $('.dm-h').textContent = t(p + (st + 1) + '_h');
    $('.dm-p').textContent = t(p + (st + 1) + '_p');
    $('.dm-count').textContent = t('step_n', { n: st + 1 });
    $('[data-go="-1"]').disabled = st === 0;
    $('[data-go="1"]').hidden = st === 4;
    $('.dm-run').hidden = st !== 4;
    controls();
    draw(true);
    try { history.replaceState(null, '', '#' + state.scen + '-' + (st + 1)); } catch (e) { /* file:// or sandbox */ }
    if (focus) $('.dm-h').focus({ preventScroll: true });
    try { if (window.posthog && window.posthog.capture) window.posthog.capture('demo_step', { scenario: state.scen, step: st + 1, lang: LANG }); } catch (e) { /* optional */ }
  }

  /* -------------------------------------------------------------------------------------------------- events */
  app.addEventListener('click', function (ev) {
    var b = ev.target.closest('button');
    if (!b || !app.contains(b)) return;
    if (b.dataset.scen && b.dataset.scen !== state.scen) {
      state.scen = b.dataset.scen; state.month = V() ? dullest() : brightest(); render();
    } else if (b.dataset.step != null) {
      state.step = +b.dataset.step; render(true);
    } else if (b.dataset.go) {
      state.step = Math.max(0, Math.min(4, state.step + +b.dataset.go)); render(true);
    } else if (b.dataset.month != null) {
      state.month = +b.dataset.month;
      ctrl.querySelectorAll('[data-month]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      draw(true);
    } else if (b.classList.contains('dm-reset')) {
      state.input[state.scen] = {}; compute(); controls(); draw(true);
    }
  });
  // arrow keys move between the two scenario tabs (WAI-ARIA tabs pattern)
  $('.dm-scen').addEventListener('keydown', function (ev) {
    if (['ArrowLeft', 'ArrowRight', 'Home', 'End'].indexOf(ev.key) < 0) return;
    ev.preventDefault();
    state.scen = state.scen === 'village' ? 'utility' : 'village';
    if (ev.key === 'Home') state.scen = 'village';
    if (ev.key === 'End') state.scen = 'utility';
    state.month = V() ? dullest() : brightest(); render();
    $('#dm-tab-' + state.scen).focus();
  });
  var pending = 0;
  ctrl.addEventListener('input', function (ev) {
    var el = ev.target;
    if (!el.dataset || !el.dataset.k) return;
    var k = el.dataset.k, val = +el.value;
    state.input[state.scen][k] = val;
    el.parentNode.querySelector('output').textContent = FMT[k](val) + (k === 'wacc' ? '' : UNIT[state.scen][k]);
    cancelAnimationFrame(pending);
    pending = requestAnimationFrame(function () { compute(); draw(false); });
  });

  compute();
  render(false);
})();

/* language switcher: remember the reader's choice; offer (never force) the page in the browser's language */
(function () {
  'use strict';
  var nav = document.querySelector('[data-langs]');
  if (!nav) return;
  var here = document.documentElement.lang;
  nav.addEventListener('click', function (ev) {
    var a = ev.target.closest('a[hreflang]');
    if (a) { try { localStorage.setItem('l8-lang', a.getAttribute('hreflang')); } catch (e) { /* storage blocked */ } }
  });
  var want = null;
  try { want = localStorage.getItem('l8-lang'); } catch (e) { /* storage blocked */ }
  if (!want) {
    var langs = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''];
    for (var i = 0; i < langs.length && !want; i++) {
      var code = String(langs[i]).slice(0, 2).toLowerCase();
      if (nav.querySelector('a[hreflang="' + code + '"]')) want = code;
    }
  }
  if (!want || want === here) return;
  var link = nav.querySelector('a[hreflang="' + want + '"]'), box = document.querySelector('[data-lang-suggest]');
  if (!link || !box) return;
  var said = box.querySelector('[data-say-' + want + ']');
  if (!said) return;
  said.hidden = false;
  box.querySelector('a').href = link.href;
  box.querySelector('a').setAttribute('hreflang', want);
  box.querySelector('a').textContent = link.textContent;
  box.hidden = false;
  box.querySelector('a').addEventListener('click', function () { try { localStorage.setItem('l8-lang', want); } catch (e) { /* blocked */ } });
  box.querySelector('button').addEventListener('click', function () {
    box.hidden = true;
    try { localStorage.setItem('l8-lang', here); } catch (e) { /* blocked */ }
  });
})();
