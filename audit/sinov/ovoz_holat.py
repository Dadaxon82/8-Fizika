# -*- coding: utf-8 -*-
"""Masala va laboratoriya bayoni: pauza, davom, qayta, tez bosish, til almashtirish (faol/pauza), tarmoqsiz ish, sahifadan chiqish, yordam ovozi."""
import sys
from yadro import *
KET = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}
SANA = "q=>{window.__BOS=0;document.querySelector(q).addEventListener('click',()=>{window.__BOS++},true)}"
XB = {'uz': 'Internet aloqasi yo‘q', 'ru': 'Нет подключения к интернету', 'en': 'You are offline'}
O = "()=>{const O=__ms.O;O.vaqt();return{h:O.holat,t:+O.soat.toFixed(2),til:O.til,usul:O.usul,c:O.C,g:O.vaqt()[0],wa:__OV.faol().wa,sub:document.querySelector('.och .ms-sub').textContent,b:document.querySelector('.och [data-a=tingla]').textContent,rng:__OV.rng.map(x=>x[0].split('/').pop()+' '+x[1]),x:__ms.X.holat}}"
async def yangra(pg, sek=9): await pg.wait_for_function("()=>{const O=__ms.O;O.vaqt();return O.holat==='yuradi'&&O.usul==='ac'&&O.soat>.25}", timeout=sek * 1000); return await pg.evaluate(O)
async def masala(s, bet, id, til):
    cx = await s.kontekst(skriptlar=(ILGAK, "Object.defineProperty(window,'speechSynthesis',{value:undefined})")); pg = await s.sahifa(cx, f'{bet}-1-1.html?lang={til}#{id}', '!!window.__ms'); await pg.wait_for_selector(f'article#{id}.och [data-a=tingla]')
    S = lambda ad, l, *a: s.yoz(f'OVH-{bet}-{ad}-{til}', f'{bet}-1-1.html', l, *a, hash='#' + id, rejim='topshiriq bayoni'); B = lambda x: pg.click(f'article#{id} {x}'); T = '[data-a=tingla]'
    await B(T); await yangra(pg); await B(T); a = await pg.evaluate(O); await pg.wait_for_timeout(500); b = await pg.evaluate(O); await B(T); await pg.wait_for_timeout(350); c = await pg.evaluate(O)
    S('pauza', til, '«Tinglash», pauza, 0,5 s, davom', 'pauzada ovoz va vaqt to‘xtaydi, davomida o‘sha joydan', f"{a['h']} {a['t']}→{b['t']} s, faol manba {b['wa']}; davom {c['t']} s, manba {c['wa']}", a['h'] == 'pauza' and a['t'] == b['t'] and b['wa'] == 0 and c['h'] == 'yuradi' and c['wa'] == 1 and a['t'] <= c['t'] < a['t'] + 1.5)
    await B('[data-g="1"]'); await pg.wait_for_timeout(350); await B('[data-a=qayta]'); await pg.wait_for_timeout(350); a = await pg.evaluate(O)
    S('qayta', til, '2-bosqichda «Boshidan» bosiladi', 'bayon boshidan, bitta ovoz', f"vaqt {a['t']} s, bosqich {a['g'] + 1}, manba {a['wa']}", a['t'] < 1.3 and a['g'] == 0 and a['wa'] == 1)
    await pg.evaluate(SANA, f'article#{id} {T}')
    for _ in range(7): await pg.click(f'article#{id} {T}', no_wait_after=True)
    await pg.wait_for_timeout(500); a = await pg.evaluate(O); n = await pg.evaluate('__BOS'); toq = n % 2 == 1  # yuklama ostida brauzer ayrim bosishni yetkazmasligi mumkin: kutilgan holat yetib kelgan bosishlar sonidan olinadi
    S('tez-bosish', til, 'Tugma 7 marta tez bosiladi', 'har bosish holatni bir marta o‘zgartiradi: toq sondan keyin pauza, juftdan keyin bitta ovoz', f"yetib kelgan bosish {n}; {a['h']}, manba {a['wa']}, tugma «{a['b']}»", n >= 3 and a['h'] == ('pauza' if toq else 'yuradi') and a['wa'] == (0 if toq else 1))
    if toq: await B(T)
    await pg.wait_for_timeout(200)
    # faol bayonda til almashtirish: 2-gapda
    l2 = KET[til]; await B('[data-g="1"]'); await pg.wait_for_timeout(700); a = await pg.evaluate(O)
    z = await pg.evaluate("l=>{const n=__OV.src.length;document.querySelector(`.lang-switch [data-lang=${l}]`).click();return{wa:__OV.src.slice(0,n).filter(z=>!z.tugadi&&!z.uzildi).length}}", l2); await pg.wait_for_function("l=>{const O=__ms.O;O.vaqt();return O.til===l&&O.holat==='yuradi'&&O.usul==='ac'&&__OV.faol().wa===1}", arg=l2); b = await pg.evaluate(O); r = await pg.evaluate("()=>{const z=__OV.src[__OV.src.length-1];return{off:z.off,d:z.d}}"); kd = await pg.evaluate("([i,l])=>F8OVOZ[i][l]", [id, l2])
    S('til-faol', l2, f'2-gapda (ijro paytida) {til.upper()} → {l2.upper()}', 'eski ovoz shu zahoti to‘xtaydi, yangi tilda 2-gap boshidan', f"bosilgan zahoti eski manba {z['wa']}; yangi til {b['til']}, bosqich {b['g'] + 1}, boshlanish {r['off']:.2f} s (chegara {kd[1]}), subtitr «{b['sub'][:40]}»", z['wa'] == 0 and b['g'] == 1 and abs(r['off'] - kd[1]) < .3 and b['sub'] != a['sub'] and -.05 < r['d'] - kd[-1] < .6)
    # pauzada til almashtirish
    await B(T); l3 = KET[l2]; await pg.click(f'.lang-switch [data-lang={l3}]'); await pg.wait_for_timeout(900); a = await pg.evaluate(O)
    S('til-pauza', l3, f'Pauzada {l2.upper()} → {l3.upper()}', 'pauza saqlanadi, ovoz chiqmaydi, bosqich o‘zgarmaydi', f"{a['h']}, manba {a['wa']}, bosqich {a['g'] + 1}, tugma «{a['b']}»", a['h'] == 'pauza' and a['wa'] == 0 and a['g'] == 1)
    await B(T); a = await yangra(pg); S('til-pauza-davom', l3, '«Davom etish» bosiladi', '2-gap yangi tilda eshitiladi', f"til {a['til']}, bosqich {a['g'] + 1}, vaqt {a['t']} (chegara {a['c'][1]})", a['til'] == l3 and a['g'] == 1 and a['t'] - a['c'][1] < 1.5)
    # tarmoqsiz: yuklangani ishlaydi, yuklanmagani haqida xabar
    await B('[data-a=qayta]'); await yangra(pg); await cx.set_offline(True); await B('[data-a=qayta]'); a = await yangra(pg); S('oflayn-yuklangan', l3, 'Tarmoq uziladi, shu masala qayta tinglanadi', 'saqlangan yozuv ishlaydi', f"{a['h']}, usul {a['usul']}, vaqt {a['t']}", a['usul'] == 'ac')
    id2 = {'W3': 'W6', 'M2': 'M7'}[id]; await pg.evaluate("i=>__ms.och(i)", id2); await pg.click(f'article#{id2} {T}'); await pg.wait_for_function('__OV.xabar.length>0'); x = await pg.evaluate('__OV.xabar.slice(-1)[0]'); a = await pg.evaluate(O)
    S('oflayn-yuklanmagan', l3, f'Yuklanmagan {id2} tinglanadi', 'tanlangan tilda sababi aytiladi, subtitr davom etadi', f'xabar «{x}», subtitr «{a["sub"][:40]}»', x.startswith(XB[l3]) and len(a['sub']) > 5)
    await cx.set_offline(False); await pg.click(f'article#{id2} [data-a=qayta]'); a = await yangra(pg); S('qayta-ulanish', l3, 'Aloqa tiklanadi, «Boshidan»', 'yozuv eshitiladi', f"usul {a['usul']}, vaqt {a['t']}", a['usul'] == 'ac')
    await pg.evaluate("()=>addEventListener('pagehide',()=>localStorage.setItem('__ph',JSON.stringify([__ms.O.holat,__OV.faol().wa])))"); await pg.click('header a[href="index.html"], .brand'); await pg.wait_for_load_state(); ph = await pg.evaluate("localStorage.getItem('__ph')"); S('chiqish', l3, 'Ijro paytida boshqa sahifaga o‘tiladi', 'ovoz to‘xtaydi', ph, ph and json.loads(ph)[1] == 0)
    await cx.close()
async def yordam(s, til):
    """Xato bosqichning ovozli izohi: noto'g'ri javob → «Tinglash» havolasi; masala bayoni bilan ustma-ust tushmaydi; til almashsa qayta boshlanadi."""
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'mashq-1-1.html?lang={til}#W4', '!!window.__ms'); await pg.wait_for_selector('article#W4.och [data-a=tingla]'); S = lambda ad, l, *a: s.yoz(f'OVH-yordam-{ad}-{til}', 'mashq-1-1.html', l, *a, hash='#W4', rejim='xato izohi ovozi')
    await pg.fill('article#W4 [data-k=javob]', '5 kg'); await pg.locator('article#W4 .ms-ong button.primary').first.click(); await pg.wait_for_selector('article#W4 [data-a=xovoz]'); await pg.click('article#W4 [data-a=tingla]'); await yangra(pg); await pg.click('article#W4 [data-a=xovoz]'); await pg.wait_for_function("__ms.X.holat==='yuradi'&&__ms.X.usul==='ac'&&__OV.faol().wa===1", timeout=9000); await pg.wait_for_timeout(700)
    a = await pg.evaluate("()=>{const X=__ms.X;X.vaqt();return{t:+X.soat.toFixed(2),til:X.til,o:__ms.O.holat,wa:__OV.faol().wa,r:__OV.rng.filter(x=>Object.entries(F8OVOZI).some(([k,v])=>k[0]==='x'&&Object.values(v).some(y=>`bytes=${y[1]}-${y[2]-1}`===x[1]))).slice(-1)[0].slice(0,2),rms:+__OV.rms().toFixed(4),m:document.querySelector('.och .ms-xato').textContent.slice(0,70)}}")
    ids = await pg.evaluate("r=>Object.entries(F8OVOZI).filter(([k,v])=>Object.values(v).some(y=>`bytes=${y[1]}-${y[2]-1}`===r)).map(x=>x[0])", a['r'][1]); S('ijro', til, 'Noto‘g‘ri javobdan keyin izoh ovozi bosiladi (bayon yangrab turganda)', 'izoh ovozi o‘z tilida, bayon pauzada, bitta ovoz', f"bo‘lak {ids} {a['r'][0].split('/')[-1]}, vaqt {a['t']}, bayon {a['o']}, manba {a['wa']}, matn «{a['m']}»", a['wa'] == 1 and a['o'] == 'pauza' and a['r'][0].endswith(f'-{til}.mp3') and ids and ids[0].startswith('x-') and a['t'] > .2)
    l2 = KET[til]; await pg.click(f'.lang-switch [data-lang={l2}]'); await pg.wait_for_function("l=>__ms.X.til===l&&__ms.X.holat==='yuradi'&&__OV.faol().wa===1", arg=l2, timeout=9000); a = await pg.evaluate("()=>[__OV.src.slice(-1)[0].off,__OV.rng.slice(-1)[0][0],document.querySelector('.och .ms-xato').textContent.slice(0,60)]"); S('til', l2, f'Izoh yangrab turganda {til.upper()} → {l2.upper()}', 'izoh yangi tilda boshidan', a, a[0] < .1 and a[1].endswith(f'-{l2}.mp3')); await cx.close()
async def lab(s, til):
    cx = await s.kontekst(); pg = await s.sahifa(cx, f'mavzu-1-1.html?lang={til}', '!!window.__lab'); S = lambda ad, l, *a: s.yoz(f'OVH-lab-{ad}-{til}', 'mavzu-1-1.html', l, *a, rejim='ichki laboratoriya, 1-bosqich'); V = '.nl [data-a=ovoz]'
    P = "()=>({n:document.querySelector('.nl-n').textContent,b:document.querySelector('.nl [data-a=ovoz]').textContent,p:document.querySelector('.nl [data-a=ovoz]').getAttribute('aria-pressed'),wa:__OV.faol().wa,r:(__OV.rng.slice(-1)[0]||[]).slice(0,2),cap:document.querySelector('.nl-cap').innerText.slice(0,60),x:__OV.xabar.slice(-1)[0]||''})"
    await pg.click('.nl [data-a=keyin]'); await pg.click(V); await pg.wait_for_function('__OV.faol().wa===1&&__OV.rms()>.003'); a = await pg.evaluate(P); l2 = KET[til]
    z = await pg.evaluate("l=>{const n=__OV.src.length;document.querySelector(`.lang-switch [data-lang=${l}]`).click();return __OV.src.slice(0,n).filter(z=>!z.tugadi&&!z.uzildi).length}", l2); await pg.wait_for_function("l=>__OV.rng.slice(-1)[0][0].endsWith(`-${l}.mp3`)&&__OV.faol().wa===1", arg=l2); b = await pg.evaluate(P); off = await pg.evaluate('__OV.src.slice(-1)[0].off'); k = await pg.evaluate("([i,l])=>{const y=F8OVOZI[i][l];return`bytes=${y[1]}-${y[2]-1}`}", ['lab1.1-1', l2])
    S('til-faol', l2, f'2-qadam bayonida {til.upper()} → {l2.upper()}', 'eski ovoz shu zahoti to‘xtaydi, 2-qadam yangi tilda boshidan', f"eski manba {z}, yangi bo‘lak {b['r']}, boshlanish {off} s, qadam {b['n']}, izoh «{b['cap']}»", z == 0 and b['r'][1] == k and off == 0 and b['n'] == a['n'] and b['cap'] != a['cap'])
    await pg.click(V); a = await pg.evaluate(P); l3 = KET[l2]; await pg.click(f'.lang-switch [data-lang={l3}]'); await pg.wait_for_timeout(900); b = await pg.evaluate(P); S('til-toxtagan', l3, 'Ovoz o‘chirilgan holatda til almashadi', 'ovoz o‘zi boshlanmaydi, qadam saqlanadi', f"manba {b['wa']}, qadam {b['n']}, tugma «{b['b']}»", a['wa'] == 0 and b['wa'] == 0 and b['p'] == 'false' and b['n'] == a['n'])
    await pg.evaluate(SANA, V)
    for _ in range(5): await pg.click(V, no_wait_after=True)
    await pg.wait_for_timeout(1500); a = await pg.evaluate(P); n = await pg.evaluate('__BOS'); toq = n % 2 == 1
    S('tez-bosish', l3, 'Ovoz tugmasi 5 marta tez bosiladi', 'har bosish holatni bir marta o‘zgartiradi: toq sondan keyin bitta ovoz, juftdan keyin jim', f"yetib kelgan bosish {n}; manba {a['wa']}, yoqilgan {a['p']}", n >= 3 and a['wa'] == (1 if toq else 0) and a['p'] == ('true' if toq else 'false'))
    if not toq: await pg.click(V); await pg.wait_for_function('__OV.faol().wa===1')
    await pg.click(V); await cx.set_offline(True); await pg.click(V); await pg.wait_for_function('__OV.faol().wa===1&&__OV.rms()>.003'); S('oflayn-yuklangan', l3, 'Tarmoq uziladi, eshitilgan qadam qayta yoqiladi', 'saqlangan yozuv ishlaydi', 'signal bor', True); await pg.click(V)
    for _ in range(3): await pg.click('.nl [data-a=keyin]')
    await pg.click(V); await pg.wait_for_function('__OV.xabar.length>0'); a = await pg.evaluate(P); S('oflayn-yuklanmagan', l3, 'Yuklanmagan qadam yoqiladi', 'tanlangan tilda xabar, izoh matni ko‘rinadi', f"xabar «{a['x']}», izoh «{a['cap']}»", a['x'].startswith(XB[l3]) and len(a['cap']) > 5)
    await cx.close()
async def lab32(s, til):
    """Mustaqil laboratoriyada yozuv yo'q: qurilma ovozi zaxira; til almashsa o'sha qadam yangi tilda, tajriba holati saqlanadi."""
    cx = await s.kontekst(skriptlar=(ILGAK, "window.__SYNMS=2500", SINTEZ(['uz-UZ', 'ru-RU', 'en-US']))); pg = await s.sahifa(cx, f'lab-3-2.html?lang={til}'); S = lambda ad, l, *a: s.yoz(f'OVH-lab32-{ad}-{til}', 'lab-3-2.html', l, *a, rejim='mustaqil laboratoriya, 1-bosqich (qurilma ovozi)'); await pg.evaluate("document.querySelector('.v3').scrollIntoView()"); await pg.wait_for_selector('.v3-on')
    P = "()=>({n:document.querySelector('.tushun-n').textContent,on:document.querySelector('[data-tq=ovoz]').classList.contains('on'),cap:document.querySelector('.tushun-cap').innerText.slice(0,70),L:__SYN.map(x=>[x.l,x.t.slice(0,45),!!x.uzildi]),p:JSON.stringify(document.querySelector('.v3')._v.p),sp:speechSynthesis.speaking})"
    for _ in range(4): await pg.click('[data-tq=next]')
    await pg.click('[data-tq=ovoz]'); await pg.wait_for_function('__SYN.length>0'); await pg.wait_for_timeout(400); a = await pg.evaluate(P); l2 = KET[til]; z = await pg.evaluate("l=>{document.querySelector(`.lang-switch [data-lang=${l}]`).click();return speechSynthesis.speaking}", l2); await pg.wait_for_function("l=>__SYN.slice(-1)[0].l.startsWith(l)", arg=l2); await pg.wait_for_timeout(250); b = await pg.evaluate(P)
    S('til-faol', l2, f'5-qadamda {til.upper()} → {l2.upper()}', 'eski ovoz to‘xtaydi, 5-qadam yangi tilda; model holati o‘zgarmaydi', f"qadam {a['n']}→{b['n']}, o‘qildi {b['L'][-1]}, model {b['p']}", not z and b['n'] == a['n'] and b['L'][-1][0].startswith(l2) and b['p'] == a['p'] and b['cap'] != a['cap'] and b['cap'][:20] == b['L'][-1][1][:20])
    await pg.click('[data-tq=ovoz]'); n = await pg.evaluate('__SYN.length'); l3 = KET[l2]; await pg.click(f'.lang-switch [data-lang={l3}]'); await pg.wait_for_timeout(800); b = await pg.evaluate(P); S('til-toxtagan', l3, 'Ovoz o‘chiq, til almashadi', 'ovoz boshlanmaydi', f"yangi o‘qish {len(b['L']) - n}, {b['on']}", len(b['L']) == n and not b['on']); await cx.close()
async def bloklangan(s, til):
    """Brauzer avtomatik ijroni cheklasa: xabar va «Davom etish» tugmasi, bosilganda yozuv boshlanadi. (evaluate() bosish deb sanalmasligi uchun hammasi sahifa ichidan yuritiladi.)"""
    BT = {'uz': 'Davom etish', 'ru': 'Продолжить', 'en': 'Resume'}[til]
    cx = await s.kontekst(skriptlar=(ILGAK, "addEventListener('load',()=>F8I.ready.then(()=>setTimeout(()=>{const e=document.querySelector('[data-v]');F8OVOZI[e.dataset.v]=F8OVOZI.W1;F8OVOZ[e.dataset.v]=F8OVOZ.W1;F8V.player.play();setTimeout(()=>console.log('BLOK'+JSON.stringify([F8V.player.state,(__OV.xabar||[]).slice(-1)[0]||'',document.querySelector('.f8-player [data-p=toggle]').title,document.querySelector('.f8-player').hidden,navigator.userActivation.hasBeenActive])),1500)},300)))"))
    pg = await cx.new_page(); L = []; pg.on('console', lambda m: L.append(m.text) if m.text.startswith('BLOK') else None); await pg.goto(BAZA + f'mavzu-1-1.html?lang={til}')
    for _ in range(60):
        if L: break
        await asyncio.sleep(.2)
    a = json.loads(L[0][4:]); await pg.mouse.move(5, 5); await pg.click('.f8-player [data-p=toggle]'); await pg.wait_for_function('F8V.player.audio&&!F8V.player.audio.paused&&F8V.player.audio.currentTime>.3', timeout=8000)
    s.yoz(f'OVH-blok-{til}', 'mavzu-1-1.html', til, 'Bosishsiz (skript bilan) ijro boshlanadi: brauzer bloklaydi; so‘ng tugma bosiladi', 'tanlangan tilda xabar, ko‘rinadigan davom ettirish tugmasi, bosilganda ijro', a, a[0] == 'paused' and a[2] == BT and not a[3] and len(a[1]) > 20 and not a[4], rejim='avtomatik ijro cheklangan'); await cx.close()
F = sys.argv[1:]; s = Sinov('ovoz-holat' + ('-' + F[0] if F else ''), 6, ['--autoplay-policy=user-gesture-required'])
for t in ('uz', 'ru', 'en'): s.qosh(masala, 'mashq', 'W3', t); s.qosh(masala, 'masala', 'M2', t); s.qosh(yordam, t); s.qosh(lab, t); s.qosh(lab32, t); s.qosh(bloklangan, t)
if F: s.ishlar = [x for x in s.ishlar if x[0].__name__ == F[0]]
s.yur()
