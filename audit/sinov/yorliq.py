# -*- coding: utf-8 -*-
"""Sahifa ichidagi 3D modellar (.v3) yorliqlari uch tilda, 1366 va 390 px: nuqtasi ko'rinib turgan yorliq sahna chetidan kesilmaydi, kamera tugmasi ostida qolmaydi, boshqa yorliqni yopmaydi.
model.html ning har sahnasi va model-zichlik.html ning 8 sahnasi ham kiradi. Har model boshlang'ich holatda, so'ng boshqaruvlari eng kichik, eng katta va o'rta qiymatda o'lchanadi; sozlama oxirida qaytariladi.
Ishlatish: python yorliq.py [ish] [tillar: uz,ru,en] [sahifa regex]"""
import glob, re, sys
from yadro import *
from v3_til import OCH, QOY
ILD = ILDIZ
OLCH = """i=>{const h=document.querySelectorAll('.v3')[i],k=h.querySelector('.v3-stage canvas');if(!k)return null;const S=k.getBoundingClientRect(),X=[];
 const C=[...h.querySelectorAll('.v3-cam .v3-btn')].map(b=>b.getBoundingClientRect()),L=[...h.querySelectorAll('.v3-l')].filter(e=>e.style.display!=='none'&&e.style.visibility!=='hidden').map(e=>[e.textContent,e.getBoundingClientRect()]);
 const kes=(r,c)=>Math.min(r.right,c.right)-Math.max(r.left,c.left)>3&&Math.min(r.bottom,c.bottom)-Math.max(r.top,c.top)>3;
 const ich=([t,r])=>{const x=(r.left+r.right)/2;return x>S.left&&x<S.right&&r.bottom+r.height*.2>S.top&&r.top<S.bottom};const Q=L.filter(ich);
 Q.forEach(([t,r],a)=>{const d=Math.max(S.left-r.left,r.right-S.right,S.top-r.top,r.bottom-S.bottom);if(d>1)X.push(['kesilgan',t,Math.round(d)+' px']);if(C.some(c=>kes(r,c)))X.push(['tugma ostida',t]);Q.forEach(([u,c],b)=>{if(b>a&&kes(r,c))X.push(['ustma-ust',t,u])})});return [Q.length,X]}"""
OLCHZ = """()=>{const S=document.querySelector('#labels').getBoundingClientRect(),X=[],L=[...document.querySelectorAll('#labels .lb')].filter(e=>e.style.display!=='none').map(e=>[e.textContent,e.getBoundingClientRect()]).filter(([t,r])=>{const x=(r.left+r.right)/2;return x>S.left&&x<S.right&&r.bottom>S.top&&r.top<S.bottom}),Y=['#scenes','#full','#side'].map(q=>document.querySelector(q)).filter(e=>e.checkVisibility()).map(e=>e.getBoundingClientRect());
 const kes=(r,c)=>Math.min(r.right,c.right)-Math.max(r.left,c.left)>3&&Math.min(r.bottom,c.bottom)-Math.max(r.top,c.top)>3;L.forEach(([t,r],a)=>{const d=Math.max(S.left-r.left,r.right-S.right,S.top-r.top,r.bottom-S.bottom);if(d>1)X.push(['kesilgan',t,Math.round(d)+' px']);if(Y.some(c=>kes(r,c)))X.push(['tugma ostida',t]);L.forEach(([u,c],b)=>{if(b>a&&kes(r,c))X.push(['ustma-ust',t,u])})});return [L.length,X]}"""
async def zich(s, til, eni):  # model-zichlik.html: o'z kamerasi va yorliqlari bor, 8 sahna
    cx = await s.kontekst(eni, 844 if eni < 500 else 768, skriptlar=()); pg = await s.sahifa(cx, f'model-zichlik.html?lang={til}'); await pg.wait_for_timeout(1200); n = 0; X = []
    for k in range(1, 9): await pg.keyboard.press(str(k)); await pg.wait_for_timeout(2200); o = await pg.evaluate(OLCHZ); n += o[0]; X += [(k, *x) for x in o[1]]
    S = {t: sum(x[1] == t for x in X) for t in ('kesilgan', 'tugma ostida', 'ustma-ust')}
    s.yoz(f'YOR-model-zichlik-{til}-{eni}', 'model-zichlik.html', til, '8 sahna ketma-ket ochiladi: har yorliqning joyi o‘lchanadi', 'kesilgan, tugma ostida qolgan va ustma-ust tushgan yorliq 0', f'{n} yorliq; ' + '; '.join(f'{k} {v}' for k, v in S.items()) + (f'; misol: {X[:4]}' if X else ''), not X and n > 0, qurilma=f'{eni}×{844 if eni < 500 else 768}'); await cx.close()
async def bet(s, b, til, eni, sahna=''):  # sahna: model.html dagi sahna nomi (sahifa bitta, sahna hash bilan tanlanadi)
    cx = await s.kontekst(eni, 844 if eni < 500 else 768, skriptlar=(), reduced_motion='reduce'); pg = await s.sahifa(cx, f'{b}?lang={til}' + (f'#sahna={sahna}' if sahna else ''))
    if sahna: await pg.wait_for_selector('.v3 canvas', timeout=20000); await pg.wait_for_timeout(400)
    V = await pg.evaluate(OCH); n = hol = 0; X = []
    for i in range(len(V)):
        k, m = 0, 1
        while k <= m:
            m = await pg.evaluate(QOY, [i, k]); await pg.wait_for_timeout(350 if k == 0 else 160); o = await pg.evaluate(OLCH, i); k += 1
            if o: hol += 1; n += o[0]; X += [(i, V[i][0], *x) for x in o[1]]
    S = {t: sum(x[2] == t for x in X) for t in ('kesilgan', 'tugma ostida', 'ustma-ust')}
    s.yoz(f'YOR-{b[:-5]}' + (f'-{sahna}' if sahna else '') + f'-{til}-{eni}', b, til, (f'«{sahna}» sahnasi, ' if sahna else f'{len(V)} ta 3D model, ') + f'{hol} holat: har yorliqning joyi o‘lchanadi', 'kesilgan, tugma ostida qolgan va ustma-ust tushgan yorliq 0', f'{n} yorliq; ' + '; '.join(f'{k} {v}' for k, v in S.items()) + (f'; misol: {X[:4]}' if X else ''), 'FAIL' if X else 'PASS' if n else 'N/A', qurilma=f'{eni}×{844 if eni < 500 else 768}'); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; s = Sinov('yorliq', int(A[0]) if A else 3)
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f)
        if 'class="v3' not in open(f, encoding='utf-8').read() or (RX and not re.search(RX, b)): continue
        [s.qosh(bet, b, t, e) for t in T for e in (1366, 390)]
    for k in json.loads(re.search(r'id="sahnalar">(.*?)</script>', open(ILD + '/model.html', encoding='utf-8').read(), re.S)[1]):
        if not RX or re.search(RX, 'model.html#' + k): [s.qosh(bet, 'model.html', t, e, k) for t in T for e in (1366, 390)]
    if not RX or re.search(RX, 'model-zichlik.html'): [s.qosh(zich, t, e) for t in T for e in (1366, 390)]
    s.yur()
