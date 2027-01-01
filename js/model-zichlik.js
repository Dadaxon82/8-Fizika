/* «Interaktiv model: zichlik (3D)» — 1.2-mavzu.
   Sakkiz sahna bitta 3D olamda (1 birlik = 1 cm), darslik ketma-ketligida:
   1 bir xil hajm — har xil massa · 2 kub: tarozi va chizg‘ich · 3 tosh: siqib chiqarish usuli · 4 suyuqlik: tarozi (tara) va menzurka ·
   5 suzadimi yoki cho‘kadimi (akvarium) · 6 aysberg · 7 zichlik minorasi · 8 temir kema (o‘rtacha zichlik).
   Fizika: suzish va cho‘kish — Arximed kuchi, og‘irlik va qovushoqlik qarshiligi bilan RK4 integrallash (kichik qadamlarda).
   Ota sahifadan postMessage: {m3d:'tour'} — ovozli namoyish, {m3d:'stop'} — to‘xtatish, {m3d:'scene', s:'minora'} — sahnani ochish. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const AL = s => window.YAF_ALIF ? YAF_ALIF.A(String(s)) : String(s);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const f = (v, d = 1) => { let s = (+v).toFixed(d); if (/^-0(\.0*)?$/.test(s)) s = s.slice(1); s = s.replace('-', '−'); if (Math.abs(v) >= 10000) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return window.F8I && F8I.lang === 'en' ? s : s.replace('.', ','); };
  const num = s => parseFloat(String(s).replace(/\s/g, '').replace(',', '.').replace('−', '-'));
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const rnd = (a, b, st) => { const v = a + Math.random() * (b - a); return st ? Math.round(v / st) * st : v; };
  const ease = u => u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const GRAV = 980; // cm/s²
  const QAYTA = []; // til almashganda kanvasdagi yozuvlar (cm, ml, nom) qayta chiziladi

  const SCN = ['hajm', 'kub', 'tosh', 'suyuqlik', 'suzish', 'aysberg', 'minora', 'kema'];
  const NAMES = ['1 · Bir xil hajm', '2 · Kub', '3 · Tosh', '4 · Suyuqlik', '5 · Suzadimi?', '6 · Aysberg', '7 · Zichlik minorasi', '8 · Temir kema'];
  // moddalar: nomi, zichlik (g/cm³), rangi
  const MAT = [['po‘kak', .25, 0xd9a86c], ['yog‘och (qarag‘ay)', .5, 0xc98d4a], ['muz', .92, 0xdff3ff], ['plastmassa', .95, 0x22c55e], ['saksovul', 1.1, 0x6b4423],
    ['g‘isht', 1.9, 0xb4532a], ['alyuminiy', 2.7, 0xcfd6de], ['temir', 7.9, 0x8a939e], ['mis', 8.9, 0xc8743c], ['qo‘rg‘oshin', 11.34, 0x6b7280], ['oltin', 19.3, 0xf5c542], ['o‘z zichligingiz', 0, 0xf43f5e]];
  const LIQ = [['suv', 1, 0x3fa9ff], ['spirt', .79, 0xe8f1ff], ['o‘simlik moyi', .92, 0xf2c230], ['sut', 1.03, 0xf8fafc], ['glitserin', 1.26, 0xf472b6], ['asal', 1.42, 0xd97706], ['simob', 13.6, 0xb8c0cc]];
  const PRACT = new URLSearchParams(location.search || '?' + location.hash.slice(1)).get('mode') === 'practice'; // mashq rejimi: noma'lumni o'quvchi topadi
  const P = { slow: 1 };
  // Hisob funksiyalari bitta joyda: sahna, savol va sinov shu qiymatlardan foydalanadi. Ma'nosiz kirishda null qaytadi (NaN yoki Infinity emas).
  const Z = window.ZICHLIK = {
    rho: (m, V) => (m > 0 && V > 0 ? m / V : null), kub: a => (a > 0 ? a ** 3 : null), siqish: (v1, v2) => (v2 > v1 && v1 >= 0 ? v2 - v1 : null), tara: (m2, m1) => (m2 > m1 && m1 >= 0 ? m2 - m1 : null),
    botgan: (rj, rs) => (rj > 0 && rs > 0 ? Math.min(1, rj / rs) : null), kuch: (rj, rs, V, ulush) => (rs * ulush - rj) * V * 9.8, // natijaviy kuch, N (kg/m³, m³)
  };
  const S1 = { a: 5 };
  const S2 = { mat: 6, a: PRACT ? 2 : 3, hide: PRACT, st: 0 };
  const S3 = { V1: PRACT ? 40 : 50, Vs: PRACT ? 30 : 15, rho: PRACT ? 2.5 : 2.6, d: 0, run: false, dir: 1, step: 0, st: 0 };
  const S4 = { liq: 1, V: 80, tare: false, u: 0, run: false };
  const S5 = { mat: 2, r: 600, liq: 0, y: 0, v: 0, drop: false, done: false };
  const S6 = { ri: 920, rw: 1025 };
  const S7 = { obj: 2, rho: 1.03, y: 0, v: 0, run: false, done: false };
  const S8 = { load: 600, leak: false, y: 0, v: 0, sunk: 0 };
  const OBJ = { S1, S2, S3, S4, S5, S6, S7, S8 };
  let SCENE = 0, paused = false, READY = false;

  // ---------------- three.js ----------------
  const stage = $('#stage');
  let renderer, scene, camera, lupaCam, STARS;
  const G = SCN.map(() => new THREE.Group());
  const std = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .6 }, o));
  const cast = m => { m.castShadow = m.receiveShadow = true; return m; };
  const MAXA = () => renderer.capabilities.getMaxAnisotropy();
  const glassM = () => new THREE.MeshStandardMaterial({ color: 0xcfe8ff, transparent: true, opacity: .16, roughness: .05, metalness: .1, side: THREE.DoubleSide, depthWrite: false });
  const liqM = (c, o = .55) => new THREE.MeshStandardMaterial({ color: c, transparent: true, opacity: o, roughness: .1, depthWrite: false });

  function initThree() {
    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.autoClear = false;
    stage.prepend(renderer.domElement); renderer.domElement.tabIndex = 0;
    renderer.domElement.setAttribute('aria-label', AL('3D sahna: sichqoncha bilan aylantiring, g‘ildirakcha bilan yaqinlashtiring'));
    scene = new THREE.Scene(); scene.background = new THREE.Color(0x050a18); scene.fog = new THREE.Fog(0x050a18, 150, 700);
    camera = new THREE.PerspectiveCamera(40, 1, .1, 8000);
    lupaCam = new THREE.PerspectiveCamera(28, 1.47, .05, 400);
    scene.add(new THREE.HemisphereLight(0xbfd6ff, 0x0b1020, .8));
    const sun = new THREE.DirectionalLight(0xfff1d6, .95); sun.position.set(-30, 60, 40); sun.castShadow = true;
    sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -60, right: 60, top: 60, bottom: -60, far: 220 }); scene.add(sun);
    const fill = new THREE.DirectionalLight(0x9fb6ff, .35); fill.position.set(30, 20, 50); scene.add(fill);
    const sg = new THREE.BufferGeometry(), sp = [];
    for (let i = 0; i < 1800; i++) { const u = Math.random() * 2 * Math.PI, v = Math.random() * 2 - 1, r = 3600; sp.push(r * Math.cos(u) * Math.sqrt(1 - v * v), r * Math.abs(v) * .9 + 80, r * Math.sin(u) * Math.sqrt(1 - v * v)); }
    sg.setAttribute('position', new THREE.Float32BufferAttribute(sp, 3));
    STARS = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0x9fb6e8, size: 2.4, sizeAttenuation: false, fog: false })); scene.add(STARS);
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), std(0x0b1426, { roughness: 1 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; scene.add(fl);
    const g1 = new THREE.GridHelper(600, 120, 0x22365a, 0x16243f); g1.position.y = .01; scene.add(g1);
    G.forEach(g => scene.add(g));
    build1(); build2(); build3(); build4(); build5(); build6(); build7(); build8();
    resize(); new ResizeObserver(resize).observe(stage); new ResizeObserver(viewOffset).observe($('#scenes'));
    bindOrbit();
  }
  function resize() {
    const w = stage.clientWidth || innerWidth, h = stage.clientHeight || innerHeight;
    renderer.setPixelRatio(Math.min(3, Math.max(2, devicePixelRatio || 1)));
    renderer.setSize(w, h); camera.aspect = w / h; viewOffset();
  }
  function viewOffset() {
    const W = stage.clientWidth, H = stage.clientHeight, r = $('#side').getBoundingClientRect(), c = stage.getBoundingClientRect();
    const right = r.left > c.left + W * .4 && r.top < c.top + H * .5;
    const ox = right ? (c.right - r.left + 12) / 2 : 0, m = $('#scenes').getBoundingClientRect();
    MENU = { l: m.left - c.left, r: m.right - c.left, b: m.bottom - c.top, w: right ? r.left - c.left - 4 : W };
    camera.zoom = right ? Math.min(1, MENU.w / H / 1.2) : 1; // planshetda yon panel yonidagi tor joyga butun sahna sig'adi
    camera.setViewOffset(W, H, ox, right ? 0 : -MENU.b / 4, W, H); camera.updateProjectionMatrix(); // telefonda sahna tugmalari ostidan pastroq turadi
  }
  let MENU = { l: 0, r: 0, b: 0, w: 0 };

  // ---------------- orbit (inersiya bilan) ----------------
  const CAM = { t: V3(0, 0, 0), r: 40, th: .2, ph: 1, vth: 0, vph: 0, drag: false };
  let fly = null;
  function bindOrbit() {
    const el = renderer.domElement, pts = new Map(); let pd = null;
    el.addEventListener('pointerdown', e => { el.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); CAM.drag = true; fly = null; });
    el.addEventListener('pointermove', e => {
      if (!pts.has(e.pointerId)) return; const pr = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
      if (pts.size === 2) { const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pd) zoom(pd / d); pd = d; return; }
      CAM.vth = -(e.clientX - pr[0]) * .006; CAM.vph = -(e.clientY - pr[1]) * .005; CAM.th += CAM.vth; CAM.ph = clamp(CAM.ph + CAM.vph, .12, 1.52);
    });
    const up = e => { pts.delete(e.pointerId); pd = null; if (!pts.size) CAM.drag = false; };
    el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
    el.addEventListener('wheel', e => { e.preventDefault(); zoom(e.deltaY > 0 ? 1.1 : 1 / 1.1); }, { passive: false });
  }
  function zoom(k) { fly = null; CAM.r = clamp(CAM.r * k, 4, SCENE === 5 ? 700 : 260); }
  function camUpdate() {
    if (fly) {
      const u = clamp((performance.now() / 1000 - fly.t0) / 1.3, 0, 1), e = ease(u);
      CAM.t.lerpVectors(fly.ft, fly.tt, e); CAM.r = fly.fr + (fly.tr - fly.fr) * e; CAM.th = fly.fth + (fly.tth - fly.fth) * e; CAM.ph = fly.fph + (fly.tph - fly.fph) * e;
      if (u >= 1) fly = null;
    } else if (!CAM.drag) { CAM.th += CAM.vth; CAM.ph = clamp(CAM.ph + CAM.vph, .12, 1.52); CAM.vth *= .9; CAM.vph *= .9; }
    const s = Math.sin(CAM.ph);
    camera.position.set(CAM.t.x + CAM.r * s * Math.sin(CAM.th), CAM.t.y + CAM.r * Math.cos(CAM.ph), CAM.t.z + CAM.r * s * Math.cos(CAM.th));
    camera.lookAt(CAM.t);
  }
  // oxirgi son: telefonda kamera necha marta uzoqroq turadi (sahnaning ikki cheti ham sig'adi)
  const FR = [[V3(0, 5, 0), 62, .15, 1.15, 1.8], [V3(2, 4, 0), 36, .35, 1.12, 1.3], [V3(0, 10, 0), 44, .25, 1.25, 1.7], [V3(0, 10, 0), 44, .25, 1.22, 1.8],
    [V3(0, 12, 0), 70, .2, 1.22, 1.7], [V3(10, 55, 0), 250, .55, 1.28, 1.3], [V3(0, 16, 0), 58, .15, 1.38, 1.7], [V3(-4, 7, 0), 100, .45, 1.12, 1.8]];
  function frame(i) {
    const [t, r, th, ph, uz] = FR[i], k = innerWidth < 760 ? uz : 1;
    let tth = th; while (tth - CAM.th > Math.PI) tth -= 2 * Math.PI; while (CAM.th - tth > Math.PI) tth += 2 * Math.PI;
    fly = { t0: performance.now() / 1000, ft: CAM.t.clone(), tt: t, fr: CAM.r, tr: r * k, fth: CAM.th, tth, fph: CAM.ph, tph: ph };
  }

  // ---------------- yorliqlar va HUD ----------------
  const lbs = {};
  function label(id, txt, col, pos) {
    let e = lbs[id]; if (!e) { e = lbs[id] = document.createElement('div'); e.className = 'lb'; $('#labels').appendChild(e); }
    const v = pos.clone().project(camera);
    if (v.z > 1) { e.style.display = 'none'; return; }
    e.style.display = 'block'; e.style.color = col; const t = AL(txt); if (e.textContent !== t) e.textContent = t;
    const W = stage.clientWidth, q = e.offsetWidth / 2 + 3, h = e.offsetHeight + 3; let x = (v.x + 1) / 2 * W, y = (1 - v.y) / 2 * stage.clientHeight - 6;
    for (const k in lbs) { const o = lbs[k], d = o.j ? q + o.j[1] - 3 - Math.abs(x - o.j[0]) : 0; if (o === e) break; if (d > 0 && d < 45 && o.style.display !== 'none' && Math.abs(y - o.j[2]) < h) x += x < o.j[0] ? -d : d; } // tor ekranda qo'shni yorliq ustiga tushsa, yoniga suriladi
    if (x > -q && x < MENU.w + q) x = clamp(x, q, MENU.w - q); // yorliq chetda kesilmasin, yon panel va sahna tugmalari ostida qolmasin
    if (y > 0 && y < MENU.b + h && x + q > MENU.l && x - q < MENU.r) y = MENU.b + h;
    e.j = [x, q, y]; e.style.left = x + 'px'; e.style.top = y + 'px';
  }
  function hideLabels(pre) { for (const k in lbs) if (!k.startsWith(pre)) lbs[k].style.display = 'none'; }
  function hud(h) { const e = $('#hud'); if (e._h !== h) { e._h = h; e.innerHTML = AL(h); } }

  // ---------------- elektron tarozi (raqamli ekran — kanvas teksturasi) ----------------
  function makeScale(w = 12) {
    const g = new THREE.Group();
    const body = cast(new THREE.Mesh(new THREE.BoxGeometry(w, 2.2, w * .9), std(0x2b3445, { roughness: .45, metalness: .3 }))); body.position.y = 1.1; g.add(body);
    const pan = cast(new THREE.Mesh(new THREE.CylinderGeometry(w * .38, w * .38, .3, 48), std(0xd7dde6, { metalness: .8, roughness: .25 }))); pan.position.set(0, 2.45, -.6); g.add(pan);
    const cv = document.createElement('canvas'); cv.width = 320; cv.height = 96; const tex = new THREE.CanvasTexture(cv); tex.anisotropy = MAXA();
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(w * .62, w * .62 * .3), new THREE.MeshBasicMaterial({ map: tex })); scr.position.set(0, 1.15, w * .45 + .01); g.add(scr);
    let last = null;
    const set = (txt) => {
      if (txt === last) return; last = txt; const x = cv.getContext('2d');
      x.fillStyle = '#06140c'; x.fillRect(0, 0, 320, 96); x.fillStyle = '#4ade80'; x.font = '700 58px "JetBrains Mono", monospace'; x.textAlign = 'right'; x.textBaseline = 'middle';
      x.fillText(txt, 300, 52); tex.needsUpdate = true;
    };
    set(gtxt(0));
    return { g, set, top: 2.6, scr };
  }
  const gtxt = m => AL(f(m, 1) + ' g');

  // ---------------- chizg‘ich ----------------
  function makeRuler(len, o = {}) {
    const off = o.off == null ? .6 : o.off, w = o.w || 3, th = o.th || .7, tot = len + off + .6, ppc = Math.min(110, Math.floor(4000 / tot));
    const cv = document.createElement('canvas'); cv.width = Math.round(tot * ppc); cv.height = Math.round(w * ppc);
    const x = cv.getContext('2d'), tex = new THREE.CanvasTexture(cv); tex.anisotropy = MAXA();
    const chiz = () => {
    const gr = x.createLinearGradient(0, 0, 0, cv.height); gr.addColorStop(0, '#f3e6c4'); gr.addColorStop(1, '#e2cf9d');
    x.fillStyle = gr; x.fillRect(0, 0, cv.width, cv.height);
    const H = cv.height; x.fillStyle = '#1c1c22'; x.strokeStyle = '#1c1c22'; x.textAlign = 'center'; x.textBaseline = 'bottom';
    for (let i = 0; i <= len * 10 + 1e-6; i++) {
      const X = (off + i / 10) * ppc, L = i % 10 === 0 ? .9 : i % 5 === 0 ? .62 : .36;
      x.lineWidth = i % 10 === 0 ? Math.max(2, ppc * .028) : Math.max(1.2, ppc * .016);
      x.beginPath(); x.moveTo(X, H); x.lineTo(X, H - L * ppc); x.stroke();
      if (i % 10 === 0) { x.font = `600 ${Math.round(ppc * .42)}px Inter, Arial`; x.fillText(String(i / 10), X, H - .98 * ppc); }
    }
    x.font = `600 ${Math.round(ppc * .32)}px Inter, Arial`; x.textAlign = 'left'; x.fillText(AL('cm'), (off + .15) * ppc, H - 1.55 * ppc); tex.needsUpdate = true;
    }; chiz(); QAYTA.push(chiz);
    const side = std(0xc9ae6e, { roughness: .7 }), top = new THREE.MeshStandardMaterial({ map: tex, roughness: .55 });
    const m = cast(new THREE.Mesh(new THREE.BoxGeometry(tot, th, w), [side, side, top, side, side, side]));
    m.position.set(tot / 2 - off, -th / 2, -w / 2);
    const g = new THREE.Group(); g.add(m); return g;
  }

  // ---------------- menzurka (1.1-modeldagidek: shkala, menisk) ----------------
  const CYL = { 100: { r: 1.6, div: 1, lab: 10 }, 250: { r: 2.4, div: 2, lab: 50 } };
  const BASE = .8;
  function makeCyl(cap, liqCol = 0x3fa9ff) {
    const C = CYL[cap], r = C.r, A = Math.PI * r * r, Hg = cap / A, H = Hg + 2.4, g = new THREE.Group();
    const glass = new THREE.Mesh(new THREE.CylinderGeometry(r + .08, r + .08, H, 64, 1, true), glassM()); glass.position.y = BASE - .3 + H / 2; glass.renderOrder = 3; g.add(glass);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(r + .08, .05, 8, 48), new THREE.MeshStandardMaterial({ color: 0xe6f2ff, transparent: true, opacity: .5 })); rim.rotation.x = Math.PI / 2; rim.position.y = BASE - .3 + H; g.add(rim);
    const bot = new THREE.Mesh(new THREE.CylinderGeometry(r + .08, r + .08, .3, 48), new THREE.MeshStandardMaterial({ color: 0xcfe8ff, transparent: true, opacity: .35, depthWrite: false })); bot.position.y = BASE - .15; g.add(bot);
    const foot = cast(new THREE.Mesh(new THREE.CylinderGeometry(r * 1.9 + .6, r * 1.9 + .8, .5, 6), std(0x2f6fd6, { roughness: .5 }))); foot.position.y = .25; g.add(foot);
    const ppc = Math.min(120, Math.floor(3800 / Hg)), arc = 1.25, wcm = arc * (r + .09);
    const cv = document.createElement('canvas'); cv.width = Math.round(wcm * ppc); cv.height = Math.round(Hg * ppc); const x = cv.getContext('2d'), tex = new THREE.CanvasTexture(cv); tex.anisotropy = MAXA();
    const chiz = () => {
    x.clearRect(0, 0, cv.width, cv.height); x.strokeStyle = '#f4f8ff'; x.fillStyle = '#f4f8ff'; x.textBaseline = 'middle'; x.textAlign = 'right';
    const nd = Math.round(cap / C.div), cx = cv.width * .62;
    for (let i = 0; i <= nd; i++) {
      const v = i * C.div, Y = cv.height - v / cap * cv.height, big = Math.abs(v / C.lab - Math.round(v / C.lab)) < 1e-6, mid = !big && Math.abs(v / (C.lab / 2) - Math.round(v / (C.lab / 2))) < 1e-6;
      const L = (big ? .55 : mid ? .4 : .26) * ppc; x.lineWidth = big ? Math.max(2, ppc * .03) : Math.max(1.3, ppc * .018);
      x.beginPath(); x.moveTo(cx - L / 2, Y); x.lineTo(cx + L / 2, Y); x.stroke();
      if (big && v > 0) { x.font = `600 ${Math.round(ppc * .36)}px Inter, Arial`; x.fillText(String(v), cx - L / 2 - .1 * ppc, Y); }
    }
    x.font = `700 ${Math.round(ppc * .3)}px Inter, Arial`; x.textAlign = 'center'; x.fillText(AL('ml'), cx, ppc * .3 + 2); tex.needsUpdate = true;
    }; chiz(); QAYTA.push(chiz);
    const sc = new THREE.Mesh(new THREE.CylinderGeometry(r + .09, r + .09, Hg, 48, 1, true, -arc / 2, arc), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }));
    sc.position.y = BASE + Hg / 2; sc.renderOrder = 4; g.add(sc);
    const wm = liqM(liqCol); const col = new THREE.Mesh(new THREE.CylinderGeometry(r - .01, r - .01, 1, 48), wm); col.renderOrder = 2; g.add(col);
    const prof = []; for (let i = 0; i <= 24; i++) { const u = i / 24; prof.push(new THREE.Vector2(u * (r - .01), .16 * Math.pow(u, 5))); }
    const mm = liqM(liqCol, .7); mm.side = THREE.DoubleSide;
    const men = new THREE.Mesh(new THREE.LatheGeometry(prof, 64), mm); men.renderOrder = 2; g.add(men);
    const set = V => { const h = Math.max(.001, V / A); col.scale.y = h; col.position.y = BASE + h / 2; men.position.y = BASE + h; col.visible = men.visible = V > .05; };
    const color = c => { wm.color.setHex(c); mm.color.setHex(c); };
    return { g, set, color, A, r, Hg, H, cap, div: C.div, yOf: V => BASE + V / A };
  }

  // ---------------- 1-sahna: bir xil hajm, har xil massa ----------------
  const J1 = { M: [1, 6, 9] }; // yog‘och, alyuminiy, qo‘rg‘oshin
  function build1() {
    const g = G[0]; J1.sc = []; J1.cb = [];
    J1.M.forEach((mi, k) => {
      const s = makeScale(13); s.g.position.set((k - 1) * 18, 0, 0); g.add(s.g); J1.sc.push(s);
      const c = cast(new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), std(MAT[mi][2], { metalness: mi > 5 ? .7 : 0, roughness: mi > 5 ? .35 : .8 }))); g.add(c); J1.cb.push(c);
    });
  }
  function upd1() {
    const a = S1.a;
    J1.cb.forEach((c, k) => { c.scale.setScalar(a); c.position.set((k - 1) * 18, J1.sc[k].top + a / 2, -.6); J1.sc[k].set(gtxt(MAT[J1.M[k]][1] * a * a * a)); });
  }
  const m1 = k => Math.round(MAT[J1.M[k]][1] * S1.a ** 3 * 10) / 10;

  // ---------------- 2-sahna: kub — tarozi va chizg‘ich ----------------
  const J2 = {};
  function build2() {
    const g = G[1]; J2.s = makeScale(12); g.add(J2.s.g);
    J2.mat = std(0xcfd6de, { metalness: .7, roughness: .35 });
    J2.c = cast(new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), J2.mat)); g.add(J2.c);
    J2.r = makeRuler(8, { w: 1.4, th: .5 }); J2.r.rotation.y = 0; g.add(J2.r);
  }
  function upd2() {
    const a = S2.a, M = MAT[S2.mat]; J2.mat.color.setHex(M[2]); J2.mat.metalness = S2.mat > 5 ? .35 : 0; J2.mat.roughness = S2.mat > 5 ? .45 : .8;
    J2.c.scale.setScalar(a); J2.c.position.set(0, J2.s.top + a / 2, -.6);
    J2.r.position.set(-a / 2, J2.s.top + .5, -.6 + a / 2 + 1.45);
    J2.s.set(gtxt(m2()));
  }
  const m2 = () => Math.round(MAT[S2.mat][1] * S2.a ** 3 * 10) / 10;

  // ---------------- 3-sahna: tosh — tarozi va siqib chiqarish ----------------
  const J3 = {};
  function noise(x, y, z) { return .5 * Math.sin(3.1 * x + 1.7 * y) * Math.cos(2.3 * z - .4 * x) + .3 * Math.sin(5.3 * y + 4.1 * z + 1.2) + .2 * Math.cos(6.7 * x - 3.3 * z); }
  function rockGeo(sa, sc, amp = .1, det = 5) {
    const geo = new THREE.IcosahedronGeometry(1, det), p = geo.attributes.position, v = V3(0, 0, 0);
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).normalize(); const R = 1 + amp * noise(v.x, v.y, v.z); p.setXYZ(i, v.x * R * sa, v.y * R * sc, v.z * R * sa); }
    geo.computeVertexNormals();
    let vol = 0; const a = V3(0, 0, 0), b = V3(0, 0, 0), c = V3(0, 0, 0), idx = geo.index;
    const tri = (i, j, k) => { a.fromBufferAttribute(p, i); b.fromBufferAttribute(p, j); c.fromBufferAttribute(p, k); vol += a.dot(b.clone().cross(c)) / 6; };
    if (idx) for (let i = 0; i < idx.count; i += 3) tri(idx.getX(i), idx.getX(i + 1), idx.getX(i + 2)); else for (let i = 0; i < p.count; i += 3) tri(i, i + 1, i + 2);
    let y0 = 1e9, y1 = -1e9; for (let i = 0; i < p.count; i++) { y0 = Math.min(y0, p.getY(i)); y1 = Math.max(y1, p.getY(i)); }
    return { geo, vol: Math.abs(vol), y0, y1 };
  }
  // botgan hajm ulushi (ellipsoid uchun aniq): x — botgan balandlik ulushi
  const capFrac = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
  function build3() {
    const g = G[2]; J3.s = makeScale(12); J3.s.g.position.set(-12, 0, 0); g.add(J3.s.g);
    J3.c = makeCyl(100); g.add(J3.c.g);
    J3.R = rockGeo(1.1, 1.5);
    J3.stone = cast(new THREE.Mesh(J3.R.geo, new THREE.MeshStandardMaterial({ color: 0x8a8378, roughness: .95, flatShading: true }))); g.add(J3.stone);
    J3.str = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 1, 6), std(0xeeeeee)); g.add(J3.str);
  }
  function upd3() {
    const sc = Math.cbrt(S3.Vs / J3.R.vol), h = (J3.R.y1 - J3.R.y0) * sc, lo = J3.R.y0 * sc, c = J3.c;
    J3.stone.scale.setScalar(sc);
    const m = Math.round(S3.rho * S3.Vs * 10) / 10;
    if (S3.step === 0) { // tarozida
      J3.stone.position.set(-12, J3.s.top - lo, -.6); J3.s.set(gtxt(m)); c.set(S3.V1); J3.read = S3.V1; J3.str.visible = false; return;
    }
    J3.s.set(gtxt(0)); J3.str.visible = true;
    const top = BASE + c.Hg + 3.5, bot = BASE + .05, yb = top + (bot - top) * ease(S3.d);
    let lev = c.yOf(S3.V1);
    for (let i = 0; i < 30; i++) lev = c.yOf(S3.V1 + S3.Vs * capFrac((lev - yb) / h));
    J3.read = S3.V1 + S3.Vs * capFrac((lev - yb) / h); c.set(J3.read);
    J3.stone.position.set(0, yb - lo, 0);
    const sy = yb + h, len = 44 - sy; J3.str.scale.y = len; J3.str.position.set(0, sy + len / 2, 0);
  }
  const m3 = () => Math.round(S3.rho * S3.Vs * 10) / 10;

  // ---------------- 4-sahna: suyuqlik zichligi ----------------
  const J4 = { mc: 86.4 }; // bo‘sh menzurka massasi, g
  function build4() {
    const g = G[3]; J4.s = makeScale(14); g.add(J4.s.g);
    J4.c = makeCyl(100); J4.c.g.position.set(0, J4.s.top, -.6); g.add(J4.c.g);
    // quyiladigan kolba (stakan) va oqim
    J4.jar = new THREE.Group(); g.add(J4.jar);
    const jg = new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2, 6, 40, 1, true), glassM()); jg.renderOrder = 3; J4.jar.add(jg);
    J4.jl = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 1.95, 1, 40), liqM(0x3fa9ff)); J4.jar.add(J4.jl);
    J4.flow = new THREE.Mesh(new THREE.CylinderGeometry(.12, .16, 1, 12), liqM(0x3fa9ff, .8)); g.add(J4.flow);
  }
  const L4 = () => LIQ[S4.liq];
  function upd4() {
    const V = S4.V * ease(S4.u), c = J4.c, L = L4();
    c.color(L[2]); J4.jl.material.color.setHex(L[2]); J4.flow.material.color.setHex(L[2]);
    c.set(V); J4.read = V;
    const pour = S4.run && S4.u < 1, tilt = pour ? 1.15 : 0;
    J4.jar.position.set(pour ? 4.2 : 9, J4.s.top + c.Hg + (pour ? 4.5 : 3.5), -.6); J4.jar.rotation.z = tilt;
    const rest = Math.max(.05, (1 - ease(S4.u)) * 5); J4.jl.scale.y = rest; J4.jl.position.y = -3 + rest / 2;
    J4.flow.visible = pour; if (pour) { const y0 = J4.s.top + c.Hg + 3.2, y1 = J4.s.top + c.yOf(V); J4.flow.scale.y = Math.max(.1, y0 - y1); J4.flow.position.set(1.2, (y0 + y1) / 2, -.6); }
    J4.s.set(gtxt(m4disp()));
  }
  const m4liq = () => Math.round(L4()[1] * S4.V * ease(S4.u) * 10) / 10;
  const m4disp = () => (S4.tare ? 0 : J4.mc) + m4liq();

  // ---------------- 5-sahna: suzadimi yoki cho‘kadimi (akvarium) ----------------
  const J5 = { W: 40, D: 22, H: 26, h: 20, a: 6 };
  function build5() {
    const g = G[4], { W, D, H, h } = J5;
    const gl = new THREE.Mesh(new THREE.BoxGeometry(W, H, D), glassM()); gl.position.y = H / 2; gl.renderOrder = 3; g.add(gl);
    { const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(W, H, D)), new THREE.LineBasicMaterial({ color: 0x9cc3e6 })); e.position.set(0, H / 2, 0); g.add(e); }
    const sand = cast(new THREE.Mesh(new THREE.BoxGeometry(W - .4, 1.2, D - .4), std(0xd6b98a, { roughness: 1 }))); sand.position.y = .6; g.add(sand);
    for (let i = 0; i < 14; i++) { const p = cast(new THREE.Mesh(new THREE.SphereGeometry(rnd(.4, 1), 10, 8), std([0x7c7f86, 0x9a8f80, 0x5f6b73][i % 3], { roughness: .9 }))); p.scale.y = .6; p.position.set(rnd(-W / 2 + 2, W / 2 - 2), 1.3, rnd(-D / 2 + 2, D / 2 - 2)); g.add(p); }
    // suv o‘tlari
    const leaf = (hgt, bend, wd) => { const gg = new THREE.PlaneGeometry(wd, hgt, 1, 12), q = gg.attributes.position; for (let k = 0; k < q.count; k++) { const t = q.getY(k) / hgt + .5; q.setX(k, q.getX(k) * (1 - t * .85) + bend * t * t); q.setZ(k, .4 * Math.sin(t * 3 + bend)); q.setY(k, t * hgt); } gg.computeVertexNormals(); return gg; };
    const weedM = [0x15803d, 0x16a34a, 0x3f6212].map(c => std(c, { roughness: .7, side: THREE.DoubleSide }));
    for (let i = 0; i < 5; i++) { const w = new THREE.Group(); for (let k = 0; k < 5; k++) { const l = new THREE.Mesh(leaf(rnd(6, 12), rnd(-1.6, 1.6), rnd(.6, 1)), weedM[(i + k) % 3]); l.rotation.y = k * 1.25; w.add(l); } w.position.set(-W / 2 + 3 + i * 1.4, 1.2, -D / 2 + 3); w.userData.ph = i; g.add(w); (J5.weed = J5.weed || []).push(w); }
    J5.liq = new THREE.Mesh(new THREE.BoxGeometry(W - .3, h - 1.2, D - .3), liqM(0x3fa9ff, .35)); J5.liq.position.y = 1.2 + (h - 1.2) / 2; J5.liq.renderOrder = 2; g.add(J5.liq);
    J5.surf = new THREE.Mesh(new THREE.PlaneGeometry(W - .3, D - .3), liqM(0x7cc8ff, .4)); J5.surf.rotation.x = -Math.PI / 2; J5.surf.position.y = h; g.add(J5.surf);
    J5.mat = std(0xdff3ff); J5.b = cast(new THREE.Mesh(new THREE.BoxGeometry(J5.a, J5.a, J5.a), J5.mat)); g.add(J5.b);
  }
  const EQ5 = () => Math.abs(rho5() - rl5()) < 1e-6, rho5 = () => MAT[S5.mat][1] || S5.r / 1000, rl5 = () => LIQ[S5.liq][1];
  function set5() {
    const M = MAT[S5.mat], L = LIQ[S5.liq];
    J5.mat.color.setHex(M[2]); J5.mat.metalness = S5.mat > 5 ? .75 : 0; J5.mat.roughness = S5.mat > 5 ? .3 : (S5.mat === 2 ? .05 : .8);
    J5.mat.transparent = S5.mat === 2; J5.mat.opacity = S5.mat === 2 ? .8 : 1;
    J5.liq.material.color.setHex(L[2]); J5.surf.material.color.setHex(L[2]); J5.liq.material.opacity = S5.liq === 6 ? .85 : .35; J5.liq.material.metalness = S5.liq === 6 ? .9 : 0;
    S5.y = J5.h + 2.5; S5.v = 0; S5.drop = false; S5.done = false; upd5();
  }
  // kub pastki qirrasi y; botgan balandlik
  const sub5 = y => clamp(J5.h - y, 0, J5.a);
  function acc5(y, v) {
    const a = J5.a, A = a * a, m = rho5() * a ** 3, Vs = A * sub5(y), rl = rl5();
    const Fb = rl * Vs * GRAV, Fg = m * GRAV, drag = (Vs > 0 ? 6 * m * v + 1.5 * rl * A * v * Math.abs(v) : .02 * m * v);
    return (Fb - Fg - drag) / (m + .5 * rl * Vs);
  }
  function rk4(y, v, dt, A) {
    const k1v = A(y, v), k1y = v;
    const k2v = A(y + k1y * dt / 2, v + k1v * dt / 2), k2y = v + k1v * dt / 2;
    const k3v = A(y + k2y * dt / 2, v + k2v * dt / 2), k3y = v + k2v * dt / 2;
    const k4v = A(y + k3y * dt, v + k3v * dt), k4y = v + k3v * dt;
    return [y + dt * (k1y + 2 * k2y + 2 * k3y + k4y) / 6, v + dt * (k1v + 2 * k2v + 2 * k3v + k4v) / 6];
  }
  function step5(dt) {
    const n = 24, h = dt / n, floor = 1.2;
    for (let i = 0; i < n; i++) { [S5.y, S5.v] = rk4(S5.y, S5.v, h, acc5); if (S5.y < floor) { S5.y = floor; S5.v = 0; } }
    if (EQ5() && sub5(S5.y) >= J5.a - 1e-6) { S5.v *= Math.exp(-3 * dt); }
    if (Math.abs(S5.v) < .05 && (S5.y <= floor + 1e-6 || Math.abs(acc5(S5.y, 0)) < 5)) { if (!S5.done) { S5.done = true; renderPanel(); } }
  }
  function upd5() { J5.b.position.set(0, S5.y + J5.a / 2, 0); }
  const fr5 = () => sub5(S5.y) / J5.a; // haqiqiy botgan ulush

  // ---------------- hayotiy kema (protsedural, 1 birlik = 1 m): L ≈ 30 m, eni 7 m, suvga botishi ≈ 1,2 m ----------------
  function canvasTex(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.anisotropy = 4; t.chiz = () => { f(c.getContext('2d'), w, h); t.needsUpdate = true; }; t.chiz(); return t; }
  function makeShip() {
    const ship = new THREE.Group(), L = 30, B = 3.5, NX = 48, NS = 14;
    const yb = x => -1.2 + Math.max(0, (x - 9) / 6) ** 2 * 1.6; // tub (burunda ko‘tariladi)
    const yd = x => 2.4 + ((x + 15) / 30) ** 3 * 1.1;              // palubaning ko‘tarilishi (sheer)
    const hb = x => x < 6 ? B * (1 - Math.max(0, (-x - 12) / 3) ** 2 * .12) : B * Math.pow(Math.max(0, 1 - ((x - 6) / 9.02) ** 1.7), .75); // yarim en
    const pos = [], col = [], idx = [], cBot = [.55, .1, .09], cTop = [.1, .19, .34], cSheer = [.93, .94, .95], cBoot = [.94, .95, .96];
    for (let i = 0; i <= NX; i++) {
      const x = -L / 2 + L * i / NX, b = hb(x), y0 = yb(x), y1 = yd(x);
      for (let j = 0; j <= NS * 2; j++) { // chap paluba qirrasi → kil → o‘ng paluba qirrasi
        const s = j / NS - 1, t = 1 - Math.abs(s), y = y0 + (y1 - y0) * (1 - t), w = b * Math.pow(1 - Math.pow(t, 3), 1 / 3);
        pos.push(x, y, Math.sign(s || 1) * w);
        col.push(...(y < .05 ? cBot : y < .35 ? cBoot : y > y1 - .28 ? cSheer : cTop));
      }
    }
    const R = NS * 2 + 1;
    for (let i = 0; i < NX; i++) for (let j = 0; j < R - 1; j++) { const a = i * R + j, b = a + R; idx.push(a, b, a + 1, b, b + 1, a + 1); }
    const hg = new THREE.BufferGeometry(); hg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); hg.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); hg.setIndex(idx); hg.computeVertexNormals();
    ship.add(cast(new THREE.Mesh(hg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .45, metalness: .25, side: THREE.DoubleSide }))));
    // transom (orqa devor) va paluba
    const tr = new THREE.Shape(); for (let j = 0; j <= NS * 2; j++) { const k = j * 3; j ? tr.lineTo(pos[k + 2], pos[k + 1]) : tr.moveTo(pos[k + 2], pos[k + 1]); }
    const trm = new THREE.Mesh(new THREE.ShapeGeometry(tr), std(0x0f1b33, { roughness: .5 })); trm.rotation.y = -Math.PI / 2; trm.position.x = -L / 2; ship.add(trm);
    const dp = [], di = [];
    for (let i = 0; i <= NX; i++) { const x = -L / 2 + L * i / NX, b = hb(x) - .05, y = yd(x) - .02; dp.push(x, y, -b, x, y, b); if (i < NX) { const a = i * 2; di.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
    const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.Float32BufferAttribute(dp, 3)); dg.setIndex(di);
    const dgUv = []; for (let i = 0; i <= NX; i++) dgUv.push(i / NX * 8, 0, i / NX * 8, 1); dg.setAttribute('uv', new THREE.Float32BufferAttribute(dgUv, 2)); dg.computeVertexNormals();
    const plank = canvasTex(256, 64, (x, w, h) => { x.fillStyle = '#9a7650'; x.fillRect(0, 0, w, h); for (let k = 0; k < 8; k++) { x.fillStyle = `hsl(30,${30 + (k * 37) % 15}%,${36 + (k * 53) % 9}%)`; x.fillRect(0, k * 8 + 1, w, 7); } x.fillStyle = 'rgba(30,20,10,.5)'; for (let k = 0; k < 8; k++) for (let m = 0; m < 3; m++) x.fillRect(((k * 97 + m * 89) % w), k * 8, 2, 8); });
    plank.wrapS = THREE.RepeatWrapping;
    ship.add(cast(new THREE.Mesh(dg, new THREE.MeshStandardMaterial({ map: plank, roughness: .8, side: THREE.DoubleSide }))));
    // panjara (relinglar): ustunchalar + 2 qator truba — bitta LineSegments
    const rl = [];
    const edge = (sgn, h) => { const pts = []; for (let i = 1; i <= NX; i++) { const x = -L / 2 + L * i / NX; if (x > 14.2) break; pts.push([x, yd(x) + h, sgn * (hb(x) - .08)]); } return pts; };
    [-1, 1].forEach(sgn => { [.55, 1.05].forEach(h => { const p = edge(sgn, h); for (let k = 0; k < p.length - 1; k++) rl.push(...p[k], ...p[k + 1]); }); edge(sgn, 0).forEach((p, k) => { if (k % 2 === 0) rl.push(...p, p[0], p[1] + 1.05, p[2]); }); });
    { const x = -L / 2 + .25, z = hb(x) - .1; [.55, 1.05].forEach(h => rl.push(x, yd(x) + h, -z, x, yd(x) + h, z)); }
    const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.Float32BufferAttribute(rl, 3));
    ship.add(new THREE.LineSegments(rg, new THREE.LineBasicMaterial({ color: 0xe2e8f0 })));
    // ustqurma: 3 qavat, oynalar qatorlari bilan
    const winTex = (n, dark) => canvasTex(512, 64, (x, w, h) => { x.fillStyle = '#f3f5f8'; x.fillRect(0, 0, w, h); const g = x.createLinearGradient(0, 18, 0, 46); g.addColorStop(0, dark ? '#0b1a2e' : '#1e3a5f'); g.addColorStop(1, '#5b84b1'); x.fillStyle = g; if (dark) x.fillRect(6, 14, w - 12, 36); else for (let k = 0; k < n; k++) { const ww = w / n; x.beginPath(); x.roundRect ? x.roundRect(k * ww + ww * .18, 18, ww * .64, 28, 6) : x.rect(k * ww + ww * .18, 18, ww * .64, 28); x.fill(); } x.fillStyle = '#c9ced6'; x.fillRect(0, h - 4, w, 4); });
    const white = std(0xf3f5f8, { roughness: .5 });
    const level = (x0, x1, y, hgt, wd, n, dark) => {
      const t = winTex(n, dark), tS = winTex(Math.max(2, Math.round(n * wd / (x1 - x0))), dark), side = std(0xffffff, { map: t, roughness: .45 }), endM = std(0xffffff, { map: tS, roughness: .45 });
      const m = cast(new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, hgt, wd), [endM, endM, white, white, side, side])); m.position.set((x0 + x1) / 2, y + hgt / 2, 0); ship.add(m);
      const roof = cast(new THREE.Mesh(new THREE.BoxGeometry(x1 - x0 + .3, .12, wd + .3), std(0xd5dae1))); roof.position.set((x0 + x1) / 2, y + hgt + .06, 0); ship.add(roof);
      return y + hgt + .12;
    };
    let y = yd(-7); y = level(-12, -2.5, y, 2.1, 5.6, 9); y = level(-10.5, -3.5, y, 1.9, 4.6, 7); y = level(-7.2, -3.4, y, 1.7, 6.6, 1, true); // ko‘prik (keng, qanotli)
    // mo‘ri: qiya, elliptik, rangli belbog‘ va qora uch
    const fun = new THREE.Group(); fun.position.set(-8.8, y - 1.6, 0); fun.rotation.z = .16; ship.add(fun);
    const fb = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.35, 3.2, 24), std(0xf3f5f8, { roughness: .4 }))); fb.scale.z = .7; fb.position.y = 1.6; fun.add(fb);
    const band = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.17, 1.21, .6, 24), std(0xc81e1e, { roughness: .4 }))); band.scale.z = .7; band.position.y = 2.3; fun.add(band);
    const ftop = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.12, 1.15, .55, 24), std(0x111318, { roughness: .7 }))); ftop.scale.z = .7; ftop.position.y = 3.45; fun.add(ftop);
    // machta, radar, antenna
    const mast = cast(new THREE.Mesh(new THREE.CylinderGeometry(.07, .1, 4.2, 8), white)); mast.position.set(-5.2, y + 2.1, 0); ship.add(mast);
    const yard = cast(new THREE.Mesh(new THREE.BoxGeometry(.12, .1, 2.6), white)); yard.position.set(-5.2, y + 3.2, 0); ship.add(yard);
    const radar = cast(new THREE.Mesh(new THREE.BoxGeometry(.18, .12, 1.8), std(0x334155))); radar.position.set(-5.2, y + 2.4, 0); ship.add(radar); ship.userData.radar = radar;
    const fm = cast(new THREE.Mesh(new THREE.CylinderGeometry(.06, .09, 4.5, 8), std(0xf59e0b))); fm.position.set(11.5, yd(11.5) + 2.25, 0); ship.add(fm);
    // qutqaruv qayiqlari (to‘q sariq) va shlyupbalkalar
    [-1, 1].forEach(sgn => [-9.5, -6].forEach(x => { const lb = cast(new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), std(0xf97316, { roughness: .5 }))); lb.scale.set(1.5, .42, .5); lb.position.set(x, yd(-7) + 2.6, sgn * 3.35); ship.add(lb);
      [-.9, .9].forEach(dx => { const dv = cast(new THREE.Mesh(new THREE.BoxGeometry(.1, 1.3, .1), std(0x9ca3af))); dv.position.set(x + dx, yd(-7) + 2.6, sgn * 3.0); ship.add(dv); }); }));
    // old palubada konteynerlar va lyuk
    const cc = [0x1d4ed8, 0xb45309, 0x15803d, 0x7c2d12, 0x0e7490];
    const ctex = canvasTex(64, 64, (x, w, h) => { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(0,0,0,.22)'; for (let k = 0; k < w; k += 5) x.fillRect(k, 0, 2, h); });
    for (let k = 0; k < 6; k++) { const c = cast(new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.3, 1.25), std(cc[k % 5], { map: ctex, roughness: .6 }))); c.position.set(1 + (k >> 1) * 2.6, yd(1 + (k >> 1) * 2.6) + .65, (k & 1 ? 1 : -1) * .7); ship.add(c); }
    // langar zanjiri teshigi va nom
    const nm = canvasTex(256, 64, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = '#f8fafc'; x.font = '700 34px Inter, Arial'; x.textAlign = 'center'; x.fillText(AL('FIZIKA-8'), w / 2, 44); }); QAYTA.push(nm.chiz);
    [-1, 1].forEach(sgn => { const p = new THREE.Mesh(new THREE.PlaneGeometry(3, .75), new THREE.MeshBasicMaterial({ map: nm, transparent: true, depthWrite: false })); const an = Math.atan2(hb(9.6) - hb(11), 1.4); p.position.set(10.3, yd(10.3) - .75, sgn * (hb(10.3) + .04)); p.rotation.y = sgn > 0 ? an : Math.PI - an; ship.add(p);
      const hw = new THREE.Mesh(new THREE.CircleGeometry(.22, 16), std(0x05070c)); hw.position.set(12.6, yd(12.6) - .35, sgn * (hb(12.6) + .02)); const a2 = Math.atan2(hb(12) - hb(13.2), 1.2); hw.rotation.y = sgn > 0 ? a2 : Math.PI - a2; ship.add(hw); });
    // suv sirtida ko‘pik izi (burun va orqa)
    const foam = canvasTex(128, 128, (x, w, h) => { const g = x.createRadialGradient(64, 64, 10, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.75, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
    const fo = new THREE.Mesh(new THREE.PlaneGeometry(36, 10.5), new THREE.MeshBasicMaterial({ map: foam, transparent: true, depthWrite: false })); fo.rotation.x = -Math.PI / 2; fo.position.y = .1; fo.renderOrder = 4; ship.add(fo);
    return ship;
  }

  // ---------------- 6-sahna: aysberg ----------------
  const J6 = { k: 6 }; // 1 birlik = 1 m bu sahnada (masshtab)
  function build6() {
    const g = G[5];
    J6.sea = new THREE.Mesh(new THREE.BoxGeometry(320, 70, 200), liqM(0x0e7490, .45)); J6.sea.position.y = 35; J6.sea.renderOrder = 2; g.add(J6.sea);
    J6.surf = new THREE.Mesh(new THREE.PlaneGeometry(320, 200, 64, 40), new THREE.MeshStandardMaterial({ color: 0x1e88c7, transparent: true, opacity: .45, roughness: .15, metalness: .2, depthWrite: false, side: THREE.DoubleSide }));
    J6.surf.rotation.x = -Math.PI / 2; J6.surf.position.y = 70; J6.surf.renderOrder = 3; g.add(J6.surf);
    J6.R = rockGeo(20, 34, .16, 4);
    // balandlik bo‘yicha hajm ulushi (Monte-Karlo)
    const NB = 60, hist = new Float64Array(NB); let ins = 0; const { y0, y1 } = J6.R;
    for (let k = 0; k < 50000; k++) {
      const x = (Math.random() * 2 - 1) * 20 * 1.2, y = y0 + Math.random() * (y1 - y0), z = (Math.random() * 2 - 1) * 20 * 1.2;
      const q = V3(x / 20, y / 34, z / 20), L = q.length(); if (L < 1e-9) continue; const n = q.clone().normalize();
      if (L >= 1 + .16 * noise(n.x, n.y, n.z)) continue; ins++; hist[Math.min(NB - 1, Math.floor((y - y0) / (y1 - y0) * NB))]++;
    }
    J6.cum = [0]; let acc = 0; for (let i = 0; i < NB; i++) { acc += hist[i] / ins; J6.cum.push(acc); }
    J6.ice = cast(new THREE.Mesh(J6.R.geo, new THREE.MeshStandardMaterial({ color: 0xeaf6ff, roughness: .35, metalness: .05, flatShading: true, transparent: true, opacity: .93 }))); g.add(J6.ice);
    // masshtab uchun kichik kema (≈ 30 m)
    const ship = makeShip();
    ship.position.set(70, 70, 30); g.add(ship); J6.ship = ship;
  }
  function frac6(d) { if (d <= 0) return 0; if (d >= 1) return 1; const NB = J6.cum.length - 1, i = Math.floor(d * NB), t = d * NB - i; return J6.cum[i] + (J6.cum[i + 1] - J6.cum[i]) * t; }
  function upd6() {
    const want = S6.ri / S6.rw, { y0, y1 } = J6.R; let lo = 0, hi = 1;
    for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (frac6(m) < want) lo = m; else hi = m; }
    J6.d = (lo + hi) / 2; J6.ice.position.set(0, 70 - y0 - J6.d * (y1 - y0), 0);
  }
  const above6 = () => (1 - S6.ri / S6.rw) * 100;

  // ---------------- 7-sahna: zichlik minorasi ----------------
  const TOW = [['asal', 1.42, 0xd97706, 40], ['suyuq sovun', 1.06, 0x8b5cf6, 12], ['suv', 1.0, 0x3b82f6, 6], ['o‘simlik moyi', .92, 0xfacc15, 30], ['spirt', .79, 0xf1f5f9, 4]];
  const OBJ7 = [['po‘kak', .25, 0xd9a86c], ['plastmassa (PP)', .9, 0xf97316], ['plastmassa (PE)', .95, 0x22c55e], ['uzum', 1.08, 0x7c3aed], ['po‘lat gayka', 7.9, 0x9aa3ad], ['o‘z zichligingiz', 0, 0xf43f5e]];
  const J7 = { R: 4.2, lh: 5.2, r: 1.1, base: .6 };
  function build7() {
    const g = G[6], { R, lh, base } = J7, H = lh * TOW.length + 6;
    const gl = new THREE.Mesh(new THREE.CylinderGeometry(R + .15, R + .15, H, 64, 1, true), glassM()); gl.position.y = base + H / 2; gl.renderOrder = 3; g.add(gl);
    const bt = cast(new THREE.Mesh(new THREE.CylinderGeometry(R + .4, R + .5, base, 48), std(0x1e293b))); bt.position.y = base / 2; g.add(bt);
    J7.ly = TOW.map((L, i) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(R, R, lh, 64), liqM(L[2], L[0] === 'spirt' ? .25 : .6)); m.position.y = base + lh * (i + .5); m.renderOrder = 2; g.add(m); return m; });
    J7.mat = std(0xf43f5e, { roughness: .4 }); J7.ball = cast(new THREE.Mesh(new THREE.SphereGeometry(J7.r, 32, 24), J7.mat)); g.add(J7.ball);
    J7.top = base + lh * TOW.length;
  }
  const rho7 = () => OBJ7[S7.obj][1] || S7.rho;
  // sfera segmenti hajmi: pastdan h balandlikkacha
  const capV = (r, h) => { h = clamp(h, 0, 2 * r); return Math.PI * h * h * (3 * r - h) / 3; };
  function acc7(y, v) { // y — shar markazi
    const { r, base, lh } = J7, bot = y - r; let Fb = 0, Vs = 0, visc = 0;
    TOW.forEach((L, i) => { const z0 = base + lh * i, z1 = z0 + lh; const vv = capV(r, z1 - bot) - capV(r, z0 - bot); Fb += L[1] * vv; Vs += vv; visc += L[3] * vv; });
    const V = 4 / 3 * Math.PI * r ** 3, m = rho7() * V;
    const c = Vs > 0 ? 2 + 1.5 * visc / V : .05; // 1/s: qovushoqlik (asalda katta)
    return ((Fb - m) * GRAV - c * m * v) / (m + .5 * Fb);
  }
  function step7(dt) {
    const n = 30, h = dt / n, fl = J7.base + J7.r;
    for (let i = 0; i < n; i++) { [S7.y, S7.v] = rk4(S7.y, S7.v, h, acc7); if (S7.y < fl) { S7.y = fl; S7.v = 0; } }
    if (Math.abs(S7.v) < .03 && (S7.y <= fl + 1e-6 || Math.abs(acc7(S7.y, 0)) < 3)) { S7.run = false; S7.done = true; renderPanel(); }
  }
  function set7() { const o = OBJ7[S7.obj]; J7.mat.color.setHex(o[2]); S7.y = J7.top + 7; S7.v = 0; S7.run = false; S7.done = false; upd7(); }
  function upd7() { J7.ball.position.set(0, S7.y, 0); }
  // to‘xtash joyi: zichligi jismnikidan katta bo‘lgan eng yuqori qatlam ustida (0 — idish tubi)
  function rest7() { const r = rho7(); for (let i = TOW.length - 1; i >= 0; i--) if (TOW[i][1] > r) { return i + 1 < TOW.length ? i + 1 : TOW.length; } return 0; }

  // ---------------- 8-sahna: temir kema (o‘rtacha zichlik) ----------------
  const J8 = { L: 30, B: 12, Hh: 8, t: .1, pool: [70, 28, 16, 12] };
  const hullV = () => J8.L * J8.B * J8.Hh; // cm³
  const steelV = () => (J8.L * J8.B + 2 * J8.L * J8.Hh + 2 * J8.B * J8.Hh) * J8.t;
  const mSteel = () => Math.round(steelV() * 7.9);
  function build8() {
    const g = G[7], [PW, PD, PH, ph] = J8.pool;
    const gl = new THREE.Mesh(new THREE.BoxGeometry(PW, PH, PD), glassM()); gl.position.set(0, PH / 2, 0); gl.renderOrder = 3; g.add(gl);
    { const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(PW, PH, PD)), new THREE.LineBasicMaterial({ color: 0x9cc3e6 })); e.position.set(0, PH / 2, 0); g.add(e); }
    const w = new THREE.Mesh(new THREE.BoxGeometry(PW - .3, ph, PD - .3), liqM(0x0ea5e9, .35)); w.position.y = ph / 2; w.renderOrder = 2; g.add(w);
    const sf = new THREE.Mesh(new THREE.PlaneGeometry(PW - .3, PD - .3), liqM(0x7dd3fc, .35)); sf.rotation.x = -Math.PI / 2; sf.position.y = ph; g.add(sf);
    // kema: tub va 4 devor (po‘lat), ichki suv (teshik bo‘lsa)
    const st = std(0x64748b, { metalness: .7, roughness: .4 }), { L, B, Hh, t } = J8;
    J8.ship = new THREE.Group(); g.add(J8.ship);
    const part = (w, h, d, x, y, z) => { const m = cast(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), st)); m.position.set(x, y, z); J8.ship.add(m); };
    part(L, t * 3, B, 0, t * 1.5, 0); part(L, Hh, t * 3, 0, Hh / 2, B / 2); part(L, Hh, t * 3, 0, Hh / 2, -B / 2); part(t * 3, Hh, B, L / 2, Hh / 2, 0); part(t * 3, Hh, B, -L / 2, Hh / 2, 0);
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(L + .1, .5, B + .1), std(0xb91c1c)); stripe.position.y = .6; J8.ship.add(stripe);
    J8.cargo = []; for (let i = 0; i < 25; i++) { const c = cast(new THREE.Mesh(new THREE.BoxGeometry(2.4, 2.4, 2.4), std([0xf59e0b, 0x22c55e, 0x3b82f6, 0xef4444][i % 4], { roughness: .7 }))); c.position.set(-12 + (i % 5) * 2.7 + 5, .3 + 1.2 + Math.floor(i / 10) * 2.45, -5.4 + 2.7 * (Math.floor(i / 5) % 2) + 2.7); J8.ship.add(c); J8.cargo.push(c); }
    // kema ichini hovuz suvidan to‘sish: faqat chuqurlik yoziladi (suv sirti kema ichida ko‘rinmasin)
    J8.occ = new THREE.Mesh(new THREE.PlaneGeometry(L - .3, B - .3), new THREE.MeshBasicMaterial({ colorWrite: false, transparent: true, depthWrite: true }));
    J8.occ.rotation.x = -Math.PI / 2; J8.occ.position.y = Hh; J8.occ.renderOrder = 1; J8.ship.add(J8.occ);
    J8.inW = new THREE.Mesh(new THREE.BoxGeometry(L - .6, 1, B - .6), liqM(0x0ea5e9, .5)); J8.ship.add(J8.inW);
    // taqqoslash: xuddi shu massadagi yaxlit temir bo‘lagi (hovuz tubida)
    const a = Math.cbrt(steelV()); J8.bar = cast(new THREE.Mesh(new THREE.BoxGeometry(a, a, a), st)); J8.bar.position.set(-PW / 2 + 6, a / 2, PD / 2 - 5); g.add(J8.bar);
  }
  const cargo8 = () => S8.load; // g
  const mTot8 = () => mSteel() + cargo8() + (S8.leak ? J8.flood || 0 : 0);
  const rhoAvg8 = () => (mSteel() + cargo8()) / hullV() * 1000; // kg/m³ (suv kirmaguncha)
  function acc8(y, v) { // y — kema tubi; suv zichligi 1 g/cm³
    const ph = J8.pool[3], A = J8.L * J8.B, sub = clamp(ph - y, 0, J8.Hh), m = mTot8(), Fb = sub * A;
    return ((Fb - m) * GRAV - (sub > 0 ? 3 : .1) * m * v) / (m + .3 * Fb);
  }
  function step8(dt) {
    if (S8.leak) { const ph = J8.pool[3], inside = clamp(ph - S8.y - .3, 0, J8.Hh) * (J8.L - .6) * (J8.B - .6); J8.flood = Math.min(inside, (J8.flood || 0) + dt * 260); }
    const n = 20, h = dt / n;
    for (let i = 0; i < n; i++) { [S8.y, S8.v] = rk4(S8.y, S8.v, h, acc8); if (S8.y < 0) { S8.y = 0; S8.v = 0; } }
  }
  function upd8() {
    J8.ship.position.set(4, S8.y, 0); J8.occ.visible = S8.y + J8.Hh > J8.pool[3] + .05;
    const k = Math.round(cargo8() / 100); J8.cargo.forEach((c, i) => c.visible = i < k);
    const fv = S8.leak ? (J8.flood || 0) : 0, fh = fv / ((J8.L - .6) * (J8.B - .6)); J8.inW.visible = fh > .05; J8.inW.scale.y = Math.max(.01, fh); J8.inW.position.y = .3 + fh / 2;
  }
  const draft8 = () => clamp(J8.pool[3] - S8.y, 0, J8.Hh);

  // ---------------- lupa ----------------
  function lupaPose() {
    if (SCENE === 1) { const x = S2.a / 2, y = J2.s.top + .5, z = -.6 + S2.a / 2 + .9; return { t: V3(x, y, z), p: V3(x, y + 6, z + 1.2), up: V3(0, 0, -1), name: 'Lupa · kub qirrasi va chizg‘ich' }; }
    if (SCENE === 2 && S3.step === 1) { const y = J3.c.yOf(J3.read); return { t: V3(0, y, 0), p: V3(0, y, 7.5), up: V3(0, 1, 0), name: 'Lupa · menisk' }; }
    if (SCENE === 3 && S4.u > .02) { const y = J4.s.top + J4.c.yOf(J4.read); return { t: V3(0, y, -.6), p: V3(0, y, 7.5), up: V3(0, 1, 0), name: 'Lupa · menisk' }; }
    return null;
  }

  // ---------------- savollar va tekshiruv ----------------
  function Q() {
    switch (SCENE) {
      case 0: { const v = m1(2) / S1.a ** 3; return { q: 'Qo‘rg‘oshin kubning zichligi necha g/cm³?', u: 'g/cm³', v, tol: .006 * v + .006, hint: `Hajm V = a³ = ${f(S1.a, 1)}³ = ${f(S1.a ** 3, 3)} cm³. Massani tarozidan oling va ρ = m : V ni hisoblang.` }; }
      case 1: { const v = m2() / S2.a ** 3; if (PRACT && !S2.st) return { q: 'Avval kubning hajmini toping. Qirrasini lupadagi chizg‘ichdan o‘qing.', u: 'cm³', v: Z.kub(S2.a), tol: .06 * S2.a ** 2 + .01, hint: 'V = a·a·a. Qirra santimetrda bo‘lsa, hajm cm³ da chiqadi.' };
        return { q: 'Kubning zichligi necha g/cm³?', u: 'g/cm³', v, tol: .006 * v + .006, hint: 'Massani tarozi ekranidan, qirra a ni lupadagi chizg‘ichdan o‘qing. V = a³, ρ = m : V.' }; }
      case 2: return S3.step === 0 || S3.d < .999 ? { q: 'Avval toshni tarozida torting, so‘ng «▼ Menzurkaga botirish» tugmasini bosing.', u: 'g/cm³', v: 0, lock: true, hint: '' }
        : PRACT && !S3.st ? { q: 'Avval toshning hajmini toping: menzurka ko‘rsatishini lupadan o‘qing.', u: 'cm³', v: Z.siqish(S3.V1, Math.round(J3.read)), tol: .6, second: Math.round(J3.read), hint: 'Tosh hajmi menzurkadagi ikki ko‘rsatish ayirmasiga teng: V = V₂ − V₁. 1 ml = 1 cm³.' }
        : { q: 'Toshning zichligi necha g/cm³?', u: 'g/cm³', v: m3() / Math.round(J3.read - S3.V1), tol: .03 * S3.rho, hint: `V = V₂ − V₁ (V₁ = ${f(S3.V1, 0)} ml; V₂ ni lupadan o‘qing). Massa tarozida ${f(m3(), 1)} g edi. ρ = m : V.` };
      case 3: return !S4.tare || S4.u < .999 ? { q: 'Bo‘sh menzurkada tarozini «nol»ga keltiring, so‘ng suyuqlik quying.', u: 'g/cm³', v: 0, lock: true, hint: '' }
        : { q: 'Suyuqlikning zichligi necha g/cm³?', u: 'g/cm³', v: m4liq() / S4.V, tol: .012 * L4()[1] + .005, hint: 'Tarozi faqat suyuqlik massasini ko‘rsatyapti. Hajmni menzurkadan (menisk pasti bo‘yicha) o‘qing va ρ = m : V ni hisoblang.' };
      case 4: return !S5.done ? { q: 'Jismni suyuqlikka tashlang va u to‘xtashini kuting.', u: '%', v: 0, lock: true, hint: '' }
        : { q: 'Jism hajmining necha foizi suyuqlik ichida?', u: '%', v: Math.min(100, rho5() / rl5() * 100), tol: 1.5, hint: `Suzsa: ulush = ρ(jism) : ρ(suyuqlik) = ${f(rho5(), 2)} : ${f(rl5(), 2)}. Cho‘ksa yoki zichliklar teng bo‘lsa — 100 %.` };
      case 5: return { q: 'Aysberg hajmining necha foizi suv ustida?', u: '%', v: above6(), tol: .3, hint: `Suv ostidagi ulush = ρ(muz) : ρ(suv) = ${f(S6.ri, 0)} : ${f(S6.rw, 0)}. Suv ustidagisi = 100 % − shu ulush.` };
      case 6: return !S7.done ? { q: 'Sharchani tashlang va qayerda to‘xtashini kuzating.', u: '', v: 0, lock: true, hint: '' }
        : { q: 'Sharcha qayerda to‘xtadi?', opts: ['idish tubida', ...TOW.slice(0, -1).map((L, i) => `«${L[0]}» va «${TOW[i + 1][0]}» chegarasida`), 'spirt sirtida (suzib)'], a: rest7(), hint: `Sharcha zichligi ${f(rho7(), 2)} g/cm³. U o‘zidan siyrak qatlamlardan o‘tib cho‘kadi va o‘zidan zichroq qatlam ustida to‘xtaydi.` };
      default: return { q: 'Kemaning (yuk bilan) o‘rtacha zichligi necha kg/m³?', u: 'kg/m³', v: rhoAvg8(), tol: Math.max(2, rhoAvg8() * .004), hint: `ρ = m : V = ${f(mSteel() + cargo8(), 0)} g : ${f(hullV(), 0)} cm³ (g/cm³ da), so‘ng 1000 ga ko‘paytiring.` };
    }
  }
  function check() {
    const q = Q(), inp = $('#ansIn'), fb = $('#ansFb'); if (!inp || q.lock) return;
    // birlikli tekshiruv darslikning umumiy funksiyasida (js/darslik8.js): 2,7 g/cm³ = 2700 kg/m³, «2700 kg» rad etiladi
    const r = F8.check(inp.value, [q.v, q.u], 1e-9, q.tol), rd = F8.parseAnswer(inp.value);
    if (r.empty) { fb.className = 'fb hint'; fb.innerHTML = AL(r.msg); return; }
    if (r.ok) {
      const st = SCENE === 1 ? S2 : S3;
      if (PRACT && (SCENE === 1 || SCENE === 2) && !st.st) { st.st = 1; const v = () => f(q.v, SCENE === 1 ? 1 : 0); renderPanel(); const n = $('#ansFb'); n.className = 'fb ok'; (n.izoh = () => { n.textContent = AL(`Hajm to‘g‘ri: ${v()} cm³. Endi zichlikni toping.`); })(); return; }
      fb.className = 'fb ok'; fb.innerHTML = AL(`To‘g‘ri! ${extra()}`); return;
    }
    fb.className = 'fb no';
    if (q.second && rd.v === q.second) { fb.innerHTML = AL(`${f(q.second, 0)} ml — tosh botirilgandan keyingi ko‘rsatish. Tosh hajmi ikki ko‘rsatish ayirmasiga teng.`); return; }
    fb.innerHTML = AL(r.msg) + (r.near ? '' : '<br>' + AL(PRACT && (SCENE === 1 || SCENE === 2) && (SCENE === 1 ? S2 : S3).st ? 'ρ = m : V. Massani tarozidan oling, hajmni boya topdingiz.' : q.hint));
  }
  function pick(i) {
    const q = Q(), fb = $('#ansFb'); const ok = i === q.a;
    $$('[data-opt]').forEach(b => b.classList.toggle('on', +b.dataset.opt === i));
    fb.className = 'fb ' + (ok ? 'ok' : 'no'); fb.innerHTML = AL(ok ? `To‘g‘ri! ${extra()}` : `Hali emas. ${q.hint}`);
  }
  function matName(i) { return MAT[i][0]; }
  function guess(rho) { let b = 0; MAT.forEach((M, i) => { if (Math.abs(M[1] - rho) < Math.abs(MAT[b][1] - rho)) b = i; }); return b; }
  function extra() {
    switch (SCENE) {
      case 0: return `Yog‘och ${f(MAT[1][1], 2)}, alyuminiy ${f(MAT[6][1], 2)}, qo‘rg‘oshin ${f(MAT[9][1], 2)} g/cm³: hajm bir xil, massalar zichliklarga proporsional.`;
      case 1: return `ρ = ${f(MAT[S2.mat][1], 2)} g/cm³ = ${f(MAT[S2.mat][1] * 1000, 0)} kg/m³ — jadvalda bu «${matName(S2.mat)}».`;
      case 2: return `Toshning zichligi ${f(S3.rho, 2)} g/cm³ = ${f(S3.rho * 1000, 0)} kg/m³.`;
      case 3: return `Bu «${L4()[0]}»: ${f(L4()[1], 2)} g/cm³ = ${f(L4()[1] * 1000, 0)} kg/m³.`;
      case 4: return rho5() < rl5() ? `Jism suyuqlikdan siyrak — suzadi, ${f(100 - rho5() / rl5() * 100, 0)} % qismi tashqarida.` : EQ5() ? 'Zichliklar teng: to‘liq botgan jismga ta’sir etuvchi natijaviy kuch nol, u istalgan chuqurlikda turadi.' : `Jism suyuqlikdan zich — cho‘kdi.`;
      case 5: return `Suv ostida ${f(100 - above6(), 1)} % — aysbergning katta qismi ko‘rinmaydi!`;
      case 6: return 'Har bir jism o‘zidan siyrak qatlamlardan o‘tib, o‘zidan zichroq qatlam ustida to‘xtaydi.';
      default: return rhoAvg8() < 1000 ? 'O‘rtacha zichlik suvnikidan kichik — kema suzadi.' : 'O‘rtacha zichlik suvnikidan katta — kema cho‘kadi!';
    }
  }

  // ---------------- panel ----------------
  const dec = st => st < 1 ? (st < .1 ? 2 : 1) : 0;
  function slider(id, lab, min, max, step, o, key, unit) { const v = OBJ[o][key]; return `<label class="lbl" for="${id}">${AL(lab)}<b id="${id}V">${f(v, dec(step))}${unit ? ' ' + AL(unit) : ''}</b></label><input type="range" id="${id}" min="${min}" max="${max}" step="${step}" value="${v}" data-o="${o}" data-k="${key}" data-u="${unit}">`; }
  const slowSeg = () => `<div class="lbl" style="margin-top:10px">${AL('Animatsiya tezligi')}</div><div class="seg">${[.25, .5, 1].map(v => `<button type="button" class="btn${P.slow === v ? ' on' : ''}" data-slow="${v}">${f(v, 2).replace(/0+$/, '').replace(/[,.]$/, '')}×</button>`).join('')}</div>`;
  // zichliklar ustun diagrammasi (logarifmik)
  function bars(items) {
    const lo = Math.log10(.2), hi = Math.log10(25), w = v => clamp((Math.log10(Math.max(v, .2)) - lo) / (hi - lo) * 100, 2, 100);
    return `<div class="card"><h4>${AL('Zichliklar, g/cm³').replace(/[^ ]+$/, '<span>$&</span>')}</h4>${items.map(([n, v, c]) => `<div style="display:flex;align-items:center;gap:6px;margin:4px 0;font-size:12px"><span style="width:92px;color:#aeb9d0">${AL(n)}</span><span style="flex:1;height:12px;background:#0b1326;border-radius:6px;overflow:hidden"><span style="display:block;height:100%;width:${w(v)}%;background:${c};border-radius:6px"></span></span><b style="font:700 12px 'JetBrains Mono',monospace;width:42px;text-align:right">${f(v, 2)}</b></div>`).join('')}</div>`;
  }
  const hex = c => '#' + c.toString(16).padStart(6, '0');
  const DTAB = () => `<div class="card"><details><summary>${AL('Zichliklar jadvali')}</summary><table class="u" style="margin-top:8px">${MAT.filter(M => M[1]).map(M => `<tr><td>${AL(M[0])}</td><td>${f(M[1] * 1000, 0)} ${AL('kg/m³')}</td></tr>`).join('')}${LIQ.map(L => `<tr><td>${AL(L[0])}</td><td>${f(L[1] * 1000, 0)} ${AL('kg/m³')}</td></tr>`).join('')}</table></details></div>`;
  function askCard() {
    const q = Q();
    let inner = '';
    if (q.opts) inner = `<div class="seg" style="flex-direction:column">${q.opts.map((o, i) => `<button type="button" class="btn" data-opt="${i}" style="white-space:normal;text-align:left">${AL(o)}</button>`).join('')}</div>`;
    else if (!q.lock) inner = `<div class="ans"><input id="ansIn" inputmode="decimal" autocomplete="off" aria-label="${AL(q.q)}" placeholder="${AL('son va birlik')}"><button class="btn" type="button" id="ansGo">${AL('Tekshirish')}</button></div>`;
    return `<div class="card"><h4>${AL('O‘zingiz hisoblang')}</h4><p style="margin-top:0">${AL(q.q)}</p>${inner}<div class="fb" id="ansFb" aria-live="polite"></div></div>`;
  }
  const matSeg = (list, cur, attr) => `<div class="seg">${list.map(i => `<button type="button" class="btn${cur === i ? ' on' : ''}" data-${attr}="${i}">${AL(MAT[i][0])}</button>`).join('')}</div>`;
  function renderPanel() {
    const el = $('#side'); let h = '';
    if (SCENE === 0) h = `<div class="kicker">${AL('1-sahna · massa va hajm')}</div><h2>${AL('Bir xil hajm — har xil massa')}</h2>
      <p>${AL('Uchta kubning o‘lchami bir xil, lekin tarozilar har xil massani ko‘rsatadi. Qo‘rg‘oshin yog‘ochdan og‘ir, chunki uning <b>zichligi</b> katta: 1 cm³ qo‘rg‘oshinda ko‘proq massa bor.')}</p>
      <div class="fml">ρ = m / V</div>
      <div class="card"><h4>${AL('Kublar')}</h4>${slider('s1a', 'Qirra a', 2, 7, .5, 'S1', 'a', 'cm')}</div>` + bars(J1.M.map(i => [MAT[i][0], MAT[i][1], hex(MAT[i][2])]));
    else if (SCENE === 1) h = `<div class="kicker">${AL('2-sahna · to‘g‘ri shakldagi jism')}</div><h2>${AL('Tarozi va chizg‘ich')}</h2>
      <p>${AL('Massani tarozida o‘lchaymiz, qirrasini chizg‘ich bilan o‘lchab, hajmni hisoblaymiz: V = a³. Zichlikni jadval bilan solishtirib, kub qanday moddadan yasalganini aniqlaymiz. Qirrani o‘zgartirsangiz, massa o‘zgaradi, zichlik esa yo‘q!')}</p>
      <div class="fml">ρ = m / a³</div>
      <div class="card"><h4>${AL('Kub')}</h4>${S2.hide ? `<p>${AL('Sirli kub: moddasi yashirin. Zichligini hisoblab, jadvaldan toping!')}</p>` : matSeg([1, 3, 5, 6, 7, 8, 9, 10], S2.mat, 'mat')}
      ${slider('s2a', 'Qirra a', 1.5, 5, .1, 'S2', 'a', 'cm')}<button class="go" type="button" data-new>${AL('⟳ Sirli kub')}</button></div>` + DTAB();
    else if (SCENE === 2) h = `<div class="kicker">${AL('3-sahna · noto‘g‘ri shakldagi jism')}</div><h2>${AL('Tosh zichligi')}</h2>
      <p>${AL('1) Toshni tarozida tortamiz. 2) Menzurkadagi suvga to‘liq botiramiz: sath ko‘tariladi. Tosh hajmi — ko‘rsatishlar ayirmasi. 3) ρ = m : V.')}</p>
      <div class="fml">ρ = m / (V₂ − V₁)</div>
      <div class="card"><h4>${AL('Tajriba')}</h4>${slider('s3v', 'Boshlang‘ich suv V₁', 30, 60, 1, 'S3', 'V1', 'ml')}
      <button class="go" type="button" data-go>${AL(S3.step === 0 ? '▼ Menzurkaga botirish' : S3.d > .5 ? '↑ Toshni chiqarish' : '▼ Toshni botirish')}</button><button class="go sec" type="button" data-new>${AL('⟳ Boshqa tosh')}</button>${slowSeg()}</div>`;
    else if (SCENE === 3) h = `<div class="kicker">${AL('4-sahna · suyuqlik zichligi')}</div><h2>${AL('Tarozi va menzurka')}</h2>
      <p>${AL('Bo‘sh menzurkani taroziga qo‘yib, tarozini <b>«nol»ga keltiramiz</b>. Endi suyuqlik quysak, tarozi faqat suyuqlik massasini ko‘rsatadi. Hajmni menzurka shkalasidan o‘qiymiz.')}</p>
      <div class="fml">ρ = m / V</div>
      <div class="card"><h4>${AL('Suyuqlik')}</h4><div class="seg">${LIQ.map((L, i) => `<button type="button" class="btn${S4.liq === i ? ' on' : ''}" data-liq="${i}">${AL(L[0])}</button>`).join('')}</div>
      ${slider('s4v', 'Quyiladigan hajm', 20, 90, 1, 'S4', 'V', 'ml')}
      <button class="go sec" type="button" data-tare>${AL(S4.tare ? '✓ Tarozi «nol»da (bo‘sh menzurka)' : '0 · Tarozini «nol»ga keltirish')}</button>
      <button class="go" type="button" data-go>${AL(S4.u >= 1 ? '↺ Menzurkani bo‘shatish' : '▶ Suyuqlik quyish')}</button>${slowSeg()}</div>`;
    else if (SCENE === 4) h = `<div class="kicker">${AL('5-sahna · suzish va cho‘kish')}</div><h2>${AL('Suzadimi yoki cho‘kadimi?')}</h2>
      <p>${AL('Jism zichligi suyuqlik zichligidan kichik bo‘lsa — suzadi, katta bo‘lsa — cho‘kadi. Suzayotgan jismning botgan ulushi zichliklar nisbatiga teng. Harakat Arximed kuchi, og‘irlik va suyuqlik qarshiligidan hisoblanadi.')}</p>
      <div class="fml">${AL('botgan ulush = ρ(jism) : ρ(suyuqlik)')}</div>
      <div class="card"><h4>${AL('Jism')}</h4>${matSeg([0, 1, 2, 3, 4, 5, 6, 7, 11], S5.mat, 'm5')}${S5.mat === 11 ? slider('s5r', 'Jism zichligi', 100, 2000, 50, 'S5', 'r', 'kg/m³') : ''}<h4 style="margin-top:8px">${AL('Suyuqlik')}</h4>
      <div class="seg">${[0, 2, 3, 6].map(i => `<button type="button" class="btn${S5.liq === i ? ' on' : ''}" data-l5="${i}">${AL(LIQ[i][0])}</button>`).join('')}</div>
      <button class="go" type="button" data-go>${AL(S5.drop ? '↺ Qaytadan' : '▼ Suyuqlikka tashlash')}</button>${slowSeg()}</div>` + bars([[MAT[S5.mat][0], rho5(), hex(MAT[S5.mat][2])], [LIQ[S5.liq][0], rl5(), '#38bdf8']]);
    else if (SCENE === 5) h = `<div class="kicker">${AL('6-sahna · aysberg')}</div><h2>${AL('Muz tog‘i dengizda')}</h2>
      <p>${AL('Muz suvdan biroz siyrak — aysberg suzadi. Lekin uning katta qismi suv ostida yashiringan. Kema esa aysbergning faqat kichik «uchini» ko‘radi. Zichliklarni o‘zgartirib, suv ustidagi qism qanday o‘zgarishini kuzating.')}</p>
      <div class="fml">${AL('suv ustidagi ulush = 1 − ρ(muz) : ρ(suv)')}</div>
      <div class="card"><h4>${AL('Zichliklar')}</h4>${slider('s6i', 'Muz zichligi', 880, 935, 1, 'S6', 'ri', 'kg/m³')}${slider('s6w', 'Suv zichligi (chuchuk → sho‘r)', 1000, 1030, 1, 'S6', 'rw', 'kg/m³')}</div>` + bars([['muz', S6.ri / 1000, '#e0f2fe'], ['dengiz suvi', S6.rw / 1000, '#0e7490']]);
    else if (SCENE === 6) h = `<div class="kicker">${AL('7-sahna · aralashmaydigan suyuqliklar')}</div><h2>${AL('Zichlik minorasi')}</h2>
      <p>${AL('Suyuqliklar zichligi bo‘yicha qatlamlanadi: eng zichi pastda. Tashlangan jism o‘zidan siyrak qatlamlardan o‘tib cho‘kadi va o‘zidan zichroq qatlam ustida to‘xtaydi. Asalda harakat sekin — u juda qovushoq.')}</p>
      <div class="card"><h4>${AL('Sharcha')}</h4><div class="seg">${OBJ7.map((o, i) => `<button type="button" class="btn${S7.obj === i ? ' on' : ''}" data-o7="${i}">${AL(o[0])}</button>`).join('')}</div>
      ${S7.obj === 5 ? slider('s7r', 'Sharcha zichligi', .3, 1.8, .01, 'S7', 'rho', 'g/cm³') : ''}
      <button class="go" type="button" data-go>${AL(S7.run || S7.done ? '↺ Qaytadan' : '▼ Sharchani tashlash')}</button>${slowSeg()}</div>` + bars(TOW.map(L => [L[0], L[1], hex(L[2])]).reverse().concat([[OBJ7[S7.obj][0], rho7(), '#f43f5e']]));
    else h = `<div class="kicker">${AL('8-sahna · o‘rtacha zichlik')}</div><h2>${AL('Nega temir kema suzadi?')}</h2>
      <p>${AL('Temir suvdan 8 marta zich — hovuz tubidagi yaxlit temir bo‘lagi cho‘kib yotibdi. Xuddi shuncha temirdan yasalgan kemaning ichi havo bilan to‘la: butun kemaning o‘rtacha zichligi suvnikidan kichik. Yuk ortsa, kema chuqurroq botadi.')}</p>
      <div class="fml">${AL('ρ(o‘rt) = m(kema + yuk) : V(kema)')}</div>
      <div class="card"><h4>${AL('Kema')}</h4>${slider('s8l', 'Yuk massasi', 0, 2500, 100, 'S8', 'load', 'g')}
      <button class="go" type="button" data-leak>${AL(S8.leak ? '↺ Kemani tiklash' : '⚠ Tubida teshik ochish')}</button>${slowSeg()}</div>` + bars([['kema (o‘rtacha)', (mTot8()) / hullV(), '#64748b'], ['suv', 1, '#38bdf8'], ['temir', 7.9, '#8a939e']]);
    el.innerHTML = h + askCard() + `<p class="note">${AL('Sichqoncha bilan aylantiring, g‘ildirakcha bilan yaqinlashtiring. Klavishlar: 1–8 sahna, Probel — boshlash, R — qaytadan, F — to‘liq ekran.')}</p>`;
    $$('input[type=range]', el).forEach(e => e.oninput = () => {
      const v = +e.value; OBJ[e.dataset.o][e.dataset.k] = v; $('#' + e.id + 'V').textContent = f(v, dec(+e.step)) + (e.dataset.u ? ' ' + AL(e.dataset.u) : '');
      onParam(e.dataset.o);
    });
    $$('[data-slow]', el).forEach(b => b.onclick = () => { P.slow = +b.dataset.slow; renderPanel(); });
    $$('[data-mat]', el).forEach(b => b.onclick = () => { S2.st = 0; S2.mat = +b.dataset.mat; upd2(); renderPanel(); });
    $$('[data-liq]', el).forEach(b => b.onclick = () => { S4.liq = +b.dataset.liq; S4.u = 0; S4.run = false; upd4(); renderPanel(); });
    $$('[data-m5]', el).forEach(b => b.onclick = () => { S5.mat = +b.dataset.m5; set5(); renderPanel(); });
    $$('[data-l5]', el).forEach(b => b.onclick = () => { S5.liq = +b.dataset.l5; set5(); renderPanel(); });
    $$('[data-o7]', el).forEach(b => b.onclick = () => { S7.obj = +b.dataset.o7; set7(); renderPanel(); });
    $$('[data-opt]', el).forEach(b => b.onclick = () => pick(+b.dataset.opt));
    const tb = $('[data-tare]', el); if (tb) tb.onclick = () => { if (S4.u === 0 && !S4.run) S4.tare = !S4.tare; else { const fb = $('#ansFb'); fb.className = 'fb hint'; (fb.izoh = () => { fb.textContent = AL('Tarozi bo‘sh menzurka bilan «nol»ga keltiriladi: avval menzurkani bo‘shating.'); })(); return; } upd4(); renderPanel(); };
    const lk = $('[data-leak]', el); if (lk) lk.onclick = () => { if (S8.leak) { S8.leak = false; J8.flood = 0; settle8(); } else S8.leak = true; renderPanel(); };
    const g = $('[data-go]', el); if (g) g.onclick = go;
    const n = $('[data-new]', el); if (n) n.onclick = () => { renew(); renderPanel(); };
    const ag = $('#ansGo'); if (ag) { ag.onclick = check; $('#ansIn').onkeydown = e => { if (e.key === 'Enter') check(); }; }
    viewOffset();
  }
  function settle8() { // muvozanat holatidan boshlash
    const m = mSteel() + cargo8(), d = m / (J8.L * J8.B);
    S8.y = d < J8.Hh ? J8.pool[3] - d : 0; S8.v = 0; upd8();
  }
  function onParam(o) {
    if (o === 'S1') upd1(); else if (o === 'S2') upd2(); else if (o === 'S3') upd3(); else if (o === 'S4') { if (S4.u > 0) { S4.u = 0; S4.run = false; } upd4(); renderPanel(); }
    else if (o === 'S6') { upd6(); refreshBars(); } else if (o === 'S5') { set5(); refreshBars(); } else if (o === 'S7') { set7(); } else if (o === 'S8') { if (!S8.leak) S8.v += 0; refreshBars(); }
    const fb = $('#ansFb'); if (fb) fb.className = 'fb';
  }
  let barT = 0; function refreshBars() { clearTimeout(barT); barT = setTimeout(() => { const a = document.activeElement && document.activeElement.id; renderPanel(); if (a) { const e = $('#' + a); if (e) e.focus(); } }, 250); }
  function renew() {
    if (SCENE === 1) { S2.st = 0; S2.hide = true; S2.mat = [1, 3, 5, 6, 7, 8, 9, 10][Math.floor(Math.random() * 8)]; S2.a = rnd(1.5, 4.5, .1); upd2(); }
    else if (SCENE === 2) { S3.st = 0; S3.Vs = rnd(8, 18, 1); S3.rho = rnd(2.5, 2.8, .01); S3.step = 0; S3.d = 0; S3.run = false; upd3(); }
  }
  function go() {
    paused = false;
    if (SCENE === 2) { if (S3.step === 0) { S3.step = 1; S3.d = 0; } S3.dir = S3.d > .5 ? -1 : 1; S3.run = true; }
    else if (SCENE === 3) { if (S4.u >= 1) { S4.u = 0; S4.run = false; upd4(); } else S4.run = true; }
    else if (SCENE === 4) { if (S5.drop) set5(); else { S5.drop = true; S5.done = false; } }
    else if (SCENE === 6) { if (S7.run || S7.done) set7(); else { S7.run = true; S7.done = false; } }
    renderPanel();
  }
  function reset() {
    if (SCENE === 2) { S3.step = 0; S3.d = 0; S3.run = false; upd3(); }
    else if (SCENE === 3) { S4.u = 0; S4.run = false; S4.tare = false; upd4(); }
    else if (SCENE === 4) set5();
    else if (SCENE === 6) set7();
    else if (SCENE === 7) { S8.leak = false; J8.flood = 0; settle8(); }
    renderPanel();
  }

  // ---------------- har kadr ----------------
  let t5 = 0;
  function step(dt) {
    if (paused) return; const k = dt * P.slow;
    if (SCENE === 2 && S3.run) { S3.d = clamp(S3.d + S3.dir * k / 3, 0, 1); upd3(); if (S3.d <= 0 || S3.d >= 1) { S3.run = false; renderPanel(); } }
    if (SCENE === 3 && S4.run && S4.u < 1) { S4.u = clamp(S4.u + k / 4, 0, 1); upd4(); if (S4.u >= 1) { S4.run = false; upd4(); renderPanel(); } }
    if (SCENE === 4 && S5.drop) { step5(k); upd5(); }
    if (SCENE === 6 && S7.run) { step7(k); upd7(); }
    if (SCENE === 7) { step8(k); upd8(); }
    t5 += dt; if (SCENE === 4 && J5.weed) J5.weed.forEach(w => { w.rotation.z = .12 * Math.sin(t5 * 1.3 + w.userData.ph); });
    if (SCENE === 5) { const p = J6.surf.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, .6 * Math.sin(p.getX(i) * .05 + t5) * Math.cos(p.getY(i) * .07 + t5 * .7)); p.needsUpdate = true; J6.ship.position.y = 70 + .4 * Math.sin(t5 * 1.1); J6.ship.rotation.z = .02 * Math.sin(t5 * .9); }
  }
  function draw() {
    const c = '#5fe8ff', w = '#e8ecf4', y = '#f5c45e';
    if (SCENE === 0) {
      J1.M.forEach((mi, k) => label('a_' + k, MAT[mi][0], w, V3((k - 1) * 18, J1.sc[k].top + S1.a + 1.4, -.6)));
      hud(`<div class="k">Bir xil hajm · V = ${f(S1.a ** 3, 1)} cm³</div>Massalar: <b>${f(m1(0), 1)} g</b> · <b>${f(m1(1), 1)} g</b> · <b>${f(m1(2), 1)} g</b><br>Qo‘rg‘oshin yog‘ochdan <b>${f(MAT[9][1] / MAT[1][1], 1)}</b> marta og‘ir`);
    } else if (SCENE === 1) {
      label('b_c', S2.hide ? '?' : MAT[S2.mat][0], y, V3(0, J2.s.top + S2.a + 1.3, -.6)); label('b_a', `a = ${f(S2.a, 1)} cm`, c, V3(0, J2.s.top + .9, -.6 + S2.a / 2 + 3.4));
      hud(`<div class="k">Kub · tarozi va chizg‘ich</div>m = <b>${f(m2(), 1)} g</b> · a = <b>${f(S2.a, 1)} cm</b> · V = a³ = <b>?</b> · ρ = <b>?</b>`);
    } else if (SCENE === 2) {
      label('c_s', 'tosh', w, J3.stone.position.clone().add(V3(2.2, 0, 0)));
      hud(`<div class="k">Tosh · siqib chiqarish usuli</div>${S3.step === 0 ? `Tarozi: <b>${f(m3(), 1)} g</b> · keyingi qadam — menzurka` : `m = <b>${f(m3(), 1)} g</b> · V₁ = <b>${f(S3.V1, 0)} ml</b> · V₂ = <b>?</b> (lupadan)`}`);
    } else if (SCENE === 3) {
      label('d_c', `${LIQ[S4.liq][0]}`, y, V3(0, J4.s.top + J4.c.H + 1.2, -.6));
      hud(`<div class="k">Suyuqlik · tarozi va menzurka</div>Tarozi: <b>${f(m4disp(), 1)} g</b> ${S4.tare ? '(tara: menzurka ayirilgan)' : '(menzurka bilan birga!)'} · bo‘sh menzurka ${f(J4.mc, 1)} g`);
    } else if (SCENE === 4) {
      const fr = fr5() * 100; label('e_b', MAT[S5.mat][0], y, V3(0, S5.y + J5.a + 1.5, 0));
      const Fa = rl5() * 1000 * fr5() * J5.a ** 3 * 1e-6 * 9.8, Fo = rho5() * 1000 * J5.a ** 3 * 1e-6 * 9.8;
      hud(`<div class="k">F(Arximed) = ${f(Fa, 2)} N · mg = ${f(Fo, 2)} N</div><div class="k">Suzish · ρ(jism) = ${f(rho5(), 2)} g/cm³, ρ(suyuqlik) = ${f(rl5(), 2)} g/cm³</div>${!S5.drop ? 'Jism suyuqlik ustida osilgan.' : S5.done ? (rho5() < rl5() ? `<b>Suzmoqda</b> · botgan qismi ≈ <b>${f(fr, 0)} %</b>` : EQ5() ? '<b>Muallaq turibdi</b>: natijaviy kuch 0' : '<b>Cho‘kdi</b> — idish tubida yotibdi') : `Harakatda… botgan qismi <b>${f(fr, 0)} %</b>`}`);
    } else if (SCENE === 5) {
      label('f_s', 'kema (≈ 30 m)', w, J6.ship.position.clone().add(V3(0, 16, 0))); label('f_t', 'suv ustida', y, V3(0, 70 + (J6.R.y1 - J6.R.y0) * (1 - J6.d) + 4, 0)); label('f_b', 'suv ostida', c, V3(-30, 40, 0));
      hud(`<div class="k">Aysberg · ρ(muz) = ${f(S6.ri, 0)} kg/m³, ρ(suv) = ${f(S6.rw, 0)} kg/m³</div>Suv ostida: <b>${f(S6.ri / S6.rw * 100, 1)} %</b> · suv ustida: <b>?</b>`);
    } else if (SCENE === 6) {
      TOW.forEach((L, i) => label('g_' + i, `${L[0]} ${f(L[1], 2)}`, w, V3(J7.R + 5, J7.base + J7.lh * (i + .5), 0)));
      hud(`<div class="k">Zichlik minorasi</div>Sharcha: <b>${OBJ7[S7.obj][0]}</b>, ρ = <b>${f(rho7(), 2)} g/cm³</b>${S7.done ? ' · to‘xtadi' : S7.run ? ' · harakatda…' : ''}`);
    } else {
      label('h_b', 'yaxlit temir', w, J8.bar.position.clone().add(V3(0, 3, 0)));
      hud(`<div class="k">Temir kema · o‘rtacha zichlik</div>m(temir) = <b>${f(mSteel(), 0)} g</b> · yuk <b>${f(cargo8(), 0)} g</b> · V(kema) = <b>${f(hullV(), 0)} cm³</b><br>Cho‘kish chuqurligi: <b>${f(draft8(), 1)} cm</b> / ${f(J8.Hh, 0)} cm${S8.leak ? ' · <b>suv kirmoqda!</b>' : ''}`);
    }
  }
  const FOGF = () => SCENE === 5 ? 2200 : 700;
  function render() {
    const W = stage.clientWidth, H = stage.clientHeight;
    renderer.setScissorTest(false); renderer.setViewport(0, 0, W, H); renderer.clear(); renderer.render(scene, camera);
    const lp = lupaPose(), box = $('#lupa');
    if (!lp) { box.hidden = true; return; }
    box.hidden = false; const sp = box.querySelector('span'); if (sp._n !== lp.name) { sp._n = lp.name; sp.textContent = AL(lp.name); }
    const r = box.getBoundingClientRect(), c = renderer.domElement.getBoundingClientRect(), x = r.left - c.left + 2, y = c.bottom - r.bottom + 2, w = r.width - 4, h = r.height - 4;
    lupaCam.aspect = w / h; lupaCam.up.copy(lp.up); lupaCam.position.copy(lp.p); lupaCam.lookAt(lp.t); lupaCam.updateProjectionMatrix();
    STARS.visible = false; scene.fog.far = 1e5;
    renderer.setScissorTest(true); renderer.setScissor(x, y, w, h); renderer.setViewport(x, y, w, h); renderer.clear(); renderer.render(scene, lupaCam);
    renderer.setScissorTest(false); STARS.visible = true; scene.fog.far = FOGF();
  }
  let last = 0;
  function animate() {
    requestAnimationFrame(animate); const now = performance.now() / 1000, dt = Math.min(.05, now - last); last = now;
    step(dt); camUpdate(); draw(); STARS.position.copy(camera.position); render();
  }

  // ---------------- boshqaruv ----------------
  const PRE = ['a_', 'b_', 'c_', 'd_', 'e_', 'f_', 'g_', 'h_'];
  function setScene(i) {
    SCENE = i; G.forEach((g, k) => g.visible = k === i); hideLabels(PRE[i]);
    $$('#scenes .btn').forEach((b, k) => { b.classList.toggle('on', k === i); b.setAttribute('aria-pressed', k === i); });
    scene.fog.near = i === 5 ? 600 : 150; scene.fog.far = FOGF(); frame(i); paused = false; renderPanel();
  }
  function toggleFull() { const d = document; if (d.fullscreenElement) d.exitFullscreen && d.exitFullscreen(); else (d.documentElement.requestFullscreen || d.documentElement.webkitRequestFullscreen || (() => { })).call(d.documentElement); }
  function bindUI() {
    $('#scenes').innerHTML = NAMES.map((n, i) => `<button type="button" class="btn" data-s="${i}" aria-pressed="false">${AL(n)}</button>`).join('');
    $$('#scenes .btn').forEach(b => b.onclick = () => { const on = $('#cap').style.display === 'block'; stopTour(); if (on) tourEnd(); setScene(+b.dataset.s); });
    $('#full').onclick = toggleFull;
    document.addEventListener('fullscreenchange', () => $('#full').classList.toggle('on', !!document.fullscreenElement));
    addEventListener('keydown', e => {
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.nodeName) && e.target.type !== 'range') return;
      const k = e.key;
      if (k >= '1' && k <= '8') setScene(+k - 1); else if (k === 'f' || k === 'F') toggleFull(); else if (k === 'r' || k === 'R') reset();
      else if (k === ' ' && e.target.nodeName !== 'BUTTON') { e.preventDefault(); if ([2, 3, 4, 6].includes(SCENE)) { if (S3.run || S4.run || (S5.drop && !S5.done) || S7.run) paused = !paused; else go(); } }
    });
  }

  // ---------------- ovozli namoyish ----------------
  let tourId = 0;
  const wait = ms => new Promise(r => setTimeout(r, ms));
  function caption(t) { const c = $('#cap'); c._t = t; if (!t) { c.style.display = 'none'; return; } c.style.display = 'block'; c.textContent = AL(t); }
  async function say(t, id) {
    caption(t); const t0 = performance.now();
    const r = window.F8V ? await F8V.say(t, 'model-zichlik') : 'none';
    if (id !== tourId) throw 0;
    const rest = Math.max(2500, AL(t).length * 62) - (performance.now() - t0);
    if (r !== 'end' && rest > 0) await wait(rest);
    if (id !== tourId) throw 0;
  }
  const TOUR = [
    [0, () => { S1.a = 5; upd1(); }, 'Uchta kubning hajmi bir xil — 125 kubik santimetr. Lekin tarozilar har xil massani ko‘rsatadi: yog‘och yengil, qo‘rg‘oshin esa ancha og‘ir. Demak, moddalarning zichligi har xil.'],
    [1, () => { S2.hide = false; S2.mat = 6; S2.a = 3; upd2(); }, 'Alyuminiy kubning massasi 72,9 gramm, qirrasi 3 santimetr. Hajmi 27 kubik santimetr. Massani hajmga bo‘lamiz: har bir kubik santimetrda 2,7 gramm. Jadvalga qarasak, bu — alyuminiy.'],
    [2, () => { S3.step = 0; S3.d = 0; upd3(); setTimeout(() => { if (SCENE === 2) go(); }, 2500); }, 'Toshning shakli noto‘g‘ri. Avval uni tarozida tortamiz, so‘ng menzurkadagi suvga botiramiz. Sath ko‘tarilishi tosh hajmiga teng.'],
    [3, () => { S4.tare = true; S4.u = 0; S4.liq = 1; upd4(); go(); }, 'Suyuqlik zichligini topish uchun bo‘sh menzurkada tarozini nolga keltiramiz. Endi suyuqlik quysak, tarozi faqat suyuqlik massasini ko‘rsatadi, hajmini esa menzurkadan o‘qiymiz.'],
    [4, () => { S5.mat = 2; S5.liq = 0; set5(); go(); }, 'Muz kubini suvga tashlaymiz. Muzning zichligi suvnikidan biroz kichik, shuning uchun u suzadi, lekin uning qariyb o‘ndan to‘qqiz qismi suv ostida bo‘ladi.'],
    [4, () => { S5.mat = 7; set5(); go(); }, 'Temir kub esa suvdan qariyb sakkiz marta zich — u darhol cho‘kadi.'],
    [5, () => { S6.ri = 920; S6.rw = 1025; upd6(); }, 'Aysberg ham xuddi shunday suzadi. Uning faqat o‘ndan bir qismi suv ustida ko‘rinadi, qolgani suv ostida yashiringan.'],
    [6, () => { S7.obj = 2; set7(); go(); }, 'Zichlik minorasida suyuqliklar qatlamlanadi: eng zichi — asal — pastda, eng siyragi — spirt — yuqorida. Plastmassa sharcha moydan zich, suvdan esa siyrak, shuning uchun moy va suv chegarasida to‘xtaydi.'],
    [7, () => { S8.leak = false; J8.flood = 0; S8.load = 600; settle8(); }, 'Temir suvdan sakkiz marta zich, lekin temir kema suzadi. Sababi — kema ichidagi havo: butun kemaning o‘rtacha zichligi suvnikidan kichik. Agar teshikdan suv kirsa, kema cho‘kadi.']
  ];
  async function tour() {
    const id = ++tourId;
    try { for (const [s, fn, t] of TOUR) { if (id !== tourId) return; setScene(s); fn(); renderPanel(); await wait(900); await say(t, id); await wait(600); } } catch (e) { /* to‘xtatildi */ }
    if (id === tourId) { caption(''); tourEnd(); }
  }
  const tourEnd = () => { if (window.parent !== window) try { window.parent.postMessage({ m3d: 'tourend' }, location.origin === 'null' ? '*' : location.origin); } catch (e) { } };
  function stopTour() { tourId++; caption(''); if (window.F8V) F8V.stop(); }
  addEventListener('f8:voice', () => { if (tourId) { stopTour(); tourEnd(); } });
  addEventListener('f8:lang', () => {
    if (!READY) return;
    $$('#scenes .btn').forEach((b, i) => { b.textContent = AL(NAMES[i]); });
    renderer.domElement.setAttribute('aria-label', AL('3D sahna: sichqoncha bilan aylantiring, g‘ildirakcha bilan yaqinlashtiring'));
    $('#hud')._h = null; const sp = $('#lupa span'); if (sp) sp._n = null;
    for (const k in lbs) lbs[k].textContent = '';
    QAYTA.forEach(q => q()); upd1(); upd2(); upd3(); upd4(); // tarozi ekranlarida o‘nli belgi
    // kiritilgan javob, tekshiruv izohi va ochiq jadval yo‘qolmaydi
    const inp = $('#ansIn'), javob = inp ? inp.value : '', eski = $('#ansFb'), tan = $('[data-opt].on'), jad = $('#side details');
    renderPanel(); const yangi = $('#ansFb');
    if (jad && jad.open) $('#side details').open = true;
    if (javob && $('#ansIn')) $('#ansIn').value = javob;
    if (eski && eski.izoh) { yangi.className = eski.className; const iz = eski.izoh; iz.call(null); yangi.textContent = eski.textContent; yangi.izoh = () => { iz(); yangi.textContent = eski.textContent; }; }
    else if (tan) pick(+tan.dataset.opt); else if (eski && eski.className !== 'fb') check();
    draw(); const c = $('#cap'); if (c.style.display === 'block' && c._t) c.textContent = AL(c._t);
  });
  addEventListener('message', e => {
    if (e.source !== window.parent || (location.origin !== 'null' && e.origin !== location.origin)) return;
    const d = e.data; if (!d || typeof d !== 'object') return;
    if (d.m3d === 'tour' && READY) tour(); else if (d.m3d === 'stop') stopTour();
    else if (d.m3d === 'scene' && READY && SCN.includes(d.s)) { stopTour(); setScene(SCN.indexOf(d.s)); }
  });

  function init() {
    try {
      if (!window.THREE) throw new Error('three.js yuklanmadi');
      initThree(); bindUI(); upd1(); upd2(); upd3(); upd4(); set5(); upd6(); set7(); settle8();
      const want = SCN.indexOf(new URLSearchParams(location.search || '?' + location.hash.slice(1)).get('scene') || decodeURIComponent((location.hash || '').slice(1)));
      const i = want >= 0 ? want : 0, [t, r, th] = FR[i];
      CAM.t.copy(t); CAM.r = r * 1.8; CAM.th = th - .8; CAM.ph = .7; setScene(i);
    } catch (err) {
      console.error(err); const L = $('#loader'), xabar = () => { L.textContent = AL('3D modelni ishga tushirib bo‘lmadi. Brauzeringiz WebGL’ni qo‘llab-quvvatlashini tekshiring.'); }; L.removeAttribute('data-i'); xabar(); addEventListener('f8:lang', xabar); return;
    }
    $('#loader').style.opacity = 0; setTimeout(() => { const l = $('#loader'); if (l) l.remove(); }, 900);
    last = performance.now() / 1000; animate(); READY = true;
    addEventListener('hashchange', () => { const i = SCN.indexOf(decodeURIComponent(location.hash.slice(1))); if (i >= 0) setScene(i); });
    if (window.parent !== window) try { window.parent.postMessage({ m3d: 'ready' }, location.origin === 'null' ? '*' : location.origin); } catch (e) { }
  }
  (window.F8I ? F8I.ready : Promise.resolve()).then(init);
})();
