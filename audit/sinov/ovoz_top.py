# -*- coding: utf-8 -*-
"""Mashq va masala bayonlari: «Tinglash» haqiqiy bosiladi; to'g'ri til bo'lagi, signal, vaqt o'sishi, bosqich nuqtalari va chegarada to'xtash o'lchanadi.
Ishlatish: python ovoz_top.py <mavzu, masalan 1-1> [bo'lak/jami]"""
import sys, json
from yadro import *
M = sys.argv[1] if len(sys.argv) > 1 else '1-1'; ISH = int(sys.argv[2]) if len(sys.argv) > 2 else 12
async def topshiriq(s, bet, til, idlar):
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'{bet}.html?lang={til}', '!!window.__ms')
    for id in idlar:
        S = lambda ad, qadam, kut, ol, ok: s.yoz(f'AUD-{bet}-{til}-{id}-{ad}', bet + '.html', til, qadam, kut, ol, ok, hash='#' + id, rejim='topshiriq bayoni')
        await pg.click(f'[data-och="{id}"]') if not await pg.evaluate("id=>window.__ms.ochiq&&__ms.ochiq.id===id", id) else None
        await pg.wait_for_selector(f'article#{id}.och [data-a=tingla]', timeout=8000)
        await pg.evaluate('()=>{__OV.src.length=0;__OV.rng.length=0}'); b = pg.locator(f'article#{id} [data-a=tingla]'); await b.scroll_into_view_if_needed(); await b.click()
        await pg.wait_for_function('__OV.src.length>0', timeout=15000)
        kut = await pg.evaluate("([id,l])=>{const y=F8OVOZI[id][l],c=F8OVOZ[id][l];return{f:y[0],b:y[1],e:y[2],c}}", [id, til])
        ol = await pg.evaluate("""async()=>{const O=__ms.O,t0=O.vaqt()&&O.soat;let r=0;const q=performance.now();while(performance.now()-q<7000&&!(r>.003&&(O.vaqt(),O.soat-t0>.5))){await new Promise(z=>setTimeout(z,60));r=Math.max(r,__OV.rms())}O.vaqt();return{rng:__OV.rng.map(x=>[x[0],x[1]]),d:__OV.src[0].d,t0,t1:O.soat,rms:+r.toFixed(4),sub:document.querySelector('.och .ms-sub').textContent,usul:O.usul,tug:document.querySelector('.och [data-a=tingla]').textContent}}""")
        matn = await pg.evaluate("()=>[...document.querySelectorAll('.och .ms-shart [data-gap]')].map(e=>{const c=e.cloneNode(true);c.querySelectorAll('.katex').forEach(k=>k.replaceWith((k.querySelector('annotation')||k).textContent));return c.textContent})")
        ok = ol['usul'] == 'ac' and (not ol['rng'] or (ol['rng'][0][0].split('/')[-1] == kut['f'].split('/')[-1] and ol['rng'][0][1] == f"bytes={kut['b']}-{kut['e']-1}")) and -.05 < ol['d'] - kut['c'][-1] < .6 and ol['t1'] - ol['t0'] > .4 and ol['rms'] > .003
        S('ijro', f'{id} ochiladi, «Tinglash» bosiladi', f"{kut['f'].split('/')[-1]} baytlari {kut['b']}–{kut['e']}, signal bor, vaqt o'sadi, davomiylik {kut['c'][-1]:.2f} s", f"{ol['rng'][:1]} davomiylik {ol['d']:.2f} s, vaqt {ol['t0']:.2f}→{ol['t1']:.2f} s, RMS {ol['rms']}, tugma «{ol['tug']}»", ok)
        # bosqich nuqtalari: subtitr va belgilash vaqtga mos
        n = len(kut['c']) - 1; subs = []  # vaqt bosilgan lahzada sahifaning o'zida olinadi: kompyuter band bo'lsa ham o'lchov kechikmaydi
        await pg.evaluate("()=>{if(!window.__bosil){window.__bosil=1;addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-g]')){const O=__ms.O;O.vaqt();window.__bos=[+O.soat.toFixed(2),performance.now()]}})}}")
        for g in range(n):
            await pg.locator(f'article#{id} [data-g="{g}"]').click(); await pg.wait_for_timeout(260)
            subs.append(await pg.evaluate("()=>{const O=__ms.O;O.vaqt();return[document.querySelector('.och .ms-sub').textContent,+O.soat.toFixed(2),[...document.querySelectorAll('.och .ms-shart [data-gap].on')].map(e=>+e.dataset.gap).join(),__bos[0],+((performance.now()-__bos[1])/1000).toFixed(2)]}"))
        okv = all(-.02 <= x[3] - kut['c'][g] <= .3 and abs(x[1] - x[3] - x[4]) <= .35 for g, x in enumerate(subs)); okb = all(subs[g][2] == (str(g) if g < n - 1 else '') or g == n - 1 for g in range(n)); okm = len({x[0] for x in subs}) == n and all(subs)
        S('subtitr', 'Bosqich nuqtalari 1–4 ketma-ket bosiladi', 'har bosqichda o‘z subtitri, shu gap belgilanadi, vaqt bosqich boshida', f"bosilganda {[x[3] for x in subs]} (chegaralar {kut['c']}), so‘ng {[x[4] for x in subs]} s o‘tgach {[x[1] for x in subs]}; belgilangan gap {[x[2] for x in subs]}; subtitr {n} xil: {okm}", okv and okb and okm)
        # oxirgi bosqich tugashi: tabiiy to'xtash
        try:
            await pg.wait_for_function("()=>{const O=__ms.O;O.vaqt();return O.holat==='tayyor'}", timeout=int((kut['c'][-1] - kut['c'][-2]) * 1000 + 4000)); f = await pg.evaluate("()=>({f:__OV.faol(),s:__ms.O.soat,tug:document.querySelector('.och [data-a=tingla]').textContent})"); await pg.wait_for_timeout(150); r = await pg.evaluate('__OV.rms()')
            S('chegara', 'Oxirgi bosqich tugashi kutiladi', f"{kut['c'][-1]:.2f} s da o'zi to'xtaydi, begona bo'lak eshitilmaydi", f"to'xtash {f['s']:.2f} s, faol manba {f['f']['wa']}, RMS {r:.4f}, tugma «{f['tug']}»", f['f']['wa'] == 0 and abs(f['s'] - kut['c'][-1]) < .1 and r < .002)
        except Exception as e: S('chegara', 'Oxirgi bosqich tugashi kutiladi', "o'zi to'xtaydi", str(e)[:200], False)
        await pg.click(f'[data-och="{id}"]')
    if pg.xato: s.yoz(f'AUD-{bet}-{til}-xato', bet + '.html', til, 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
s = Sinov(f'ovoz-top-{M}', ISH)
for bet, h, n in (('mashq', 'W', 10), ('masala', 'M', 12)):
    for til in ('uz', 'ru', 'en'):
        ids = [f'{h}{i}' for i in range(1, n + 1)]
        for k in range(0, n, 5): s.qosh(topshiriq, f'{bet}-{M}', til, ids[k:k + 5])
s.yur()
