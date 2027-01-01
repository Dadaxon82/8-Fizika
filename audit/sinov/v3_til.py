# -*- coding: utf-8 -*-
"""Sahifa ichidagi 3D sahnalar (.v3): hammasi ochiladi, UZ → RU → EN → UZ. Har tilda boshqaruvlar min/max/har variantga qo'yiladi, harakat tugmalari bosiladi; sarlavha, boshqaruv, yorliq, grafik va Canvas matni tanlangan tilda, tarjimasiz qoldiq yo'q, sozlama o'zgarmaydi.
Ishlatish: python v3_til.py <parallel> [sahifa ...]   (F8_ILDIZ, F8_BAZA, F8_CHIQISH)"""
import glob, re, sys
from yadro import *
from model_til import ILG, UZ, BIR, yomon
ILD = ILDIZ; A = sys.argv[1:]; ISH = int(A[0]) if A and A[0].isdigit() else 3; TAN = [x for x in A if not x.isdigit()]
YALANG = re.compile(r'[mkMGµμnp]?(?:V|A|W|J|N|C|Pa|Hz|g|l|m|s|T|F)[·/](?:m|l|s|kg|g|C|h|sm)[²³]?|[mkMGµμnp](?:V|A|W|J|N|C|Pa|Hz|m|s|T|F|g|l|Ω)|cm|kg|min|kWh|kW·h|Ω')  # alohida turgan birlik: «20» dan keyin «g/l». Istisno: ommetr chizmasidagi doira ichidagi Ω – asbob belgisi (GOST 2.729-68), faqat Canvasda va ko'rsatkichi «Ом» bilan yozilganda
def o(p): return open(os.path.join(ILD, p), encoding='utf-8').read()
SAH = [b for b in sorted(os.path.basename(f) for f in glob.glob(ILD + '/*.html')) if b != 'model.html' and 'class="v3' in o(b) and (not TAN or b[:-5] in TAN)]
OCH = "async()=>{document.querySelectorAll('details').forEach(d=>d.open=true);const V=[...document.querySelectorAll('.v3')];V.forEach(e=>L3.ensure(e));await new Promise(r=>setTimeout(r,500));return V.map(e=>[e.dataset.scene||'',!!e.querySelector('.v3-stage canvas'),!!e.offsetParent])}"
HOL = "()=>[...document.querySelectorAll('.v3')].map(v=>[...v.querySelectorAll('input,select')].map(e=>e.type==='select-one'?e.selectedIndex:e.type==='checkbox'?e.checked:+e.value))"
# i-sahnani ko'rsatib, k-holatga qo'yadi; holatlar soni qaytadi
QOY = """([i,k])=>{const v=document.querySelectorAll('.v3')[i],ev=(e,t)=>e.dispatchEvent(new Event(t,{bubbles:true}));if(k===0)v.scrollIntoView({block:'center',behavior:'instant'});
 const C=[...v.querySelectorAll('.v3-ctl input,.v3-ctl select,.v3-row input,.v3-row select')].filter((e,j,a)=>a.indexOf(e)===j);window.__S0=window.__S0||{};if(k===0)window.__S0[i]=C.map(e=>e.type==='checkbox'?e.checked:e.type==='select-one'?e.selectedIndex:e.value);
 const n=Math.max(2,...C.filter(e=>e.type==='select-one').map(e=>e.options.length));const h=k===0?null:k<=n?k-1:-1;
 C.forEach((e,j)=>{if(h===null)return;if(h===-1){const b=window.__S0[i][j];if(e.type==='checkbox'){if(e.checked!==b)e.click()}else{if(e.type==='select-one')e.selectedIndex=b;else e.value=b;ev(e,'input');ev(e,'change')}return}
  if(e.type==='checkbox'){if(e.checked!==(h%2===0))e.click()}else if(e.type==='select-one'){e.selectedIndex=h%e.options.length;ev(e,'input');ev(e,'change')}else{e.value=h%3===0?e.min:h%3===1?e.max:(+e.min+ +e.max)/2;ev(e,'input');ev(e,'change')}});return n+1}"""
OQI = """i=>{const v=document.querySelectorAll('.v3')[i],T=[];v.querySelectorAll('[aria-label],[title],[alt],[placeholder]').forEach(e=>e.checkVisibility({visibilityProperty:true})&&['aria-label','title','alt','placeholder'].forEach(a=>e.getAttribute(a)&&T.push(e.getAttribute(a))));const w=document.createTreeWalker(v,4);let n;while(n=w.nextNode()){const p=n.parentElement;if(n.nodeValue.trim()&&!p.closest('script,style,.katex')&&p.checkVisibility({visibilityProperty:true}))T.push(n.nodeValue.trim())}const K=[...window.__KT];window.__KT.clear();return[T,K]}"""
async def bir(s, b):
    cx = await s.kontekst(skriptlar=(ILG,)); pg = await s.sahifa(cx, b + '?lang=uz'); V = await pg.evaluate(OCH); h0 = await pg.evaluate(HOL); UZM = None
    for til in ('uz', 'ru', 'en', 'uz2'):
        t = til[:2]; birinchi = til == 'uz'
        if not birinchi: await pg.evaluate("t=>document.querySelector('.lang-switch [data-lang='+t+']').click()", t); await pg.wait_for_function(f"F8I.lang==='{t}'"); await pg.evaluate("F8I.missing&&F8I.missing.clear&&F8I.missing.clear()"); await pg.wait_for_timeout(500)
        h1 = await pg.evaluate(HOL); Y = []; soni = 0; M = []; korgan = set()
        for i, (sc, gl, kor) in enumerate(V):
            X = []; DM = set(); KV = set(); n = 1; k = 0
            while k <= n:
                n = await pg.evaluate(QOY, [i, k]); await pg.wait_for_timeout(260 if k == 0 else 170); T, K = await pg.evaluate(OQI, i); X += T + K; DM |= set(T); KV |= set(K); k += 1
                if sc in korgan or til == 'uz2': break
            if sc not in korgan and til != 'uz2':  # harakat tugmalari ham bosiladi: «Pauza», «Davom etish», «Qayta boshlash»
                for _ in range(3):
                    await pg.evaluate("i=>document.querySelectorAll('.v3')[i].querySelectorAll('.v3-bar button').forEach(b=>b.click())", i); await pg.wait_for_timeout(90); T, K = await pg.evaluate(OQI, i); X += T + K; DM |= set(T); KV |= set(K)
            korgan.add(sc); M.append(sorted(set(X))); soni += len(set(X))
            for x in sorted(set(X)):
                if t != 'uz' and yomon(re.sub(r'^Li(?=:|⁺)', '', x), t) or t == 'ru' and YALANG.fullmatch(x) and not (x == 'Ω' and x not in DM and any(q.endswith(' Ом') for q in KV)): Y.append((i, sc, x[:70]))
        miss = await pg.evaluate("()=>window.F8I&&F8I.missing?[...F8I.missing]:[]") if t != 'uz' else []; h2 = await pg.evaluate(HOL)
        if birinchi: UZM = M
        # o'zbekcha to'liq jumla boshqa tilda aynan qolgan bo'lsa
        qolgan = [] if t == 'uz' else sorted({x for A1, B1 in zip(UZM, M) for x in set(A1) & set(B1) if len(re.findall(r'[A-Za-z‘’]{4,}', x)) >= 2})
        tan = await pg.evaluate("()=>[document.querySelectorAll('.lang-switch').length,document.querySelectorAll('.v3 [data-lang],.v3 .lang-switch').length]")
        ok = not Y and not miss and not qolgan and h1 == h0 and h2 == h0 and tan == [1, 0] and not pg.xato and all(g or not kr for _, g, kr in V)
        s.yoz(f'V3-{b[:-5]}-{til}', b, t, f'{len(V)} ta 3D sahna: hamma holat, til {til.upper()}', 'matn shu tilda, tarjimasiz yozuv yo‘q, sozlama saqlanadi, tanlagich bitta', f'{soni} yozuv; begona {len(Y)} {Y[:5]}; tarjimasiz {miss[:5]}; aynan qolgan {qolgan[:5]}; sozlama {h1 == h0},{h2 == h0}; canvas {[v for v in V if not v[1]]}; tanlagich {tan}; konsol {pg.xato[:2]}', ok)
    await cx.close()
if __name__ == '__main__':
    s = Sinov('v3-til', ISH); [s.qosh(bir, b) for b in SAH]; print(len(SAH), 'sahifa'); s.yur()
