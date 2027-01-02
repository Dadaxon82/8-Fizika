/* Fizika 8 — umumiy sahifa skripti
   Kun/tun rejimi, menyu, formulalar, mundarija, nusxa olish. Til va ovoz: js/f8.js. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const AL = window.YAF_ALIF || { A: s => s, toOld: s => s, toNew: s => s };
  const A = AL.A;
  const html = document.documentElement;
  // «Harakatni kamaytirish» (prefers-reduced-motion) yoqilgan bo'lsa, sahifa sakramasdan aylantiriladi
  const SMOOTH = () => (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth');

  /* ---------- Menyu (mobil) ---------- */
  const btn = $('.menu-toggle'), nav = $('.nav-links');
  btn?.addEventListener('click', () => { const o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', String(o)); btn.textContent = o ? '✕' : '☰'; });
  $$('.nav-links a').forEach(a => a.addEventListener('click', () => { nav?.classList.remove('open'); if (btn) { btn.textContent = '☰'; btn.setAttribute('aria-expanded', 'false'); } }));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav?.classList.contains('open')) { nav.classList.remove('open'); if (btn) { btn.textContent = '☰'; btn.setAttribute('aria-expanded', 'false'); btn.focus(); } } });

  /* ---------- Keng jadval klaviatura bilan ham surilsin (Safari surish maydoniga o‘zi fokus bermaydi) ---------- */
  if ('ResizeObserver' in window) {
    const ro = new ResizeObserver(es => es.forEach(({ target }) => { const e = target.closest('.tw'); e.scrollWidth > e.clientWidth + 1 && !$('a,button,input,select,textarea', e) ? e.tabIndex = 0 : e.removeAttribute('tabindex'); }));
    $$('.tw, .tw > table').forEach(e => ro.observe(e));
  }

  /* ---------- Kun / tun rejimi ---------- */
  $$('.theme-btn').forEach(b => b.addEventListener('click', () => {
    const t = html.dataset.theme === 'light' ? 'dark' : 'light';
    html.dataset.theme = t; try { localStorage.setItem('yaf-theme', t); } catch (e) { /* xotira yopiq */ }
    window.dispatchEvent(new Event('resize'));
  }));

  /* Til (UZ/RU/EN) va ovozli o'qish: js/f8.js */

  /* ---------- Formulalar (KaTeX) ---------- */
  const renderMath = () => {
    if (window.renderMathInElement) renderMathInElement(document.body, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\(', right: '\\)', display: false }], throwOnError: false });
    $$('.katex').forEach(k => { k.classList.add('notranslate'); k.setAttribute('translate', 'no'); });
    $$('pre.code').forEach(p => { p.classList.add('notranslate'); p.setAttribute('translate', 'no'); });
  };
  if (document.readyState === 'complete') renderMath(); else window.addEventListener('load', renderMath);

  /* ---------- Mundarija ---------- */
  const links = () => $$('.toc a'); // til almashganda havolalar qayta yaratiladi, shuning uchun har safar yangidan olinadi
  if (links().length && 'IntersectionObserver' in window) {
    let joriy = '';
    const belgila = () => links().forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + joriy));
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { joriy = e.target.id; belgila(); } }), { rootMargin: '-30% 0px -60% 0px' });
    links().forEach(a => { const el = document.getElementById(a.getAttribute('href').slice(1)); if (el) io.observe(el); });
    window.addEventListener('f8:lang', belgila);
  }

  /* ---------- Bo‘lim havolasi bilan ochilgan sahifa ----------
     Yuqoridagi rasm, formula va modellar keyinroq kattalashib, bo‘limni surib yuboradi: o‘quvchi o‘zi harakat qilguncha u joyida ushlab turiladi. */
  const bolim = /^#[\w.-]+$/.test(location.hash) && performance.getEntriesByType('navigation')[0]?.type === 'navigate' && document.getElementById(location.hash.slice(1));
  if (bolim && 'ResizeObserver' in window) {
    const ko = new ResizeObserver(() => bolim.scrollIntoView({ behavior: 'instant' })), qoy = () => ko.disconnect();
    ko.observe(document.body); ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach(x => addEventListener(x, qoy, { once: true, passive: true }));
    addEventListener('load', () => requestAnimationFrame(() => setTimeout(qoy, 4000))); // orqa fonda ochilgan varaqda ko‘ringandan keyin
  }

  /* ---------- Nusxa olish ---------- */
  $$('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const src = document.getElementById(b.dataset.copy); const t = src?.innerText || '';
    const label = b.textContent;
    try { await navigator.clipboard.writeText(t); b.textContent = A('Nusxalandi ✓'); } catch { b.textContent = A('Qo‘lda belgilang'); }
    setTimeout(() => { b.textContent = label; }, 1800);
  }));

  /* ---------- Qidiruv filtri ---------- */
  $$('input[data-filter]').forEach(inp => inp.addEventListener('input', () => {
    const norm = s => AL.toOld(s).toLowerCase();
    const v = norm(inp.value.trim()); let n = 0;
    $$(inp.dataset.filter).forEach(el => { const hit = !v || norm(el.textContent).includes(v); el.hidden = !hit; if (hit) n++; });
    const c = document.getElementById(inp.dataset.count || ''); if (c) c.textContent = A(`${n} ta natija`);
  }));

})();
