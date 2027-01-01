# -*- coding: utf-8 -*-
"""Mavzu ichidagi laboratoriyada sondan keyingi birliklar tanlangan tildami: namoyish qadamlari, hamma variant, surgichlarning eng kichik/o'rta/eng katta qiymati, tajriba boshi va oxiri.
   python lab_birlik.py <til> <parallel> [5-7 ...]"""
from yol import BAZA, ILDIZ, NATIJA
import asyncio, sys, os, glob, json, re, time, collections
from playwright.async_api import async_playwright
B = BAZA; R = ILDIZ; CH = NATIJA; til = sys.argv[1]; P = int(sys.argv[2]); F = sys.argv[3:]
M = F or sorted({x.group(1) for f in glob.glob(R + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))}, key=lambda x: tuple(map(int, x.split('-'))))
YIG = r"""async()=>{const nl=document.querySelector('.nl'),T=new Set(),tk=(t=0)=>new Promise(r=>setTimeout(r,t)),n=x=>nl.querySelector(x);
 const ol=()=>{const w=document.createTreeWalker(nl,NodeFilter.SHOW_TEXT);let x;while(x=w.nextNode()){if(x.parentElement.closest('.katex-mathml,annotation,script,style'))continue;const s=x.nodeValue.trim();if(s)T.add(s)}nl.querySelectorAll('[aria-label],[title],[placeholder]').forEach(e=>['aria-label','title','placeholder'].forEach(a=>e.getAttribute(a)&&T.add(e.getAttribute(a))))};
 const TF=()=>nl.querySelectorAll('[data-f]').forEach(e=>{if(e.value)return;e.value='sinov';['input','change'].forEach(h=>e.dispatchEvent(new Event(h,{bubbles:true})))});let bor=0,yur=0;const W=window.__lab||window.__namuna;ol();for(let i=0;i<(W.Q||1)-1;i++){const k=n('[data-a=keyin]');if(k)k.click();await tk(20);ol()}const m=n('[data-b="1"]');if(m&&!m.disabled)m.click();await tk(20);ol();
 if(window.__lab){const L=W.L,oz=W.oz;for(const v of L.variant){for(const q of [0,.5,1]){n('[data-a=qayta]').click();oz.ornat({v:v.id});await tk();for(const s of L.son){const e=n(`[data-s="${s.k}"]`);if(!e)continue;e.value=s.min+Math.round((s.max-s.min)*q/s.qadam)*s.qadam;e.dispatchEvent(new Event('input',{bubbles:true}))}await tk(10);ol();TF();n('[data-a=bosh]').click();await tk();bor++;if(oz.holat!=='tayyor')yur++;oz.qadam(L.tmax*.4);await tk(10);ol();oz.qadam(L.tmax);await tk(30);ol();if(oz.holat==='ishlayapti')n('[data-a=bosh]').click()}}}
 nl.querySelectorAll('[data-q]').forEach(e=>{e.value='7'});const q=n('.nl-qayd button');if(q)q.click();await tk(30);ol();return{T:[...T],bor,yur}}"""
# LED birlik emas: yorug'lik diodli chiroqning uch tildagi nomi
RU = re.compile(r'(?:(?<=[\d⁰-⁹²³] )|(?<=[\d⁰-⁹²³]\u202f)|(?<=[\d⁰-⁹²³]\u00a0)|(?<=, )|(?<=\()|(?<=/))(?!LED\b)(?:[a-zA-ZμΩ]{1,4}[²³]?(?:[·/][a-zA-ZμΩ°]{1,4}[²³]?)*)(?=$|[\s,.;:)!?])')
TAQIQ = {'ru': lambda u: True, 'en': lambda u: u in ('sm', 'mkm', 'Om', 'kOm', 'soat', 'kun', 'yil', 'daq', 'sek', 'ta', 'marta', 'dona', 'so‘m', 'gradus')}[til]
async def main():
    t0 = time.time(); K = asyncio.Queue(); [K.put_nowait(m) for m in M]; Q = []; C = collections.defaultdict(list); BY = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-3d-apis'])
        async def ish():
            while not K.empty():
                m = K.get_nowait(); c = await b.new_context(viewport={'width': 1366, 'height': 768}, reduced_motion='reduce'); await c.route(re.compile(r'\.(mp3|webp|jpg|png)'), lambda r: r.abort()); g = await c.new_page(); h = 'BLOCKED'; X = []
                try:
                    await g.goto(f'{B}mavzu-{m}.html?lang={til}', wait_until='domcontentloaded'); await g.wait_for_function('()=>window.__lab||window.__namuna', timeout=30000); await g.wait_for_timeout(300); Z = await asyncio.wait_for(g.evaluate(YIG), 60); T = Z['T']; BY[m] = (Z['yur'], Z['bor'])
                    for s in T:
                        for u in RU.findall(s):
                            if TAQIQ(u) and not re.fullmatch(r'[A-Z]\d?|[a-z]', u) or (til == 'ru' and re.search(r'\d[ \u202f\u00a0]' + re.escape(u) + r'(?![A-Za-z])', s) and TAQIQ(u)): X.append((u, s[:90])); C[u].append((m, s[:90]))
                        if (z := re.search(r'(?<![A-Za-zʻ‘’])(li|va|ta|dan|ga|sm|yoki|har|eng|dona|marta|soat|kun|yil|bir|ikki|uch|kam|ko‘p|past|issiq|sovuq)(?![A-Za-zʻ‘’])', s)): X.append((z[1], s[:90])); C['so‘z ' + z[1]].append((m, s[:90]))
                        if til == 'en' and re.search(r'\d,\d(?!\d\d)', s): X.append(('vergul', s[:90])); C['vergul'].append((m, s[:90]))
                        if til == 'en' and re.search('[А-Яа-яЁё]', s): X.append(('кирил', s[:90])); C['кирил'].append((m, s[:90]))
                    if Z['yur'] < Z['bor']: X.append(('tajriba boshlanmadi', f"{Z['yur']}/{Z['bor']}")); C['boshlanmadi'].append((m, f"{Z['yur']}/{Z['bor']}"))
                    h = 'FAIL' if X else 'PASS'
                except Exception as e: X = [str(e)[:200]]
                Q.append({'id': f'LABBIR-{m}-{til}', 'sahifa': f'mavzu-{m}.html', 'til': til, 'qadam': f'Ichki laboratoriyaning hamma holatidagi birliklar o‘qiladi (boshlangan tajriba {BY.get(m, (0, 0))[0]}/{BY.get(m, (0, 0))[1]})', 'kutilgan': 'birliklar tanlangan tilda', 'olingan': str(X[:6]) if X else 'toza', 'holat': h}); await c.close()
        await asyncio.gather(*[ish() for _ in range(P)]); await b.close()
    os.makedirs(CH, exist_ok=True); json.dump(Q, open(f'{CH}/lab-birlik-{til}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('lab-birlik', til, {h: sum(x['holat'] == h for x in Q) for h in ('PASS', 'FAIL', 'BLOCKED')}, round(time.time() - t0, 1), 's'); [print('  ', u, len(v), v[0], v[-1][0]) for u, v in sorted(C.items(), key=lambda x: -len(x[1]))]; [print('  BLOCKED', x['id'], x['olingan']) for x in Q if x['holat'] == 'BLOCKED']
asyncio.run(main())
