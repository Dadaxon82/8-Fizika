# -*- coding: utf-8 -*-
"""Bosh sahifa, 27 qo'shimcha sahifa, model.html (hamma sahna) va model-zichlik.html (8 sahna): 3D Canvas bo'sh emas, ichki til tanlagichi yo'q, konsolda xato yo'q.
Ishlatish: python sahna_boshqa.py [ish] [webglsiz]"""
import glob, io, json, re, sys, time
import numpy as np
from PIL import Image
from yadro import *
ISH = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 4; GL = 'webglsiz' in sys.argv; RJ = 'WebGLsiz' if GL else 'oddiy'; ILD = ILDIZ
def o(p): return open(os.path.join(ILD, p), encoding='utf-8').read()
QS = sorted(os.path.basename(f) for f in glob.glob(ILD + '/qoshimcha-*.html'))
MODEL = sorted({m for f in glob.glob(ILD + '/*.html') for m in re.findall(r'model\.html#sahna=([a-z]+)', o(f))} | {m for f in QS for m in re.findall(r'data-scene="([a-z]+)"', o(f))})
async def olch(pg, b):
    x, y, w, h = b; y0 = max(0, y + 3); A = np.asarray(Image.open(io.BytesIO(await pg.screenshot(clip=dict(x=x + 3, y=y0, width=w - 6, height=max(20, min(h - 6, 764 - y0)))))).convert('L'), dtype=float); return round(float(A.std()), 1), len(np.unique(A.astype(int)))
async def v3(s, b, til, ID, nomi):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, b); await pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); n = await pg.evaluate("document.querySelectorAll('.v3').length"); X = []; yash = 0
    for i in range(n):
        ok = await pg.evaluate("i=>{const e=document.querySelectorAll('.v3')[i];if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return 0;e.scrollIntoView({block:'center',behavior:'instant'});return 1}", i)
        if not ok: yash += 1; continue
        try: await pg.wait_for_function("([i,g])=>{const e=document.querySelectorAll('.v3')[i];return g?e.innerText.trim().length>10||e.querySelector('canvas,svg,img'):e.querySelector('canvas')}", arg=[i, GL], timeout=15000)
        except Exception: X.append((i, 'Canvas chiqmadi', 0, False)); continue
        t0 = time.time()
        while 1:
            await pg.wait_for_timeout(500); g = await pg.evaluate("i=>{const e=document.querySelectorAll('.v3')[i],c=e.querySelector('canvas')||e,b=c.getBoundingClientRect();return{b:[b.left,b.top,b.width,b.height],s:e.dataset.scene,l:e.querySelectorAll('.lang-switch,[data-lang]').length}}", i); sg, k = await olch(pg, g['b'])
            if (sg > 6 and k > 40) or time.time() - t0 > 6: break
        X.append((g['s'], sg, k, sg > 6 and k > 40 and g['l'] == 0))
    yom = [x for x in X if not x[-1]]; xato = [e for e in pg.xato if not (GL and 'webgl' in e.lower())]
    s.yoz(f'SAHNB-{ID}-{til}-{RJ}', b.split('?')[0].split('#')[0], til, nomi + (' (WebGL o‘chirilgan)' if GL else ''), ('3D Canvas' if not GL else 'zaxira ko‘rinish') + ' bo‘sh emas (σ > 6), ichki til tanlagichi 0, konsolda xato yo‘q', f"{len(X) - len(yom)}/{len(X)} chizildi" + (f'; yopiq oynada {yash}' if yash else '') + f"; {(yom or X)[:7]}; konsol {xato[:2]}", bool(X) and not yom and not xato, hash=('#' + b.split('#')[1]) if '#' in b else '', rejim='3D sahna: ' + RJ); await cx.close()
async def zich(s, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'model-zichlik.html?lang={til}', "!!document.querySelector('#scenes .btn.on')"); X = []
    for i in range(8):
        await pg.locator('#scenes .btn').nth(i).click(); await pg.wait_for_timeout(1500); b = await pg.evaluate("()=>{const c=document.querySelector('canvas').getBoundingClientRect();return[c.left,c.top,c.width,c.height]}"); nom = await pg.evaluate("document.querySelector('#scenes .btn.on').textContent"); sg, k = await olch(pg, b); X.append((nom, sg, k, sg > 6 and k > 40))
    yom = [x for x in X if not x[-1]]; s.yoz(f'SAHNB-model-zichlik-{til}-{RJ}', 'model-zichlik.html', til, 'Sakkiz sahna tugmasi ketma-ket bosiladi', 'har sahna chizilgan (σ > 6), konsolda xato yo‘q', f'{8 - len(yom)}/8; {[x[:3] for x in X]}; konsol {pg.xato[:2]}', not yom and not pg.xato, rejim='3D sahna: ' + RJ); await cx.close()
if __name__ == '__main__':
    s = Sinov(f'sahna-boshqa-{RJ}', ISH, ['--disable-3d-apis'] if GL else []); F = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]; H = lambda x: not F or any(f in x for f in F)
    if H('index'): [s.qosh(v3, f'index.html?lang={t}', t, 'index', 'Bosh sahifadagi 3D sahna ko‘rinadi') for t in ('uz', 'ru', 'en')]
    [s.qosh(v3, f'{q}?lang={t}', t, q[:-5], 'Sahifadagi hamma 3D sahna navbat bilan ochiladi') for q in QS if H(q) for t in (('uz', 'ru', 'en') if 'js/til/' in o(q) else ('uz',))]
    TL = os.environ.get('F8_TIL', 'uz,ru,en').split(',')
    [s.qosh(v3, f'model.html?lang={t}#sahna={m}&mode=demo', t, f'model-{m}', f'«{m}» sahnasi ochiladi') for m in MODEL if H('model-' + m) for t in TL]
    if not GL and H('zichlik'): [s.qosh(zich, t) for t in TL]
    print(len(QS), len(MODEL), MODEL); s.yur()
