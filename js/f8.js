/* Fizika 8 — umumiy til va ovoz moduli (barcha sahifalar va 3D model oynalari uchun bitta).
   1) Til: UZ / RU / EN. Sahifa matni i18n/<sahifa>.<til>.json dan, skript matnlari i18n/ui.<til>.json dan olinadi.
      Til almashganda sahifa qayta yuklanmaydi: javoblar, kiritilgan matnlar va o'qilayotgan joy saqlanadi.
      Til localStorage («f8-lang») da va ?lang=ru havolasida saqlanadi; 3D oynalarga postMessage bilan uzatiladi.
   2) Ovoz: joriy tildagi qurilma ovozi (speechSynthesis); u bo'lmasa — tushunarli xabar. Formula so'z bilan o'qiladi.
      Boshqa til ovozi bilan o'qilmaydi.
   3) Pleyer: Tinglash / Слушать / Listen — play, pauza, to'xtatish, oldingi/keyingi xatboshi, tezlik 0,75–1,5×,
      vaqt, o'qilayotgan xatboshi ajratiladi, bosilgan xatboshidan boshlanadi. Bir vaqtda faqat bitta ovoz. */
(() => {
  'use strict';
  const D = document, H = D.documentElement, W = window;
  const $ = (s, r = D) => r.querySelector(s), $$ = (s, r = D) => [...r.querySelectorAll(s)];
  const LANGS = ['uz', 'ru', 'en'], HTML_LANG = { uz: 'uz-Latn', ru: 'ru', en: 'en' }, BCP = { uz: 'uz', ru: 'ru', en: 'en' };
  const PAGE = (location.pathname.split('/').pop() || 'index.html').replace(/\.html?$/i, '') || 'index';
  const VER = (($('script[src*="js/f8.js"]') || {}).src || '').match(/v=(\w+)/)?.[1] || '';
  const q = u => u + (VER ? '?v=' + VER : '');
  const store = { get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } } };
  const reduced = () => W.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  let LANG = LANGS.includes(H.dataset.lang) ? H.dataset.lang : 'uz';
  const AL = W.YAF_ALIF || { toNew: s => s, toOld: s => s };
  // Alifbo: standart — amaldagi lotin (o‘, g‘, sh, ch); «Öş» tugmasi yangi alifboga o'tkazadi. Teg va formulalarga tegilmaydi.
  const conv = s => { s = String(s); return LANG === 'uz' && H.classList.contains('alif-new') ? s.split(/(<[^>]+>|\\\([\s\S]*?\\\)|\$\$[\s\S]*?\$\$|&\w+;)/).map((x, i) => (i % 2 ? x : AL.toNew(x))).join('') : s; };

  const fnv = s => { let h = 0x811c9dc5; for (const b of new TextEncoder().encode(s)) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
  const jcache = {};
  const getJSON = u => jcache[u] || (jcache[u] = fetch(q(u), { cache: 'no-cache' }).then(r => (r.ok ? r.json() : null)).catch(() => null));

  /* ================= Skript matnlari (ui) ================= */
  // Sonlar: «7,3», «10 000», «−2» → {#}; matnli o'rinlar: {*}. Tarjimada {1}, {2}… — tartib raqami bilan.
  const NUM = /[-−]?\d{1,3}(?:[  ]\d{3})+(?:[.,]\d+)?|[-−]?\d+(?:[.,]\d+)?/g;
  let UI = { exact: new Map(), pats: [] };
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  function compile(uz, tr) {
    const parts = uz.split(/(\{#\}|\{\*\})/);
    const re = new RegExp('^' + parts.map(p => (p === '{#}' ? '(' + NUM.source + ')' : p === '{*}' ? '([\\s\\S]+?)' : esc(p))).join('') + '$');
    return { re, tr, kinds: parts.filter(p => p === '{#}' || p === '{*}') };
  }
  function numFmt(s, lang = LANG) {
    s = String(s);
    return lang === 'en' ? s.replace(/(\d),(\d)/g, '$1.$2') : s.replace(/(\d)\.(\d)/g, '$1,$2');
  }
  function fill(tr, caps, kinds) {
    let i = 0;
    const val = (n) => { const c = caps[n], k = kinds[n]; return c == null ? '' : k === '{#}' ? numFmt(c) : t(c); };
    return tr.replace(/\{(\d+)\}|\{#\}|\{\*\}/g, (m, n) => val(n ? +n - 1 : i++));
  }
  const MISSING = new Set();
  let DONE = new Set(); // shu tildagi tayyor matnlar: qayta tarjima qilinmaydi, «yetishmaydi» deb sanalmaydi
  function t(s) {
    s = String(s ?? '');
    if (LANG === 'uz' || !s.trim()) return conv(s);
    const ex = UI.exact.get(s); if (ex != null) return ex;
    const nums = []; const s2 = s.replace(NUM, m => { nums.push(m); return '{#}'; });
    if (nums.length) { const e2 = UI.exact.get(s2); if (e2 != null) { let i = 0; return e2.replace(/\{(\d+)\}|\{#\}/g, (m, n) => numFmt(nums[n ? +n - 1 : i++])); } }
    for (const p of UI.pats) { const m = s.match(p.re); if (m) return fill(p.tr, m.slice(1), p.kinds); }
    if (!DONE.has(s.trim()) && /[^\W\d_]{3,}/.test(s.replace(/<[^>]+>/g, ''))) MISSING.add(s);
    return s;
  }
  async function loadUI(lang) {
    if (lang === 'uz') { UI = { exact: new Map(), pats: [] }; return; }
    const [uz, tr] = await Promise.all([getJSON('i18n/ui.uz.json'), getJSON(`i18n/ui.${lang}.json`)]);
    const ex = new Map(), pats = [];
    if (uz && tr) for (const k in uz) {
      const v = tr[k]; if (v == null) continue;
      if (/\{[#*]\}/.test(uz[k])) { if (/\{\*\}/.test(uz[k])) pats.push(compile(uz[k], v)); else ex.set(uz[k], v); }
      else ex.set(uz[k], v);
    }
    UI = { exact: ex, pats };
    ex.forEach(v => DONE.add(v.trim()));
    MISSING.clear(); // lug‘at yuklanguncha chaqirilganlar hisobga olinmaydi
  }

  /* ================= Sahifa matni ================= */
  const ORIG = new Map(), ORIGA = new Map();
  function capture(root = D) {
    $$('[data-i]', root).forEach(el => { if (!ORIG.has(el)) ORIG.set(el, el.tagName === 'TITLE' ? el.textContent : el.innerHTML); });
    $$('[data-ia]', root).forEach(el => {
      if (ORIGA.has(el)) return;
      const o = {}; el.dataset.ia.split(' ').forEach(p => { const [a] = p.split(':'); o[a] = el.getAttribute(a); }); ORIGA.set(el, o);
    });
  }
  const MATH = { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\(', right: '\\)', display: false }], throwOnError: false };
  function renderMath(el) { if (W.renderMathInElement && /\\\(|\$\$/.test(el.innerHTML)) try { renderMathInElement(el, MATH); } catch (e) { } }
  let PDICT = {}, coverage = 1;
  function applyPage(dict) {
    let n = 0, hit = 0;
    ORIG.forEach((uz, el) => {
      const k = el.dataset.i; n++;
      let v = LANG === 'uz' ? conv(uz) : dict[k];
      if (v == null) v = uz; else hit++;
      if (el.tagName === 'TITLE') { if (el.textContent !== v) el.textContent = v; return; }
      if (el._f8 === v || (el._f8 === undefined && v === uz)) return;
      el.innerHTML = v; el._f8 = v; renderMath(el);
    });
    ORIGA.forEach((o, el) => el.dataset.ia.split(' ').forEach(p => {
      const [a, k] = p.split(':'); const v = LANG === 'uz' ? conv(o[a]) : (dict[k] ?? o[a]);
      if (el.getAttribute(a) !== v) el.setAttribute(a, v);
    }));
    coverage = n ? hit / n : 1;
  }
  function notice() {
    let b = $('.f8-notice');
    const need = LANG !== 'uz' && coverage < 0.95 && $('main');
    if (!need) { if (b) b.hidden = true; return; }
    if (!b) { b = D.createElement('div'); b.className = 'f8-notice'; b.setAttribute('role', 'status'); $('main').prepend(b); }
    b.hidden = false;
    b.textContent = t('Bu sahifa hali to‘liq tarjima qilinmagan: tarjima qilinmagan qismlar o‘zbekcha ko‘rsatiladi.');
  }

  function setAlif(on) {
    H.classList.toggle('alif-new', on); store.set('f8-alif', on ? 'new' : 'old'); alifBtn(); if (LANG !== 'uz') return;
    applyPage(PDICT); W.dispatchEvent(new CustomEvent('f8:lang', { detail: LANG })); V.label();
    $$('iframe').forEach(f => { try { f.contentWindow && f.contentWindow.postMessage({ f8alif: on }, ORIGIN); } catch (e) { } });
  }
  const alifBtn = () => $$('[data-alif]').forEach(b => { b.setAttribute('aria-pressed', String(H.classList.contains('alif-new'))); b.hidden = LANG !== 'uz'; });

  /* ================= Tilni almashtirish ================= */
  function setButtons() {
    $$('.lang-switch button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === LANG))); alifBtn();
  }
  async function setLang(lang, opts = {}) {
    if (!LANGS.includes(lang)) lang = 'uz';
    const changed = lang !== LANG; LANG = lang;
    H.dataset.lang = lang; H.lang = HTML_LANG[lang]; store.set('f8-lang', lang);
    const u = new URL(location.href);
    if (u.searchParams.has('lang') || opts.url) { if (lang === 'uz') u.searchParams.delete('lang'); else u.searchParams.set('lang', lang); history.replaceState(history.state, '', u); }
    setButtons();
    if (changed || opts.first) V.onLang();
    const [, dict] = await Promise.all([loadUI(lang), lang === 'uz' ? null : getJSON(`i18n/${PAGE}.${lang}.json`)]);
    if (lang !== LANG) return;
    PDICT = dict || {};
    DONE = new Set(Object.values(PDICT).map(v => String(v).trim())); UI.exact.forEach(v => DONE.add(v.trim()));
    applyPage(PDICT);
    notice();
    H.classList.remove('i18n-wait');
    $$('iframe').forEach(f => { try { f.contentWindow && f.contentWindow.postMessage({ f8lang: lang }, ORIGIN); } catch (e) { } });
    if (changed || opts.first) W.dispatchEvent(new CustomEvent('f8:lang', { detail: lang }));
    V.label();
  }
  const ORIGIN = location.origin === 'null' ? '*' : location.origin;

  /* ================= Ovoz ================= */
  const ICON = {
    prev: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 5h2v14H6zM20 5v14L9 12z"/></svg>',
    next: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16 5h2v14h-2zM4 5v14l11-7z"/></svg>',
    play: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',
    pause: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>',
    stop: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="2"/></svg>',
  };
  const RATES = [0.75, 1, 1.25, 1.5];
  const synth = W.speechSynthesis;
  // Formulani tabiiy o'qish: KaTeX annotatsiyasidagi TeX so'zga aylantiriladi
  const SPW = {
    uz: { eq: ' teng ', mul: ' ko‘paytirilgan ', frac: (a, b) => ` ${a} bo‘lingan ${b} `, sq: ' kvadrat ', cu: ' kub ', pow: ' daraja ', minus: ' minus ', plus: ' plyus ', ap: ' taxminan ' },
    ru: { eq: ' равно ', mul: ' умножить на ', frac: (a, b) => ` ${a} делить на ${b} `, sq: ' в квадрате ', cu: ' в кубе ', pow: ' в степени ', minus: ' минус ', plus: ' плюс ', ap: ' примерно ' },
    en: { eq: ' equals ', mul: ' times ', frac: (a, b) => ` ${a} over ${b} `, sq: ' squared ', cu: ' cubed ', pow: ' to the power ', minus: ' minus ', plus: ' plus ', ap: ' approximately ' },
  };
  function sayTex(x) {
    const w = SPW[LANG] || SPW.uz; let p;
    x = x.replace(/\\text\{([^{}]*)\}/g, ' $1 ').replace(/\{,\}/g, ',').replace(/\\[,;! ]/g, ' ');
    do {
      p = x;
      x = x.replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, (m, a, b) => w.frac(a, b)).replace(/_\{([^{}]*)\}/g, ' $1 ').replace(/\^\{?2\}?(?!\d)/g, w.sq).replace(/\^\{?3\}?(?!\d)/g, w.cu)
        .replace(/\^\{([^{}]*)\}/g, (m, a) => w.pow + a.replace('-', w.minus));
    } while (x !== p);
    return x.replace(/\\(cdot|times)/g, w.mul).replace(/\\approx/g, w.ap).replace(/\\rho/g, ' ro ').replace(/\\(var)?epsilon|ε/g, ' epsilon ').replace(/\\eta/g, ' eta ').replace(/\\Omega|Ω/g, ' om ').replace(/\\Delta/g, ' delta ')
      .replace(/\\[a-zA-Z]+/g, ' ').replace(/=/g, w.eq).replace(/\+/g, w.plus).replace(/(^|\s)[-−](?=\s|\w)/g, w.minus).replace(/[{}_^\\|&]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function speakable(el) {
    const c = el.cloneNode(true); $$('button,textarea,select,input,[hidden]', c).forEach(x => x.replaceWith(' '));
    $$('.katex', c).forEach(k => { const a = $('annotation', k); k.replaceWith(' ' + sayTex(a ? a.textContent : k.textContent) + ' '); });
    const s = c.textContent.replace(/→/g, ', ').replace(/\s+/g, ' ').trim(); return LANG === 'uz' ? AL.toOld(s) : s;
  }
  const V = {
    blocks: [], i: 0, state: 'idle', audio: null, bar: null, chip: null, sid: 0, rate: +(store.get('f8-rate') || 1) || 1,
    audioEl() { if (!this.audio) { this.audio = new Audio(); this.audio.preload = 'none'; this.audio.addEventListener('timeupdate', () => this.time()); } return this.audio; },
    collect() { this.blocks = $$('[data-v]'); return this.blocks; },
    readable(el) {
      if (el.closest('details:not([open])') && !el.closest('summary')) return false;
      const h = el.closest('[hidden]'); if (h && !(h.matches('.step-pane') && !h.parentElement.closest('[hidden]'))) return false;
      if (!el.closest('.step-pane[hidden]') && el.getClientRects().length === 0) return false;
      return true;
    },
    // Boshqa barcha ovozlarni (shu oynada va boshqa oynalarda) to'xtatadi
    exclusive() { this.halt(); try { if (W.parent !== W) W.parent.postMessage({ f8v: 'start' }, ORIGIN); $$('iframe').forEach(f => f.contentWindow && f.contentWindow.postMessage({ f8v: 'stop' }, ORIGIN)); } catch (e) { } },
    halt() { this.sid++; if (this.audio) this.audio.pause(); if (synth) synth.cancel(); },
    // Bitta matnni o'qiydi: avval MP3, bo'lmasa o'sha tildagi qurilma ovozi. Natija: 'end' | 'stop' | 'none'
    async speak(id, fallbackText, page = PAGE) {
      const sid = this.sid, lang = LANG;
      return this.synthSay(fallbackText, sid, lang);
    },
    voiceFor(lang) {
      const vs = synth ? synth.getVoices() : [];
      return vs.filter(v => v.lang.toLowerCase().replace('_', '-').split('-')[0] === BCP[lang]).sort((a, b) => (/Natural|Neural|Online/i.test(b.name) - /Natural|Neural|Online/i.test(a.name)))[0] || null;
    },
    async synthSay(text, sid, lang) {
      if (!text) return 'none';
      if (synth && !synth.getVoices().length) await new Promise(r => { const h = () => r(); synth.addEventListener('voiceschanged', h, { once: true }); setTimeout(r, 1200); });
      const v = this.voiceFor(lang);
      if (!v) { if (this._warn !== lang) { this._warn = lang; this.msg(t('Qurilmangizda shu tildagi ovoz topilmadi. Matnni o‘qib chiqing yoki sahifani shu tildagi ovozi bor brauzerda (masalan, Microsoft Edge) oching.')); } return 'none'; }
      return new Promise(res => {
        const u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = this.rate;
        const guard = setTimeout(() => res('end'), 20000 + text.length * 150);
        const chk = setInterval(() => { if (sid !== this.sid) { clearInterval(chk); clearTimeout(guard); synth.cancel(); res('stop'); } }, 150);
        u.onend = u.onerror = () => { clearInterval(chk); clearTimeout(guard); res('end'); };
        synth.speak(u);
      });
    },
    msg(s) {
      let tEl = $('.yaf-toast'); if (!tEl) { tEl = D.createElement('div'); tEl.className = 'yaf-toast'; tEl.setAttribute('role', 'status'); D.body.appendChild(tEl); }
      tEl.textContent = s; tEl.hidden = false; clearTimeout(tEl._h); tEl._h = setTimeout(() => { tEl.hidden = true; }, 8000);
    },
    // ---------- Sahifa pleyeri ----------
    ensureBar() {
      if (this.bar) return this.bar;
      const b = D.createElement('div'); b.className = 'yaf-player f8-player'; b.setAttribute('role', 'region'); b.hidden = true;
      b.innerHTML = `<button type="button" data-p="prev">${ICON.prev}</button><button type="button" data-p="toggle" class="main">${ICON.play}</button>`
        + `<button type="button" data-p="next">${ICON.next}</button><button type="button" data-p="stop">${ICON.stop}</button>`
        + `<label class="rate"><span class="sr"></span><select data-p="rate">${RATES.map(r => `<option value="${r}">${numFmt(String(r).replace('.', ','))}×</option>`).join('')}</select></label>`
        + `<span class="info"><b class="pos" aria-live="off"></b><span class="tm"></span><span class="hint"></span></span>`;
      b.addEventListener('click', e => {
        const k = e.target.closest('button[data-p]')?.dataset.p; if (!k) return;
        if (k === 'toggle') this.state === 'playing' ? this.pause() : this.play();
        else if (k === 'prev') this.jump(this.i - 1, -1);
        else if (k === 'next') this.jump(this.i + 1, 1);
        else if (k === 'stop') this.stop();
      });
      const sel = $('select', b); sel.value = String(this.rate);
      sel.addEventListener('change', () => { this.rate = +sel.value; store.set('f8-rate', this.rate); if (this.audio) this.audio.playbackRate = this.rate; });
      D.body.appendChild(b); this.bar = b; this.label(); return b;
    },
    label() {
      const b = this.bar;
      const L = [['prev', 'Oldingi xatboshi'], ['next', 'Keyingi xatboshi'], ['stop', 'To‘xtatish'], ['toggle', this.state === 'playing' ? 'Pauza' : 'Tinglash']];
      if (b) {
        b.setAttribute('aria-label', t('Ovozli o‘qish boshqaruvi'));
        L.forEach(([k, s]) => { const e = $(`[data-p="${k}"]`, b); e.title = t(s); e.setAttribute('aria-label', t(s)); });
        $('.rate .sr', b).textContent = t('Tezlik'); $('select', b).setAttribute('aria-label', t('O‘qish tezligi'));
        $('.hint', b).textContent = t('Qurilmangizning sintetik ovozi. Istalgan xatboshini bosing, o‘sha joydan o‘qiladi.');
        $$('option', b).forEach(o => { o.textContent = numFmt(String(o.value).replace('.', ',')) + '×'; });
      }
      $$('[data-f8-listen]').forEach(btn => {
        const sp = $('span', btn); if (sp) sp.textContent = t(this.state === 'playing' ? 'Pauza' : this.state === 'paused' ? 'Davom etish' : 'Tinglash');
        btn.setAttribute('aria-label', t(this.state === 'playing' ? 'Pauza' : 'Mavzuni ovozli tinglash'));
        btn.classList.toggle('on', this.state === 'playing');
      });
      if (this.chip) $('span', this.chip).textContent = t('Shu yerdan o‘qish');
    },
    fmtT(s) { s = Math.max(0, Math.round(s || 0)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; },
    time() { if (!this.bar) return; const a = this.audio; $('.tm', this.bar).textContent = a && a.src && isFinite(a.duration) ? `${this.fmtT(a.currentTime)} / ${this.fmtT(a.duration)}` : ''; },
    update() {
      const b = this.ensureBar(); b.hidden = this.state === 'idle';
      $('[data-p="toggle"]', b).innerHTML = this.state === 'playing' ? ICON.pause : ICON.play;
      $('.pos', b).textContent = this.blocks.length ? `${Math.min(this.i + 1, this.blocks.length)} / ${this.blocks.length}` : '';
      D.body.classList.toggle('has-player', this.state !== 'idle'); this.label(); this.time();
    },
    mark(el) {
      $$('.reading').forEach(e => e.classList.remove('reading'));
      if (!el) return;
      const pane = el.closest('.step-pane[hidden]');
      if (pane) { const tab = D.getElementById(pane.getAttribute('aria-labelledby')); if (tab) tab.click(); }
      el.classList.add('reading'); el.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'center' });
    },
    next(from, dir = 1) { let i = from; while (i >= 0 && i < this.blocks.length && !this.readable(this.blocks[i])) i += dir; return i; },
    async play() {
      if (!this.blocks.length) this.collect();
      if (!this.blocks.length) return;
      this.exclusive(); const sid = this.sid;
      this.i = this.next(Math.max(0, Math.min(this.i, this.blocks.length - 1)));
      this.state = 'playing'; this.update();
      while (this.i >= 0 && this.i < this.blocks.length) {
        if (sid !== this.sid) return;
        const el = this.blocks[this.i]; this.mark(el); this.update();
        const r = await this.speak(el.dataset.v, speakable(el));
        if (sid !== this.sid) return;
        if (r === 'none') { this.pause(); return; }
        if (r === 'err') { this.pause(); return; }
        await new Promise(res => setTimeout(res, 250));
        if (sid !== this.sid) return;
        this.i = this.next(this.i + 1);
      }
      this.stop();
    },
    pause() { this.halt(); this.state = 'paused'; this.update(); },
    stop() { this.halt(); this.state = 'idle'; this.i = 0; this.mark(null); this.update(); },
    jump(i, dir = 1) {
      if (!this.blocks.length) this.collect();
      const j = this.next(Math.max(0, Math.min(i, this.blocks.length - 1)), dir); if (j < 0 || j >= this.blocks.length) return;
      this.i = j;
      if (this.state === 'playing') this.play(); else { this.state = 'paused'; this.mark(this.blocks[j]); this.update(); }
    },
    // til almashsa: joriy ovoz to'xtaydi, o'sha xatboshi yangi tilda boshlashga tayyor turadi
    onLang() { if (this.state === 'playing') { this.halt(); this.state = 'paused'; } this.update(); },
    init() {
      $$('[data-f8-listen]').forEach(btn => btn.addEventListener('click', () => {
        if (this.state === 'playing') this.pause(); else { if (this.state === 'idle') { this.collect(); this.i = 0; } this.play(); }
      }));
      if (!$('[data-v]')) return;
      const chip = D.createElement('button'); chip.type = 'button'; chip.className = 'yaf-here'; chip.hidden = true;
      chip.innerHTML = `${ICON.play}<span></span>`; D.body.appendChild(chip); this.chip = chip; this.label();
      let target = null;
      D.addEventListener('click', e => {
        if (e.target.closest('.yaf-here,.yaf-player')) return;
        chip.hidden = true;
        if (e.target.closest('a,button,input,select,label,summary,textarea,canvas,iframe,[role=tab],.v3')) return;
        if (String(W.getSelection?.() || '').length > 2) return;
        const el = e.target.closest('[data-v]'); if (!el) return;
        target = el;
        if (this.state !== 'idle') { this.collect(); this.jump(this.blocks.indexOf(el)); return; }
        const r = el.getBoundingClientRect();
        chip.style.top = `${W.scrollY + r.top - 40}px`;
        chip.style.left = `${Math.max(8, Math.min(W.scrollX + r.left, W.scrollX + H.clientWidth - 200))}px`;
        chip.hidden = false;
      });
      chip.addEventListener('click', () => { chip.hidden = true; if (!target) return; this.collect(); this.i = this.blocks.indexOf(target); this.play(); });
      W.addEventListener('keydown', e => { if (e.key === 'Escape' && this.state !== 'idle') this.stop(); });
    },
  };
  W.addEventListener('message', e => {
    if (location.origin !== 'null' && e.origin !== location.origin) return;
    const d = e.data; if (!d || typeof d !== 'object') return;
    if (d.f8v === 'stop') { V.halt(); if (V.state === 'playing') { V.state = 'paused'; V.update(); } W.dispatchEvent(new Event('f8:voice')); }
    if (d.f8v === 'start' && e.source !== W) { V.halt(); if (V.state === 'playing') { V.state = 'paused'; V.update(); } $$('iframe').forEach(f => { if (f.contentWindow !== e.source) try { f.contentWindow.postMessage({ f8v: 'stop' }, ORIGIN); } catch (x) { } }); }
    if (typeof d.f8alif === 'boolean' && W.parent !== W && e.source === W.parent) setAlif(d.f8alif);
    if (d.f8lang && LANGS.includes(d.f8lang) && d.f8lang !== LANG) setLang(d.f8lang);
  });
  W.addEventListener('pagehide', () => V.halt());

  /* ================= Ochiq API ================= */
  let readyRes; const ready = new Promise(r => { readyRes = r; });
  W.F8I = {
    t, fnv, numFmt, ready, get lang() { return LANG; }, setLang, missing: MISSING, page: PAGE, capture: el => { capture(el); applyPage(PDICT); },
    // birliklar: RU da см, мл, м …; UZ va EN da cm, ml, m
    unit: u => t(u),
  };
  W.F8V = {
    // 3D namoyish uchun: uz — o'zbekcha manba matni (kalit shundan), page — audio qaysi sahifada
    say: (uz, page = PAGE) => { V.exclusive(); const s = LANG === 'uz' ? uz : t(uz); return V.speak('v' + fnv(uz), s.replace(/<[^>]+>/g, ''), page); },
    stop: () => V.halt(), player: V,
  };
  // alifbo.js dagi A() endi tarjimani ham qiladi (eski chaqiruvlar o'zgarmaydi)
  if (W.YAF_ALIF) W.YAF_ALIF.A = s => t(s);

  $$('.lang-switch button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang !== LANG) setLang(b.dataset.lang); }));
  $$('[data-alif]').forEach(b => b.addEventListener('click', () => setAlif(!H.classList.contains('alif-new'))));
  const start = () => { capture(); V.init(); setLang(LANG, { first: true }).then(() => readyRes(LANG)); };
  setTimeout(() => H.classList.remove('i18n-wait'), 2500);
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', start); else start();
})();
