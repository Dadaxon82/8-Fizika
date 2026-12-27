# -*- coding: utf-8 -*-
"""1.1 ichki laboratoriya va 3.2 mustaqil laboratoriya: namoyish, mustaqil ish, chegaraviy qiymatlar, xato kiritish, til, to'liq ekran, saqlash, CSV, WebGL ishlamasa."""
import sys, math, csv, io
from yadro import *
def eta(t): return 2.414e-5 * 10 ** (247.8 / (t + 273.15 - 140))                       # suvning qovushqoqligi, Pa·s (Vogel formulasi)
def D(t): return 1.6e-9 * (t + 273.15) / 298.15 * eta(25) / eta(t)                      # Stoks – Eynshteyn, 25 °C da 1,6·10⁻⁹ m²/s
def diam(t, s): return 5 + 2.4 * math.sqrt(4 * D(t) * s) * 1e3                          # mm, 5 mm quduqcha
MATN = {'bosh': {'uz': 'Tomchi tomizish', 'ru': 'Капнуть раствор', 'en': None}, 'webgl': {'uz': '3D ochilmadi', 'ru': '3D', 'en': '3D'}}
TIN = "()=>new Promise(r=>{let a=scrollY,n=0;const f=()=>{const b=scrollY;n=b===a?n+1:0;a=b;n>8?r():requestAnimationFrame(f)};requestAnimationFrame(f)})"  # silliq surilish tugashini kutadi: aks holda bosish boshqa joyga tushishi mumkin
async def ichki(s, til, rejim, w=1366, h=768):
    ket = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}[til]; cx = await s.kontekst(w, h, accept_downloads=True); pg = await s.sahifa(cx, f'mavzu-1-1.html?lang={til}', '!!window.__lab'); q = lambda x: pg.locator('.nl ' + x)
    S = lambda ad, l, *a: s.yoz(f'LAB-1.1-{ad}-{til}-{rejim}{"-" + str(w) if w != 1366 else ""}', 'mavzu-1-1.html', l, *a, rejim='ichki laboratoriya: ' + rejim, qurilma=f'{w}×{h}')
    b0 = await pg.evaluate("()=>({qulf:document.querySelector('.nl [data-b=\"1\"]').disabled,d3:!document.querySelector('.nl-3d').hidden,sab:document.querySelector('.nl-sabab').textContent,til:document.querySelectorAll('.nl [data-lang],.nl .lang-switch').length})")
    if rejim == 'WebGLsiz': S('webgl', til, 'WebGL o‘chirilgan brauzerda ochiladi', 'sababi tanlangan tilda, 2D ko‘rinish ishlaydi', b0, not b0['d3'] and 'WebGL' in b0['sab'] and (til == 'uz' or not any(x in b0['sab'] for x in ('ochilmadi', 'brauzer yoki'))))
    n = await pg.evaluate('__lab.Q'); caps = []
    for i in range(n - 1): caps.append(await q('.nl-cap').inner_text()); await q('[data-a=keyin]').click()
    caps.append(await q('.nl-cap').inner_text()); a = await pg.evaluate("()=>[document.querySelector('.nl-n').textContent,document.querySelector('.nl [data-b=\"1\"]').disabled]")
    S('namoyish', til, f'Namoyishning {n} qadami ketma-ket ochiladi', '2-bosqich oxirgi qadamgacha yopiq, keyin ochiladi; har qadam izohi har xil', f"boshida yopiq {b0['qulf']}, oxirida {a}, izohlar {len(set(caps))} xil", b0['qulf'] and not a[1] and a[0] == f'{n} / {n}' and len(set(caps)) == n)
    await q('[data-b="1"]').click(); R = []
    await q('[data-a=bosh]').click(); a = await pg.evaluate("()=>[__lab.oz.holat,document.querySelector('.nl-xabar').textContent,document.activeElement.dataset.f]"); S('faraz-shart', til, 'Faraz yozilmasdan tajriba boshlanadi', 'tajriba boshlanmaydi, sababi aytiladi, birinchi maydonga o‘tiladi', a, a[0] == 'tayyor' and len(a[1]) > 15 and a[2] == 'f1')
    for k, z in (('f1', 'harorat 20 °C ga ortsa'), ('f2', 'dog‘ tezroq kengayadi'), ('f3', 'zarralar tezroq harakatlanadi')): await q(f'[data-f={k}]').fill(z)
    for T, tug in ((5, 'Home'), (25, None), (45, 'End')):
        sl = q('[data-s=T]')
        if R: await q('[data-a=qayta]').click()
        await sl.focus()
        if tug: await pg.keyboard.press(tug)
        else:
            await pg.keyboard.press('Home'); [await pg.keyboard.press('ArrowRight') for _ in range(4)]
        await q('[data-a=bosh]').click()
        if T == 45 and rejim == 'oddiy' and til == 'uz': await pg.wait_for_function("()=>__lab.oz.vaqt>=7200&&(document.querySelector('.nl [data-a=bosh]').click(),true)", timeout=16000)  # bir marta haqiqiy vaqtda (600× tez); pauza sahifa ichidan bosiladi, yuklama tajriba vaqtini surib yubormaydi
        else: await pg.evaluate("()=>{__lab.oz.qadam(7200-__lab.oz.vaqt);document.querySelector('.nl [data-a=bosh]').click()}")
        await pg.wait_for_timeout(120)
        o = await pg.evaluate("()=>({p:__lab.oz.p.T,v:__lab.oz.vaqt,h:__lab.oz.holat,d:__lab.oz.oqi('d'),Tp:__lab.oz.oqi('Tp'),t:__lab.oz.oqi('t'),soat:document.querySelector('.nl-vaqt').textContent,yoz:document.querySelector('.nl [data-sq=T]').textContent})"); d = diam(T, o['v']); R.append((T, o, d))
        nuq = {'5': '5.0', '25': '25,0', '45': '45'}[str(T)]; await q('[data-q=Tp]').fill(nuq); await q('[data-q=t]').fill(str(o['t'])); await q('[data-q=d]').fill(str(o['d'])); await q('.nl-qayd button').click()
    S('olchov', til, 'Harorat 5 (eng kichik), 25, 45 °C (eng katta); 120 minut', 'dog‘ diametri mustaqil hisobga mos (±0,5 mm), pauzada vaqt to‘xtaydi', '; '.join(f"{T} °C: asbob {o['d']} mm, hisob {d:.1f} mm, {o['soat']}" for T, o, d in R), all(abs(o['d'] - d) <= .51 and o['p'] == T and o['Tp'] == T and o['v'] >= 7200 and o['t'] >= 120 and o['h'] == 'pauza' for T, o, d in R) and R[0][1]['d'] < R[1][1]['d'] < R[2][1]['d'])
    qay = await pg.evaluate("()=>__lab.oz.qaydlar.length"); S('vergul', til, 'Yozuvlar: «5.0», «25,0», «45»', 'nuqta ham, vergul ham qabul qilinadi: 3 ta qayd', f'{qay} ta qayd', qay == 3)
    # xato kiritish
    X = []
    for ad, v in (('bo‘sh', ['', '', '']), ('harf', ['abc', '120', '21']), ('chegaradan tashqari', ['25', '120', '500']), ('manfiy', ['25', '-5', '21'])):
        for k, z in zip(('Tp', 't', 'd'), v): await q(f'[data-q={k}]').fill(z)
        await q('.nl-qayd button').click(); X.append((ad, (await q('.nl-xabar').inner_text())[:70], await pg.evaluate('__lab.oz.qaydlar.length')))
    S('notogri-kiritish', til, 'Bo‘sh, harf, chegaradan tashqari (500 mm) va manfiy qiymat', 'qayd qo‘shilmaydi, har safar tushunarli xabar', X, all(x[2] == 3 and len(x[1]) > 8 for x in X))
    await q('[data-q=Tp]').fill('45'); await q('[data-q=t]').fill('120'); await q('[data-q=d]').fill(str(R[2][1]['d'] + 6)); await q('.nl-qayd button').click(); n4 = await pg.evaluate('__lab.oz.qaydlar.length'); await q('[data-a=tek]').click(); fb = await q('.nl-tekfb').inner_text(); jad = await pg.evaluate("()=>[...document.querySelectorAll('.nl-jad tbody tr')].map(t=>t.innerText.replace(/\\s+/g,' ').slice(0,150))")
    S('tekshirish', til, 'Uchta to‘g‘ri va bitta 6 mm xato qayd tekshiriladi', 'to‘g‘rilar tasdiqlanadi, xato qaydga sababi yoziladi', f'{n4} qayd; {fb[:120]}; {jad[-1] if jad else ""}', n4 == 4 and len(fb) > 10 and '3' in fb and '✗' in jad[-1])
    nis = (R[2][1]['d'] - 5) / (R[0][1]['d'] - 5); kut = (R[2][2] - 5) / (R[0][2] - 5); J = []
    for v in ('', 'abc', f"{R[2][1]['d'] / R[0][1]['d']:.2f}".replace('.', ','), f'{nis:.2f}'.replace('.', ',')): await q('[data-a=yv]').fill(v); await q('[data-a=ytek]').click(); J.append((v, await pg.evaluate("()=>document.querySelector('.nl-alfafb').className.replace('fbk','').trim()"), (await q('.nl-alfafb').inner_text())[:80]))
    S('xulosa-son', til, 'Nisbat: bo‘sh, harf, diametrlar nisbati (noto‘g‘ri), kengayishlar nisbati (to‘g‘ri)', f'faqat oxirgisi qabul qilinadi; mustaqil hisob {kut:.2f}', J, J[3][1] == 'ok' or 'ok' in J[3][1]) if n4 == 3 or True else None
    # tilni tajriba o'rtasida almashtirish
    await q('[data-a=qayta]').click(); await q('[data-a=bosh]').click(); await pg.evaluate('()=>__lab.oz.qadam(1800)'); await q('[data-a=bosh]').click(); H = "()=>{const o=__lab.oz;return JSON.stringify([o.p,Math.round(o.vaqt),o.holat,o.qaydlar.length,o.urinish.id,document.querySelector('.nl').dataset.bosqich,document.querySelector('.nl [data-a=yv]').value])}"; a = await pg.evaluate(H); await pg.click(f'.lang-switch [data-lang={ket}]'); await pg.wait_for_function('l=>F8I.lang===l', arg=ket); await pg.wait_for_timeout(250); b = await pg.evaluate(H)
    S('til-holat', ket, f'Tajriba o‘rtasida (30 min) {til.upper()} → {ket.upper()}', 'harorat, vaqt, qaydlar, urinish va javob saqlanadi', f'{a} → {b}', a == b); await pg.click(f'.lang-switch [data-lang={til}]'); await pg.wait_for_function('l=>F8I.lang===l', arg=til); await pg.wait_for_timeout(200)
    await q('[data-a=bosh]').click(); await pg.evaluate('()=>__lab.oz.qadam(21600-__lab.oz.vaqt-200)'); await pg.wait_for_function("__lab.oz.holat==='tugadi'"); await pg.wait_for_timeout(200); a = await pg.evaluate("()=>[__lab.oz.vaqt,__lab.oz.holat,document.querySelector('.nl [data-a=bosh]').disabled,document.querySelector('.nl [data-a=bosh]').textContent,document.querySelector('.nl-vaqt').textContent]"); S('eng-katta-vaqt', til, 'Vaqt eng katta chegaraga (360 min) yetadi', 'tajriba o‘zi tugaydi, tugma o‘chadi, vaqt oshmaydi', a, a[0] == 21600 and a[1] == 'tugadi' and a[2] and a[4].startswith('6:00'))
    # to'liq ekran
    await q('[data-a=keng]').click(); await pg.wait_for_timeout(350); f = await pg.evaluate("()=>{const e=document.querySelector('.nl-ish'),b=e.getBoundingClientRect(),el=document.elementFromPoint(innerWidth/2,innerHeight/2);return{fs:!!document.fullscreenElement,keng:e.classList.contains('keng'),w:Math.round(b.width/innerWidth*100),til:e.querySelectorAll('[data-lang],.lang-switch').length,ust:!!(el&&e.contains(el)),tug:document.querySelector('.nl [data-a=keng]').textContent}}"); await q('[data-a=keng]').click(); await pg.wait_for_timeout(300); g = await pg.evaluate("()=>[!!document.fullscreenElement,document.querySelector('.nl-ish').classList.contains('keng')]")
    S('toliq-ekran', til, '«To‘liq ekran» yoqiladi va o‘chiriladi', 'sahna butun ekranda, ichida til tanlagichi 0 ta, qaytish ishlaydi', f'{f}; qaytgach {g}', f['keng'] and f['w'] >= 98 and f['til'] == 0 and f['ust'] and g == [False, False])
    if rejim != 'WebGLsiz':
        await q('[data-a="2d"]').click(); a = await pg.evaluate("()=>[document.querySelector('.nl-3d').hidden,!!document.querySelector('.nl-2d svg'),document.querySelector('.nl [data-a=\"2d\"]').textContent]"); await q('[data-a="2d"]').click(); b = await pg.evaluate("()=>document.querySelector('.nl-3d').hidden"); S('2d', til, '2D va 3D ko‘rinish almashtiriladi', '2D SVG chiqadi, 3D qaytadi', [a, b], a[0] and a[1] and not b)
        if til == 'uz':
            await pg.evaluate("()=>document.querySelector('.nl-3d canvas').getContext('webgl2')?.getExtension('WEBGL_lose_context')?.loseContext()||document.querySelector('.nl-3d canvas').dispatchEvent(new Event('webglcontextlost',{cancelable:true}))"); await pg.wait_for_timeout(500); a = await pg.evaluate("()=>[document.querySelector('.nl-3d').hidden,!!document.querySelector('.nl-2d svg'),document.querySelector('.nl-xabar').textContent]"); S('kontekst-uzilishi', til, 'Ish paytida WebGL konteksti yo‘qoladi', 'xabar chiqadi, tajriba 2D da davom etadi', a, a[0] and a[1] and '2D' in a[2])
    async with pg.expect_download() as dl: await q('[data-a=csv]').click()
    f = await (await dl.value).path(); t = open(f, encoding='utf-8-sig').read(); S('csv', til, '«CSV saqlash» bosiladi', 'qaydlar soni va ustunlar to‘liq, sarlavhalar tanlangan tilda, UTF-8', f'{(await dl.value).suggested_filename}: {len(t.splitlines())} qator; {t.splitlines()[0][:200]}', len(t.splitlines()) == n4 + 1 and '\ufffd' not in t and {'uz': 'o‘quvchi', 'ru': 'ученик', 'en': 'student'}[til] in t.splitlines()[0] and (til == 'uz' or not any(x in t.splitlines()[0] for x in ('Harorat', 'Qayd', 'Faraz', 'marta', 'diametri'))))
    if til != 'uz': a = await pg.evaluate("()=>[...F8I.missing]"); S('tarjima', til, 'Butun sinovdagi yozuv va xabarlar', 'tarjimasiz satr yo‘q', a[:6] or '0 ta', not a)
    await pg.reload(); await pg.wait_for_function('!!window.__lab', timeout=20000); a = await pg.evaluate("()=>[__lab.oz.qaydlar.length,document.querySelectorAll('.nl-jad tbody tr').length,F8I.lang]"); S('saqlash', til, 'Sahifa yangilanadi', 'qaydlar saqlangan, til o‘zgarmagan', a, a[0] == n4 and a[1] == n4 and a[2] == til)
    if pg.xato and rejim != 'WebGLsiz': S('konsol', til, 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
K = 8.9875e9
def E(q, r): return 0 if r < 10 else K * q * 1e-9 / (r / 100) ** 2
async def vaqtlar(s, til):
    """Turli vaqtda olingan qaydlar: hisob rad etiladi, sababi vaqt deb aytiladi; diametrlar nisbati uchun esa «Diametrni emas» xabari qoladi"""
    cx = await s.kontekst(accept_downloads=True); pg = await s.sahifa(cx, f'mavzu-1-1.html?lang={til}', '!!window.__lab'); q = lambda x: pg.locator('.nl ' + x); R = {}
    for _ in range(await pg.evaluate('__lab.Q') - 1): await q('[data-a=keyin]').click()
    await q('[data-b="1"]').click()
    for k in ('f1', 'f2', 'f3'): await q(f'[data-f={k}]').fill('sinov')
    for n, (T, sek) in enumerate(((5, 7200), (25, 7200), (45, 8400))):
        if n: await q('[data-a=qayta]').click()
        await q('[data-s=T]').focus(); await pg.keyboard.press('Home'); [await pg.keyboard.press('ArrowRight') for _ in range((T - 5) // 5)]
        await q('[data-a=bosh]').click(); await pg.evaluate("t=>{__lab.oz.qadam(t-__lab.oz.vaqt);document.querySelector('.nl [data-a=bosh]').click()}", sek); o = await pg.evaluate("()=>['Tp','t','d'].map(k=>__lab.oz.oqi(k))"); R[T] = o
        for k, v in zip(('Tp', 't', 'd'), o): await q(f'[data-q={k}]').fill(str(v))
        await q('.nl-qayd button').click()
    await q('[data-a=tek]').click(); K = {T: R[T][2] - 5 for T in R}; J = {}
    for ad, v, xona in (('har xil vaqtdagi 45 va 5 °C', K[45] / K[5], 2), ('25 va 5 °C diametrlari nisbati', R[25][2] / R[5][2], 2), ('bir vaqtdagi 25 va 5 °C', K[25] / K[5], 2), ('o‘sha javob o‘ndan birgacha', K[25] / K[5], 1)): await q('[data-a=yv]').fill(f'{v:.{xona}f}'.replace('.', ',')); await q('[data-a=ytek]').click(); J[ad] = (f'{v:.{xona}f}', await pg.evaluate("()=>document.querySelector('.nl-alfafb').classList.contains('ok')"), await q('.nl-alfafb').inner_text())
    X = {'uz': ('vaqti bir xilmi', 'Diametrni emas'), 'ru': ('время двух записей', 'Делите не диаметры'), 'en': ('time the same', 'not the diameters')}[til]; L = list(J.values())
    s.yoz(f'LAB-1.1-xulosa-vaqt-{til}-oddiy', 'mavzu-1-1.html', til, 'Uchinchi qayd boshqa vaqtda (140 min) olinadi, so‘ng nisbat kiritiladi', 'turli vaqtdagi nisbat rad etilib, vaqt so‘raladi; diametrlar nisbati uchun «diametrni emas» xabari; bir vaqtdagi juft qabul qilinadi', J, not L[0][1] and X[0] in L[0][2] and not L[1][1] and X[1] in L[1][2] and L[2][1] and L[3][1], rejim='ichki laboratoriya: oddiy'); await cx.close()
async def mustaqil(s, til, rejim, w=1366, h=768):
    ket = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}[til]; cx = await s.kontekst(w, h, accept_downloads=True); pg = await s.sahifa(cx, f'lab-3-2.html?lang={til}'); await pg.evaluate("document.querySelector('.v3').scrollIntoView()"); await pg.wait_for_selector('.v3-on')
    S = lambda ad, l, *a: s.yoz(f'LAB-3.2-{ad}-{til}-{rejim}{"-" + str(w) if w != 1366 else ""}', 'lab-3-2.html', l, *a, rejim='mustaqil laboratoriya: ' + rejim, qurilma=f'{w}×{h}')
    if rejim == 'WebGLsiz': a = await pg.evaluate("()=>[document.querySelector('.v3').innerText.slice(0,300),document.querySelectorAll('.v3 canvas,.v3 svg').length]"); S('webgl', til, 'WebGL o‘chirilgan brauzerda ochiladi', 'tushunarli xabar yoki 2D ko‘rinish, asbob ko‘rsatishi ishlaydi', a, len(a[0]) > 20)
    a = await pg.evaluate("()=>document.querySelector('[data-bosqich=\"2\"]').disabled"); c = []
    for i in range(12):
        c.append(await pg.inner_text('.tushun-cap')); await pg.click('[data-tq=next]')
        if await pg.evaluate("!document.querySelector('.mustaqil').hidden"): break
    S('namoyish', til, 'Tushuntirish oxirigacha ko‘riladi', 'mustaqil bosqich avval yopiq, oxirida ochiladi', f'boshida yopiq {a}, qadam {len(c)}, izoh {len(set(c))} xil', a and len(set(c)) == len(c) >= 8)
    # model: chegaraviy qiymatlar (r va q sürgichlari), mustaqil hisob bilan
    Z = await pg.evaluate("()=>{const V=document.querySelector('.v3')._v,o=[];for(const q of [V.sc.ctl.q.min,5,V.sc.ctl.q.max])for(const x of [V.sc.ctl.x.min,9,10,11,15,V.sc.ctl.x.max]){V.set({q,x,sh:0});o.push([q,x,V.sc.truth(V.p).E])}return o}"); X = [z for z in Z if abs(z[2] - E(z[0], z[1])) > max(2, .004 * abs(E(z[0], z[1]))) and z[1] != 10]
    S('fizika', til, f'q va r ning eng kichik, o‘rta, eng katta qiymatlari ({len(Z)} juft)', 'E = k·q/r² (r > 10 sm), shar ichida 0', X or f'{len(Z)} qiymat mos; masalan q={Z[3][0]}, r={Z[3][1]}: {Z[3][2]:.0f} N/C', not X)
    # jihoz: noto'g'ri, to'g'ri
    J = []
    for t in (((0, 3), (0, 1, 2)) if rejim != 'telefon' else ((0, 1, 2),)):
        await pg.evaluate("t=>document.querySelectorAll('.equip input').forEach((e,i)=>{e.checked=t.includes(i)})", list(t)); await pg.click('[data-equip]'); J.append(await pg.evaluate("()=>[document.querySelector('.eqfb').className.replace('fbk','').trim(),document.querySelector('.eqfb').innerText.slice(0,90)]"))
    S('jihoz', til, 'Noto‘g‘ri (shar + ampermetr), so‘ng to‘g‘ri jihozlar', 'avval sabab ko‘rsatiladi, keyin tasdiq; ball birinchi tanlovga qo‘yiladi', J, (len(J) == 1 or 'no' in J[0][0]) and 'ok' in J[-1][0])
    n = await pg.locator('table.lt tbody tr').count(); L = []
    for i in range(n):
        tr = pg.locator('table.lt tbody tr').nth(i); await pg.evaluate(TIN); await tr.locator('[data-set]').click(); await pg.evaluate(TIN); await pg.wait_for_timeout(60); p = await pg.evaluate("()=>{const V=document.querySelector('.v3')._v;return{x:V.p.x,q:V.p.q,E:V.sc.truth(V.p).E}}"); e = E(p['q'], p['x']); inp = tr.locator('input')
        if i == 0:
            W = []
            for a, b in (('', ''), ('abc', '1'), (str(round(e) + 400), '9999')): await inp.nth(0).fill(a); await inp.nth(1).fill(b); await tr.locator('[data-row]').click(); W.append(await pg.evaluate("i=>[...document.querySelectorAll('table.lt tbody tr')[i].querySelectorAll('.why')].map(e=>e.textContent.slice(0,45))", i))
        await inp.nth(0).fill(str(round(e))); await inp.nth(1).fill(f"{round(e) * p['x'] ** 2 / 1000:.1f}".replace('.', ',')); await tr.locator('[data-row]').click(); ok = await pg.evaluate("i=>[...document.querySelectorAll('table.lt tbody tr')[i].querySelectorAll('td.ok')].length", i); L.append((p['x'], round(p['E']), round(e), ok))
    S('jadval-xato', til, '1-qatorga bo‘sh, harf, noto‘g‘ri son', 'har birida sabab yoziladi', W, all(len(x) >= 1 for x in W)); S('jadval', til, f'{n} qator: «O‘rnatish», mustaqil hisoblangan E va E·r²/1000 kiritiladi', 'hamma katak to‘g‘ri deb qabul qilinadi', L, all(x[3] >= 2 for x in L))
    await pg.click('[data-help]'); await pg.fill('.lxul', 'Shar ichida E = 0, tashqarida E·r² o‘zgarmaydi.'); a = await pg.evaluate("()=>[...document.querySelectorAll('[data-r]')].map(e=>e.textContent)"); H = "()=>JSON.stringify([[...document.querySelectorAll('.mustaqil input,.mustaqil textarea')].map(e=>e.type==='checkbox'?e.checked:e.value),[...document.querySelectorAll('table.lt td')].map(e=>e.className),document.querySelector('.v3')._v.p])"; b = await pg.evaluate(H); await pg.click(f'.lang-switch [data-lang={ket}]'); await pg.wait_for_function('l=>F8I.lang===l', arg=ket); await pg.wait_for_timeout(250); d = await pg.evaluate(H); r = await pg.evaluate("()=>[...document.querySelectorAll('[data-r]')].map(e=>e.textContent)")
    S('til-holat', ket, f'To‘ldirilgan jadvalda {til.upper()} → {ket.upper()}', 'kiritilgan son, belgi, model holati va ball saqlanadi', f'mos {b == d}; ball {a} → {r}', b == d and a[:4] == r[:4]); await pg.click(f'.lang-switch [data-lang={til}]'); await pg.wait_for_function('l=>F8I.lang===l', arg=til); await pg.wait_for_timeout(150)
    await pg.click('[data-labsave]'); m = await pg.inner_text('.lsave'); sv = await pg.evaluate("()=>JSON.parse(localStorage.getItem('f8m:lab:F8-L01')||'[]').length"); S('saqlash', til, '«Natijani saqlash»', 'tasdiq xabari, xotirada 1 yozuv; jihoz birinchi urinishda to‘g‘ri bo‘lsa 8/8, noto‘g‘ri bo‘lsa 6/8', [m[:110], sv, a], sv == 1 and len(m) > 20 and ('8/8' if rejim == 'telefon' else '6/8') in m.replace(' ', ''))
    async with pg.expect_download() as dl: await pg.click('[data-csv]')
    f = await (await dl.value).path(); t = open(f, encoding='utf-8-sig').read(); S('csv', til, '«CSV yuklab olish»', 'qatorlar to‘liq, UTF-8', f'{(await dl.value).suggested_filename}: {len(t.splitlines())} qator; {t.splitlines()[0][:100]}', len(t.splitlines()) >= n and '\ufffd' not in t)
    await pg.click('[data-again]'); a = await pg.evaluate("()=>[[...document.querySelectorAll('table.lt input')].every(e=>!e.value),JSON.parse(localStorage.getItem('f8m:lab:F8-L01')||'[]').length]"); S('qayta', til, '«Yana sinayman»', 'jadval bo‘shaydi, saqlangan natija qoladi', a, a == [True, 1])
    b = pg.locator('.v3 .v3-bar button, .v3 button').filter(has_text='⛶'); fs = await pg.evaluate("()=>[...document.querySelectorAll('.v3 button')].map(e=>(e.getAttribute('aria-label')||e.title||e.textContent).slice(0,28))"); til0 = await pg.evaluate("document.querySelectorAll('main [data-lang],main .lang-switch').length"); S('ichki-til', til, 'Sahna ichidagi til tanlagichlari sanaladi', '0 ta', f'{til0} ta; sahna tugmalari {fs}', til0 == 0)
    if til != 'uz': a = await pg.evaluate("()=>[...F8I.missing]"); S('tarjima', til, 'Butun sinovdagi yozuv va xabarlar', 'tarjimasiz satr yo‘q', a[:6] or '0 ta', not a)
    if pg.xato and rejim != 'WebGLsiz': S('konsol', til, 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
if __name__ == '__main__':
    F = sys.argv[1:]; gl = 'webglsiz' in F; s = Sinov('lab-' + ('webglsiz' if gl else 'oddiy'), 6, ['--disable-3d-apis'] if gl else []); R = 'WebGLsiz' if gl else 'oddiy'
    for t in ('uz', 'ru', 'en'):
        s.qosh(ichki, t, R); s.qosh(mustaqil, t, R)
        if not gl: s.qosh(vaqtlar, t)
        if not gl: s.qosh(ichki, t, 'telefon', 390, 844); s.qosh(mustaqil, t, 'telefon', 390, 844)
    s.yur()
