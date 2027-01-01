# -*- coding: utf-8 -*-
"""3D sahnadagi yozuv taxtachalari (canvas tekstura) tanlangan tilda: sahifa o'zbekcha ochiladi, til yuqoridagi tugma bilan RU -> EN -> UZ almashtiriladi, har taxtachada oxirgi chizilgan matn o'qiladi.
   python taxtacha_til.py <i/n> [3-1 ...]"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, sys, os, json, re, time
from playwright.async_api import async_playwright
B = BAZA; CH = NATIJA; i, n = map(int, sys.argv[1].split('/'))
S = (sys.argv[2:] or [f'{b}-{m}' for b, k in ((3, 4), (4, 14), (5, 8), (6, 10)) for m in range(1, k + 1)])[i::n]
INIT = "(()=>{const K=window.__KT=new Set(),f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...a){if(this.canvas.width===512&&!this.canvas.isConnected){this.canvas.__t=String(t);K.add(this.canvas)}return f.call(this,t,...a)}})()"
OL = "()=>[...__KT].map(c=>c.__t)"
SO = lambda s: re.search(r'[A-Za-zʻ‘’]{3,}', s)
async def main():
    t0 = time.time(); Q = []; L = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'])
        for k in S:
            c = await b.new_context(viewport={'width': 900, 'height': 600}); await c.add_init_script(INIT); g = await c.new_page(); h = 'BLOCKED'; X = []; R = {}
            try:
                await g.goto(f'{B}mavzu-{k}.html?lang=uz', wait_until='domcontentloaded'); await g.wait_for_function('()=>window.F8I&&(window.__lab||window.__namuna)'); await g.evaluate('()=>F8I.ready'); await g.evaluate("()=>document.querySelector('.nl').scrollIntoView()"); await g.wait_for_timeout(1200)
                for til in ('uz', 'ru', 'en', 'uz2'):
                    if til != 'uz': await g.evaluate("t=>document.querySelector(`.lang [data-l=\"${t}\"],[data-lang=\"${t}\"],[data-til=\"${t}\"]`).click()", til[:2]); await g.wait_for_timeout(350)
                    R[til] = await g.evaluate(OL)
                for a, r, e, z in zip(R['uz'], R['ru'], R['en'], R['uz2']):
                    if a != z: X.append(('uz qaytmadi', a, z))
                    if SO(a) and (r == a or not re.search('[А-Яа-яЁё]', r)): X.append(('ru', a, r))
                    if SO(a) and (e == a or re.search('[А-Яа-яЁё]|[OoGg][‘’\']', e)): X.append(('en', a, e))
                    if re.search(r'\d [VWAΩ]|\dΩ|kΩ', r): X.append(('ru birlik', a, r))
                    if re.search(r'\d,\d(?!\d\d)', e): X.append(('en vergul', a, e))
                h = 'FAIL' if X else 'PASS' if R['uz'] else 'N/A'
            except Exception as x: X = [str(x)[:200]]
            L[k] = R; Q.append({'id': f'TAXT-{k}', 'sahifa': f'mavzu-{k}.html', 'til': 'uz>ru>en>uz', 'qadam': f'3D sahnadagi {len(R.get("uz", []))} yozuv taxtachasi uch tilda o‘qiladi', 'kutilgan': 'tanlangan tilda qayta chiziladi', 'olingan': str(X[:6]) if X else 'toza', 'holat': h}); await c.close()
        await b.close()
    os.makedirs(CH, exist_ok=True); json.dump(Q, open(f'{CH}/taxtacha-{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); json.dump(L, open(f'{CH}/taxtacha-matn-{i}.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('taxtacha', {h: sum(x['holat'] == h for x in Q) for h in ('PASS', 'FAIL', 'BLOCKED', 'N/A')}, round(time.time() - t0, 1), 's'); [print('  ', x['id'], x['holat'], x['olingan'][:400]) for x in Q if x['holat'] in ('FAIL', 'BLOCKED')]
asyncio.run(main())
