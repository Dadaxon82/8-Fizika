# -*- coding: utf-8 -*-
"""Topshiriqdagi nazorat misoli: 12 V va 6 Ω → 2 A, 24 W; qarshilik 12 Ω → 1 A, 12 W. «Om qonuni» va «Joul–Lens» sahnalarida, 4.9 va 5.2 ichki laboratoriyalarida haqiqiy surgichlar bilan."""
from yadro import *
SUR = "(z)=>{for(const[k,v]of Object.entries(z)){const e=[...document.querySelectorAll('.v3 input[type=range]')].find(e=>e.id.endsWith('-'+k)||e.id===k||e.id.endsWith(k));e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}}"
async def sahna(s):
    cx = await s.kontekst(skriptlar=())
    for sc, H in (('om', [({'U': 12, 'R': 6}, 'I', 2, 'A'), ({'U': 12, 'R': 12}, 'I', 1, 'A')]), ('joul', [({'I': 2, 'R': 6, 't': 10}, 'P', 24, 'W'), ({'I': 1, 'R': 12, 't': 10}, 'P', 12, 'W')])):
        pg = await cx.new_page(); pg.xato = []; pg.on('pageerror', lambda e: pg.xato.append(str(e))); await pg.goto(BAZA + f'model.html#sahna={sc}&mode=demo'); await pg.wait_for_selector('.v3 canvas', timeout=20000); await pg.wait_for_timeout(700)
        for z, k, kut, bir in H:
            await pg.evaluate(SUR, z); await pg.wait_for_timeout(400); r = await pg.evaluate("k=>{const V=document.querySelector('.v3')._v;return[V.p,V.sc.truth(V.p)[k],document.querySelector('.v3-read').innerText.replace(/\\s+/g,' ')]}", k)
            s.yoz(f'NAZORAT-{sc}-{"-".join(f"{a}{b}" for a, b in z.items())}', 'model.html', 'uz', 'Surgichlar: ' + ', '.join(f'{a} = {b}' for a, b in z.items()), f'{k} = {kut} {bir}', f'model {k} = {r[1]}; ekranda «{r[2][:120]}»', abs(r[1] - kut) < 1e-9 and str(kut) in r[2] and not pg.xato, hash=f'#sahna={sc}&mode=demo', rejim='nazorat hisobi')
        await pg.close()
    await cx.close()
async def ichki(s, m, izoh):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'mavzu-{m}.html', '!!window.__lab'); print(m, json.dumps(await pg.evaluate("()=>{const L=__lab.L;return{son:L.son,var:L.variant,asb:L.asbob.map(a=>[a.k,a.nom,a.birlik]),bosh:__lab.oz.p,oq:__lab.oz.oqilar(),yakun:String(L.yakun.hisob).slice(0,300),hol:String(L.hol).slice(0,600)}}"), ensure_ascii=False)[:1700]); await cx.close()
import sys
s = Sinov('nazorat', 3)
if 'qara' in sys.argv: [s.qosh(ichki, m, '') for m in ('4-9', '5-2', '5-4')]
else: s.qosh(sahna)
if __name__ == '__main__': s.yur()
