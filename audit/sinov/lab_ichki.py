# -*- coding: utf-8 -*-
"""51 mavzuning ichki 3D laboratoriyasi uch tilda: sahna chizilishi, namoyish, mustaqil rejim, eng kichik/o'rta/eng katta qiymatlar (NaN/cheksizlik yo'q),
chegaradan tashqari kiritish, pauza/davom/tiklash, til almashganda holat saqlanishi, to'liq ekran, 2D ko'rinish, ichki til tanlagichi.
Ishlatish: python lab_ichki.py <qoldiq>/<bo'luvchi> [ish] [webglsiz]"""
import glob, io, re, sys
import numpy as np
from PIL import Image
from yadro import *
QO, BO = map(int, sys.argv[1].split('/')); ISH = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 3; GL = 'webglsiz' in sys.argv
ILD = ILDIZ; RJ = 'WebGLsiz' if GL else 'oddiy'
P = sorted({x.group(1) for f in glob.glob(ILD + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))}, key=lambda x: tuple(map(int, x.split('-'))))
KET = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}
CHEGARA = r"""async()=>{const L=__lab.L,oz=__lab.oz,n=x=>document.querySelector('.nl '+x),tk=()=>new Promise(r=>setTimeout(r,0)),yom=[];let j=0,kichik=0;
 const tek=(ad)=>{const o=oz.oqilar();for(const k in o){j++;if(typeof o[k]!=='number'||!isFinite(o[k]))yom.push([ad,k,String(o[k])])}const t=n('.nl-ish').innerText;if(/NaN|Infinity|undefined|∞/.test(t))yom.push([ad,'matn',t.match(/.{0,30}(NaN|Infinity|undefined|∞).{0,20}/)[0]])};
 for(const v of L.variant)for(const q of ['min','o‘rta','max']){n('[data-a=qayta]').click();oz.ornat({v:v.id});await tk();for(const s of L.son){const e=n(`[data-s="${s.k}"]`);const x=q==='min'?s.min:q==='max'?s.max:s.min+Math.round((s.max-s.min)/2/s.qadam)*s.qadam;e.value=x;e.dispatchEvent(new Event('input',{bubbles:true}));await tk();if(Math.abs(oz.p[s.k]-x)>1e-6)yom.push([v.id,q,s.k,`surgich ${x}, model ${oz.p[s.k]}`]);kichik++}
  tek(`${v.id}/${q}/boshi`);n('[data-a=bosh]').click();await tk();for(const f of [.02,.5,1.05]){oz.qadam(Math.max(0,L.tmax*f-oz.vaqt));await tk();tek(`${v.id}/${q}/${f}`)}if(oz.holat==='ishlayapti')n('[data-a=bosh]').click()}
 return{j,kichik,yom:yom.slice(0,6),son:L.son.length,var:L.variant.length}}"""
async def rasm(pg, sel):
    b = await pg.locator(sel).bounding_box(); A = np.asarray(Image.open(io.BytesIO(await pg.screenshot(clip=dict(x=b['x'] + 4, y=max(0, b['y'] + 4), width=b['width'] - 8, height=min(b['height'] - 8, 760 - max(0, b['y'])))))).convert('L'), dtype=float); return round(float(A.std()), 1), len(np.unique(A.astype(int)))
async def lab(s, m, til):
    B = f'mavzu-{m}.html'; T = m.replace('-', '.'); ket = KET[til]; cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{B}?lang={til}', '!!window.__lab||!!window.__namuna'); S = lambda ad, l, *a: s.yoz(f'LABI-{T}-{ad}-{til}-{RJ}', B, l, *a, rejim='ichki laboratoriya: ' + RJ); q = lambda x: pg.locator('.nl ' + x)
    N12 = await pg.evaluate('!window.__lab'); W = '__namuna' if N12 else '__lab'
    await pg.evaluate("document.querySelector('.nl-ish').scrollIntoView({block:'start',behavior:'instant'});scrollBy(0,-90)"); await pg.wait_for_timeout(700); g = await pg.evaluate("()=>({d3:!document.querySelector('.nl-3d').hidden,d2:!document.querySelector('.nl-2d').hidden,sab:document.querySelector('.nl-sabab').hidden?'':document.querySelector('.nl-sabab').textContent,ich:document.querySelectorAll('.nl [data-lang],.nl .lang-switch').length,umum:document.querySelectorAll('.lang-switch').length})"); r = await rasm(pg, '.nl-2d' if GL else '.nl-3d')
    if GL: S('webgl', til, 'WebGL o‘chirilgan brauzerda ochiladi', 'sababi tanlangan tilda yoziladi, 2D ko‘rinish chiziladi', f'{g}; yorqinlik farqi {r}', not g['d3'] and g['d2'] and 'WebGL' in g['sab'] and r[0] > 8 and (til == 'uz' or 'brauzer yoki' not in g['sab']))
    else: S('sahna', til, '3D sahna ochiladi', 'Canvas bo‘sh emas: model va fon chizilgan', f'yorqinlik farqi (σ, daraja soni) {r}', g['d3'] and r[0] > 8 and r[1] > 60)
    S('ichki-til', til, 'Til tanlagichlari sanaladi', 'ichkarida 0 ta, umumiy panelda 1 ta', f"ichkarida {g['ich']}, umumiy {g['umum']}", g['ich'] == 0 and g['umum'] == 1)
    qulf = await pg.evaluate("document.querySelector('.nl [data-b=\"1\"]').disabled"); n = await pg.evaluate(W + '.Q'); caps = []
    for i in range(n):
        caps.append(await q('.nl-cap').inner_text())
        if i < n - 1: await q('[data-a=keyin]').click()
    och = await pg.evaluate("document.querySelector('.nl [data-b=\"1\"]').disabled"); S('namoyish', til, f'«Namoyish»ning {n} qadami ochiladi', '«Mustaqil bajaraman» avval yopiq, oxirgi qadamdan keyin ochiq; izohlar har xil va bo‘sh emas', f'avval yopiq {qulf}, keyin yopiq {och}, {len(set(caps))} xil izoh, eng qisqasi {min(map(len, caps))} belgi', qulf and not och and len(set(caps)) == n and min(map(len, caps)) > 15)
    await q('[data-b="1"]').click(); await pg.evaluate("()=>document.querySelectorAll('.nl [data-f]').forEach(e=>{e.value='sinov farazi';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))})")
    if N12:
        X = []
        for tr, al in (('al', 24e-6), ('cu', 17e-6), ('br', 19e-6), ('qx', -3e-5)):
            for t in (20, 50, 80):
                r = await pg.evaluate("""async([tr,t])=>{const n=x=>document.querySelector('.nl '+x),o=__namuna.oz,tk=()=>new Promise(r=>setTimeout(r,0));if(o.truba&&!n('[data-a=qayta]').disabled)n('[data-a=qayta]').click();n(`[data-tr=${tr}]`).click();await tk();const z=n('[data-a=nol]');if(!z.disabled)z.click();const e=n('[data-a=t]');e.value=t;e.dispatchEvent(new Event('input',{bubbles:true}));await tk();n('[data-a=bosh]').click();o.qadam(3600);await tk();const r=[o.Tsuv,o.termometr,o.indikator,o.holat,/NaN|Infinity|undefined/.test(n('.nl-ish').innerText)];if(o.holat==='ishlayapti')n('[data-a=bosh]').click();return r}""", [tr, t]); k = al * 600 * (t - 20); X.append((tr, t, r[0], r[1], r[2], round(k, 3), r[0] == t and abs(r[1] - t) < .6 and abs(r[2] - k) <= .012 and not r[4]))
        S('chegara', til, '4 truba, suv 20 / 50 / 80 °C (eng kichik, o‘rta, eng katta)', 'uzayish ΔL = α·600 mm·ΔT mustaqil hisobiga mos (±0,01 mm)', '; '.join(f'{a} {b} °C: {e} mm, hisob {k}' for a, b, _, _, e, k, _ in X), all(x[-1] for x in X))
    else:
        c = await pg.evaluate(CHEGARA); S('chegara', til, f"{c['var']} variant, {c['son']} surgichning eng kichik, o‘rta, eng katta qiymati; tajriba boshi, o‘rtasi, oxiri", 'surgich modelni o‘zgartiradi, ko‘rsatkichlarda NaN/cheksizlik yo‘q', c['yom'] or f"{c['j']} ko‘rsatkich, {c['kichik']} surgich holati: hammasi chekli son", not c['yom'])
    # pauza, davom, tiklash
    if N12: await pg.evaluate("()=>{const n=x=>document.querySelector('.nl '+x);if(!n('[data-a=qayta]').disabled)n('[data-a=qayta]').click();n('[data-tr=al]').click();const z=n('[data-a=nol]');if(!z.disabled)z.click();const e=n('[data-a=t]');e.value=80;e.dispatchEvent(new Event('input',{bubbles:true}))}")
    else: await q('[data-a=qayta]').click()
    V = W + '.oz.vaqt'; await q('[data-a=bosh]').click(); await pg.wait_for_timeout(260); a = await pg.evaluate(V); await q('[data-a=bosh]').click(); b = await pg.evaluate(f'[{V},{W}.oz.holat]'); await pg.wait_for_timeout(260); c = await pg.evaluate(V); y = 'pauza' in b[1]
    if y: await q('[data-a=bosh]').click(); await pg.wait_for_timeout(260); d = await pg.evaluate(V)
    else: d = None
    if y: await q('[data-a=bosh]').click()
    qn = await pg.evaluate(W + '.oz.qaydlar.length'); await q('[data-a=qayta]').click(); e = await pg.evaluate(f'[{V},{W}.oz.holat,{W}.oz.qaydlar.length]')
    S('pauza', til, 'Boshlash, pauza, davom ettirish, «Yangi urinish»', 'pauzada vaqt to‘xtaydi, davomida o‘sadi, tiklashda 0 ga qaytadi, qaydlar saqlanadi', f'yurish {a:.1f}; pauza {b[0]:.1f}→{c:.1f} ({b[1]}); davom {d if d is None else round(d, 1)}; tiklash {e}', a > 0 and b[0] == c and (d is None or d > c) and e[0] == 0 and e[2] == qn if y else b[1] == 'tugadi' and e[0] == 0)
    # chegaradan tashqari kiritish
    X = []
    for v in ('', 'abc', '999999999', '-999999'):
        await pg.evaluate("v=>document.querySelectorAll('.nl [data-q]').forEach(e=>{e.value=v})", v); await q('.nl-qayd button').click(); X.append((v, (await q('.nl-xabar').inner_text())[:60], await pg.evaluate(W + '.oz.qaydlar.length')))
    S('notogri', til, 'Bo‘sh, harf, juda katta va juda kichik son qayd etiladi', 'qayd qo‘shilmaydi, tushunarli xabar chiqadi', X, all(x[2] == qn and len(x[1]) > 5 for x in X))
    # til almashishi: tajriba o'rtasida
    if N12: await pg.evaluate("()=>{const n=x=>document.querySelector('.nl '+x);n('[data-tr=cu]').click();const z=n('[data-a=nol]');if(!z.disabled)z.click();const e=n('[data-a=t]');e.value=60;e.dispatchEvent(new Event('input',{bubbles:true}));n('[data-a=bosh]').click();__namuna.oz.qadam(200);n('[data-a=bosh]').click()}"); H = "()=>{const o=__namuna.oz;return JSON.stringify([o.truba,o.Tsuv,Math.round(o.vaqt),o.holat,o.qaydlar.length,document.querySelector('.nl').dataset.bosqich])}"
    else: await pg.evaluate("()=>{const n=x=>document.querySelector('.nl '+x),L=__lab.L,o=__lab.oz;o.ornat({v:L.variant.at(-1).id});for(const s of L.son){const e=n(`[data-s=\"${s.k}\"]`);e.value=s.min+Math.round((s.max-s.min)*.7/s.qadam)*s.qadam;e.dispatchEvent(new Event('input',{bubbles:true}))}n('[data-a=bosh]').click();o.qadam(L.tmax*.3);if(o.holat==='ishlayapti')n('[data-a=bosh]').click()}"); H = "()=>{const o=__lab.oz;return JSON.stringify([o.p,+o.vaqt.toFixed(3),o.holat,o.qaydlar.length,document.querySelector('.nl').dataset.bosqich,Object.values(o.oqilar())])}"
    a = await pg.evaluate(H); await pg.evaluate("l=>document.querySelector(`.lang-switch [data-lang=${l}]`).click()", ket); await pg.wait_for_function('l=>F8I.lang===l', arg=ket); await pg.wait_for_timeout(250); b = await pg.evaluate(H); cap = await q('[data-a=bosh]').inner_text(); await pg.evaluate("l=>document.querySelector(`.lang-switch [data-lang=${l}]`).click()", til); await pg.wait_for_function('l=>F8I.lang===l', arg=til); await pg.wait_for_timeout(150)
    S('til-holat', ket, f'Tajriba o‘rtasida {til.upper()} → {ket.upper()}', 'variant, qiymatlar, vaqt, holat va ko‘rsatkichlar o‘zgarmaydi', f'{"bir xil" if a == b else a + " → " + b}; tugma «{cap}»', a == b)
    await q('[data-a=keng]').click(); await pg.wait_for_timeout(300); f = await pg.evaluate("()=>{const e=document.querySelector('.nl-ish'),b=e.getBoundingClientRect();return[e.classList.contains('keng'),Math.round(b.width/innerWidth*100),e.querySelectorAll('[data-lang],.lang-switch').length]}"); await q('[data-a=keng]').click(); await pg.wait_for_timeout(250); h = await pg.evaluate("[document.querySelector('.nl-ish').classList.contains('keng'),!!document.fullscreenElement]"); c = await pg.evaluate(H)
    S('toliq-ekran', til, 'To‘liq ekran yoqiladi va o‘chiriladi', 'butun ekran, ichida til tanlagichi 0 ta, qaytganda model holati saqlanadi', f'{f}; qaytgach {h}; holat {"saqlandi" if c == a else c}', f[0] and f[1] >= 98 and f[2] == 0 and h == [False, False] and c == a)
    if not GL: await q('[data-a="2d"]').click(); await pg.wait_for_timeout(120); a = await pg.evaluate("()=>[document.querySelector('.nl-3d').hidden,document.querySelectorAll('.nl-2d svg *').length]"); await q('[data-a="2d"]').click(); b = await pg.evaluate("document.querySelector('.nl-3d').hidden"); S('2d', til, '2D ko‘rinishga o‘tish va qaytish', '2D chizma to‘la, 3D qaytadi', [a, b], a[0] and a[1] > 8 and not b)
    x = [e for e in pg.xato if not (GL and ('WebGL' in e or 'webgl' in e))]
    S('konsol', til, 'Butun sinov davomida konsol', 'xato yo‘q', x[:3] or 'xato yo‘q', not x); await cx.close()
s = Sinov(f'lab-ichki-{RJ}-{QO}', ISH, ['--disable-3d-apis'] if GL else [])
F = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]
if F: P = [m for m in P if m in F]; s.out = s.out.replace('.json', '-' + F[0] + '.json')
for i, m in enumerate(P):
    if i % BO == QO: [s.qosh(lab, m, t) for t in ('uz', 'ru', 'en')]
s.yur()
