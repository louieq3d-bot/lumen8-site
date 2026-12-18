/* hero3d.js — the Lumen8 home hero: sunshine turning into money.
   A textured, contoured terrain read from orbit; a coordinate pinned by a
   beam of light; a sun streaming photons onto a tracked array; the array's
   output flowing through an inverter, past the numbers (irradiance × capacity
   × performance ratio → energy × tariff → revenue → IRR) into a rising value
   chart; a pole line carrying current down a road to a village of real houses
   in the foreground; waveforms rolling through the scene. Built on the kit,
   environment, shadows and bloom pass exposed by holo3d.js (window.Holo). The
   whole composition sits in the right half so the headline reads on dark. */
(function () {
  'use strict';
  const cv = document.querySelector('canvas[data-hero3d]');
  if (!cv || typeof THREE === 'undefined' || !window.Holo) return;
  /* L8-SEO-05: reduced motion, data saver and low-end devices keep the still poster; the scene never starts
     (js/lazy3d.js already skips this file there; this holds if it is ever loaded another way) */
  const nav = navigator;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || (nav.connection && nav.connection.saveData) ||
    (nav.deviceMemory && nav.deviceMemory <= 4) || (nav.hardwareConcurrency && nav.hardwareConcurrency <= 4)) return;
  const H = window.Holo, K = H.kit, M = H.mats, TX = H.tex, P = H.P;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* built once the lettering face is loaded: the board and captions are drawn into canvases */
  const boot = () => {
  /* the hero draws through the site's one shared renderer and blits into its own canvas */
  const R = H.acquire(); if (!R) return; const renderer = R.renderer, post = R.post, blit = cv.getContext(R.off ? 'bitmaprenderer' : '2d');
  const field = document.querySelector('canvas[data-field]'); if (field) field.style.display = 'none';
  /* the still poster (index.html, lazy3d.js) fades out once the scene has drawn a couple of frames */
  requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => { const h = cv.closest('.hero'); if (h) { h.classList.add('is-3d'); const ps = h.querySelector('.hero-poster'); if (ps) ps.style.opacity = '0'; } }, 120)));
  const Q = H.Q;
  const scene = new THREE.Scene(); scene.fog = new THREE.FogExp2(0x04060c, 0.0017);
  const camera = new THREE.PerspectiveCamera(42, 1, 1, 900);
  const rig = new THREE.Group(); rig.add(camera); scene.add(rig);
  H.lightRig(scene, 70, true);
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const hash = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
  const lerp = (a, b, t) => a + (b - a) * t, smo = (t) => t * t * (3 - 2 * t);
  const noise = (x, y) => { const ix = Math.floor(x), iy = Math.floor(y), fx = smo(x - ix), fy = smo(y - iy); return lerp(lerp(hash(ix, iy), hash(ix + 1, iy), fx), lerp(hash(ix, iy + 1), hash(ix + 1, iy + 1), fx), fy); };
  const terrainH = (x, z) => { let h = 0, a = 9, f = .035; for (let o = 0; o < 4; o++) { h += (noise(x * f + 31, z * f + 17) - .5) * a; a *= .5; f *= 2.1; } const d = Math.hypot(x - 30, z - 5); return h * Math.min(1, Math.max(0, (d - 30) / 50)) - 1.5; };

  /* ---------- terrain: textured earth, wire overlay, survey points, contours ---------- */
  const W = 380, D = 280;
  const geo = new THREE.PlaneGeometry(W, D, 150, 110); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position; for (let i = 0; i < pos.count; i++) pos.setY(i, terrainH(pos.getX(i), pos.getZ(i))); geo.computeVertexNormals();
  const gmap = TX.ground.clone(); gmap.needsUpdate = true; gmap.repeat.set(W / 16, D / 16); const gb = TX.bump.clone(); gb.needsUpdate = true; gb.repeat.set(W / 10, D / 10);
  const fill = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: gmap, emissiveMap: TX.white, roughness: .95, metalness: .05, envMapIntensity: .25, polygonOffset: true, polygonOffsetFactor: 1 })); fill.receiveShadow = true; scene.add(fill);
  scene.add(new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: 0x22d3ee, wireframe: true, transparent: true, opacity: .035, fog: true })));
  const vp = [], vc = []; const cCyan = new THREE.Color(0x67e8f9), cBlue = new THREE.Color(0x93c5fd), cDim = new THREE.Color(0x1a5c6b);
  for (let i = 0; i < pos.count; i += 2) { const x = pos.getX(i), z = pos.getZ(i), d = Math.hypot(x - 20, z); if (Math.random() < Math.max(.06, 1 - d / 120)) { vp.push(x, pos.getY(i) + .3, z); const c = Math.random() < .06 ? cBlue : (d < 80 ? cCyan : cDim); vc.push(c.r, c.g, c.b); } }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.Float32BufferAttribute(vp, 3)); pg.setAttribute('color', new THREE.Float32BufferAttribute(vc, 3));
  scene.add(new THREE.Points(pg, new THREE.PointsMaterial({ size: 1, map: M.sprite(0xffffff, 1).material.map, vertexColors: true, transparent: true, opacity: .6, blending: THREE.AdditiveBlending, depthWrite: false })));
  for (let k = 0; k < 7; k++) { const lvl = -4 + k * 1.6, pts = []; for (let i = 0; i <= 160; i++) { const x = -W / 2 + i / 160 * W; let z = -D / 2 + k * 30; for (let j = 0; j < 6; j++) { const h = terrainH(x, z); z += (lvl - h) * 2.2; } if (Math.abs(z) < D / 2) pts.push(V3(x, terrainH(x, z) + .25, z)); } if (pts.length > 4) scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0x22d3ee, transparent: true, opacity: .14, fog: true }))); }
  const dust = K.dust(110, 180); dust.position.set(30, 2, -10); scene.add(dust);

  /* ---------- the coordinate ---------- */
  const pin = new THREE.Group(); pin.position.set(0, terrainH(0, 0), 0); scene.add(pin);
  const beam = K.beam(70, 0x60a5fa, .7); pin.add(beam);
  const mk0 = K.marker(0x60a5fa, 5.5); mk0.position.y = .4; pin.add(mk0);
  const pinLabel = K.label('-8.6427, 120.0132', '#93c5fd', 13); pinLabel.position.set(2, 9, 0); pin.add(pinLabel);

  /* ---------- the sun ---------- */
  const SUN = V3(96, 60, -104), AC = V3(46, 2.4, -30);
  const sun = K.sun(SUN, AC, reduce ? 0 : 70, 0xdbeafe); scene.add(sun);
  const sunLabel = K.label('GHI 5.4 kWh/m² · day', '#e0f2fe', 16); sunLabel.position.set(SUN.x - 26, SUN.y - 16, SUN.z + 6); scene.add(sunLabel);

  /* ---------- the array: tracker rows on posts, fenced, with an inverter ---------- */
  const arr = K.tracker(9, 30, 5, P.blue, 3); arr.position.set(AC.x, terrainH(AC.x, AC.z) + .2, AC.z); scene.add(arr);
  const ay = terrainH(AC.x, AC.z);
  const fx0 = AC.x - 26, fx1 = AC.x + 26, fz0 = AC.z - 19, fz1 = AC.z + 19;
  scene.add(K.fence([[fx0, ay, fz0], [fx1, ay, fz0], [fx1, ay, fz1], [fx0, ay, fz1], [fx0, ay, fz0]], 0x93c5fd));
  scene.add(K.road([[fx0 - 2, ay + .15, fz1 + 3], [fx1 + 4, ay + .15, fz1 + 3]], 3));
  const pad = K.pad(8, 6, TX.gravel); pad.position.set(fx1 + 5, ay, AC.z + 8); scene.add(pad);
  const inv = K.box(4.2, 2.3, 2.6, M.solid(0xd6e0ec, 0x22d3ee, .3), 0x67e8f9, .7); inv.position.set(fx1 + 5, ay + .16, AC.z + 8); scene.add(inv);
  const invTop = V3(fx1 + 5, ay + 2.6, AC.z + 8);
  arr.userData.xs.forEach((x) => scene.add(K.line([[AC.x + x, ay + .2, AC.z + 15], [AC.x + x, ay + .2, AC.z + 17.5]], 0x67e8f9, .35)));
  scene.add(K.line([[fx0 + 4, ay + .22, AC.z + 17.5], [fx1 + 5, ay + .22, AC.z + 17.5], [fx1 + 5, ay + .22, AC.z + 9.5]], 0x67e8f9, .5));
  const arrLabel = K.label('128 MWp × PR 0.82 · SINGLE-AXIS TRACKING · + 12.6 MW WIND', '#93c5fd', 24); arrLabel.position.set(fx0, ay + 9, fz0 - 2); scene.add(arrLabel);
  // pin → array: two ground conduits
  [[fx0 + 2, fz0 + 6], [fx0 + 2, fz1 - 6]].forEach(([x, z]) => scene.add(K.tube([V3(0, terrainH(0, 0) + .6, 0), V3(x * .5, terrainH(x * .5, z * .5) + 1.4, z * .5), V3(x, terrainH(x, z) + .8, z)], 0x3b82f6, .22, .45, 3, .75)));

  /* ---------- wind on the ridge behind the array: the same engine, another resource ---------- */
  const turbines = []; [[-34, -62, 26], [-10, -78, 28], [18, -94, 30]].forEach(([x, z, hh], i) => { const w = K.windTurbine(hh, 0x67e8f9); w.position.set(x, terrainH(x, z), z); w.rotation.y = .5; w.userData.ph = i * 2.1; scene.add(w); turbines.push(w); });
  const windBase = turbines.map((w) => V3(w.position.x, w.position.y + .6, w.position.z));
  scene.add(K.tube([windBase[2], windBase[1], windBase[0], V3(fx0 - 6, terrainH(fx0 - 6, fz0 - 8) + .8, fz0 - 8), V3(fx0 - 2, ay + 1.2, fz1 - 6)], 0x67e8f9, .2, .5, 4, .8));
  const windLabel = K.label('WIND 3 × 4.2 MW · CAPACITY FACTOR 34%', '#a5f3fc', 20); windLabel.position.set(-22, terrainH(-10, -78) + 40, -78); scene.add(windLabel);

  /* ---------- energy → money: the current, and the board that turns it into revenue ---------- */
  const CX = 72, CZ = -62, cy = terrainH(CX, CZ);
  const BW = 30, HB = 12.6, legH = 2.6, x0 = -BW * .46, x1 = BW * .3, gap = (x1 - x0) / 26, zero = HB * .3, top = HB * .68;
  /* the board's lettering is set for how small it sits in the hero: four figures as large numerals over a chart
     whose bars and cumulative line are real geometry in front of the face */
  const board = K.screen(BW, HB, (x, tw, th) => { const px = (u) => (u + BW / 2) / BW * tw, py = (v) => (1 - v / HB) * th; x.fillStyle = '#070c16'; x.fillRect(0, 0, tw, th); const gr = x.createLinearGradient(0, 0, 0, th); gr.addColorStop(0, 'rgba(52,211,153,.12)'); gr.addColorStop(1, 'rgba(34,211,238,.04)'); x.fillStyle = gr; x.fillRect(0, 0, tw, th);
    const mono = (s, w) => { x.font = (w || 500) + ' ' + s + 'px "JetBrains Mono", monospace'; }; x.textBaseline = 'alphabetic'; x.textAlign = 'left';
    x.fillStyle = '#f1f5fb'; mono(56, 600); x.fillText('REVENUE · 25 YEARS', 64, 84); x.fillStyle = '#6ee7b7'; mono(30); x.textAlign = 'right'; x.fillText('128 MWp + 12.6 MW WIND · P50 · USD', tw - 64, 80); x.textAlign = 'left';
    [['REVENUE / YR', '$13.1M', '#6ee7b7'], ['IRR', '14.2%', '#6ee7b7'], ['NPV', '$48M', '#bfdbfe'], ['DSCR', '1.41', '#bfdbfe']].forEach(([k, v, c], i) => { const X = 64 + i * (tw - 128) / 4; x.fillStyle = '#8391a7'; mono(28); x.fillText(k, X, 150); x.fillStyle = c; mono(72, 600); x.fillText(v, X, 228); });
    x.strokeStyle = 'rgba(103,232,249,.10)'; x.lineWidth = 2; for (let i = 1; i <= 4; i++) { const y = py(zero + (top - zero) * i / 4); x.beginPath(); x.moveTo(px(x0), y); x.lineTo(px(x1), y); x.stroke(); } x.strokeStyle = 'rgba(103,232,249,.7)'; x.lineWidth = 4; x.beginPath(); x.moveTo(px(x0), py(zero)); x.lineTo(px(x1), py(zero)); x.stroke();
    x.fillStyle = '#9aa6ba'; mono(30); x.textAlign = 'center'; for (let yv = 0; yv <= 25; yv += 5) { const X = px(x0 + gap * (yv + .5)); x.fillRect(X - 1.5, py(zero) - 8, 3, 16); x.fillText('Y' + yv, X, py(zero) + 46); } x.textAlign = 'left';
    x.fillStyle = '#34d399'; mono(28, 600); x.fillText('▮ REVENUE / YEAR', px(x1) + 40, py(top) + 40); x.fillStyle = '#67e8f9'; x.fillText('— CUMULATIVE', px(x1) + 40, py(top) + 88); x.fillStyle = '#93c5fd'; mono(28); x.fillText('DEBT REPAID Y12', px(x1) + 40, py(top) + 136);
    x.strokeStyle = 'rgba(103,232,249,.35)'; x.lineWidth = 4; x.strokeRect(6, 6, tw - 12, th - 12); }, legH, 2048);
  board.position.set(CX, cy + .1, CZ); board.rotation.y = -.55; scene.add(board); const bpad = K.pad(36, 10, TX.concrete); bpad.position.set(CX, cy, CZ); bpad.rotation.y = -.55; scene.add(bpad);
  const NB = 25, barH = []; for (let i = 0; i < NB; i++) barH.push((top - zero) * (.42 + i * .016 + Math.sin(i * 1.3) * .04));
  const barsM = new THREE.InstancedMesh(new THREE.BoxGeometry(gap * .58, 1, .8), M.solid(0x34d399, 0x34d399, .5, .95), NB); board.add(barsM);
  const cum = []; let acc = 0; for (let i = 0; i <= NB; i++) { cum.push(V3(x0 + gap * (i + .5), legH + zero + (top - zero) * .92 * acc / 30, .95)); if (i < NB) acc += barH[i] / (top - zero); }
  const cumLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints(cum), new THREE.LineBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: .95 })); board.add(cumLine);
  const boardIn = new THREE.Vector3(); board.updateMatrixWorld(); board.localToWorld(boardIn.set(-BW / 2 - 1, legH + 3, .5));
  const flowPts = [invTop, V3(fx1 + 12, 8, AC.z - 4), V3(64, 10, -36), V3(boardIn.x - 6, boardIn.y + 2, boardIn.z + 6), boardIn];
  const curve = new THREE.CatmullRomCurve3(flowPts); scene.add(K.tube(curve.getPoints(40), 0x22d3ee, .55, .7, 5, .95));
  [['= 214 GWh / yr', fx1 + 14, 12, AC.z - 6], ['× $0.061 / kWh', 66, 15, -38], ['= $13.1 M / yr', boardIn.x - 8, boardIn.y + 7, boardIn.z + 4]].forEach(([tx, x, y, z]) => { const l = K.label(tx, '#a5f3fc', 15); l.position.set(x, y, z); scene.add(l); });
  const NP = 40, flowS = []; for (let i = 0; i < NP; i++) { const s = M.sprite(i % 5 ? 0x67e8f9 : 0xffffff, 1.6 + Math.random() * 1, .95); scene.add(s); flowS.push({ s, u: i / NP, v: .07 + Math.random() * .05 }); }
  /* feeders: the rows' current into the inverter */
  const feeders = []; [-14, 0, 14].forEach((dx) => { const tube = K.tube([V3(AC.x + dx, ay + .6, AC.z + 15), V3(AC.x + dx * .6 + 8, ay + 1.2, AC.z + 18), invTop], 0x67e8f9, .14, .9, 3, .8); scene.add(tube); feeders.push(tube); });

  /* ---------- the village in the foreground, fed by a pole line down the road ---------- */
  const rd = []; for (let i = 0; i <= 24; i++) { const t = i / 24, x = 2 + 46 * t + Math.sin(t * 5) * 3, z = 3 + 44 * t; rd.push(V3(x, terrainH(x, z) + .15, z)); }
  scene.add(K.road(rd, 2.8));
  const polePts = []; for (let i = 2; i < rd.length; i += 4) { const p = rd[i], n = rd[Math.min(rd.length - 1, i + 1)], dx = n.x - p.x, dz = n.z - p.z, l = Math.hypot(dx, dz) || 1; const x = p.x + (-dz / l) * 2.6, z = p.z + (dx / l) * 2.6; polePts.push(V3(x, terrainH(x, z), z)); }
  const line = K.poleLine(polePts, 0x67e8f9, { h: 6.4, sag: .6, speed: 1.1, radius: .08, wire: .8 }); scene.add(line);
  const tops = line.userData.tops;
  scene.add(K.tube([V3(0, terrainH(0, 0) + .6, 0), V3(tops[0][1].x * .5, terrainH(0, 0) + 4, tops[0][1].z * .5), tops[0][1]], 0x3b82f6, .14, .45, 2, .8));
  const houses = [], seed = (s) => () => { s = (s * 9301 + 49297) % 233280; return s / 233280; }, r = seed(31);
  for (let i = 3; i < rd.length - 1; i += 3) { const p = rd[i], n = rd[i + 1], dx = n.x - p.x, dz = n.z - p.z, l = Math.hypot(dx, dz) || 1; [-1, 1].forEach((sd) => { if (sd < 0 && i < 9) return; if (r() < .18) return; const off = sd * (6.5 + r() * 2.5), x = p.x + (-dz / l) * off, z = p.z + (dx / l) * off; const h = K.house(3.4 + r() * 1.4, 2.8 + r(), 1.6 + r() * .4, 0); h.position.set(x, terrainH(x, z), z); h.rotation.y = Math.atan2(dx, dz) + (sd > 0 ? Math.PI / 2 : -Math.PI / 2); scene.add(h); houses.push(h); }); }
  const glow = K.lightUp(houses, rd[0].x, rd[0].z);
  houses.forEach((h) => { const t = K.nearestTop(tops, h.position.x, h.position.z); scene.add(K.drop(t, V3(h.position.x, h.position.y + 2.2, h.position.z))); });
  for (let i = 0; i < 26; i++) { const a = r() * 6.28, d = 14 + r() * 40, x = 26 + Math.cos(a) * d, z = 26 + Math.sin(a) * d * .8; if (houses.some((h) => Math.hypot(h.position.x - x, h.position.z - z) < 5) || rd.some((p) => Math.hypot(p.x - x, p.z - z) < 4) || Math.hypot(x, z) < 8) continue; const tr = K.tree(1 + r(), r()); tr.position.set(x, terrainH(x, z), z); scene.add(tr); }
  const vilLabel = K.label('481 HH · 100% CONNECTED', '#67e8f9', 14); vilLabel.position.set(30, 10, 34); scene.add(vilLabel);
  H.shadowify(scene);
  /* the hero's captions go through the same fitting as every other scene: a legible size band, kept inside the
     frame, clear of one another, and to the right of the headline column */
  const labels = []; scene.traverse((o) => { if (o.userData.label) labels.push(o); });
  const pst = { cam: camera, W: 0, H: 0, labels, label: null, def: { shift: { x: .63 } } };

  /* ---------- energy waveforms ---------- */
  const waves = [];
  [[0x22d3ee, 16, .26, 0], [0x3b82f6, 24, .2, 2], [0xcbd5e1, 32, .14, 4], [0x34d399, 40, .12, 1]].forEach(([c, y, op, ph]) => { const n = 220, g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3)); const l = new THREE.Line(g, new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: op, blending: THREE.AdditiveBlending, fog: true })); scene.add(l); waves.push({ l, y, ph, n }); });

  /* ---------- animate ---------- */
  let t = 0, mx = 0, my = 0, smx = 0, smy = 0, vis = true, W0 = 0, H0 = 0, cx = -26;
  const size = () => { const w = cv.clientWidth, h = cv.clientHeight; if (w === W0 && h === H0) return; W0 = w; H0 = h; camera.aspect = w / h; camera.fov = w < 800 ? 56 : 42; camera.updateProjectionMatrix(); cx = w / h > 1.15 ? -24 : -2; };
  size(); window.addEventListener('resize', size);
  window.addEventListener('mousemove', (e) => { mx = e.clientX / window.innerWidth - .5; my = e.clientY / window.innerHeight - .5; }, { passive: true });
  new IntersectionObserver((en) => { vis = en[0].isIntersecting; }).observe(cv);
  const tmp = new THREE.Vector3(), m = new THREE.Matrix4(); let fr = 0;
  /* drawn by the shared loop (60 fps cadence, one GPU timer window, one governor for the page) */
  function draw(dt) {
    size(); R.fit(W0, H0); renderer.shadowMap.needsUpdate = (fr++ % 6) === 0;
    t += reduce ? 0 : dt;
    smx += (mx - smx) * .04; smy += (my - smy) * .04;
    const sy = Math.min(1, (window.scrollY || 0) / Math.max(1, window.innerHeight));
    rig.rotation.y = -.12 + smx * .2 + Math.sin(t * .08) * .04 + sy * .3;
    camera.position.set(cx - 8, 44 + smy * 8 + sy * 70, 120 - sy * 58); camera.lookAt(cx + 8 + sy * 30, 4 + sy * 6, -12 + sy * 20);
    mk0.userData.tick(t); beam.userData.mat.opacity = .26 + Math.sin(t * 3) * .06;
    arr.userData.setTilt(.5 - Math.sin(t * .12) * .45);
    sun.userData.tick(reduce ? 0 : dt, 22);
    flowS.forEach((f) => { f.u = (f.u + f.v * dt * 4) % 1; curve.getPointAt(f.u, tmp); f.s.position.copy(tmp); f.s.material.opacity = .4 + .6 * Math.sin(f.u * Math.PI); });
    for (let i = 0; i < NB; i++) { const h = barH[i] * (.95 + .05 * Math.sin(t * 1.3 + i * .6)); m.makeScale(1, h, 1); m.setPosition(x0 + gap * (i + 1.5), legH + zero + h / 2, .7); barsM.setMatrixAt(i, m); }
    barsM.instanceMatrix.needsUpdate = true; turbines.forEach((w) => w.userData.tick(t + w.userData.ph, .85)); windLabel.material.opacity = .8;
    glow(t, t > 2.2); /* the village comes on a moment after the hero lands, home by home down the line */
    waves.forEach((w) => { const p = w.l.geometry.attributes.position; for (let i = 0; i < w.n; i++) { const x = -170 + i / (w.n - 1) * 340; const env = Math.exp(-Math.pow((x - 30) / 120, 2)); const y = w.y + (Math.sin(x * .06 + t * 1.4 + w.ph) * 6 + Math.sin(x * .17 - t * 2.2 + w.ph) * 2.2) * env; p.setXYZ(i, x, y, -50 + Math.sin(x * .02 + w.ph) * 30); } p.needsUpdate = true; });
    dust.userData.tick(t);
    rig.updateMatrixWorld(true); pst.W = W0; pst.H = H0; const tall = W0 / Math.max(1, H0) < .9; labels.forEach((l) => { l.visible = !tall; }); if (!tall && H.fitLabels) H.fitLabels(pst);
    if (post) { post.fade(-1, -1); post.render(scene, camera); } else renderer.render(scene, camera);
    R.show(cv, blit);
  }
  /* submit every shader now; the GPU links them in the background while the preloader is still up. The hero does not
     wait for the site-wide warm-up (that is for the scenes further down): it is the first thing anyone sees. */
  (() => { renderer.compile(scene, camera); const gl = renderer.getContext(), ext = gl.getExtension('KHR_parallel_shader_compile'), born = performance.now();
    const linked = () => !ext || performance.now() - born > 4000 || renderer.info.programs.every((p) => gl.getProgramParameter(p.program, ext.COMPLETION_STATUS_KHR));
    const start = () => { if (linked()) H.drive({ cv, vis: () => vis, draw }); else setTimeout(start, 100); }; start(); })();
  };
  (H.fonts || Promise.resolve()).then(boot);
})();
