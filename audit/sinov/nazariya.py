# -*- coding: utf-8 -*-
"""Nazariya pleyeri (V.speak): avval yozuv, keyin sintez. Loyihada nazariya yozuvi hali yo'q, shuning uchun mexanizm vaqtinchalik
xarita bilan sinaladi: birinchi 5 xatboshiga shu tildagi mavjud MP3 bo'laklari ulanadi (faqat sinov brauzerida, sayt fayllari o'zgarmaydi)."""
from yadro import *
XARITA = """(()=>{const ids=['W1','W2','W3','W5','W8'];let k=0;document.addEventListener('DOMContentLoaded',()=>{const b=[...document.querySelectorAll('[data-v]')].slice(0,5);window.__XR=b.map(e=>e.dataset.v);b.forEach((e,i)=>{F8OVOZI[e.dataset.v]=F8OVOZI[ids[i]];F8OVOZ[e.dataset.v]=F8OVOZ[ids[i]]})})})()"""
P = "()=>{const V=F8V.player,a=V.audio;return{b:(e=>e?e[2]:-1)((__OV.el[0]||{ev:[]}).ev.filter(e=>e[0]==='playing').pop()),st:V.state,i:V.i,man:V.manba,t:a?+a.currentTime.toFixed(2):-1,d:a?+(a.duration||0).toFixed(2):-1,pz:a?a.paused:null,r:a?a.playbackRate:0,au:__OV.faol().au,syn:(window.__SYN||[]).length,bar:document.querySelector('.f8-player')&&!document.querySelector('.f8-player').hidden,tog:(document.querySelector('.f8-player [data-p=toggle]')||{}).title,hint:(document.querySelector('.f8-player .hint')||{}).textContent,tm:(document.querySelector('.f8-player .tm')||{}).textContent,red:[...document.querySelectorAll('.reading')].map(e=>e.dataset.v),btn:document.querySelector('[data-f8-listen] span').textContent,toast:__OV.xabar[__OV.xabar.length-1]||'',lang:F8I.lang}}"
SARLAVHA = '[data-f8-listen]'
async def ochish(s, til='uz', yol=None, **kw):
    cx = await s.kontekst(skriptlar=(ILGAK, SINTEZ(['en-US'])), **kw); pg = await s.sahifa(cx, yol or f'mavzu-1-1.html?lang={til}'); await pg.evaluate("""()=>{const ids=['W1','W2','W3','W5','W8'],b=[...document.querySelectorAll('[data-v]')].slice(0,5);window.__XR=b.map(e=>e.dataset.v);b.forEach((e,i)=>{F8OVOZI[e.dataset.v]=F8OVOZI[ids[i]];F8OVOZ[e.dataset.v]=F8OVOZ[ids[i]]})}"""); return cx, pg
async def yangradi(pg, t=.4, sek=9):
    await pg.wait_for_function('t=>{const a=F8V.player.audio;return a&&!a.paused&&a.currentTime>t}', arg=t, timeout=sek * 1000); return await pg.evaluate(P)
def Y(s, id, til, *a, **k): return s.yoz(f'NAZ-{id}-{til}', 'mavzu-1-1.html', til, *a, rejim='nazariya pleyeri (sinov xaritasi)', **k)
BTN = {'uz': ('Tinglash', 'Pauza', 'Davom etish'), 'ru': ('Слушать', 'Пауза', 'Продолжить'), 'en': ('Listen', 'Pause', 'Resume')}
async def asosiy(s, til):
    cx, pg = await ochish(s, til); T = BTN[til]
    await pg.click(SARLAVHA); o = await yangradi(pg); ev = await pg.evaluate("()=>__OV.el[0].ev.map(e=>e[0])"); kd = await pg.evaluate("l=>F8OVOZ.W1[l].slice(-1)[0]", til)
    Y(s, 'yozuv-birinchi', til, 'Sarlavhadagi «Tinglash» haqiqiy bosiladi', 'avval yozuv ijro etiladi (playing, vaqt o‘sadi), sintez ishlatilmaydi', f"manba {o['man']}, hodisa {ev}, vaqt {o['t']}/{o['d']} s, sintez {o['syn']}, tugma «{o['btn']}», izoh «{o['hint']}»", o['man'] == 'yozuv' and 'playing' in ev and o['syn'] == 0 and abs(o['d'] - kd) < .15 and o['btn'] == T[1] and o['red'] == [(await pg.evaluate('__XR[0]'))])
    # pauza va davom ettirish: joy saqlanadi
    await pg.click('.f8-player [data-p=toggle]'); a = await pg.evaluate(P); await pg.wait_for_timeout(500); b = await pg.evaluate(P); await pg.click('.f8-player [data-p=toggle]'); await pg.wait_for_function('F8V.player.audio&&!F8V.player.audio.paused', timeout=5000); await pg.wait_for_timeout(300); c = await pg.evaluate(P)
    Y(s, 'pauza-davom', til, 'Pauza, 0,5 s kutish, «Davom etish»', 'pauzada vaqt to‘xtaydi, tugma «Davom etish», keyin o‘sha joydan davom etadi', f"pauza {a['t']}→{b['t']} s, tugma «{b['btn']}» / «{b['tog']}», davomida {c['t']} s", a['t'] == b['t'] and b['pz'] and b['btn'] == T[2] and b['tog'] == T[2] and a['t'] - .15 <= c['t'] <= a['t'] + 1.5)
    # tezlik
    await pg.select_option('.f8-player select[data-p=rate]', '1.5'); t0 = await pg.evaluate('[F8V.player.audio.currentTime,performance.now()]'); await pg.wait_for_timeout(1000); t1 = await pg.evaluate('[F8V.player.audio.currentTime,performance.now()]'); v = (t1[0] - t0[0]) / ((t1[1] - t0[1]) / 1000)
    Y(s, 'tezlik', til, 'Tezlik 1,5× tanlanadi', 'ijro 1,5 marta tez davom etadi, boshidan boshlanmaydi', f'o‘lchangan tezlik {v:.2f}×, vaqt {t0[0]:.2f}→{t1[0]:.2f}', 1.3 < v < 1.7 and t0[0] >= c['t'] - .1)
    # bo'lak chegarasi: keyingi xatboshiga o'tish
    await pg.evaluate('()=>{const a=F8V.player.audio;a.currentTime=a.duration-0.6}'); await pg.wait_for_function('F8V.player.i===1&&!F8V.player.audio.paused&&F8V.player.audio.currentTime>0.1', timeout=8000); o = await pg.evaluate(P); ev = await pg.evaluate("()=>__OV.el[0].ev.filter(e=>e[0]==='ended').map(e=>[e[2],e[3]])"); x = await pg.evaluate('__XR')
    Y(s, 'chegara', til, 'Birinchi bo‘lak oxiriga yetadi', 'bo‘lak oxirida to‘xtab, keyingi xatboshi o‘z yozuvi bilan boshlanadi', f"ended {ev}, xatboshi {o['i'] + 1}, belgilangan {o['red']}", len(ev) == 1 and abs(ev[0][0] - ev[0][1]) < .15 and o['red'] == [x[1]] and o['au'] == 1)
    # keyingi / oldingi va ketma-ket bosish
    for _ in range(3): await pg.click('.f8-player [data-p=next]', no_wait_after=True)
    for _ in range(2): await pg.click('.f8-player [data-p=prev]', no_wait_after=True)
    o = await yangradi(pg, .3); await pg.wait_for_timeout(500); o = await pg.evaluate(P)
    Y(s, 'ketma-ket', til, '«Keyingi» 3 marta, «oldingi» 2 marta tez bosiladi', 'faqat bitta ovoz yangraydi, belgilangan xatboshi ijroga mos', f"faol ovoz {o['au']}, xatboshi {o['i'] + 1}, belgilangan {o['red']}, holat {o['st']}", o['au'] == 1 and o['i'] == 2 and o['red'] == [x[2]] and o['st'] == 'playing')
    for _ in range(9): await pg.click('.f8-player [data-p=toggle]', no_wait_after=True)
    await pg.wait_for_timeout(700); o = await pg.evaluate(P)
    Y(s, 'toggle-9', til, 'Pauza/davom tugmasi 9 marta ketma-ket bosiladi', 'toq bosishdan keyin pauza: ovoz yo‘q, tugma «Davom etish»', f"holat {o['st']}, faol {o['au']}, tugma «{o['tog']}»", o['st'] == 'paused' and o['au'] == 0 and o['tog'] == T[2])
    await pg.click('.f8-player [data-p=stop]'); o = await pg.evaluate(P)
    Y(s, 'toxtatish', til, '«To‘xtatish» bosiladi', 'ovoz o‘chadi, panel yopiladi, belgi olinadi', f"holat {o['st']}, panel {o['bar']}, belgilangan {o['red']}, tugma «{o['btn']}»", o['st'] == 'idle' and not o['bar'] and not o['red'] and o['btn'] == T[0] and o['au'] == 0)
    if pg.xato: Y(s, 'konsol', til, 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
async def til_almash(s, a, b):
    """Faol bayon: darhol to'xtaydi va yangi tilda o'sha xatboshi boshidan; pauzadagi pauzada qoladi."""
    cx, pg = await ochish(s, a); await pg.click(SARLAVHA); await yangradi(pg, .2); await pg.click('.f8-player [data-p=next]'); await yangradi(pg, 1.2); v0 = await pg.evaluate(P)
    r = await pg.evaluate("""async b=>{const A=F8V.player.audio,s0=A.src,t0=performance.now(),btn=document.querySelector(`.lang-switch [data-lang=${b}]`);btn.click();const srazu=A.paused;let q=0;while(performance.now()-t0<8000){await new Promise(r=>setTimeout(r,15));if(!A.paused&&A.src!==s0&&A.currentTime>0){q=performance.now()-t0;break}}return{srazu,q:Math.round(q),t:+A.currentTime.toFixed(2),yangi:A.src!==s0,d:+A.duration.toFixed(2)}}""", b)
    await pg.wait_for_timeout(400); o = await pg.evaluate(P); kd = await pg.evaluate("l=>F8OVOZ.W2[l].slice(-1)[0]", b); rng = await pg.evaluate("()=>__OV.rng.map(x=>x[0].split('/').pop())")
    Y(s, f'faol-{a}-{b}', b, f'Ijro paytida {a.upper()} → {b.upper()} bosiladi', 'eski ovoz shu zahoti to‘xtaydi, o‘sha xatboshi yangi tilda boshidan boshlanadi', f"darhol to‘xtadi {r['srazu']}, {r['q']} ms dan keyin yangi yozuv {r['t']} s dan, uzunlik {r['d']} s (kutilgan {kd:.2f}), xatboshi {v0['i'] + 1}→{o['i'] + 1}, holat {o['st']}", r['srazu'] and r['yangi'] and r['t'] < .5 and abs(r['d'] - kd) < .15 and o['i'] == v0['i'] == 1 and o['st'] == 'playing' and o['au'] == 1 and any(x.endswith(f'-{b}.mp3') for x in rng))
    await pg.click('.f8-player [data-p=toggle]'); await pg.click(f'.lang-switch [data-lang={a}]'); await pg.wait_for_timeout(900); o = await pg.evaluate(P)
    Y(s, f'pauza-{b}-{a}', a, f'Pauzada {b.upper()} → {a.upper()} bosiladi', 'pauza saqlanadi, ovoz boshlanmaydi, tugma tanlangan tilda', f"holat {o['st']}, faol {o['au']}, tugma «{o['tog']}», xatboshi {o['i'] + 1}", o['st'] == 'paused' and o['au'] == 0 and o['tog'] == BTN[a][2] and o['i'] == 1)
    await pg.click('.f8-player [data-p=toggle]'); o = await yangradi(pg, .2); kd = await pg.evaluate("l=>F8OVOZ.W2[l].slice(-1)[0]", a)
    Y(s, f'pauzadan-{a}', a, '«Davom etish» bosiladi', 'xatboshi yangi tilda boshidan o‘qiladi', f"boshlanish {o['b']} s, uzunlik {o['d']} s (kutilgan {kd:.2f})", 0 <= o['b'] < .3 and abs(o['d'] - kd) < .15)
    await cx.close()
async def tez_til(s):
    cx, pg = await ochish(s, 'uz'); await pg.click(SARLAVHA); await yangradi(pg)
    await pg.evaluate("()=>{for(const l of ['ru','en','uz','ru','en','uz','en'])document.querySelector(`.lang-switch [data-lang=${l}]`).click()}"); await pg.wait_for_function('!F8V.player.audio.paused', timeout=8000); await pg.wait_for_timeout(700); o = await pg.evaluate(P); kd = await pg.evaluate("F8OVOZ.W1.en.slice(-1)[0]")
    Y(s, 'tez-til', 'en', 'Til 7 marta ketma-ket almashtiriladi (oxirgisi EN)', 'faqat oxirgi tanlangan tilda bitta ovoz', f"til {o['lang']}, faol ovoz {o['au']}, uzunlik {o['d']} s (kutilgan {kd:.2f}), holat {o['st']}", o['lang'] == 'en' and o['au'] == 1 and abs(o['d'] - kd) < .15); await cx.close()
async def oflayn(s, til):
    XB = {'uz': 'Internet aloqasi yo‘q', 'ru': 'Нет подключения к интернету', 'en': 'You are offline'}[til]
    cx, pg = await ochish(s, til); await pg.click(SARLAVHA); await yangradi(pg); await pg.wait_for_timeout(600)  # 2-bo'lak ham oldindan yuklanadi
    await cx.set_offline(True); await pg.click('.f8-player [data-p=next]'); o = await yangradi(pg)
    Y(s, 'oflayn-yuklangan', til, 'Tarmoq uziladi, oldindan yuklangan xatboshi ochiladi', 'saqlangan yozuv oflayn ishlaydi', f"holat {o['st']}, vaqt {o['t']} s, xatboshi {o['i'] + 1}", o['st'] == 'playing' and o['i'] == 1)
    await pg.click('.f8-player [data-p=next]'); await pg.click('.f8-player [data-p=next]'); await pg.wait_for_function("F8V.player.state==='paused'", timeout=8000); o = await pg.evaluate(P)
    Y(s, 'oflayn-yuklanmagan', til, 'Hali yuklanmagan xatboshi ochiladi', 'tanlangan tilda xabar chiqadi, pleyer pauzada, xatboshi o‘tkazib yuborilmaydi', f"holat {o['st']}, xabar «{o['toast']}», xatboshi {o['i'] + 1}, sintez {o['syn']}", o['st'] == 'paused' and o['toast'].startswith(XB) and o['i'] == 3 and o['syn'] == 0)
    await cx.set_offline(False); await pg.click('.f8-player [data-p=toggle]'); o = await yangradi(pg)
    Y(s, 'qayta-ulanish', til, 'Aloqa tiklanadi, «Davom etish» bosiladi', 'o‘sha xatboshi yozuvi ijro etiladi', f"holat {o['st']}, vaqt {o['t']} s, xatboshi {o['i'] + 1}", o['st'] == 'playing' and o['i'] == 3); await cx.close()
async def server_xato(s, til):
    XB = {'uz': 'Ovoz yozuvi yuklanmadi', 'ru': 'Запись не загрузилась', 'en': 'The recording did not load'}[til]
    cx, pg = await ochish(s, til); await pg.route('**/*.mp3', lambda r: r.fulfill(status=503, body='')); await pg.click(SARLAVHA); await pg.wait_for_function("F8V.player.state==='paused'", timeout=8000); o = await pg.evaluate(P)
    Y(s, 'yuklash-xatosi', til, 'MP3 serverdan 503 qaytadi', 'tanlangan tilda xabar, pauza, sintez bilan yashirilmaydi', f"holat {o['st']}, xabar «{o['toast']}», sintez {o['syn']}", o['st'] == 'paused' and o['toast'].startswith(XB) and o['syn'] == 0); await cx.close()
async def sintez(s, til, ovozlar, kut):
    """Yozuv yo'q xatboshi: shu tildagi qurilma ovozi bo'lsa — zaxira; bo'lmasa — xabar, boshqa til ovozi ishlatilmaydi."""
    cx = await s.kontekst(skriptlar=(ILGAK, SINTEZ(ovozlar))); pg = await s.sahifa(cx, f'mavzu-1-1.html?lang={til}'); await pg.click(SARLAVHA); await pg.wait_for_timeout(1500 if kut else 1900); o = await pg.evaluate(P); L = await pg.evaluate('__SYN.slice(0,2).map(x=>[x.l,x.t.slice(0,60)])'); mos = await pg.evaluate("()=>{const e=document.querySelectorAll('[data-v]')[F8V.player.i];return e?e.textContent.trim().slice(0,30):''}")
    if kut: Y(s, 'zaxira-sintez', til, f'Yozuv yo‘q, qurilmada {ovozlar} ovozi bor', 'shu tildagi qurilma ovozi zaxira sifatida o‘qiydi, izoh buni aytadi', f"manba {o['man']}, o‘qildi {L}, izoh «{o['hint'][:60]}»", o['man'] == 'sintez' and len(L) > 0 and all(x[0].startswith(til) for x in L))
    else: Y(s, 'ovoz-yoq', til, f'Yozuv yo‘q, qurilmada faqat {ovozlar} ovozi bor', 'boshqa til ovozi bilan o‘qilmaydi, tanlangan tilda xabar chiqadi', f"o‘qildi {L}, holat {o['st']}, xabar «{o['toast'][:90]}»", len(L) == 0 and o['st'] == 'paused' and len(o['toast']) > 20 and (til != 'ru' or 'голоса' in o['toast']))
    await cx.close()
async def chiqish(s):
    cx, pg = await ochish(s, 'ru'); await pg.click(SARLAVHA); await yangradi(pg); await pg.evaluate("()=>{window.__q=[];addEventListener('pagehide',()=>{localStorage.setItem('__ph',JSON.stringify([F8V.player.audio.paused,F8V.player.state]))})}")
    await pg.click('header a[href="index.html"], .brand, header a'); await pg.wait_for_load_state(); await pg.wait_for_timeout(300); ph = await pg.evaluate("localStorage.getItem('__ph')"); await pg.go_back(); await pg.wait_for_function('window.F8V&&document.documentElement.classList.contains("f8-ready")'); await pg.wait_for_timeout(700); o = await pg.evaluate(P)
    Y(s, 'sahifadan-chiqish', 'ru', 'Ijro paytida bosh sahifaga o‘tiladi, so‘ng «orqaga»', 'chiqishda ovoz to‘xtaydi; qaytganda o‘zi boshlanmaydi', f'chiqishda [to‘xtagan, holat] {ph}; qaytganda holat {o["st"]}, faol {o["au"]}, til {o["lang"]}', ph and json.loads(ph)[0] is not False and o['au'] == 0 and o['st'] in ('idle', 'paused') and o['lang'] == 'ru'); await cx.close()
async def bitta_ovoz(s):
    """Sahifa bayoni + laboratoriya ovozi: bir vaqtda faqat bittasi."""
    cx, pg = await ochish(s, 'uz'); await pg.click(SARLAVHA); await yangradi(pg); await pg.wait_for_function('!!window.__lab', timeout=20000); await pg.locator('.nl [data-a=ovoz]').scroll_into_view_if_needed(); await pg.click('.nl [data-a=ovoz]'); await pg.wait_for_function('__OV.src.length>0', timeout=15000); await pg.wait_for_timeout(300); o = await pg.evaluate(P); f = await pg.evaluate('__OV.faol()')
    Y(s, 'bitta-ovoz-lab', 'uz', 'Nazariya o‘qilayotganda laboratoriya bayoni yoqiladi', 'nazariya pauzaga o‘tadi, faqat laboratoriya eshitiladi', f"nazariya {o['st']}, <audio> {f['au']}, WebAudio {f['wa']}, tugma «{o['btn']}»", o['st'] == 'paused' and f == {'wa': 1, 'au': 0})
    await pg.click('.f8-player [data-p=toggle]'); await yangradi(pg); f = await pg.evaluate('__OV.faol()'); ap = await pg.get_attribute('.nl [data-a=ovoz]', 'aria-pressed')
    Y(s, 'bitta-ovoz-naz', 'uz', 'Laboratoriya bayoni paytida nazariya davom ettiriladi', 'laboratoriya ovozi o‘chadi, faqat nazariya eshitiladi', f"<audio> {f['au']}, WebAudio {f['wa']}, laboratoriya tugmasi {ap}", f == {'wa': 0, 'au': 1} and ap == 'false'); await cx.close()
async def erta(s, til):
    """3D kutubxona kech yuklanadi, o'quvchi esa darhol «Tinglash»ni bosadi: laboratoriya ishga tushganda bayon uzilmaydi."""
    cx = await s.kontekst(skriptlar=(ILGAK, SINTEZ(['en-US']), "addEventListener('DOMContentLoaded',()=>{})")); pg = await cx.new_page(); pg.xato = []
    async def sekin(r): await asyncio.sleep(2.5); await r.continue_()
    await pg.route('**/three.min.js', sekin); await pg.goto(BAZA + f'mavzu-1-1.html?lang={til}', wait_until='commit'); await pg.wait_for_function('window.F8V&&document.documentElement.classList.contains("f8-ready")', timeout=15000); erta = await pg.evaluate('!window.__lab')
    await pg.wait_for_function('!!window.F8OVOZI', timeout=15000); await pg.evaluate("()=>{const e=document.querySelector('[data-v]');F8OVOZI[e.dataset.v]=F8OVOZI.M3;F8OVOZ[e.dataset.v]=F8OVOZ.M3}"); l0 = await pg.evaluate('!!window.__lab'); await pg.click(SARLAVHA); await yangradi(pg, .2); await pg.wait_for_function('!!window.__lab', timeout=15000); await pg.wait_for_timeout(900); o = await pg.evaluate(P)
    Y(s, 'erta-tinglash', til, 'Laboratoriya yuklanib bo‘lmasdan «Tinglash» bosiladi', 'laboratoriya ishga tushganda ham bayon davom etadi', f"bosilganda laboratoriya tayyor: {l0}; keyin holat {o['st']}, vaqt {o['t']} s, faol {o['au']}", o['st'] == 'playing' and o['au'] == 1); await cx.close()
NOM_ATOQLI = r'OpenStax|HyperPhysics|audioXpress|YouTube|LibreTexts'  # to'g'ri yozilgan atoqli nomlar, qo'shilib ketgan so'z emas
OQ = {'uz': ('kvadrat ildiz', 'bo‘lingan', 'taxminan', 'demak'), 'ru': ('квадратный корень', 'делить', 'приблизительно', 'следовательно'), 'en': ('square root', 'over', 'approximately', 'therefore')}
async def oqish(s, til):
    """Hamma xatboshining o'qiladigan matni: xom LaTeX yo'q, bo'laklar qo'shilib ketmaydi, formula tanlangan tilda so'z bilan o'qiladi."""
    cx, pg = await ochish(s, til); L = await pg.evaluate("""()=>{const P=F8V.player,o=[];document.querySelectorAll('details').forEach(d=>d.open=true);const sp=P.speak;P.speak=(id,t)=>{o.push([id,t]);return new Promise(()=>{})};P.collect();P.state='playing';for(let i=0;i<P.blocks.length;i++)if(P.readable(P.blocks[i]))P.jump(i);P.stop();P.speak=sp;return o}""")
    xom = [x for x in L if re.search(r'[\\\\{}$^_]|undefined|NaN', x[1])]; qosh = [x for x in L if re.search(r'\d(?!D\b|-)[A-Za-zА-Яа-яЁё]{3,}|[a-zа-яё][A-ZА-ЯЁ][a-zа-яё]{2,}', re.sub(NOM_ATOQLI, '', x[1]))]; F = [t for _, t in L if OQ[til][0] in t.lower()]
    Y(s, 'oqish', til, f'{len(L)} xatboshi pleyerga beriladigan matn bo‘yicha tekshiriladi', 'xom LaTeX va qo‘shilib ketgan so‘z yo‘q; √ va kasr so‘z bilan o‘qiladi', f'xom {xom[:2]}; qo‘shilgan {qosh[:2]}; formula «{(F or [""])[0][:170]}»', len(L) > 120 and not xom and not qosh and any(all(w in t.lower() for w in OQ[til][:2]) for t in F)); await cx.close()
import re, sys
FAQAT = sys.argv[1:]; s = Sinov('nazariya' + ('-' + FAQAT[0] if FAQAT else ''), 5, ['--disable-3d-apis'] if 'yengil' in FAQAT else [])
for l in ('uz', 'ru', 'en'): s.qosh(oqish, l); s.qosh(asosiy, l); s.qosh(oflayn, l); s.qosh(server_xato, l)
for a, b in (('uz', 'ru'), ('ru', 'en'), ('en', 'uz')): s.qosh(til_almash, a, b)
[s.qosh(erta, l) for l in ('uz', 'ru', 'en')]; s.qosh(tez_til); s.qosh(chiqish); s.qosh(bitta_ovoz)
s.qosh(sintez, 'en', ['en-US'], True); s.qosh(sintez, 'ru', ['ru-RU', 'en-US'], True); s.qosh(sintez, 'uz', ['uz-UZ'], True); s.qosh(sintez, 'ru', ['en-US'], False); s.qosh(sintez, 'uz', ['en-US', 'tr-TR'], False); s.qosh(sintez, 'en', ['ru-RU'], False)
if FAQAT and FAQAT[0] != 'yengil': s.ishlar = [x for x in s.ishlar if x[0].__name__ == FAQAT[0]]
s.yur()
