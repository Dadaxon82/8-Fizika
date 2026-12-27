# -*- coding: utf-8 -*-
"""Ichki laboratoriya bayonining matnlari: 51 mavzu × 3 til, har qadam izohi ekrandan o'qiladi (audio.csv dagi «matn» ustuni uchun).
Ishlatish: python lab_bayon.py <natija.json> [ish]"""
import glob, re, sys
from yadro import *
OUT = sys.argv[1]; ISH = int(sys.argv[2]) if len(sys.argv) > 2 else 4; ILD = ILDIZ; D = {}
s = Sinov('lab-bayon', ISH, ['--disable-3d-apis'])
async def b(s, m, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'mavzu-{m}.html?lang={til}', '!!window.__lab||!!window.__namuna'); L = []
    for _ in range(14):
        a = await pg.evaluate("()=>[document.querySelector('.nl-n').textContent,document.querySelector('.nl-cap').innerText.replace(/\\s+/g,' ').trim()]"); i, n = map(int, re.findall(r'\d+', a[0])[:2]); L.append(a[1])
        if i >= n: break
        await pg.click('.nl [data-a=keyin]'); await pg.wait_for_timeout(60)
    D[f'{m}|{til}'] = L; s.yoz(f'LABMATN-{m}-{til}', f'mavzu-{m}.html', til, 'Namoyish qadamlari ketma-ket ochiladi', 'har qadamda izoh bor', f'{len(L)} qadam, bo‘sh {sum(not x for x in L)}', n == len(L) and all(L)); await cx.close()
B = sorted({re.search(r'mavzu-(\d+-\d+)\.html', f)[1] for f in glob.glob(ILD + '/mavzu-*.html') if re.search(r'mavzu-\d+-\d+\.html$', f)}, key=lambda x: [int(y) for y in x.split('-')])
for m in B:
    for t in ('uz', 'ru', 'en'): s.qosh(b, m, t)
s.yur(); json.dump(D, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(D), 'sahifa holati')
