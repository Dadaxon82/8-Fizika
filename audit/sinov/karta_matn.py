# -*- coding: utf-8 -*-
"""Mashq va masala kartalaridagi 3D sahna: har karta ochiladi, hamma qadami ko'rsatiladi, tajribasi bo'lsa yarmi va oxirigacha olib boriladi. Sahna, chizma va grafikka yozilgan matn (fillText) tanlangan tildami.
   python karta_matn.py <til> <parallel> <i/n> [mashq-5-7 ...]   (F8_BAZA, F8_ILDIZ, F8_CHIQISH; F8_GL=swiftshader bo'lsa dasturiy chizish)"""
import asyncio, collections, glob, json, os, re, sys, time
from playwright.async_api import async_playwright
SAV = sys.argv[:]; sys.argv = [sys.argv[0], sys.argv[1], '1', '0/1', 'yo‘q-sahifa']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kanvas_matn.py'), encoding='utf-8').read().split('async def main()')[0])  # til mezoni (yomon) va fillText tutqichi bitta joyda
sys.argv = SAV; til = sys.argv[1]; P = int(sys.argv[2]); i, n = map(int, sys.argv[3].split('/')); F = sys.argv[4:]
S = sorted((os.path.basename(f)[:-5] for f in glob.glob(R + '/ma*-*-*.html') if re.match(r'(mashq|masala)-\d', os.path.basename(f))), key=lambda x: (tuple(map(int, x.split('-')[1:])), x)); S = [s for s in S if not F or s in F][i::n]
KAR = r"""async id=>{const fr=k=>new Promise(r=>{const g=()=>--k<0?r():requestAnimationFrame(g);g()}),T=window.__KT;T.clear();const M=window.__ms;if(!M.ochiq||M.ochiq.id!==id)M.och(id,false);const E=document.querySelector('.ms-item.och .ms-3d');if(!E)return['sahna ochilmadi'];E.scrollIntoView({block:'center',behavior:'instant'});const K=M.K;if(!K||!K.h)return['sahna ochilmadi'];for(let j=0;j<60&&!K.korin;j++)await fr(1);if(!K.korin)return['sahna ochilmadi'];await fr(2);
 const v=M.tp.M.find(x=>x.id===id),q=v.gap.length+1;for(let k=0;k<q;k++){K.h.q=k;K.h.a=1;await fr(2)}
 if(v.tj){const s=M.S()[id];for(const u of [0,.5,1]){s.tj=v.tj.max*u;await fr(3)}}if(v.sahna==='tajriba'){const s=M.S()[id];for(const u of [0,300,1200]){s.tj=u;await fr(3)}}
 document.querySelector('.ms-item.och .ms-qor')&&(document.querySelector('.ms-item.och .ms-qor').open=true);await fr(1);return[...T]}"""
async def main():
    t0 = time.time(); K = asyncio.Queue(); [K.put_nowait(s) for s in S]; Q = []; C = collections.defaultdict(set); son = 0
    async with async_playwright() as p:
        g = os.environ.get('F8_GL'); b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] if g else ['--use-angle=d3d11'])
        async def ish():
            nonlocal son
            while not K.empty():
                s = K.get_nowait(); c = await b.new_context(viewport={'width': 1100, 'height': 700}, reduced_motion='reduce'); await c.add_init_script(INIT); await c.route(re.compile(r'\.(mp3|webp|jpg|png)'), lambda r: r.abort()); pg = await c.new_page(); xato = []; pg.on('pageerror', lambda e: xato.append(str(e)[:120]))
                try:
                    await pg.goto(f'{B}{s}.html?lang={til}', wait_until='load'); await pg.wait_for_function("()=>!!window.__ms&&document.documentElement.classList.contains('f8-ready')", timeout=30000); ID = await pg.evaluate('()=>__ms.tp.M.map(x=>x.id)'); X = []; N = 0; bosh = []
                    for d in ID:
                        T = await asyncio.wait_for(pg.evaluate(KAR, d), 40); N += len(T)
                        if not T or T == ['sahna ochilmadi']: bosh.append(d)
                        for m in T:
                            if (y := yomon(m)): X.append((d, y, m)); C[m].add(s + ':' + d)
                    son += N; Q.append({'id': f'KARTA-{s}-{til}', 'sahifa': s + '.html', 'til': til, 'qadam': f'{len(ID)} karta, hamma qadam va tajriba; {N} yozuv o‘qiladi', 'kutilgan': 'hammasi tanlangan tilda, istisno yo‘q', 'olingan': str((X[:6], 'sahnasiz', bosh, xato[:2])) if X or xato or 'sahna' in str(bosh) else f'toza; yozuvsiz sahna {bosh}', 'holat': 'FAIL' if X or xato else 'PASS'})
                except Exception as e: Q.append({'id': f'KARTA-{s}-{til}', 'sahifa': s + '.html', 'til': til, 'qadam': 'kartalar ochiladi', 'kutilgan': '', 'olingan': str(e)[:200], 'holat': 'BLOCKED'})
                await c.close()
        await asyncio.gather(*[ish() for _ in range(P)]); await b.close()
    os.makedirs(CH, exist_ok=True); json.dump(Q, open(f'{CH}/karta-{til}-{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('karta', til, len(S), 'sahifa', {h: sum(x['holat'] == h for x in Q) for h in ('PASS', 'FAIL', 'BLOCKED')}, 'yozuv', son, round(time.time() - t0, 1), 's'); [print('  ', m, '⇐', sorted(v)[:3], len(v)) for m, v in sorted(C.items())][:0]; [print('  ', x['holat'], x['id'], x['olingan'][:300]) for x in Q if x['holat'] != 'PASS']
asyncio.run(main())
