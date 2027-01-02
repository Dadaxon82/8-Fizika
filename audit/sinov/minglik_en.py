# -*- coding: utf-8 -*-
"""Inglizcha mashq va masala sahifalarida javob sahifadagi ko'rinishda, vergulli minglik bilan yoziladi (10,046 kJ; 5,000,000 J): tekshirgich qabul qilishi kerak.
Nazorat: 1,5 marta katta son rad etiladi; o'nli vergul (3,265) avvalgidek qabul qilinadi. Ishlatish: python minglik_en.py [ish] [sahifa nomidan bo'lak ...]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
JS = r"""async()=>{const M=window.__ms,W=ms=>new Promise(r=>setTimeout(r,ms)),$=s=>document.querySelector('.ms-item.och '+s),bor=s=>/(^|[^\d.,])[1-9]\d{0,2},\d{3}(?!\d)/.test(s),X=[];
const V=x=>{const s=String(+Math.abs(x).toPrecision(9)),[a,b]=s.split('.');return(x<0?'-':'')+(/e/.test(s)?s.replace(/e\+?(-?\d+)/,'·10^$1'):a.replace(/\B(?=(\d{3})+$)/g,',')+(b?'.'+b:''))},U=u=>u==='1'?'':' '+(M.K&&M.K.h&&M.K.h.b?M.K.h.b(u).trim():u),yoz=()=>{$('[data-a=tek]').click();return[!!$('.ms-okb'),((($('.ms-xato')||$('.ms-xabar')||{}).textContent)||'').replace(/\s+/g,' ').trim().slice(0,110)]};
for(const q of M.tp.M){if(!q.model||q.erk||q.ijod)continue;if(!M.ochiq||M.ochiq.id!==q.id)M.och(q.id);await W(40);const s=M.S()[q.id];if(q.tj)s.tj=q.tj.max;if(q.sahna==='tajriba')s.tj=1200;
const m=M.model(q),v=M.etalon(m),vs=M.etalon({...m,ber:m.ber.map(b=>({...b,si:b.si*(b.siu&&b.siu!=='1'?M.bf(b.siu):1)}))}),jv=vs/M.bf(m.x.u),hos=Object.fromEntries(Object.keys(m.hosila||{}).map(k=>[k,M.etalon({...m,ifoda:m.hosila[k]})])),Q={...hos,...Object.fromEntries(m.ber.map(b=>[b.s,b.si]))},sy=Object.keys(Q).sort((a,b)=>b.length-a.length);
let ex='',i=0;while(i<m.ifoda.length){const y=sy.find(z=>m.ifoda.startsWith(z,i));if(y){ex+='('+V(Q[y])+')';i+=y.length}else ex+=m.ifoda[i++]}
const I=s.i;I.ber=m.ber.map(b=>({s:b.s,q:V(b.v)+U(b.u)}));I.top=m.x.s;I.si={};m.ber.forEach(b=>{if(b.u!==b.siu)I.si[b.s]=V(b.si)+U(b.siu)});I.formula=m.x.s+' = '+m.ifoda;I.ifoda='';I.qoy=ex;I.xulosa=q.xulosa?q.xulosa.t:null;I.hisob=V(+v.toPrecision(7));I.javob=V(+jv.toPrecision(7))+U(m.x.u);
const T=[...I.ber.map(b=>b.q),...Object.values(I.si),I.qoy,I.hisob,I.javob].filter(bor);if(T.length){const[ok,x]=yoz();const j=I.javob;I.javob=V(+(jv*1.5).toPrecision(7))+U(m.x.u);const[no]=yoz();I.javob=j;X.push(['minglik',q.id,ok,!no,T.slice(0,2).join(' | '),x])}
const d=Math.abs(jv).toFixed(3);if(jv>1&&jv<1000&&!/0$/.test(d)&&Math.abs(d-jv)<=jv*.004){const O=w=>w.replace(/,(?=\d{3})/g,'');I.ber.forEach(b=>b.q=O(b.q));for(const k in I.si)I.si[k]=O(I.si[k]);I.qoy=O(I.qoy);I.hisob=O(I.hisob);I.javob=d.replace('.',',')+U(m.x.u);const[ok,x]=yoz();X.push(['oʻnli',q.id,ok,true,I.javob,x])}
const y=q.yangi;if(y&&'shart'in y&&Math.abs(y.javob)>=1000&&$('.ms-yangi')){s.yangi=V(y.javob)+U(m.x.u);$('[data-a=ytek]').click();const ok=!!s.yangiOk;s.yangi=V(y.javob*1.5)+U(m.x.u);$('[data-a=ytek]').click();X.push(['yangi',q.id,ok,!s.yangiOk,V(y.javob)+U(m.x.u),''])}}
return X}"""
async def bet(s, b):
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'{b}?lang=en', '!!window.__ms'); X = await pg.evaluate(JS)
    for tur, nom, kut in (('minglik', 'vergulli minglik', 'qabul qilinadi, 1,5 marta katta son rad etiladi'), ('oʻnli', 'o‘nli vergul', 'avvalgidek qabul qilinadi'), ('yangi', '«yangi vaziyat» javobi, vergulli minglik', 'qabul qilinadi, 1,5 marta katta son rad etiladi')):
        L = [x for x in X if x[0] == tur]; Y = [f'{x[1]}: {x[4]} → {x[5] or ("rad" if not x[2] else "noto‘g‘ri son ham qabul qilindi")}' for x in L if not (x[2] and x[3])]
        if L: s.yoz(f"MING-{b[:-5]}-{'minglik' if tur == 'minglik' else 'onli' if tur[0] == 'o' else 'yangi'}-en", b, 'en', f'{len(L)} topshiriqda javob {nom} bilan yoziladi', kut, '; '.join(Y[:4]) or f'{len(L)} tasi kutilgandek', not Y, rejim='javob yozuvi', sharh=('rad: ' + ', '.join(y.split(':')[0] for y in Y)) if Y else '')
    await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; s = Sinov('minglik-en', int(A[0]) if A and A[0].isdigit() else 3); F = [x for x in A if not x.isdigit()]
    for f in sorted(glob.glob(ILD + '/ma*-*-*.html')):
        b = os.path.basename(f)
        if re.match(r'(mashq|masala)-', b) and (not F or any(b.startswith(x) for x in F)): s.qosh(bet, b)
    s.yur()
