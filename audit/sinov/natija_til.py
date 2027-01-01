# -*- coding: utf-8 -*-
"""«Natijalarim»: sun'iy o'quvchi test, topshiriq va laboratoriya bajaradi; jadval, CSV va tozalash oynasi UZ → RU → EN → UZ da. Alohida profil, asl natijalarga tegilmaydi.
Ishlatish: python natija_til.py   (F8_BAZA, F8_CHIQISH)"""
import re, sys
from yadro import *
from til_holat import YORDAM, QOLGAN, SZ
CSV = "window.__csv=[];{const o=URL.createObjectURL;URL.createObjectURL=b=>{if(b instanceof Blob&&/csv/.test(b.type))b.text().then(t=>__csv.push(t));return o.call(URL,b)}}"
UZS = set(SZ['uz'])
async def ish(s):
    cx = await s.kontekst(skriptlar=(YORDAM, CSV), accept_downloads=True); S = lambda id, til, q, k, o, ok: s.yoz('NATIJA-' + id, 'natijalarim.html', til, q, k, o, ok)
    for nom in ('qoshimcha-1-1', 'qoshimcha-3-2', 'qoshimcha-4-9', 'mavzu-1-1', 'mavzu-4-5'):  # o'quvchi ishi
        pg = await s.sahifa(cx, nom + '.html'); await pg.evaluate("async()=>{__toldir();const W=t=>new Promise(r=>setTimeout(r,t));for(const q of ['[data-check]','[data-check-ans]','[data-self]','[data-save]','.hint','[data-hint]'])for(const e of [...document.querySelectorAll('main '+q)].slice(0,14)){try{e.click()}catch(x){}await W(15)}}"); await pg.wait_for_timeout(300); await pg.close()
    pg = await s.sahifa(cx, 'lab-4-5.html'); await pg.evaluate("document.querySelector('.v3').scrollIntoView()"); await pg.wait_for_timeout(900)
    await pg.evaluate("""async()=>{const W=t=>new Promise(r=>setTimeout(r,t)),$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];for(let i=0;i<14&&$('.mustaqil')&&$('.mustaqil').hidden;i++){const k=$('[data-tq=next]');if(!k)break;k.click();await W(60)}$$('.equip input').forEach((l,i)=>{l.checked=i%2===0});$('[data-equip]')&&$('[data-equip]').click();const tr=$$('table.lt tbody tr');for(const r of tr){const b=r.querySelector('[data-set]');if(b){b.click();await W(60)}r.querySelectorAll('input').forEach(e=>{e.value='3';e.dispatchEvent(new Event('input',{bubbles:true}))});const q=r.querySelector('[data-row]');if(q)q.click();await W(30)}const x=$('.lxul');if(x){x.value='Elementlar soni ortsa, kuchlanish ham shuncha ortadi: 3 V.';x.dispatchEvent(new Event('input',{bubbles:true}))}for(const q of ['[data-finish]','[data-save]','[data-done]','[data-yakun]']){const b=$(q);if(b){b.click();await W(60)}}}"""); await pg.wait_for_timeout(300)
    kal = await pg.evaluate("()=>Object.keys(localStorage).filter(k=>k.startsWith('f8m:')).length"); S('yozuv', 'uz', 'Sun’iy o‘quvchi 5 sahifa va 1 laboratoriyada ishlaydi', 'natija xotirada paydo bo‘ladi', f'{kal} yozuv', kal > 10); await pg.close()
    pg = await s.sahifa(cx, 'natijalarim.html'); await pg.wait_for_timeout(500); N = r"()=>{const b=document.querySelector('.natija');return{tr:b.querySelectorAll('tbody tr').length,son:(b.innerText.match(/\d+(?:[.,]\d+)?/g)||[]).map(x=>x.replace(',','.')).join(' '),h:[...b.querySelectorAll('th')].map(e=>e.textContent)}}"
    n0 = await pg.evaluate(N)
    for nq, til in enumerate(('uz', 'ru', 'en', 'uz')):
        await pg.click(f'.lang-switch [data-lang={til}]'); await pg.wait_for_function(f"F8I.lang==='{til}'"); await pg.wait_for_timeout(350); n = await pg.evaluate(N); ar = await pg.evaluate(f"__aralash('{til}')"); tq = await pg.evaluate(QOLGAN); tan = await pg.evaluate("()=>[document.querySelectorAll('.lang-switch').length,document.querySelectorAll('main .lang-switch').length]")
        S(f"jadval-{til}{'-qaytgach' if nq == 3 else ''}", til, f'Hisobot {til.upper()} tilida ochiladi', 'qator va sonlar o‘zgarmaydi, matn shu tilda', f"{n['tr']} qator; sonlar teng: {n['son'] == n0['son']}; ustunlar {n['h'][:9]}; aralash {ar[:4]}; tarjimasiz {tq[:4]}; tanlagich {tan}; konsol {pg.xato[:2]}", n['tr'] == n0['tr'] and n['son'] == n0['son'] and n['tr'] > 5 and not ar and not tq and tan == [1, 0] and not pg.xato)
        await pg.evaluate('()=>{window.__csv=[]}'); await pg.click('[data-csvall]'); await pg.wait_for_function('window.__csv.length>0', timeout=6000); c = (await pg.evaluate('()=>window.__csv[0]')).lstrip('\ufeff'); q = c.split('\r\n'); w = {x.lower() for x in re.findall(r"[^\W\d_]+(?:[‘’'][^\W\d_]+)*", c)}
        yot = sorted(x for x in w if len(x) > 2 and (x in UZS if til != 'uz' else re.search('[а-яё]', x)))[:6] + (sorted(x for x in w if re.search('[а-яё]', x))[:4] if til == 'en' else [])
        S(f"csv-{til}{'-qaytgach' if nq == 3 else ''}", til, f'CSV {til.upper()} tilida yuklanadi', 'sarlavha va ko‘rsatkichlar shu tilda', f'{len(q)} qator; sarlavha {q[0][:120]}; begona so‘z {yot}', len(q) > 10 and not yot)
    await pg.click('[data-wipe]'); a = await pg.evaluate("()=>!document.querySelector('.wipe-ask').hidden"); await pg.click('[data-wipe-no]'); b = await pg.evaluate("()=>[document.querySelector('.wipe-ask').hidden,Object.keys(localStorage).filter(k=>k.startsWith('f8m:')).length]")
    S('bekor', 'uz', '«Natijalarni tozalash» → «Bekor qilish»', 'hech narsa o‘chmaydi', f'oyna ochildi {a}; yopildi {b[0]}; yozuv {b[1]}', a and b[0] and b[1] >= kal)
    await pg.evaluate("()=>localStorage.setItem('boshqa-dastur','1')"); await pg.click('[data-wipe]'); await pg.click('[data-wipe-ok]'); await pg.wait_for_timeout(400); d = await pg.evaluate("()=>[Object.keys(localStorage).filter(k=>k.startsWith('f8m:')).length,localStorage.getItem('boshqa-dastur'),localStorage.getItem('f8-til3')]")
    S('tozala', 'uz', '«Natijalarni tozalash» → «Ha, o‘chirilsin»', 'faqat darslik natijalari o‘chadi; til va boshqa ma’lumot qoladi', d, d[0] == 0 and d[1] == '1' and d[2] is not None); await cx.close()
if __name__ == '__main__':
    s = Sinov('natija-til', 1); s.qosh(ish); s.yur()
