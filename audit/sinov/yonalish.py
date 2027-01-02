# -*- coding: utf-8 -*-
"""Hash yo'nalishlari: 56 parametrli manzil ichki havolani haqiqiy bosish, yangilash, ortga va oldinga qaytish bilan; sinov sahifalaridagi oddiy #id nishonlari.
Har safar manzil bilan birga haqiqiy ochilgan sahna yoki filtr yoziladi."""
import sys, collections
from yadro import *
YER = os.path.dirname(os.path.abspath(__file__)); ST = json.load(open(os.path.join(YER, 'havolalar.json'), encoding='utf-8'))
JS = r'''async () => { const f = location.pathname.split('/').pop(), W = ms => new Promise(r => setTimeout(r, ms));
  if (f === 'model.html') { for (let i = 0; i < 90 && !document.querySelector('.v3 canvas'); i++) await W(100); const v = document.querySelector('.v3'); return [v && v.dataset.scene, (document.querySelector('.mtitle') || {}).textContent, !!document.querySelector('.v3 canvas')]; }
  if (f === 'model-zichlik.html') { for (let i = 0; i < 90 && !document.querySelector('#scenes .btn.on'); i++) await W(100); await W(250); const b = document.querySelector('#scenes .btn.on'); return [b && b.dataset.s, b && b.textContent, !!document.querySelector('canvas')]; }
  for (let i = 0; i < 40 && !document.querySelector('.mcount').textContent; i++) await W(50); await W(80); const vis = [...document.querySelectorAll('.mlist .mcard')].filter(x => !x.hidden); return [[...new Set(vis.map(x => x.dataset.topic))].join(), vis.length + ' masala', vis.length > 0]; }'''
SCN = ['hajm', 'kub', 'tosh', 'suyuqlik', 'suzish', 'aysberg', 'minora', 'kema']  # model-zichlik.js dagi sahnalar tartibi
def kutilgan(h): k = dict(x.split('=', 1) for x in h.split('&')); return k.get('sahna') or k.get('mavzu') or '0'
async def ochildi(pg): await pg.wait_for_load_state('load'); return await pg.evaluate(JS)
async def zichlik(s, nishon, h, manba):
    """Zichlik modeli yopiq panel ichida: panel tugmasi haqiqiy bosiladi; ichki oyna (iframe) manzili ham tekshiriladi."""
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, manba); a = f'{nishon}#{h}'; k = kutilgan(h) if 'scene=' not in h else str(SCN.index(h.split('scene=')[1])); I = f'YON-{nishon[:-5]}-{h}'; await pg.locator('[data-zichlik]').first.click(); await pg.wait_for_selector('#zichlik-oyna:not([hidden])')
    if 'scene=' in h:
        fr = await (await pg.wait_for_selector('#zichlik-oyna iframe[src]')).content_frame(); await fr.wait_for_load_state('load'); r1 = await fr.evaluate(JS); ich = await fr.evaluate("document.querySelectorAll('.lang-switch,body [data-lang]').length"); p2 = await s.sahifa(cx, a, 'true'); r2 = await ochildi(p2); await p2.reload(); r3 = await ochildi(p2)
        ok = all(str(r[0]) == k and r[2] for r in (r1, r2, r3)) and ich == 0; ol = f'ichki oyna {r1[:2]}, til tanlagichi {ich}; bevosita {r2[:2]}; yangilash {r3[:2]}'; qad = f'{manba} dagi panel ochiladi (ichki oyna), manzil bevosita ochiladi, yangilanadi'
    else:
        l = pg.locator('#zichlik-oyna a[href*="model-zichlik"]').first; await l.evaluate("e=>e.removeAttribute('target')"); await l.click(); await pg.wait_for_url('**/' + a); r1 = await ochildi(pg); await pg.reload(); r2 = await ochildi(pg); await pg.go_back(wait_until='load'); u3 = pg.url.split('/')[-1].split('?')[0].split('#')[0]; await pg.go_forward(wait_until='load'); r4 = await ochildi(pg); k = str(r1[0]); ok = all(str(r[0]) == '0' or r[0] == r1[0] for r in (r1, r2, r4)) and all(r[2] for r in (r1, r2, r4)) and u3 == manba; ol = f'havola {r1[:2]}; yangilash {r2[:2]}; ortga {u3}; oldinga {r4[:2]}'; qad = f'{manba} dagi panel ochiladi, «To‘liq oynada ochish» bosiladi, yangilanadi, ortga, oldinga'
    s.yoz(I, nishon, 'uz', qad, f'har safar «{k}» sahnasi ochiladi, ichki til tanlagichi 0', ol + f'; konsol {pg.xato[:2]}', ok and not pg.xato, hash='#' + h, rejim='yo‘naltirish'); await cx.close()
async def param(s, nishon, h, manba):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, manba); a = f'{nishon}#{h}'; k = kutilgan(h); I = f'YON-{nishon[:-5]}-{h}'
    n = await pg.evaluate("a=>{const e=[...document.querySelectorAll('a[href]')].find(e=>e.getAttribute('href')===a);if(!e)return 0;for(let d=e.closest('details');d;d=d.parentElement.closest('details'))d.open=true;e.removeAttribute('target');e.setAttribute('data-sinov','1');e.scrollIntoView({block:'center',behavior:'instant'});return 1}", a); assert n, 'havola topilmadi: ' + a
    await pg.click('[data-sinov]'); await pg.wait_for_url('**/' + a); r1 = await ochildi(pg); await pg.reload(); r2 = await ochildi(pg); u2 = pg.url.split('/')[-1]; await pg.go_back(wait_until='load'); u3 = pg.url.split('/')[-1].split('?')[0].split('#')[0]; await pg.go_forward(wait_until='load'); r4 = await ochildi(pg); u4 = pg.url.split('/')[-1]
    ok = all(str(r[0]) == k and r[2] for r in (r1, r2, r4)) and u3 == manba and u2.startswith(nishon) and u4.startswith(nishon) and not pg.xato
    s.yoz(I, nishon, 'uz', f'{manba} dagi havola bosiladi, yangilanadi, ortga, oldinga', f'har safar «{k}» sahnasi/filtri; ortga qaytganda {manba}', f'havola {r1[:2]}; yangilash {r2[:2]} ({u2}); ortga {u3}; oldinga {r4[:2]}; konsol {pg.xato[:2]}', ok, hash='#' + h, rejim='yo‘naltirish'); await cx.close()
async def bir_oyna(s):
    """Ochiq turgan model sahifasida manzil qatoridagi hash o'zgartiriladi."""
    for nishon, a, b in (('model.html', 'sahna=om&mode=demo', 'sahna=joul&mode=demo'), ('masalalar.html', 'mavzu=4.9', 'mavzu=5.2'), ('model-zichlik.html', 'mode=demo&scene=hajm', 'mode=demo')):
        cx = await s.kontekst(skriptlar=()); pg = await cx.new_page(); pg.xato = []; await pg.goto(BAZA + f'{nishon}#{a}'); r1 = await ochildi(pg); await pg.evaluate("h=>{location.hash=h}", b); await pg.wait_for_timeout(900); r2 = await ochildi(pg)
        s.yoz(f'YON-hashchange-{nishon[:-5]}', nishon, 'uz', f'Sahifa ochiq turganda manzil #{a} dan #{b} ga o‘zgartiriladi (yangilanmasdan)', f'yangi sahna/filtr «{kutilgan(b)}» ochiladi', f'{r1[:2]} → {r2[:2]}', str(r2[0]) == kutilgan(b), hash='#' + b, rejim='yo‘naltirish: hashchange'); await cx.close()
async def nishonlar(s, bet, til):
    """Sinov sahifasidagi har bir noyob ichki #id: bosilganda nishon ko'rinadi; oxirgisi yangilash, ortga, oldinga bilan."""
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{bet}.html?lang={til}', '!!window.__lab' if bet == 'mavzu-1-1' else '!!window.__ms' if bet[:4] in ('mash', 'masa') else 'document.documentElement.classList.contains("f8-ready")')
    L = await pg.evaluate("()=>[...new Set([...document.querySelectorAll('a[href^=\"#\"]')].filter(e=>e.getAttribute('href').length>1&&!e.classList.contains('skip-link')).map(e=>e.getAttribute('href')))]"); K = "h=>{const e=document.getElementById(decodeURIComponent(h.slice(1)));if(!e)return null;const b=e.getBoundingClientRect(),p=(document.querySelector('header')||{getBoundingClientRect:()=>({bottom:0})}).getBoundingClientRect().bottom;return[Math.round(b.top),Math.round(p),innerHeight,document.querySelectorAll('#'+CSS.escape(h.slice(1))).length,scrollY+innerHeight>=document.documentElement.scrollHeight-3]}"
    TIN = "()=>new Promise(r=>{let y=scrollY,n=0;const f=()=>{if(Math.abs(scrollY-y)<.5){if(++n>12)return r()}else n=0;y=scrollY;requestAnimationFrame(f)};requestAnimationFrame(f)})"; X = []; ok1 = lambda r: bool(r) and r[3] == 1 and (-6 <= r[0] <= r[2] * .6 or (r[4] and 0 <= r[0] < r[2]))
    for h in L:
        await pg.evaluate("h=>{const e=[...document.querySelectorAll('a')].find(e=>e.getAttribute('href')===h&&e.getClientRects().length)||[...document.querySelectorAll('a')].find(e=>e.getAttribute('href')===h);e.click()}", h); await pg.wait_for_timeout(120); await pg.evaluate(TIN); X.append((h, await pg.evaluate(K, h)))
    yom = [x for x in X if not ok1(x[1])]; s.yoz(f'YON-id-{bet}-{til}', bet + '.html', til, f'{len(L)} ta noyob ichki #id havolasi bosiladi', 'nishon bitta, u ekranda (yopishqoq panel ostida qolmaydi)', yom[:4] or f'{len(L)} nishon ochildi', not yom, rejim='yo‘naltirish: #id')
    async def yetdi():  # sahifa nishonga silliq suriladi: joyiga yetishi 6 soniyagacha kutiladi, keyin 0,5 s o'tib yana o'lchanadi
        await pg.wait_for_timeout(1500)
        for _ in range(18):
            if ok1(await pg.evaluate(K, h)): await pg.wait_for_timeout(500); break
            await pg.wait_for_timeout(250)
        return await pg.evaluate(K, h)
    if L:
        h = L[len(L) // 2]; await pg.goto(BAZA + f'{bet}.html?lang={til}{h}'); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")', timeout=20000); r1 = await yetdi(); await pg.reload(); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")', timeout=20000); r2 = await yetdi(); await pg.goto(BAZA + 'annotatsiya.html'); await pg.go_back(); r3 = await yetdi(); u = pg.url.split('/')[-1]; await pg.go_forward(); u4 = pg.url.split('/')[-1]
        s.yoz(f'YON-id-qayta-{bet}-{til}', bet + '.html', til, 'Bevosita ochiladi, yangilanadi, boshqa sahifadan ortga qaytiladi, oldinga o‘tiladi', 'nishon ekranda, til va hash saqlanadi', f'bevosita {r1}; yangilash {r2}; ortga {r3} ({u}); oldinga {u4}', ok1(r1) and ok1(r2) and ok1(r3) and u.endswith(h) and u4 == 'annotatsiya.html', hash=h, rejim='yo‘naltirish: #id')
    await cx.close()
if __name__ == '__main__':
    s = Sinov('yonalish', 6)
    F = sys.argv[1:]
    for n, h, m in ST: s.qosh(zichlik if n == 'model-zichlik.html' else param, n, h, m)
    s.qosh(bir_oyna)
    if F: s.nom += '-' + F[0]; s.out = s.out.replace('.json', '-' + F[0] + '.json'); s.ishlar = [x for x in s.ishlar if x[0].__name__ == F[0]]
    for b in () if F else ('index', 'bob-1', 'mavzu-1-1', 'mashq-1-1', 'masala-1-1', 'lab-3-2'):
        for t in ('uz', 'ru', 'en'): s.qosh(nishonlar, b, t)
    s.yur()
