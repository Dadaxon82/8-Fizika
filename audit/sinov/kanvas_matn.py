# -*- coding: utf-8 -*-
"""Canvas (2D chizma, grafik, 3D yorliq) ustiga yoziladigan matnlar tanlangan tildami: fillText/strokeText tutiladi, sahifa oxirigacha aylantiriladi, surgich va tanlovlar o'zgartiriladi.
   python kanvas_matn.py <til> <parallel> <i/n> [sahifa. ...]"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, sys, os, glob, json, re, time, collections
from playwright.async_api import async_playwright
B = BAZA; R = ILDIZ; CH = NATIJA; til = sys.argv[1]; P = int(sys.argv[2]); i, n = map(int, sys.argv[3].split('/')); F = [a.rstrip('.') for a in sys.argv[4:]]
S = [s for s in (os.path.basename(f)[:-5] for f in sorted(glob.glob(R + '/*.html'))) if not s.startswith('namuna')]; S = [s for s in S if not F or s in F][i::n]
INIT = """(()=>{const T=window.__KT=new Set();for(const a of ['fillText','strokeText']){const o=CanvasRenderingContext2D.prototype[a];CanvasRenderingContext2D.prototype[a]=function(s){if(!window.__KTyop)T.add(String(s));return o.apply(this,arguments)}}})()"""
YUR = r"""async()=>{const tk=t=>new Promise(r=>setTimeout(r,t));const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=650){scrollTo(0,y);await tk(35)}
 const E=[...document.querySelectorAll('main input[type=range],[data-vizual] input,[data-vizual] select,[data-vizual] button,.v3 select,.v3 input[type=range]')].slice(0,60);for(const e of E){try{if(e.tagName==='BUTTON'){e.click();await tk(25);continue}if(e.tagName==='SELECT'){for(const o of [...e.options].slice(0,8)){e.value=o.value;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));await tk(20)}continue}e.scrollIntoView({block:'center',behavior:'instant'});for(const v of [e.min,(+e.min+ +e.max)/2,e.max]){e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));await tk(25)}}catch(x){}}const W=window.__lab||window.__namuna,nl=document.querySelector('.nl');if(W&&nl){const n=x=>nl.querySelector(x);nl.scrollIntoView({block:'start',behavior:'instant'});await tk(500);for(let i=0;i<(W.Q||1)-1;i++){const k=n('[data-a=keyin]');if(k)k.click();await tk(60)}const m=n('[data-b="1"]');if(m&&!m.disabled)m.click();await tk(60);const TF=()=>nl.querySelectorAll('[data-f]').forEach(e=>{if(e.value)return;e.value='sinov';['input','change'].forEach(h=>e.dispatchEvent(new Event(h,{bubbles:true})))});if(window.__lab){const L=W.L,oz=W.oz;for(const v of L.variant){n('[data-a=qayta]').click();oz.ornat({v:v.id});await tk(60);TF();n('[data-a=bosh]').click();if(oz.holat==='tayyor')window.__KT.add('tajriba boshlanmadi: '+v.id);oz.qadam(L.tmax*.5);await tk(80);oz.qadam(L.tmax);await tk(80);if(oz.holat==='ishlayapti')n('[data-a=bosh]').click()}}}await tk(150);return[...window.__KT]}"""
SOZ = re.compile(r'(?<![A-Za-zʻ‘’])(li|va|ta|dan|ga|sm|yoki|har|eng|dona|marta|soat|kun|yil|bir|ikki|uch|kam|ko‘p|past|issiq|sovuq)(?![A-Za-zʻ‘’])'); UZ = re.compile(r'[OoGg]‘|(?<![A-Za-z])(?:suv|muz|bug‘|tok|kuch|qarshilik|harorat|vaqt|masofa|yuqori|sekin|tez|zaryad|maydon|quvvat|ish|energiya|havo|metall|yer|quyosh|kuchlanish|issiqlik|element|lampa|sim|o‘q|qutb|shimol|janub)(?![A-Za-z])', re.I)
BIR = re.compile(r'(?:(?<=[\d⁰-⁹²³] )|(?<=[\d⁰-⁹²³]\u202f)|(?<=[\d⁰-⁹²³]\u00a0)|(?<=, )|(?<=\())(?:[a-zA-ZμΩ]{1,4}[²³]?(?:[·/][a-zA-ZμΩ°]{1,4}[²³]?)*)(?=$|[\s,.;:)!?])')
def yomon(s):
    X = []
    if s.startswith('tajriba boshlanmadi'): return ['boshlanmadi']
    if SOZ.search(s): X.append('so‘z')
    if UZ.search(s) and not re.search('[А-Яа-я]', s) and til == 'ru': X.append('o‘zbekcha')
    if til == 'en' and re.search(r'[OoGg]‘|(?<![A-Za-z])(?:suv|muz|tok|kuch|qarshilik|harorat|vaqt|masofa|zaryad|maydon|quvvat|havo|kuchlanish|issiqlik|qutb|shimol|janub)(?![A-Za-z])', s, re.I): X.append('o‘zbekcha')
    if til == 'ru' and any(not re.fullmatch(r'[A-Z]\d?|[a-z]|tg', u) or u != 'tg' and re.search(r'\d[ \u202f\u00a0]' + re.escape(u) + r'(?![A-Za-z])', s) for u in BIR.findall(s)): X.append('birlik')
    if til == 'ru' and re.search(r'[а-яё][²³]?[/·(]+[A-Za-zμΩ]|[A-Za-zμΩ][²³]?[/·]\(?[а-яё]', s): X.append('aralash birlik')
    if til == 'en' and re.search('[А-Яа-яЁё]', s): X.append('kirill')
    if til == 'en' and re.search(r'\d,\d(?!\d\d)', s): X.append('vergul')
    return X
async def main():
    t0 = time.time(); K = asyncio.Queue(); [K.put_nowait(s) for s in S]; Q = []; C = collections.defaultdict(set); SON = collections.Counter()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] if os.environ.get('F8_GL') else ['--disable-3d-apis'])
        async def ish():
            while not K.empty():
                s = K.get_nowait(); c = await b.new_context(viewport={'width': 1366, 'height': 768}, reduced_motion='reduce'); await c.add_init_script(INIT); await c.route(re.compile(r'\.(mp3|webp|jpg|png)'), lambda r: r.abort()); g = await c.new_page(); X = []; h = 'BLOCKED'
                try:
                    await g.goto(f'{B}{s}.html?lang={til}', wait_until='load'); await g.wait_for_function("()=>document.documentElement.classList.contains('f8-ready')", timeout=30000); await g.evaluate('()=>{window.__KT.clear()}'); await g.evaluate("()=>{dispatchEvent(new CustomEvent('f8:lang',{detail:F8I.lang}))}"); T = await asyncio.wait_for(g.evaluate(YUR), 70); SON[s] = len(T)
                    for m in T:
                        y = yomon(m)
                        if y: X.append((y, m)); C[m].add(s)
                    h = 'FAIL' if X else 'PASS' if T else 'N/A'
                except Exception as e: X = [str(e)[:200]]
                Q.append({'id': f'KANV-{s}-{til}', 'sahifa': s + '.html', 'til': til, 'qadam': f'Canvasga yozilgan {SON[s]} xil matn o‘qiladi', 'kutilgan': 'hammasi tanlangan tilda', 'olingan': str(X[:6]) if X else 'toza', 'holat': h}); await c.close()
        await asyncio.gather(*[ish() for _ in range(P)]); await b.close()
    os.makedirs(CH, exist_ok=True); json.dump(Q, open(f'{CH}/kanvas-{til}-{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('kanvas', til, len(S), 'sahifa', {h: sum(x['holat'] == h for x in Q) for h in ('PASS', 'FAIL', 'BLOCKED', 'N/A')}, 'matn', sum(SON.values()), round(time.time() - t0, 1), 's'); [print('  ', m, '⇐', sorted(v)[:4], len(v)) for m, v in sorted(C.items())][:0]; [print('  BLOCKED', x['id'], x['olingan']) for x in Q if x['holat'] == 'BLOCKED']
asyncio.run(main())
