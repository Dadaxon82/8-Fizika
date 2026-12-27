# -*- coding: utf-8 -*-
"""Ichki laboratoriya bayoni: har qadam uchun «Ovozli tushuntirish» haqiqiy bosiladi; to'g'ri bo'lak, signal, izoh matni, chegara va keyingi qadamga o'tish o'lchanadi."""
import sys
from yadro import *
M = sys.argv[1] if len(sys.argv) > 1 else '1-1'; ISH = int(sys.argv[2]) if len(sys.argv) > 2 else 12; T = M.replace('-', '.')
async def lab(s, til, q, oxir):
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'mavzu-{M}.html?lang={til}', '!!window.__lab'); N = await pg.evaluate('__lab.Q')
    if q >= N: await cx.close(); return
    S = lambda ad, qadam, kut, ol, ok: s.yoz(f'AUD-lab{M}-{til}-q{q + 1}-{ad}', f'mavzu-{M}.html', til, qadam, kut, ol, ok, rejim='ichki laboratoriya, 1-bosqich')
    for _ in range(q): await pg.locator('.nl [data-a=keyin]').click()
    cap = await pg.locator('.nl-cap').inner_text(); await pg.locator('.nl [data-a=ovoz]').click(); await pg.wait_for_function('__OV.src.length>0', timeout=15000); id = f'lab{T}-{q}'
    k = await pg.evaluate("([id,l])=>{const y=F8OVOZI[id][l],c=F8OVOZ[id][l];return{f:y[0],b:y[1],e:y[2],d:c[c.length-1]}}", [id, til])
    o = await pg.evaluate("""async()=>{let r=0;const t=__OV.cx.currentTime,q=performance.now();while(performance.now()-q<7000&&!(r>.003&&__OV.cx.currentTime-t>.6)){await new Promise(z=>setTimeout(z,60));r=Math.max(r,__OV.rms())}return{r:__OV.rng[0],d:__OV.src[0].d,dt:__OV.cx.currentTime-t,rms:+r.toFixed(4),b:document.querySelector('.nl [data-a=ovoz]').textContent,n:document.querySelector('.nl-n').textContent,cap:document.querySelector('.nl-cap').innerText}}""")
    S('ijro', f'{q + 1}-qadamda «Ovozli tushuntirish» bosiladi', f"{k['f'].split('/')[-1]} baytlari {k['b']}–{k['e']}; izoh matni o'sha qadamniki; {k['d']:.2f} s", f"{o['r'][:2]}; {o['d']:.2f} s; vaqt +{o['dt']:.2f} s; RMS {o['rms']}; tugma «{o['b']}»; qadam {o['n']}", o['r'][1] == f"bytes={k['b']}-{k['e'] - 1}" and o['r'][0].endswith(k['f'].split('/')[-1]) and abs(o['d'] - k['d']) < .12 and o['dt'] > .4 and o['rms'] > .003 and o['cap'] == cap)
    if oxir:
        await pg.wait_for_function("()=>__OV.src.length>1||document.querySelector('.nl [data-a=ovoz]').getAttribute('aria-pressed')==='false'", timeout=int(k['d'] * 1000 + 12000)); await pg.wait_for_timeout(200)
        z = await pg.evaluate("()=>({s:__OV.src.map(x=>[+(1000*(x.c1-x.c0)).toFixed(0),+x.d.toFixed(2)]),r:__OV.rng.map(x=>x[1]),n:document.querySelector('.nl-n').textContent,f:__OV.faol().wa,p:document.querySelector('.nl [data-a=ovoz]').getAttribute('aria-pressed')})")
        k2 = await pg.evaluate("([id,l])=>{const y=(F8OVOZI[id]||{})[l];return y?`bytes=${y[1]}-${y[2]-1}`:null}", [f'lab{T}-{q + 1}', til])
        ok = -.1 < z['s'][0][0] / 1000 - k['d'] < .45 and (z['r'][1:2] == [k2] and z['n'].startswith(str(q + 2)) if q + 1 < N else z['f'] == 0 and z['p'] == 'false')
        S('chegara', "Bo'lak oxirigacha eshitiladi", "bo'lak o'z vaqtida tugaydi, keyingi qadam o'z ovozi bilan boshlanadi (oxirgi qadamda ovoz o'chadi)", f"ijro {z['s'][0][0] / 1000:.2f} s / {k['d']:.2f} s; keyingi so'rov {z['r'][1:2]} (kutilgan {k2}); qadam {z['n']}; tugma {z['p']}", ok)
    if pg.xato: S('xato', 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
s = Sinov(f'ovoz-lab-{M}', ISH)
for til in ('uz', 'ru', 'en'):
    for q in range(8): s.qosh(lab, til, q, True)
s.yur()
