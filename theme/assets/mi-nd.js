/* mi-nd.js: "Ledger Walk", the app's 3D scene (Components/LedgerWalk wraps it; needs nd-stage.js).
   Ten years of a portfolio as two rows of stacked ledger sheets, one stack per year end: the learner's own (green) and the
   same money left alone (pale). A walker stands on the learner's stacks, so a fall is a real step down. The highlighter-yellow
   sheets on the shorter stack are the gap between the two. Every height is a number from the server: one sheet = a fixed amount.
   MIWalk.mount(el, spec, onstep) -> { set(spec), go(i), walk(on), dispose() }
     spec = { me: [start, year 1, ...], still: [same], years: 10 }   onstep(i, walking) after the walker arrives at a year */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  function sheetOf(top) { return top <= 32000 ? 1000 : top <= 64000 ? 2000 : top <= 160000 ? 5000 : 20000; }
  function topOf(s) { return Math.max(16000, Math.max.apply(null, s.me), Math.max.apply(null, s.still)); }

  /* the flat version: shown before the scene starts, without WebGL, and in print */
  function still(el, s) {
    var box = el.querySelector('.ndmi-still');
    if (!box) { box = document.createElement('div'); box.className = 'ndmi-still nd-still'; el.appendChild(box); }
    box.textContent = '';
    var W = 640, H = 300, n = s.years + 1, top = topOf(s), cw = (W - 40) / n;
    var svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('preserveAspectRatio', 'xMidYMid meet'); svg.setAttribute('aria-hidden', 'true');
    function rect(x, y, w, h, c) { var r = document.createElementNS(NS, 'rect'); r.setAttribute('x', x); r.setAttribute('y', y); r.setAttribute('width', w); r.setAttribute('height', Math.max(0, h)); r.setAttribute('class', c); svg.appendChild(r); }
    s.me.forEach(function (m, i) {
      var h = function (v) { return v / top * (H - 40); }, x = 20 + i * cw, a = h(m), b = h(s.still[i]), base = H - 14, lo = Math.min(a, b), hi = Math.max(a, b);
      rect(x + cw * .08, base - b, cw * .4, b, 'ndmi-b');
      rect(x + cw * .5, base - a, cw * .4, a, 'ndmi-a');
      if (hi - lo > 1) rect(x + cw * (a < b ? .5 : .08), base - hi, cw * .4, hi - lo, 'ndmi-g');
    });
    box.appendChild(svg);
  }

  function mount(el, spec, onstep) {
    var S = spec, at = S.me.length - 1, pos = at, walking = false, wait = 0, dir = 1, dirty = true, grow = [], api = {}, handle = null, dead = false;
    var tint = null;
    still(el, S);

    function build(ctx) {
      var T = ctx.THREE, scene = ctx.scene, N = S.years + 1, STEP = 1.02, CAP = 1400, MAXH = 4;
      ctx.renderer.shadowMap.enabled = true; ctx.renderer.shadowMap.type = T.PCFSoftShadowMap;
      var hemi = new T.HemisphereLight(0xffffff, 0xb8c8bd, 1.5); scene.add(hemi);
      var sun = new T.DirectionalLight(0xffffff, 1.9); sun.position.set(-5, 9, 6); sun.castShadow = true;
      sun.shadow.mapSize.set(ctx.small ? 1024 : 2048, ctx.small ? 1024 : 2048);
      var sc = sun.shadow.camera; sc.left = -8; sc.right = 8; sc.top = 7; sc.bottom = -4; sc.far = 30; sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.02; scene.add(sun);
      var geo = new T.BoxGeometry(1, 1, 1);
      function mat() { return new T.MeshStandardMaterial({ roughness: .85, metalness: 0 }); }
      var mats = { a: mat(), b: mat(), g: mat(), base: mat(), ink: mat(), head: mat() };
      var ground = new T.Mesh(new T.PlaneGeometry(40, 40), new T.ShadowMaterial({ opacity: .16 }));
      ground.rotation.x = -Math.PI / 2; ground.position.y = -.075; ground.receiveShadow = true; scene.add(ground);
      function lot(m, count) { var x = new T.InstancedMesh(geo, m, count); x.castShadow = x.receiveShadow = true; x.count = 0; x.frustumCulled = false; scene.add(x); return x; }
      var A = lot(mats.a, CAP), B = lot(mats.b, CAP), G = lot(mats.g, CAP), base = lot(mats.base, N * 2);
      ctx.pickables.push(A, B, G, base);
      /* the walker: about as tall as three sheets at the start; legs swing only while it walks */
      var man = new T.Group();
      function part(g, m, x, y, z) { var p = new T.Mesh(g, m); p.position.set(x, y, z); p.castShadow = true; man.add(p); return p; }
      var body = part(new T.CylinderGeometry(.085, .125, .34, 18), mats.ink, 0, .42, 0);
      part(new T.SphereGeometry(.1, 20, 14), mats.head, 0, .7, 0);
      var legG = new T.CylinderGeometry(.034, .034, .28, 10); legG.translate(0, -.14, 0);
      var L1 = part(legG, mats.ink, 0, .28, .05), L2 = part(legG, mats.ink, 0, .28, -.05);
      var book = part(new T.BoxGeometry(.05, .19, .15), mats.head, .11, .42, .02);
      man.scale.setScalar(1.35); scene.add(man);

      function colours() {
        var brand = ctx.color('--c-brand', '#0b7a3e'), bg = ctx.color('--c-bg', '#fff'), dark = bg.r + bg.g + bg.b < 1.2;
        mats.a.color.copy(brand); mats.b.color.copy(brand).lerp(dark ? new T.Color('#22332a') : new T.Color('#ffffff'), dark ? .72 : .8);
        mats.g.color.copy(ctx.color('--c-accent', '#ffe27a')); if (!dark) mats.g.color.lerp(new T.Color('#ffc400'), .45);
        mats.base.color.copy(ctx.color('--c-line', '#d6dfd9'));
        mats.ink.color.copy(ctx.color('--c-ink', '#0f1f17')); mats.head.color.copy(dark ? new T.Color('#e8c547') : new T.Color('#f2c84b'));
        hemi.intensity = dark ? 1.25 : 1.5; ground.material.opacity = dark ? .4 : .16;
      }
      var m4 = new T.Matrix4(), q = new T.Quaternion(), P = new T.Vector3(), C = new T.Vector3();
      var X = function (i) { return (i - (N - 1) / 2) * STEP; }, unit = 1, sheet = 1000;
      function measure() { sheet = sheetOf(topOf(S)); unit = MAXH / (topOf(S) / sheet); }
      function pile(mesh, k, i, z, from, to, depth, year) {  /* sheets between two values (in money) */
        var a = from / sheet, b = to / sheet, y = a;
        while (y < b - 1e-6 && k < CAP) {
          var next = Math.min(b, Math.floor(y + 1e-6) + 1), h = (next - y) * unit, air = Math.min(.018, h * .25);
          P.set(X(i), y * unit + h / 2, z); C.set(.84, Math.max(.004, h - air), depth);
          mesh.setMatrixAt(k, m4.compose(P, q, C)); mesh.userData.y = mesh.userData.y || []; mesh.userData.y[k] = year; k++; y = next;
        }
        return k;
      }
      function lay() {
        var a = 0, b = 0, g = 0;
        for (var i = 0; i < S.me.length; i++) {
          var f = grow[i] === undefined ? 1 : grow[i], e = 1 - Math.pow(1 - f, 3), me = S.me[i] * e, st = S.still[i] * e;
          a = pile(A, a, i, .56, 0, me, .86, i); b = pile(B, b, i, -.56, 0, st, .86, i);
          if (f >= 1 && Math.abs(me - st) >= sheet * .03) g = pile(G, g, i, me < st ? .33 : -.56, Math.min(me, st), Math.max(me, st), me < st ? .4 : .86, i);  /* on the learner's stack the gap stands behind the walker */
        }
        for (var j = 0; j < N; j++) for (var z = 0; z < 2; z++) {
          P.set(X(j), -.045, z ? .56 : -.56); C.set(.92, .05, .96); base.setMatrixAt(j * 2 + z, m4.compose(P, q, C)); base.userData.y = base.userData.y || []; base.userData.y[j * 2 + z] = j;
        }
        A.count = a; B.count = b; G.count = g; base.count = N * 2;
        [A, B, G, base].forEach(function (x) { x.instanceMatrix.needsUpdate = true; x.computeBoundingSphere(); });
      }
      var hAt = function (i) { i = Math.max(0, Math.min(S.me.length - 1, i)); var f = grow[i] === undefined ? 1 : grow[i]; return S.me[i] / sheet * unit * (1 - Math.pow(1 - f, 3)); };
      var stepT = 0;
      function place(dt) {
        var moving = Math.abs(at - pos) > .001, sp = walking ? .85 : 2.4;
        if (moving && !ctx.still) { dir = at > pos ? 1 : -1; pos += dir * Math.min(Math.abs(at - pos), dt * sp); stepT += dt * (walking ? 9 : 16); }
        else { pos = at; stepT = 0; }
        var i = Math.floor(pos), f = pos - i, t = Math.max(0, Math.min(1, (f - .32) / .36)); t = t * t * (3 - 2 * t);
        var y0 = hAt(i), y1 = hAt(Math.min(N - 1, i + 1)), y = y0 + (y1 - y0) * t + (f > .32 && f < .68 ? Math.sin((f - .32) / .36 * Math.PI) * .22 : 0);
        man.position.set(X(pos), y, .77); man.rotation.y = dir > 0 ? 0 : Math.PI;
        var a = Math.sin(stepT) * .6; L1.rotation.z = a; L2.rotation.z = -a; body.rotation.z = moving ? -.08 : 0; book.rotation.z = body.rotation.z;
        return moving;
      }
      api.lay = function () { measure(); lay(); };
      tint = function () { colours(); if (handle) handle.redraw(); };
      colours(); measure();
      if (!ctx.still) S.me.forEach(function (_, i) { grow[i] = -i * .09; });
      lay(); place(0);
      var was = false;
      return {
        frame: function (t, dt) {
          if (ctx.still) { grow = []; }
          var g = false;
          for (var i = 0; i < grow.length; i++) if (grow[i] !== undefined && grow[i] < 1) { grow[i] = Math.min(1, grow[i] + dt * 2); g = true; }
          if (g || dirty) { var keep = grow; grow = keep.map(function (v) { return Math.max(0, v); }); lay(); place(0); grow = keep; dirty = false; }
          var mv = g ? false : place(dt);
          if (was && !mv) { wait = 1.1; if (onstep) onstep(at, walking); }
          was = mv;
          if (walking && !mv && !g) {
            wait -= dt;
            if (wait <= 0) { if (at < S.me.length - 1) { at++; } else { walking = false; if (onstep) onstep(at, false); } }
          }
        },
        resize: function (w, h) {
          var a = w / h, d = Math.max(1, 2.3 / a), look = new T.Vector3(.1, 1.45, 0);
          ctx.camera.position.set(-2.4 * d, 1.2 + 3.7 * d, 9.6 * d); ctx.camera.lookAt(look);
        },
        pick: function (obj, hit) {
          var y = obj.userData.y && obj.userData.y[hit.instanceId];
          if (y !== undefined && y < S.me.length) { out.go(y); }
        }
      };
    }

    var out = {
      set: function (s) {
        var before = S.me.length; S = s; still(el, S); dirty = true;
        for (var i = 0; i < S.me.length; i++) grow[i] = i >= before && !(window.ND && ND.calm()) ? 0 : 1;
        at = S.me.length - 1; if (pos > at) pos = at;
        if (api.lay && ND.calm()) { grow = []; pos = at; }
        if (handle) handle.redraw();
      },
      go: function (i) { walking = false; at = Math.max(0, Math.min(S.me.length - 1, i)); if (handle) handle.redraw(); if (onstep) onstep(at, false); },
      walk: function (on) { if (window.ND && ND.calm()) return false; walking = !!on; if (on) { if (at >= S.me.length - 1) { at = 0; pos = 0; } wait = .4; if (onstep) onstep(at, true); } return walking; },
      sheet: function () { return sheetOf(topOf(S)); },
      dispose: function () { dead = true; mo.disconnect(); if (handle) handle.dispose(); handle = null; }
    };
    var mo = new MutationObserver(function () { if (tint) tint(); });
    mo.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    if (window.matchMedia) matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () { if (!dead && tint) tint(); });
    (function wait4(n) {  /* nd-stage.js loads with defer: it may arrive a moment later */
      if (dead) return;
      if (window.ND) handle = ND.stage(el, { build: build, fov: 30, camera: [-3.4, 5.3, 9.6], look: [0, 1.25, 0] });
      else if (n) setTimeout(function () { wait4(n - 1); }, 120);
    })(40);
    return out;
  }
  window.MIWalk = { mount: mount };
})();

/* Paper is white: print in the light colours whatever the screen shows, then go back. */
window.addEventListener('beforeprint', function () { if (window.UI) UI.applyTheme('light'); });
window.addEventListener('afterprint', function () { if (window.UI) UI.applyTheme(UI.theme()); });

/* On a phone the list of cases is a sideways strip: bring the current one into view without moving the page. */
window.MIStrip = function (el) {
  for (var p = el && el.parentElement; p && p !== document.body; p = p.parentElement) {
    if (p.scrollWidth > p.clientWidth + 2 && /auto|scroll/.test(getComputedStyle(p).overflowX)) {
      p.scrollLeft += el.getBoundingClientRect().left - p.getBoundingClientRect().left - 8;
      return;
    }
  }
};
