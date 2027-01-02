# -*- coding: utf-8 -*-
"""Umumiy sahifalarning uch tildagi ishi. Ishlatish: python umumiy_sinov.py <qism> [parallel]   (F8_BAZA, F8_ILDIZ, F8_CHIQISH)
tinglash: bob va qo'shimcha sahifalardagi «Tinglash» tugmasi (qurilma ovozi bor va yo'q); qidiruv: masalalar qidiruvi va filtri; lugat: glossariy tartibi va mundarija;
yozuvsiz: yozuvi yo'q topshiriqda ovoz tugmasi (hozir hamma topshiriqning yozuvi bor, shuning uchun uch topshiriqniki sinov brauzeridagi xaritadan olib turiladi); yonaltirish: eski namuna manzillari til va hashni saqlaydimi; hisob19: 1.9 yakuniy hisobida to'g'ri usul qabul, xato usul rad; zichlik, zichlik-gl: zichlik modeli."""
import glob, itertools, json, re, sys
from yadro import *
QISM = sys.argv[1]; PAR = int(sys.argv[2]) if len(sys.argv) > 2 else 4; ILD = ILDIZ; TIL = ('uz', 'ru', 'en')
UZ = r'[OoGg][‘’]|\b(?:va|uchun|bilan|suv|kub|zichlik)\b'; BOSH = 'document.documentElement.classList.contains("f8-ready")'
s = Sinov('umumiy-' + QISM, PAR, ['--disable-3d-apis'] if QISM in ('tinglash', 'yozuvsiz', 'qidiruv', 'lugat', 'yonaltirish', 'hisob19', 'zichlik-gl') else [])
# ---------------------------------------------------------------- «Tinglash»
async def ting(s, p, t, ovoz):
    cx = await s.kontekst(skriptlar=(ILGAK, SINTEZ(['uz-UZ', 'ru-RU', 'en-US'] if ovoz else [x for x in ('ru-RU', 'en-US') if not x.startswith(t)][:1]))); pg = await s.sahifa(cx, f'{p}.html?lang={t}')
    await pg.click('[data-f8-listen]'); await pg.wait_for_timeout(1400); L = await pg.evaluate('(window.__SYN||[]).map(x=>[x.l,x.v,x.t])'); X = await pg.evaluate('__OV.xabar'); mp3 = await pg.evaluate('__OV.src.length+__OV.el.length')
    if ovoz: s.yoz(f'TING-{p}-{t}-ovozli', p + '.html', t, '«Tinglash» bosiladi, qurilmada shu til ovozi bor', 'sahifa matni shu tildagi qurilma ovozi bilan o‘qiladi (yozib olingan ovoz emas)', f'{len(L)} bo‘lak; ovoz {sorted({x[1] for x in L})}; boshi «{(L or [["", "", ""]])[0][2][:70]}»; MP3 {mp3}', len(L) > 0 and all(x[1] and x[1].startswith(t) and len(x[2]) > 1 for x in L) and not pg.xato, rejim='ovoz tugmasi')
    else: s.yoz(f'TING-{p}-{t}-ovozsiz', p + '.html', t, '«Tinglash» bosiladi, qurilmada shu til ovozi yo‘q', 'boshqa til ovozi bilan o‘qilmaydi, tanlangan tilda xabar chiqadi', f'o‘qildi {len(L)}; xabar «{(X or [""])[-1][:110]}»', not L and X and len(X[-1]) > 20 and bool(re.search('[а-я]{4}', X[-1])) == (t == 'ru') and (t == 'uz') == bool(re.search('[‘’]', X[-1])) and not pg.xato, rejim='ovoz tugmasi')
    await cx.close()
# ---------------------------------------------------------------- masalalar sahifasi
SAV = {'uz': ('reostat', 'F8-B04', '4.9-mashq', 'suyuqlikni siqish'), 'ru': ('реостат', 'F8-B04', 'упражнение 4.9', 'заряженный'), 'en': ('rheostat', 'F8-B04', 'exercise 4.9', 'charged')}; SONI = {}
async def qidiruv(s, t):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'masalalar.html?lang={t}'); son = "()=>[document.querySelectorAll('.mlist .mcard:not([hidden])').length,document.querySelector('.mcount').textContent]"; jami = (await pg.evaluate(son))[0]
    for q in SAV[t]:
        await pg.fill('input[name=q]', q); await pg.wait_for_timeout(300); n, h = await pg.evaluate(son); s.yoz(f'QID-{t}-{re.sub(r"[^0-9A-Za-zА-Яа-яё]+", "_", q)}', 'masalalar.html', t, f'Qidiruvga «{q}» yoziladi', 'mos masalalar qoladi, sanog‘i to‘g‘ri', f'{n} ta ({h}); jami {jami}', 0 < n < jami and str(n) in h, rejim='qidiruv')
    await pg.fill('input[name=q]', ''); await pg.wait_for_timeout(300); n, h = await pg.evaluate(son); s.yoz(f'QID-{t}-tozalash', 'masalalar.html', t, 'Qidiruv tozalanadi', f'{jami} ta masala qaytadi', f'{n} ta ({h})', n == jami, rejim='qidiruv'); F = []
    for nom, v in (('bob', '5'), ('src', 'W'), ('daraja', None), ('mavzu', '5.2')):
        v = v or await pg.evaluate("()=>document.querySelector('select[name=daraja]').options[1].value"); await pg.select_option(f'select[name={nom}]', v); await pg.wait_for_timeout(200); F.append((await pg.evaluate(son))[0])
    SONI[t] = F; s.yoz(f'QID-{t}-filtr', 'masalalar.html', t, 'Filtrlar ketma-ket tanlanadi: 5-bob, mashq, daraja, 5.2', 'har filtr ro‘yxatni toraytiradi, xato 0', f'qolgan masalalar {F}; konsol {pg.xato[:2]}', F == sorted(F, reverse=True) and F[-1] > 0 and not pg.xato, rejim='filtr'); await cx.close()
async def qidiruv_teng(s):
    for _ in range(600):
        if len(SONI) == 3: break
        await asyncio.sleep(.1)
    s.yoz('QID-uch-til-bir-xil', 'masalalar.html', 'uz, ru, en', 'Bir xil filtr uch tilda', 'uch tilda bir xil sondagi masala', str(SONI), len({tuple(v) for v in SONI.values()}) == 1, rejim='filtr')
# ---------------------------------------------------------------- glossariy va mundarija
GJ = r"""()=>{const S=[...document.querySelectorAll('.doc > .doc-sec')].filter(s=>!s.hidden);return{b:S.map(s=>[s.querySelector('h2').textContent.trim().replace(/^\d+\.?\s*/,''),[...s.querySelectorAll('p')].map(p=>p.querySelector('b').textContent.trim())]),toc:[...document.querySelectorAll('.toc li')].filter(x=>!x.hidden).map(x=>x.textContent.trim().replace(/^\d+\.?\s*/,''))}}"""
async def lugat(s):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'glossariy.html?lang=uz'); U = await pg.evaluate(GJ); n0 = sum(len(b) for _, b in U['b'])
    for t in ('ru', 'en', 'uz'):
        await pg.click(f'.lang-switch button[data-lang={t}]'); await pg.wait_for_timeout(600); R = await pg.evaluate(GJ); n = sum(len(b) for _, b in R['b']); H = [h for h, _ in R['b']]
        bosh = [(h, a) for h, b in R['b'] for a in b if not a.lower().replace('ʻ', '‘').startswith(h.lower()) and not (t == 'uz')]; tartib = [b for _, b in R['b'] if t != 'uz' and [x.lower().replace('ё', 'е') for x in b] != sorted(x.lower().replace('ё', 'е') for x in b)]
        s.yoz(f'GLOSS-{t}', 'glossariy.html', t, f'Lug‘at {t.upper()} tiliga o‘tkaziladi', f'{n0} atama, har harf bo‘limida shu harfli atamalar alifbo tartibida, mundarija bo‘limlarga mos', f'{n} atama, {len(H)} harf: {" ".join(H)[:90]}; boshqa harfda {bosh[:3]}; tartibsiz {[b[:3] for b in tartib[:2]]}; mundarija mos {R["toc"] == H}', n == n0 and not bosh and not tartib and R['toc'] == H and (t != 'uz' or R == U) and not pg.xato, rejim='lug‘at')
    await cx.close()
# ---------------------------------------------------------------- eski manzillar
async def yonalt(s, f, n, q, t):
    cx = await s.kontekst(skriptlar=()); pg = await cx.new_page(); X = []; pg.on('pageerror', lambda e: X.append(str(e)[:120])); await pg.goto(BAZA + f + '.html' + q); await pg.wait_for_url(f'**/{n}.html{q}', timeout=15000); await pg.wait_for_function(BOSH); z = await pg.evaluate('()=>[document.documentElement.lang,location.search+location.hash]')
    s.yoz(f'YNL-{f}-{t}', f + '.html', t, f'{f}.html{q} ochiladi', f'{n}.html{q}: til va hash saqlanadi', f'{z}; xato {X}', z[0].startswith(t) and z[1] == q and not X, hash=q.partition('#')[2], rejim='eski manzil'); await cx.close()
async def yonalt_jssiz(s):
    cx = await s.brs[0].new_context(java_script_enabled=False); pg = await cx.new_page(); await pg.goto(BAZA + 'namuna-1-2.html'); await pg.wait_for_url('**/mavzu-1-2.html', timeout=15000); s.yoz('YNL-namuna-1-2-jssiz', 'namuna-1-2.html', 'uz', 'JavaScript o‘chirilgan brauzerda ochiladi', 'mavzu-1-2.html ga o‘tadi', pg.url.split('/')[-1], True, rejim='eski manzil'); await cx.close()
# ---------------------------------------------------------------- 1.9 yakuniy hisobi
KOD = """async([m1,m2])=>{const L=__lab.L,o=__lab.oz,n=x=>document.querySelector('.nl '+x),tk=()=>new Promise(r=>setTimeout(r,0));
 n('[data-a=qayta]').click();o.ornat({v:'x'});await tk();for(const [k,v] of [['m1',m1],['m2',m2]]){const e=n(`[data-s="${k}"]`);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}await tk();
 n('[data-a=bosh]').click();o.qadam(L.tmax);await tk();if(o.holat==='ishlayapti')n('[data-a=bosh]').click();
 const q=o.oqilar();for(const a of L.asbob){const e=n(`[data-q="${a.k}"]`);e.value=q[a.k].toFixed(a.d).replace('.',',')}n('.nl-qayd button').click();await tk();
 const r=o.qaydlar.at(-1),ok=__lab.tekshir(L,r).ok,z=r.q,c=C=>(4186*z.m1+C)*(z.t-z.t1)/(z.m2*(z.t2-z.t)),f=async v=>{n('[data-a=yv]').value=String(Math.round(v));n('[data-a=ytek]').click();await tk();return[n('.nl-alfafb').classList.contains('ok'),n('.nl-alfafb').textContent.slice(0,90)]};
 const a=await f(c(45)),b=await f(c(0));return{ok,c45:Math.round(c(45)),a,c0:Math.round(c(0)),b}}"""
async def h19(s, m1, m2):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'mavzu-1-9.html', '!!window.__lab')
    await pg.evaluate("()=>{for(let i=0;i<__lab.Q-1;i++)document.querySelector('.nl [data-a=keyin]').click();document.querySelector('.nl [data-b=\"1\"]').click();document.querySelectorAll('.nl [data-f]').forEach(e=>{e.value='sinov farazi';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))})}")
    r = await pg.evaluate(KOD, [m1, m2]); s.yoz(f'L19-{m1}-{m2}', 'mavzu-1-9.html', 'uz', f'Suv {m1} g, metall {m2} g: tajriba o‘tkaziladi, c ikki usulda hisoblab kiritiladi', 'kalorimetr issiqligi hisobga olingan natija qabul, tashlab ketilgani rad etiladi', f'C bilan {r["c45"]}: {"qabul" if r["a"][0] else "rad"}; C siz {r["c0"]}: {"qabul" if r["b"][0] else "rad"}', r['ok'] and r['a'][0] and not r['b'][0], hash='lab', rejim='yakuniy hisob'); await cx.close()
# ---------------------------------------------------------------- zichlik modeli
MT = '()=>document.body.innerText'
async def zoch(s, q='', w=1366, h=768, **k):
    cx = await s.kontekst(w, h, skriptlar=(), reduced_motion='reduce', **k); pg = await s.sahifa(cx, 'model-zichlik.html' + q, "document.querySelector('#side').children.length>0"); await pg.wait_for_timeout(1100); return cx, pg
def zy(s, nom, t, qadam, kut, ol, ok): s.yoz('ZICH-' + nom, 'model-zichlik.html', t, qadam, kut, ol, ok, rejim='zichlik modeli')
async def zbosh(s):
    cx, pg = await zoch(s, '?lang=ru'); t = await pg.evaluate(MT); q = re.findall(r'.{0,30}(?:' + UZ + r').{0,30}', t); zy(s, 'ochilish-ru', 'ru', 'Model ruscha ochiladi', 'o‘zbekcha qoldiq yo‘q', str(q[:3]), not q)
    q = re.findall(r'.{0,20}\d\s?(?:g|cm|ml|kg|g/cm³|kg/m³|cm³)\b.{0,10}', t); zy(s, 'birlik-ru', 'ru', 'Birliklar o‘qiladi', 'lotincha birlik yo‘q', str(q[:3]), not q)
    n = [await pg.locator(x).count() for x in ('.lang-switch', 'h1', '.site-header a[href="index.html"]')]; zy(s, 'panel', 'ru', 'Yuqori panel sanaladi', 'bitta tanlagich, bitta h1, bosh sahifaga havola', str(n), n == [1, 1, 1])
    await pg.evaluate("()=>document.querySelectorAll('#scenes .btn')[1].click()"); await pg.wait_for_timeout(300); await pg.evaluate("()=>{document.querySelector('#side details').open=true}"); await pg.fill('#ansIn', '5 г'); await pg.click('#ansGo'); f1 = await pg.inner_text('#ansFb')
    await pg.click('.lang-switch button[data-lang=en]'); await pg.wait_for_timeout(300); v = await pg.input_value('#ansIn'); f2 = await pg.inner_text('#ansFb'); och = await pg.evaluate("()=>document.querySelector('#side details').open")
    zy(s, 'holat', 'ru→en', 'Javob kiritiladi, jadval ochiladi, til almashadi', 'javob va ochiq jadval saqlanadi, izoh yangi tilda', f'javob «{v}», jadval ochiq {och}, izoh «{f2[:80]}»', v == '5 г' and och and f2 and f2 != f1 and not re.search('[А-Яа-я]{3}', f2))
    await pg.click('.theme-btn'); r = await pg.evaluate('()=>document.documentElement.dataset.theme'); zy(s, 'tun', 'en', 'Tungi rejim tugmasi bosiladi', 'rejim almashadi, konsol toza', f'{r}; {pg.xato}', r == 'dark' and not pg.xato); await cx.close()
async def zsahna(s, k):
    cx, pg = await zoch(s, '?lang=ru'); await pg.evaluate(f"()=>document.querySelectorAll('#scenes .btn')[{k}].click()"); await pg.wait_for_timeout(300)
    for t in ('en', 'uz', 'ru'):
        await pg.evaluate('()=>F8I.missing.clear&&F8I.missing.clear()'); await pg.click(f'.lang-switch button[data-lang={t}]'); await pg.wait_for_timeout(250); m = await pg.evaluate(MT); M = await pg.evaluate('()=>[...F8I.missing]')
        x = re.findall({'ru': r'[^\n]*(?:' + UZ + r')[^\n]*', 'en': r'[^\n]*(?:[OoGg]‘|\b(?:va|uchun|bilan|suv|kub)\b|[А-Яа-яЁё]{2,}|\d,\d)[^\n]*', 'uz': r'[^\n]*[А-Яа-яЁё]{2,}[^\n]*'}[t], m); zy(s, f'sahna{k + 1}-{t}', t, f'{k + 1}-sahna, til {t.upper()}', 'hamma yozuv shu tilda, yetishmagan kalit 0', f'qoldiq {x[:2]}; kalit {M[:2]}; konsol {pg.xato[:1]}', not x and not M and not pg.xato)
    await cx.close()
async def zmashq(s):
    cx, pg = await zoch(s, '?lang=uz#mode=practice&scene=kub'); await pg.fill('#ansIn', '8 cm³'); await pg.click('#ansGo'); O = [await pg.inner_text('#ansFb')]
    for t in ('ru', 'en', 'uz'): await pg.click(f'.lang-switch button[data-lang={t}]'); await pg.wait_for_timeout(250); O.append(await pg.inner_text('#ansFb'))
    zy(s, 'mashq', 'uz→ru→en→uz', 'Kub hajmi kiritiladi, til almashadi', 'izoh har tilda, son shu til yozuvida', str([x[:50] for x in O]), 'Hajm' in O[0] and 'Объём' in O[1] and '8,0' in O[1] and 'volume' in O[2].lower() and '8.0' in O[2] and O[3] == O[0]); await cx.close()
    cx, pg = await zoch(s, '?lang=ru', 390, 844, has_touch=True, is_mobile=True); q = await pg.evaluate('()=>document.scrollingElement.scrollWidth-document.documentElement.clientWidth'); s.yoz('ZICH-390', 'model-zichlik.html', 'ru', '390 px da ochiladi', 'gorizontal siljish 0', f'{q} px', q <= 0, rejim='zichlik modeli', qurilma='390×844'); await cx.close()
async def oyna_topish(pg, nom):
    for _ in range(80):  # ichki oyna yuklama ostida kechroq ochilishi mumkin: 20 soniyagacha kutiladi
        f = [f for f in pg.frames if nom in f.url]
        if f: return f[0]
        await pg.wait_for_timeout(250)
    raise RuntimeError(f'{nom}: ichki oyna ochilmadi')
async def zoyna(s):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'qoshimcha-1-2.html?lang=ru'); await pg.wait_for_load_state('load'); await pg.click('[data-zichlik]'); fr = await oyna_topish(pg, 'model-zichlik'); await fr.wait_for_function("()=>document.querySelector('#side').children.length>0", timeout=40000); await pg.wait_for_timeout(500)
    t = await fr.evaluate(MT); n = await fr.evaluate("()=>document.querySelectorAll('.lang-switch,.site-header').length"); await pg.click('.site-header .lang-switch button[data-lang=en]'); await pg.wait_for_timeout(700); e = await fr.evaluate(MT)
    s.yoz('ZICH-ichki-oyna', 'qoshimcha-1-2.html', 'ru→en', 'Model oynada ochiladi, yuqoridagi tanlagich bosiladi', 'ichki oynada tanlagich va panel 0, matni yuqoridagi tilga ergashadi', f'ichki tanlagich {n}; RU «{t.strip()[:40]}»; EN «{e.strip()[:40]}»', n == 0 and 'ОДИНАКОВЫЙ ОБЪЁМ' in t.upper() and 'SAME VOLUME' in e.upper() and not re.search('[А-Яа-я]{3}', e), rejim='ichki oyna'); await cx.close()
async def zgl(s):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'model-zichlik.html?lang=ru', 'true'); await pg.wait_for_timeout(1500); a = await pg.inner_text('#loader'); await pg.click('.lang-switch button[data-lang=en]'); await pg.wait_for_timeout(300); b = await pg.inner_text('#loader')
    zy(s, 'webglsiz', 'ru→en', 'WebGL o‘chirilgan brauzerda ochiladi', 'sababi tanlangan tilda yoziladi', f'«{a[:60]}» → «{b[:60]}»', 'WebGL' in a and 'Не удалось' in a and 'could not' in b); await cx.close()
# ---------------------------------------------------------------- yozuvi yo'q topshiriq: tugma jim ishlamaydi
def yozuvsizlar():
    R = {(p, t): [i] for p, i in (('mashq-1-3', 'W4'), ('masala-4-3', 'M5'), ('masala-2-1', 'M9')) for t in TIL}
    for f in glob.glob(ILD + '/js/ovoz/*.js'):
        m = os.path.basename(f)[:-3]; x = open(f, encoding='utf-8').read(); O = json.JSONDecoder().raw_decode(x[x.index('{', x.index('F8OVOZI=')):])[0]
        for i in [f'W{k}' for k in range(1, 11)] + [f'M{k}' for k in range(1, 13)]:
            for t in TIL:
                if t not in O.get(i, {}) and i not in (L := R.setdefault((('mashq-' if i[0] == 'W' else 'masala-') + m, t), [])): L.append(i)
    return R
async def yoq(s, p, t, idlar, hol):
    boshqa = [x for x in ('ru-RU', 'en-US') if not x.startswith(t)][:1]; cx = await s.kontekst(skriptlar=(ILGAK, SINTEZ({'ovozli': ['uz-UZ', 'ru-RU', 'en-US'], 'boshqa': boshqa, 'royxatsiz': []}[hol]))); pg = await s.sahifa(cx, f'{p}.html?lang={t}', '!!window.__ms')
    for i in idlar:
        await pg.evaluate('i=>{delete F8OVOZI[i]}', i); await pg.evaluate("i=>{if(!(__ms.ochiq&&__ms.ochiq.id===i))document.querySelector(`[data-och=\"${i}\"]`).click();__SYN.length=0;__OV.xabar.length=0;const e=document.querySelector('.yaf-toast');if(e)e.textContent=''}", i); b = pg.locator(f'article#{i} [data-a=tingla]'); await b.wait_for(state='visible', timeout=8000); await b.click(); await pg.wait_for_timeout(1700 if hol == 'royxatsiz' else 700)
        kx = [x for x in pg.xato if 'WebGL' not in x]; L = await pg.evaluate('__SYN.map(x=>[x.v,x.t])'); X = [x for x in await pg.evaluate('__OV.xabar') if x.strip()]; h = await pg.evaluate('__ms.O.holat'); await b.click(); k = dict(hash='#' + i, rejim='topshiriq bayoni')
        if hol == 'ovozli': s.yoz(f'YOQ-{p}-{t}-{i}-{hol}', p + '.html', t, f'{i}: yozuvi olib qo‘yilgan, qurilmada shu til ovozi bor; «Tinglash» bosiladi', 'shart shu tildagi qurilma ovozi bilan o‘qiladi, xabar chiqmaydi', f'ovoz {sorted({x[0] for x in L})}; boshi «{(L or [["", ""]])[0][1][:60]}»; xabar {len(X)}', len(L) > 0 and all(x[0] and x[0].startswith(t) for x in L) and not X and not kx, **k)
        else: s.yoz(f'YOQ-{p}-{t}-{i}-{hol}', p + '.html', t, f'{i}: yozuvi olib qo‘yilgan, ' + ('qurilmada faqat boshqa til ovozi bor' if hol == 'boshqa' else 'qurilmada birorta ovoz yo‘q') + '; «Tinglash» bosiladi', 'boshqa til ovozi yangramaydi, sababi tanlangan tilda bir marta aytiladi', f'o‘qildi {len(L)}; xabar {len(X)} ta «{(X or [""])[-1][:90]}»', not L and len(X) == 1 and bool(re.search('[а-я]{4}', X[0])) == (t == 'ru') and (t == 'uz') == bool(re.search('[‘’]', X[0])) and not kx, **k)
    await cx.close()
if QISM == 'yozuvsiz':
    FAQAT = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]  # masalan: F8_FAQAT=mashq-1-3,masala-1-4
    for (p, t), idlar in sorted((k, v) for k, v in yozuvsizlar().items() if not FAQAT or k[0] in FAQAT): s.qosh(yoq, p, t, idlar, 'ovozli'); s.qosh(yoq, p, t, idlar, 'boshqa'); s.qosh(yoq, p, t, idlar[:1], 'royxatsiz')
elif QISM == 'tinglash':
    for p in sorted((os.path.basename(f)[:-5] for f in glob.glob(ILD + '/*.html') if re.search(r'(bob-\d|qoshimcha-\d+-\d+)\.html$', f)), key=lambda x: [int(y) for y in re.findall(r'\d+', x)]):
        for t in TIL: s.qosh(ting, p, t, True); s.qosh(ting, p, t, False)
elif QISM == 'qidiruv': [s.qosh(qidiruv, t) for t in TIL]; s.qosh(qidiruv_teng)
elif QISM == 'lugat': s.qosh(lugat)
elif QISM == 'yonaltirish':
    for f, n in (('namuna-1-2', 'mavzu-1-2'), ('namuna-1-2-oqituvchi', 'mavzu-1-2-oqituvchi')):
        for q, t in (('', 'uz'), ('?lang=ru', 'ru'), ('?lang=en#lab', 'en')): s.qosh(yonalt, f, n, q, t)
    s.qosh(yonalt_jssiz)
elif QISM == 'hisob19': [s.qosh(h19, a, b) for a, b in itertools.product((100, 150, 200, 250), (50, 100, 150))]
elif QISM == 'zichlik': s.qosh(zbosh); [s.qosh(zsahna, k) for k in range(8)]; s.qosh(zmashq)
elif QISM == 'zichlik-oyna': s.qosh(zoyna)
elif QISM == 'zichlik-gl': s.qosh(zgl)
if __name__ == '__main__': s.yur()
