# -*- coding: utf-8 -*-
"""Sichqoncha ustiga borganda yozuv o'qiladimi (WCAG 2.1 AA). Har testli sahifada bitta variantga, yetti xil sahifada esa har xil havola, tugma, variant va sarlavhaga haqiqiy sichqoncha olib boriladi;
rangi o'zgargan yozuvning kontrasti o'lchanadi. Telefonda variant barmoq bilan bosiladi.
Ishlatish: python ustida.py [test|tur]   (F8_ILDIZ, F8_BAZA, F8_CHIQISH)"""
import glob, re
from yadro import *
from korinish import nisbat
ILD = ILDIZ; QISM = [x for x in sys.argv[1:] if x in ('test', 'tur')] or ['test', 'tur']
XIL = 'index.html bob-1.html mavzu-1-1.html mashq-1-1.html masala-1-1.html lab-3-2.html qoshimcha-1-1.html'.split()
VARIANT = r"""()=>{const e=[...document.querySelectorAll('.quiz label')].find(e=>{const b=e.getBoundingClientRect();return b.width>30&&b.height>10});if(!e)return null;e.id=e.id||'f8v';e.scrollIntoView({block:'center',behavior:'instant'});return'#'+e.id}"""
NISBAT = r"""s=>{const e=document.querySelector(s),R=x=>x.match(/[\d.]+/g).map(Number),l=c=>{const q=c.slice(0,3).map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*q[0]+.7152*q[1]+.0722*q[2]};let f=e,b;while(f&&((b=R(getComputedStyle(f).backgroundColor)).length>3&&b[3]<1))f=f.parentElement;const c=getComputedStyle(e).color,a=l(R(c)),d=l(b||[255,255,255]);return[e.matches(':hover'),+((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(1),c,`rgb(${b})`]}"""
TAYYOR = r"""()=>{document.querySelectorAll('details').forEach(d=>d.open=true);document.querySelectorAll('.reveal,[data-reveal]').forEach(e=>e.classList.add('in','visible'));const s=document.createElement('style');s.textContent='*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}[data-qora],[data-qora] *{-webkit-text-fill-color:transparent!important;text-shadow:none!important}';document.head.append(s);
 const M=new Map();for(const e of document.querySelectorAll('a,button,label,summary,[role=tab],tr,.card')){if(!e.checkVisibility()||e.disabled||e.closest('.skip-link,[aria-disabled=true]'))continue;const b=e.getBoundingClientRect();if(b.width<8||b.height<8||e.textContent.trim().length<2)continue;const p=e.parentElement,k=e.tagName.toLowerCase()+[...e.classList].sort().map(x=>'.'+x).join('')+(e.getAttribute('aria-selected')||e.getAttribute('aria-pressed')||'')+' < '+p.tagName.toLowerCase()+[...p.classList].slice(0,2).map(x=>'.'+x).join('')+(e.closest('footer')?' footer':e.closest('header')?' header':'');if(!M.has(k))M.set(k,e)}
 window.__B=e=>{const o=[],q=x=>{const c=getComputedStyle(x);o.push(c.color,c.backgroundColor,c.backgroundImage,c.opacity,c.filter,c.webkitTextFillColor)};let a=e;for(let i=0;a&&i<4;i++,a=a.parentElement)q(a);[...e.querySelectorAll('*')].slice(0,12).forEach(q);return o.join('|')};window.__U=[...M.entries()];return __U.map(x=>x[0])}"""
BOLAK = r"""const B=(e,f)=>{const w=document.createTreeWalker(e,4),r=document.createRange(),o=[];let n;while((n=w.nextNode())&&o.length<3){const t=n.data.trim(),q=n.parentElement;if(t.length<2||q.closest('svg,.katex-mathml,script,style')||!q.checkVisibility())continue;r.selectNodeContents(n);const b=[...r.getClientRects()].find(b=>b.width>3&&b.height>5&&b.left>=0&&b.right<=innerWidth&&b.top>=0&&b.bottom<=innerHeight);if(b){const z=f(t,q,b,o.length);z&&o.push(z)}}return o};"""
JOY = "i=>{" + BOLAK + r"""const e=__U[i][1];if(!e.checkVisibility())return null;e.scrollIntoView({block:'center'});window.__E=__B(e);return B(e,(t,q,b)=>[b.x,b.y,b.width,b.height])[0]||null}"""
OL = "i=>{" + BOLAK + r"""const e=__U[i][1],h=e.matches(':hover');if(!h||__B(e)===__E)return[h,[]];const o=B(e,(t,q,b,i)=>{const s=getComputedStyle(q),f=s.webkitTextFillColor,c=(f==='rgba(0, 0, 0, 0)'?s.color:f).match(/[\d.]+/g).map(Number),p=parseFloat(s.fontSize);return[String(i),t.slice(0,26),[c[0],c[1],c[2],c.length>3?c[3]:1],[b.x,b.y,b.width,b.height],p>=24||(p>=18.66&&+s.fontWeight>=700)?1:0]});e.setAttribute('data-qora','');return[h,o]}"""
async def test(s, sah):
    """Ranglar faqat css ga bog'liq: tezlik uchun rasm, ovoz va model yuklanmaydi."""
    cx = await s.kontekst(skriptlar=()); await cx.route(re.compile(r'\.(webp|jpe?g|png|glb|mp3|hdr|bin)(\?|$)'), lambda r: r.abort()); pg = await cx.new_page(); await pg.goto(BAZA + sah, wait_until='domcontentloaded', timeout=45000); await pg.wait_for_function("document.readyState!=='loading'&&!!document.querySelector('.quiz label')"); v = await pg.evaluate(VARIANT); await pg.wait_for_timeout(200)
    await pg.hover(v, force=True); await pg.wait_for_timeout(250); h, n, c, f = await pg.evaluate(NISBAT, v); await cx.close()
    s.yoz(f'USTI-test-{sah[:-5]}', sah, 'uz', 'Kunduzgi ko‘rinishda test varianti ustiga sichqoncha olib boriladi', 'yozuv kontrasti ≥ 4,5:1', f'{n}:1, yozuv {c}, fon {f}' + ('' if h else '; sichqoncha ustiga bormadi'), h and n >= 4.5)
async def telefon(s):
    cx = await s.kontekst(390, 844, skriptlar=(), has_touch=True, is_mobile=True, device_scale_factor=2); pg = await s.sahifa(cx, 'mavzu-1-1.html'); v = await pg.evaluate(VARIANT); await pg.wait_for_timeout(300); await pg.tap(v); await pg.wait_for_timeout(300); h, n, c, f = await pg.evaluate(NISBAT, v); await cx.close()
    s.yoz('USTI-telefon', 'mavzu-1-1.html', 'uz', 'Telefon o‘lchamida test varianti barmoq bilan bosiladi', 'bosilgan variant yozuvining kontrasti ≥ 4,5:1', f'{n}:1, yozuv {c}, fon {f}, bosilgandan keyin «ustida» holati: {"qoladi" if h else "qolmaydi"}', n >= 4.5, qurilma='390×844')
async def tur(s, sah, til, rang):
    cx = await s.kontekst(rang=rang, skriptlar=()); pg = await s.sahifa(cx, f'{sah}?lang={til}'); await pg.wait_for_timeout(600); K = await pg.evaluate(TAYYOR); ust = n = 0; past = {}
    for i, k in enumerate(K):
        await pg.mouse.move(1, 1); j = await pg.evaluate(JOY, i)
        if not j: continue
        await pg.mouse.move(j[0] + min(j[2] / 2, 30), j[1] + j[3] / 2); await pg.wait_for_timeout(40); h, o = await pg.evaluate(OL, i); ust += h
        if o: q = {}; n += nisbat(await pg.screenshot(scale='css'), o, q); past |= {k: z for z in q.values()}
        await pg.evaluate("i=>__U[i][1].removeAttribute('data-qora')", i)
    await cx.close(); s.yoz(f'USTI-{sah[:-5]}-{til}-{rang}', sah, til, 'Sahifadagi har xil havola, tugma, test varianti, jadval qatori va sarlavha ustiga sichqoncha olib boriladi; rangi o‘zgargan yozuv ostidagi piksellar o‘lchanadi', 'oddiy matn ≥ 4,5:1, yirik matn ≥ 3:1', f'{len(K)} xil element, {ust} tasining ustiga borildi, rangi o‘zgargan {n} yozuv o‘lchandi, past {len(past)}: {list(past.items())[:4]}', ust >= len(K) * .7 and not past, rang=rang)
if __name__ == '__main__':
    s = Sinov('ustida' + ('' if len(QISM) > 1 else '-' + QISM[0]), 4)
    if 'test' in QISM: [s.qosh(test, os.path.basename(f)) for f in sorted(glob.glob(ILD + '/*.html')) if 'class="quiz' in open(f, encoding='utf-8').read()]; s.qosh(telefon)
    if 'tur' in QISM: [s.qosh(tur, p, 'uz', r) for p in XIL for r in ('light', 'dark')]; [s.qosh(tur, 'mavzu-1-1.html', t, 'light') for t in ('ru', 'en')]
    s.yur()
