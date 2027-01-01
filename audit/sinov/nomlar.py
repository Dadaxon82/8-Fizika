# -*- coding: utf-8 -*-
"""Ekran o'quvchisi uchun nomlar: ko'rinadigan har bir tugma, havola, maydon, Canvas va rasm nomga egami; html[lang], sarlavha tartibi, takror id.
Lug'ati ulangan (js/til/) sahifalar uch tilda, qolganlari o'zbekcha. Ishlatish: python nomlar.py [ish]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
JS = r"""()=>{document.querySelectorAll('details').forEach(d=>d.open=true);const kor=e=>{const b=e.getBoundingClientRect();if(b.width<1||b.height<1)return false;for(let q=e;q;q=q.parentElement){const s=getComputedStyle(q);if(s.display==='none'||s.visibility==='hidden')return false}return true},T=s=>(s||'').replace(/\s+/g,' ').trim();
 const nom=e=>{const i=e.getAttribute('aria-labelledby');return T(e.getAttribute('aria-label'))||(i&&T(i.split(/\s+/).map(k=>(document.getElementById(k)||{}).textContent||'').join(' ')))||(e.labels&&T([...e.labels].map(l=>l.textContent).join(' ')))||T(e.alt)||T(e.textContent)||T([...e.querySelectorAll('img[alt],svg title,[aria-label]')].map(x=>x.alt||x.getAttribute('aria-label')||x.textContent).join(' '))||T(e.title)||T(e.placeholder)||(/button|submit|reset/.test(e.type)?T(e.value):'')};
 const X=[...document.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,[role=button],[role=img],canvas,iframe,[tabindex="0"]')].filter(e=>kor(e)&&!e.closest('[aria-hidden=true]')),q=X.filter(e=>!nom(e)).map(e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/)[0]:'')+(e.name?`[${e.name}]`:''));
 const c={};document.querySelectorAll('[id]').forEach(e=>c[e.id]=(c[e.id]||0)+1);const h=[...document.querySelectorAll('h1,h2,h3,h4')].filter(kor).map(e=>+e.tagName[1]);
 return{n:X.length,q:q.slice(0,8),ns:q.length,img:[...document.images].filter(e=>!e.hasAttribute('alt')).length,id:Object.keys(c).filter(k=>c[k]>1),lang:document.documentElement.lang,h1:h.filter(x=>x===1).length,sak:h.some((x,i)=>i&&x-h[i-1]>1),tab:document.querySelectorAll('[tabindex]:not([tabindex="0"]):not([tabindex="-1"])').length}}"""
async def bet(s, b, til, uch):
    r = re.match(r'(mavzu|mashq|masala)-\d+-\d+\.html$', b); cx = await s.kontekst(skriptlar=()); pg = await cx.new_page(); await pg.goto(BAZA + f'{b}?lang={til}', wait_until='load', timeout=60000); await pg.wait_for_function({'mavzu': '!!window.__lab||!!window.__namuna', 'mashq': '!!window.__ms', 'masala': '!!window.__ms'}[r[1]] if r else 'document.readyState==="complete"', timeout=30000); await pg.evaluate('window.F8I&&F8I.ready'); await pg.wait_for_timeout(150); o = await pg.evaluate(JS)
    s.yoz(f'NOM-{b[:-5]}-{til}', b, til, 'Ko‘rinadigan boshqaruvlar, rasm va Canvas nomlari, takror id, html[lang]', 'har birining nomi bor, id takrorlanmaydi, html[lang] tanlangan tilga teng, bitta h1', f"{o['n']} element, nomsiz {o['ns']}: {o['q']}; alt yo‘q {o['img']}; takror id {o['id']}; lang {o['lang']}; h1 {o['h1']}; daraja sakrashi {o['sak']}; musbat tabindex {o['tab']}", o['ns'] == 0 and o['img'] == 0 and not o['id'] and o['lang'] in ((til,) if uch and til != 'uz' else ('uz', 'uz-Latn')) and o['h1'] == 1 and o['tab'] == 0, rejim='ekran o‘quvchisi nomlari'); await cx.close()
if __name__ == '__main__':
    F = [x for x in os.environ.get('F8_FAQAT', '').split(',') if x]
    s = Sinov('nomlar', int(sys.argv[1]) if len(sys.argv) > 1 else 8, ['--disable-3d-apis'])
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f)
        if b.startswith('namuna-') or (F and not any(x == b[:-5] for x in F)): continue
        uch = 'js/til/' in open(f, encoding='utf-8').read(); [s.qosh(bet, b, t, uch) for t in (('uz', 'ru', 'en') if uch else ('uz',))]
    s.yur()
