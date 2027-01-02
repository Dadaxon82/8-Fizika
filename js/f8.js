/* Fizika 8 — umumiy til va ovoz moduli (barcha sahifalar va 3D model oynalari uchun bitta).
   1) Til: UZ / RU / EN. Sahifa va skript matnlari js/til/<sahifa>.js dagi F8LUGAT dan olinadi.
      Til almashganda sahifa qayta yuklanmaydi: javoblar, kiritilgan matnlar va o'qilayotgan joy saqlanadi.
      Til tartibi: havoladagi yaroqli ?lang= → saqlangan tanlov («f8-til3») → uz; 3D oynalarga postMessage bilan uzatiladi.
   2) Ovoz: avval yozib olingan bayon (js/ovoz/<mavzu>.js xaritasidagi MP3 bo'lagi), u bo'lmasa joriy tildagi qurilma
      ovozi (speechSynthesis), u ham bo'lmasa tushunarli xabar. Boshqa til ovozi bilan o'qilmaydi.
      Til almashsa, eski ovoz darhol to'xtaydi: faol bayon o'sha xatboshi boshidan yangi tilda davom etadi, pauzadagisi pauzada qoladi.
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
  // Uch tilli sahifada tartib: havoladagi yaroqli ?lang= → saqlangan tanlov → <html data-lang>. Xotira yopiq bo'lsa ham ishlaydi.
  // Brauzerning «orqaga/oldinga» tugmasi bilan qaytilganda esa saqlangan (yangiroq) tanlov eski havoladagi qiymatdan ustun turadi.
  const TIL3 = () => (W.F8LUGAT ? store.get('f8-til3') : null);
  const QAYTDI = (performance.getEntriesByType?.('navigation')[0] || {}).type === 'back_forward';
  // data-tanlov: modul yuklanguncha bosilgan til tugmasi (bosh qismdagi kichik skript yozib qo'yadi)
  let LANG = [H.dataset.tanlov, QAYTDI && TIL3(), W.F8LUGAT && new URLSearchParams(location.search).get('lang'), TIL3(), H.dataset.lang].find(l => LANGS.includes(l)) || 'uz';
  const AL = W.YAF_ALIF || { toNew: s => s, toOld: s => s };
  const conv = s => String(s);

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
  // Modulning o'z xabarlari: sahifa lug'atida bo'lmasa ham tanlangan tilda chiqadi
  const OZIM = {
    ru: {
      // ko‘p sahifada chiqadigan belgi va birlik nomlari
      '✓ Bajarilgan': '✓ Выполнено',
      '… Boshlangan': '… Начато',
      '✗ qayta': '✗ ещё раз',
      'harorat (K)': 'температура (К)',
      'chastota (Hz, ayl/s)': 'частота (Гц, об/с)',
      'bosim (Pa, kPa)': 'давление (Па, кПа)',
      'solishtirma issiqlik sig‘imi (J/(kg·°C))': 'удельная теплоёмкость (Дж/(кг·°C))',
      'issiqlik sig‘imi (J/°C)': 'теплоёмкость (Дж/°C)',
      'issiqlik o‘tkazuvchanlik (W/(m·K))': 'теплопроводность (Вт/(м·К))',
      'issiqlik qarshiligi (m²·K/W)': 'тепловое сопротивление (м²·К/Вт)',
      'solishtirma issiqlik (J/kg)': 'удельная теплота (Дж/кг)',
      'kengayish koeffitsiyenti (1/°C)': 'коэффициент расширения (1/°C)',
      'Yozib olingan ovoz. Istalgan xatboshini bosing, o‘sha joydan o‘qiladi.': 'Записанный голос. Нажмите на любой абзац, чтение начнётся с него.',
      'Internet aloqasi yo‘q, bu qismning ovozi esa oldin yuklanmagan. Aloqa tiklangach, «Davom etish» tugmasini bosing.': 'Нет подключения к интернету, а озвучка этой части ещё не загружалась. Когда связь восстановится, нажмите «Продолжить».',
      'Ovoz yozuvi yuklanmadi. «Davom etish» tugmasini bosib, qayta urinib ko‘ring.': 'Запись не загрузилась. Нажмите «Продолжить», чтобы попробовать ещё раз.',
      'Brauzer ovozni o‘zi boshlamadi. «Davom etish» tugmasini bosing.': 'Браузер не запустил звук автоматически. Нажмите «Продолжить».',
      'Qurilma ovozi uzilib qoldi. «Davom etish» tugmasini bosib, qayta urinib ko‘ring.': 'Голос устройства прервался. Нажмите «Продолжить», чтобы попробовать ещё раз.',
      'Qurilmangizda shu tildagi ovoz topilmadi. Matnni o‘qib chiqing yoki sahifani shu tildagi ovozi bor brauzerda (masalan, Microsoft Edge) oching.': 'На устройстве нет голоса для этого языка. Прочитайте текст сами или откройте страницу в браузере, где такой голос есть (например, Microsoft Edge).',
      'To‘xtatish': 'Остановить',
      'Internet aloqasi yo‘q, bu qismning ovozi esa oldin yuklanmagan. Izoh matni ko‘rinib turadi; aloqa tiklangach, qayta tinglang.': 'Нет подключения к интернету, а озвучка этой части ещё не загружалась. Текст пояснения остаётся на экране; когда связь восстановится, включите звук ещё раз.',
      'Ovoz yozuvi yuklanmadi. Izoh matni ko‘rinib turadi; birozdan keyin qayta tinglang.': 'Запись не загрузилась. Текст пояснения остаётся на экране; чуть позже включите звук ещё раз.',
    },
    en: {
      // ko‘p sahifada chiqadigan belgi va birlik nomlari
      '✓ Bajarilgan': '✓ Completed',
      '… Boshlangan': '… Started',
      '✗ qayta': '✗ try again',
      'harorat (K)': 'temperature (K)',
      'chastota (Hz, ayl/s)': 'frequency (Hz, rev/s)',
      'bosim (Pa, kPa)': 'pressure (Pa, kPa)',
      'solishtirma issiqlik sig‘imi (J/(kg·°C))': 'specific heat capacity (J/(kg·°C))',
      'issiqlik sig‘imi (J/°C)': 'heat capacity (J/°C)',
      'issiqlik o‘tkazuvchanlik (W/(m·K))': 'thermal conductivity (W/(m·K))',
      'issiqlik qarshiligi (m²·K/W)': 'thermal resistance (m²·K/W)',
      'solishtirma issiqlik (J/kg)': 'heat per kilogram (J/kg)',
      'kengayish koeffitsiyenti (1/°C)': 'expansion coefficient (1/°C)',
      'Yozib olingan ovoz. Istalgan xatboshini bosing, o‘sha joydan o‘qiladi.': 'Recorded voice. Click any paragraph to start reading from it.',
      'Internet aloqasi yo‘q, bu qismning ovozi esa oldin yuklanmagan. Aloqa tiklangach, «Davom etish» tugmasini bosing.': 'You are offline, and the audio for this part has not been downloaded yet. When the connection is back, press “Resume”.',
      'Ovoz yozuvi yuklanmadi. «Davom etish» tugmasini bosib, qayta urinib ko‘ring.': 'The recording did not load. Press “Resume” to try again.',
      'Brauzer ovozni o‘zi boshlamadi. «Davom etish» tugmasini bosing.': 'The browser did not start the sound by itself. Press “Resume”.',
      'Qurilma ovozi uzilib qoldi. «Davom etish» tugmasini bosib, qayta urinib ko‘ring.': 'The device voice stopped. Press “Resume” to try again.',
      'Qurilmangizda shu tildagi ovoz topilmadi. Matnni o‘qib chiqing yoki sahifani shu tildagi ovozi bor brauzerda (masalan, Microsoft Edge) oching.': 'Your device has no voice for this language. Read the text yourself or open the page in a browser that has one (for example, Microsoft Edge).',
      'To‘xtatish': 'Stop',
      'Internet aloqasi yo‘q, bu qismning ovozi esa oldin yuklanmagan. Izoh matni ko‘rinib turadi; aloqa tiklangach, qayta tinglang.': 'You are offline, and the audio for this part has not been downloaded yet. The caption stays on the screen; when the connection is back, play it again.',
      'Ovoz yozuvi yuklanmadi. Izoh matni ko‘rinib turadi; birozdan keyin qayta tinglang.': 'The recording did not load. The caption stays on the screen; play it again a little later.',
    },
  };
  // Lug'atda yo'q qisqa yozuvlar («I = 0,25 A», «0–300 lx», «q, nC»): ruscha sahifada birlik ham ruscha belgilanadi
  const BIRLIK = Object.fromEntries(('kg:кг mg:мг g:г km:км cm:см mm:мм μm:мкм nm:нм pm:пм m:м ml:мл l:л min:мин ms:мс μs:мкс s:с h:ч MWh:МВт·ч kWh:кВт·ч Wh:Вт·ч GJ:ГДж MJ:МДж kJ:кДж mJ:мДж J:Дж '
    + 'MW:МВт kW:кВт mW:мВт W:Вт MPa:МПа kPa:кПа hPa:гПа Pa:Па kN:кН mN:мН N:Н MV:МВ kV:кВ mV:мВ V:В mAh:мА·ч Ah:А·ч kA:кА mA:мА μA:мкА A:А MΩ:МОм kΩ:кОм mΩ:мОм Ω:Ом GHz:ГГц MHz:МГц kHz:кГц Hz:Гц '
    + 'mT:мТл μT:мкТл T:Тл mWb:мВб Wb:Вб mC:мКл μC:мкКл nC:нКл pC:пКл C:Кл lx:лк mol:моль K:К t:т').split(' ').map(x => x.split(':')));
  const BIRK = Object.keys(BIRLIK).sort((a, b) => b.length - a.length).join('|'), BIR1 = `(?:${BIRK})[²³]?`, BIR = `(?:1/\\(?)?${BIR1}(?:[·/]\\(?(?:${BIR1}|°C)\\)?)*`;
  const BIRS = new RegExp(`(?<=[\\d⁰-⁹²³¹)][ \u00a0\u202f])${BIR}(?=$|[\\s,.;:)!?–])|(?<=^[^,]+, )${BIR}$`, 'g'), BIRQ = new RegExp(`(?<!°)(?:${BIRK})`, 'g');
  const birlik = s => (LANG === 'ru' && !/^[A-D](?:, [A-D])+$/.test(s) ? s.replace(BIRS, u => u.replace(BIRQ, x => BIRLIK[x])) : s);
  const MISSING = new Set();
  let DONE = new Set(); // shu tildagi tayyor matnlar: qayta tarjima qilinmaydi, «yetishmaydi» deb sanalmaydi
  function t(s) {
    s = String(s ?? '');
    if (LANG === 'uz' || !s.trim()) return conv(s);
    const ex = UI.exact.get(s) ?? OZIM[LANG]?.[s]; if (ex != null) return ex;
    if (DONE.has(s.trim())) return s; // shu tildagi tayyor matn naqshga tushib buzilmaydi («2D view» → «2D: view»)
    const nums = []; const s2 = s.replace(NUM, m => { nums.push(m); return '{#}'; });
    if (nums.length) { const e2 = UI.exact.get(s2); if (e2 != null) { let i = 0; return e2.replace(/\{(\d+)\}|\{#\}/g, (m, n) => numFmt(nums[n ? +n - 1 : i++])); } }
    for (const p of UI.pats) { const m = s.match(p.re); if (m) return fill(p.tr, m.slice(1), p.kinds); }
    const sh = W.F8LUGAT && (W.F8LUGAT.sahifa[LANG] || {})[fnv(s)]; if (sh != null) return sh; // sahifada shu gapning o‘zi bor: tayyor tarjimasi olinadi
    if (/[^\W\d_]{3,}/.test(s.replace(/<[^>]+>/g, ''))) MISSING.add(s);
    return birlik(s);
  }
  async function loadUI(lang) {
    if (lang === 'uz') { UI = { exact: new Map(), pats: [] }; return; }
    const ich = W.F8LUGAT && W.F8LUGAT.ui[lang], [uz, tr] = ich ? [Object.fromEntries(Object.keys(ich).map(k => [k, k])), ich] : await Promise.all([getJSON('i18n/ui.uz.json'), getJSON(`i18n/ui.${lang}.json`)]);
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
  const ORIG = new Map(), ORIGA = new Map(), SONLAR = new Map(); // SONLAR: grafik va jadvaldagi kalitsiz sof sonlar
  function capture(root = D) {
    $$('[data-i]', root).forEach(el => { if (!ORIG.has(el)) ORIG.set(el, el.tagName === 'TITLE' ? el.textContent : el.innerHTML); });
    $$('[data-ia]', root).forEach(el => {
      if (ORIGA.has(el)) return;
      const o = {}; el.dataset.ia.split(' ').forEach(p => { const [a] = p.split(':'); o[a] = el.getAttribute(a); }); ORIGA.set(el, o);
    });
    $$('svg text, td, th', root).forEach(el => { const s = el.textContent; if (!SONLAR.has(el) && !el.firstElementChild && /\d,\d/.test(s) && !/\p{L}/u.test(s) && !el.closest('[data-i]')) SONLAR.set(el, s); });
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
    SONLAR.forEach((s, el) => { const v = LANG === 'en' ? numFmt(s) : s; if (el.textContent !== v) el.textContent = v; }); // inglizchada o'nli belgi — nuqta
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

  /* ================= Tilni almashtirish ================= */
  function setButtons() {
    $$('.lang-switch button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === LANG)));
  }
  let navbat = 0; // til ketma-ket tez bosilsa, faqat oxirgi tanlov yakunlanadi
  async function setLang(lang, opts = {}) {
    if (!LANGS.includes(lang)) lang = 'uz';
    const changed = lang !== LANG, me = ++navbat; LANG = lang;
    if (changed) W.dispatchEvent(new Event('f8:langoldi')); // laboratoriya va masala ovozi matn almashishini kutmay, shu zahoti to'xtaydi
    H.dataset.lang = lang; H.lang = HTML_LANG[lang]; store.set(W.F8LUGAT ? 'f8-til3' : 'f8-lang', lang);
    const u = new URL(location.href);
    if (u.searchParams.has('lang') || opts.url) { if (lang === 'uz') u.searchParams.delete('lang'); else u.searchParams.set('lang', lang); history.replaceState(history.state, '', u); }
    setButtons();
    if (changed || opts.first) V.onLang();
    const [, dict] = await Promise.all([loadUI(lang), lang === 'uz' ? null : W.F8LUGAT ? W.F8LUGAT.sahifa[lang] : getJSON(`i18n/${PAGE}.${lang}.json`)]);
    if (me !== navbat) return;
    PDICT = dict || {};
    DONE = new Set(Object.values(PDICT).map(v => String(v).trim())); UI.exact.forEach(v => DONE.add(v.trim()));
    applyPage(PDICT);
    notice();
    H.classList.remove('i18n-wait');
    $$('iframe').forEach(f => { try { f.contentWindow && f.contentWindow.postMessage({ f8lang: lang }, ORIGIN); } catch (e) { } });
    if (changed || opts.first) W.dispatchEvent(new CustomEvent('f8:lang', { detail: lang }));
    V.label();
    V.tilTayyor();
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
  // Formulani tabiiy o'qish: KaTeX annotatsiyasidagi TeX so'zga aylantiriladi. Kasr, ildiz, «demak» va yunon harflari ham aytiladi,
  // yonma-yon turgan kattaliklar alohida o'qiladi («2Dt» → «2 D t»). Hech bir amal indamay tashlab ketilmaydi
  const SPW = {
    uz: { eq: 'teng', mul: 'ko‘paytirilgan', fr: ' bo‘lingan ', un: 'surati: ', md: ', maxraji: ', sq: 'kvadrat', cu: 'kub', pow: a => ` ning ${a}-darajasi`, minus: 'minus', plus: 'plyus', ap: 'taxminan', kok: 'kvadrat ildiz ostida', imp: 'demak', le: 'kichik yoki teng', ge: 'katta yoki teng', sim: 'proporsional', lt: 'kichik', gt: 'katta', mod: a => `${a} moduli`, dots: 'va hokazo', tg: 'tangens',
      gr: { alpha: 'alfa', Delta: 'delta', eta: 'eta', lambda: 'lyambda', mu: 'mikro', Omega: 'om', phi: 'fi', pi: 'pi', rho: 'ro', tau: 'tau', epsilon: 'epsilon' } },
    ru: { eq: 'равно', mul: 'умножить на', fr: ' делить на ', un: 'числитель: ', md: ', знаменатель: ', sq: 'в квадрате', cu: 'в кубе', pow: a => ` в степени ${a}`, minus: 'минус', plus: 'плюс', ap: 'примерно равно', kok: 'квадратный корень из', imp: 'значит', le: 'меньше или равно', ge: 'больше или равно', sim: 'пропорционально', lt: 'меньше', gt: 'больше', mod: a => `модуль ${a}`, dots: 'и так далее', tg: 'тангенс',
      gr: { alpha: 'альфа', Delta: 'дельта', eta: 'эта', lambda: 'лямбда', mu: 'микро', Omega: 'ом', phi: 'фи', pi: 'пи', rho: 'ро', tau: 'тау', epsilon: 'эпсилон' } },
    en: { eq: 'equals', mul: 'times', fr: ' over ', un: 'numerator: ', md: ', denominator: ', sq: 'squared', cu: 'cubed', pow: a => ` to the power ${a}`, minus: 'minus', plus: 'plus', ap: 'is approximately', kok: 'the square root of', imp: 'so', le: 'is less than or equal to', ge: 'is greater than or equal to', sim: 'is proportional to', lt: 'is less than', gt: 'is greater than', mod: a => `the magnitude of ${a}`, dots: 'and so on', tg: 'tangent',
      gr: { alpha: 'alpha', Delta: 'delta', eta: 'eta', lambda: 'lambda', mu: 'micro', Omega: 'ohm', phi: 'phi', pi: 'pi', rho: 'rho', tau: 'tau', epsilon: 'epsilon' } },
  };
  function sayTex(x) {
    const w = SPW[LANG] || SPW.uz, saq = [], S = a => `\u0002${saq.push(a) - 1}\u0003`; let p; // saqlangan so'zlar harflarga ajratilmaydi
    x = x.replace(/\{\}/g, '').replace(/\\(?:text|mathrm|operatorname)\{([^{}]*)\}/g, (m, a) => ' ' + S(a === 'tg' ? w.tg : a) + ' ').replace(/_\{([^\W\d_][^\W\d_'’‘]+)\}/g, (m, a) => ' ' + S(a) + ' ')
      .replace(/(\d)\\[,;](?=\d{3})/g, '$1').replace(/\{([,.])\}/g, '$1').replace(/\^\{?\\circ\}?/g, '°').replace(/\\%/g, ' % ').replace(/\\[;! ,]/g, ' ').replace(/\\q?quad/g, ', ').replace(/\\(?:left|right)\b/g, '')
      .replace(/\\[a-zA-Z]+|[a-zA-Z]/g, m => m.length > 1 ? m + ' ' : ` ${m} `);
    // yig'indi yoki ko'paytma maxrajda bo'lsa, kasr ikki ma'noli eshitilmasligi uchun «surati …, maxraji …» deb o'qiladi
    const uzun = (a, m) => (m ? /[+−-]|\\cdot|\\times/ : /[+−-]/).test(a.trim().replace(/^[−-]/, ''));
    do {
      p = x;
      x = x.replace(/\\sqrt\s*\{([^{}]*)\}/g, (m, a) => ` ${S(w.kok)} ${a}, `)
        .replace(/\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}(?=(\s*\\cdot|\s*\\times)?)/g, (m, a, b, k) => uzun(a) || uzun(b, 1) ? ` ${S(w.un)}${a}${S(w.md)}${b}, ` : ` ${a}${S(w.fr)}${b}${k ? ',' : ''} `)
        .replace(/_\s*\{([^{}]*)\}/g, ' $1 ').replace(/\^\s*(?:\{\s*2\s*\}|2(?!\d))/g, ` ${S(w.sq)} `).replace(/\^\s*(?:\{\s*3\s*\}|3(?!\d))/g, ` ${S(w.cu)} `).replace(/\^\s*(?:\{([^{}]*)\}|(\w))/g, (m, a, b) => S(w.pow((a || b).trim().replace(/^[−-]\s*/, w.minus + ' '))) + ' ');
    } while (x !== p);
    const so = { cdot: w.mul, times: w.mul, approx: w.ap, Rightarrow: ', ' + w.imp + ', ', le: w.le, leq: w.le, ge: w.ge, geq: w.ge, sim: w.sim, propto: w.sim, dots: w.dots, ldots: w.dots };
    x = x.replace(/\|([^|]+)\|/g, (m, a) => ` ${S(w.mod(a.trim()))} `).replace(/\\(var)?([a-zA-Z]+)/g, (m, v, a) => ` ${S(so[a] || w.gr[a] || '')} `).replace(/ε/g, S(w.gr.epsilon)).replace(/Ω/g, S(w.gr.Omega))
      .replace(/\s*[/:]\s*/g, S(w.fr)).replace(/</g, ` ${S(w.lt)} `).replace(/>/g, ` ${S(w.gt)} `).replace(/=/g, ` ${S(w.eq)} `).replace(/≈/g, ` ${S(w.ap)} `).replace(/\+/g, ` ${S(w.plus)} `).replace(/(^|[^\d])[-−]|[-−](?=\s|\w)/g, (m, a) => `${a || ''} ${S(w.minus)} `).replace(/[{}_^\\|&]/g, ' ');
    do { p = x; x = x.replace(/\u0002(\d+)\u0003/g, (m, i) => saq[i]); } while (x !== p);
    return x.replace(/\s+/g, ' ').replace(/° C\b/g, '°C').replace(/(?: ,|, |,,)[, ]*/g, ', ').replace(/([(]) | ([)])/g, '$1$2').replace(/^[, ]+|[, ]+$/g, '');
  }
  function speakable(el) {
    const c = el.cloneNode(true), N = $$('*', c);
    // ekranda alohida turgan bo'laklar (bo'lim raqami, jadval katagi, kichik sarlavha, alohida formula) ovozda ham pauza bilan ajraladi
    $$('*', el).forEach((x, i) => { if (!x.closest('.katex,svg') && (x.tagName === 'BR' || getComputedStyle(x).display !== 'inline')) { N[i].before('\u0001'); N[i].after('\u0001'); } });
    $$('button,textarea,select,input,[hidden]', c).forEach(x => x.replaceWith(' '));
    $$('.katex', c).forEach(k => { const a = $('annotation', k); k.replaceWith(' ' + sayTex(a ? a.textContent : k.textContent) + ' '); });
    // formula hali chizilmagan bo'lsa ham TeX belgilari o'qilmaydi
    if (/\\\(|\$\$/.test(c.textContent)) c.textContent = c.textContent.replace(/\$\$([^]+?)\$\$|\\\(([^]+?)\\\)/g, (m, a, b) => ' ' + sayTex(a || b) + ' ');
    const s = c.textContent.replace(/→/g, ', ').replace(/([^\s.,:;!?…\u0001])[\s\u0001]*\u0001[\s\u0001]*(?=[^\s\u0001])/g, '$1. ').replace(/[\s\u0001]+/g, ' ').trim(); return LANG === 'uz' ? AL.toOld(s) : s;
  }
  const V = {
    blocks: [], i: 0, state: 'idle', audio: null, bar: null, chip: null, sid: 0, rate: +(store.get('f8-rate') || 1) || 1,
    manba: '', boshi: 0, joy: null, tugat: null, urls: {}, qayta: false,
    audioEl() { if (!this.audio) { this.audio = new Audio(); this.audio.preload = 'auto'; this.audio.addEventListener('timeupdate', () => this.time()); } return this.audio; },
    collect() { this.blocks = $$('[data-v]'); return this.blocks; },
    readable(el) {
      if (el.closest('details:not([open])') && !el.closest('summary')) return false;
      const h = el.closest('[hidden]'); if (h && !(h.matches('.step-pane') && !h.parentElement.closest('[hidden]'))) return false;
      if (!el.closest('.step-pane[hidden]') && el.getClientRects().length === 0) return false;
      return true;
    },
    // Boshqa barcha ovozlarni (shu oynada va boshqa oynalarda) to'xtatadi
    exclusive() { this.halt(); try { if (W.parent !== W) W.parent.postMessage({ f8v: 'start' }, ORIGIN); $$('iframe').forEach(f => f.contentWindow && f.contentWindow.postMessage({ f8v: 'stop' }, ORIGIN)); } catch (e) { } },
    halt() { this.sid++; if (this.tugat) this.tugat('stop'); if (this.audio) this.audio.pause(); if (synth) synth.cancel(); },
    // Yozib olingan bayon: F8OVOZI[id][til] = [fayl, bayt boshi, bayt oxiri, vaqt boshi], F8OVOZ[id][til] = [0, …, tugash]
    yozuv(id, lang) { const y = W.F8OVOZI?.[id]?.[lang]; return y ? { y, oxir: (W.F8OVOZ?.[id]?.[lang] || []).slice(-1)[0] || 0 } : null; },
    // Faqat kerakli baytlar yuklanadi va shu sahifa ochiq turguncha saqlanadi: qayta tinglash tarmoqsiz ham ishlaydi
    async manzil(k, y) {
      if (this.urls[k]) return this.urls[k];
      const r = await fetch(y[0], { headers: { Range: `bytes=${y[1]}-${y[2] - 1}` } });
      if (!r.ok) throw new Error('ovoz ' + r.status);
      const b = await r.arrayBuffer();
      return (this.urls[k] = URL.createObjectURL(new Blob([r.status === 206 ? b : b.slice(y[1], y[2])], { type: 'audio/mpeg' })));
    },
    // Natija: 'end' | 'stop' | 'none' (yozuv yo'q) | 'err' (yuklanmadi) | 'blok' (brauzer ijroni boshlamadi)
    async yozuvAyt(id, lang, sid) {
      const r = this.yozuv(id, lang); if (!r) return 'none';
      const a = this.audioEl(), k = id + lang, lokal = location.protocol === 'file:', joy = this.joy && this.joy.k === k ? this.joy.t : 0;
      let src; try { src = lokal ? r.y[0] : await this.manzil(k, r.y); } catch (e) { return sid === this.sid ? 'err' : 'stop'; }
      if (sid !== this.sid) return 'stop';
      this.joy = null; this.manba = 'yozuv'; this.boshi = lokal ? r.y[3] : 0; this.label();
      return new Promise(res => {
        const tugat = this.tugat = v => { if (this.tugat !== tugat) return; this.tugat = null; if (v === 'stop') this.joy = { k, t: Math.max(0, a.currentTime - this.boshi) }; a.onended = a.onerror = a.ontimeupdate = null; if (v !== 'end') a.pause(); res(v); };
        a.onended = () => tugat('end'); a.onerror = () => tugat('err');
        if (lokal) a.ontimeupdate = () => { if (a.currentTime >= this.boshi + r.oxir) { a.pause(); tugat('end'); } };
        if (a.getAttribute('src') !== src) a.src = src;
        a.defaultPlaybackRate = a.playbackRate = this.rate;
        try { a.currentTime = this.boshi + joy; } catch (e) { a.addEventListener('loadedmetadata', () => { a.currentTime = this.boshi + joy; }, { once: true }); }
        a.play().catch(e => { if (e.name !== 'AbortError') tugat(e.name === 'NotAllowedError' ? 'blok' : 'err'); });
      });
    },
    oldindan(el) { const r = el && location.protocol !== 'file:' && this.yozuv(el.dataset.v, LANG); if (r) this.manzil(el.dataset.v + LANG, r.y).catch(() => { }); },
    // Boshqa ovoz boshlanganda: sahifa bayoni to'xtaydi va holati ham «pauza» bo'ladi (tugma yolg'on ko'rsatmaydi)
    jim() { if (this.state === 'playing') this.pause(); else this.halt(); },
    // Bitta matnni o'qiydi: avval shu tildagi yozuv, bo'lmasa shu tildagi qurilma ovozi. Natija: 'end' | 'stop' | 'none' | 'err'
    async speak(id, fallbackText) {
      const sid = this.sid, lang = LANG, r = await this.yozuvAyt(id, lang, sid);
      if (r === 'end' || r === 'stop') return r;
      if (r === 'blok') { this.msg(t('Brauzer ovozni o‘zi boshlamadi. «Davom etish» tugmasini bosing.')); return 'err'; }
      if (r === 'err') {
        this.msg(t(navigator.onLine === false ? 'Internet aloqasi yo‘q, bu qismning ovozi esa oldin yuklanmagan. Aloqa tiklangach, «Davom etish» tugmasini bosing.' : 'Ovoz yozuvi yuklanmadi. «Davom etish» tugmasini bosib, qayta urinib ko‘ring.'));
        return 'err';
      }
      this.manba = 'sintez'; this.joy = null; this.label();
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
        const yop = v => { clearInterval(chk); clearTimeout(guard); res(sid === this.sid ? v : 'stop'); };
        u.onend = () => yop('end');
        // xato «tugadi» deb sanalmaydi: aks holda pleyer matnni o'qimasdan oxirigacha o'tib ketadi
        u.onerror = () => { if (sid === this.sid) this.msg(t('Qurilma ovozi uzilib qoldi. «Davom etish» tugmasini bosib, qayta urinib ko‘ring.')); yop('err'); };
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
      sel.addEventListener('change', () => { this.rate = +sel.value; store.set('f8-rate', this.rate); if (this.audio) this.audio.defaultPlaybackRate = this.audio.playbackRate = this.rate; if (this.state === 'playing' && this.manba === 'sintez') this.play(); });
      D.body.appendChild(b); this.bar = b; this.label(); return b;
    },
    label() {
      const b = this.bar;
      const L = [['prev', 'Oldingi xatboshi'], ['next', 'Keyingi xatboshi'], ['stop', 'To‘xtatish'], ['toggle', this.state === 'playing' ? 'Pauza' : this.state === 'paused' ? 'Davom etish' : 'Tinglash']];
      if (b) {
        b.setAttribute('aria-label', t('Ovozli o‘qish boshqaruvi'));
        // «To‘xtatish» sahifa lug'atida laboratoriya pauzasi ma'nosida ham bor, shuning uchun pleyer o'z tarjimasini oladi
        L.forEach(([k, s]) => { const e = $(`[data-p="${k}"]`, b), v = (k === 'stop' && OZIM[LANG]?.[s]) || t(s); e.title = v; e.setAttribute('aria-label', v); });
        $('.rate .sr', b).textContent = t('Tezlik'); $('select', b).setAttribute('aria-label', t('O‘qish tezligi'));
        $('.hint', b).textContent = t(this.manba === 'yozuv' ? 'Yozib olingan ovoz. Istalgan xatboshini bosing, o‘sha joydan o‘qiladi.' : 'Qurilmangizning sintetik ovozi. Istalgan xatboshini bosing, o‘sha joydan o‘qiladi.');
        $$('option', b).forEach(o => { o.textContent = numFmt(String(o.value).replace('.', ',')) + '×'; });
      }
      $$('[data-f8-listen]').forEach(btn => {
        const sp = $('span', btn); if (sp) sp.textContent = t(this.state === 'playing' ? 'Pauza' : this.state === 'paused' ? 'Davom etish' : 'Tinglash');
        btn.setAttribute('aria-label', t(this.state === 'playing' ? 'Pauza' : this.state === 'paused' ? 'Davom etish' : 'Mavzuni ovozli tinglash'));
        btn.classList.toggle('on', this.state === 'playing');
      });
      if (this.chip) $('span', this.chip).textContent = t('Shu yerdan o‘qish');
    },
    fmtT(s) { s = Math.max(0, Math.round(s || 0)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; },
    time() { if (!this.bar) return; const a = this.audio; $('.tm', this.bar).textContent = this.manba === 'yozuv' && a && a.src && !this.boshi && isFinite(a.duration) ? `${this.fmtT(a.currentTime)} / ${this.fmtT(a.duration)}` : ''; },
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
      W.dispatchEvent(new Event('f8:voice')); // laboratoriya yoki masala ovozi bilan ustma-ust tushmasin
      this.qayta = false; this.exclusive(); const sid = this.sid;
      this.i = this.next(Math.max(0, Math.min(this.i, this.blocks.length - 1)));
      this.state = 'playing'; this.update();
      while (this.i >= 0 && this.i < this.blocks.length) {
        if (sid !== this.sid) return;
        const el = this.blocks[this.i]; this.mark(el); this.update(); this.oldindan(this.blocks[this.next(this.i + 1)]);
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
    pause() { this.qayta = false; this.halt(); this.state = 'paused'; this.update(); },
    stop() { this.halt(); this.joy = null; this.state = 'idle'; this.i = 0; this.mark(null); this.update(); },
    jump(i, dir = 1) {
      if (!this.blocks.length) this.collect();
      const j = this.next(Math.max(0, Math.min(i, this.blocks.length - 1)), dir); if (j < 0 || j >= this.blocks.length) return;
      this.i = j; this.halt(); this.joy = null; // xatboshi boshidan o'qiladi
      if (this.state === 'playing') this.play(); else { this.state = 'paused'; this.mark(this.blocks[j]); this.update(); }
    },
    // Til almashsa: eski tildagi har qanday ovoz darhol to'xtaydi; faol bayon tilTayyor() da o'sha xatboshi boshidan davom etadi, pauzadagisi pauzada qoladi
    onLang() { this.halt(); this.joy = null; this.qayta = this.state === 'playing'; this.update(); },
    tilTayyor() { if (this.qayta) this.play(); },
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
      chip.addEventListener('click', () => { chip.hidden = true; if (!target) return; this.collect(); this.i = this.blocks.indexOf(target); this.joy = null; this.play(); });
      W.addEventListener('keydown', e => { if (e.key === 'Escape' && this.state !== 'idle') this.stop(); });
    },
  };
  W.addEventListener('message', e => {
    if (location.origin !== 'null' && e.origin !== location.origin) return;
    const d = e.data; if (!d || typeof d !== 'object') return;
    if (d.f8v === 'stop') { V.jim(); W.dispatchEvent(new Event('f8:voice')); }
    if (d.f8v === 'start' && e.source !== W) { V.jim(); $$('iframe').forEach(f => { if (f.contentWindow !== e.source) try { f.contentWindow.postMessage({ f8v: 'stop' }, ORIGIN); } catch (x) { } }); }
    if (d.f8lang && LANGS.includes(d.f8lang) && d.f8lang !== LANG) setLang(d.f8lang);
  });
  W.addEventListener('pagehide', () => V.jim());
  // Brauzer sahifani xotiradan (bfcache) tiklasa ham boshqa sahifada tanlangan til qo'llanadi
  W.addEventListener('pageshow', e => { const l = e.persisted && TIL3(); if (LANGS.includes(l) && l !== LANG) setLang(l); });

  /* ================= Ochiq API ================= */
  let readyRes; const ready = new Promise(r => { readyRes = r; });
  W.F8I = {
    t, fnv, numFmt, ready, get lang() { return LANG; }, setLang, missing: MISSING, page: PAGE, capture: el => { capture(el); applyPage(PDICT); },
    // birliklar: RU da см, мл, м …; UZ va EN da cm, ml, m
    unit: u => t(u), math: renderMath,
  };
  W.F8V = {
    // 3D namoyish uchun: uz — o'zbekcha manba matni (kalit shundan), page — audio qaysi sahifada
    say: uz => { V.exclusive(); V.joy = null; return V.speak('v' + fnv(uz.replace(/<[^>]+>/g, '')), t(uz).replace(/<[^>]+>/g, '').replace(/\\\(([^]+?)\\\)/g, (m, a) => ' ' + sayTex(a) + ' ')); },
    stop: () => { const q = V.qayta; V.jim(); V.qayta = q; }, player: V,
    // Laboratoriya va masala pleyeri yozuvni yuklay olmasa chaqiradi: ovoz jim uzilib qolmaydi, tanlangan tilda sababi aytiladi
    yozuvYoq: () => V.msg(t(navigator.onLine === false ? 'Internet aloqasi yo‘q, bu qismning ovozi esa oldin yuklanmagan. Izoh matni ko‘rinib turadi; aloqa tiklangach, qayta tinglang.' : 'Ovoz yozuvi yuklanmadi. Izoh matni ko‘rinib turadi; birozdan keyin qayta tinglang.')),
  };
  // alifbo.js dagi A() endi tarjimani ham qiladi (eski chaqiruvlar o'zgarmaydi)
  if (W.YAF_ALIF) W.YAF_ALIF.A = s => t(s);

  $$('.lang-switch button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang !== LANG) setLang(b.dataset.lang); }));
  const start = () => { capture(); V.init(); setLang(LANG, { first: true }).then(() => readyRes(LANG)); };
  setTimeout(() => H.classList.remove('i18n-wait'), 2500);
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', start); else start();
})();
