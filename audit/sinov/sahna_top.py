# -*- coding: utf-8 -*-
"""Mashq va masalalardagi 1122 sahna: har topshiriq ochiladi, 3D Canvas bo'sh emasligi (yorqinlik farqi, ranglar soni), nomi tanlangan tilda ekani tekshiriladi.
Uch tilda. Ishlatish: python sahna_top.py <qoldiq>/<bo'luvchi> [ish] [webglsiz]"""
import glob, io, re, sys
import numpy as np
from PIL import Image
from yadro import *
QO, BO = map(int, sys.argv[1].split('/')); ISH = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 4; GL = 'webglsiz' in sys.argv; RJ = 'WebGLsiz' if GL else 'oddiy'; ILD = ILDIZ
P = sorted(os.path.basename(f) for f in glob.glob(ILD + '/ma*-*-*.html') if re.match(r'(mashq|masala)-\d+-\d+\.html$', os.path.basename(f)))
async def bet(s, b, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{b}?lang={til}', '!!window.__ms'); ids = await pg.evaluate('__ms.tp.M.map(q=>q.id)'); X = []
    for id in ids:
        await pg.evaluate("id=>{if(!(__ms.ochiq&&__ms.ochiq.id===id))document.querySelector(`[data-och=\"${id}\"]`).click();document.querySelector('.ms-item.och .ms-sahna').scrollIntoView({block:'center',behavior:'instant'})}", id)
        if not GL: await pg.wait_for_selector(f'article#{id} .ms-3d canvas', timeout=12000)
        await pg.wait_for_timeout(230); g = await pg.evaluate("""id=>{const e=document.querySelector(`article#${CSS.escape(id)} .ms-sahna`),b=e.getBoundingClientRect(),c=e.querySelector('canvas'),p=e.querySelector('.ms-post'),q=__ms.tp.M.find(q=>q.id===id);return{b:[b.left,b.top,b.width,b.height],c:!!c,al:(c||p||e).getAttribute('aria-label')||'',jonli:e.classList.contains('jonli'),nom:q.nom,ich:e.querySelectorAll('[data-lang]').length,post:p&&getComputedStyle(p).backgroundImage.slice(0,60)}}""", id)
        x, y, w, h = g['b']; A = np.asarray(Image.open(io.BytesIO(await pg.screenshot(clip=dict(x=x + 4, y=max(0, y + 4), width=w - 8, height=min(h - 8, 764 - max(0, y)))))).convert('L'), dtype=float); sg, n = round(float(A.std()), 1), len(np.unique(A.astype(int))); nom = g['nom'][('uz', 'ru', 'en').index(til)]
        ok = sg > 6 and n > 40 and g['ich'] == 0 and nom.lower()[:18] in g['al'].lower().replace("‘", "'").replace("’", "'") if True else False
        if not ok: nm = nom.replace("'", '‘'); ok = sg > 6 and n > 40 and g['ich'] == 0 and nm.lower()[:18] in g['al'].lower()
        if not GL: ok = ok and g['c']
        X.append((id, sg, n, g['al'][:60], ok))
    yom = [x for x in X if not x[-1]]; s.yoz(f'SAHNA-{b[:-5]}-{til}-{RJ}', b, til, f'{len(ids)} topshiriqning sahnasi ketma-ket ochiladi' + (' (WebGL o‘chirilgan)' if GL else ''), ('3D Canvas' if not GL else 'zaxira rasm') + ' bo‘sh emas (yorqinlik farqi σ > 6), nomi tanlangan tilda, ichki til tanlagichi 0', yom[:5] or f'{len(X)}/{len(ids)} chizildi; eng kichik σ {min(x[1] for x in X)}', not yom and len(X) == len(ids), rejim='topshiriq sahnasi: ' + RJ)
    x = [e for e in pg.xato if not (GL and 'webgl' in e.lower())]
    if x: s.yoz(f'SAHNA-{b[:-5]}-{til}-{RJ}-konsol', b, til, 'konsol', 'xato yo‘q', x[:3], False)
    await cx.close()
if __name__ == '__main__':
    s = Sinov(f'sahna-top-{RJ}-{QO}', ISH, ['--disable-3d-apis'] if GL else []); F = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]
    for i, b in enumerate(P):
        if i % BO == QO and (not F or any(f in b for f in F)): [s.qosh(bet, b, t) for t in ('uz', 'ru', 'en')]
    s.yur()
