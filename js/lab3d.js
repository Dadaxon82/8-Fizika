/* Fizika 8 — 3D ko'rinish dvigateli (Three.js r128).
   Har bir <div class="v3" data-scene="KALIT" data-p='{...}' data-ctl="a,b"> uchun bitta ko'rinish yaratiladi.
   Sahnalar js/sahna8.js da: L3.S[KALIT] = {title, tags, ctl, def, dyn, build, reset, step, draw, read, graph, inset}.
   Qoida: ko'rinish, sonlar, jadval, grafik va tekshiruv bitta fizik funksiyadan (sahna.phys/step) oladi.
   Model vaqti kadr tezligiga bog'liq emas: qat'iy qadam H bilan integrallanadi; Pauza — vaqt (sekundomer) ham to'xtaydi. */
(() => {
  'use strict';
  const A = s => (window.YAF_ALIF ? window.YAF_ALIF.A(s) : String(s));
  const L3 = window.L3 = window.L3 || {};
  L3.S = L3.S || {};
  L3.A = A;
  const REDUCED = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const H = 1 / 240;                       // fizik qadam, s (model vaqti)
  // o'nli belgi: UZ va RU da vergul, EN da nuqta
  const fmt = (v, dp = 2) => { if (v == null || !isFinite(v)) return '—'; const s = Number(v).toFixed(dp).replace(/^-0(\.0+)?$/, '0$1'); return window.F8I && F8I.lang === 'en' ? s : s.replace('.', ','); };
  L3.fmt = fmt;
  const h = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  L3.h = h;
  const glOK = (() => { try { const c = document.createElement('canvas'); return !!(window.WebGLRenderingContext && (c.getContext('webgl') || c.getContext('experimental-webgl'))); } catch (e) { return false; } })();
  L3.glOK = glOK;

  // ---------- Three.js yordamchilari ----------
  const M = (color, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color, roughness: .55, metalness: .05 }, o, { metalness: Math.min(.3, o.metalness || .05) })); // atrof-muhit xaritasi yo'q: katta metallik qora ko'rinadi
  L3.M = M;
  L3.box = (w, hh, d, c, o) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, hh, d), c instanceof THREE.Material ? c : M(c, o)); m.castShadow = true; m.receiveShadow = true; return m; };
  L3.cyl = (r1, r2, hh, c, o, seg = 32) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, hh, seg), c instanceof THREE.Material ? c : M(c, o)); m.castShadow = true; return m; };
  L3.sph = (r, c, o) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 20), c instanceof THREE.Material ? c : M(c, o)); m.castShadow = true; return m; };
  L3.line = (pts, color = 0xffffff, dashed = false) => {
    const g = new THREE.BufferGeometry().setFromPoints(pts.map(p => new THREE.Vector3(...p)));
    const m = dashed ? new THREE.LineDashedMaterial({ color, dashSize: .05, gapSize: .04 }) : new THREE.LineBasicMaterial({ color });
    const l = new THREE.Line(g, m); if (dashed) l.computeLineDistances(); return l;
  };
  // Kanvas teksturasi (shkalalar, displeylar uchun)
  L3.canvasTex = (w, hh, draw) => {
    const c = document.createElement('canvas'); c.width = w; c.height = hh;
    const t = new THREE.CanvasTexture(c); t.anisotropy = 4; t._c = c; t._redraw = (...a) => { draw(c.getContext('2d'), w, hh, ...a); t.needsUpdate = true; };
    t._redraw(); return t;
  };
  // Hayotiy detallar: panjarali (fermali) konstruksiya — har juft nuqta orasiga ingichka sterjen (bitta InstancedMesh)
  L3.rods = (pairs, r, c, o) => {
    const m = new THREE.InstancedMesh(new THREE.CylinderGeometry(r, r, 1, 6), c instanceof THREE.Material ? c : M(c, o), pairs.length), up = new THREE.Vector3(0, 1, 0), mt = new THREE.Matrix4(), q = new THREE.Quaternion();
    pairs.forEach(([a, b], i) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), L = d.length(); q.setFromUnitVectors(up, d.normalize()); mt.compose(A.add(B).multiplyScalar(.5), q, new THREE.Vector3(1, L, 1)); m.setMatrixAt(i, mt); });
    m.castShadow = true; return m;
  };
  // to‘rtburchak kesimli ferma: (x0,y0,z0) dan o‘q bo‘ylab (ax: 'x' yoki 'y') len uzunlikda, kesim w×w, n bo‘lim
  L3.truss = (o, ax, len, w, n, r, c) => {
    const P = [], pt = (s, u, v) => ax === 'y' ? [o[0] + u, o[1] + s, o[2] + v] : [o[0] + s, o[1] + u, o[2] + v], cs = [[-w / 2, -w / 2], [w / 2, -w / 2], [w / 2, w / 2], [-w / 2, w / 2]];
    cs.forEach(([u, v]) => P.push([pt(0, u, v), pt(len, u, v)]));
    for (let i = 0; i <= n; i++) { const s = len * i / n; cs.forEach(([u, v], k) => { const [u2, v2] = cs[(k + 1) % 4]; P.push([pt(s, u, v), pt(s, u2, v2)]); if (i < n) P.push([pt(s, u, v), pt(s + len / n, u2, v2)]); }); }
    return L3.rods(P, r, c, { metalness: .4, roughness: .45 });
  };
  // Yog‘och teksturasi (stol, brusok, yashik)
  L3.wood = (base = '#a0703f', planks = 1) => L3.canvasTex(256, 256, (x, w, h) => {
    x.fillStyle = base; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 90; i++) { const y = (i * 37) % h; x.strokeStyle = `rgba(${i % 3 ? '60,35,15' : '255,230,190'},${.06 + (i % 5) * .025})`; x.lineWidth = 1 + (i % 3); x.beginPath(); x.moveTo(0, y); for (let k = 0; k <= w; k += 16) x.lineTo(k, y + 3 * Math.sin(k * .03 + i)); x.stroke(); }
    if (planks > 1) { x.fillStyle = 'rgba(40,22,8,.55)'; for (let i = 1; i < planks; i++) x.fillRect(0, h * i / planks - 2, w, 3); }
  });
  // G‘ildirak: rezina shina + metall gupchak (o‘qi z bo‘ylab)
  L3.wheel = (r, wd) => {
    const g = new THREE.Group(), t = L3.cyl(r, r, wd, 0x1f2328, { roughness: .9 }, 20), hb = L3.cyl(r * .55, r * .55, wd * 1.15, 0xcbd5e1, { metalness: .8, roughness: .25 }, 16);
    t.rotation.x = hb.rotation.x = Math.PI / 2; g.add(t, hb); return g;
  };
  // Kuch strelkasi: shartli tasvir, uzunligi kuchga proporsional
  let UP = null;
  L3.arrow = (color) => {
    const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color });
    g._s = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 10), m); g._h = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 16), m); g.add(g._s, g._h); return g;
  };
  L3.setArrow = (a, from, dir, len) => {
    if (!(len > 1e-4)) { a.visible = false; return; }
    const hl = Math.min(.15, len * .42), w = Math.min(.018, .008 + len * .02);
    a.visible = true; a.position.set(...from); a.quaternion.setFromUnitVectors(UP || (UP = new THREE.Vector3(0, 1, 0)), new THREE.Vector3(...dir).normalize());
    a._s.scale.set(w, len - hl, w); a._s.position.y = (len - hl) / 2; a._h.scale.set(hl * .36, hl, hl * .36); a._h.position.y = len - hl / 2;
  };

  // ---------- Ko'rinish (View) ----------
  class View {
    constructor(host) {
      this.host = host;
      this.key = host.dataset.scene;
      this.sc = L3.S[this.key];
      if (!this.sc) { host.textContent = 'Sahna topilmadi: ' + this.key; return; }
      let p0 = {}; try { p0 = JSON.parse(host.dataset.p || '{}'); } catch (e) { }
      this.p = Object.assign({}, this.sc.def, p0);
      this.p0 = Object.assign({}, this.p);
      const ctl = host.dataset.ctl;
      this.ctlKeys = ctl === '' ? [] : (ctl ? ctl.split(',') : Object.keys(this.sc.ctl || {}));
      this.t = 0; this.acc = 0; this.speed = 1; this.paused = !this.sc.dyn; this.hid = null; this.series = {}; this.o = {}; this.lbl = {};
      this.listeners = [];
      this.layout();
      if (glOK && window.THREE) this.init3d(); else this.noGL();
      this.buildControls();
      this.restart();
      this.loop = this.loop.bind(this);
      this.visible = true;
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(es => { this.visible = es[0].isIntersecting; if (this.visible) this.kick(); }, { rootMargin: '100px' }).observe(host);
      }
      this.kick();
      host._v = this;
    }
    layout() {
      const sc = this.sc, host = this.host;
      host.classList.add('v3-on');
      const title = host.dataset.title || sc.title;
      host.innerHTML = '';
      const head = h('div', 'v3-head', `<b>${A(title)}</b>`);
      this.tagsEl = h('div', 'v3-tags');
      head.appendChild(this.tagsEl);
      const stage = this.stage = h('div', 'v3-stage');
      stage.tabIndex = 0;
      stage.setAttribute('role', 'img');
      stage.setAttribute('aria-label', A(`3D model: ${title}. Kamerani sichqoncha yoki barmoq bilan aylantiring; klaviaturada strelkalar — aylantirish, + va − — yaqinlashtirish, 0 — kamerani tiklash.`));
      this.lblLayer = h('div', 'v3-lbl'); stage.appendChild(this.lblLayer);
      const cam = h('div', 'v3-cam');
      [['−', 'Uzoqlashtirish', () => this.zoom(1.15)], ['+', 'Yaqinlashtirish', () => this.zoom(1 / 1.15)], ['⟲', 'Kamerani tiklash', () => this.camReset()]].forEach(([t, l, f]) => {
        const b = h('button', 'v3-btn', t); b.type = 'button'; b.title = A(l); b.setAttribute('aria-label', A(l)); b.onclick = f; cam.appendChild(b);
      });
      stage.appendChild(cam);
      const side = this.side = h('div', 'v3-side');
      this.ctlEl = h('div', 'v3-ctl');
      this.readEl = h('div', 'v3-read'); this.readEl.setAttribute('aria-live', 'polite');
      side.append(this.ctlEl, this.readEl);
      if (sc.graph && host.dataset.graph !== '0') { this.gEl = h('canvas', 'v3-graph'); this.gEl.width = 520; this.gEl.height = 260; this.gEl.setAttribute('role', 'img'); this.gEl.setAttribute('aria-label', A('Grafik: ' + (sc.graph.title || ''))); side.appendChild(this.gEl); }
      if (sc.inset) { this.iEl = h('canvas', 'v3-inset'); this.iEl.width = 520; this.iEl.height = 200; this.iEl.setAttribute('role', 'img'); this.iEl.setAttribute('aria-label', A(sc.insetLabel || 'Asbob shkalasi yaqindan')); side.appendChild(this.iEl); }
      const bar = h('div', 'v3-bar');
      if (sc.dyn && !sc.anim) {
        this.playBtn = h('button', 'v3-btn wide', ''); this.playBtn.type = 'button'; this.playBtn.onclick = () => this.paused ? this.play() : this.pause();
        const rs = h('button', 'v3-btn wide', A('↺ Qayta boshlash')); rs.type = 'button'; rs.onclick = () => { this.restart(); this.play(); };
        const sp = h('select', 'v3-sel'); sp.setAttribute('aria-label', A('Model vaqti tezligi'));
        [[.25, '×0,25 (sekin)'], [.5, '×0,5'], [1, '×1 (real)'], [2, '×2']].forEach(([v, t]) => { const o = h('option', null, A(t)); o.value = v; if (v === 1) o.selected = true; sp.appendChild(o); });
        sp.onchange = () => { this.speed = +sp.value; this.updTags(); };
        bar.append(this.playBtn, rs, sp);
      }
      if (sc.anim) { this.playBtn = h('button', 'v3-btn wide', ''); this.playBtn.type = 'button'; this.playBtn.onclick = () => this.paused ? this.play() : this.pause(); bar.append(this.playBtn); }
      if (sc.buttons) sc.buttons.forEach(([t, f]) => { const b = h('button', 'v3-btn wide', A(t)); b.type = 'button'; b.onclick = () => { f(this); this.kick(); }; bar.appendChild(b); });
      host.append(head, h('div', 'v3-grid'));
      host.lastChild.append(stage, side);
      host.appendChild(bar);
      this.statusEl = h('p', 'v3-status muted'); this.statusEl.setAttribute('aria-live', 'polite'); host.appendChild(this.statusEl);
    }
    // Til almashganda: yozuvlar, boshqaruv va 3D yorliqlar yangi tilda qayta chiziladi (sahna va hisob o'zgarmaydi)
    relang() {
      const sc = this.sc, title = this.host.dataset.title || sc.title, hb = this.host.querySelector('.v3-head b');
      if (hb) hb.innerHTML = A(title);
      this.stage.setAttribute('aria-label', A(`3D model: ${title}. Kamerani sichqoncha yoki barmoq bilan aylantiring; klaviaturada strelkalar — aylantirish, + va − — yaqinlashtirish, 0 — kamerani tiklash.`));
      this.stage.querySelectorAll('.v3-cam .v3-btn').forEach((b, i) => { const l = ['Uzoqlashtirish', 'Yaqinlashtirish', 'Kamerani tiklash'][i]; b.title = A(l); b.setAttribute('aria-label', A(l)); });
      if (this.gEl) this.gEl.setAttribute('aria-label', A('Grafik: ' + ((sc.graph && sc.graph.title) || '')));
      if (this.iEl) this.iEl.setAttribute('aria-label', A(sc.insetLabel || 'Asbob shkalasi yaqindan'));
      const bar = this.host.querySelector('.v3-bar');
      if (bar) {
        const bs = [...bar.querySelectorAll('button.v3-btn')]; let i = sc.dyn ? 1 : 0;
        if (sc.dyn && !sc.anim) { bs[1].textContent = A('↺ Qayta boshlash'); i = 2; const sp = bar.querySelector('select'); sp.setAttribute('aria-label', A('Model vaqti tezligi')); [...sp.options].forEach((o, j) => { o.textContent = A(['×0,25 (sekin)', '×0,5', '×1 (real)', '×2'][j]); }); }
        (sc.buttons || []).forEach(([t], j) => { if (bs[i + j]) bs[i + j].textContent = A(t); });
      }
      this.ctlEl.innerHTML = ''; this.buildControls();
      for (const k in this.lbl) this.lbl[k]._t = null;
      this._st = null; this._rd = null; if (this.nogl) this.noGL();
      this.updTags(); this.updPlay(); this.render(); this.kick();
    }
    updTags() {
      const tags = (typeof this.sc.tags === 'function' ? this.sc.tags(this) : this.sc.tags) || [];
      const sp = this.sc.dyn && this.speed !== 1 ? [`Vaqt ×${String(this.speed).replace('.', ',')}`] : [];
      this.tagsEl.innerHTML = tags.concat(sp).map(t => `<span class="v3-tag">${A(t)}</span>`).join('');
    }
    init3d() {
      const W = 640, Hh = 400;
      const r = this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, preserveDrawingBuffer: false });
      r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
      r.outputEncoding = THREE.LinearEncoding;
      this.stage.prepend(r.domElement);
      const s = this.scene = new THREE.Scene();
      s.background = new THREE.Color();
      this.hemi = new THREE.HemisphereLight(0xffffff, 0x99aabb, .62); s.add(this.hemi);
      const d = new THREE.DirectionalLight(0xffffff, .55); d.position.set(3, 6, 4); d.castShadow = true; d.shadow.mapSize.set(1024, 1024);
      Object.assign(d.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4 }); d.shadow.radius = 3;
      s.add(d);
      const floor = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), M(0xd7e0ec, { roughness: .95 }));
      floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; floor.position.y = -.001; s.add(floor);
      this.floor = floor; this.theme();
      this.camera = new THREE.PerspectiveCamera(40, W / Hh, .01, 200);
      const c0 = (typeof this.sc.cam === 'function' ? this.sc.cam(this.p) : this.sc.cam) || { t: [0, .6, 0], r: 4, th: .5, ph: 1.15 };
      this.cam0 = Object.assign({}, c0); this.cam = Object.assign({}, c0, { t: c0.t.slice() });
      this.root = new THREE.Group(); s.add(this.root);
      this.sc.build && this.sc.build(this, THREE);
      this.bindOrbit();
      this.resize();
      new ResizeObserver(() => { this.resize(); this.kick(); }).observe(this.stage);
      addEventListener('resize', () => { this.theme(); this.resize(); this.kick(); });
    }
    // Kun/tun rejimi almashsa, sahna foni ham almashadi
    theme() {
      const dark = document.documentElement.dataset.theme !== 'light';
      this.scene.background.setHex(dark ? 0x0f1b30 : 0xeaf1f9); this.floor.material.color.setHex(dark ? 0x1a2a45 : 0xdbe5f0); this.hemi.groundColor.setHex(dark ? 0x556688 : 0x99aabb);
      this.scene.fog = new THREE.Fog(dark ? 0x0f1b30 : 0xeaf1f9, 6, 14);
    }
    noGL() {
      if (!this.nogl) { this.stage.classList.add('nogl'); this.stage.appendChild(this.nogl = h('div', 'v3-nogl')); }
      this.nogl.innerHTML = A(`<b>3D ko‘rinish ochilmadi</b> (brauzerda WebGL o‘chirilgan yoki qo‘llab-quvvatlanmaydi). Model hisoblari ishlayveradi: parametrlarni o‘zgartiring, o‘ngdagi sonlar va grafikni kuzating. ${this.sc.text || ''}`);
    }
    resize() {
      if (!this.renderer) return;
      const w = this.stage.clientWidth || 640, hh = Math.max(240, Math.min(520, Math.round(w * .62)));
      // kamida 2x: 1x ekranda ham supersampling (chiziqlar tiniq), brauzer masshtabi o‘zgarsa ham yangilanadi
      this.renderer.setPixelRatio(Math.min(2, Math.max(1.5, window.devicePixelRatio || 1)));
      this.renderer.setSize(w, hh, false); this.renderer.domElement.style.width = '100%'; this.renderer.domElement.style.height = hh + 'px';
      this.camera.aspect = w / hh; this.W = w; this.Hh = hh;
      // tor ekranda (balandlik kamida 240 px) sahnaning ikki cheti kesilmasin: gorizontal ko'rish burchagi keng ekrandagidek qoladi
      this.camera.fov = 2 * Math.atan(Math.tan(Math.PI / 9) * Math.max(1, 1.6 * hh / w)) * 180 / Math.PI; this.camera.updateProjectionMatrix();
    }
    bindOrbit() {
      const el = this.renderer.domElement, st = this.stage; let drag = null; const pts = new Map();
      el.style.touchAction = 'pan-y'; // telefonda sahifani tik aylantirish to'silmaydi
      el.addEventListener('pointerdown', e => { el.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); drag = [e.clientX, e.clientY]; });
      el.addEventListener('pointermove', e => {
        if (!pts.has(e.pointerId)) return;
        const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
        if (pts.size === 2) { const [a, b] = [...pts.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (this._pd) this.zoom(this._pd / d); this._pd = d; return; }
        this.cam.th -= (e.clientX - prev[0]) * .008; this.cam.ph = Math.max(.15, Math.min(1.55, this.cam.ph - (e.clientY - prev[1]) * .006)); this.kick();
      });
      const up = e => { pts.delete(e.pointerId); this._pd = null; drag = null; };
      el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
      el.addEventListener('wheel', e => { if (!e.ctrlKey && document.activeElement !== st) return; e.preventDefault(); this.zoom(e.deltaY > 0 ? 1.1 : 1 / 1.1); }, { passive: false });
      st.addEventListener('keydown', e => {
        if (e.target !== st) return;
        const k = e.key; let used = true;
        if (k === 'ArrowLeft') this.cam.th += .12; else if (k === 'ArrowRight') this.cam.th -= .12;
        else if (k === 'ArrowUp') this.cam.ph = Math.max(.15, this.cam.ph - .08); else if (k === 'ArrowDown') this.cam.ph = Math.min(1.55, this.cam.ph + .08);
        else if (k === '+' || k === '=') this.zoom(1 / 1.15); else if (k === '-' || k === '_') this.zoom(1.15);
        else if (k === '0') this.camReset(); else if (k === ' ' && this.sc.dyn) { this.paused ? this.play() : this.pause(); }
        else used = false;
        if (used) { e.preventDefault(); this.kick(); }
      });
    }
    zoom(f) { if (!this.cam) return; this.cam.r = Math.max(.4, Math.min(40, this.cam.r * f)); this.kick(); }
    camReset() { if (!this.cam0) return; this.cam = Object.assign({}, this.cam0, { t: this.cam0.t.slice() }); this.kick(); }
    placeCam() {
      const c = this.cam, cp = this.camera;
      cp.position.set(c.t[0] + c.r * Math.sin(c.ph) * Math.sin(c.th), c.t[1] + c.r * Math.cos(c.ph), c.t[2] + c.r * Math.sin(c.ph) * Math.cos(c.th));
      cp.lookAt(...c.t);
    }
    // Yorliq (HTML), 3D nuqtaga bog'langan
    label(key, text, pos, cls = '') {
      if (!this.renderer) return;
      let e = this.lbl[key];
      if (!e) { e = this.lbl[key] = h('span', 'v3-l ' + cls); this.lblLayer.appendChild(e); }
      if (text == null) { e.style.display = 'none'; return; }
      if (this.hid && key === 'v_' + this.hid) text = text.replace(/=.*/, '= ?');
      if (e._t !== text) { e.innerHTML = A(text); e._t = text; }
      e._p = pos; e.style.display = '';
    }
    placeLabels() {
      const v = new THREE.Vector3(), W = this.W, band = [], cam = this.stage.querySelector('.v3-cam');
      const tug = cam.offsetTop < 60 ? cam.offsetWidth + 10 : 0; // kamera tugmalari sahna ustida turgan eni (telefonda ular ostida)
      const L = Object.values(this.lbl).filter(e => e._p && e.style.display !== 'none').map(e => [e, e.offsetWidth, e.offsetHeight]);
      for (const [e, w, q] of L) {
        v.set(...e._p).project(this.camera);
        if (v.z > 1) { e.style.visibility = 'hidden'; continue; }
        e.style.visibility = '';
        const X = (v.x + 1) / 2 * W, Y = (1 - v.y) / 2 * this.Hh; let x = X - w / 2, y = e.classList.contains('ost') ? Y + 4 : Y - q * 1.2; // «ost» — nuqta ostiga
        // nuqtasi ko'rinib turgan yorliq chetda kesilmasin, tugma yoki boshqa yorliq bilan ustma-ust tushmasin
        if (X > 0 && X < W && Y > 0 && Y < this.Hh) for (let n = 0; n < 5; n++) {
          y = Math.max(3, Math.min(this.Hh - q - 3, y)); x = Math.max(3, Math.min(W - w - 3 - (y < 54 ? tug : 0), x));
          const b = band.find(b => x < b[0] + b[2] && b[0] < x + w && y < b[1] + b[3] && b[1] < y + q); if (!b) break;
          y = b[1] - q - 2 > 3 ? b[1] - q - 2 : b[1] + b[3] + 2;
        }
        band.push([x, y, w, q]);
        e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
      }
    }
    buildControls() {
      const sc = this.sc; this.inputs = {};
      this.ctlKeys.forEach(k => {
        const c = sc.ctl[k]; if (!c) return;
        const id = 'v3' + Math.random().toString(36).slice(2, 8) + k;
        const row = h('div', 'v3-row');
        if (c.opts) {
          row.innerHTML = `<label for="${id}">${A(c.l)}</label>`;
          const s = h('select', 'v3-sel'); s.id = id;
          c.opts.forEach((o, i) => { const op = h('option', null, A(o)); op.value = i; s.appendChild(op); });
          s.value = this.p[k]; s.onchange = () => this.set({ [k]: +s.value }, true);
          row.appendChild(s); this.inputs[k] = s;
        } else {
          row.innerHTML = `<label for="${id}">${A(c.l)}: <output>${fmt(this.p[k], c.dp ?? 1)}</output> ${A(c.u || '')}</label>`;
          const r = h('input'); r.type = 'range'; r.id = id; r.min = c.min; r.max = c.max; r.step = c.st || .1; r.value = this.p[k];
          r.oninput = () => this.set({ [k]: +r.value }, true);
          row.appendChild(r); this.inputs[k] = r;
        }
        this.ctlEl.appendChild(row);
      });
      if (!this.ctlKeys.length) this.ctlEl.style.display = 'none';
    }
    syncControls() {
      for (const k in this.inputs) {
        const i = this.inputs[k]; i.value = this.p[k];
        const o = i.parentNode.querySelector('output'); if (o) o.textContent = fmt(this.p[k], this.sc.ctl[k].dp ?? 1);
      }
    }
    set(p, user) {
      Object.assign(this.p, p);
      this.syncControls();
      const live = this.sc.anim || Object.keys(p).every(k => (this.sc.live || []).includes(k));
      if (this.sc.dyn && !live) { this.restart(); if (user && this.sc.autoplay !== false) this.play(); }
      else { this.sc.reset && !this.sc.dyn && this.sc.reset(this); this.render(); }
      this.emit('set', p);
      this.kick();
    }
    restart() { this.t = 0; this.acc = 0; this.done = false; this._lastRec = null; this.series = {}; this.sc.reset && this.sc.reset(this); this.paused = this.sc.dyn ? !(this.sc.anim && !REDUCED()) : this.paused; if (!this.sc.anim) this.record(true); this.render(); this.updTags(); this.updPlay(); this.emit('restart'); }
    play() { if (!this.sc.dyn) return; if (this.done) this.restart(); this.paused = false; this.last = null; this.updPlay(); this.kick(); this.emit('play'); }
    pause() { this.paused = true; this.updPlay(); this.emit('pause'); }
    updPlay() { if (this.playBtn) this.playBtn.textContent = A(this.paused ? (this.sc.anim ? '▶ Harakatni ko‘rsatish' : this.t > 0 && !this.done ? '▶ Davom etish' : '▶ Boshlash') : '⏸ Pauza'); }
    on(f) { this.listeners.push(f); }
    emit(ev, d) { this.listeners.forEach(f => f(ev, d, this)); }
    record(force) {
      const g = this.sc.graph; if (!g || g.f) return;
      const tt = this.sc.gx ? this.sc.gx(this) : this.t;
      if (!force && this._lastRec != null && tt - this._lastRec < (g.dt || .05)) return;
      this._lastRec = tt;
      const vals = this.sc.gy(this);
      (this.series.x = this.series.x || []).push(tt);
      vals.forEach((v, i) => (this.series[i] = this.series[i] || []).push(v));
    }
    kick() { if (!this.raf) this.raf = requestAnimationFrame(this.loop); }
    loop(ts) {
      this.raf = null;
      if (!this.visible) return;
      const sc = this.sc;
      if (sc.dyn && !this.paused) {
        const dt = this.last == null ? 0 : Math.min(.1, (ts - this.last) / 1000);
        this.last = ts;
        if (sc.anim) { this.t += dt; this.scene && sc.step && sc.step(this, dt); }
        else this.acc += dt * this.speed;
        let n = 0;
        while (this.acc >= H && n < 2000) { this.acc -= H; this.t += H; sc.step(this, H); n++; this.record(); if (this.done) { this.pause(); break; } }
      } else this.last = null;
      this.render();
      if (sc.dyn && !this.paused) this.kick();
    }
    render() {
      const sc = this.sc;
      sc.draw && this.scene && sc.draw(this, THREE);
      if (this.renderer) { this.placeCam(); this.renderer.render(this.scene, this.camera); this.placeLabels(); }
      this.drawRead(); this.drawGraph(); this.drawInset();
      if (sc.status) { const s = sc.status(this); if (s !== this._st) { this.statusEl.innerHTML = A(s || ''); this._st = s; } }
    }
    // Mashq rejimi: berilgan kattaliklar boshqaruvda, qidirilayotgani yashirin
    setHid(k) { this.hid = k; for (const q in this.lbl) this.lbl[q]._t = null; this._rh = null; this.render(); this.kick(); }
    readings() { return this.sc.read ? this.sc.read(this) : []; }
    drawRead() {
      const rs = this.readings().filter(r => !this.hid || r[0] === this.hid).map(r => this.hid ? [r[0], r[1], '?', '', 0] : r);
      const html = rs.map(([k, l, v, u, dp]) => `<span>${A(l)}</span><b>${typeof v === 'string' ? A(v) : fmt(v, dp ?? 2)}${u === '°' || !u ? '' : ' '}${A(u || '')}</b>`).join('');
      if (html !== this._rh) { this.readEl.innerHTML = html; this._rh = html; }
      this.readEl.style.display = rs.length ? '' : 'none';
    }
    reading(key) { const r = this.readings().find(x => x[0] === key); return r ? r[2] : undefined; }
    drawGraph() {
      if (!this.gEl) return;
      const g = this.sc.graph, c = this.gEl.getContext('2d'), W = this.gEl.width, Hh = this.gEl.height;
      const x0 = g.xmin ? g.xmin(this) : 0;
      if (g.f) { // formulaga ko'ra egri chiziq: bitta fizik funksiyadan
        const xm = g.xmax(this); this.series = { x: [] };
        for (let i = 0; i <= 80; i++) { const x = x0 + (xm - x0) * i / 80; this.series.x.push(x); g.f(this, x).forEach((v, j) => (this.series[j] = this.series[j] || []).push(isFinite(v) ? v : 0)); }
      }
      const css = getComputedStyle(document.documentElement);
      const tx = css.getPropertyValue('--text').trim() || '#e2e8f0', mu = css.getPropertyValue('--muted').trim() || '#94a3b8', ln = css.getPropertyValue('--line').trim() || '#334155';
      c.clearRect(0, 0, W, Hh);
      const L = 62, R = 16, T = 30, B = 46, pw = W - L - R, ph = Hh - T - B;
      const xs = this.series.x || [];
      const xmax = Math.max(g.xmax ? g.xmax(this) : 1, xs.length ? xs[xs.length - 1] : 1);
      let ymin = 0, ymax = g.ymax ? g.ymax(this) : 1;
      g.y.forEach((_, i) => (this.series[i] || []).forEach(v => { if (v > ymax) ymax = v; if (v < ymin) ymin = v; }));
      if (g.ymin) ymin = Math.min(ymin, g.ymin(this));
      const X = x => L + (x - x0) / ((xmax - x0) || 1) * pw, Y = y => T + ph - (y - ymin) / ((ymax - ymin) || 1) * ph;
      c.strokeStyle = ln; c.lineWidth = 1; c.font = '15px Inter, sans-serif'; c.fillStyle = mu;
      for (let i = 0; i <= 4; i++) {
        const yy = T + ph * i / 4, xx = L + pw * i / 4;
        c.beginPath(); c.moveTo(L, yy); c.lineTo(L + pw, yy); c.moveTo(xx, T); c.lineTo(xx, T + ph); c.stroke();
        c.textAlign = 'right'; c.fillText(fmt(ymax - (ymax - ymin) * i / 4, ymax - ymin < 2 ? 2 : ymax - ymin > 40 ? 0 : 1), L - 6, yy + 4);
        c.textAlign = 'center'; c.fillText(fmt(x0 + (xmax - x0) * i / 4, xmax - x0 < 4 ? 2 : xmax - x0 > 40 ? 0 : 1), xx, T + ph + 18);
      }
      c.fillStyle = tx; c.textAlign = 'center'; c.fillText(A(g.xl || 't, s'), L + pw / 2, Hh - 6);
      const cols = document.documentElement.dataset.theme === 'light' ? ['#0e7490', '#be185d', '#b45309', '#4d7c0f'] : ['#22d3ee', '#f472b6', '#fbbf24', '#a3e635'];
      g.y.forEach((lab, i) => {
        const ys = this.series[i] || []; c.strokeStyle = cols[i]; c.lineWidth = 2.2; c.beginPath();
        ys.forEach((v, j) => { const px = X(xs[j]), py = Y(v); j ? c.lineTo(px, py) : c.moveTo(px, py); }); c.stroke();
        c.fillStyle = cols[i]; c.textAlign = 'left'; c.fillText(A(lab), L + 4 + i * 140, T - 10);
      });
      if (g.pt && !this.hid) { const [px, py] = g.pt(this); c.fillStyle = '#f97316'; c.beginPath(); c.arc(X(px), Y(py), 6, 0, 7); c.fill(); c.setLineDash([4, 4]); c.strokeStyle = '#f97316'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(X(px), Y(ymin)); c.lineTo(X(px), Y(py)); c.lineTo(L, Y(py)); c.stroke(); c.setLineDash([]); }
      if (g.extra) g.extra(this, c, X, Y);
    }
    drawInset() {
      if (!this.iEl) return;
      const c = this.iEl.getContext('2d'); c.clearRect(0, 0, this.iEl.width, this.iEl.height);
      this.sc.inset(this, c, this.iEl.width, this.iEl.height);
    }
  }
  L3.View = View;
  // Modellar ko'rinishga yaqinlashganda yaratiladi: sahifada ortiqcha WebGL oynasi ochilmaydi
  L3.ensure = e => {
    if (!e || e._v || e.classList.contains('v3-on')) return e && e._v;
    try { new View(e); (e._mounted || []).forEach(f => f(e._v)); } catch (err) { console.error(err); e.textContent = A('3D model ochilmadi. Sahifani yangilang.'); }
    return e._v;
  };
  L3.when = (e, f) => { if (e._v) f(e._v); else (e._mounted = e._mounted || []).push(f); };
  const near = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { near.unobserve(x.target); L3.ensure(x.target); } }), { rootMargin: '300px' }) : null;
  L3.mount = (root = document) => root.querySelectorAll('.v3:not(.v3-on)').forEach(e => { if (!near || e.closest('main[data-lab],.model-full')) L3.ensure(e); else near.observe(e); });
  // Shkala chizish (inset va teksturalar uchun umumiy)
  L3.scale = (c, x0, y0, len, vmin, vmax, step, major, label, vert = false, color = '#e5edf8') => {
    c.strokeStyle = color; c.fillStyle = color; c.lineWidth = 1.4; c.font = '13px Inter, sans-serif';
    const n = Math.round((vmax - vmin) / step);
    for (let i = 0; i <= n; i++) {
      const v = vmin + i * step, f = i / n, big = Math.abs(v / major - Math.round(v / major)) < 1e-6, mid = !big && Math.abs(v / (major / 2) - Math.round(v / (major / 2))) < 1e-6;
      const tl = big ? 18 : mid ? 12 : 7;
      c.beginPath();
      if (vert) { const y = y0 - f * len; c.moveTo(x0, y); c.lineTo(x0 + tl, y); if (big) { c.textAlign = 'left'; c.fillText(label(v), x0 + 22, y + 4); } }
      else { const x = x0 + f * len; c.moveTo(x, y0); c.lineTo(x, y0 + tl); if (big) { c.textAlign = 'center'; c.fillText(label(v), x, y0 + 32); } }
      c.stroke();
    }
  };
  // tarjima lug'ati yuklangach chiziladi; til almashsa — relang()
  document.addEventListener('DOMContentLoaded', () => (window.F8I ? F8I.ready : Promise.resolve()).then(() => L3.mount()));
  addEventListener('f8:lang', () => document.querySelectorAll('.v3-on').forEach(e => e._v && e._v.relang()));
})();
