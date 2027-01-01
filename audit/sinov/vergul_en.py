# -*- coding: utf-8 -*-
"""Inglizcha sahifalarda o'nli vergul qolgan ko'rinadigan yozuvlar: matn, formula, grafik (SVG) va ochilgan laboratoriya.
Minglik ajratgich (12,500), ruscha/o'zbekcha matn va suratning asl fayl nomi (translate="no") hisobga olinmaydi. Ishlatish: python vergul_en.py [ish] [sahifa nomidan bo'lak ...]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
YIG = r"""()=>{const re=/\d,\d/,ming=(s,e)=>e&&!e.closest('[data-i]')&&!e.closest('#lab')&&!e.closest('.katex')?s:s.replace(/(?<![\d.,])[1-9]\d{0,2}(?:,\d{3})+(?![\d,])/g,''),X=[];
const kor=e=>{if(!e||e.closest('script,style,noscript,template,[hidden]'))return 0;const b=e.getBoundingClientRect();return b.width>0&&b.height>0&&getComputedStyle(e).visibility!=='hidden'};
const lab=document.querySelector('#lab');
for(const k of document.querySelectorAll('.katex-html')){const t=k.textContent;if(re.test(ming(t,k))&&kor(k))X.push(['formula',t.slice(0,60)])}
const W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=W.nextNode()){const p=n.parentElement,t=n.textContent;if(!re.test(t)||!p||p.closest('.katex,[translate="no"]')||!re.test(ming(t,p))||!kor(p))continue;X.push([lab&&lab.contains(p)?'laboratoriya':p.closest('svg')?'grafik':p.closest('table')?'jadval':'matn',t.trim().slice(0,60),p.closest('[data-i]')?1:0])}
return X}"""
OCH = r"""async()=>{const re=/\d,\d/,ming=s=>s.replace(/(?<![\d.,])[1-9]\d{0,2}(?:,\d{3})+(?![\d,])/g,''),X=[],k=()=>new Promise(r=>setTimeout(r,45));let n=0;
for(const q of __ms.tp.M){if(!(__ms.ochiq&&__ms.ochiq.id===q.id))document.querySelector(`[data-och="${q.id}"]`).click();await k();const e=document.querySelector(`article#${CSS.escape(q.id)}`);if(!e||!e.classList.contains('och'))continue;n++;
const W=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let z;while(z=W.nextNode())if(re.test(ming(z.textContent))&&!z.parentElement.closest('script,style'))X.push(['topshiriq',q.id+': '+z.textContent.trim().slice(0,60),0]);
for(const f of e.querySelectorAll('.katex-html'))if(re.test(ming(f.textContent)))X.push(['topshiriq',q.id+': '+f.textContent.slice(0,60),0])}return[n,__ms.tp.M.length,X]}"""
SAHNASIZ = "HTMLCanvasElement.prototype.getContext=(f=>function(t){return /webgl/i.test(t)?null:f.apply(this,arguments)})(HTMLCanvasElement.prototype.getContext)"
async def bet(s, b):
    top = re.match(r'(mashq|masala)-', b); cx = await s.kontekst(skriptlar=(SAHNASIZ,) if top else ()); pg = await s.sahifa(cx, f'{b}?lang=en', '!!window.__ms' if top else 'document.documentElement.classList.contains("f8-ready")'); await pg.evaluate("()=>document.querySelectorAll('details').forEach(d=>d.open=true)"); rejim, qadam = 'sahifa', 'Inglizcha sahifa ochiladi'
    if re.match(r'(mavzu-\d+-\d+|lab-\d+-\d+)\.html$', b):
        mv = b.startswith('mavzu'); await pg.evaluate("t=>{const e=document.querySelector(t);e&&e.scrollIntoView()}", '#lab' if mv else '.v3')
        await pg.wait_for_function('!!(window.__lab||window.__namuna)' if mv else '!!document.querySelector(".v3 canvas,.v3-on")', timeout=20000); await pg.wait_for_timeout(900); rejim, qadam = 'laboratoriya ochiq', 'Inglizcha sahifa va laboratoriyasi ochiladi'
    X = await pg.evaluate(YIG); D = {}
    if top: n, m, T = await pg.evaluate(OCH); X += T; assert n == m, f'{n}/{m} topshiriq ochildi'; rejim, qadam = 'topshiriqlar ochiq', f'Inglizcha sahifa, so‘ng {m} topshiriqning hammasi ochiladi'
    for k, t, *z in X: D.setdefault(k, []).append(t)
    s.yoz(f'VERGUL-{b[:-5]}-en', b, 'en', qadam + ', ko‘ringan sonlar o‘qiladi', 'O‘nli belgi — nuqta', '; '.join(f"{k} {len(v)} ta ({', '.join(v[:4])})" for k, v in sorted(D.items())) or 'vergulli son yo‘q', not X, rejim=rejim, sharh=json.dumps(X, ensure_ascii=False)); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; s = Sinov('vergul-en', int(A[0]) if A and A[0].isdigit() else 5); F = [x for x in A if not x.isdigit()]
    for f in sorted(glob.glob(ILD + '/js/til/*.js')):
        b = os.path.basename(f)[:-3] + '.html'
        if os.path.exists(f'{ILD}/{b}') and (not F or any(b.startswith(x) if x.endswith('.') else x in b for x in F)): s.qosh(bet, b)
    s.yur()
