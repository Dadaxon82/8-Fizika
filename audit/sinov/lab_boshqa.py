# -*- coding: utf-8 -*-
"""Qolgan 8 mustaqil laboratoriya (4.5, 4.6, 4.8, 4.10, 4.13, 5.4, 5.8, 6.5): namoyish, chegaraviy qiymatlar mustaqil formula bilan, jihoz, jadval, saqlash, CSV, WebGL'siz ish."""
import sys
from yadro import *
FZ = {  # mustaqil yozilgan formulalar (sayt kodidan olinmagan): kattalik -> hisob
 '4-5': ('kuchlanish', lambda p: {'U': 1.5 * (p['n'] - 2 * min(p['t'], p['n']))}), '4-6': ('tok', lambda p: {'q': p['I'] * p['t']}), '4-8': ('reostat', lambda p: {'I': 12 / (40 * p['x'] / 100 + 10), 'U': 120 / (40 * p['x'] / 100 + 10)} if not p['mode'] else {}),
 '4-10': ('om', lambda p: {'I': p['U'] / p['R']}), '5-4': ('om', lambda p: {'I': p['U'] / p['R']}), '4-13': ('parallel', lambda p: {'I1': p['U'] / p['R1'], 'I2': p['K'] * p['U'] / p['R2'], 'I': p['U'] / p['R1'] + p['K'] * p['U'] / p['R2']}), '5-8': ('elektrolit', lambda p: {}), '6-5': ('rele', lambda p: {})}
async def lab(s, n, rejim, til='uz'):
    B = f'lab-{n}.html'; cx = await s.kontekst(accept_downloads=True); pg = await s.sahifa(cx, f'{B}?lang={til}'); await pg.evaluate("document.querySelector('.v3').scrollIntoView()"); await pg.wait_for_selector('.v3-on'); S = lambda ad, *a: s.yoz(f'LAB-{n}-{til}-{ad}-{rejim}', B, til, *a, rejim='mustaqil laboratoriya: ' + rejim); f = FZ[n][1]
    c = []; y0 = await pg.evaluate("document.querySelector('[data-bosqich=\"2\"]').disabled")
    for _ in range(14):
        c.append(await pg.inner_text('.tushun-cap')); await pg.click('[data-tq=next]')
        if await pg.evaluate("!document.querySelector('.mustaqil').hidden"): break
    S('namoyish', 'Tushuntirish oxirigacha ko‘riladi', 'mustaqil bosqich avval yopiq, oxirida ochiladi, izohlar har xil', f'yopiq {y0}; {len(c)} qadam, {len(set(c))} xil', y0 and len(set(c)) == len(c) >= 6)
    Z = await pg.evaluate("""()=>{const V=document.querySelector('.v3')._v,C=V.sc.ctl,o=[],k=Object.keys(C),q=x=>x.opts?x.opts.map((_,i)=>i):[x.min,+(x.min+Math.round((x.max-x.min)/2/x.st)*x.st).toFixed(4),x.max];const y=(i,p)=>{if(i===k.length){V.set({...p});const t=V.sc.truth(V.p);o.push([{...V.p},t]);return}for(const v of q(C[k[i]]))y(i+1,{...p,[k[i]]:v})};y(0,{});return o}""")
    X = [(p, k, t.get(k), e) for p, t in Z for k, e in f(p).items() if t.get(k) is None or abs(t[k] - e) > 1e-6 + 1e-6 * abs(e)]; nf = sum(len(f(p)) for p, _ in Z); yom = [p for p, t in Z if any(v is None or (isinstance(v, float) and v != v) for v in t.values())]
    S('fizika', f'Hamma boshqaruvning eng kichik, o‘rta, eng katta qiymatlari ({len(Z)} holat)', 'mustaqil formula bilan bir xil, NaN/cheksiz yo‘q' if nf else 'NaN/cheksiz yo‘q (empirik model, formula bilan solishtirilmaydi)', X[:2] or yom[:2] or f'{nf} qiymat mos', not X and not yom)
    J = await pg.evaluate("()=>JSON.parse(document.querySelector('.labdata').textContent).equip.map(e=>!!e[1])"); await pg.evaluate("j=>document.querySelectorAll('.equip input').forEach((e,i)=>e.checked=j[i])", J); await pg.click('[data-equip]'); e = await pg.evaluate("()=>[document.querySelector('.eqfb').className,document.querySelector('.eqfb').innerText.slice(0,60)]")
    n4 = await pg.locator('table.lt tbody tr').count(); L = []; D = await pg.evaluate("()=>JSON.parse(document.querySelector('.labdata').textContent).cols")
    for i in range(n4):
        tr = pg.locator('table.lt tbody tr').nth(i); p0 = await pg.evaluate("()=>JSON.stringify(document.querySelector('.v3')._v.p)"); await tr.locator('[data-set]').click()
        try: await pg.wait_for_function("p=>JSON.stringify(document.querySelector('.v3')._v.p)!==p", arg=p0, timeout=1500)  # yuklama paytida ham yangi qiymat o'qilsin
        except Exception: pass
        await pg.wait_for_timeout(40); d = await pg.evaluate("()=>{const V=document.querySelector('.v3')._v;return{p:{...V.p},t:V.sc.truth(V.p)}}"); q = dict(d['p']); m = f(d['p']); O = []
        for c in D:
            if c[3] == 'read': q[c[0]] = m.get(c[0], d['t'][c[0]])
        for c in D:
            if c[3] == 'calc': q[c[0]] = eval(c[4], {}, q) if q.get('U', 1) is not None else 0
            if c[3] != 'set': dp = max(0, 2 - len(str(int(abs(q[c[0]]))))+1) if c[3] == 'calc' else next(k for k in range(6) if .5 * 10 ** -k <= c[4] * 1.01); q[c[0]] = round(q[c[0]], dp); O.append(q[c[0]]); await tr.locator(f'td[data-k="{c[0]}"] input').fill(f'{q[c[0]]}'.replace('.', ','))
        await tr.locator('[data-row]').click(); L.append((O, await pg.evaluate("i=>[...document.querySelectorAll('table.lt tbody tr')[i].querySelectorAll('td[data-k]')].map(e=>e.className)", i)))
    S('jadval', f'{n4} qator «O‘rnatish» bilan o‘rnatilib, o‘qilgan va hisoblangan qiymatlar yoziladi', 'hamma katak to‘g‘ri deb qabul qilinadi', L, all(x == 'ok' for _, z in L for x in z))
    tr = pg.locator('table.lt tbody tr').nth(0); inp = tr.locator('td[data-k] input').first; W = []
    for v in ('', 'abc', '99999'): await inp.fill(v); await tr.locator('[data-row]').click(); W.append(await pg.evaluate("()=>(document.querySelector('table.lt tbody tr .why')||{}).textContent"))
    S('xato', 'Bo‘sh, harf, noto‘g‘ri son', 'har birida sabab yoziladi', W, all(W)); await inp.fill(f'{L[0][0][0]}'.replace('.', ',')); await tr.locator('[data-row]').click()
    await pg.fill('.lxul', 'Sinov xulosasi: o‘lchangan sonlarga tayanadi.'); await pg.click('[data-labsave]'); m = await pg.inner_text('.lsave'); S('saqlash', '«Natijani saqlash»', '8/8 ball, tasdiq xabari', [e, m[:90]], '8/8' in m.replace(' ', '') and 'ok' in e[0])
    async with pg.expect_download() as dl: await pg.click('[data-csv]')
    t = open(await (await dl.value).path(), encoding='utf-8-sig').read(); S('csv', '«CSV yuklab olish»', 'qatorlar to‘liq', f'{len(t.splitlines())} qator', len(t.splitlines()) >= n4 + 2 and '\ufffd' not in t); await pg.click('[data-again]'); a = await pg.evaluate("()=>[...document.querySelectorAll('table.lt input')].every(e=>!e.value)"); S('qayta', '«Yana sinayman»', 'jadval bo‘shaydi', a, a); ic = await pg.evaluate("document.querySelectorAll('main [data-lang],main .lang-switch').length"); S('ichki-til', 'Ichki til tanlagichlari', '0 ta', ic, ic == 0)
    ms = await pg.evaluate('[...F8I.missing]'); S('tarjima', 'Butun ish davomida so‘ralgan hamma satr', 'tarjimasi bor', ms[:4] or 'hammasi bor', til == 'uz' or not ms)
    if rejim != 'WebGLsiz': S('konsol', 'konsol', 'xato yo‘q', pg.xato[:2], not pg.xato)
    await cx.close()
gl = 'webglsiz' in sys.argv; s = Sinov('lab-boshqa-' + ('webglsiz' if gl else 'oddiy'), 4, ['--disable-3d-apis'] if gl else [])
F = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]; ILD = ILDIZ
for n in FZ:
    if F and n not in F: continue
    for t in (('uz', 'ru', 'en') if os.path.exists(f'{ILD}/js/til/lab-{n}.js') else ('uz',)): s.qosh(lab, n, 'WebGLsiz' if gl else 'oddiy', t)
s.yur()
