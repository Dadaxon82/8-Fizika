/* Bosh sahifadagi qidiruv. Ro‘yxat bosh-malumot.js dagi window.BOSH dan olinadi:
   m — mavzular [raqam, uz, ru, en], a — atamalar [mavzu raqami, bo‘lim id si, uz, ru, en].
   Havola shu sahifadagi mavzu qatoridan olinadi, natija tanlangan tilda chiqadi. */
(() => {
  'use strict';
  const D = document, joy = D.getElementById('qidiruv'), M = window.BOSH;
  if (!joy || !M) return;
  const maydon = joy.querySelector('input'), natija = joy.querySelector('.toclist');
  const SOZ = {
    mavzu: ['mavzu', 'тема', 'topic'],
    atama: ['atama', 'термин', 'term'],
    yoq: ['Hech narsa topilmadi. Boshqa so‘z bilan urinib ko‘ring.', 'Ничего не найдено. Попробуйте другое слово.', 'Nothing found. Try another word.'],
  };
  if (window.YAF_ALIF) for (const k in SOZ) SOZ[k][0] = window.YAF_ALIF.toNew(SOZ[k][0]); // yangi alifbodagi kitoblar uchun
  const til = () => {
    const b = D.querySelector('.lang-switch [aria-pressed="true"]');
    return Math.max(0, ['uz', 'ru', 'en'].indexOf(((b && b.dataset.lang) || D.documentElement.lang).slice(0, 2)));
  };
  // Eski va yangi alifbo, tutuq belgisining har xil yozilishi bir xil topiladi
  const norm = (s) => s.toLowerCase().replace(/[‘’ʻʼ'`]/g, '').replace(/ö/g, 'o').replace(/ğ/g, 'g').replace(/ş/g, 'sh').replace(/ç/g, 'ch').replace(/ё/g, 'е').replace(/\s+/g, ' ').trim();
  const qator = (r) => D.getElementById('n' + r.replace('.', '-'));
  const el = (teg, sinf, matn) => { const e = D.createElement(teg); if (sinf) e.className = sinf; e.textContent = matn; return e; };
  function havola(r, bolim) {
    const h = qator(r).querySelector('.mvl.a').getAttribute('href');
    return !bolim ? h : h[0] === '#' ? '#' + bolim : h.split('#')[0] + '#' + bolim;
  }
  function chiz() {
    const s = norm(maydon.value), L = til();
    natija.replaceChildren();
    if (s.length < 2) return;
    const T = [
      ...M.m.filter((x) => x[0] === s || norm(x.slice(1).join(' ')).includes(s)).map((x) => [havola(x[0]), x[0], x[L + 1], SOZ.mavzu[L]]),
      ...M.a.filter((x) => norm(x.slice(2).join(' ')).includes(s)).map((x) => [havola(x[0], x[1]), '', x[L + 2] || x[2], SOZ.atama[L] + ' · ' + x[0]]),
    ].slice(0, 20);
    if (!T.length) { natija.append(el('li', 'muted', SOZ.yoq[L])); return; }
    for (const [h, raqam, nom, tur] of T) {
      const li = el('li', '', ''), a = el('a', '', raqam ? '' : nom);
      a.href = h;
      if (raqam) a.append(el('b', '', raqam), ' ' + nom);
      li.append(a, ' ', el('span', 'muted', tur));
      natija.append(li);
    }
  }
  maydon.addEventListener('input', chiz);
  new MutationObserver(chiz).observe(D.documentElement, { attributes: true, attributeFilter: ['lang'] });
  chiz(); // sahifa orqaga qaytarilganda brauzer tiklagan matn uchun
})();
