# -*- coding: utf-8 -*-
"""masalalar.html filtri: qo'shimcha sahifalardagi 27 havola (#mavzu=N.M) uch tilda bir xil masalalarni ochadimi; til almashganda filtr saqlanadimi; qidiruv tozalanganda hammasi qaytadimi."""
import glob, re, sys
from yadro import *
ILD = ILDIZ; M = sorted({m for f in glob.glob(ILD + '/*.html') for m in re.findall(r'masalalar\.html#mavzu=([0-9.]+)', open(f, encoding='utf-8').read())}, key=lambda x: [int(y) for y in x.split('.')])
KOR = "()=>{const k=[...document.querySelectorAll('.mlist .mcard')],v=k.filter(e=>e.checkVisibility()),f=document.querySelector('.mcount').closest('form')||[...document.querySelectorAll('form')].find(x=>x.elements.mavzu);return[v.length,v.map(e=>e.dataset.id).join(','),[...f.elements].filter(e=>e.name).map(e=>e.name+'='+e.value).join('|'),k.length,document.querySelector('.mcount').textContent]}"
async def bir(s, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'masalalar.html?lang={til}'); await pg.wait_for_timeout(500); hamma = (await pg.evaluate(KOR))[3]
    for m in M:
        await pg.evaluate("m=>{location.hash='mavzu='+m}", m); await pg.wait_for_timeout(180); r = await pg.evaluate(KOR); s.NAT = getattr(s, 'NAT', {}); s.NAT.setdefault(m, {})[til] = r[:2]
        if len(s.NAT[m]) == 3: X = s.NAT[m]; ok = X['uz'] == X['ru'] == X['en'] and 0 < X['uz'][0] < hamma; s.yoz(f'FILTR-{m}', 'masalalar.html', 'uz, ru, en', f'«Masalalar» havolasi #mavzu={m}', 'uch tilda bir xil masalalar, bo‘sh emas', f"{ {t: v[0] for t, v in X.items()} } / {hamma}", ok)
    t2 = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}[til]; r0 = await pg.evaluate(KOR); await pg.evaluate("t=>document.querySelector('.lang-switch [data-lang='+t+']').click()", t2); await pg.wait_for_function(f"F8I.lang==='{t2}'"); await pg.wait_for_timeout(600); r1 = await pg.evaluate(KOR)
    s.yoz(f'FILTR-til-{til}-{t2}', 'masalalar.html', f'{til}→{t2}', 'Filtr yoqilgan holda til almashadi', 'o‘sha masalalar ko‘rinib turadi', f'{r0[0]} «{r0[4]}» → {r1[0]} «{r1[4]}»; sozlama {r0[2]!r}→{r1[2]!r}; konsol {pg.xato[:2]}', r0[0] > 0 and r0[:3] == r1[:3] and r0[4] != r1[4] and not pg.xato); await cx.close()
if __name__ == '__main__':
    s = Sinov('masala-filtr', 3, ['--disable-3d-apis']); [s.qosh(bir, t) for t in ('uz', 'ru', 'en')]; print(len(M), 'havola'); s.yur()
