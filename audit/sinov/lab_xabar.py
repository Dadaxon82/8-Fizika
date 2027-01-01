# -*- coding: utf-8 -*-
"""51 ichki laboratoriya: shartli xabarlar haqiqiy boshqaruv elementlari orqali chaqiriladi (xato qaydlar, noto'g'ri nisbat, shoshilgan o'lchov, 2D ko'rinish, chegaralar)
va har birining RU/EN tarjimasi bor-yo'qligi F8I.missing orqali sanaladi."""
import sys, re, glob
from yadro import *
JS = r"""async()=>{
 const n=x=>document.querySelector('.nl '+x),$$=x=>[...document.querySelectorAll('.nl '+x)],tk=()=>new Promise(r=>setTimeout(r,0)),kadr=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
 const L=__lab.L,oz=__lab.oz,JAVOB=[];const yoz=(k,v)=>{const e=n(`[data-q="${k}"]`);e.value=v},fmt=(v,d)=>v.toFixed(d).replace('.',',');
 F8I.missing.clear();const izoh=new Map(),qayd=()=>{for(const m of F8I.missing)izoh.has(m)||izoh.set(m,joy);F8I.missing.clear()};let joy='namoyish';
 for(let i=0;i<__lab.Q-1;i++){n('[data-a=keyin]').click();await tk()}qayd();
 joy='boshqaruv';n('[data-b="1"]').click();await tk();n('[data-a=bosh]').click();await tk();qayd();
 $$('[data-f]').forEach(e=>e.value='sinov matni');
 const son=L.son.map(s=>[s.k,[s.max,s.min,s.bosh]]),yubor=()=>n('.nl-qayd button').click();
 const olch=async(p,T)=>{n('[data-a=qayta]').click();oz.ornat(p);n('[data-a=bosh]').click();oz.qadam(T);n('[data-a=bosh]').click();await tk()};
 const yozil=async o=>{for(const a of L.asbob)yoz(a.k,fmt(o[a.k],a.d));yubor();await tk()};
 joy='qayd';let i=0;
 for(const v of L.variant)for(let j=0;j<3;j++){const p={v:v.id};son.forEach(([k,z],m)=>p[k]=z[(j+m*(j%2))%3]);await olch(p,L.tmax*[.35,.97,.6][j]);await yozil(oz.oqilar());i++}
 // shoshilgan o'lchov (barqaror emas) va tajriba oxiri
 joy='barqaror emas';await olch({v:L.variant[0].id},Math.max(.4,L.tmax*.004));await yozil(oz.oqilar());await kadr();
 joy='tajriba oxiri';n('[data-a=qayta]').click();n('[data-a=bosh]').click();oz.qadam(L.tmax-L.tezlik*.03);await new Promise(r=>setTimeout(r,160));qayd();
 // xato qaydlar
 joy='xato qayd';await olch({v:L.variant.at(-1).id},L.tmax*.5);const O=oz.oqilar();
 for(const a of L.asbob){for(const f of [x=>x*1000,x=>x/1000,x=>x*10,x=>x/10,x=>x+5*a.tol,x=>x-5*a.tol,x=>a.max+1,x=>a.min-1]){const z=Object.assign({},O);z[a.k]=f(O[a.k]);if(!isFinite(z[a.k]))continue;for(const b of L.asbob)yoz(b.k,String(+z[b.k].toPrecision(6)).replace('.',','));yubor();await tk();qayd()}for(const c of L.asbob)if(c.k!==a.k&&c.birlik===a.birlik){const z=Object.assign({},O);z[a.k]=O[c.k];await yozil(z)}yoz(a.k,'');yubor();await tk()}
 n('[data-a=tek]').click();await kadr();qayd();
 // yakuniy hisob: to'g'ri qaydlar bilan
 joy='yakuniy hisob';const yv=async v=>{n('[data-a=yv]').value=v;n('[data-a=ytek]').click();await tk();qayd();return n('.nl-alfafb').textContent};
 await yv('');await yv('abc');const h=L.yakun.hisob(oz.qaydlar.filter(q=>__lab.tekshir(L,q).ok));let javob=null;
 if(h){javob=h.a;await yv(String(+h.a.toPrecision(8)).replace('.',','));const sonlar=new Set([...String(L.yakun.xato).matchAll(/(?<![\w.])(\d+(?:\.\d+)?(?:e-?\d+)?)/g)].map(m=>+m[1]).filter(x=>x));const Q=[...sonlar];
  const B=new Set([0,-h.a,1/h.a,100-h.a,1-h.a,100/h.a,h.a+1]);for(const f of [1000,.001,10,.1,100,.01,2,.5,3600,1/3600,60,1/60,1e6,1e-6,1e9,1e-9,9.8,1/9.8,1.3,.8,4.2,...Q,...Q.map(x=>1/x)])B.add(h.a*f);for(const q of Q){B.add(q);B.add(1/q);B.add(-q);for(const e of [.98,1.02])B.add(q*e)}
  for(const c of Object.keys(oz.qaydlar[0].q))for(const r of oz.qaydlar.slice(0,3)){B.add(r.q[c]);for(const u of L.ustun)try{B.add(u.f(r.q,r.p))}catch(e){}}
  for(let f=.4;f<2.6;f+=.055)B.add(h.a*f);for(let k=-4;k<4;k++)for(const z of [1,2,3,5,7])for(const g of [1,-1])B.add(h.a+g*z*10**k);
  for(const b of B)if(isFinite(b))await yv(String(+b.toPrecision(8)).replace('.',','))}
 joy='qayd yo‘q';const T=oz.qaydlar;oz.qaydlar=[];await yv('5');n('[data-a=tek]').click();await tk();qayd();oz.qaydlar=T;
 // 2D ko'rinish: hamma variant, vaqt bo'ylab
 joy='2D';if(!n('[data-a="2d"]').disabled){n('[data-a="2d"]').click();for(const v of L.variant)for(const f of [.02,.1,.3,.6,.99]){n('[data-a=qayta]').click();const p={v:v.id};son.forEach(([k,z])=>p[k]=z[f>.2?0:1]);oz.ornat(p);n('[data-a=bosh]').click();oz.qadam(L.tmax*f);await new Promise(r=>setTimeout(r,35));n('[data-a=bosh]').click();await tk()}qayd();n('[data-a="2d"]').click()}
 // 3D ekranlari
 joy='3D ekran';for(const v of L.variant)for(const f of [.05,.4,.95]){n('[data-a=qayta]').click();oz.ornat({v:v.id});n('[data-a=bosh]').click();oz.qadam(L.tmax*f);await kadr();n('[data-a=bosh]').click()}await kadr();qayd();
 joy='xato sozlamasi';n('[data-a=xato]').click();await tk();n('[data-a=xato]').click();await tk();const cz=n('[data-a=chiz]');if(cz){cz.click();await kadr()}qayd();
 joy='shartli matn (kod bo‘yicha)';for(const m of String(L.yakun.xato).matchAll(/"((?:[^"\\]|\\.)*)"/g)){const t=m[1].replace(/([OoGg])'/g,'$1‘').replace(/'/g,'’');if(/^\s|\s$/.test(t))continue;/* bo'lak: to'liq xabar yuqorida haqiqiy hisob bilan chaqirilgan */if(/[a-z]{3,}.*\s/i.test(t))F8I.t(t)}qayd();
 return{x:[...izoh].map(([t,j])=>[j,t]),qayd:oz.qaydlar.length,javob}}"""
async def lab(s, m, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'mavzu-{m}.html?lang={til}', '!!window.__lab'); r = await pg.evaluate(JS); x = [y for y in r['x'] if y[1].strip()]
    s.T.append((m, til, x)); s.yoz(f'LAB-XABAR-{m}-{til}', f'mavzu-{m}.html', til, 'Namoyish, qayd, xato qayd, shoshilgan o‘lchov, yakuniy hisob, 2D va 3D yozuvlari chaqiriladi', 'hamma xabar tanlangan tilda; brauzerda xato yo‘q', f"{len(x)} ta tarjimasiz; qayd {r['qayd']}; konsol {pg.xato[:2]}; " + ' | '.join(t for q, t in x)[:380], not x and not pg.xato, rejim='ichki laboratoriya: shartli xabarlar'); await cx.close()
F = sys.argv[1:]; B = [f for f in F if '-' not in f]; M = [f for f in F if '-' in f]; s = Sinov('lab-xabar' + (('-' + F[0]) if F else ''), 5); s.T = []
P = sorted((x.group(1) for f in glob.glob(ILDIZ + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))), key=lambda x: tuple(map(int, x.split('-'))))
for m in P:
    if (M and m not in M) or (B and m.split('-')[0] not in B[0].split(',')): continue
    for t in ('ru', 'en'): s.qosh(lab, m, t)
s.yur(); json.dump(s.T, open(f'{NATIJA}/lab-xabar-royxat-{F[0] if F else "hammasi"}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(sum(len(x) for *_, x in s.T), 'satr', len(s.T), 'sahifa')
