/* Lumen8 interactive demo: the simulation behind /demo/ (and its translations).
   An ILLUSTRATIVE screening model, deliberately small: one year of hours, a representative solar resource for each
   sample site, a rule-based battery dispatch and textbook levelised-cost arithmetic. It is not the Lumen8 engine and
   its costs are assumptions for the example, not quotes or benchmarks. Pure functions, no DOM: js/demo.js draws it,
   tools/demo_pages.py runs it under node to print the default results into the static pages.
   Units: kW / kWh (village), MW / MWh (plant); money in USD. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.L8DemoModel = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  var MID = [15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349];   // day of year, middle of each month

  /* small deterministic random numbers, so every visitor (and the static page) sees the same year */
  function rng(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function gauss(r) { return (r() + r() + r() + r() + r() + r() - 3) / Math.sqrt(0.5); }
  function crf(rate, years) { var f = Math.pow(1 + rate, years); return rate * f / (f - 1); }
  function pv(amount, rate, year) { return amount / Math.pow(1 + rate, year); }

  /* hours of daylight in a month at a latitude (degrees) */
  function dayLength(lat, month) {
    var decl = 23.44 * Math.sin(2 * Math.PI * (284 + MID[month]) / 365) * Math.PI / 180;
    var x = -Math.tan(lat * Math.PI / 180) * Math.tan(decl);
    return 24 / Math.PI * Math.acos(Math.max(-1, Math.min(1, x)));
  }

  /* hourly share of a day's sunshine: sin^p between sunrise and sunset, integrated in quarter hours, sums to 1 */
  function solarShape(daylen, p) {
    var rise = 12 - daylen / 2, w = new Array(24), sum = 0;
    for (var h = 0; h < 24; h++) {
      var v = 0;
      for (var q = 0; q < 4; q++) {
        var x = (h + (q + 0.5) / 4 - rise) / daylen;
        if (x > 0 && x < 1) v += Math.pow(Math.sin(Math.PI * x), p);
      }
      w[h] = v; sum += v;
    }
    for (h = 0; h < 24; h++) w[h] /= sum;
    return w;
  }

  /* day-by-day sunshine multipliers with a mean of exactly 1 in every month (the monthly resource is kept) */
  function weather(seed, spread) {
    var r = rng(seed), out = [], z = 0;
    for (var m = 0; m < 12; m++) {
      var d = [], sum = 0;
      for (var i = 0; i < DAYS[m]; i++) {
        z = 0.6 * z + 0.8 * gauss(r);                   // cloudy days come in spells: AR(1), unit variance
        var v = Math.max(0.22, Math.min(1.3, 1 + spread[m] * z));
        d.push(v); sum += v;
      }
      var mean = sum / DAYS[m];
      for (i = 0; i < DAYS[m]; i++) out.push(Math.min(1.4, d[i] / mean));
    }
    return out;
  }

  function norm(a) { var s = 0, i; for (i = 0; i < a.length; i++) s += a[i]; return a.map(function (v) { return v / s; }); }

  /* ------------------------------------------------------------------------------------------ the two sample sites */
  var SITES = {
    village: {
      lat: -9.7, households: 180, connections: 190, gridKm: 22, lvKm: 4.6, gensetKW: 30, inverterKW: 60,
      // global horizontal irradiation, kWh/m2 per day, Jan..Dec: a dry, bright island in the southern tropics
      ghi: [5.0, 5.1, 5.4, 5.5, 5.3, 5.0, 5.3, 5.9, 6.4, 6.5, 6.0, 5.2],
      spread: [0.26, 0.26, 0.22, 0.16, 0.12, 0.1, 0.1, 0.08, 0.08, 0.1, 0.16, 0.24],
      pr: 0.75,                                   // performance ratio: heat, soiling, wiring, conversion
      // demand, kWh per day: homes, productive use (rice mill, ice, workshops), public (school, health post, lights)
      demand: { homes: 162, productive: 45, publicDay: 8.4, lights: 9.6 },
      homesShape: norm([1.2, 1.0, 0.9, 0.9, 1.0, 1.6, 2.2, 1.8, 1.3, 1.1, 1.1, 1.2, 1.3, 1.2, 1.1, 1.2, 1.6, 3.0, 5.2, 5.6, 4.8, 3.4, 2.2, 1.5]),
      prodShape: norm([0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0.6, 1, 1, 1, 0.8, 0, 0, 0, 0, 0, 0, 0]),
      publicShape: norm([0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
      lightShape: norm([1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]),
      battery: { eta: 0.9, socMin: 0.1, cRate: 0.5, cycleLife: 4000, calendarYears: 12 },
      fuelLperKWh: 0.3,
      cost: { pv: 720, batt: 380, pcs: 320, genset: 450, lvPerKm: 11000, perConnection: 165, bosShare: 0.15,
              devShare: 0.08, omShare: 0.02, dieselOM: 0.03, fuel: 1.10, battReplaceShare: 0.6,
              gridMvPerKm: 16000, gridTransformers: 25000 },
      life: 20,
      defaults: { pv: 75, batt: 240, wacc: 0.10 },
      ranges: { pv: [30, 180, 5], batt: [0, 700, 10], wacc: [0.04, 0.14, 0.005] }
    },
    utility: {
      lat: -8.6, parcelHa: 190, buildableHa: 150, haPerMWp: 1.4, gridKm: 8, exportMW: 75, bessHours: 4,
      ghi: [4.7, 4.8, 5.0, 5.1, 5.0, 4.8, 5.1, 5.6, 6.0, 6.1, 5.6, 4.8],
      spread: [0.24, 0.24, 0.2, 0.15, 0.12, 0.1, 0.1, 0.08, 0.08, 0.1, 0.15, 0.22],
      poa: 1.0,                                   // fixed racks at 10 degrees: plane-of-array gain is negligible here
      pr: 0.78,
      eveningFrom: 18, eveningTo: 22,             // the battery returns its energy in these hours (18:00 to 22:00)
      chargeFrom: 9, chargeTo: 15,
      battery: { eta: 0.87, socMin: 0.05 },
      degradation: 0.005,
      cost: { pv: 560000, bess: 240000, grid: 9000000, devShare: 0.07, omPV: 9000, omBessShare: 0.015,
              augmentYear: 12, augmentShare: 0.45 },
      life: 25,
      defaults: { pv: 100, bess: 160, wacc: 0.09 },
      ranges: { pv: [40, 105, 1], bess: [0, 320, 10], wacc: [0.05, 0.14, 0.005] }
    }
  };

  var WX = { village: weather(20261210, SITES.village.spread), utility: weather(8620261, SITES.utility.spread) };

  function monthOfDay(d) { var m = 0, acc = DAYS[0]; while (d >= acc) { m++; acc += DAYS[m]; } return m; }

  function emptyProfiles(keys) {
    var o = {};
    keys.forEach(function (k) { o[k] = []; for (var m = 0; m < 12; m++) o[k].push(new Array(24).fill(0)); });
    return o;
  }

  /* --------------------------------------------------------------------------------------------- village mini-grid */
  function village(input) {
    var S = SITES.village, B = S.battery, C = S.cost;
    var kWp = input.pv, kWh = input.batt, wacc = input.wacc;
    var shapes = [], m;
    for (m = 0; m < 12; m++) shapes.push(solarShape(dayLength(S.lat, m), 1.3));
    var cap = kWh, socMin = cap * B.socMin, soc = cap * 0.5, half = Math.sqrt(B.eta);
    var pBatt = Math.min(S.inverterKW, cap * B.cRate);
    var keys = ['load', 'pvDirect', 'battOut', 'battIn', 'diesel', 'curtail', 'unmet', 'soc', 'pvAvail'];
    var prof, tot, dl = rng(77);
    for (var pass = 0; pass < 2; pass++) {               // the first pass only settles the battery's state of charge
      prof = emptyProfiles(keys);
      tot = { load: 0, pvAvail: 0, pvDirect: 0, battOut: 0, battIn: 0, diesel: 0, curtail: 0, unmet: 0 };
      dl = rng(77);
      for (var d = 0; d < 365; d++) {
        m = monthOfDay(d);
        var sun = S.ghi[m] * WX.village[d] * kWp * S.pr, scale = 1 + 0.05 * gauss(dl), n = DAYS[m];
        for (var h = 0; h < 24; h++) {
          var load = scale * (S.demand.homes * S.homesShape[h] + S.demand.productive * S.prodShape[h] +
                     S.demand.publicDay * S.publicShape[h] + S.demand.lights * S.lightShape[h]);
          var avail = sun * shapes[m][h];
          var direct = Math.min(avail, load, S.inverterKW);
          var surplus = avail - direct, need = load - direct;
          var charge = Math.min(surplus, pBatt, Math.max(0, (cap - soc) / half));
          soc += charge * half;
          var curtail = surplus - charge;
          var out = Math.min(need, pBatt, Math.max(0, (soc - socMin) * half));
          soc -= out / half; need -= out;
          var diesel = Math.min(need, S.gensetKW); need -= diesel;
          if (pass === 1) {
            tot.load += load; tot.pvAvail += avail; tot.pvDirect += direct; tot.battIn += charge; tot.battOut += out;
            tot.diesel += diesel; tot.curtail += curtail; tot.unmet += need;
            prof.load[m][h] += load / n; prof.pvDirect[m][h] += direct / n; prof.battOut[m][h] += out / n;
            prof.battIn[m][h] += charge / n; prof.diesel[m][h] += diesel / n; prof.curtail[m][h] += curtail / n;
            prof.unmet[m][h] += need / n; prof.soc[m][h] += (cap ? soc / cap : 0) / n; prof.pvAvail[m][h] += avail / n;
          }
        }
      }
    }
    var served = tot.load - tot.unmet;
    var usable = cap * (1 - B.socMin);
    var cycles = usable ? tot.battOut / usable : 0;
    var battLife = cap ? Math.min(B.calendarYears, B.cycleLife / Math.max(cycles, 1)) : S.life;
    var capex = {
      pv: kWp * C.pv, batt: kWh * C.batt, pcs: S.inverterKW * C.pcs, genset: S.gensetKW * C.genset,
      lv: S.lvKm * C.lvPerKm, conn: S.connections * C.perConnection
    };
    capex.bos = C.bosShare * (capex.pv + capex.batt + capex.pcs + capex.genset);
    var sub = capex.pv + capex.batt + capex.pcs + capex.genset + capex.lv + capex.conn + capex.bos;
    capex.dev = C.devShare * sub;
    var total = sub + capex.dev;
    var k = crf(wacc, S.life), repl = 0;
    for (var y = battLife; cap && y < S.life - 0.5; y += battLife) repl += pv(capex.batt * C.battReplaceShare, wacc, Math.round(y));
    var fuelL = tot.diesel * S.fuelLperKWh;
    var opex = C.omShare * total + C.dieselOM * tot.diesel + fuelL * C.fuel;
    var annual = total * k + repl * k + opex;
    var gridExt = S.gridKm * C.gridMvPerKm + capex.lv + capex.conn + C.gridTransformers;
    return {
      scenario: 'village', input: { pv: kWp, batt: kWh, wacc: wacc }, site: S,
      energy: {
        demand: tot.load, served: served, pvAvail: tot.pvAvail, pvUsed: tot.pvDirect + tot.battIn,
        pvDirect: tot.pvDirect, battOut: tot.battOut, diesel: tot.diesel, curtail: tot.curtail, unmet: tot.unmet,
        renewableShare: served ? 1 - tot.diesel / served : 0, unmetShare: tot.unmet / tot.load,
        curtailShare: tot.pvAvail ? tot.curtail / tot.pvAvail : 0, cycles: cycles, fuelL: fuelL, battLife: battLife,
        peakKW: Math.max.apply(null, prof.load.map(function (d) { return Math.max.apply(null, d); }))
      },
      capex: capex, capexTotal: total, perConnection: total / S.connections, opex: opex,
      lcoe: annual / served, gridExtension: gridExt, profiles: prof,
      ghiYear: S.ghi.reduce(function (s, v, i) { return s + v * DAYS[i]; }, 0)
    };
  }

  /* -------------------------------------------------------------------------------------- utility-scale PV + BESS */
  function utility(input) {
    var S = SITES.utility, B = S.battery, C = S.cost;
    var mwp = input.pv, mwh = input.bess, wacc = input.wacc, mw = mwh / S.bessHours;
    var shapes = [], m;
    for (m = 0; m < 12; m++) shapes.push(solarShape(dayLength(S.lat, m), 1.6));
    var half = Math.sqrt(B.eta), socMin = mwh * B.socMin;
    var keys = ['pvAC', 'clip', 'toGrid', 'battIn', 'battOut', 'export'];
    var prof = emptyProfiles(keys);
    var tot = { pvDC: 0, clip: 0, pvAC: 0, battIn: 0, battOut: 0, exported: 0, evening: 0 };
    for (var d = 0; d < 365; d++) {
      m = monthOfDay(d);
      var sun = S.ghi[m] * WX.utility[d] * S.poa * mwp * S.pr, n = DAYS[m], soc = socMin;
      // the battery is planned a day ahead: charge in the window, split evenly over the evening hours
      for (var h = 0; h < 24; h++) {
        var dc = sun * shapes[m][h];
        var ac = Math.min(dc, S.exportMW), clip = dc - ac;
        var charge = 0, out = 0;
        if (h >= S.chargeFrom && h < S.chargeTo && mwh)    // spread the charge over the window, not first come
          charge = Math.min(ac, mw, Math.max(0, (mwh - soc) / half) / (S.chargeTo - h));
        soc += charge * half;
        if (h >= S.eveningFrom && h < S.eveningTo && mwh) {
          var left = S.eveningTo - h;
          out = Math.min(mw, Math.max(0, (soc - socMin) * half) / left, Math.max(0, S.exportMW - (ac - charge)));
          soc -= out / half;
        }
        var exp = ac - charge + out;
        tot.pvDC += dc; tot.clip += clip; tot.pvAC += ac; tot.battIn += charge; tot.battOut += out; tot.exported += exp;
        if (h >= S.eveningFrom && h < S.eveningTo) tot.evening += exp;
        prof.pvAC[m][h] += ac / n; prof.clip[m][h] += clip / n; prof.toGrid[m][h] += (ac - charge) / n;
        prof.battIn[m][h] += charge / n; prof.battOut[m][h] += out / n; prof.export[m][h] += exp / n;
      }
    }
    var capexPV = mwp * C.pv, capexB = mwh * C.bess, grid = C.grid;
    var devPV = C.devShare * (capexPV + grid), devB = C.devShare * capexB;
    var capex = { pv: capexPV, bess: capexB, grid: grid, dev: devPV + devB };
    var total = capexPV + capexB + grid + devPV + devB;
    var k = crf(wacc, S.life), lev = 0;
    for (var y = 1; y <= S.life; y++) lev += Math.pow(1 - S.degradation, y - 1) / Math.pow(1 + wacc, y);
    var energyFactor = lev * k;                         // levelised share of first-year energy (degradation)
    var annPV = (capexPV + grid + devPV) * k + C.omPV * mwp;
    var annB = mwh ? (capexB + devB) * k + C.omBessShare * capexB + pv(capexB * C.augmentShare, wacc, C.augmentYear) * k : 0;
    var pvOnlyMWh = (tot.pvAC) * energyFactor;
    var allMWh = tot.exported * energyFactor;
    var cycles = mwh ? tot.battOut / (mwh * (1 - B.socMin)) : 0;
    return {
      scenario: 'utility', input: { pv: mwp, bess: mwh, wacc: wacc }, site: S, bessMW: mw,
      energy: {
        pvDC: tot.pvDC, clip: tot.clip, clipShare: tot.pvDC ? tot.clip / tot.pvDC : 0, pvAC: tot.pvAC,
        exported: tot.exported, battIn: tot.battIn, battOut: tot.battOut, evening: tot.evening,
        eveningShare: tot.exported ? tot.evening / tot.exported : 0, specificYield: tot.pvAC / mwp * 1000 / 1000,
        capacityFactor: tot.exported / (S.exportMW * 8760), cycles: cycles, landHa: mwp * S.haPerMWp,
        battLoss: tot.battIn - tot.battOut
      },
      capex: capex, capexTotal: total, opex: C.omPV * mwp + (mwh ? C.omBessShare * capexB : 0),
      lcoePV: annPV / pvOnlyMWh, lcoe: (annPV + annB) / allMWh,
      shiftCost: tot.battOut ? annB / (tot.battOut * energyFactor) : 0,
      profiles: prof, ghiYear: S.ghi.reduce(function (s, v, i) { return s + v * DAYS[i]; }, 0)
    };
  }

  function run(scenario, input) {
    var S = SITES[scenario];
    var i = {}; Object.keys(S.defaults).forEach(function (k) { i[k] = input && input[k] != null ? +input[k] : S.defaults[k]; });
    return scenario === 'village' ? village(i) : utility(i);
  }

  return { SITES: SITES, DAYS: DAYS, run: run, crf: crf, dayLength: dayLength };
});
