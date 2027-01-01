# -*- coding: utf-8 -*-
"""Tuzatishdan oldingi va keyingi nusxa tezligi bir xil sharoitda, navbatma-navbat o'lchanadi (har safar toza profil, kesh bo'sh).
Ikki rejim: stol (1366×768, cheklovsiz) va telefon emulyatsiyasi (390×844, protsessor 4 marta sekin, 1,6 Mbit/s, 150 ms). Haqiqiy telefonda o'lchanmagan.
Uchinchi rejim (oqim): sahifa ochilguncha asosiy oqim sarflagan protsessor vaqti. U kompyuterdagi boshqa dasturlar yuklamasiga deyarli bog'liq emas.
Ishlatish: python tezlik.py <asl manzil> <yangi manzil> [takror] [stol|telefon|oqim] [sahifalar, vergul bilan] [natija fayli nomi]"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, json, os, statistics as st, sys, time
from playwright.async_api import async_playwright
A, Y = sys.argv[1:3]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 5; YER = os.path.dirname(os.path.abspath(__file__)); ARG = sys.argv[4:] + [''] * 3; OUT = NATIJA + '/' + (ARG[2] or 'tezlik.json')
S = {'index.html': 'document.documentElement.classList.contains("f8-ready")||document.readyState==="complete"', 'bob-1.html': 'document.readyState==="complete"', 'mavzu-1-1.html': '!!window.__lab', 'mavzu-4-1.html': '!!window.__lab', 'mavzu-6-5.html': '!!window.__lab', 'mashq-1-1.html': '!!window.__ms', 'masala-1-1.html': '!!window.__ms', 'lab-3-2.html': '!!document.querySelector(".v3-on")||document.readyState==="complete"'}
KUZ = """(()=>{const P=window.__P={lcp:0,fcp:0,tbt:0,cls:0};new PerformanceObserver(l=>{for(const e of l.getEntries())P.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.name==='first-contentful-paint')P.fcp=e.startTime}).observe({type:'paint',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())P.tbt+=Math.max(0,e.duration-50)}).observe({type:'longtask',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)P.cls+=e.value}).observe({type:'layout-shift',buffered:true})})()"""
KADR = "()=>new Promise(r=>{const T=[];let a=performance.now();const t0=a,f=t=>{const n=performance.now();T.push(n-a);a=n;n-t0<2500?requestAnimationFrame(f):r(T.slice(2))};requestAnimationFrame(f)})"
SAHNA = {'mavzu-1-1.html': '.nl', 'mavzu-4-1.html': '.nl', 'mavzu-6-5.html': '.nl', 'lab-3-2.html': '.v3', 'mashq-1-1.html': 'article canvas', 'masala-1-1.html': 'article canvas'}
async def bir(br, baza, sah, tel):
    cx = await br.new_context(viewport={'width': 390, 'height': 844} if tel else {'width': 1366, 'height': 768}, device_scale_factor=2 if tel else 1, is_mobile=tel, has_touch=tel, service_workers='block'); await cx.add_init_script(KUZ); pg = await cx.new_page(); c = await cx.new_cdp_session(pg); await c.send('Network.enable'); await c.send('Network.setCacheDisabled', {'cacheDisabled': False}); B = [0, 0]
    c.on('Network.loadingFinished', lambda e: (B.__setitem__(0, B[0] + e['encodedDataLength']), B.__setitem__(1, B[1] + 1)))
    if tel: await c.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 150, 'downloadThroughput': 1.6e6 / 8, 'uploadThroughput': 7.5e5 / 8}); await c.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    pg.set_default_timeout(120000); await pg.goto(baza + sah + '?lang=ru', wait_until='commit'); t0 = await pg.evaluate('performance.timeOrigin'); await pg.wait_for_function(S[sah], polling=20); tay = await pg.evaluate('performance.now()'); await pg.wait_for_load_state('load'); await pg.wait_for_timeout(1200 if not tel else 2500)
    p = await pg.evaluate("()=>{const n=performance.getEntriesByType('navigation')[0];return{...__P,dcl:n.domContentLoadedEventEnd,load:n.loadEventEnd}}"); k = None
    if sah in SAHNA and await pg.locator(SAHNA[sah]).count():
        await pg.evaluate("q=>document.querySelector(q).scrollIntoView({block:'center'})", SAHNA[sah]); await pg.wait_for_timeout(900); T = sorted(await pg.evaluate(KADR)); k = {'n': len(T), 'mediana': round(st.median(T), 1), 'p95': round(T[int(len(T) * .95)], 1)}
    r = dict(tayyor=round(tay), fcp=round(p['fcp']), lcp=round(p['lcp']), dcl=round(p['dcl']), load=round(p['load']), tbt=round(p['tbt']), cls=round(p['cls'], 3), kb=round(B[0] / 1024), sorov=B[1], kadr=k); await cx.close(); return r
def band():
    """Windows: protsessorning (bo'sh, jami) vaqti; o'lchov paytidagi umumiy yuklamani yozib qo'yish uchun"""
    if os.name != 'nt': return None
    import ctypes; a, b, c = (ctypes.c_ulonglong() for _ in range(3)); ctypes.windll.kernel32.GetSystemTimes(ctypes.byref(a), ctypes.byref(b), ctypes.byref(c)); return a.value, b.value + c.value
async def asosiy():
    R = []; t0 = time.time(); b0 = band(); SAH = [s for s in S if not ARG[1] or s in ARG[1].split(',')]
    async with async_playwright() as p:
        br = await p.chromium.launch(channel='chromium', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']); ver = br.version
        for tel in [x for x in (False, True) if not ARG[0] or x == (ARG[0] == 'telefon')]:
            for sah in SAH:
                for nav in range(N + 1):  # birinchi yurish qizdirish, hisobga olinmaydi
                    for nus, baza in ((('asl', A), ('yangi', Y)) if nav % 2 else (('yangi', Y), ('asl', A))):
                        r = await bir(br, baza, sah, tel)
                        if nav: R.append(dict(nusxa=nus, sahifa=sah, rejim='telefon emulyatsiyasi' if tel else 'stol', **r))
                M = lambda nus, k: st.median(x[k] for x in R if x['nusxa'] == nus and x['sahifa'] == sah and x['rejim'].startswith('tel' if tel else 'stol'))
                print('telefon' if tel else 'stol', sah, 'tayyor', M('asl', 'tayyor'), '→', M('yangi', 'tayyor'), 'load', M('asl', 'load'), '→', M('yangi', 'load'), 'KB', M('asl', 'kb'), '→', M('yangi', 'kb'), round(time.time() - t0), 's', flush=True)
        await br.close()
    b1 = band(); yuk = round(100 * (1 - (b1[0] - b0[0]) / (b1[1] - b0[1]))) if b0 else None; print('protsessor yuklamasi', yuk, '%')
    json.dump({'brauzer': 'Chromium ' + ver, 'takror': N, 'yuklama': yuk, 'R': R}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
async def oqim():
    R = []; SAH = [s for s in S if not ARG[1] or s in ARG[1].split(',')]
    async with async_playwright() as p:
        br = await p.chromium.launch(channel='chromium', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'])
        for sah in SAH:
            for til in ('uz', 'ru', 'en'):
                for nav in range(N + 1):
                    for nus, baza in ((('asl', A), ('yangi', Y)) if nav % 2 else (('yangi', Y), ('asl', A))):
                        cx = await br.new_context(viewport={'width': 1366, 'height': 768}, service_workers='block'); pg = await cx.new_page(); c = await cx.new_cdp_session(pg); await c.send('Performance.enable', {'timeDomain': 'threadTicks'}); pg.set_default_timeout(60000)
                        await pg.goto(baza + sah + '?lang=' + til); await pg.wait_for_function(S[sah], polling=50); await pg.wait_for_timeout(700); m = {x['name']: x['value'] for x in (await c.send('Performance.getMetrics'))['metrics']}
                        if nav: R.append(dict(nusxa=nus, sahifa=sah, til=til, **{k: round(m[k + 'Duration'] * 1000, 1) for k in ('Task', 'Script', 'Layout', 'RecalcStyle')}))
                        await cx.close()
                M = lambda nus, k: st.median(x[k] for x in R if x['nusxa'] == nus and x['sahifa'] == sah and x['til'] == til); print(sah, til, 'jami', M('asl', 'Task'), '→', M('yangi', 'Task'), 'skript', M('asl', 'Script'), '→', M('yangi', 'Script'), 'joylash', round(M('asl', 'Layout') + M('asl', 'RecalcStyle')), '→', round(M('yangi', 'Layout') + M('yangi', 'RecalcStyle')), flush=True)
        ver = br.version; await br.close()
    json.dump({'brauzer': 'Chromium ' + ver, 'takror': N, 'R': R}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
asyncio.run(oqim() if ARG[0] == 'oqim' else asosiy())
