# -*- coding: utf-8 -*-
"""Mundarija: til almashgandan keyin ham joriy bo'lim belgilanadimi va havolalar ishlaydimi.
   python mundarija.py <bo'lak i/n> <parallel> [sahifa.]   (F8_BAZA, F8_CHIQISH)"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, sys, os, glob, json, re, time
from playwright.async_api import async_playwright
B = BAZA; R = ILDIZ; CH = NATIJA; i, n = map(int, sys.argv[1].split('/')); P = int(sys.argv[2]); F = [a.rstrip('.') for a in sys.argv[3:]]
SAH = [os.path.basename(f)[:-5] for f in sorted(glob.glob(R + '/*.html')) if 'class="toc"' in open(f, encoding='utf-8').read()]; SAH = [s for s in SAH if not F or s in F][i::n]; Q = []
JOY = "()=>{const A=[...document.querySelectorAll('.toc a.on')];return [A.length,A[0]?A[0].getAttribute('href'):'',A[0]?A[0].textContent.trim():'']}"
async def bitta(b, s):
    c = await b.new_context(viewport={'width': 1366, 'height': 768}, reduced_motion='reduce'); await c.route(re.compile(r'\.(mp3|webp|jpg|png)'), lambda r: r.abort()); p = await c.new_page(); X = []
    try:
        await p.goto(f'{B}{s}.html?lang=uz', wait_until='domcontentloaded'); await p.wait_for_function("()=>document.documentElement.classList.contains('f8-ready')", timeout=30000); await p.wait_for_timeout(250)
        H = await p.evaluate("()=>[...document.querySelectorAll('.toc a')].filter(a=>!a.closest('[hidden]')).map(a=>a.getAttribute('href')).filter(h=>document.getElementById(h.slice(1)))"); tillar = ['uz'] + [l for l in ('ru', 'en') if await p.locator(f'.lang-switch button[data-lang={l}]').count()]; eski = None
        for l in tillar:
            if l != 'uz': await p.evaluate("l=>document.querySelector(`.lang-switch button[data-lang=${l}]`).click()", l); await p.wait_for_timeout(250); j = await p.evaluate(JOY); ok = j[0] == 1 and (j[1] == eski or s == 'glossariy'); Q.append({'id': f'MUND-{s}-{l}-saqlandi', 'sahifa': s + '.html', 'til': l, 'qadam': 'Til almashtirilgach belgilangan bo‘lim', 'kutilgan': eski, 'olingan': str(j), 'holat': 'PASS' if ok else 'FAIL'})
            for h in (H[len(H) // 2], H[1 if len(H) > 1 else 0]):
                await p.evaluate("h=>document.getElementById(h.slice(1)).scrollIntoView({block:'start',behavior:'instant'})", h); await p.wait_for_timeout(260); j = await p.evaluate(JOY); k = H.index(h); ok = j[0] == 1 and j[1] in H[max(0, k - 1):k + 2]; eski = j[1]
                Q.append({'id': f'MUND-{s}-{l}-{h[1:]}', 'sahifa': s + '.html', 'til': l, 'qadam': f'{h} bo‘limiga o‘tilganda mundarija belgisi', 'kutilgan': h, 'olingan': str(j), 'holat': 'PASS' if ok else 'FAIL'})
    except Exception as e: Q.append({'id': f'MUND-{s}-xato', 'sahifa': s + '.html', 'til': '', 'qadam': 'sinov', 'kutilgan': '', 'olingan': str(e)[:200], 'holat': 'BLOCKED'})
    await c.close()
async def main():
    t = time.time(); K = asyncio.Queue(); [K.put_nowait(s) for s in SAH]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-3d-apis'])
        async def ish():
            while not K.empty(): await bitta(b, K.get_nowait())
        await asyncio.gather(*[ish() for _ in range(P)]); await b.close()
    os.makedirs(CH, exist_ok=True); json.dump(Q, open(f'{CH}/mundarija-{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); S = {h: sum(x['holat'] == h for x in Q) for h in ('PASS', 'FAIL', 'BLOCKED')}; print('mundarija', len(SAH), 'sahifa', S, round(time.time() - t, 1), 's'); [print('  ', x['holat'], x['id'], x['kutilgan'], x['olingan'][:160]) for x in Q if x['holat'] != 'PASS'][:30]
asyncio.run(main())
