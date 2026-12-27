# -*- coding: utf-8 -*-
"""Hamma mashq/masala sahifasi x 3 til: har topshiriqni ochadi, bo'sh/noto'g'ri/to'g'ri javobni tekshirgichdan o'tkazadi, matn tilini va belgilarni tekshiradi.
«Yangi vaziyat» savolining to'g'ri javobi fayldan emas, fizika_avto.py mustaqil hisobidan olinadi.
Ishlatish: python -X utf8 topshiriq.py <baza> <natija.json> <regex> [ish] [fizika.json]"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, json, sys, re, glob, os, time
from playwright.async_api import async_playwright
BASE, OUT, RX = sys.argv[1:4]; ISH = int(sys.argv[4]) if len(sys.argv) > 4 else 3; ROOT = ILDIZ
PG = [os.path.basename(p) for p in sorted(glob.glob(ROOT + '/ma*-*-*.html')) if re.match(r'(mashq|masala)-', os.path.basename(p)) and re.search(RX, os.path.basename(p))]
ARGS = ['--disable-3d-apis'] if os.environ.get('YOQ3D') else ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']
FIZ = sys.argv[5] if len(sys.argv) > 5 else NATIJA + '/fizika.json'
YJ = {f"{r['bet']}:{r['id']}": r['yangi_javob'] for r in json.load(open(FIZ, encoding='utf-8')) if 'yangi_javob' in r}
JS = r'''async ([lang, YJ]) => {
  const M = window.__ms, out = [], W = ms => new Promise(r => setTimeout(r, ms)), N = s => (s || '').replace(/\s+/g, ' ').trim(), $ = s => document.querySelector('.ms-item.och ' + s);
  const sci = v => { if (v === 0) return '0'; const [a, b] = v.toExponential(11).split('e'); const m = String(+a); return +b === 0 ? m : `(${m}·10^(${+b}))`; };
  const txt = el => { if (!el) return []; const o = [], w = document.createTreeWalker(el, 4); let n; while (n = w.nextNode()) { const t = N(n.data), p = n.parentElement; if (!t || p.closest('.katex,script,style,textarea,option')) continue; if (/\p{L}{2,}/u.test(t)) o.push(t); } return o; };
  const click = s => { const b = $(s); if (b && !b.disabled) { b.click(); return true; } return false; };
  for (const q of M.tp.M) {
    const r = { id: q.id, tur: q.tur, e: [] }; out.push(r);
    try {
      if (!M.ochiq || M.ochiq.id !== q.id) M.och(q.id); await W(60);
      r.sel = document.querySelectorAll('.ms .lang-switch, .ms [data-lang]').length;
      if (q.tj) M.S()[q.id].tj = q.tj.max; if (q.sahna === 'tajriba') M.S()[q.id].tj = 1200;
      const st = () => M.S()[q.id], msg = () => N(($('.ms-xabar') || {}).textContent), er = () => N(($('.ms-xato') || {}).textContent);
      const U = u => M.K && M.K.h && M.K.h.b ? N(M.K.h.b(u)) : u, L = (v, k = 7) => { let s = String(+v.toPrecision(k)); if (/e/.test(s)) s = sci(+s).replace(/^\(|\)$/g, '').replace(/\((-?\d+)\)?$/, '$1'); return lang === 'en' ? s : s.replace('.', ','); };
      // 1) bo'sh javob
      click('[data-a=tek]'); r.bosh = er() || msg(); if (!r.bosh) r.e.push('bo‘sh javobga xabar yo‘q'); if ($('.ms-okb')) r.e.push('bo‘sh javob qabul qilindi');
      // 2) yordam
      for (let i = 0; i < 3; i++) click('[data-a=yor]'); r.yor = document.querySelectorAll('.ms-item.och .ms-yor p').length; if (r.yor !== 3) r.e.push('yordam ' + r.yor + '/3');
      if (q.model) {
        // ijodiy topshiriq: shartni qanoatlantiradigan tanlovni topish
        if (q.erk) { const s = st().er, z = q.erk.map(e => e.v ? e.v.map((_, i) => i) : (() => { const a = []; for (let x = e.r[0]; x <= e.r[1] + 1e-9; x += e.r[2]) a.push(+x.toFixed(6)); return a; })()); let top = null, n = 0, soni = 0;
          const rec = (i, a) => { if (i === z.length) { q.erk.forEach((e, k) => s[e.s] = a[k]); n++; const v = Math.abs(M.etalon(M.model(q)) / M.bf(q.model.x.u)); if (!q.chek || (v >= q.chek.lo && v <= q.chek.hi)) { soni++; if (!top) top = [...a]; } return; } for (const x of z[i]) rec(i + 1, [...a, x]); };
          const bosh = { ...s }; const v0 = Math.abs(M.etalon(M.model(q)) / M.bf(q.model.x.u)); r.boshlangich = v0; r.bosh_mos = !q.chek || (v0 >= q.chek.lo && v0 <= q.chek.hi); rec(0, []); r.tanlov = [n, soni]; if (!top) { r.e.push('shartni qanoatlantiradigan tanlov yo‘q'); Object.assign(s, bosh); } else q.erk.forEach((e, k) => s[e.s] = top[k]); st().em = 'Bu sinov savoli: javob shartga mos keladimi, qancha chiqadi?'; }
        if (q.ijod && st().tan) { const t = st().tan; let ok = false; for (let x = 0; x < q.ijod.modda.length && !ok; x++) { const d = q.ijod.modda[x]; for (let m = q.ijod.m[0]; m <= Math.min(q.ijod.m[1], d.max || 1e9) && !ok; m += q.ijod.m[2]) { t.x = x; t.m = m; const dt = q.ijod.t2 ? t.t2 - t.t1 : q.ijod.dt; const R = q.ijod.tekshir({ c: d.c, max: d.max, m, dt, Q: d.c * m * dt, t1: t.t1, t2: t.t2 }); if (!R) ok = true; } } t.matn = 'Bu sinov savoli: qancha issiqlik kerak bo‘ladi?'; r.tanlov = [null, ok]; }
        const m = M.model(q), v = M.etalon(m), vs = M.etalon({ ...m, ber: m.ber.map(b => ({ ...b, si: b.si * (b.siu && b.siu !== '1' ? M.bf(b.siu) : 1) })) }), hos = Object.fromEntries(Object.keys(m.hosila || {}).map(k => [k, M.etalon({ ...m, ifoda: m.hosila[k] })])), QN = { ...hos, ...Object.fromEntries(m.ber.map(b => [b.s, b.si])) }, sy = Object.keys(QN).sort((a, b) => b.length - a.length), qs = x => (x < 0 ? '(-' + sci(-x) + ')' : sci(x)); if (!Number.isFinite(v)) r.e.push('etalon ' + v);
        let ex = '', i = 0; while (i < m.ifoda.length) { const s = sy.find(s => m.ifoda.startsWith(s, i)); if (s) { ex += qs(QN[s]); i += s.length; } else ex += m.ifoda[i++]; }
        const I = st().i; I.ber = m.ber.map(b => ({ s: b.s, q: L(b.v) + (b.u === '1' ? '' : ' ' + U(b.u)) })); I.top = m.x.s; I.si = {}; m.ber.forEach(b => { if (b.u !== b.siu) I.si[b.s] = sci(b.si).replace(/^\((.*)\)$/, '$1').replace(/\((-?\d+)\)/, '$1') + (b.siu === '1' ? '' : ' ' + U(b.siu)); });
        I.formula = m.x.s + ' = ' + m.ifoda; I.ifoda = ''; I.qoy = ex; I.xulosa = q.xulosa ? q.xulosa.t : null;
        const f = M.bf(m.x.u), jv = vs / f, tol = m.tol || .02, bir = m.x.u === '1' ? '' : ' ' + U(m.x.u); I.hisob = L(v); I.javob = L(jv) + (m.x.u === '1' ? '' : ' ' + U(m.x.u)); r.kiritilgan = { ber: I.ber.map(b => b.s + '=' + b.q), si: I.si, qoy: ex, javob: I.javob };
        // 3) noto'g'ri javob
        const j = I.javob; I.javob = L(jv * 1.5 + (jv ? 0 : 1)) + (m.x.u === '1' ? '' : ' ' + U(m.x.u)); click('[data-a=tek]'); r.notogri = er() || msg(); if ($('.ms-okb')) r.e.push('noto‘g‘ri javob qabul qilindi'); else if (!r.notogri) r.e.push('noto‘g‘ri javobga xabar yo‘q');
        // 4) to'g'ri javob
        I.javob = j; click('[data-a=tek]'); r.f = f; if (!$('.ms-okb')) { r.e.push('to‘g‘ri javob rad etildi: ' + (er() || msg())); r.rad = j; } r.ok = !!$('.ms-okb');
        // 5a) chegaralar: ruxsat ichida qabul, tashqarisida rad; SI dagi son javob birligi bilan yozilsa — rad
        for (const [n, x, kerak] of [['chegara ichi', jv * (1 + .9 * tol), true], ['chegara tashi', jv * (1 + 1.15 * tol), false], ...(Math.abs(f - 1) > 1e-9 ? [['SI soni noto‘g‘ri birlikda', vs, false], ['ko‘paytuvchi ikki marta', vs * f, Math.abs(f * f - 1) < tol]] : [])]) { I.javob = L(x) + bir; click('[data-a=tek]'); if (!!$('.ms-okb') !== kerak) r.e.push(n + ': ' + I.javob + ' → ' + (er() || msg() || 'qabul')); }
        I.javob = j; click('[data-a=tek]');
      } else {
        const s = st(); s.sifat = q.sifat.map(x => (x.t + 1) % x.v.length); click('[data-a=tek]'); r.notogri = er() || msg(); if ($('.ms-okb')) r.e.push('noto‘g‘ri javob qabul qilindi'); s.sifat = q.sifat.map(x => x.t); click('[data-a=tek]'); if (!$('.ms-okb')) r.e.push('to‘g‘ri javob rad etildi: ' + (er() || msg()));
      }
      // 5) yangi vaziyat
      if ($('.ms-yangi')) { const y = q.yangi, s = st(), yj = Math.abs(YJ[location.pathname.split('/').pop().replace('.html', '') + ':' + q.id]) * Math.sign(y.javob || 1), fb = () => N($('.ms-yfb').textContent); if ('shart' in y) { const u = q.model.x.u === '1' ? '' : ' ' + U(q.model.x.u); s.yangi = L(yj * 1.3) + u; click('[data-a=ytek]'); r.y_no = fb(); if (st().yangiOk) r.e.push('yangi: noto‘g‘ri qabul qilindi'); if (u && u.trim() !== '%') { s.yangi = L(yj); click('[data-a=ytek]'); if (st().yangiOk) r.e.push('yangi: birliksiz javob qabul qilindi'); } s.yangi = L(yj) + u; click('[data-a=ytek]'); if (!st().yangiOk) r.e.push('yangi: to‘g‘ri rad etildi (' + s.yangi + ') ' + fb()); } else { s.yangi = String((y.t + 1) % y.v.length); click('[data-a=ytek]'); if (st().yangiOk) r.e.push('yangi: noto‘g‘ri qabul qilindi'); s.yangi = String(y.t); click('[data-a=ytek]'); if (!st().yangiOk) r.e.push('yangi: to‘g‘ri rad etildi'); } } else r.e.push('yangi vaziyat bo‘limi ochilmadi');
      const el = document.querySelector('.ms-item.och'); r.matn = [...new Set(txt(el))]; r.yech = N(($('.ms-yech') || {}).textContent); r.kx = [...el.querySelectorAll('.katex-error')].map(x => x.textContent.slice(0, 60)); if (r.kx.length) r.e.push('KaTeX: ' + r.kx[0]); const all = el.innerText; if (/undefined|NaN|\[object/.test(all)) r.e.push('undefined/NaN matnda'); if (/\\\(|\\dfrac/.test(all)) r.e.push('xom LaTeX');
    } catch (x) { r.e.push('ISTISNO ' + String(x && x.stack || x).slice(0, 220)); }
  }
  r2 = N((document.querySelector('.ms-natija') || {}).textContent); return { t: out, natija: r2, miss: lang === 'uz' ? [] : [...F8I.missing] };
}'''
async def main():
    t0 = time.time(); R = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(channel='chromium', headless=True, args=ARGS); Q = asyncio.Queue(); [Q.put_nowait((x, l)) for x in PG for l in ('uz', 'ru', 'en')]
        async def w(k):
            while not Q.empty():
                x, l = Q.get_nowait(); cx = await br.new_context(viewport={'width': 1366, 'height': 768}); pg = await cx.new_page(); er = []; pg.on('pageerror', lambda e: er.append('PE ' + str(e)[:200])); pg.on('console', lambda m: er.append(m.type + ' ' + m.text[:200]) if m.type in ('error', 'warning') else None)
                try: await pg.goto(BASE + x + '?lang=' + l, wait_until='load', timeout=45000); await pg.wait_for_function('!!window.__ms && document.documentElement.classList.contains("f8-ready")', timeout=20000); d = await pg.evaluate(JS.replace('r2 =', 'const r2 ='), [l, YJ])
                except Exception as e: d = {'t': [], 'xato': str(e)[:300]}
                d['kons'] = er; R[x + '|' + l] = d; await cx.close()
        await asyncio.gather(*[w(i) for i in range(ISH)]); await br.close()
    json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False); n = sum(len(v['t']) for v in R.values()); bad = [(k, t['id'], e) for k, v in R.items() for t in v['t'] for e in t['e']]
    print('holat', len(R), 'topshiriq-til', n, 'nuqson', len(bad), 'sahifa xatosi', [(k, v['xato']) for k, v in R.items() if 'xato' in v][:5], round(time.time() - t0, 1), 's'); [print('  ', *b) for b in bad[:25]]
asyncio.run(main())
