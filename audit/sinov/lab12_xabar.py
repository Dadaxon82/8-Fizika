# -*- coding: utf-8 -*-
"""1.2 laboratoriyasi (alohida modul, js/namuna/lab12.js): shartli xabarlar haqiqiy tugmalar bilan chaqiriladi, RU/EN tarjimasi yo'qlari F8I.missing orqali sanaladi.
lab_xabar.py bu modulni ocholmaydi: u window.__lab ni kutadi, bu yerda esa window.__namuna."""
from yadro import *
JS = r"""async()=>{
 const n=x=>document.querySelector('.nl '+x),$$=x=>[...document.querySelectorAll('.nl '+x)],tk=()=>new Promise(r=>setTimeout(r,20)),kadr=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
 const oz=__namuna.oz,izoh=new Map();let joy='namoyish',soni=0;F8I.missing.clear();const qayd=async()=>{await tk();for(const m of F8I.missing)izoh.has(m)||izoh.set(m,joy);F8I.missing.clear();soni++};
 const v=x=>String(x).replace('.',','),yoz=async(T,L)=>{n('[data-q=T]').value=T;n('[data-q=L]').value=L;n('.nl-qayd button').click();await qayd()};
 for(let i=0;i<__namuna.Q-1;i++){n('[data-a=keyin]').click();await kadr();await qayd()}
 joy='mustaqil: boshlanish';n('[data-b="1"]').click();await qayd();await yoz('45','0,3');
 const T=$$('[data-tr]');T[0].click();await qayd();n('[data-a=bosh]').click();await qayd();$$('[data-f]').forEach(e=>{e.value='sinov matni';e.dispatchEvent(new Event('input',{bubbles:true}))});
 // nolga keltirilmagan qayd
 joy='xato qayd';const isit=async t=>{const e=n('[data-a=t]');e.value=t;e.dispatchEvent(new Event('input',{bubbles:true}));n('[data-a=bosh]').click();oz.qadam(900);await kadr();await qayd();n('[data-a=bosh]').click();await qayd()};
 await isit(60);await yoz(v(oz.termometr.toFixed(1)),v(oz.indikator.toFixed(2)));await yoz('abc','');await yoz('45','31');await yoz('150','0,3');
 n('[data-a=tek]').click();await qayd();n('[data-a=alfa]').click();await qayd();
 joy='to‘g‘ri va noto‘g‘ri o‘qish';for(const b of T){b.click();await qayd();n('[data-a=nol]').click();await qayd();n('[data-a=bosh]').click();oz.qadam(12);await qayd();await yoz(v(oz.termometr.toFixed(1)),v(oz.indikator.toFixed(2)));n('[data-a=bosh]').click();
  for(const t of [40,60,80]){await isit(t);const a=oz.termometr,l=oz.indikator;await yoz(v(a.toFixed(1)),v(l.toFixed(2)));if(t===60)for(const x of [-l,l*100,l*10,l+1,1-Math.abs(l),2-Math.abs(l),l+.2])if(Math.abs(x)<=10)await yoz(v(a.toFixed(1)),v(x.toFixed(2)))}
  n('[data-a=tek]').click();await qayd()}
 joy='α hisobi';const A=async(t,x)=>{n('[data-a=alfat]').value=t;n('[data-a=alfav]').value=x;n('[data-a=alfa]').click();await qayd()};
 for(const o of [...n('[data-a=alfat]').options]){const a={al:24,cu:17,br:19,qx:-30}[o.value]??17;for(const x of ['abc',a,-a,a*600,a*.6,a*1.4])await A(o.value,v(x))}
 joy='jadval, grafik, fayl';n('[data-a=chiz]').click();await qayd();const q=n('.nl-nuq');if(q){q.dispatchEvent(new MouseEvent('click',{bubbles:true}));await qayd()}n('[data-a=csv]').click();await qayd();const d=n('[data-del]');d.click();await qayd();
 joy='xato sozlamasi';n('[data-a=xato]').click();await qayd();n('[data-a=xato]').click();await qayd();n('[data-a=qayta]').click();await qayd();
 joy='o‘zini baholash';for(const s of $$('[data-r]'))for(const o of [...s.options]){s.value=o.value;s.dispatchEvent(new Event('change',{bubbles:true}));await qayd()}
 joy='2D';if(!n('[data-a="2d"]').disabled){n('[data-a="2d"]').click();for(const b of T){b.click();n('[data-a=bosh]').click();oz.qadam(100);await kadr();await qayd()}n('[data-a="2d"]').click()}
 joy='kamera';for(const k of $$('[data-kam]')){k.click();await kadr();await qayd()}
 return{x:[...izoh].map(([t,j])=>[j,t]),soni,qaydlar:oz.qaydlar.length}}"""
async def lab(s, til):
    cx = await s.kontekst(skriptlar=(), accept_downloads=True); pg = await s.sahifa(cx, f'mavzu-1-2.html?lang={til}', '!!window.__namuna'); r = await pg.evaluate(JS); x = [y for y in r['x'] if y[1].strip()]
    s.T.append(('1-2', til, x)); s.yoz(f'LAB-XABAR-1-2-{til}', 'mavzu-1-2.html', til, 'Namoyish, mustaqil bajarish, noto‘g‘ri qaydlar, α hisobi, baholash, 2D va kamera tugmalari bosiladi', 'hamma xabar tanlangan tilda; brauzerda xato yo‘q', f"{len(x)} ta tarjimasiz; {r['soni']} holat, qayd {r['qaydlar']}; konsol {pg.xato[:2]}; " + ' | '.join(t for q, t in x)[:380], not x and not pg.xato, rejim='ichki laboratoriya: shartli xabarlar'); await cx.close()
if __name__ == '__main__':
    s = Sinov('lab-xabar-12', 2); s.T = []; [s.qosh(lab, t) for t in ('ru', 'en')]; s.yur(); json.dump(s.T, open(CHIQISH + '/lab-xabar-royxat-12.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for m, t, x in s.T:
        print(m, t, len(x)); [print('   ', j, '|', y[:150]) for j, y in x]
