# -*- coding: utf-8 -*-
"""Inglizcha laboratoriya: mingdan katta ko'rsatkich va yakuniy javob vergulli minglik bilan yoziladi (1,800; 4,186), dastur uni to'g'ri o'qishi kerak.
Har variantda tajriba oxirigacha yuritiladi, hamma asbob ko'rsatkichi aslidek kiritiladi. Ishlatish: python minglik_lab.py [ish] [5-7 ...]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
JS = r"""async()=>{const W=window.__lab;if(!W)return null;const nl=document.querySelector('.nl'),n=x=>nl.querySelector(x),tk=(t=0)=>new Promise(r=>setTimeout(r,t)),L=W.L,oz=W.oz,X=[];let jami=0;
const F=(v,d)=>{const[a,b]=Math.abs(v).toFixed(d).split('.');return(v<0?'-':'')+a.replace(/\B(?=(\d{3})+$)/g,',')+(b?'.'+b:'')};
for(let i=0;i<(W.Q||1)-1;i++){const k=n('[data-a=keyin]');if(k)k.click();await tk(20)}const m=n('[data-b="1"]');if(m&&!m.disabled)m.click();await tk(30);let yur=0;
for(const v of L.variant)for(const f of[1,.5]){n('[data-a=qayta]').click();oz.ornat({v:v.id});await tk();for(const s of L.son){const e=n(`[data-s="${s.k}"]`);if(!e)continue;e.value=s.min+Math.round((s.max-s.min)*f/s.qadam)*s.qadam;e.dispatchEvent(new Event('input',{bubbles:true}))}await tk(10);
nl.querySelectorAll('[data-f]').forEach(e=>{if(e.value)return;e.value='test';['input','change'].forEach(h=>e.dispatchEvent(new Event(h,{bubbles:true})))});n('[data-a=bosh]').click();await tk();if(oz.holat!=='tayyor')yur++;oz.qadam(L.tmax);await tk(20);if(oz.holat==='ishlayapti')n('[data-a=bosh]').click();
const o=oz.oqilar(),K=L.asbob.filter(a=>Math.abs(o[a.k])>=1000);L.asbob.forEach(a=>{const e=n(`[data-q="${a.k}"]`);if(e)e.value=F(o[a.k],a.d||0)});const q0=oz.qaydlar.length;n('.nl-qayd').requestSubmit();await tk(10);jami++;const r=oz.qaydlar[oz.qaydlar.length-1],yoz=oz.qaydlar.length>q0;
for(const a of K)X.push([a.nom,F(o[a.k],a.d||0),yoz?String(r.q[a.k]):(n('.nl-xabar')||{}).textContent,yoz&&Math.abs(r.q[a.k]-o[a.k])<=a.tol+.51])}
let h=null;try{h=L.yakun.hisob(oz.qaydlar.filter(r=>W.tekshir(L,r).ok))}catch(e){}if(h&&Math.abs(h.a)>=1000){n('[data-a="yv"]').value=F(h.a,L.yakun.d);n('[data-a="ytek"]').click();const b=n('.nl-alfafb');X.push(['yakuniy javob',F(h.a,L.yakun.d)+' '+L.yakun.birlik,b.textContent.slice(0,120),b.classList.contains('ok')])}
return[jami,X,yur]}"""
async def bet(s, m):
    cx = await s.kontekst(skriptlar=(), reduced_motion='reduce'); pg = await s.sahifa(cx, f'mavzu-{m}.html?lang=en', '!!(window.__lab||window.__namuna)'); Z = await pg.evaluate(JS)
    if Z and Z[1]:
        Y = [f'{a}: {b} → {c}' for a, b, c, ok in Z[1] if not ok]; s.yoz(f'MINGLAB-{m}-en', f'mavzu-{m}.html', 'en', f'{Z[0]} tajriba o‘tkaziladi, mingdan katta {len(Z[1])} son vergulli minglik bilan kiritiladi', 'har son to‘g‘ri o‘qiladi', '; '.join(Y[:3]) or f'{len(Z[1])} son to‘g‘ri o‘qildi: ' + ', '.join(sorted({x[1] for x in Z[1]})[:4]), not Y, hash='#lab', rejim='laboratoriya')
    if Z and not Z[2]: raise RuntimeError('tajriba boshlanmadi')
    print(m, Z and (Z[0], Z[2], len(Z[1]))); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; s = Sinov('minglik-lab', int(A[0]) if A and A[0].isdigit() else 3, args=['--disable-3d-apis']); F = [x for x in A if '-' in x]
    for m in F or sorted({x.group(1) for f in glob.glob(ILD + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))}, key=lambda x: tuple(map(int, x.split('-')))): s.qosh(bet, m)
    s.yur()
