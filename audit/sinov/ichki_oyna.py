# -*- coding: utf-8 -*-
"""Ichki oyna (iframe) bor sahifalar: UZ → RU → EN → UZ. Ichki oynada til tanlagichi 0, tili va matni yuqori paneldagi tanlovga mos, tanlangan sahna va sozlamalar saqlanadi.
Ishlatish: python ichki_oyna.py <parallel> [sahifa ...]"""
import glob, re, sys
from yadro import *
from til_holat import YORDAM
ILD = ILDIZ; A = sys.argv[1:]; ISH = int(A[0]) if A and A[0].isdigit() else 3; GLN = '-3dsiz' if 'webglsiz' in A else ''; TAN = [x for x in A if not x.isdigit() and x != 'webglsiz']
SAH = [os.path.basename(f) for f in sorted(glob.glob(ILD + '/*.html')) if '<iframe' in open(f, encoding='utf-8').read() and (not TAN or os.path.basename(f)[:-5] in TAN)]
HOL = "()=>({til:document.documentElement.lang,tan:[...document.querySelectorAll('.lang-switch,[data-lang]:not(html)')].filter(e=>e.checkVisibility()).length,sah:(document.querySelector('#scenes .btn.on')||{}).dataset||{},sahN:[...document.querySelectorAll('#scenes .btn')].findIndex(b=>b.classList.contains('on')),boshq:[...document.querySelectorAll('input,select')].map(e=>e.type==='checkbox'?e.checked:e.value),miss:window.F8I?[...F8I.missing]:['F8I yo‘q'],matn:document.body.innerText.length})"
async def bir(s, b):
    cx = await s.kontekst(skriptlar=(YORDAM,)); pg = await s.sahifa(cx, b + '?lang=uz'); await pg.evaluate("()=>{document.querySelectorAll('details').forEach(d=>d.open=true);document.querySelectorAll('[data-zichlik]').forEach(b=>{b.scrollIntoView({block:'center'});b.click()})}"); await pg.wait_for_function("()=>{const F=[...document.querySelectorAll('iframe')];return F.length&&F.every(f=>f.getAttribute('src'))}", timeout=8000); await pg.wait_for_timeout(800)
    fr = [f for f in pg.frames if f != pg.main_frame]; n = await pg.evaluate("document.querySelectorAll('iframe').length"); H0 = []
    for f in fr:
        await f.wait_for_function("()=>document.documentElement.classList.contains('f8-ready')&&(document.querySelector('#scenes .btn.on')||document.body.innerText.trim().length>20)", timeout=20000)
        await f.evaluate("()=>document.querySelectorAll('input[type=range]').forEach((e,i)=>{const q=+e.step||1;e.value=+e.min+Math.round((+e.max- +e.min)*.4/q)*q;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))})"); await f.evaluate('()=>new Promise(r=>setTimeout(r,200))'); H0.append(await f.evaluate(HOL))
    for til in ('ru', 'en', 'uz'):
        await pg.evaluate("t=>document.querySelector('.lang-switch [data-lang='+t+']').click()", til); await pg.wait_for_function(f"F8I.lang==='{til}'"); await pg.wait_for_timeout(700); X = []
        for f, h0 in zip(fr, H0):
            h = await f.evaluate(HOL); ar = await f.evaluate(f"__aralash('{til}')"); X.append((h['til'].startswith(til), h['tan'] == 0, h['sahN'] == h0['sahN'], h['boshq'] == h0['boshq'], not ar, til == 'uz' or not h['miss'], ar[:2], h['miss'][:3] if til != 'uz' else [], h['matn']))
        ust = await pg.evaluate("document.querySelectorAll('.lang-switch').length"); ok = len(fr) == n and n > 0 and ust == 1 and not [e for e in pg.xato if not (GLN and 'webgl' in e.lower())] and all(all(x[:6]) for x in X)
        s.yoz(f'ICHKI-{b[:-5]}-{til}{GLN}', b, til, f'{n} ta ichki oyna: til {til.upper()}', 'ichki oynada tanlagich 0, til mos, sahna va sozlama saqlangan, tarjimasiz matn yo‘q', f'[til, tanlagich 0, sahna, sozlama, aralash emas, tarjima]: {X}; yuqorida {ust}; konsol {pg.xato[:2]}', ok)
    await cx.close()
if __name__ == '__main__':
    s = Sinov('ichki-oyna' + GLN, ISH, ['--disable-3d-apis'] if GLN else []); [s.qosh(bir, b) for b in SAH]; print(len(SAH), 'sahifa'); s.yur()
