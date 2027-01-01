# -*- coding: utf-8 -*-
"""Mavzu sahifalaridagi ko'rgazma, grafik, surgich va tugmalar: har surgich 15 qiymatda, har tugma va tanlov bosiladi. Ichki laboratoriya (.nl) alohida: lab_xabar.py.
So'ralgan har satrning RU/EN tarjimasi bor-yo'qligi F8I.missing orqali sanaladi. Ishlatish: python interaktiv_til.py [ish] <mavzu yoki sahifa nomi bo'lagi ...>"""
import glob, re, sys
from yadro import *
JS = r"""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),ev=(e,t)=>e.dispatchEvent(new Event(t,{bubbles:true})),X=new Map();let joy='ochilish',n=0;
 const ol=()=>{for(const m of (()=>{const q=window.__Q||(window.__Q=['ru','en'].map(l=>Object.values(F8LUGAT.sahifa[l]||{}).concat(Object.values(F8LUGAT.ui[l]||{})).join('\u0001').replace(/&nbsp;/g,'\u00a0').replace(/&amp;/g,'&').replace(/[’‘]/g,"'")).join('\u0001'));return[...F8I.missing].filter(x=>!q.includes(x.trim().replace(/[’‘]/g,"'")))})())X.has(m)||X.set(m,joy);F8I.missing.clear()};document.querySelectorAll('main details').forEach(d=>{d.open=true});ol();
 const S=[...document.querySelectorAll('main input[type=range]')].filter(e=>!e.closest('.nl,.f8-player,.mustaqil[hidden]'));
 for(const e of S){const b=e.value;for(const f of [0,.05,.1,.2,.25,.3,.4,.5,.6,.7,.75,.8,.9,.95,1]){const st=+e.step||1;e.value=+e.min+Math.round((e.max-e.min)*f/st)*st;joy='surgich '+(e.getAttribute('aria-label')||e.id||e.className)+'='+e.value;ev(e,'input');ev(e,'change');n++}await w(20);ol();e.value=b;ev(e,'input');ev(e,'change')}
 // ikki surgich birga: chekka qiymatlar
 for(const e of S)for(const g of S)if(e!==g&&e.closest('section')===g.closest('section'))for(const [p,q] of [[1,1],[1,0],[0,1],[0,0]]){e.value=p?e.max:e.min;g.value=q?g.max:g.min;joy='ikki surgich';ev(e,'input');ev(g,'input');n++}await w(20);ol();
 for(const e of document.querySelectorAll('main select'))if(!e.closest('.nl,.f8-player'))for(const o of e.options){e.value=o.value;joy='tanlov';ev(e,'change');n++;await w(4);ol()}
 for(const b of [...document.querySelectorAll('main button')])if(!b.disabled&&!b.closest('.nl,.f8-player,[hidden]')&&!b.matches('[data-f8-listen],[data-wipe],[data-csv],[data-fs]')&&!/yuklab|скачать|csv/i.test(b.textContent)){joy='tugma '+b.textContent.trim().slice(0,40);try{b.click()}catch(e){}n++;await w(6);ol()}
 for(const r of document.querySelectorAll('main input[type=radio]'))if(!r.closest('.nl')){joy='tanlov savoli';r.click();n++}await w(100);ol();
 return{x:[...X].map(([t,j])=>[j,t]),n,s:S.length}}"""
async def bet(s, m, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{m}.html?lang={til}', "window.F8I&&document.documentElement.classList.contains('f8-ready')"); await pg.wait_for_timeout(500); r = await pg.evaluate(JS); x = [y for y in r['x'] if y[1].strip()]
    s.T += [(m, til, *y) for y in x]; s.yoz(f'KORGAZMA-TIL-{m}-{til}', f'{m}.html', til, 'Hamma surgich 15 qiymatda, tugma va tanlovlar bosiladi', 'so‘ralgan hamma satr tarjimasi bor', f"{r['s']} surgich, {r['n']} harakat; tarjimasiz {len(x)}: " + ' | '.join(t for _, t in x)[:380], not x, rejim='ko‘rgazma va grafiklar'); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; ISH = int(A.pop(0)) if A and A[0].isdigit() else 4; s = Sinov('interaktiv-til', ISH, ['--disable-3d-apis']); s.T = []
    for f in sorted(glob.glob(ILDIZ + '/mavzu-*.html')):
        b = os.path.basename(f)[:-5]
        if re.fullmatch(r'mavzu-\d-\d+', b) and (not A or any(a in b + '.' for a in A)): [s.qosh(bet, b, t) for t in ('ru', 'en')]
    s.yur(); json.dump(s.T, open(CHIQISH + '/interaktiv-til-royxat.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len({(m, t) for m, l, j, t in s.T if l == 'ru'}), 'satr')
