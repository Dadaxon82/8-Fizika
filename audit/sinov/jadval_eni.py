# -*- coding: utf-8 -*-
"""Telefon va planshet enlari (320-912 px), hamma sahifa uch tilda: sahifa yon tomonga siljimaydi, jadval kartadan chiqmaydi (sig'masa, o'z o'ramida suriladi).
Har en ikki holatda o'lchanadi: oddiy brauzer va bo'g'inga bo'lish lug'ati yo'q brauzer (hyphens: manual), chunki ruscha lug'at hamma telefonda ham bo'lavermaydi.
Ishlatish: python jadval_eni.py [ish] [tillar: uz,ru,en] [sahifa regex]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ; ENI = (320, 360, 375, 390, 401, 412, 414, 430, 480, 600, 768, 912)
JS = r"""async d=>{const t=document.getElementById('defissiz')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'defissiz',textContent:'*{hyphens:manual!important}'}));t.disabled=!d;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
const X=[],W=document.documentElement;if(W.scrollWidth>innerWidth)X.push(`sahifa ${W.scrollWidth-innerWidth} px siljiydi`);
for(const t of document.querySelectorAll('table')){const r=t.getBoundingClientRect();if(!r.width)continue;let p=t.parentElement,k=0;while(p&&p!==document.body){if(/auto|scroll|hidden|clip/.test(getComputedStyle(p).overflowX)){k=1;break}p=p.parentElement}if(k)continue;const q=t.parentElement,c=getComputedStyle(q),o=q.getBoundingClientRect().right-parseFloat(c.paddingRight)-parseFloat(c.borderRightWidth);if(r.right>o+1)X.push(`jadval ${Math.round(r.right-o)} px chiqqan «${t.innerText.slice(0,30).replace(/\s+/g,' ')}»`)}return X}"""
async def bet(s, b, til):
    cx = await s.kontekst(1366, 800, skriptlar=()); pg = await cx.new_page(); await pg.goto(BAZA + f'{b}?lang={til}', wait_until='load', timeout=60000); await pg.evaluate("document.fonts.ready.then(()=>document.querySelectorAll('details').forEach(d=>d.open=true))"); await pg.wait_for_timeout(300); X = []
    for e in ENI:
        await pg.set_viewport_size({'width': e, 'height': 800})
        for d in (False, True): X += [f'{e} px{" (bo‘g‘in lug‘atisiz)" if d else ""}: {x}' for x in await pg.evaluate(JS, d)]
    s.yoz(f'ENI-{b[:-5]}-{til}', b, til, f'Ekran eni {", ".join(map(str, ENI))} px; har biri oddiy va bo‘g‘in lug‘ati yo‘q brauzer holatida', 'sahifa yon tomonga siljimaydi, jadval kartadan chiqmaydi', '; '.join(X[:6]) + (f' va yana {len(X) - 6}' if len(X) > 6 else '') if X else 'hamma kenglikda toza', not X, qurilma=f'{len(ENI)} xil en'); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; s = Sinov('jadval-eni', int(A[0]) if A else 4, ['--disable-3d-apis'])
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f)
        if not b.startswith('namuna') and (not RX or re.search(RX, b)): [s.qosh(bet, b, t) for t in T]
    s.yur()
