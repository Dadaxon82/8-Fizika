# -*- coding: utf-8 -*-
"""459 asosiy holatdagi har bir ovoz tugmasi haqiqiy bosiladi: to'g'ri til fayli va bayt oralig'i, dekod, chiqish signali, vaqt o'sishi, qayta bosilganda to'xtash.
Mavzu sahifasida: laboratoriya bayonining hamma qadami va nazariyaning «Tinglash» tugmasi. Ishlatish: python ovoz_hamma.py <mavzu|topshiriq> <qoldiq>/<bo'luvchi> [ish]"""
import sys, re, glob
from yadro import *
TUR, QISM = sys.argv[1], sys.argv[2]; ISH = int(sys.argv[3]) if len(sys.argv) > 3 else 4; QO, BO = map(int, QISM.split('/'))
P = sorted({x.group(1) for f in glob.glob(ILDIZ + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))}, key=lambda x: tuple(map(int, x.split('-'))))
SIG = """async()=>{const O=window.__ms&&__ms.O;let r=0;const q=performance.now(),c=()=>__OV.cx?__OV.cx.currentTime:0;while(performance.now()-q<9000){const z=__OV.src[__OV.src.length-1];if(z){r=Math.max(r,__OV.rms());if(r>.01&&__OV.cx.currentTime-z.c0>.35)break}await new Promise(z=>setTimeout(z,40))}const z=__OV.src[__OV.src.length-1];return{r:(__OV.rng.slice(-1)[0]||[]).slice(0,2),d:z?z.d:0,dt:z?+(__OV.cx.currentTime-z.c0).toFixed(2):0,rms:+r.toFixed(4),n:__OV.src.length}}"""
NAZ = """async til=>{const V=F8V.player,R=[],cx=new AudioContext();V.stop();document.querySelectorAll('details').forEach(d=>d.open=true);V.collect();
for(let i=0;i<V.blocks.length;i++){const id=V.blocks[i].dataset.v,y=F8OVOZI[id][til],c=F8OVOZ[id][til].slice(-1)[0];__OV.rng.length=0;delete V.urls[id+til];const sid=V.sid;V.yozuvAyt(id,til,sid);const a=V.audioEl(),q=performance.now();let t=0;while(performance.now()-q<9000){await new Promise(z=>setTimeout(z,12));if(a.src===V.urls[id+til]&&a.currentTime>.05){t=a.currentTime;break}}
const d=a.duration,b=await(await fetch(a.src)).arrayBuffer(),n=b.byteLength,s=(await cx.decodeAudioData(b)).getChannelData(0);V.halt();let e=0;for(let k=0;k<s.length;k+=7)e+=s[k]*s[k];const rms=Math.sqrt(e/(s.length/7)),r=__OV.rng[0]||[],ok=t>0&&y[0]==='ovoz/'+location.pathname.match(/\\d+-\\d+/)[0]+'-'+til+'-nazariya.mp3'&&String(r[0]).endsWith(y[0])&&r[1]===`bytes=${y[1]}-${y[2]-1}`&&n===y[2]-y[1]&&Math.abs(d-c)<.15&&rms>.05;R.push({id,ok,t:+t.toFixed(2),d:+d.toFixed(2),c,n,rms:+rms.toFixed(3),r:r.slice(0,2)})}
cx.close();return R}"""
async def topshiriq(s, bet, til):
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'{bet}.html?lang={til}', '!!window.__ms'); ids = await pg.evaluate('__ms.tp.M.map(q=>q.id)'); yo = []
    for id in ids:
        await pg.evaluate("id=>{if(!(__ms.ochiq&&__ms.ochiq.id===id))document.querySelector(`[data-och=\"${id}\"]`).click();__OV.src.length=0;__OV.rng.length=0}", id); t = pg.locator(f'article#{id} [data-a=tingla]'); await t.wait_for(state='visible', timeout=8000)
        if not await pg.evaluate("([i,l])=>!!((window.F8OVOZI||{})[i]||{})[l]", [id, til]):  # matni tuzatilgan topshiriq: eski yozuv uzilgan, yangisi yo'q. Kamchilik yashirilmaydi
            await t.click(); await pg.wait_for_timeout(700); z = await pg.evaluate("()=>[__OV.faol().wa,__ms.O.usul,__ms.O.holat]"); await t.click()
            s.yoz(f'AUDT-{bet}-{til}-{id}', bet + '.html', til, f'{id}: «Tinglash» haqiqiy bosiladi, so‘ng to‘xtatiladi', 'yozib olingan bayon eshitiladi', f'bu tildagi yozuv yo‘q (shart matni tuzatilgani uchun eskisi uzilgan); eski yozuv yangramadi: {z[0] == 0}; pleyer {z[1]}, {z[2]}', 'FAIL', hash='#' + id, rejim='topshiriq bayoni', sharh='yangi yozuv kerak'); continue
        await t.click(); o = await pg.evaluate(SIG); k = await pg.evaluate("([i,l])=>{const y=F8OVOZI[i][l],c=F8OVOZ[i][l];return[y[0],y[1],y[2],c[c.length-1]]}", [id, til]); u = await pg.evaluate("[__ms.O.usul,__ms.O.til]"); await t.click(); await pg.wait_for_timeout(60); z = await pg.evaluate("()=>[__OV.faol().wa,__ms.O.holat]")
        ok = u == ['ac', til] and o['r'][:1] and o['r'][0].endswith(k[0].split('/')[-1]) and o['r'][1] == f'bytes={k[1]}-{k[2] - 1}' and -.06 < o['d'] - k[3] < .6 and o['dt'] > .3 and o['rms'] >= .01 and z == [0, 'pauza']
        s.yoz(f'AUDT-{bet}-{til}-{id}', bet + '.html', til, f'{id}: «Tinglash» haqiqiy bosiladi, so‘ng to‘xtatiladi', f"{k[0].split('/')[-1]} {k[1]}–{k[2]}, {k[3]:.2f} s; signal, vaqt o‘sishi; to‘xtaganda jimlik", f"{o['r']}; {o['d']:.2f} s; +{o['dt']} s; RMS {o['rms']}; to‘xtagach {z}", bool(ok), hash='#' + id, rejim='topshiriq bayoni')
    if pg.xato: s.yoz(f'AUDT-{bet}-{til}-konsol', bet + '.html', til, 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
async def mavzu(s, m, til):
    cx = await s.kontekst(skriptlar=(ILGAK, "Object.defineProperty(window,'speechSynthesis',{value:undefined})")); T = m.replace('-', '.'); pg = await s.sahifa(cx, f'mavzu-{m}.html?lang={til}', "!!window.__lab||!!window.__namuna"); I = f'AUDM-{m}-{til}'; B = f'mavzu-{m}.html'
    # nazariya: «Tinglash»
    b = pg.locator('.f8-listen, [data-f8-tingla], .listen-btn').first; n = await pg.evaluate("()=>[...document.querySelectorAll('[data-v]')].filter(e=>window.F8OVOZI&&F8OVOZI[e.dataset.v]).length"); jv = await pg.evaluate("document.querySelectorAll('main [data-v]').length")
    tn = await pg.evaluate("()=>{const b=[...document.querySelectorAll('main button,.page-hero button')].find(e=>/Tinglash|Слушать|Прослушать|Listen/.test(e.textContent)&&!e.closest('.nl,.ms,.nd'));if(!b)return null;b.scrollIntoView({block:'center'});b.setAttribute('data-sinov','1');return b.textContent.trim()}")
    if tn: await pg.click('[data-sinov]'); await pg.wait_for_timeout(700)
    x = await pg.evaluate("()=>[__OV.xabar.slice(-1)[0]||'',__OV.faol().au]"); ol = f"yozuvi bor xatboshi {n}/{jv}; xabar «{x[0]}»; faol ovoz {x[1]}"; ok, kt = n and x[1], 'yozib olingan nazariy bayon eshitiladi'
    if n:  # hamma xatboshi (yopiq va yashirinlari ham) pleyer orqali: fayl, bayt oralig'i, uzunlik, signal
        R = await pg.evaluate(NAZ, til); X = [r for r in R if not r['ok']]; ok = ok and not X and len(R) == n == jv; kt = f'{jv} xatboshining hammasi shu tildagi yozuvdan eshitiladi: fayl, bayt oralig‘i, uzunlik va signal to‘g‘ri'; ol += f'; pleyerdan o‘tkazildi {len(R)}, to‘g‘ri {len(R) - len(X)}; eng past RMS {min(r["rms"] for r in R)}' + (f'; xato {X[:2]}' if X else '')
    s.yoz(I + '-nazariya', B, til, f'Nazariya bayoni: «{tn}» bosiladi (qurilmada ovoz yo‘q)' + (', so‘ng hamma xatboshi navbat bilan ijro etiladi' if n else ''), kt, ol, 'PASS' if ok else 'FAIL', rejim='nazariya bayoni', sharh='' if n else 'nazariya yozuvi hali yaratilmagan')
    if await pg.evaluate('!!(window.__lab||window.__namuna)'):
        N = await pg.evaluate('(window.__lab||window.__namuna).Q'); await pg.evaluate("document.querySelector('.nl [data-a=ovoz]').scrollIntoView({block:'center',behavior:'instant'})"); await pg.evaluate("()=>{F8V.stop();__OV.src.length=0;__OV.rng.length=0}")
        for q in range(N):
            if q: await pg.click('.nl [data-a=keyin]')
            await pg.evaluate("()=>{__OV.src.length=0;__OV.rng.length=0}"); await pg.click('.nl [data-a=ovoz]'); o = await pg.evaluate(SIG); id = f'lab{T}-{q}'; k = await pg.evaluate("([i,l])=>{const y=(F8OVOZI[i]||{})[l],c=(F8OVOZ[i]||{})[l];return y?[y[0],y[1],y[2],c[c.length-1]]:null}", [id, til]); await pg.click('.nl [data-a=ovoz]'); await pg.wait_for_timeout(60); z = await pg.evaluate("()=>[__OV.faol().wa,document.querySelector('.nl [data-a=ovoz]').getAttribute('aria-pressed')]")
            ok = k and o['r'][:1] and o['r'][0].endswith(k[0].split('/')[-1]) and o['r'][1] == f'bytes={k[1]}-{k[2] - 1}' and -.06 < o['d'] - k[3] < .6 and o['dt'] > .3 and o['rms'] >= .01 and z == [0, 'false']
            s.yoz(f'{I}-lab{q + 1}', B, til, f'Laboratoriya {q + 1}-qadami: «Ovozli tushuntirish» bosiladi, so‘ng to‘xtatiladi', f"{k and k[0].split('/')[-1]} {k and k[1]}–{k and k[2]}; signal; to‘xtaganda jimlik", f"{o['r']}; {o['d']:.2f} s; +{o['dt']} s; RMS {o['rms']}; to‘xtagach {z}", bool(ok), rejim='ichki laboratoriya bayoni')
    if pg.xato: s.yoz(I + '-konsol', B, til, 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
FAQAT = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]  # masalan: F8_FAQAT=1-2 yoki mashq-1-3|ru
s = Sinov(f'ovoz-hamma-{TUR}-{QO}' + ('-qayta' if FAQAT else ''), ISH)
for i, m in enumerate(P):
    if i % BO != QO: continue
    for t in ('uz', 'ru', 'en'):
        for b in ((m,) if TUR == 'mavzu' else ('mashq-' + m, 'masala-' + m)):
            if FAQAT and b not in FAQAT and f'{b}|{t}' not in FAQAT: continue
            s.qosh(mavzu if TUR == 'mavzu' else topshiriq, b, t)
s.yur()
