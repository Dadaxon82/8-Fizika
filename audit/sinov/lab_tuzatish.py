# -*- coding: utf-8 -*-
"""Tasdiqlangan laboratoriya tuzatishlari: 1.7 (F-036), 1.8 (F-039), 6.5 (F-433, F-434), 6.9 (F-469). Asbob ko'rsatishi shu faylda yozilgan mustaqil hisob bilan solishtiriladi.
Ishlatish: python lab_tuzatish.py"""
import math, re
from yadro import *
TIL = ('uz', 'ru', 'en')
HOLAT = r"""async ([p, t]) => { const o = __lab.oz, kut = () => new Promise(r => setTimeout(r, 40)); o.qayta(); await kut(); const ok = o.ornat(p); o.boshla(); let q = 0; while (q < t - 1e-9 && o.holat === 'ishlayapti') { o.qadam(Math.min(.5, t - q)); q += .5; } const holat = o.holat, vaqt = o.vaqt, r = o.oqilar(); o.pauza(); await kut(); window.dispatchEvent(new Event('resize')); await new Promise(r => setTimeout(r, 250)); return { ok, r, vaqt, holat, tmax: o.tmax, ekr: [...document.querySelectorAll('.nl .n2-ekr')].map(e => e.textContent.trim()) }; }"""
# 1-bosqich oxirigacha varaqlanadi, 2-bosqich ochiladi, faraz to'ldiriladi
YOL = r"""() => { const n = x => document.querySelector('.nl ' + x); let q = 0; while (n('[data-b="1"]').disabled && q++ < 20) n('[data-a=keyin]').click(); n('[data-b="1"]').click(); document.querySelectorAll('.nl [data-f]').forEach(e => { if (e.tagName === 'SELECT') e.selectedIndex = 1; else e.value = 'sinov farazi'; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); }); n('.n2-ekr').scrollIntoView({ block: 'center', behavior: 'instant' }); }"""
yaq = lambda a, b, d: a is not None and abs(a - b) <= d
async def sinov(s, m, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'mavzu-{m}.html?lang={til}', '!!window.__lab'); H = lambda p, t: pg.evaluate(HOLAT, [p, t]); await pg.evaluate("()=>{const b=document.querySelector('.nl [data-a=\"2d\"]');if(!document.querySelector('.nl .n2-ekr'))b.click()}"); await pg.wait_for_function("!!document.querySelector('.nl .n2-ekr')", timeout=8000); await pg.evaluate("()=>document.querySelector('.nl .n2-ekr').scrollIntoView({block:'center',behavior:'instant'})"); await pg.wait_for_timeout(300); M = m.replace('-', '.')
    S = lambda ad, qadam, kut, x, ok: s.yoz(f'LABT-{M}-{ad}-{til}', f'mavzu-{m}.html', til, qadam, kut, f"{', '.join(f'{k} = {round(v, 3)}' for k, v in x['r'].items())}; t = {x['vaqt']:.1f} s; holat «{x['holat']}»; ekranlar: {' | '.join(x['ekr'])}", ok, hash='#lab', rejim='laboratoriya tuzatishi')
    if m == '1-7':
        x = await H({'v': 'izo', 'm': 250}, 1500); g, C = .35, .25 * 4186 + 60; t = -C / g * math.log(1 - 75 * g / 270); E = 300 * t / 1000
        S('chegara', 'Namatli idish, 250 g suv, tajriba oxirigacha', f'Suv 95 °C ga yetganda to‘xtaydi: t = {t:.0f} s, E = 300 W · t = {E:.1f} kJ, keyin o‘zgarmaydi', x, x['holat'] == 'tugadi' and yaq(x['vaqt'], t, 1) and yaq(x['r']['t2'], 95, .15) and yaq(x['r']['E'], E, .6))
        x = await H({'v': 'izo', 'm': 250}, 300); T = 20 + 270 / g * (1 - math.exp(-g * 300 / C)); S('oraliq', 'Namatli idish, 250 g suv, 300 s', f'T = 20 + (270/G)(1 − e^(−Gt/C)) = {T:.1f} °C, E = 90,0 kJ', x, yaq(x['r']['t2'], T, .15) and yaq(x['r']['E'], 90, .2))
    elif m in ('6-5', '6-9'):  # o'quvchi yo'li: 2D ko'rinish, tugma bosiladi, ekran real vaqtda o'qiladi
        await pg.evaluate(YOL); await pg.wait_for_timeout(200); OL = "()=>{const o=__lab.oz;return{r:o.oqilar(),vaqt:o.vaqt,holat:o.holat,ekr:[...document.querySelectorAll('.nl .n2-ekr')].map(e=>e.textContent.trim())}}"; bos = lambda a: pg.evaluate("a=>document.querySelector(`.nl [data-a=\"${a}\"]`).click()", a)
        if m == '6-5':
            await bos('bosh'); await pg.wait_for_function('__lab.oz.vaqt>2', timeout=9000); x = await pg.evaluate(OL); S('tok-bor', '«Tokni ulash» bosiladi, 2 s', 'Ampermetr ekranida tok kuchi (nol emas)', x, x['ekr'][0] not in ('0,00', '0.00', '—') and yaq(float(x['ekr'][0].replace(',', '.')), x['r']['I'], .06))
            await pg.wait_for_function('__lab.oz.vaqt>6', timeout=9000); x = await pg.evaluate(OL); S('tok-ochdi', 'Tok 4-sekundda o‘chadi, 6 s', 'Ampermetr ekrani 0,00 A, jadvalga o‘chguncha bo‘lgan tok yoziladi', x, x['ekr'][0] in ('0,00', '0.00') and x['r']['I'] > 0)
        else:
            for v, T in (('bat', None), ('a50', 20.0), ('a60', 16.7)):
                await bos('qayta'); await pg.evaluate("v=>{const L=__lab.L,i=L.variant.findIndex(x=>x.id===v);document.querySelectorAll('.nl [data-v]').length?document.querySelector(`.nl [data-v=\"${v}\"]`).click():__lab.oz.ornat({v})}", v); await bos('bosh'); await pg.wait_for_function('__lab.oz.vaqt>.8', timeout=9000); x = await pg.evaluate(OL); e = x['ekr'][-1]
                S('davr-' + v, f'Manba «{v}» tanlanadi, asboblar yoqiladi', 'Davr ekranida «—» (0 ms emas)' if T is None else f'T = 1/f = {T} ms', x, e.startswith('—') if T is None else yaq(float(re.sub(r'[^\d.,]', '', e).replace(',', '.') or 'nan'), T, .11))
    elif m == '1-8':
        x = await H({'v': 'st', 'm1': 100, 't1': 60, 'm2': 100, 't2': 15}, 300); S('stakan', 'Stakan, 100 g 60 °C va 100 g 15 °C, 300 s', 'Model o‘zgarmagan, yo‘qotish koeffitsiyenti (1,6 W/°C) va tezlashtirilgani o‘qituvchi sahifasida yozilgan', x, yaq(x['r']['t'], 29.1, .4))
    await cx.close()
if __name__ == '__main__':
    s = Sinov('lab-tuzatish', 3)
    for m in ('1-7', '1-8', '6-5', '6-9'):
        for t in TIL if m in ('6-5', '6-9') else ('uz',): s.qosh(sinov, m, t)
    s.yur()
