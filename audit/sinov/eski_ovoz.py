# -*- coding: utf-8 -*-
"""Bayon yangrab turganda til almashtirilsa nima bo'ladi? Holat 0; 0,4; 2; 5 s da yoziladi (kutilgan natijasiz, faqat kuzatuv).
Dastlabki va joriy nusxada bir xil yuritiladi: F8_BAZA=... python eski_ovoz.py
Boshqa mavzuning laboratoriya moduli bilan (faqat ikki ovoz holatlari, ruscha): python eski_ovoz.py 2-1"""
import sys
from yadro import *
MV = sys.argv[1] if len(sys.argv) > 1 else '1-1'; LAB = '__namuna' if MV == '1-2' else '__lab'; ID = 'OVK-' if MV == '1-1' else f'OVK-{MV}-'
KET = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}
NZ = '()=>__OV.faol().au>0||speechSynthesis.speaking'  # nazariya eshitilyapti: yozuv (1.1) yoki qurilma ovozi
async def kuzat(s, sah, tayyor, bosish, holat, til, ad):
    cx = await s.kontekst(skriptlar=(ILGAK, "Object.defineProperty(window,'speechSynthesis',{value:undefined})")); pg = await s.sahifa(cx, sah.replace('TIL', til), tayyor)
    for b in bosish:
        if callable(b): await b(pg)
        else: await pg.click(b)
        await pg.wait_for_timeout(500)
    await pg.wait_for_function('__OV.faol().wa===1', timeout=9000); await pg.wait_for_timeout(500); H = f"()=>({{ov:__OV.faol().wa,fayl:(__OV.rng.slice(-1)[0]||[''])[0].split('/').pop(),h:({holat})()}})"; L = [('oldin', await pg.evaluate(H))]
    await pg.evaluate("l=>document.querySelector(`.lang-switch [data-lang=${l}]`).click()", KET[til]); L.append(('darhol', await pg.evaluate(H)))
    for t in (400, 1600, 3000): await pg.wait_for_timeout(t); L.append((f'+{t}', await pg.evaluate(H)))
    a, z = L[0][1], L[-1][1]; ok = z['ov'] == 1 and z['fayl'].endswith(f'-{KET[til]}.mp3') and (L[1][1]['ov'] == 0 or L[1][1]['ov'] == 1 and L[1][1]['fayl'].endswith(f'-{KET[til]}.mp3'))  # darhol: jim yoki allaqachon yangi tildagi bitta ovoz
    s.yoz(f'OVK-{ad}-{til}', sah.split('?')[0], KET[til], f'{ad}: bayon yangrab turganda {til.upper()} → {KET[til].upper()}', 'eski ovoz darhol to‘xtaydi, 5 s ichida yangi tildagi yozuv yangraydi', '; '.join(f'{k}: manba {v["ov"]}, {v["fayl"]}, {v["h"]}' for k, v in L), ok, rejim='til almashganda ovoz'); await cx.close()
s = Sinov('ovoz-kuzatuv' + ('' if MV == '1-1' else '-' + MV), 4 if MV == '1-1' else 1)
async def xato(pg): await pg.fill('article#W4 [data-k=javob]', '5 kg'); await pg.locator('article#W4 .ms-ong button.primary').first.click(); await pg.wait_for_selector('article#W4 [data-a=xovoz]')
for t in ('uz', 'ru', 'en') if MV == '1-1' else ():
    s.qosh(kuzat, 'mashq-1-1.html?lang=TIL#W3', '!!window.__ms', ['article#W3 [data-a=tingla]'], '()=>[__ms.O.holat,__ms.O.til]', t, 'mashq bayoni')
    s.qosh(kuzat, 'mashq-1-1.html?lang=TIL#W4', '!!window.__ms', [xato, 'article#W4 [data-a=xovoz]'], '()=>[__ms.X.holat,__ms.X.til]', t, 'xato izohi')
    s.qosh(kuzat, 'mavzu-1-1.html?lang=TIL', '!!window.__lab', ['.nl [data-a=keyin]', '.nl [data-a=ovoz]'], "()=>[document.querySelector('.nl [data-a=ovoz]').getAttribute('aria-pressed'),document.querySelector('.nl-cap').innerText.slice(0,30)]", t, 'laboratoriya bayoni')
async def ikki(s, til):
    """Nazariya o'qilyapti (yozuv yoki qurilma ovozi), so'ng laboratoriya bayoni yoqiladi: ikkalasi birga yangramasligi kerak."""
    cx = await s.kontekst(skriptlar=(ILGAK, "window.__SYNMS=15000", SINTEZ(['uz-UZ', 'ru-RU', 'en-US']))); pg = await s.sahifa(cx, f'mavzu-{MV}.html?lang={til}', f'!!window.{LAB}'); await pg.wait_for_timeout(600); await pg.click('[data-f8-listen]'); await pg.wait_for_function(NZ, timeout=9000); await pg.wait_for_timeout(400)
    await pg.click('.nl [data-a=ovoz]'); await pg.wait_for_function('__OV.faol().wa===1', timeout=9000); await pg.wait_for_timeout(700); a = await pg.evaluate('()=>[__OV.faol().wa,(%s)(),F8V.player.state]' % NZ)
    s.yoz(ID + f'ikki-ovoz-{til}', f'mavzu-{MV}.html', til, 'Nazariya o‘qilayotganda laboratoriya bayoni yoqiladi', 'bittasi yangraydi, nazariya pauzaga o‘tadi', f'laboratoriya ovozi {a[0]}, nazariya ovozi {a[1]}, nazariya pleyeri {a[2]}', a[0] == 1 and not a[1] and a[2] == 'paused', rejim='bitta ovoz'); await cx.close()
async def erta(s, til):
    """3D sahna hali tayyor emas, o'quvchi «Tinglash»ni bosadi: sahna yuklangach bayon uzilmasligi kerak."""
    cx = await s.kontekst(skriptlar=(ILGAK, "window.__SYNMS=15000", SINTEZ(['uz-UZ', 'ru-RU', 'en-US']))); pg = await cx.new_page()
    async def sekin(r): await asyncio.sleep(3); await r.continue_()
    await pg.route('**/three.min.js*', sekin); await pg.goto(BAZA + f'mavzu-{MV}.html?lang={til}', wait_until='commit'); await pg.wait_for_function('window.F8V&&window.F8I&&F8I.lang', timeout=20000); await pg.evaluate('F8I.ready'); await pg.wait_for_timeout(200)
    old = await pg.evaluate(f'!window.{LAB}'); await pg.click('[data-f8-listen]'); await pg.wait_for_function(NZ, timeout=9000); await pg.wait_for_function(f'!!window.{LAB}', timeout=30000); await pg.wait_for_timeout(1200); a = await pg.evaluate('()=>[F8V.player.state,F8V.player.manba,__SYN.length,Object.keys(window.F8OVOZI||{}).some(k=>k[0]==="v")]')
    try: await pg.wait_for_function(NZ, timeout=3000); eshit = True  # xatboshilar orasidagi qisqa jimlikda ham xato bermaydi
    except Exception: eshit = False
    s.yoz(ID + f'erta-tinglash-{til}', f'mavzu-{MV}.html', til, 'Laboratoriya yuklanmasdan «Tinglash» bosiladi', 'laboratoriya tayyor bo‘lgach ham bayon davom etadi' + ('; yozuvi bor mavzuda erta bosilganda ham yozuv eshitiladi' if a[3] else ''), f'bosilganda laboratoriya tayyor emas: {old}; keyin o‘qish {eshit}, pleyer {a[0]}, manba {a[1]}, qurilma ovozi {a[2]} marta', old and eshit and a[0] == 'playing' and (not a[3] or a[1] == 'yozuv' and a[2] == 0), rejim='erta bosish'); await cx.close()
async def qadam(s, til):
    """Nazariya o'qilyapti, o'quvchi laboratoriya qadamlarini ovozsiz varaqlaydi va tajribani boshlaydi: bayon uzilmasligi kerak."""
    cx = await s.kontekst(skriptlar=(ILGAK, "window.__SYNMS=15000", SINTEZ(['uz-UZ', 'ru-RU', 'en-US']))); pg = await s.sahifa(cx, f'mavzu-{MV}.html?lang={til}', f'!!window.{LAB}'); await pg.wait_for_timeout(600); await pg.click('[data-f8-listen]'); await pg.wait_for_function(NZ, timeout=9000); L = []
    for ad, sel in (('keyingi qadam', '.nl [data-a=keyin]'), ('keyingi qadam', '.nl [data-a=keyin]'), ('oldingi qadam', '.nl [data-a=oldin]'), ('2D ko‘rinish', '.nl [data-a="2d"]')): await pg.click(sel); await pg.wait_for_timeout(350); L.append([ad] + await pg.evaluate('()=>[(%s)(),F8V.player.state]' % NZ))
    s.yoz(ID + f'qadam-{til}', f'mavzu-{MV}.html', til, 'Nazariya o‘qilayotganda laboratoriya qadamlari ovozsiz varaqlanadi', 'nazariya bayoni uzilmaydi', L, all(x[1] and x[2] == 'playing' for x in L), rejim='bitta ovoz'); await cx.close()
for t in ('uz', 'ru', 'en') if MV == '1-1' else ('ru',): s.qosh(ikki, t); s.qosh(erta, t); s.qosh(qadam, t)
s.yur()
