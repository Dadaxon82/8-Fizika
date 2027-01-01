# -*- coding: utf-8 -*-
"""136 parametrli havola (56 noyob manzil): brauzerda haqiqatan kerakli sahna/filtr ochiladimi? Oddiy va ?lang=ru bilan.
Ishlatish: python -X utf8 marshrut.py statik.json natija.json http://127.0.0.1:8460/8-Fizika/ [port2 port3]"""
import os, asyncio, json, sys, collections, time
from playwright.async_api import async_playwright
S = json.load(open(sys.argv[1], encoding='utf-8')); OUT = sys.argv[2]; BASES = sys.argv[3:]
U = collections.Counter((t, fr) for p, tag, v, t, fr, ok in S['frag'] if not ok)
ARGS = ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']
JS = r'''async () => {
  const P = new URLSearchParams(location.hash.slice(1)), f = location.pathname.split('/').pop(), W = ms => new Promise(r => setTimeout(r, ms));
  if (f === 'model.html') { for (let i = 0; i < 60 && !document.querySelector('.v3 canvas'); i++) await W(100); const v = document.querySelector('.v3'); return { sahna: v && v.dataset.scene, h1: (document.querySelector('.mtitle') || {}).textContent, back: document.querySelector('[data-back]').getAttribute('href'), canvas: !!document.querySelector('.v3 canvas') }; }
  if (f === 'model-zichlik.html') { for (let i = 0; i < 60 && !document.querySelector('#scenes .btn.on'); i++) await W(100); await W(300); const b = document.querySelector('#scenes .btn.on'); return { sahna: b && b.dataset.s, h1: b && b.textContent, canvas: !!document.querySelector('canvas') }; }
  const c = [...document.querySelectorAll('.mlist .mcard')], vis = c.filter(x => !x.hidden); const s = document.querySelector('form [name=mavzu]'); return { sahna: s && s.value, korinadi: vis.length, mavzular: [...new Set(vis.map(x => x.dataset.topic))], cnt: document.querySelector('.mcount').textContent, hash: location.hash };
}'''
async def main():
    R = []; t0 = time.time()
    async with async_playwright() as p:
        br = await p.chromium.launch(channel='chromium', headless=True, args=ARGS)
        J = [(t, fr, q) for (t, fr) in U for q in ('', '?lang=ru')]; Q = asyncio.Queue(); [Q.put_nowait(x) for x in J]
        async def w(k):
            cx = await br.new_context(viewport={'width': 1366, 'height': 768}); base = BASES[k % len(BASES)]
            while not Q.empty():
                t, fr, q = Q.get_nowait(); pg = await cx.new_page(); er = []; pg.on('pageerror', lambda e: er.append(str(e)[:160])); pg.on('console', lambda m: er.append(m.text[:160]) if m.type == 'error' else None)
                try:
                    await pg.goto(base + t + q + '#' + fr, wait_until='load'); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready") || !!document.querySelector("#scenes .btn")', timeout=15000); await pg.wait_for_timeout(300); d = await pg.evaluate(JS)
                except Exception as e: d = {'xato': str(e)[:200]}
                kut = dict(x.split('=', 1) for x in fr.split('&')); w1 = kut.get('sahna') or kut.get('mavzu') or {'hajm': '0'}.get(kut.get('scene'), '0'); ok = d.get('sahna') == w1 and (t != 'masalalar.html' or (d['korinadi'] > 0 and d['mavzular'] == [w1])) and d.get('canvas', True) and not er
                R.append({'sahifa': t, 'hash': fr, 'qidiruv': q, 'havolalar': U[(t, fr)], 'kutilgan': w1, 'natija': d, 'ok': ok, 'xato': er}); await pg.close()
            await cx.close()
        await asyncio.gather(*[w(i) for i in range(int(os.environ.get('F8_ISH') or 9))]); await br.close()
    json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
    for q in ('', '?lang=ru'):
        x = [r for r in R if r['qidiruv'] == q]; print(q or 'oddiy', 'PASS', sum(r['ok'] for r in x), 'FAIL', sum(not r['ok'] for r in x)); [print('  ', r['sahifa'], r['hash'], '->', json.dumps(r['natija'], ensure_ascii=False)[:230], r['xato'][:2]) for r in x if not r['ok']][:0]
        for r in [r for r in x if not r['ok']][:6]: print('  ', r['sahifa'], r['hash'], '->', json.dumps(r['natija'], ensure_ascii=False)[:230], r['xato'][:2])
    print(round(time.time() - t0, 1), 's')
asyncio.run(main())
