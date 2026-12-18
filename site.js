/* LUMEN8 site runtime — smooth scroll, reveals, pinned scenes, hero field.
   No scroll or tween library: native scrolling, CSS transitions and a few
   scroll handlers. Every feature degrades gracefully without motion. */
(function () {
  'use strict';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');
  /* Decorative motion starts only once the page has loaded and the main thread is idle (or the reader interacts),
     so it never competes with the first paint or the first tap (wave 3: home TBT). */
  const whenIdle = (fn) => {
    let done = false;
    const run = () => { if (!done) { done = true; fn(); } };
    const idle = () => ('requestIdleCallback' in window) ? requestIdleCallback(run, { timeout: 2500 }) : setTimeout(run, 400);
    if (document.readyState === 'complete') idle(); else window.addEventListener('load', idle, { once: true });
    ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach((e) => window.addEventListener(e, run, { once: true, passive: true }));
  };
  /* L8-SEO-05: work that reads layout (or writes something that forces a second layout) waits until the first frame
     has been painted, and each piece runs in its own task, so the hero text paints after one layout instead of
     behind one long script task, and no single task blocks a tap for long. */
  const queue = [];
  let painted = false, pumping = false;
  const pump = () => {
    const fn = queue.shift();
    if (fn) { try { fn(); } catch (e) { setTimeout(() => { throw e; }); } }
    if (queue.length) setTimeout(pump, 0); else pumping = false;
  };
  const afterPaint = (fn) => {
    queue.push(fn);
    if (painted && !pumping) { pumping = true; setTimeout(pump, 0); }
  };
  /* a rAF callback runs just before the frame is painted; a task queued from it runs just after */
  requestAnimationFrame(() => setTimeout(() => { painted = true; if (queue.length && !pumping) { pumping = true; pump(); } }, 0));
  /* a small screen, a slow device or data saver: decorative canvases draw one still frame instead of a loop */
  const lite = reduce || window.matchMedia('(max-width: 700px)').matches ||
    (navigator.deviceMemory && navigator.deviceMemory <= 4) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 4) ||
    (navigator.connection && navigator.connection.saveData) || false;
  /* No tween library. The five effects GSAP + ScrollTrigger used to drive (hero intro, statement lines, orb drift,
     hero recede, parallax) are CSS transitions and one scroll handler now: 113 KB less script, one ticker fewer. */

  /* ---------- preloader ---------- */
  const loader = document.querySelector('.loader');
  let loaded = false;
  const finishLoad = () => {
    if (!loader || loaded) return;
    loaded = true;
    loader.classList.add('done');
    document.body.classList.remove('no-scroll');
    setTimeout(() => loader.remove(), 1000);
    heroIntro();
  };
  if (loader) {
    document.body.classList.add('no-scroll');
    /* the curtain lifts as soon as the type is ready (it used to wait for every image and script, then 900 ms more:
       the hero text, the largest paint, appeared after ~3 s on a phone) */
    const lift = () => setTimeout(finishLoad, 250);
    if (lite) finishLoad(); /* phones and slow devices: no curtain wait at all */
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(lift, lift); else window.addEventListener('load', lift);
    setTimeout(finishLoad, 1600); // never trap the reader
  } else heroIntro();

  /* ---------- smooth scroll ---------- */
  /* Native scrolling. A JS smooth-scroll library moves the page from the main thread, one step per animation
     frame, so every slow frame (a heavy 3D draw, a texture upload) became a visible hitch in the scroll itself.
     The compositor scrolls natively at the panel's refresh rate whatever the page is doing; the scroll-linked
     effects read the position and follow. */
  // anchor links
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      const id = a.getAttribute('href');
      if (id.length < 2) return;
      const el = document.querySelector(id);
      if (!el) return;
      e.preventDefault();
      closeMobile();
      const goal = () => el.getBoundingClientRect().top + window.scrollY - 70;
      window.scrollTo({ top: goal(), behavior: reduce ? 'auto' : 'smooth' });
      /* focus follows the jump (the skip link, "Request access"): otherwise the next Tab starts from the top again */
      if (!el.matches('a[href],button,input,select,textarea,[tabindex]')) { el.setAttribute('tabindex', '-1'); el.setAttribute('data-jump', ''); }
      el.focus({ preventScroll: true });
      /* sections far down are laid out only as they near the screen (content-visibility), so the first aim uses their
         estimated heights; once the scroll settles, finish on the real position */
      let fixed = false;
      const settle = () => { if (fixed) return; fixed = true; const y = goal(); if (Math.abs(y - window.scrollY) > 4) window.scrollTo({ top: y, behavior: 'smooth' }); };
      if ('onscrollend' in window) window.addEventListener('scrollend', settle, { once: true });
      setTimeout(settle, 1500);
    });
  });

  /* ---------- nav ---------- */
  const nav = document.querySelector('.nav');
  const progress = document.querySelector('.progress');
  const onScroll = () => {
    const y = window.scrollY || document.documentElement.scrollTop;
    if (nav) nav.classList.toggle('scrolled', y > 24);
    if (progress) {
      const h = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.transform = 'scaleX(' + (h > 0 ? y / h : 0) + ')';
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  afterPaint(onScroll); /* scrollHeight forces a layout: not before the first paint */

  /* mobile menu: a modal overlay. While it is open the rest of the page is inert, Tab cycles between the burger and
     the menu links, Escape closes it and focus goes back to the burger (WCAG 2.1.2, 2.4.3, 4.1.2). */
  const burger = document.querySelector('.burger');
  const mobile = document.querySelector('.mobile');
  const outside = () => Array.from(document.body.children).filter((el) => el !== mobile && !el.contains(burger) && el.tagName !== 'SCRIPT');
  function setMobile(open, refocus) {
    if (!mobile || !burger || mobile.classList.contains('open') === open) return;
    mobile.classList.toggle('open', open);
    burger.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
    document.body.classList.toggle('no-scroll', open);
    outside().forEach((el) => el.toggleAttribute('inert', open));
    if (open) { const first = mobile.querySelector('a'); if (first) first.focus({ preventScroll: true }); }
    else if (refocus) burger.focus();
  }
  function closeMobile() { setMobile(false, false); }
  if (burger && mobile) {
    if (!mobile.id) mobile.id = 'mobile-menu';
    burger.type = 'button';
    burger.setAttribute('aria-controls', mobile.id);
    burger.setAttribute('aria-expanded', 'false');
    burger.addEventListener('click', () => setMobile(!mobile.classList.contains('open'), true));
    mobile.querySelectorAll('a').forEach((a) => a.addEventListener('click', closeMobile));
    document.addEventListener('keydown', (e) => {
      if (!mobile.classList.contains('open')) return;
      if (e.key === 'Escape') { e.preventDefault(); setMobile(false, true); return; }
      if (e.key !== 'Tab') return;
      const ring = [burger].concat(Array.from(mobile.querySelectorAll('a')));
      const i = ring.indexOf(document.activeElement), last = ring.length - 1;
      if (i < 0) { e.preventDefault(); ring[0].focus(); }
      else if (!e.shiftKey && i === last) { e.preventDefault(); ring[0].focus(); }
      else if (e.shiftKey && i === 0) { e.preventDefault(); ring[last].focus(); }
    });
    /* the burger is hidden on a wide screen: a menu left open by a rotate or resize must not leave the page inert */
    window.addEventListener('resize', () => { if (mobile.classList.contains('open') && !burger.offsetParent) closeMobile(); }, { passive: true });
  }

  /* ---------- module dropdown on touch ---------- */
  document.querySelectorAll('.links .has-menu').forEach((m) => {
    const a = m.querySelector(':scope > a');
    a.addEventListener('click', (e) => {
      if (window.matchMedia('(hover:hover)').matches || m.classList.contains('open')) return;
      e.preventDefault(); m.classList.add('open');
    });
    document.addEventListener('click', (e) => { if (!m.contains(e.target)) m.classList.remove('open'); });
  });

  /* ---------- custom cursor ---------- */
  const cur = document.querySelector('.cursor');
  if (cur && !reduce && window.matchMedia('(hover:hover) and (pointer:fine)').matches) {
    const dot = cur.querySelector('.dot'), ring = cur.querySelector('.ring');
    let mx = -100, my = -100, rx = -100, ry = -100;
    window.addEventListener('mousemove', (e) => { mx = e.clientX; my = e.clientY; }, { passive: true });
    const loop = () => {
      rx += (mx - rx) * 0.18; ry += (my - ry) * 0.18;
      dot.style.transform = 'translate(' + mx + 'px,' + my + 'px) translate(-50%,-50%)';
      ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px) translate(-50%,-50%)';
      requestAnimationFrame(loop);
    };
    loop();
    document.querySelectorAll('a,button,.card').forEach((el) => {
      el.addEventListener('mouseenter', () => cur.classList.add('is-link'));
      el.addEventListener('mouseleave', () => cur.classList.remove('is-link'));
    });
  }

  /* ---------- magnetic buttons ---------- */
  if (!reduce && window.matchMedia('(hover:hover)').matches) {
    document.querySelectorAll('.btn').forEach((b) => {
      b.addEventListener('mousemove', (e) => {
        const r = b.getBoundingClientRect();
        const x = (e.clientX - r.left - r.width / 2) * 0.22;
        const y = (e.clientY - r.top - r.height / 2) * 0.22;
        b.style.transform = 'translate(' + x + 'px,' + y + 'px)';
      });
      b.addEventListener('mouseleave', () => { b.style.transform = ''; });
    });
  }

  /* ---------- spotlight + tilt cards ---------- */
  document.querySelectorAll('.card').forEach((c) => {
    c.addEventListener('mousemove', (e) => {
      const r = c.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      c.style.setProperty('--mx', (px * 100) + '%');
      c.style.setProperty('--my', (py * 100) + '%');
      if (!reduce && c.classList.contains('tilt')) {
        c.style.transform = 'perspective(900px) rotateX(' + ((0.5 - py) * 6) + 'deg) rotateY(' + ((px - 0.5) * 8) + 'deg) translateY(-4px)';
      }
    });
    c.addEventListener('mouseleave', () => { c.style.transform = ''; });
  });

  /* ---------- reveals ---------- */
  /* An IntersectionObserver only fires when a threshold is CROSSED. A fast flick, an
     anchor jump, or simply a long mobile page (one scroll step there can exceed the
     844px viewport) carries an element from below the fold to above it between two
     samples -- it is never sampled at 15% and stays invisible for the rest of the
     session. The sweep picks up anything the observer stepped over. */
  const pending = new Set();
  let io = null;
  const reveal = (el) => { el.classList.add('in'); if (io) io.unobserve(el); pending.delete(el); };
  io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) reveal(en.target); });
  }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('[data-reveal],.stagger').forEach((el) => { pending.add(el); io.observe(el); });
  let sweepT = 0;
  const sweep = () => {
    sweepT = 0;
    const fold = window.innerHeight * .92;
    [...pending].forEach((el) => { if (el.getBoundingClientRect().top < fold) reveal(el); });
  };
  addEventListener('scroll', () => { if (!sweepT && pending.size) sweepT = setTimeout(sweep, 160); }, { passive: true });

  /* ---------- statement line reveal ---------- */
  document.querySelectorAll('.statement h2').forEach((h) => {
    const lines = h.querySelectorAll('.l i');
    if (!lines.length) return;
    const obs = new IntersectionObserver((en) => {
      if (!en[0].isIntersecting) return;
      h.classList.add('in');
      obs.disconnect();
    }, { threshold: 0.4 });
    obs.observe(h);
  });

  /* ---------- hero intro ---------- */
  /* the lead paragraph is the largest paint: it is on screen, in place, from the first frame (site.css) and takes no
     delay; the other hero lines keep their staggered entrance */
  function heroIntro() {
    const hero = document.querySelector('.hero'); if (!hero) return;
    hero.querySelectorAll('h1 .w i').forEach((w, i) => { w.style.transitionDelay = (.05 + i * .05) + 's'; });
    hero.querySelectorAll('[data-hero]').forEach((el, i) => { if (!el.matches('p.lead')) el.style.transitionDelay = (.2 + i * .08) + 's'; });
    hero.classList.add('in');
  }

  /* ---------- count-up ---------- */
  const fmt = (n, dec) => n.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
  document.querySelectorAll('[data-count]').forEach((el) => {
    const target = parseFloat(el.dataset.count);
    const dec = (el.dataset.dec | 0);
    const suffix = el.dataset.suffix || '';
    const show = (v) => { el.textContent = fmt(v, dec); if (suffix) { const sm = document.createElement('small'); sm.textContent = suffix; el.appendChild(sm); } };
    show(0);
    const obs = new IntersectionObserver((en) => {
      if (!en[0].isIntersecting) return;
      obs.disconnect();
      if (reduce) { show(target); return; }
      const t0 = performance.now(), dur = 1800;
      const step = (t) => {
        const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
        show(target * e);
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }, { threshold: 0.6 });
    obs.observe(el);
  });

  /* ---------- marquee ---------- */
  document.querySelectorAll('.marquee .track').forEach((track) => afterPaint(() => {
    track.innerHTML += track.innerHTML;
    if (reduce) return;
    let x = 0, w = 0, on = false, raf = 0;
    const speed = parseFloat(track.dataset.speed || '0.6');
    const tick = () => {
      raf = 0; if (!on) return;
      x -= speed; if (-x >= w) x = 0;
      track.style.transform = 'translate3d(' + x + 'px,0,0)';
      raf = requestAnimationFrame(tick);
    };
    whenIdle(() => {
      w = track.scrollWidth / 2;
      new IntersectionObserver((en) => { on = en[0].isIntersecting; if (on && !raf) raf = requestAnimationFrame(tick); }).observe(track);
    });
  }));

  /* ---------- scroll-driven: the orbs drift, the hero copy recedes ---------- */
  if (!reduce) {
    const orbs = [...document.querySelectorAll('.orb')];
    const heroWrap = document.querySelector('.hero .wrap'), heroEl = document.querySelector('.hero');
    let queued = false;
    const drive = () => {
      queued = false;
      const y = window.scrollY || 0, h = document.documentElement.scrollHeight - window.innerHeight, p = h > 0 ? y / h : 0;
      orbs.forEach((o, i) => { o.style.transform = 'translate3d(0,' + (-(i + 1) * 18 * p).toFixed(2) + '%,0)'; });
      if (heroWrap && heroEl) { const H = heroEl.offsetHeight, q = Math.min(1, Math.max(0, (y - H * .4) / (H * .6))); heroWrap.style.opacity = (1 - q).toFixed(3); heroWrap.style.transform = 'translateY(' + (-60 * q).toFixed(1) + 'px)'; }
    };
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(drive); } }, { passive: true });
    afterPaint(drive);
  }

  /* ---------- pinned pipeline ---------- */
  document.querySelectorAll('.pipe').forEach((pipe) => {
    const steps = pipe.querySelectorAll('.pipe-step');
    const layers = pipe.querySelectorAll('.pipe-vis .layer');
    const rail = pipe.querySelectorAll('.pipe-rail i');
    const n = steps.length; if (!n) return;
    // the rail is a real step index: labelled, clickable
    rail.forEach((r, k) => { const kk = steps[k] && steps[k].querySelector('.k'); if (kk && !r.querySelector('b')) { const b = document.createElement('b'); b.textContent = kk.textContent.replace(/^\d+\s*[·.]\s*/, ''); r.appendChild(b); } r.setAttribute('role', 'tab'); r.setAttribute('title', kk ? kk.textContent : ''); r.addEventListener('click', () => { const total = pipe.offsetHeight - window.innerHeight; const y = pipe.getBoundingClientRect().top + window.scrollY + total * ((k + .5) / n); window.scrollTo({ top: y, behavior: 'smooth' }); }); });
    // each step gets one viewport of scroll
    const spacer = pipe.querySelector('.pipe-spacer');
    if (spacer) spacer.style.height = (n * 60) + 'svh';
    let current = -1;
    const set = (i) => {
      if (i === current) return; current = i;
      steps.forEach((s, k) => s.classList.toggle('on', k === i));
      layers.forEach((l, k) => l.classList.toggle('on', k <= i));
      rail.forEach((r, k) => r.classList.toggle('on', k <= i));
      const hc = pipe.querySelector('canvas[data-holo]');
      if (hc) { hc.dataset.step = i; if (window.Holo) window.Holo.setStep(hc, i); }
    };
    set(0);
    const update = () => {
      const r = pipe.getBoundingClientRect();
      const total = pipe.offsetHeight - window.innerHeight;
      const p = Math.min(1, Math.max(0, -r.top / total));
      set(Math.min(n - 1, Math.floor(p * n)));
    };
    window.addEventListener('scroll', update, { passive: true });
    afterPaint(update);
  });

  /* ---------- engagement thread ----------
     The four stages are a sequence in time, so they are staged in time. One
     conductor is drawn across them as the block crosses the viewport: the line
     fills, a current rides its leading edge, each node ignites as the current
     reaches it, and the card beneath comes up out of its resting state. The
     block drives its own reveal, so it carries no .stagger. */
  document.querySelectorAll('.tl').forEach((tl) => {
    const cards = [...tl.querySelectorAll('.card')];
    const thread = tl.parentNode.querySelector('.tl-thread');
    const nodes = thread ? [...thread.querySelectorAll('.tl-node')] : [];
    const n = cards.length; if (!n) return;
    if (reduce) { cards.forEach((c) => c.classList.add('lit')); nodes.forEach((d) => d.classList.add('on')); return; }
    const last = Math.max(1, n - 1);
    let queued = false;
    const draw = () => {
      queued = false;
      const vh = window.innerHeight;
      // Below 1000px the thread is hidden and the cards stack, so one shared
      // scrub would light a column taller than the screen all at once. There,
      // each card is lit by its own arrival instead.
      if (!thread || thread.offsetParent === null) {
        cards.forEach((c) => c.classList.toggle('lit', c.getBoundingClientRect().top < vh * 0.88));
        return;
      }
      // the scrub runs while the block's top travels from 86% to 32% of the viewport
      const r = tl.getBoundingClientRect(), from = vh * 0.86, to = vh * 0.32;
      const p = Math.min(1, Math.max(0, (from - r.top) / (from - to)));
      thread.style.setProperty('--p', p.toFixed(4));
      // the current only shows while it is actually travelling
      thread.style.setProperty('--pulse', (p > 0.02 && p < 0.99) ? '1' : '0');
      for (let k = 0; k < n; k++) {
        const on = p * 1.04 >= k / last;
        cards[k].classList.toggle('lit', on);
        if (nodes[k]) nodes[k].classList.toggle('on', on);
      }
    };
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(draw); } }, { passive: true });
    window.addEventListener('resize', draw);
    afterPaint(draw);
  });

  /* ---------- horizontal scroller ---------- */
  document.querySelectorAll('.hs').forEach((hs) => afterPaint(() => {
    const track = hs.querySelector('.hs-track');
    if (!track) return;
    const setup = () => {
      const dist = track.scrollWidth - window.innerWidth + 40;
      hs.style.height = (window.innerHeight + dist) + 'px';
      return dist;
    };
    let dist = setup();
    window.addEventListener('resize', () => { dist = setup(); });
    const update = () => {
      const r = hs.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, -r.top / (hs.offsetHeight - window.innerHeight)));
      track.style.transform = 'translate3d(' + (-p * dist) + 'px,0,0)';
    };
    window.addEventListener('scroll', update, { passive: true });
    update();
  }));

  /* ---------- subnav active state ---------- */
  const sub = document.querySelector('.subnav');
  if (sub) {
    const links = [...sub.querySelectorAll('a')];
    const targets = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        links.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#' + en.target.id));
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    targets.forEach((t) => obs.observe(t));
  }

  /* ---------- hero field: particle archipelago + arcs ---------- */
  const canvas = document.querySelector('.hero canvas[data-field]');
  if (canvas) afterPaint(() => {
    const ctx = canvas.getContext('2d');
    let W, H, dpr, pts = [], arcs = [], t = 0, mx = 0.5, my = 0.5;
    const seed = (s) => () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
    // stylised island clusters (normalised coords) — an abstract archipelago, not a map
    const clusters = [
      [0.10, 0.55, 0.10, 0.16, 140], [0.28, 0.72, 0.16, 0.05, 90], [0.36, 0.46, 0.12, 0.14, 120],
      [0.52, 0.50, 0.08, 0.14, 110], [0.47, 0.74, 0.17, 0.04, 70], [0.63, 0.44, 0.06, 0.10, 60],
      [0.66, 0.66, 0.10, 0.05, 50], [0.80, 0.56, 0.14, 0.18, 160], [0.22, 0.30, 0.05, 0.05, 30]
    ];
    const build = () => {
      dpr = Math.min(2, window.devicePixelRatio || 1);
      W = canvas.clientWidth; H = canvas.clientHeight;
      canvas.width = W * dpr; canvas.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const rnd = seed(42); pts = [];
      const scale = Math.min(1, W / 1400);
      const density = W < 700 ? 0.45 : 1;
      clusters.forEach(([cx, cy, rx, ry, n]) => {
        for (let i = 0; i < n * density; i++) {
          const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd());
          pts.push({
            x: cx + Math.cos(a) * r * rx, y: cy + Math.sin(a) * r * ry,
            s: (0.8 + rnd() * 1.8) * scale, hot: rnd() < 0.08, ph: rnd() * Math.PI * 2, sp: 0.4 + rnd() * 1.2
          });
        }
      });
      arcs = [];
      const hot = pts.filter((p) => p.hot);
      for (let i = 0; i < 14 && hot.length > 2; i++) {
        const a = hot[Math.floor(rnd() * hot.length)], b = hot[Math.floor(rnd() * hot.length)];
        if (a !== b) arcs.push({ a, b, ph: rnd() * 10, sp: 0.25 + rnd() * 0.35 });
      }
    };
    build();
    window.addEventListener('resize', () => { build(); if (lite) paint(); });
    window.addEventListener('mousemove', (e) => { mx = e.clientX / window.innerWidth; my = e.clientY / window.innerHeight; }, { passive: true });
    let visible = true, last = 0, looping = false;
    /* the glow of a hot point is a pre-rendered sprite: a canvas shadowBlur per point was a full blur pass each */
    const glow = document.createElement('canvas'); glow.width = glow.height = 32;
    { const g = glow.getContext('2d'), rg = g.createRadialGradient(16, 16, 0, 16, 16, 16); rg.addColorStop(0, 'rgba(103,232,249,0.9)'); rg.addColorStop(1, 'rgba(103,232,249,0)'); g.fillStyle = rg; g.fillRect(0, 0, 32, 32); }
    /* wide night screens keep the field hidden under the hero still, and hero3d.js removes it: nothing to draw then */
    let hidden = false, checked = 0;
    const loop = (now) => {
      requestAnimationFrame(loop);
      if (!visible || now - last < 32) return; /* about 30 frames a second is plenty for a slow twinkle */
      if (now - checked > 1000) { checked = now; const cs = getComputedStyle(canvas); hidden = cs.visibility === 'hidden' || cs.display === 'none'; }
      if (hidden) return;
      last = now; t += 0.016; paint();
    };
    new IntersectionObserver((en) => { visible = en[0].isIntersecting; }).observe(canvas);
    const draw = () => { if (lite) { paint(); return; } if (!looping) { looping = true; requestAnimationFrame(loop); } };
    const paint = () => {
      ctx.clearRect(0, 0, W, H);
      const ox = (mx - 0.5) * 26, oy = (my - 0.5) * 18;
      // grid
      ctx.strokeStyle = 'rgba(255,255,255,0.028)'; ctx.lineWidth = 1;
      const g = 64;
      for (let x = (ox % g); x < W; x += g) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
      for (let y = (oy % g); y < H; y += g) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
      // arcs
      arcs.forEach((arc) => {
        const ax = arc.a.x * W + ox, ay = arc.a.y * H + oy, bx = arc.b.x * W + ox, by = arc.b.y * H + oy;
        const mxp = (ax + bx) / 2, myp = (ay + by) / 2 - Math.hypot(bx - ax, by - ay) * 0.28;
        ctx.strokeStyle = 'rgba(34,211,238,0.16)'; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(ax, ay); ctx.quadraticCurveTo(mxp, myp, bx, by); ctx.stroke();
        const u = ((t * arc.sp + arc.ph) % 1);
        const px = (1 - u) * (1 - u) * ax + 2 * (1 - u) * u * mxp + u * u * bx;
        const py = (1 - u) * (1 - u) * ay + 2 * (1 - u) * u * myp + u * u * by;
        ctx.fillStyle = 'rgba(252,211,77,0.95)';
        ctx.beginPath(); ctx.arc(px, py, 2.2, 0, Math.PI * 2); ctx.fill();
      });
      // points
      pts.forEach((p) => {
        const x = p.x * W + ox * (1 + p.s * 0.2), y = p.y * H + oy * (1 + p.s * 0.2);
        const tw = 0.55 + 0.45 * Math.sin(t * p.sp * 3 + p.ph);
        if (p.hot) {
          const r = 8 + p.s * 1.4; ctx.globalAlpha = 0.5 + 0.5 * tw; ctx.drawImage(glow, x - r, y - r, r * 2, r * 2); ctx.globalAlpha = 1;
          ctx.fillStyle = 'rgba(224,242,254,' + (0.5 + 0.5 * tw) + ')';
          ctx.beginPath(); ctx.arc(x, y, p.s * 1.4, 0, Math.PI * 2); ctx.fill();
        } else {
          ctx.fillStyle = 'rgba(103,232,249,' + (0.18 + 0.5 * tw) + ')';
          ctx.beginPath(); ctx.arc(x, y, p.s, 0, Math.PI * 2); ctx.fill();
        }
      });
    };
    paint();          /* one still frame just after the first paint, the loop once the page is idle */
    whenIdle(draw);
  });

  /* ---------- live ticker ----------
     It used to scroll continuously. A marquee never rests on a whole fact: at any instant it shows the tail of one
     claim and the head of the next, so a two-second glance at the hero read "llages indexed ... 34,". Each claim now
     holds still long enough to be read, then gives way to the next. */
  const tick = document.querySelector('.ticker .line');
  if (tick) {
    const items = JSON.parse(tick.dataset.items || '[]');
    if (items.length) {
      let k = 0; tick.innerHTML = items[0];
      /* no live region: a fact every 3.8 s would talk over the page. It pauses while hovered or focused, and the
         button stops it for good (WCAG 2.2.2). Reduced motion: the first fact only, no rotation, no button. */
      if (!reduce && items.length > 1) {
        const box = tick.closest('.ticker');
        const btn = document.createElement('button');
        btn.type = 'button'; btn.className = 'tick-pause';
        btn.setAttribute('aria-pressed', 'false'); btn.setAttribute('aria-label', 'Pause the facts'); btn.title = 'Pause the facts';
        btn.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-pause" d="M5 3.5h2v9H5zM9 3.5h2v9H9z"/><path class="i-play" d="M5 3.2v9.6L12.8 8z"/></svg>';
        box.appendChild(btn);
        let held = false, hover = false, focus = false;
        btn.addEventListener('click', () => {
          held = !held; btn.setAttribute('aria-pressed', String(held));
        });
        box.addEventListener('mouseenter', () => { hover = true; });
        box.addEventListener('mouseleave', () => { hover = false; });
        box.addEventListener('focusin', () => { focus = true; });
        box.addEventListener('focusout', () => { focus = false; });
        setInterval(() => {
          if (held || hover || focus || document.hidden) return;
          tick.classList.add('swap');
          setTimeout(() => { k = (k + 1) % items.length; tick.innerHTML = items[k]; tick.classList.remove('swap'); }, 220);
        }, 3800);
      }
    }
  }
})();

/* ── mailto fallback ───────────────────────────────────────────────────────
   The contact CTA is a real <a href="mailto:...">, which is correct markup —
   but a visitor with no default mail handler (anyone living in webmail, which
   is most people) clicks it and NOTHING happens. A silent no-op on the primary
   conversion path.

   We cannot detect whether the mail client opened, so we do not try. Instead
   the click always produces something visible: we copy the address and say so
   in a toast. The href is untouched and the event is never cancelled, so
   people who DO have a mail client get their compose window exactly as before.

   Feedback goes in a TOAST, not the button label. Both the CTA and the footer
   links already read "hello@lumen8.ai", so rewriting the label to show the
   address on failure is invisible — a working handler looks like a dead one.
   (Learned the hard way while testing this.) */
(() => {
  const EMAIL = 'hello@lumen8.ai';
  const links = document.querySelectorAll('a[href^="mailto:"]');
  if (!links.length) return;

  let toast, hideTimer;
  function say(msg, good) {
    if (!toast) {
      toast = document.createElement('div');
      toast.setAttribute('role', 'status');
      toast.setAttribute('aria-live', 'polite');
      toast.style.cssText =
        'position:fixed;left:50%;bottom:28px;transform:translate(-50%,14px);z-index:9999;' +
        'padding:11px 18px;border-radius:999px;font:500 13.5px/1 Inter,system-ui,sans-serif;' +
        'letter-spacing:.01em;pointer-events:none;opacity:0;' +
        'transition:opacity .25s ease,transform .25s cubic-bezier(.16,1,.3,1);' +
        'backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)';
      document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.style.background = good ? 'rgba(34,211,238,.14)' : 'rgba(255,255,255,.10)';
    toast.style.color = good ? '#a5f3fc' : '#eaf0f8';
    toast.style.boxShadow = 'inset 0 0 0 1px ' + (good ? 'rgba(34,211,238,.45)' : 'rgba(255,255,255,.18)');
    // Force a reflow and set the visible state synchronously rather than
    // deferring to requestAnimationFrame. rAF is throttled when the page is
    // unfocused and stops entirely in a background tab — if the reveal lived
    // in a rAF callback the toast could sit at opacity 0 forever, which is the
    // dead-click bug wearing a hat. Reading offsetWidth flushes the initial
    // style so the CSS transition still animates.
    void toast.offsetWidth;
    toast.style.opacity = '1';
    toast.style.transform = 'translate(-50%,0)';
    clearTimeout(hideTimer);
    hideTimer = setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translate(-50%,14px)';
    }, 2600);
  }

  async function copy(text) {
    // Async clipboard first, but NEVER awaited unbounded: writeText() does not
    // reject when the document lacks focus, it returns a promise that never
    // settles. An unbounded await would hang and show no feedback at all —
    // the very dead-click this block exists to remove.
    try {
      if (navigator.clipboard && window.isSecureContext) {
        const won = await Promise.race([
          navigator.clipboard.writeText(text).then(() => true, () => false),
          new Promise((r) => setTimeout(() => r(null), 600)),
        ]);
        if (won === true) return true;
        if (won === false) return legacyCopy(text);
        // null => timed out (unfocused document); fall through to the sync path
      }
    } catch { /* fall through */ }
    return legacyCopy(text);
  }

  function legacyCopy(text) {
    try {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:-9999px;opacity:0';
      document.body.appendChild(ta);
      ta.select();
      const ok = document.execCommand('copy');
      document.body.removeChild(ta);
      return ok;
    } catch { return false; }
  }

  for (const a of links) {
    a.addEventListener('click', async () => {
      const ok = await copy(EMAIL);
      say(ok ? EMAIL + ' copied to clipboard' : 'Email us at ' + EMAIL, ok);
    });
  }
})();

/* The document list drives the pack scene. Hovering a line that has an object in the scene turns the pack to it
   and holds it there; leaving the list lets the scene go home. Touch gets nothing extra — the canvas is already
   draggable, and a tap-to-focus here would fight the scroll. */
(() => {
  const set = document.querySelector('.docset');
  const cv = document.querySelector('.pack-art canvas[data-holo]');
  if (!set || !cv || !window.matchMedia('(hover:hover)').matches) return;
  const aim = (needle) => { if (window.Holo && window.Holo.focus) window.Holo.focus(cv, needle); };
  set.addEventListener('pointerover', (e) => {
    if (e.pointerType !== 'mouse') return;
    const row = e.target.closest('.docrow[data-focus]');
    if (row) aim(row.dataset.focus);
  });
  set.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') aim(null); });
})();

/* ---------- day and night ----------
   The choice is made before the first paint (the inline script in <head>) and kept in localStorage. The switch
   flips it; where the browser can, the new theme opens out of the switch as a circle over the old one. Anything
   drawn on a canvas that follows the theme listens for 'l8:theme'. */
(() => {
  const root = document.documentElement, KEY = 'l8-theme';
  const btns = [...document.querySelectorAll('.theme-toggle')];
  if (!btns.length) return;
  const meta = document.querySelector('meta[name="theme-color"]');
  const isLight = () => root.getAttribute('data-theme') === 'light';
  const sync = () => {
    const light = isLight();
    // switch title in the page's language: [to night, to day]
    const T = { id: ['Beralih ke mode malam', 'Beralih ke mode siang'], de: ['Zum Nachtmodus wechseln', 'Zum Tagmodus wechseln'],
      fr: ['Passer en mode nuit', 'Passer en mode jour'], it: ['Passa alla modalità notte', 'Passa alla modalità giorno'],
      es: ['Cambiar al modo noche', 'Cambiar al modo día'], nl: ['Naar nachtmodus', 'Naar dagmodus'] }[root.lang] || ['Switch to night mode', 'Switch to day mode'];
    btns.forEach((b) => { b.setAttribute('aria-checked', String(light)); b.title = light ? T[0] : T[1]; });
    if (meta) meta.setAttribute('content', light ? '#fbfcfe' : '#04060c');
  };
  const apply = (light) => {
    if (light) root.setAttribute('data-theme', 'light'); else root.removeAttribute('data-theme');
    try { localStorage.setItem(KEY, light ? 'light' : 'dark'); } catch (e) { /* private mode: the choice lasts the visit */ }
    sync();
    window.dispatchEvent(new CustomEvent('l8:theme', { detail: { light } }));
  };
  btns.forEach((b) => b.addEventListener('click', () => {
    const light = !isLight();
    const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!document.startViewTransition || still) { apply(light); return; }
    const r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    const end = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    const vt = document.startViewTransition(() => apply(light));
    vt.ready.then(() => root.animate({ clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + end + 'px at ' + x + 'px ' + y + 'px)'] },
      { duration: 700, easing: 'cubic-bezier(.16,1,.3,1)', pseudoElement: '::view-transition-new(root)' })).catch(() => {});
  }));
  /* another tab changed it */
  window.addEventListener('storage', (e) => { if (e.key === KEY) apply(e.newValue === 'light'); });
  sync();
})();

/* "Demo" links open the interactive demo in the reader's language: their saved choice (l8-lang), else the browser's */
(function () {
  var langs = ['de', 'fr', 'it', 'es', 'nl', 'id'], want = null;
  try { want = localStorage.getItem('l8-lang'); } catch (e) { /* storage blocked */ }
  if (!want) {
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''];
    for (var i = 0; i < list.length && !want; i++) {
      var c = String(list[i]).slice(0, 2).toLowerCase();
      if (c === 'en' || langs.indexOf(c) >= 0) want = c;
    }
  }
  if (!want || langs.indexOf(want) < 0) return;
  document.querySelectorAll('a[data-demo-link]').forEach(function (a) { a.setAttribute('href', '/' + want + '/demo/'); });
})();
