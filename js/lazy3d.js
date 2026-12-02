/* lazy3d.js: the 3D scenes (three.js ~630 KB, holo3d.js, hero3d.js) load only after the page has painted and the
   browser is idle, so they no longer block first paint or interaction (L8-SEO-05). Until then the hero shows a still
   frame of the same scene (assets/hero-poster.webp); hero3d.js fades it out once it draws. The scripts run in the
   same order as before: three -> holo3d -> hero3d (when the page has a hero canvas). */
(function () {
  'use strict';
  var SRC = ['https://cdnjs.cloudflare.com/ajax/libs/three.js/0.152.2/three.min.js', '/holo3d.js'];
  if (document.querySelector('canvas[data-hero3d]')) SRC.push('/hero3d.js?v=2');  /* ?v: a cached copy from before the poster would never fade it out */
  var started = false;
  function load(i) {
    if (i >= SRC.length) return;
    var s = document.createElement('script');
    s.src = SRC[i];
    if (i === 0) s.crossOrigin = 'anonymous';
    s.onload = function () { load(i + 1); };
    document.body.appendChild(s);
  }
  /* software WebGL (no GPU: headless browsers, some VMs) renders these scenes at a few frames a second and keeps the
     CPU pinned; there the still poster and the 2D field stay, and nothing heavy is fetched */
  function softwareGL() {
    try {
      var gl = document.createElement('canvas').getContext('webgl');
      if (!gl) return true;
      var ext = gl.getExtension('WEBGL_debug_renderer_info');
      var r = ext ? String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL)) : '';
      var lose = gl.getExtension('WEBGL_lose_context'); if (lose) lose.loseContext();
      return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(r);
    } catch (e) { return true; }
  }
  function go() { if (started) return; started = true; if (softwareGL()) return; load(0); }
  function idle() { ('requestIdleCallback' in window) ? requestIdleCallback(go, { timeout: 2500 }) : setTimeout(go, 600); }
  if (document.readyState === 'complete') idle(); else window.addEventListener('load', idle, { once: true });
  /* someone who starts interacting early gets the scenes at once */
  ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(function (e) { window.addEventListener(e, go, { once: true, passive: true }); });
})();
