# -*- coding: utf-8 -*-
"""model.html: 27 sahnaning har birida UZ → RU → EN → UZ. Sozlamalar o'zgarmaydi, sahifa va Canvas matni to'liq tanlangan tilda, til tanlagichi bitta (yuqori panelda), konsolda xato yo'q.
Ishlatish: python model_til.py <parallel> [sahna ...]   (F8_ILDIZ, F8_BAZA, F8_CHIQISH)"""
import re, sys
from yadro import *
from til_holat import YORDAM, QOLGAN
import importlib.util
ILD = ILDIZ; A = sys.argv[1:]; ISH = int(A[0]) if A and A[0].isdigit() else 3; TAN = [x for x in A if not x.isdigit()]
SAHNA = json.loads(re.search(r'id="sahnalar">(.*?)</script>', open(ILD + '/model.html', encoding='utf-8').read(), re.S)[1])
import glob
HAMMA = sorted({m for f in glob.glob(ILD + '/qoshimcha-*.html') + glob.glob(ILD + '/index.html') for m in re.findall(r'data-scene="([a-z0-9]+)"', open(f, encoding='utf-8').read())} | set(SAHNA))  # qo'shimcha sahifalardagi reja bandi sahnalari ham
ILG = """(()=>{const T=window.__KT=new Set();for(const a of ['fillText','strokeText']){const o=CanvasRenderingContext2D.prototype[a];CanvasRenderingContext2D.prototype[a]=function(s){T.add(String(s));return o.apply(this,arguments)}}addEventListener('f8:lang',()=>{window.__KTold=T.size;window.__KToldT=[...T];T.clear()},true)})()"""
UZ = re.compile(r"[OoGg][‘'](?=[a-z])|(?<![A-Za-z])(?:suv|muz|tok|kuch|qarshilik|harorat|vaqt|masofa|zaryad|maydon|quvvat|havo|kuchlanish|issiqlik|qutb|shimol|janub|lampa|sim|li|va|ta|yoki|marta|soat|kun|daqiqa)(?![A-Za-z])", re.I)
BIR = re.compile(r'(?<=\d )(?:[mkM]?(?:V|A|W|J|N|C|Pa|Hz|m|g|s|T)|cm|mm|kg|min|kWh|Ω)(?![A-Za-z])')
def yomon(s, til):
    if til == 'uz': return False
    if UZ.search(s): return True
    if til == 'ru': return bool(BIR.search(s.replace('\u202f', ' ').replace('\u00a0', ' ')))
    return bool(re.search('[А-Яа-яЁё]', s) or re.search(r'\d,\d(?!\d\d)', s))
async def sahna(s, k):
    cx = await s.kontekst(skriptlar=(YORDAM, ILG)); pg = await s.sahifa(cx, f'model.html?lang=uz#sahna={k}'); await pg.wait_for_selector('.v3 canvas', timeout=20000); await pg.wait_for_timeout(700)
    await pg.evaluate("""()=>{const ev=(e,t)=>e.dispatchEvent(new Event(t,{bubbles:true}));document.querySelectorAll('main input[type=range]').forEach((e,i)=>{const q=+e.step||1;e.value=+e.min+Math.round((+e.max- +e.min)*(.3+.2*(i%3))/q)*q;ev(e,'input');ev(e,'change')});document.querySelectorAll('main select').forEach(e=>{e.selectedIndex=Math.min(1,e.options.length-1);ev(e,'change')});document.querySelectorAll('main input[type=checkbox]').forEach(e=>e.click())}"""); await pg.wait_for_timeout(300)
    H = "()=>[...document.querySelectorAll('main input,main select')].map(e=>[e.type,e.type==='select-one'?e.selectedIndex:e.value,e.checked||false])"; S = r"()=>(document.querySelector('main').innerText.match(/\d+(?:[.,]\d+)?/g)||[]).map(x=>x.replace(',','.'))"
    h0 = await pg.evaluate(H); s0 = await pg.evaluate(S); jonli = set()
    for _ in range(5):  # til almashmasdan ham o'zgaradigan (vaqt o'tishi bilan sanaladigan) sonlar o'rni
        await pg.wait_for_timeout(260); s1 = await pg.evaluate(S); jonli |= {i for i, (a, b) in enumerate(zip(s0, s1)) if a != b}
    for til in ('ru', 'en', 'uz'):
        await pg.click(f'.lang-switch [data-lang={til}]'); await pg.wait_for_function(f"F8I.lang==='{til}'"); await pg.wait_for_timeout(450)
        K1 = set(await pg.evaluate('()=>[...window.__KT]')); h = await pg.evaluate(H); son = await pg.evaluate(S); ar = await pg.evaluate(f"__aralash('{til}')"); tq = await pg.evaluate(QOLGAN)
        await pg.evaluate("()=>document.querySelectorAll('main input[type=range]').forEach(e=>{const v=e.value;e.value=e.min;e.dispatchEvent(new Event('input',{bubbles:true}));e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))})"); await pg.wait_for_timeout(250)
        kt = sorted(await pg.evaluate('()=>[...window.__KT]')); ky = [x for x in kt if yomon(x, til)]; eski = await pg.evaluate('()=>window.__KTold||0'); qol = lambda X: {re.sub(r'[-−]?\d[\d.,\s\u202f\u00a0]*', '#', x) for x in X}; kech = sorted(x for x in qol(kt) - qol(K1) - qol(await pg.evaluate('()=>window.__KToldT||[]')) if re.search(r'[^\W\d_]{2,}|# ?[^\W\d_]', x));   kam = bool(await pg.evaluate('()=>(window.__KToldT||[]).some(x=>/[^\\W\\d_]{2,}|\\d ?[^\\W\\d_]/u.test(x)||/[а-яё]/i.test(x))')) and not kt; tan = await pg.evaluate("()=>[document.querySelectorAll('.lang-switch').length,document.querySelectorAll('main .lang-switch,main [data-lang]').length,document.documentElement.lang,(document.querySelector('main h1')||{}).textContent]")
        farq = [(a, b) for a, b in zip(h0, h) if a != b][:3]; T = lambda X: sorted(x for i, x in enumerate(X) if i not in jonli); sf = [] if len(son) == len(s0) and T(son) == T(s0) else [x for x in T(son) if x not in s0][:4] + [x for x in T(s0) if x not in son][:4] + [len(son) - len(s0)]
        ok = h == h0 and not ar and not tq and not ky and not kam and not kech and tan[0] == 1 and tan[1] == 0 and not pg.xato and not sf and tan[2].startswith(til)
        s.yoz(f'MODEL-{k}-{til}', 'model.html', til, f'«{k}» sahnasi: til {til.upper()} ga almashtiriladi', 'sozlama va sonlar o‘zgarmaydi, matn va Canvas yozuvi shu tilda, tanlagich bitta', f'{len(h)} boshqaruv, {len(son)} son ({len(jonli)} tasi jonli), {len(kt)} Canvas matni (oldin {eski}); sozlama farqi {farq}; son farqi {sf}; aralash {ar[:3]}; tarjimasiz {tq[:3]}; Canvas {ky[:4]}; til bilan yangilanmagan {kech[:4]}; tanlagich {tan[:3]}; konsol {pg.xato[:2]}', ok, hash='sahna=' + k)
    await cx.close()
if __name__ == '__main__':
    s = Sinov('model-til', ISH); X = [k for k in HAMMA if not TAN or k in TAN or (TAN == ['qolgan'] and k not in SAHNA)]; [s.qosh(sahna, k) for k in X]; print(len(X), 'sahna'); s.yur()
