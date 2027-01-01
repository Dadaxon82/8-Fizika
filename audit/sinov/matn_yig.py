# -*- coding: utf-8 -*-
"""51 mavzu × 3 til: nazariya bayoni xatboshilari ([data-v]) matnini sahifaning o'zidan yig'adi (3D va ovoz fayllari yuklanmaydi).
Ishlatish: python matn_yig.py <qoldiq>/<bo'luvchi> <chiqish.json>"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, glob, json, os, re, sys
from playwright.async_api import async_playwright
QO, BO = map(int, sys.argv[1].split('/')); OUT = sys.argv[2]; B = BAZA
FAQAT = sys.argv[3].split(',') if len(sys.argv) > 3 else None
P = sorted({x.group(1) for f in glob.glob(ILDIZ + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))}, key=lambda x: tuple(map(int, x.split('-'))))
JS = r"""async () => { const $$=(s,r)=>[...r.querySelectorAll(s)], P=F8V.player, log=[];
  $$('details',document).forEach(d=>{ if(!d.open){ d.dataset.yop='1'; d.open=true; } }); document.documentElement.style.scrollBehavior='auto'; Element.prototype.scrollIntoView=function(){};
  P.speak=(id,t)=>{ log.push([id,t]); return new Promise(()=>{}); }; P.collect(); const B=P.blocks; P.state='playing'; let oqilmaydi=0;
  return await (async()=>{ const o=[]; for(let i=0;i<B.length;i++){ const el=B[i], n=log.length, Y=[]; for(let q=el;q&&q!==document.body;q=q.parentElement) { if(q.hidden){ q.hidden=false; Y.push([q,0]); } if(getComputedStyle(q).display==='none'){ Y.push([q,q.style.display||' ']); q.style.display='block'; } } if(P.readable(el)) P.jump(i); else oqilmaydi++; const yash=Y.length>0; Y.forEach(([q,d])=>{ if(d===0) q.hidden=true; else q.style.display=d.trim(); }); const x=log.length>n&&log[log.length-1][0]===el.dataset.v?log[log.length-1][1]:null;
    const s=el.closest('.doc-sec,section'), h=s&&s.querySelector('h2'), d=el.closest('details[data-yop]'); let hm=''; if(h){const c=h.cloneNode(true);const k=c.querySelector('.num');if(k)k.remove();hm=c.textContent.replace(/\s+/g,' ').trim()}
    o.push({n:i+1,id:el.dataset.v,tag:el.tagName.toLowerCase(),bolim:s?(s.id||(s.querySelector('[id]')||{}).id||''):'',sarlavha:hm,yopiq:!!(d&&!el.closest('summary')),yashirin:yash,matn:x}); } P.stop(); return o; })(); }"""
async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chromium', headless=True); cx = await b.new_context(service_workers='block')
        await cx.route(re.compile(r'(/vendor/three/|/js/lab/|/js/namuna/|/js/ovoz/|\.mp3|\.glb|\.png|\.jpg|\.webp)'), lambda r: r.abort())
        async def bir(m, til):
            pg = await cx.new_page()
            for u in (1, 2, 3):
                try: await pg.goto(f'{B}mavzu-{m}.html?lang={til}', wait_until='domcontentloaded', timeout=30000); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")&&!!window.F8I', timeout=40000); await pg.evaluate('F8I.ready'); await pg.wait_for_timeout(250); break
                except Exception as e:
                    if u == 3: raise
            R[f'{m}|{til}'] = {'til': await pg.evaluate('F8I.lang'), 'b': await pg.evaluate(JS)}; await pg.close()
        q = asyncio.Queue(); [q.put_nowait((m, t)) for i, m in enumerate(P) if i % BO == QO and (not FAQAT or m in FAQAT) for t in ('uz', 'ru', 'en')]
        async def w():
            while not q.empty(): await bir(*q.get_nowait())
        await asyncio.gather(*[w() for _ in range(3)]); await b.close()
    json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False); print(QO, len(R), sum(len(x['b']) for x in R.values()), {k for k, x in R.items() if x['til'] != k.split('|')[1]})
asyncio.run(main())
