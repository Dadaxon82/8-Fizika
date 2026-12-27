# -*- coding: utf-8 -*-
"""Tekshirgichning 18 turdagi xato izohi (umumiy xato-uz/ru/en.mp3): har turi uch tilda ekranga chiqariladi, «Tinglash» haqiqiy bosiladi, bo'lak, signal va to'xtash o'lchanadi."""
import re, sys
from yadro import *
ILD = ILDIZ; s0 = open(ILD + '/js/masala.js', encoding='utf-8').read(); i = s0.index('ce={'); T = {}
for m in re.finditer(r'"([a-z]+):([a-z_]+)":V\("([a-z]+)"', s0[i:i + 12000]): T.setdefault(m[3], (m[1], m[2]))
T.update(bol=('ifoda', 'kopaytirgan'), kopaytir=('ifoda', 'bolgan'), qolgan=('ifoda', 'qolgan'))
XM = {}  # izohlarning to'liq matni (audio.csv uchun)
AVTO = {'togri': 'W7', 'shart': 'W10'}  # bu ikkitasi «Xatoni ovozda ham aytish» yoqilganda tekshirishdan keyin o'zi yangraydi
SIG = """async()=>{let r=0;const q=performance.now();while(performance.now()-q<9000){const z=__OV.src[__OV.src.length-1];if(z){r=Math.max(r,__OV.rms());if(r>.004&&__OV.cx.currentTime-z.c0>.35)break}await new Promise(z=>setTimeout(z,40))}const z=__OV.src[__OV.src.length-1];return{r:(__OV.rng.slice(-1)[0]||[]).slice(0,2),d:z?z.d:0,dt:z?+(__OV.cx.currentTime-z.c0).toFixed(2):0,rms:+r.toFixed(4)}}"""
async def bir(s, til):
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'mashq-1-1.html?lang={til}', '!!window.__ms'); K = await pg.evaluate("Object.keys(F8OVOZI).filter(k=>k.startsWith('x-')).map(k=>k.slice(2))")
    for k in K:
        q = T.get(k, ('xulosa', 'izoh') if k == 'xulosa' else None); S = lambda *a: s.yoz(f'AUDX-{k}-{til}', 'mashq-1-1.html', til, *a, hash='#W4', rejim='xato izohi ovozi')
        if k in AVTO:
            w = AVTO[k]; await pg.evaluate("w=>{__OV.src.length=0;__OV.rng.length=0;__ms.och(w,false);if(!(__ms.ochiq&&__ms.ochiq.id===w))__ms.och(w,false)}", w)
            if w == 'W7': await pg.evaluate("()=>{const q=__ms.tp.M.find(q=>q.id==='W7');__ms.S().W7.sifat=q.sifat.map(x=>x.t)}")
            else: await pg.evaluate("()=>{const M=__ms,q=M.tp.M.find(q=>q.id==='W10'),s=M.S().W10,m=M.model(q),L=v=>String(+v.toPrecision(7)).replace('.',F8I.lang==='en'?'.':','),I=s.i;s.em='Bu sinov savoli: javob shartga mos keladimi?';I.ber=m.ber.map(b=>({s:b.s,q:L(b.v)+' '+b.u}));I.ber.forEach((x,i)=>{const b=m.ber[i];if(b.v<1e-4)x.q=(b.v*1e9)+'·10^-9 '+b.u});I.top=m.x.s;I.si={};m.ber.forEach(b=>{if(b.u!==b.siu)I.si[b.s]=L(b.si)+' '+b.siu});I.formula=m.x.s+' = '+m.ifoda;I.ifoda='';const X=m.ber.find(b=>b.s==='x').si,D=m.ber.find(b=>b.s==='D').si;I.qoy=`${X}^2/(2*${D*1e9}*10^(-9))`;const v=X*X/2/D;I.hisob=L(v);I.javob=L(v/60)+' '+(M.K&&M.K.h&&M.K.h.b?M.K.h.b('min'):'min')}")
            c = pg.locator('.ms input[type=checkbox]').first; n = await pg.evaluate("()=>[...document.querySelectorAll('.ms input[type=checkbox],.ms button[aria-pressed]')].map(e=>[e.dataset.a||'',(e.closest('label')||e).textContent.trim()])"); y = [x for x in n if x[1] and any(z in x[1] for z in ('ovozda ham', 'голосом', 'aloud'))]
            await pg.evaluate("t=>{const e=[...document.querySelectorAll('.ms input[type=checkbox],.ms button[aria-pressed]')].find(e=>(e.closest('label')||e).textContent.trim()===t);if(e.type==='checkbox'?!e.checked:e.getAttribute('aria-pressed')!=='true')e.click()}", y[0][1]) if y else None
            await pg.locator(f'article#{w} [data-a=tek]').click(); o = await pg.evaluate(SIG); y2 = await pg.evaluate("([k,l])=>{const y=F8OVOZI['x-'+k][l],c=F8OVOZ['x-'+k][l];return[y[0],y[1],y[2],c[c.length-1]]}", [k, til]); xb = await pg.evaluate("w=>(document.querySelector(`article#${w} .ms-xabar`)||{}).textContent+' / '+((document.querySelector(`article#${w} .ms-xato`)||{}).textContent||'')", w); await pg.evaluate('__ms.X.pauza()'); XM[f'{k}|{til}'] = re.sub(r'\s*🔊.*$', '', xb).strip(' /')
            s.yoz(f'AUDX-{k}-{til}', 'mashq-1-1.html', til, f'«Xatoni ovozda ham aytish» yoqiladi, {w} tekshiriladi', f"izoh o‘zi yangraydi: {y2[0].split('/')[-1]} {y2[1]}–{y2[2]}", f"{o['r']}; {o['d']:.2f} s; +{o['dt']} s; RMS {o['rms']}; xabar «{xb[:140]}»; sozlama {bool(y)}", bool(o['r'] and o['r'][1] == f'bytes={y2[1]}-{y2[2] - 1}' and o['r'][0].endswith(f'xato-{til}.mp3') and o['dt'] > .3 and o['rms'] > .004), hash='#' + w, rejim='xato izohi ovozi'); continue
        if not q: S(f'«{k}» xato izohi', 'izoh ovozi eshitiladi', 'tekshirgichda bu turga olib boradigan holat topilmadi', 'FAIL'); continue
        await pg.evaluate("([a,b])=>{if(!__ms.S().W4)__ms.och('W4',false);__ms.S().W4.n={ok:[],xato:{qadam:a,kod:b,p:{s:'D',u:'kg',a:'m',n:'2',i:'x'}}};__OV.src.length=0;__OV.rng.length=0;if(__ms.ochiq&&__ms.ochiq.id==='W4')__ms.och('W4',false);__ms.och('W4',false)}", q); b = pg.locator('article#W4 [data-a=xovoz]').first
        if not await b.count(): S(f'«{k}» xato izohi ({q[0]}:{q[1]})', 'izoh va ovoz tugmasi chiqadi', 'tugma chiqmadi', False); continue
        await b.click(); o = await pg.evaluate(SIG); y = await pg.evaluate("([k,l])=>{const y=F8OVOZI['x-'+k][l],c=F8OVOZ['x-'+k][l];return[y[0],y[1],y[2],c[c.length-1]]}", [k, til]); mt = await pg.evaluate("document.querySelector('article#W4 .ms-xato').textContent"); XM[f'{k}|{til}'] = re.sub(r'\s*🔊.*$', '', mt).strip(); mt = mt[:70]; await pg.evaluate('__ms.X.pauza()'); await pg.wait_for_timeout(60); z = await pg.evaluate('__OV.faol().wa')
        S(f'«{k}» xato izohi ({q[0]}:{q[1]}) chiqadi, «Tinglash» bosiladi', f"{y[0].split('/')[-1]} {y[1]}–{y[2]}, {y[3]:.2f} s", f"{o['r']}; {o['d']:.2f} s; +{o['dt']} s; RMS {o['rms']}; matn «{mt}»; to‘xtagach manba {z}", bool(o['r'] and o['r'][0].endswith(f'xato-{til}.mp3') and o['r'][1] == f'bytes={y[1]}-{y[2] - 1}' and -.06 < o['d'] - y[3] < .6 and o['dt'] > .3 and o['rms'] > .004 and z == 0))
    await cx.close()
if __name__ == '__main__':
    s = Sinov('xato-ovozi', 3); [s.qosh(bir, t) for t in ('uz', 'ru', 'en')]; s.yur(); json.dump(XM, open(CHIQISH + '/xato-matn.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
