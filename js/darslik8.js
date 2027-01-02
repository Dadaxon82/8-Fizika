/* Fizika 8 — reja bandlari (7 qadam), javob tekshiruvi (birliklar bilan), test, mashq rejimi, masalalar filtri, laboratoriya, natijalar.
   Hamma natija faqat shu brauzerdagi localStorage da (kalitlar "f8:" bilan boshlanadi); shaxsiy ma'lumot yig'ilmaydi.
   Topshiriq natijasi "m:<ID>:<band>" kalitida: mavzu, mashq va bank sahifalari bitta yozuvni ko'radi. */
(() => {
  'use strict';
  const A = s => (window.YAF_ALIF ? window.YAF_ALIF.A(s) : String(s));
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  // ---------- Xotira: localStorage yopiq bo'lsa, natijalar shu oynada (xotirada) turadi ----------
  const MEM = new Map();
  const LSOK = (() => { try { localStorage.setItem('f8:_', '1'); localStorage.removeItem('f8:_'); return true; } catch (e) { return false; } })();
  const LS = {
    ok: LSOK,
    get(k) { try { if (LSOK) return localStorage.getItem('f8m:' + k); } catch (e) { } return MEM.has(k) ? MEM.get(k) : null; },
    set(k, v) { try { if (LSOK) { localStorage.setItem('f8m:' + k, v); return; } } catch (e) { } MEM.set(k, String(v)); },
    json(k, d) { try { return JSON.parse(this.get(k)) ?? d; } catch (e) { return d; } },
    put(k, o) { this.set(k, JSON.stringify(o)); },
    keys() { try { if (LSOK) return Object.keys(localStorage).filter(k => k.startsWith('f8m:')); } catch (e) { } return [...MEM.keys()].map(k => 'f8m:' + k); },
    wipe() { this.keys().forEach(k => { try { localStorage.removeItem(k); } catch (e) { } }); MEM.clear(); },
  };
  const fmt = v => { if (!isFinite(v)) return '—'; const a = Math.abs(v), s = a !== 0 && (a >= 1e6 || a < 1e-3) ? v.toExponential(3).replace(/\.?0*e/, 'e').replace(/e\+?(-?\d+)/, '·10^$1') : String(+v.toPrecision(4)); return s.replace('.', ','); };
  const say = (el, cls, html) => { el.hidden = false; el.classList.add('fbk'); el.classList.remove('ok', 'no', 'info'); el.classList.add(cls); el._uz = html; el.innerHTML = A(html); };
  const escH = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

  // ================= Birliklar =================
  // o'lchamlik: [m, kg, s, A, mol, so'm, K]; maxsus: 'pct', 'deg', 'temp'
  const D = (m = 0, kg = 0, s = 0, a = 0, mol = 0, som = 0, k = 0) => [m, kg, s, a, mol, som, k];
  const BASE = {}, unit = (d, o) => { for (const k in o) BASE[k] = [o[k], d]; };
  unit(D(1), { m: 1, dm: .1, cm: .01, mm: 1e-3, 'μm': 1e-6, nm: 1e-9, km: 1e3, Mm: 1e6 });
  unit(D(0, 1), { kg: 1, g: 1e-3, mg: 1e-6, 'μg': 1e-9, t: 1e3 });
  unit(D(0, 0, 1), { s: 1, ms: 1e-3, 'μs': 1e-6, min: 60, h: 3600, kun: 86400, oy: 2592000, yil: 31536000 });
  unit(D(3), { l: 1e-3, ml: 1e-6 });
  unit(D(0, 0, 0, 1), { A: 1, kA: 1e3, MA: 1e6, mA: 1e-3, 'μA': 1e-6, nA: 1e-9 });
  unit(D(0, 0, 1, 1), { C: 1, kC: 1e3, mC: 1e-3, 'μC': 1e-6, nC: 1e-9, pC: 1e-12, Ah: 3600, mAh: 3.6 });
  unit(D(2, 1, -3, -1), { V: 1, kV: 1e3, MV: 1e6, mV: 1e-3, 'μV': 1e-6 });
  unit(D(2, 1, -3, -2), { 'Ω': 1, 'kΩ': 1e3, 'MΩ': 1e6, 'mΩ': 1e-3 });
  unit(D(-2, -1, 4, 2), { F: 1, mF: 1e-3, 'μF': 1e-6, nF: 1e-9, pF: 1e-12 });
  unit(D(1, 1, -2), { N: 1, kN: 1e3, MN: 1e6, mN: 1e-3, 'μN': 1e-6, nN: 1e-9 });
  unit(D(-1, 1, -2), { Pa: 1, hPa: 100, kPa: 1e3, MPa: 1e6 });
  unit(D(2, 1, -2), { J: 1, kJ: 1e3, MJ: 1e6, GJ: 1e9, mJ: 1e-3, 'μJ': 1e-6, kWh: 3.6e6, MWh: 3.6e9, GWh: 3.6e12, Wh: 3600 });
  unit(D(2, 1, -3), { W: 1, kW: 1e3, MW: 1e6, GW: 1e9, mW: 1e-3 });
  unit(D(0, 1, -2, -1), { T: 1, mT: 1e-3, 'μT': 1e-6 });
  unit(D(0, 0, 0, 0, 1), { mol: 1, kmol: 1e3 });
  unit(D(0, 0, 0, 0, 0, 1), { som: 1 }); unit(D(0, 0, 0, 0, 0, 0, 1), { K: 1, '°C': 1 }); // faqat murakkab birlik ichida: J/(kg·°C)
  unit(D(0, 0, -1), { Hz: 1, kHz: 1e3, MHz: 1e6 }); unit(D(), { ayl: 1, 'o‘ram': 1, 'o.k': 1, ming: 1e3, mln: 1e6 }); // sanoq so‘zlari
  const ALIAS = { soat: 'h', saat: 'h', sek: 's', sekund: 's', minut: 'min', daqiqa: 'min', litr: 'l', L: 'l', mL: 'ml', tonna: 't', gramm: 'g', metr: 'm', kilogramm: 'kg', nyuton: 'N', joul: 'J', kilojoul: 'kJ', megajoul: 'MJ', vatt: 'W', kilovatt: 'kW', volt: 'V', kilovolt: 'kV', amper: 'A', milliamper: 'mA', kulon: 'C', farad: 'F', tesla: 'T', om: 'Ω', ohm: 'Ω', Om: 'Ω', Ohm: 'Ω', kOm: 'kΩ', kom: 'kΩ', kohm: 'kΩ', MOm: 'MΩ', mOm: 'mΩ',
    um: 'μm', mkm: 'μm', uA: 'μA', mkA: 'μA', uC: 'μC', mkC: 'μC', uF: 'μF', mkF: 'μF', uN: 'μN', mkN: 'μN', uT: 'μT', mkT: 'μT', uV: 'μV', sutka: 'kun', day: 'kun', days: 'kun', month: 'oy', months: 'oy', year: 'yil', years: 'yil', sum: 'som', soum: 'som', soums: 'som', 'so‘m': 'som', hour: 'h', hours: 'h', minute: 'min', minutes: 'min' };
  // katta-kichik harf farqi muhim: faqat boshqa ma'nosi yo'q yozuvlar tuzatiladi
  const LOWER = { v: 'V', a: 'A', w: 'W', j: 'J', n: 'N', c: 'C', f: 'F', kv: 'kV', kw: 'kW', kj: 'kJ', kn: 'kN', KG: 'kg', Kg: 'kg', KM: 'km', Km: 'km', KV: 'kV', Kv: 'kV', KW: 'kW', Kw: 'kW', KJ: 'kJ', Kj: 'kJ', kwh: 'kWh', KWh: 'kWh', KWH: 'kWh', kwt: 'kW', ah: 'Ah', mah: 'mAh', S: 's', H: 'h', M: 'm', SM: 'cm', sm: 'cm', gr: 'g', 'μa': 'μA', 'μf': 'μF', 'μc': 'μC', 'μt': 'μT', 'μn': 'μN', pf: 'pF', nf: 'nF', nc: 'nC', na: 'nA', 'ω': 'Ω', 'kω': 'kΩ' };
  const AMBIG = { ma: ['mA', 'MA'], mv: ['mV', 'MV'], mw: ['mW', 'MW'], mj: ['mJ', 'MJ'], 'mω': ['mΩ', 'MΩ'], mn: ['mN', 'MN'] };
  const NAMES = [[D(), 'birliksiz son'], [D(1), 'uzunlik (m, cm, km)'], [D(2), 'yuza (m², cm²)'], [D(3), 'hajm (m³, cm³, ml)'], [D(0, 0, 1), 'vaqt (s, min, h)'], [D(0, 1), 'massa (kg, g)'], [D(1, 0, -1), 'tezlik (m/s, km/h)'], [D(1, 0, -2), 'tezlanish (m/s²)'], [D(0, 0, -1), 'chastota (Hz, ayl/s)'], [D(1, 1, -2), 'kuch (N, mN)'], [D(-1, 1, -2), 'bosim (Pa, kPa)'], [D(-3, 1), 'zichlik (kg/m³, g/cm³)'],
    [D(2, 1, -2), 'energiya yoki ish (J, kJ, kW·h)'], [D(2, 1, -3), 'quvvat (W, kW)'], [D(0, 0, 0, 1), 'tok kuchi (A, mA)'], [D(0, 0, 1, 1), 'elektr zaryad (C, μC, nC)'], [D(2, 1, -3, -1), 'kuchlanish (V, kV)'], [D(2, 1, -3, -2), 'qarshilik (Ω, kΩ)'], [D(3, 1, -3, -2), 'solishtirma qarshilik (Ω·m)'], [D(-2, -1, 4, 2), 'elektr sig‘im (F, μF, pF)'],
    [D(1, 1, -3, -1), 'maydon kuchlanganligi (N/C, V/m)'], [D(0, 1, -2, -1), 'magnit induksiya (T, mT)'], [D(0, 1, -1, -1), 'elektrokimyoviy ekvivalent (kg/C, mg/C)'], [D(0, 1, 0, 0, -1), 'molyar massa (g/mol)'], [D(0, 0, 0, 0, 0, 1), 'pul (so‘m)'], [D(2, 0, -2, 0, 0, 0, -1), 'solishtirma issiqlik sig‘imi (J/(kg·°C))'], [D(2, 1, -2, 0, 0, 0, -1), 'issiqlik sig‘imi (J/°C)'], [D(1, 1, -3, 0, 0, 0, -1), 'issiqlik o‘tkazuvchanlik (W/(m·K))'], [D(0, -1, 3, 0, 0, 0, 1), 'issiqlik qarshiligi (m²·K/W)'], [D(2, 0, -2), 'solishtirma issiqlik (J/kg)'], [D(0, 0, 0, 0, 0, 0, -1), 'kengayish koeffitsiyenti (1/°C)'], ['pct', 'foiz (%)'], ['deg', 'burchak (°)'], ['temp', 'harorat (°C)'], ['kelvin', 'harorat (K)']];
  const sameDim = (a, b) => (typeof a === 'string' || typeof b === 'string') ? a === b : a.every((x, i) => Math.abs(x - b[i]) < 1e-9);
  const dimName = d => (NAMES.find(x => sameDim(x[0], d)) || [0, 'boshqa kattalik'])[1];
  const CYR = { 'мм': 'mm', 'см': 'cm', 'дм': 'dm', 'м': 'm', 'км': 'km', 'мкм': 'μm', 'нм': 'nm', 'л': 'l', 'мл': 'ml', 'г': 'g', 'кг': 'kg', 'мг': 'mg', 'т': 't', 'с': 's', 'мс': 'ms', 'мин': 'min', 'ч': 'h', 'Н': 'N', 'кН': 'kN', 'мН': 'mN', 'мкН': 'μN', 'Дж': 'J', 'кДж': 'kJ', 'МДж': 'MJ', 'Вт': 'W', 'кВт': 'kW', 'МВт': 'MW', 'мВт': 'mW', 'А': 'A', 'мА': 'mA', 'мкА': 'μA', 'нА': 'nA', 'В': 'V', 'кВ': 'kV', 'мВ': 'mV', 'МВ': 'MV', 'Ом': 'Ω', 'кОм': 'kΩ', 'МОм': 'MΩ', 'Кл': 'C', 'мКл': 'mC', 'мкКл': 'μC', 'нКл': 'nC', 'Ф': 'F', 'мкФ': 'μF', 'нФ': 'nF', 'пФ': 'pF', 'Тл': 'T', 'мТл': 'mT', 'мкТл': 'μT', 'моль': 'mol', 'сум': 'som', 'сутки': 'kun', 'сут': 'kun', 'суток': 'kun', 'день': 'kun', 'дня': 'kun', 'дней': 'kun', 'мес': 'oy', 'год': 'yil', 'года': 'yil', 'лет': 'yil', 'К': 'K', 'раз': 'marta', 'шт': 'ta' };
  function tok(t) {
    t = t.trim(); if (!t) return null;
    let p = 1; const m = t.match(/^(.*?[^\d^-])(\^?\s*[-−]?\d)$/);
    if (m) { p = +m[2].replace(/[\^\s]/g, '').replace('−', '-'); t = m[1]; }
    if (!BASE[t] && AMBIG[t.toLowerCase()] && t === t.toLowerCase()) { const e = new Error('ambig'); e.o = AMBIG[t]; throw e; }
    t = ALIAS[t] || LOWER[t] || t; const b = BASE[t] || BASE[ALIAS[t.toLowerCase()]];
    return b ? [Math.pow(b[0], p), b[1].map(x => x * p)] : null;
  }
  const SUP = { '⁰': 0, '¹': 1, '²': 2, '³': 3, '⁴': 4, '⁵': 5, '⁶': 6, '⁷': 7, '⁸': 8, '⁹': 9, '⁻': '-', '⁺': '' };
  const unsup = s => s.replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+/g, m => '^' + [...m].map(c => SUP[c]).join(''));
  function parseUnit(u) {
    u = unsup(String(u || '').trim()).replace(/[µ]/g, 'μ').replace(/[ʻʼ’'`]/g, '‘').replace(/[\u0400-\u04FF]+/g, w => CYR[w] || w).replace(/\.$/, '');
    if (/^(|ta|marta|dona|times|bo‘lak|elektron|e|nechta)$/.test(u)) return { f: 1, d: D() };
    if (/^(%|foiz|percent)$/.test(u)) return { f: 1, d: 'pct' };
    if (/^(°|gradus|deg|degrees?)$/.test(u)) return { f: 1, d: 'deg' };
    if (/^(K|kelvin)$/.test(u)) return { f: 1, d: 'kelvin' };
    if (/^(°\s*C|gradus C|C°|℃|°С)$/i.test(u)) return { f: 1, d: 'temp' };
    u = u.replace(/\s+/g, ' ').replace(/[*•⋅×]/g, '·').replace(/kW ?·? ?(soat|h|ch|hour)\b/gi, 'kWh').replace(/(^|[^k])W ?· ?(soat|h)\b/g, '$1Wh').replace(/mA ?· ?(soat|h)\b/g, 'mAh').replace(/(^|[^mkμn])A ?· ?(soat|h)\b/g, '$1Ah');
    const [num, ...dens] = u.replace(/\s*\/\s*/g, '/').split('/'); let f = 1, d = D();
    const mul = (part, sgn) => part.replace(/[()]/g, '').split(/[· ]/).filter(Boolean).every(x => { if (x === '1') return true; const r = tok(x); if (!r) return false; f *= Math.pow(r[0], sgn); d = d.map((v, i) => v + sgn * r[1][i]); return true; });
    if (!mul(num, 1)) return null;
    for (const dn of dens) if (!mul(dn, -1)) return null;
    return { f, d };
  }
  function parseAnswer(s) {
    s = unsup(String(s ?? '').trim().replace(/[−–]/g, '-').replace(/[\u00a0\u202f]/g, ' ')).replace(/^[≈~=]\s*/, '').replace(/10\^\{(-?\d+)\}/g, '10^$1');
    if (!s) return { empty: true };
    let m = s.match(/^([-+]?)\s*(\d+)\s*\/\s*(\d+)(?!\s*[\d.,])\s*(.*)$/);
    if (m && +m[3]) return { v: (m[1] === '-' ? -1 : 1) * m[2] / m[3], u: m[4].trim() };
    m = s.match(/^([-+]?)\s*10\s*\^\s*([-+]?\d+)\s*(.*)$/);
    if (m) return { v: (m[1] === '-' ? -1 : 1) * Math.pow(10, +m[2]), u: m[3].trim() };
    m = s.match(/^([-+]?\s*(?:\d{1,3}(?: \d{3})+|\d+)(?:[.,]\d+)?|[-+]?\s*[.,]\d+)(?:[eE]([-+]?\d+)(?![\w])|\s*[×x·*]\s*10\s*\^?\s*([-+]?\d+))?\s*(.*)$/);
    if (!m || /^[.,]?\d/.test(m[4])) return { bad: true };
    let v = parseFloat(m[1].replace(/\s/g, '').replace(',', '.')); const e = m[2] || m[3]; if (e) v *= Math.pow(10, +e);
    return { v, u: m[4].trim() };
  }
  /* Sonli javobni tekshirish. exp = [son, birlik], tol — shu topshiriqning nisbiy ruxsati, abs — mutlaq ruxsat (nolga yaqin javoblar uchun). */
  function check0(input, exp, tol = .02, abs = 0) {
    const r = parseAnswer(input), [ev, eu] = exp;
    if (r.empty) return { ok: false, empty: true, msg: 'Javob kiritilmadi. Bo‘sh javob nol deb hisoblanmaydi.' };
    if (r.bad) return { ok: false, msg: 'Sonni tanib bo‘lmadi. Masalan: <code>12,5 A</code> yoki <code>4,2·10^3 J</code>.' };
    const U = parseUnit(eu); let gu = null;
    try { gu = r.u ? parseUnit(r.u) : null; } catch (e) { return { ok: false, near: true, msg: `Birlikdagi harfni aniqlang: <b>${e.o[0]}</b> yoki <b>${e.o[1]}</b>? Kichik «m» milli (mingdan bir), katta «M» mega (million) degani.` }; }
    const lim = b => Math.max(Math.abs(b) * (tol || 1e-9), abs || (b === 0 ? 1e-9 : 0)), close = (a, b) => Math.abs(a - b) <= lim(b) * (1 + 1e-9);
    const pure = Array.isArray(U.d) && U.d.every(x => !x);
    if (!r.u && !pure && U.d !== 'pct' && U.d !== 'deg' && ev !== 0) {
      if (close(r.v, ev)) return { ok: false, near: true, msg: 'Son to‘g‘ri, birligi yozilmagan. Javobni birligi bilan yozing.' };
      return { ok: false, msg: `Birlikni ham yozing (bu yerda ${dimName(U.d)} kerak).` };
    }
    if (r.u && !gu) return { ok: false, msg: `«${escH(r.u)}» birligi tanilmadi. Kutilayotgan kattalik: ${dimName(U.d)}.` };
    if (!gu) gu = pure && U.f !== 1 && close(r.v / U.f, ev) ? { f: 1, d: U.d } : U; // «712 ming» o‘rniga 712000 ham to‘g‘ri
    if (!sameDim(gu.d, U.d)) return { ok: false, msg: `«${escH(r.u)}» — ${dimName(gu.d)} birligi. Bu yerda ${dimName(U.d)} kerak.` };
    const x = r.v * gu.f / U.f;
    if (close(x, ev)) return { ok: true, msg: Math.abs(gu.f / U.f - 1) > 1e-9 ? `To‘g‘ri! ${fmt(r.v)} ${escH(r.u)} = ${fmt(x)} ${eu}` : 'To‘g‘ri!' };
    if (ev !== 0 && close(-x, ev)) return { ok: false, near: true, msg: 'Son qiymati to‘g‘ri, ishorasi noto‘g‘ri. Ishora nimani bildirishini o‘ylang.' };
    const k = Math.log10(Math.abs(x / ev)), n = Math.round(k);
    if (isFinite(k) && n && n % 1 === 0 && Math.abs(k - n) < .009) return { ok: false, near: true, msg: `Javob ${n > 0 ? 'keragidan katta' : 'keragidan kichik'}: farq 10 ning darajasicha. Birliklarni o‘tkazishni (mA → A, cm → m, min → s) tekshiring.` };
    if (Array.isArray(U.d) && sameDim(U.d, D(0, 1)) === false && Math.abs(x / ev - 60) < 1 || Math.abs(x / ev * 60 - 1) < .02) return { ok: false, near: true, msg: 'Farq 60 marta: vaqtni minut va sekund orasida to‘g‘ri o‘tkazdingizmi?' };
    if (Math.abs(x - ev) <= Math.abs(ev) * .06) return { ok: false, near: true, msg: 'Juda yaqin, lekin aniqlik yetarli emas. Oraliq natijalarni erta yaxlitlamang.' };
    return { ok: false, msg: 'Hozircha noto‘g‘ri. Formulani va berilgan qiymatlarni qayta tekshiring yoki «Yordam» tugmasidan foydalaning.' };
  }
  const word = s => (window.YAF_ALIF ? YAF_ALIF.toOld(s) : s).toLowerCase().replace(/[ʻʼ’'`]/g, '‘').replace(/[.,;:!?"«»]/g, '').replace(/\s+/g, ' ').trim();
  // Inglizcha sahifada sonlar «10,800 C» deb yoziladi: vergul va undan keyingi uch raqam — minglik ajratgich. Avval odatdagi o‘qish, to‘g‘ri chiqmasa shu o‘qish sinaladi
  const minglik = s => document.documentElement.lang === 'en' ? String(s).replace(/(^|[^\d.,])([1-9]\d{0,2}(?:,\d{3})+)(?![\d,])/g, (m, a, b) => a + b.replace(/,/g, '')) : String(s);
  const check = (input, ...a) => { const r = check0(input, ...a), s = minglik(input); return r.ok || s === String(input) ? r : check0(s, ...a); };
  window.F8 = { check, parseUnit, parseAnswer, LS };

  // ================= Topshiriq bandlari =================
  const blank = () => ({ ok: 0, n: 0, h: 0, first: null, v: [] });
  function readPart(el) { const i = $('input[type=text],select', el); if (i) return i.value; const r = $('input:checked', el); return r ? r.value : ''; }
  function writePart(el, v) { const i = $('input[type=text],select', el); if (i) i.value = v; else { const r = $$('input', el).find(x => x.value === v); if (r) r.checked = true; } }
  const lockPart = (el, on) => $$('input,select', el).forEach(i => { if (i.type === 'text') i.readOnly = on; else i.disabled = on; });
  function initSub(sub, key) {
    const exp = JSON.parse(sub.dataset.ans), pts = $$('.pt', sub), fb = $('.fbk', sub), st = Object.assign(blank(), key && LS.json(key, {}));
    const save = () => { if (key) LS.put(key, st); badge(sub.closest('.mcard')); };
    (st.v || []).forEach((v, i) => { if (v && pts[i]) writePart(pts[i], v); });
    if (st.ok) { sub.classList.add('done'); pts.forEach(p => lockPart(p, true)); }
    const cb = $('[data-check-ans]', sub);
    cb?.addEventListener('click', () => {
      const res = exp.map((e, i) => {
        const v = readPart(pts[i]);
        if (v === '') return { ok: false, empty: true, msg: 'v' in e || 's' in e ? 'Javob kiritilmadi. Bo‘sh javob nol deb hisoblanmaydi.' : 'Variant tanlanmagan.' };
        if ('v' in e) return check(v, [e.v, e.u], e.t, e.a);
        if ('s' in e) return { ok: e.s.map(word).includes(word(v)), msg: e.s.map(word).includes(word(v)) ? 'To‘g‘ri!' : 'Bu so‘z mos kelmadi. Tayanch tushunchalarga qarang.' };
        return { ok: +v === e.c, msg: +v === e.c ? 'To‘g‘ri!' : 'Bu variant noto‘g‘ri. Qaysi qonun yoki ta’rif kerakligini o‘ylang.' };
      });
      const ok = res.every(r => r.ok), empty = res.every(r => r.empty);
      say(fb, ok ? 'ok' : 'no', res.map((r, i) => (exp.length > 1 ? `<b>${exp[i].l ? exp[i].l : i + 1 + '-javob'}:</b> ` : '') + r.msg).join('<br>'));
      if (empty) return; // bo'sh kiritish urinish hisoblanmaydi
      res.forEach((r, i) => { if (r.ok) lockPart(pts[i], true); }); // to'g'ri qismlar saqlanadi, faqat xatosi qayta yechiladi
      if (!st.ok) { st.n++; if (st.first === null) st.first = ok && !st.h ? 1 : 0; }
      st.v = pts.map(readPart); if (ok) { st.ok = 1; sub.classList.add('done'); } save();
      if (!ok && st.n >= 2) $('[data-hint]', sub)?.classList.add('primary');
    });
    pts.forEach(p => $$('input[type=text]', p).forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); cb?.click(); } })));
    const hb = $('[data-hint]', sub), ol = $('.hints', sub), lis = ol ? [...ol.children] : [], help = n => { if (!st.ok && n > st.h) { st.h = n; save(); } };
    const lab = () => { if (hb) { const n = lis.filter(l => !l.hidden).length; hb.textContent = A(n ? `Yordam (${n}/${lis.length})` : `Yordam (${lis.length})`); } };
    hb?.addEventListener('click', () => { ol.hidden = false; const h = lis.find(l => l.hidden); if (h) h.hidden = false; help(lis.filter(l => !l.hidden).length); lab(); });
    addEventListener('f8:lang', lab);
    $('details.sol', sub)?.addEventListener('toggle', e => { if (e.target.open) help(4); });
  }
  function initModel(s, key) { // ochiq javob: avval o'z javobi, keyin namuna va o'zini baholash
    const st = Object.assign({ self: '', t: '' }, LS.json(key, {})), ta = $('textarea', s), d = $('details.sol', s), out = document.createElement('div'); out.className = 'fbk'; out.hidden = true; out.setAttribute('aria-live', 'polite');
    const save = () => { LS.put(key, st); badge(s.closest('.mcard')); };
    if (d) d.after(out); if (ta) { ta.value = st.t || ''; ta.addEventListener('input', () => { st.t = ta.value; save(); }); }
    $('summary', d)?.addEventListener('click', e => { if (!d.open && ta && !ta.value.trim()) { e.preventDefault(); say(out, 'info', 'Avval o‘z javobingizni yozing, keyin namuna bilan solishtiring.'); ta.focus(); } });
    const show = () => { if (st.self) { say(out, st.self === 'ok' ? 'ok' : 'info', st.self === 'ok' ? 'O‘z bahongiz: javob mos.' : 'O‘z bahongiz: qayta o‘ylab ko‘raman.'); s.classList.toggle('done', st.self === 'ok'); } };
    $$('[data-self]', s).forEach(b => b.addEventListener('click', () => { st.self = b.dataset.self; save(); show(); })); show();
  }
  const band = s => s.dataset.b || '0';
  function cardState(id, bands) { let n = 0, t = 0; bands.forEach(b => { const o = LS.json(`m:${id}:${b}`, null); if (o && (o.ok || o.self === 'ok')) n++; else if (o && (o.n || o.self || o.t || o.h)) t++; }); return n === bands.length ? 'bajarildi' : n || t ? 'qisman' : 'yangi'; }
  function badge(c) {
    if (!c) return; const id = c.dataset.id, st = cardState(id, $$('.sub', c).map(band));
    $$(`.mcard[data-id="${id}"]`).forEach(x => { x.classList.toggle('solved', st === 'bajarildi'); const e = $('.mst', x); if (e) e.textContent = st === 'yangi' ? '' : A(st === 'bajarildi' ? '✓ Bajarilgan' : '… Boshlangan'); });
  }
  function initCards(root = document) {
    $$('.mcard', root).forEach(c => {
      if (c._on) return; c._on = 1; const id = c.dataset.id;
      $$('.sub', c).forEach(s => { const k = `m:${id}:${band(s)}`; if (s.dataset.ans) initSub(s, k); else initModel(s, k); });
      badge(c);
      $$('[data-mode]', c).forEach(b => b.addEventListener('click', () => {
        $$('[data-mode]', c).forEach(x => x.setAttribute('aria-pressed', String(x === b))); const learn = b.dataset.mode === 'learn';
        $$('ol.steps8', c).forEach(ol => {
          const d = ol.closest('details'), lis = $$('li', ol); d.querySelector('.nextstep')?.remove(); d.open = learn; lis.forEach((li, i) => { li.hidden = learn && i > 0; });
          if (!learn) return;
          const nb = document.createElement('button'); nb.type = 'button'; nb.className = 'secondary nextstep'; nb.textContent = A('Keyingi bosqich →');
          nb.onclick = () => { const h = lis.find(li => li.hidden); if (h) h.hidden = false; if (!lis.some(li => li.hidden)) nb.remove(); }; d.appendChild(nb);
        });
      }));
    });
  }

  // ================= Reja bandi: 7 qadam =================
  function initReja(r) {
    const rid = r.dataset.rid, tabs = $$('[role=tab]', r), panes = $$('.step-pane', r), host = $('.v3', r); let cur = 0;
    const go = (i, focus) => {
      cur = Math.max(0, Math.min(6, i)); tabs.forEach((t, j) => { t.setAttribute('aria-selected', String(j === cur)); t.tabIndex = j === cur ? 0 : -1; }); panes.forEach((p, j) => { p.hidden = j !== cur; });
      const mx = Math.max(+(LS.get('st:' + rid) ?? -1), cur); LS.set('st:' + rid, mx); tabs.forEach((t, j) => t.classList.toggle('done', j < mx || mx === 6));
      $('[data-step="-1"]', r).disabled = cur === 0; $('[data-step="1"]', r).disabled = cur === 6;
      if (cur === 4) showTx(); if (focus) tabs[cur].focus();
    };
    const right = +r.dataset.tx, tx = () => LS.json('tx:' + rid, null);
    const showTx = () => {
      const el = $('.tx-back', r), s = tx(), o = $$('.opt-list label > span', panes[1]).map(x => x._f8 || x.innerHTML); el.hidden = false; el.className = 'fbk tx-back ' + (s ? (s.i === right ? 'ok' : 'no') : 'info');
      el.innerHTML = s ? `${A('Sizning taxminingiz:')} <b>${o[s.i]}</b>. ${s.i === right ? A('O‘lchash uni tasdiqladi.') : `${A('O‘lchash boshqa natija berdi:')} <b>${o[right]}</b>.`}${s.why ? ` ${A('Sababingiz:')} «${escH(s.why)}»` : ''}` : `${A('Taxmin saqlanmagan. O‘lchash natijasi:')} <b>${o[right]}</b>.`;
    };
    tabs.forEach((t, i) => { t.addEventListener('click', () => go(i)); t.addEventListener('keydown', e => { const k = { ArrowRight: cur + 1, ArrowLeft: cur - 1, Home: 0, End: 6 }[e.key]; if (k !== undefined) { e.preventDefault(); go(k, true); } }); });
    $$('[data-step]', r).forEach(b => b.addEventListener('click', () => go(cur + +b.dataset.step)));
    const s0 = tx(), sab = $('.tsab', panes[1]); if (s0) { const i = $(`input[value="${s0.i}"]`, panes[1]); if (i) i.checked = true; if (sab) sab.value = s0.why || ''; }
    $('[data-save-tx]', r)?.addEventListener('click', () => {
      const sel = $('input:checked', panes[1]), fb = $('.fbk', panes[1]); if (!sel) { say(fb, 'no', 'Avval variantlardan birini tanlang.'); return; }
      LS.put('tx:' + rid, { i: +sel.value, why: sab ? sab.value.trim() : '' }); say(fb, 'info', 'Taxmin saqlandi. Endi 3D modelda tekshiring: natija «Tushuntir» qadamida solishtiriladi.');
    });
    $$('[data-xato]', r).forEach(b => b.addEventListener('click', () => {
      const fb = $('.fbk[data-right]', panes[5]), ok = b.dataset.xato === fb.dataset.right; LS.set('xa:' + rid, ok ? 1 : 0);
      fb._why = ok; // izoh data-why da turadi va sahifa bilan birga tarjima bo'ladi
      if (ok) { say(fb, 'ok', 'To‘g‘ri, bu fikr noto‘g‘ri.'); fb.innerHTML += ' ' + fb.dataset.why; } else say(fb, 'no', 'Tajribani qaytarib ko‘ring: boshqaruvni ikki xil holatga qo‘yib, ko‘rsatishni solishtiring. Keyin yana javob bering.');
    }));
    $('[data-redo]', r)?.addEventListener('click', () => { go(2); if (host._v) { host._v.set(Object.assign({}, host._v.p0)); } host.scrollIntoView({ behavior: smooth(), block: 'center' }); });
    const kz = $('textarea', panes[3]); if (kz) draft(kz, 'kz:' + rid);
    const ys = $('.sub', panes[6]); if (ys) { if (ys.dataset.ans) initSub(ys, 'ya:' + rid); else initModel(ys, 'ya:' + rid); }
    const mx = +(LS.get('st:' + rid) ?? -1); tabs.forEach((t, j) => t.classList.toggle('done', j < mx || mx === 6)); $('[data-step="-1"]', r).disabled = true;
  }
  const smooth = () => (matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth');
  function draft(el, key) { const v = LS.get(key); if (v != null) el.value = v; el.addEventListener(el.tagName === 'SELECT' ? 'change' : 'input', () => LS.set(key, el.value)); }

  // ================= Test (10 savol) =================
  function initQuiz(qz) {
    const tid = qz.dataset.tid, out = $('.quiz-result', qz), qs = $$('.q', qz); let checked = false, xabar = '';
    const ayt = uz => { xabar = uz; out.textContent = uz ? A(uz) : ''; }; addEventListener('f8:lang', () => ayt(xabar));
    const lockQ = (q, on) => $$('input', q).forEach(i => { i.disabled = on; });
    $('[data-check]', qz).addEventListener('click', () => {
      let ok = 0; const none = qs.filter(q => !$('input:checked', q));
      if (none.length) { ayt(`Avval hamma savolga javob bering. Javobsiz: ${none.length} ta.`); $('input', none[0]).focus(); return; }
      qs.forEach(q => { const r = $('input:checked', q).value === q.dataset.a; if (r) ok++; q.classList.toggle('right', r); q.classList.toggle('wrong', !r); lockQ(q, true); }); checked = true;
      const s = Object.assign({ best: 0, first: null, n: 0 }, LS.json('quiz:' + tid, {})); s.n++; if (s.first === null) s.first = ok; s.best = Math.max(s.best, ok); LS.put('quiz:' + tid, s);
      ayt(`Natija: ${ok}/${qs.length}. Birinchi urinish: ${s.first}/${qs.length}.`);
    });
    // qayta urinish: to'g'ri javoblar saqlanadi, faqat xato savollar bo'shatiladi
    $('[data-reset-quiz]', qz).addEventListener('click', () => { const all = checked && qs.every(q => q.classList.contains('right')); qs.forEach(q => { if (all || !q.classList.contains('right')) { q.classList.remove('right', 'wrong'); lockQ(q, false); $$('input', q).forEach(i => { i.checked = false; }); } }); ayt(''); checked = false; });
  }

  // ================= Mashq rejimi (3D model, noma'lum yashirin) =================
  const PARA = sc => { // tasodifiy, lekin ma'noli variant
    const a = sc.ask, p = Object.assign({}, sc.def, a.fix || {});
    for (let g = 0; g < 200; g++) {
      a.rnd.forEach(k => { const c = sc.ctl[k]; if (c.opts) p[k] = Math.floor(Math.random() * c.opts.length); else { const st = c.st || 1, n = Math.round((c.max - c.min) / st); p[k] = +(c.min + Math.round(Math.random() * n) * st).toFixed(6); } });
      if ((a.nz || []).some(k => !p[k]) || (a.pos || []).some(k => p[k] <= 0) || (a.near && Math.abs(p[a.near[0]] - p[a.near[1]]) > a.near[2]) || (a.ok && !a.ok(p))) continue;
      if (!isFinite(sc.truth(p)[a.k])) continue; return Object.assign({}, p);
    }
    return Object.assign({}, sc.def, a.fix || {});
  };
  function initPractice(host) {
    const box = document.createElement('div'); box.className = 'prac'; host.after(box);
    L3.when(host, V => {
      const sc = V.sc, a = sc.ask, key = 'mx:' + host.dataset.practice, st = Object.assign({ ok: 0, n: 0 }, LS.json(key, {})); let done = false, tries = 0;
      const draw = () => {
        const old = $('input', box)?.value || '';
        box.innerHTML = `<p class="pq"><b>${A('Topish kerak:')}</b> ${A(a.q)}</p><div class="parts"><label class="pt"><input type="text" autocomplete="off" aria-label="${A('Javobingiz')}" placeholder="${A(a.u ? 'son va birlik' : 'faqat son')}"></label></div><div class="ans-row"><button class="primary" type="button" data-c>${A('Tekshirish')}</button><button class="secondary" type="button" data-h>${A('Yordam')}</button><button class="secondary" type="button" data-n>${A('Yangi variant')}</button><button class="secondary" type="button" data-s>${A('Ko‘rsatish')}</button></div><div class="fbk" hidden aria-live="polite"></div><p class="muted small pstat"></p>`;
        const inp = $('input', box), fb = $('.fbk', box); inp.value = old; stat();
        const run = () => { const T = sc.truth(V.p)[a.k], r = check(inp.value, [T, a.u], a.tol ?? .02, a.abs || Math.abs(T) * 1e-6); say(fb, r.ok ? 'ok' : 'no', r.msg); if (r.empty) return; if (r.ok) { if (!done) { st.ok++; st.n++; done = true; LS.put(key, st); } V.setHid(null); } else if (++tries === 1 && !done) { st.n++; LS.put(key, st); } stat(); };
        $('[data-c]', box).onclick = run; inp.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); run(); } };
        $('[data-h]', box).onclick = () => { const g = V.ctlKeys.map(k => { const c = sc.ctl[k]; return `${A(c.l)}: ${c.opts ? A(c.opts[V.p[k]]) : L3.fmt(V.p[k], c.dp ?? 1)} ${A(c.u || '')}`; }).join('; '); fb.hidden = false; fb.className = 'fbk info'; fb.innerHTML = `<b>${A('Berilgan:')}</b> ${g}.<br><b>${A('Qonun:')}</b> ${A(sc.law)}`; };
        $('[data-n]', box).onclick = () => { done = false; tries = 0; inp.value = ''; fb.hidden = true; V.set(PARA(sc)); V.setHid(a.k); };
        $('[data-s]', box).onclick = () => { done = true; V.setHid(null); fb.hidden = false; fb.className = 'fbk info'; fb.innerHTML = A('Javob model yonidagi jadvalda ochildi. Yangi variantni o‘zingiz yechib ko‘ring.'); };
      };
      const stat = () => { const e = $('.pstat', box); if (e) e.textContent = A(`Yechilgan variantlar: ${st.ok} / ${st.n}`); };
      V.set(PARA(sc)); V.setHid(a.k);
      V.on((ev, d) => { if (ev === 'set' && done) { done = false; tries = 0; V.setHid(a.k); } });
      draw(); addEventListener('f8:lang', draw);
    });
    if (!window.IntersectionObserver) L3.ensure(host);
  }

  // ================= Ovozli namoyish (mavzu modeli) =================
  function initTour(b) {
    const S = JSON.parse(b.dataset.tour), sec = b.closest('section'), host = $('.v3', sec), cap = $('.tour-cap', sec), lbl = $('span', b); let id = 0, on = false;
    const stop = () => { id++; on = false; cap.hidden = true; lbl.textContent = A('Ovozli namoyish'); b.classList.remove('on'); window.F8V && F8V.stop(); };
    const wait = ms => new Promise(r => setTimeout(r, ms));
    b.addEventListener('click', async () => {
      if (on) { stop(); return; } on = true; const me = ++id; lbl.textContent = A('Namoyishni to‘xtatish'); b.classList.add('on'); const V = L3.ensure(host); host.scrollIntoView({ behavior: smooth(), block: 'center' });
      for (let i = 0; i < S.length; i++) {
        V.set(Object.assign({}, S[i][0])); V.play && V.play(); cap.hidden = false; cap.innerHTML = `${i + 1}/${S.length}. ${A(S[i][1])}`; window.F8I && F8I.math(cap); const t0 = Date.now();
        const r = window.F8V ? await F8V.say(S[i][1]) : 'none'; if (me !== id) return; const rest = Math.max(3500, S[i][1].length * 60) - (Date.now() - t0); if (r !== 'end' && rest > 0) await wait(rest); if (me !== id) return; await wait(500); if (me !== id) return;
      }
      stop();
    });
    addEventListener('f8:lang', () => { if (on) stop(); else lbl.textContent = A('Ovozli namoyish'); }); addEventListener('f8:voice', () => { if (on) stop(); });
  }

  // ================= Zichlik modeli (faqat so'ralganda yuklanadi) =================
  function initZichlik(btn) {
    const box = document.getElementById(btn.getAttribute('aria-controls')), fr = $('iframe', box), tb = $('[data-m3d-tour]', box), O = location.origin === 'null' ? '*' : location.origin; let ready = false, on = false, want = false;
    const send = m => { try { fr.contentWindow && fr.contentWindow.postMessage(m, O); } catch (e) { } }, lab = () => { $('span', tb).textContent = A(on ? 'Namoyishni to‘xtatish' : 'Ovozli namoyish'); tb.classList.toggle('on', on); };
    const show = v => { box.hidden = !v; btn.setAttribute('aria-expanded', String(v)); if (v && !fr.getAttribute('src')) fr.src = fr.dataset.src; if (!v) { send({ m3d: 'stop' }); on = false; lab(); btn.focus(); } };
    btn.addEventListener('click', () => show(box.hidden)); $('[data-zichlik-close]', box).addEventListener('click', () => show(false));
    tb.addEventListener('click', () => { on = !on; lab(); if (ready) send({ m3d: on ? 'tour' : 'stop' }); else want = on; });
    addEventListener('message', e => { if (e.source !== fr.contentWindow || (location.origin !== 'null' && e.origin !== location.origin) || !e.data || typeof e.data !== 'object') return; if (e.data.m3d === 'ready') { ready = true; if (want) { want = false; send({ m3d: 'tour' }); } } if (e.data.m3d === 'tourend') { on = false; lab(); } });
    addEventListener('f8:lang', lab);
  }

  // ================= 3D laboratoriya: 1-bosqich — tizim tushuntiradi, 2-bosqich — o'quvchi mustaqil bajaradi =================
  const son = x => (Math.abs(x) >= 1e4 || (x && Math.abs(x) < 1e-3) ? fmt(x) : String(+(+x).toPrecision(3)).replace('.', ','));
  // o: { root, V(), base, steps: [[model holati | null, matn]], key, start() } — 2-bosqich faqat oxirgi qadamdan keyin ochiladi
  function initTushun(o) {
    const q = s => $(s, o.root), cap = q('.tushun-cap'), nn = q('.tushun-n'), prev = q('[data-tq="prev"]'), next = q('[data-tq="next"]'), voice = q('[data-tq="ovoz"]'), T = q('.tushun'), M = q('.mustaqil'), bs = $$('[data-bosqich]', o.root), N = o.steps.length; let i = 0, id = 0;
    const open = () => !!LS.get(o.key);
    const chiz = () => { cap.innerHTML = A(o.steps[i][1]); nn.textContent = `${i + 1} / ${N}`; prev.disabled = i === 0; next.textContent = A(i === N - 1 ? 'O‘zim bajaraman →' : 'Keyingi qadam →'); lock(); };
    const show = k => { i = Math.max(0, Math.min(N - 1, k)); const p = o.steps[i][0]; if (p) { const V = o.V(); V.set(Object.assign({}, o.base, p)); if (V.sc.dyn) V.play(); } if (i === N - 1) LS.set(o.key, '1'); chiz(); };
    const lock = () => { bs[1].disabled = !open(); bs[1].title = open() ? '' : A('Avval tushuntirishni oxirigacha ko‘ring'); };
    const mute = () => { id++; voice.classList.remove('on'); $('span', voice).textContent = A('Ovozli tushuntirish'); window.F8V && F8V.stop(); };
    const stage = m => { mute(); T.hidden = m === 1; M.hidden = m !== 1; bs.forEach((b, k) => { b.setAttribute('aria-pressed', String(k === m)); b.classList.toggle('primary', k === m); b.classList.toggle('secondary', k !== m); }); if (m === 1) o.start(); else show(0); };
    bs.forEach((b, k) => b.addEventListener('click', () => { if (k === 0 || open()) stage(k); }));
    prev.addEventListener('click', () => { mute(); show(i - 1); }); next.addEventListener('click', () => { mute(); if (i === N - 1) stage(1); else show(i + 1); });
    // davom — til almashganda: model holatiga tegmasdan o'sha qadam boshidan yangi tilda gapiradi
    const gapir = async davom => {
      const me = ++id, k0 = i; voice.classList.add('on'); $('span', voice).textContent = A('Ovozni to‘xtatish');
      for (let k = k0; k < N; k++) { if (!(davom && k === k0)) show(k); const uz = o.steps[k][1], n = A(uz).replace(/<[^>]+>/g, '').length, t0 = Date.now(), r = window.F8V ? await F8V.say(uz) : 'none'; if (me !== id) return; const rest = Math.max(3500, n * 60) - (Date.now() - t0); await new Promise(z => setTimeout(z, r !== 'end' && rest > 0 ? rest : 500)); if (me !== id) return; }
      mute();
    };
    voice.addEventListener('click', () => (voice.classList.contains('on') ? mute() : gapir()));
    addEventListener('f8:lang', () => { chiz(); if (voice.classList.contains('on')) gapir(true); });
    addEventListener('f8:voice', () => { if (voice.classList.contains('on')) mute(); });
    chiz();
  }

  // ================= Qo'shimcha mini-tajriba =================
  function initMini(m) {
    const d = JSON.parse(m.dataset.mini), host = $('.v3', m), rows = $$('tbody tr', m), key = 'mt:' + d.id, st = LS.json(key, { v: [] }), fb = $('.fbk', m);
    { const sc = L3.S[d.sc], c = sc.ctl[d.k], T = x => sc.truth(Object.assign({}, d.p, { [d.k]: x }))[d.ask], bir = u => (u ? ' ' + u : ''), x1 = d.nam[0], x2 = d.nam[1], a = T(x1), b = T(x2), q = x => `${c.l} = ${son(x)}${bir(c.u)}`, dy = Math.abs(a - b) <= Math.abs(a) * .01 ? 'o‘zgarmadi' : b > a ? 'ortdi' : 'kamaydi';
      initTushun({ root: m, V: () => L3.ensure(host), base: d.p, key: 'mtush:' + d.id, start: () => { }, steps: [
        [{ [d.k]: x1 }, `<b>Maqsad.</b> Bitta kattalikni o‘zgartirib, natijani kuzatamiz. O‘zgaradi: ${c.l}. O‘lchanadi: ${d.nom}. Qolgan kattaliklarga tegmaymiz, aks holda sababni ajratib bo‘lmaydi.`],
        [{ [d.k]: x1 }, `<b>Qonun.</b> ${sc.law}. Modelning cheklovi: ${sc.lim}.`],
        [{ [d.k]: x1 }, `<b>1-namuna.</b> Modelda ${q(x1)} qilib qo‘ydik. Modeldan o‘qiymiz: ${d.nom} = ${son(a)}${bir(d.nu)}.`],
        [{ [d.k]: x2 }, `<b>2-namuna.</b> Endi ${q(x2)}. Natija: ${son(b)}${bir(d.nu)}. Birinchi o‘lchashga nisbatan natija ${dy}.`],
        [null, '<b>Endi navbat Sizda.</b> Jadvalda boshqa qiymatlar berilgan. Avval taxmin qiling, keyin har qator uchun modelni o‘zingiz sozlab, natijani yozing.']] }); }
    rows.forEach((tr, i) => {
      const inp = $('input', tr); inp.value = st.v[i] || '';
      $('[data-mset]', tr).addEventListener('click', () => { const V = L3.ensure(host); V.set(Object.assign({}, d.p, { [d.k]: d.vs[i] })); host.scrollIntoView({ behavior: smooth(), block: 'center' }); });
    });
    $('[data-mcheck]', m).addEventListener('click', () => {
      let ok = 0, em = 0; const sc = L3.S[d.sc];
      rows.forEach((tr, i) => { const inp = $('input', tr), T = sc.truth(Object.assign({}, d.p, { [d.k]: d.vs[i] }))[d.ask], raw = inp.value.trim(), a = parseAnswer(raw), c = $('.mres', tr); if (!raw) em++; const r = check(a.u || a.empty || a.bad ? raw : raw + ' ' + d.u, [T, d.u], Math.max(d.tol, .03), Math.max(d.abs, .006)); if (r.ok) ok++; c.textContent = A(r.ok ? '✓ to‘g‘ri' : r.empty ? 'bo‘sh' : '✗ qayta'); c.className = 'mres ' + (r.ok ? 'ok' : 'no'); });
      LS.put(key, { v: rows.map(tr => $('input', tr).value), ok }); say(fb, ok === rows.length ? 'ok' : 'no', ok === rows.length ? 'Jadval to‘g‘ri. Endi bog‘lanishni bir gapda yozing.' : `To‘g‘ri qatorlar: ${ok}/${rows.length}.${em ? ' Bo‘sh qatorlarni to‘ldiring.' : ' Xato qatorni modelda qayta o‘lchang.'}`);
    });
  }

  // manzildagi sozlama: «?lang=ru#mavzu=4.9» da ikkala qism ham o'qiladi
  const manzil = () => new URLSearchParams(location.search.slice(1) + '&' + location.hash.slice(1));

  // ================= Masalalar filtri =================
  function initFilter(f) {
    const cards = $$('.mlist .mcard'), cnt = $('.mcount'), P = manzil(), K = ['q', 'src', 'bob', 'mavzu', 'tur', 'daraja', 'holat', 'ref'].filter(k => f.elements[k]);
    if (P.get('manba')) P.set('src', P.get('manba')); K.forEach(k => { if (P.get(k)) f.elements[k].value = P.get(k); });
    const run = () => {
      const v = Object.fromEntries(K.map(k => [k, f.elements[k].value.trim()])), q = word(v.q), ref = word(v.ref || ''); let n = 0;
      // tarjima qilingan sahifada ekrandagi matndan ham qidiriladi (ё va е bir xil)
      const e = x => x.replace(/ё/g, 'е'), ekran = q ? cards.map(c => e(word($$('.cond, .bq, .mh .chip', c).map(x => x.textContent).join(' ')))) : [];
      cards.forEach((c, i) => { const d = c.dataset; const ok = (!v.bob || d.bob === v.bob) && (!v.mavzu || d.topic === v.mavzu) && (!v.src || d.src === v.src) && (!v.tur || d.tur === v.tur) && (!v.daraja || d.daraja === v.daraja) && (!v.holat || cardState(d.id, $$('.sub', c).map(band)) === v.holat) && (!ref || word(d.ref).includes(ref)) && (!q || word(d.q).includes(q) || d.id.toLowerCase().includes(q) || word(d.ref).includes(q) || ekran[i].includes(e(q))); c.hidden = !ok; if (ok) n++; });
      cnt.textContent = A(`Topildi: ${n} ta topshiriq (jami ${cards.length})`);
      const u = new URLSearchParams(); K.forEach(k => { if (v[k]) u.set(k === 'src' ? 'manba' : k, v[k]); }); const l = new URLSearchParams(location.search).get('lang'); try { history.replaceState(null, '', location.pathname + (l ? '?lang=' + l : '') + (u.toString() ? '#' + u : '')); } catch (e) { };
    };
    f.addEventListener('input', run); f.addEventListener('change', run); addEventListener('f8:lang', run); run();
    addEventListener('hashchange', () => { if (!location.hash.includes('=')) return; const Y = manzil(); K.forEach(k => { f.elements[k].value = Y.get(k === 'src' ? 'manba' : k) || ''; }); run(); });
  }

  // ================= Laboratoriya =================
  function download(name, text) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + text], { type: 'text/csv;charset=utf-8' })); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); }
  // jadval dasturida formula bo'lib ishga tushmasligi uchun =, +, -, @ bilan boshlangan matn oldiga ' qo'yiladi
  const csvRow = r => r.map(x => { x = String(x ?? ''); if (/^[=+\-@\t\r]/.test(x) && !/^-?\d+([.,]\d+)?$/.test(x)) x = "'" + x; return /[",;\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; }).join(',');
  const pick = v => (Array.isArray(v) ? +(v[0] + Math.round(Math.random() * Math.round((v[1] - v[0]) / v[2])) * v[2]).toFixed(6) : v);
  const today = () => { const d = new Date(), z = n => String(n).padStart(2, '0'); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())} ${z(d.getHours())}:${z(d.getMinutes())}`; };
  function initLab(main) {
    const L = JSON.parse($('.labdata', main).textContent), host = $('.v3', main), V = host._v, sc = L3.S[L.sc]; if (!V) return;
    let rows = [], eq = null; const tb = $('table.lt tbody', main), xul = $('.lxul', main);
    const colVal = (c, v) => (sc.ctl[c[0]] && sc.ctl[c[0]].opts ? A(sc.ctl[c[0]].opts[v]) : typeof v === 'number' ? L3.fmt(v, (String(v).split('.')[1] || '').length) : v), truth = p => sc.truth(Object.assign({}, L.p, p)), num = s => { const r = parseAnswer(s); return r.empty || r.bad ? NaN : r.v; }, cell = (tr, k) => $(`td[data-k="${k}"] input`, tr);
    const build = () => {
      rows = L.rows.map(r => Object.fromEntries(Object.entries(r).map(([k, v]) => [k, pick(v)]))); tb.innerHTML = '';
      rows.forEach((r, i) => {
        const tr = document.createElement('tr'); tr.innerHTML = `<td>${i + 1}</td>` + L.cols.map(c => (c[3] === 'set' ? `<td>${colVal(c, r[c[0]] ?? L.p[c[0]])}</td>` : `<td data-k="${c[0]}"><input type="text" inputmode="decimal" autocomplete="off" aria-label="${i + 1}: ${A(c[1])}"></td>`)).join('') + `<td><button class="secondary" type="button" data-set>${A('O‘rnatish')}</button> <button class="primary" type="button" data-row>${A('Tekshirish')}</button></td>`;
        $('[data-set]', tr).onclick = () => { V.set(Object.assign({}, L.p, r)); host.scrollIntoView({ behavior: smooth(), block: 'center' }); }; $('[data-row]', tr).onclick = () => checkRow(i, tr); $$('input', tr).forEach(x => x.addEventListener('input', () => { tr._res = null; score(); })); tb.appendChild(tr);
      });
      xul.value = LS.get('lx:' + L.id) || ''; score();
    };
    const checkRow = (i, tr) => {
      const T = truth(rows[i]), vals = Object.assign({}, L.p, rows[i]), res = {}; L.cols.forEach(c => { if (c[3] === 'read') vals[c[0]] = num(cell(tr, c[0]).value); });
      L.cols.forEach(c => {
        const td = $(`td[data-k="${c[0]}"]`, tr); if (!td) return; const raw = $('input', td).value, v = num(raw); $('.why', td)?.remove(); let ok = false, why = '';
        if (!raw.trim()) why = 'Bo‘sh.'; else if (isNaN(v)) why = 'Son emas.';
        else if (c[3] === 'read') { const t = T[c[0]]; ok = Math.abs(v - t) <= c[4] * (1 + 1e-9); if (!ok) { const k = Math.log10(Math.abs(v / t)); why = isFinite(k) && Math.round(k) && Math.abs(k - Math.round(k)) < .02 ? 'Birlikka qarang: vergul o‘rni noto‘g‘ri.' : `Ko‘rsatishni qayta o‘qing (ruxsat ±${L3.fmt(c[4], 3).replace(/[,.]?0+$/, '')}).`; } }
        else { let e = NaN; try { e = Function(...Object.keys(vals), `return (${c[4]});`)(...Object.values(vals)); } catch (x) { } ok = isFinite(e) && Math.abs(v - e) <= Math.abs(e) * .03 + .005; vals[c[0]] = v; if (!ok) why = isFinite(e) ? 'O‘z o‘lchashlaringiz bilan qayta hisoblang.' : 'Avval o‘lchash ustunlarini to‘ldiring.'; }
        td.className = ok ? 'ok' : 'no'; res[c[0]] = ok; if (!ok) { td.insertAdjacentHTML('beforeend', `<span class="why">${A(why)}</span>`); $('.why', td)._uz = why; }
      }); tr._res = res; score();
    };
    // 0/1/2 — kuzatiladigan belgilar; xulosani dastur baholamaydi
    const score = () => {
      const c = { read: [0, 0], calc: [0, 0], fill: [0, 0] }; $$('tr', tb).forEach(tr => L.cols.forEach(k => { if (k[3] === 'set') return; c[k[3]][1]++; if (tr._res && tr._res[k[0]]) c[k[3]][0]++; c.fill[1]++; if (cell(tr, k[0]).value.trim()) c.fill[0]++; }));
      const g = ([a, b]) => (a === b ? 2 : a >= b / 2 && a ? 1 : 0), s = [eq ?? 0, g(c.read), g(c.calc), g(c.fill)]; s.forEach((v, i) => { $(`[data-r="${i}"]`, main).textContent = v; });
      $('[data-r="4"]', main).textContent = A(xul.value.trim().length < 15 ? 'xulosa yozilmagan' : 'o‘qituvchi tekshiruvi kutilmoqda'); $('[data-r="sum"]', main).textContent = A(`${s.reduce((a, b) => a + b, 0)} / 8 (yana 2 ball — o‘qituvchi)`); return s;
    };
    xul.addEventListener('input', () => { LS.set('lx:' + L.id, xul.value); score(); });
    const eqfb = $('.eqfb', main), lhelp = $('.lhelp', main); let eqN = [];
    const eqChiz = () => { eqfb.innerHTML = eqN.length ? A('Tanlovni qayta ko‘ring:') + '<br>' + eqN.map(i => `${A(L.equip[i][0])}: ${A(L.equip[i][2])}`).join('<br>') : A('Jihozlar to‘g‘ri tanlandi. Endi jadval bo‘yicha o‘lchang.'); };
    const helpChiz = () => { lhelp.innerHTML = L.cols.filter(c => c[3] !== 'set').map(c => `<b>${A(c[1])}</b>: ${A(c[3] === 'read' ? 'modeldagi asbobdan o‘qing.' : 'o‘z o‘lchashlaringizdan hisoblang.')}`).join('<br>'); };
    $('[data-equip]', main).addEventListener('click', () => { eqN = []; $$('.equip label', main).forEach((lb, i) => { const ch = $('input', lb).checked, need = !!L.equip[i][1]; lb.classList.remove('good', 'bad'); if (ch !== need) { eqN.push(i); lb.classList.add('bad'); } else if (ch) lb.classList.add('good'); }); const bad = eqN.length; if (eq === null) eq = bad === 0 ? 2 : bad <= 2 ? 1 : 0; eqfb.hidden = false; eqfb.className = 'fbk eqfb ' + (bad ? 'no' : 'ok'); eqChiz(); score(); });
    $('[data-help]', main).addEventListener('click', () => { lhelp.hidden = false; helpChiz(); });
    // til almashganda kiritilgan sonlar, tekshiruv natijasi va qator shartlari saqlanadi, faqat yozuvlar yangilanadi
    addEventListener('f8:lang', () => {
      $$('tr', tb).forEach((tr, i) => {
        $('[data-set]', tr).textContent = A('O‘rnatish'); $('[data-row]', tr).textContent = A('Tekshirish');
        L.cols.forEach((c, j) => { const td = tr.children[j + 1]; if (c[3] === 'set') { td.textContent = colVal(c, rows[i][c[0]] ?? L.p[c[0]]); return; } $('input', td).setAttribute('aria-label', `${i + 1}: ${A(c[1])}`); const w = $('.why', td); if (w && w._uz) w.textContent = A(w._uz); });
      });
      if (!eqfb.hidden) eqChiz(); if (!lhelp.hidden) helpChiz(); score();
    });
    const result = () => ({ date: today(), score: score(), xulosa: xul.value.trim(), tek: 'o‘qituvchi tekshiruvi kutilmoqda', rows: $$('tr', tb).map((tr, i) => Object.assign({}, rows[i], Object.fromEntries(L.cols.filter(c => c[3] !== 'set').map(c => [c[0], cell(tr, c[0]).value])))) });
    $('[data-labsave]', main).addEventListener('click', () => { const r = result(), arr = LS.json('lab:' + L.id, []); arr.push(r); LS.put('lab:' + L.id, arr.slice(-10)); say($('.lsave', main), 'ok', `Saqlandi. Avtomatik ball: ${r.score.reduce((a, b) => a + b, 0)}/8. Xulosa: o‘qituvchi tekshiruvi kutilmoqda.`); });
    $('[data-again]', main).addEventListener('click', () => { build(); say($('.lsave', main), 'info', 'Yangi variant: qator shartlari o‘zgardi. Oldin saqlangan natijalar o‘chmaydi.'); });
    $('[data-csv]', main).addEventListener('click', () => { const r = result(); download(L.id + '.csv', [csvRow([L.id, r.date]), csvRow(['№', ...L.cols.map(c => A(c[1]) + (c[2] ? ', ' + A(c[2]) : ''))]), ...r.rows.map((x, i) => csvRow([i + 1, ...L.cols.map(c => (c[3] === 'set' ? colVal(c, x[c[0]] ?? L.p[c[0]]) : x[c[0]]))])), csvRow([A('Avtomatik ball'), r.score.reduce((a, b) => a + b, 0) + ' / 8']), csvRow([A('Xulosa'), r.xulosa]), csvRow([A('Holat'), A(r.tek)])].join('\r\n')); });
    const dp = c => Math.max(0, Math.round(-Math.log10(2 * c[4]))), bir = c => (c[2] ? ' ' + c[2] : ''), of = k => L.cols.filter(c => c[3] === k);
    // namuna qator: hamma o'lchashi noldan farqli bo'lgan birinchi namoyish holati
    const nam = [1, 0, 2, 3].filter(i => L.demo[i]).map(i => { const p = Object.assign({}, L.p, L.demo[i][0]), t = truth(p), v = Object.assign({}, p); of('read').forEach(c => { v[c[0]] = +t[c[0]].toFixed(dp(c)); }); of('calc').forEach(c => { v[c[0]] = Function(...Object.keys(v), `return (${c[4]});`)(...Object.values(v)); }); return { p, v, ok: of('read').every(c => v[c[0]]) && of('calc').every(c => isFinite(v[c[0]])) }; }).find(x => x.ok);
    const steps = [[{}, `<b>Maqsad.</b> Bu ishda ${L.maqsad}.`], [{}, `<b>Jihozlar.</b> ${L.equip.filter(e => e[1]).map(e => `${e[0]}: ${e[2]}`).join('; ')}.`], [{}, `<b>Xavfsizlik.</b> ${L.xavf}`]]
      .concat(L.demo.map(([p, t], i) => [p, `<b>${i + 1}-kuzatish.</b> ${t}`]));
    if (nam) steps.push([nam.p, `<b>Namuna qator.</b> Berilgan: ${of('set').map(c => `${c[1]} = ${colVal(c, nam.p[c[0]])}${bir(c)}`).join(', ')}. Asbobdan o‘qiymiz: ${of('read').map(c => `${c[1]} = ${L3.fmt(nam.v[c[0]], dp(c))}${bir(c)}`).join(', ')}. Hisoblaymiz: ${of('calc').map(c => `${c[1]} = ${son(nam.v[c[0]])}${bir(c)}`).join(', ')}.`]);
    steps.push([null, '<b>Endi navbat Sizda.</b> Jihozlarni tanlang, har qatorni o‘zingiz o‘lchang, hisoblang va xulosa yozing. Jadvaldagi shartlar namunadagidan boshqacha bo‘lishi mumkin.']);
    initTushun({ root: main, V: () => V, base: L.p, key: 'labdemo:' + L.id, steps, start: () => V.set(Object.assign({}, L.p)) });
    build();
  }

  // ================= Natijalarim =================
  function initNatija(box) {
    const I = JSON.parse($('#f8ids').textContent); let csv = [];
    const draw = () => {
      csv = [['ID', 'Nomi', 'Ko‘rsatkich', 'Qiymat'].map(A)]; const by = {}; LS.keys().forEach(k => { const m = k.match(/^f8m:m:(.+):([^:]+)$/); if (m) (by[m[1]] = by[m[1]] || []).push(LS.json(k.slice(4), {})); });
      // Asosiy 51 dars: test «quiz:n<mavzu>» kalitida, mashq va masalalar «ms:<sahifa>-<mavzu>:v1» kalitida (uni js/masala.js yozadi)
      const J = { t: 0, m: [0, 0], s: [0, 0] }, yech = (b, n) => Object.values(LS.json(`ms:${b}-${n}:v1`, {}).S || {}).filter(x => x && x.ok).length;
      const asosiy = `<h3>${A('Mavzular')}</h3><div class="tw"><table class="t"><thead><tr>${['Mavzu', 'Test (eng yaxshi)', 'Mashq daftari', 'Masalalar'].map(x => `<th>${A(x)}</th>`).join('')}</tr></thead><tbody>${I.asosiy.map(([n, title, mj, sj]) => {
        const t = `${n}. ${title}`, q = LS.json('quiz:n' + n, null), m = yech('mashq', n), s = yech('masala', n); J.t += q ? q.best : 0; J.m[0] += m; J.m[1] += mj; J.s[0] += s; J.s[1] += sj;
        csv.push([n, A(t), A('test, eng yaxshi'), q ? `${q.best} / 10` : ''], [n, '', A('test, birinchi urinish'), q ? `${q.first} / 10` : ''], [n, '', A('mashq daftari'), `${m} / ${mj}`], [n, '', A('masalalar'), `${s} / ${sj}`]);
        return `<tr><td><a href="mavzu-${n.replace('.', '-')}.html">${A(t)}</a></td><td>${q ? q.best + '/10' : '—'}</td><td>${m}/${mj}</td><td>${s}/${sj}</td></tr>`;
      }).join('')}</tbody></table></div>`;
      const tot = { s: [0, 0], a: 0, ind: 0, first: 0, help: 0, self: 0, selfRe: 0, all: 0, auto: 0 }; let h = `<div class="tw"><table class="t"><thead><tr>${['Mavzu', 'Qadamlar', 'Taxminlar', 'Test (eng yaxshi)', 'Tekshirilgan', 'Mustaqil', 'Yordam bilan', 'O‘zim baholadim'].map(x => `<th>${A(x)}</th>`).join('')}</tr></thead><tbody>`;
      I.topics.forEach(([id, n, title, file, rids]) => {
        const steps = rids.reduce((a, r) => a + (+(LS.get('st:' + r) ?? -1) + 1), 0), sm = rids.length * 7, tx = rids.filter(r => LS.get('tx:' + r) != null).length, q = LS.json('quiz:' + id, null); let ok = 0, ind = 0, hp = 0, self = 0, all = 0, auto = 0;
        I.probs.filter(p => p[1] === id).forEach(p => { all += p[2]; auto += p[3]; (by[p[0]] || []).forEach(o => { if (o.self === 'ok') self++; else if (o.self) tot.selfRe++; if (o.ok) { ok++; if (o.h) hp++; else ind++; if (o.first) tot.first++; } }); });
        tot.s[0] += steps; tot.s[1] += sm; tot.a += ok; tot.ind += ind; tot.help += hp; tot.self += self; tot.all += all; tot.auto += auto; const t = `${n}. ${title}`;
        h += `<tr><td><a href="${file}">${A(t)}</a></td><td><div class="bar" role="img" aria-label="${steps}/${sm}"><i style="width:${Math.round(steps / sm * 100)}%"></i></div>${steps}/${sm}</td><td>${tx}/${rids.length}</td><td>${q ? q.best + '/10' : '—'}</td><td>${ok}/${auto}</td><td>${ind}</td><td>${hp}</td><td>${self}/${all - auto}</td></tr>`;
        csv.push([id, A(t), A('qadamlar'), `${steps} / ${sm}`], [id, '', A('taxminlar'), `${tx} / ${rids.length}`], [id, '', A('test, eng yaxshi'), q ? `${q.best} / 10` : ''], [id, '', A('test, birinchi urinish'), q ? `${q.first} / 10` : ''], [id, '', A('tekshirilgan bandlar'), `${ok} / ${auto}`], [id, '', A('mustaqil yechilgan'), ind], [id, '', A('yordam bilan yechilgan'), hp], [id, '', A('o‘zi baholagan'), `${self} / ${all - auto}`]);
      });
      h += `</tbody></table></div><h3>${A('3D laboratoriya')}</h3><div class="tw"><table class="t"><thead><tr>${['Ish', 'Kuzatildi', 'Urinishlar', 'Avtomatik ball', 'Xulosa', 'Oxirgi sana'].map(x => `<th>${A(x)}</th>`).join('')}</tr></thead><tbody>`;
      I.labs.forEach(([id, title, file]) => { const a = LS.json('lab:' + id, []), l = a[a.length - 1], best = a.length ? Math.max(...a.map(r => r.score.reduce((x, y) => x + y, 0))) + '/8' : '—'; h += `<tr><td><a href="${file}">${A(title)}</a></td><td>${LS.get('labdemo:' + id) ? A('ha') : '—'}</td><td>${a.length}</td><td>${best}</td><td>${l ? A(l.xulosa ? 'o‘qituvchi tekshiruvi kutilmoqda' : 'yozilmagan') : '—'}</td><td>${l ? l.date : '—'}</td></tr>`; csv.push([id, A(title), A('avtomatik ball'), best.replace('/', ' / ')], [id, '', A('urinishlar'), a.length], [id, '', A('xulosa'), l ? l.xulosa : '']); });
      h += '</tbody></table></div>';
      const card = (a, b, c) => `<div class="stat"><b>${a}</b><span>${A(b)}</span><small>${A(c)}</small></div>`;
      box.innerHTML = `<div class="stats">${card(`${J.t}/${I.asosiy.length * 10}`, 'nazorat testi', 'eng yaxshi urinish')}${card(J.m.join('/'), 'mashq daftari', 'to‘g‘ri yechilgan')}${card(J.s.join('/'), 'masalalar', 'to‘g‘ri yechilgan')}</div>${asosiy}<h3>${A('Reja bandlari (3D)')}</h3><div class="stats">${card(`${tot.a}/${tot.auto}`, 'avtomatik tekshirilgan band', 'to‘g‘ri yechilgan')}${card(tot.first, 'birinchi urinishda', 'yordamsiz to‘g‘ri')}${card(tot.ind, 'mustaqil', 'yordamsiz yechilgan')}${card(tot.help, 'yordam bilan', 'maslahat yoki yechim ochilgan')}${card(`${tot.self}/${tot.all - tot.auto}`, 'o‘zim baholagan', 'dastur tekshirmagan ochiq javoblar')}${card(`${tot.s[0]}/${tot.s[1]}`, 'reja qadami', 'ochib chiqilgan')}</div>` + h;
      csv.push(['', A('Jami'), A('birinchi urinishda to‘g‘ri'), tot.first], ['', '', A('mustaqil yechilgan'), tot.ind], ['', '', A('yordam bilan yechilgan'), tot.help]);
    };
    draw(); addEventListener('f8:lang', draw);
    $('[data-csvall]').addEventListener('click', () => download('fizika-8-natijalar.csv', csv.map(csvRow).join('\r\n')));
    const ask = $('.wipe-ask'); $('[data-wipe]').addEventListener('click', () => { ask.hidden = false; $('[data-wipe-no]').focus(); }); $('[data-wipe-no]').addEventListener('click', () => { ask.hidden = true; $('[data-wipe]').focus(); }); $('[data-wipe-ok]').addEventListener('click', () => { LS.wipe(); ask.hidden = true; draw(); $('[data-wipe]').focus(); });
  }

  // ================= To'liq oynadagi model =================
  function initFull(h) {
    const T = JSON.parse($('#sahnalar').textContent), P = manzil(), sc = T[P.get('sahna')] ? P.get('sahna') : 'om', [n, title, file, ctl, def] = T[sc], b = $('[data-back]'), pr = P.get('mode') === 'practice'; b.href = (pr ? file.replace('mavzu-', 'mashq-') : file) + '#model3d';
    const v = document.createElement('div'); v.className = 'v3'; v.dataset.scene = sc; v.dataset.p = JSON.stringify(def); v.dataset.ctl = ctl; if (pr) v.dataset.practice = 'F8-X-' + sc; h.appendChild(v); L3.ensure(v);
    const lab = () => { b.textContent = A(`${n}. ${title}`); $('.mtitle').textContent = A(L3.S[sc].title) + ' (3D)'; }; lab(); addEventListener('f8:lang', lab);
    addEventListener('hashchange', () => { const Y = manzil(); if (T[Y.get('sahna')] && (Y.get('sahna') !== sc || (Y.get('mode') === 'practice') !== pr)) location.reload(); }); // manzilda boshqa sahna yozilsa, o'sha ochiladi
  }

  // lab3d modellari tarjima lug'ati yuklangach chiziladi — sahifa qismlari shundan keyin ulanadi
  document.addEventListener('DOMContentLoaded', () => (window.F8I ? F8I.ready : Promise.resolve()).then(() => {
    const fh = $('[data-sahna-host]'); if (fh) initFull(fh);
    $$('.reja').forEach(initReja); initCards(); $$('.quiz[data-tid]').forEach(initQuiz); $$('.v3[data-practice]').forEach(initPractice); $$('[data-tour]').forEach(initTour); $$('[data-zichlik]').forEach(initZichlik); $$('[data-mini]').forEach(initMini);
    const page = location.pathname.split('/').pop() || 'index.html';
    $$('.doc-sec > .sub[data-ans]').forEach(s => initSub(s, 'x:' + page + ':' + band(s)));
    $$('[data-save]').forEach(e => draft(e, 'dr:' + e.dataset.save)); $$('.xm[data-xm]').forEach(x => { const t = $('textarea', x); if (t) draft(t, 'xm:' + x.dataset.xm); });
    const f = $('form.mfilter'); if (f) initFilter(f); const lm = $('main[data-lab]'); if (lm) initLab(lm); const nb = $('.natija'); if (nb) initNatija(nb);
    $$('[data-print]').forEach(b => b.addEventListener('click', () => window.print()));
    if (!LSOK && $('main')) { const w = document.createElement('div'); w.className = 'f8-notice'; w.setAttribute('role', 'status'); const s = () => { w.textContent = A('Brauzer xotirasi yopiq: natijalar faqat shu sahifa ochiq turganda saqlanadi.'); }; s(); addEventListener('f8:lang', s); $('main').prepend(w); }
    // til almashganda ochiq turgan izohlar ham yangilanadi
    addEventListener('f8:lang', () => $$('.fbk').forEach(e => { if (e._uz && !e.hidden) e.innerHTML = A(e._uz) + (e._why ? ' ' + e.dataset.why : ''); }));
    addEventListener('f8:lang', () => $$('.mcard').forEach(badge));
    // havola bilan ochilgan topshiriq yopiq blok ichida bo'lsa, ochiladi
    const openHash = () => { const t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1))); if (!t) return; let d = t.closest('details'); while (d) { d.open = true; d = d.parentElement.closest('details'); } if (t.classList.contains('mcard')) t.hidden = false; setTimeout(() => t.scrollIntoView(), 60); };
    openHash(); addEventListener('hashchange', openHash); document.documentElement.classList.add('f8-ready');
  }));
})();
