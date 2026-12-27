# -*- coding: utf-8 -*-
"""Ko'rinish va qulaylik: 390×844, 1366×768, kunduzgi/tungi, 200 % kattalashtirish; siljish, qirqilgan yozuv, kontrast (WCAG 2.1 AA), til tugmalari o'lchami, klaviatura va fokus."""
import io, sys
import numpy as np
from PIL import Image
from yadro import *
SAH = {'index.html': '', 'bob-1.html': '', 'mavzu-1-1.html': '!!window.__lab', 'mashq-1-1.html': '!!window.__ms', 'masala-1-1.html': '!!window.__ms', 'lab-3-2.html': ''}
OLCH = r"""()=>{
 const W=document.documentElement.clientWidth,kor=e=>{const b=e.getBoundingClientRect();if(b.width<1||b.height<1)return false;for(let q=e;q;q=q.parentElement){const s=getComputedStyle(q);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.05)return false}return true};
 const nom=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'');
 // 1) gorizontal siljish
 const sx=document.scrollingElement.scrollWidth-W;
 // 2) qirqilgan yozuv
 const qir=[...document.querySelectorAll('button,a,.chip,h1,h2,h3,h4,label,th,summary,legend,.btn')].filter(e=>kor(e)&&!e.closest('.sr-only,.visually-hidden')&&/hidden|clip/.test(getComputedStyle(e).overflowX)&&e.scrollWidth>e.clientWidth+2&&(e.textContent||'').trim()).map(e=>nom(e)+' «'+e.textContent.trim().slice(0,30)+'»');
 // 4) til tugmalari
 const tb=[...document.querySelectorAll('.lang-switch button')].map(e=>{const b=e.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,el=document.elementFromPoint(x,y);return[e.dataset.lang,Math.round(b.width),Math.round(b.height),b.left>=0&&b.right<=W+1,el===e||e.contains(el),e.getAttribute('aria-pressed')]});
 // 5) sarlavha ustma-ustligi
 const h=[...document.querySelectorAll('header .brand,header .lang-switch,header .icon-btn,header .menu-toggle')].filter(kor).map(e=>[nom(e),e.getBoundingClientRect()]);const us=[];for(let i=0;i<h.length;i++)for(let j=i+1;j<h.length;j++){const a=h[i][1],b=h[j][1];if(!document.querySelector(h[i][0])?.contains?.(null)&&a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)us.push(h[i][0]+' × '+h[j][0])}
 return{sx,qir:qir.slice(0,6),tb,us}}"""
TAYYORLA = r"""()=>{document.querySelectorAll('details').forEach(d=>d.open=true);const kor=e=>{const b=e.getBoundingClientRect();if(b.width<1||b.height<1||!e.checkVisibility())return false;for(let q=e;q;q=q.parentElement){const s=getComputedStyle(q);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.05)return false}return true},nom=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):''),rgb=s=>{const m=s.match(/[\d.]+/g).map(Number);return m.length<4?[...m,1]:m};
 const T=window.__KT=[];const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){const t=n.data.trim();if(t.length<2)continue;const e=n.parentElement;if(!e||e.closest('script,style,svg,canvas,.katex-mathml,noscript,option,.skip-link,[disabled],[aria-disabled=true]')||!kor(e))continue;const s=getComputedStyle(e),f=s.webkitTextFillColor;if(f==='rgba(0, 0, 0, 0)')continue;let op=1;for(let p=e;p;p=p.parentElement)op*=+getComputedStyle(p).opacity;const c=rgb(f||s.color),px=parseFloat(s.fontSize);T.push({n,e,nom:nom(e),t:t.slice(0,28),c:[c[0],c[1],c[2],c[3]*op],kat:px>=24||(px>=18.66&&+s.fontWeight>=700)?1:0,tek:!!e.closest('header')})}
 const st=document.createElement('style');st.textContent='*,*::before,*::after{-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important;transition:none!important;scroll-behavior:auto!important}';document.head.append(st);return T.length}"""
KADR = r"""async y=>{scrollTo(0,y);await new Promise(r=>{let n=0,j=0,h=-1,t=-1;const e=()=>__KT.find(z=>{const b=z.e.getBoundingClientRect();return b.top>60&&b.top<innerHeight}),f=()=>{const q=e(),H=document.scrollingElement.scrollHeight,T=q?q.e.getBoundingClientRect().top:0;if(H===h&&Math.abs(T-t)<.5)n++;else n=0;h=H;t=T;if(n>3||++j>90)r();else requestAnimationFrame(f)};requestAnimationFrame(f)});const W=document.documentElement.clientWidth,hd=document.querySelector('header'),hb=hd&&/sticky|fixed/.test(getComputedStyle(hd).position)?hd.getBoundingClientRect().bottom:0,rg=document.createRange(),o=[];
 for(const z of __KT){if(z.ok)continue;rg.selectNodeContents(z.n);const r=[...rg.getClientRects()].find(b=>b.width>3&&b.height>5);if(!r)continue;if(r.left<0||r.right>W||r.bottom>innerHeight||r.top<(z.tek?0:hb))continue;const x=r.left+Math.min(r.width/2,20),q=r.top+r.height/2,el=document.elementFromPoint(x,q);if(!el||!(el===z.e||z.e.contains(el)||el.contains(z.e)))continue;z.ok=1;z.r=[r.left,r.top];o.push([z.nom,z.t,z.c,[r.left,r.top,r.width,r.height],z.kat,__KT.indexOf(z)])}
 return{o,h:document.scrollingElement.scrollHeight,vh:innerHeight,hb,y:scrollY}}"""
SILJIGAN = r"""I=>{const rg=document.createRange(),o=[];for(const i of I){const z=__KT[i];rg.selectNodeContents(z.n);const r=[...rg.getClientRects()].find(b=>b.width>3&&b.height>5);if(!r||Math.abs(r.left-z.r[0])>1||Math.abs(r.top-z.r[1])>1){z.ok=0;o.push(i)}}return o}"""
def nisbat(png, matn, past):
    A = np.asarray(Image.open(io.BytesIO(png)).convert('RGB'), dtype=float); H, W_ = A.shape[:2]; L = lambda c: (np.where(c / 255 <= .03928, c / 255 / 12.92, ((c / 255 + .055) / 1.055) ** 2.4) * np.array([.2126, .7152, .0722])).sum(-1); n = 0
    for nom, t, c, (x, y, w, h), kat, *_ in matn:
        q = A[max(0, int(y)):min(H, int(y + h) + 1), max(0, int(x)):min(W_, int(x + w) + 1)]
        if q.size == 0: continue
        n += 1; q = q.reshape(-1, 3); m = np.array(c[:3]) * c[3] + q * (1 - c[3]); a, b = L(m), L(q); r = float(np.percentile((np.maximum(a, b) + .05) / (np.minimum(a, b) + .05), 25))
        if r < (3 if kat else 4.5) - .05 and (nom not in past or past[nom][0] > r): past[nom] = [round(r, 2), t]
    return n
async def kontrast(pg):
    """Matn vaqtincha shaffof qilinadi, sahifa ekranma-ekran suriladi: matn ostidagi haqiqiy piksellar bilan matn rangi orasidagi WCAG nisbati (notekis fonda eng yomon chorak)."""
    jami = await pg.evaluate(TAYYORLA); past, n, y = {}, 0, 0
    while True:
        for _ in range(4):  # rasm olingach bo'laklar joyi qayta solishtiriladi: siljigani (kech yuklangan bo'lim) hisobga olinmaydi va shu kadr takrorlanadi
            k = await pg.evaluate(KADR, y)
            if not k['o']: break
            png = await pg.screenshot(scale='css'); sil = set(await pg.evaluate(SILJIGAN, [z[5] for z in k['o']])); n += nisbat(png, [z for z in k['o'] if z[5] not in sil], past)
            if not sil: break
        if k['y'] + k['vh'] >= k['h'] - 2 or y > 80000: break
        y = k['y'] + (k['vh'] - k['hb']) * .82
    return n, jami, sorted(past.items(), key=lambda z: z[1][0])
async def holat(s, sah, til, w, h, rang, dpr=1):
    cx = await s.kontekst(w, h, rang, skriptlar=(), device_scale_factor=dpr); pg = await s.sahifa(cx, f'{sah}?lang={til}', SAH[sah] or 'document.documentElement.classList.contains("f8-ready")'); await pg.evaluate("()=>document.querySelectorAll('.reveal,[data-reveal]').forEach(e=>e.classList.add('in','visible'))"); await pg.wait_for_timeout(500); o = await pg.evaluate(OLCH); o['soni'], o['jami'], o['past'] = await kontrast(pg); q = f'{w}×{h}' + (' (200 %)' if dpr == 2 else ''); I = f'{sah[:-5]}-{til}-{w}{"z" if dpr == 2 else ""}-{rang}'
    s.yoz('KOR-siljish-' + I, sah, til, 'Sahifa ochiladi', 'gorizontal siljish yo‘q, tugma va sarlavha yozuvlari qirqilmagan, panel elementlari ustma-ust emas', f"siljish {o['sx']} px; qirqilgan {o['qir']}; ustma-ust {o['us']}", o['sx'] <= 1 and not o['qir'] and not o['us'], qurilma=q, rang=rang, rejim='ko‘rinish')
    s.yoz('KOR-til-tugma-' + I, sah, til, 'UZ/RU/EN tugmalari o‘lchanadi', '3 ta tugma ekranda, bosiladi, kamida 24×24 px, tanlangani belgilangan', o['tb'], len(o['tb']) == 3 and all(b[3] and b[4] and b[1] >= 24 and b[2] >= 24 for b in o['tb']) and [b[0] for b in o['tb'] if b[5] == 'true'] == [til], qurilma=q, rang=rang, rejim='ko‘rinish')
    s.yoz('KOR-kontrast-' + I, sah, til, 'Hamma ko‘rinadigan matnning fonga nisbatan kontrasti piksel bo‘yicha o‘lchanadi', 'oddiy matn ≥ 4,5:1, yirik matn ≥ 3:1', f"{o['soni']}/{o['jami']} matn bo‘lagi o‘lchandi, past {len(o['past'])}: {o['past'][:8]}", not o['past'], qurilma=q, rang=rang, rejim='ko‘rinish')
    await cx.close()
async def klav(s, sah, til='uz'):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{sah}?lang={til}', SAH[sah] or 'document.documentElement.classList.contains("f8-ready")'); F = "()=>{const e=document.activeElement,s=getComputedStyle(e),b=e.getBoundingClientRect();return{n:e.tagName+'.'+(typeof e.className==='string'?e.className.split(' ')[0]:''),t:(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,24),l:e.dataset.lang||'',f:(s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0)||s.boxShadow!=='none',k:b.width>0&&b.height>0&&b.bottom>0&&b.top<innerHeight,body:e===document.body}}"
    L = []
    for _ in range(26): await pg.keyboard.press('Tab'); await pg.evaluate("()=>new Promise(r=>{let y=scrollY,n=0;const f=()=>{if(Math.abs(scrollY-y)<.5){if(++n>5)return r()}else n=0;y=scrollY;requestAnimationFrame(f)};requestAnimationFrame(f)})"); L.append(await pg.evaluate(F))
    ko = [x for x in L if not x['f'] and not x['body']]; tl = [i for i, x in enumerate(L) if x['l']]; s.yoz(f'KOR-fokus-{sah[:-5]}', sah, til, 'Tab 26 marta bosiladi', 'birinchi «Asosiy mazmunga o‘tish»; har bir to‘xtashda fokus ko‘rinadi, UZ/RU/EN ga yetib boriladi', f"birinchi {L[0]['t']}; til tugmalari {tl}; fokussiz {[(x['n'], x['t']) for x in ko][:5]}; ekrandan tashqari {[(x['n'], x['t']) for x in L if not x['k']][:4]}", 'main' in (L[0]['n'] + L[0]['t']).lower() or L[0]['t'].startswith('Asosiy') and len(tl) == 3 and not ko and all(x['k'] for x in L), rejim='klaviatura')
    await cx.close(); cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{sah}?lang={til}', SAH[sah] or 'document.documentElement.classList.contains("f8-ready")'); await pg.evaluate("document.querySelector('.lang-switch [data-lang=ru]').focus()"); await pg.keyboard.press('Enter'); await pg.wait_for_function("F8I.lang==='ru'"); a = await pg.evaluate("()=>document.activeElement.dataset.lang"); await pg.keyboard.press('Tab'); await pg.keyboard.press('Space'); await pg.wait_for_function("F8I.lang==='en'"); await pg.wait_for_timeout(500); b = await pg.evaluate("()=>[document.activeElement.dataset.lang,document.documentElement.lang,scrollY]"); s.yoz(f'KOR-klav-til-{sah[:-5]}', sah, 'ru,en', 'RU tugmasida Enter, EN tugmasida probel', 'til almashadi, fokus tugmada qoladi, sahifa sakramaydi', [a, b], a == 'ru' and b[0] == 'en' and b[1] == 'en' and b[2] == 0, rejim='klaviatura')
    await cx.close()
    cx = await s.kontekst(390, 844, skriptlar=()); pg = await s.sahifa(cx, f'{sah}?lang={til}', SAH[sah] or 'document.documentElement.classList.contains("f8-ready")'); await pg.focus('.menu-toggle'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(350); a = await pg.evaluate("()=>{const m=document.querySelector('.menu-toggle'),n=document.querySelector('header nav a');const b=n.getBoundingClientRect();return[m.getAttribute('aria-expanded'),b.width>0&&b.height>0&&getComputedStyle(n).visibility!=='hidden']}"); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300); esc = await pg.evaluate("()=>document.querySelector('.menu-toggle').getAttribute('aria-expanded')"); esc == 'true' and await pg.keyboard.press('Enter'); await pg.wait_for_timeout(300); b = await pg.evaluate("()=>document.querySelector('.menu-toggle').getAttribute('aria-expanded')"); s.yoz(f'KOR-menyu-{sah[:-5]}', sah, til, 'Telefonda menyu Enter bilan ochiladi va yopiladi', 'havolalar ko‘rinadi, aria-expanded to‘g‘ri', [a, b, 'Esc: ' + ('yopadi' if esc == 'false' else 'yopmaydi')], a == ['true', True] and b == 'false', qurilma='390×844', rejim='klaviatura'); await cx.close()
if __name__ == '__main__':
    F = sys.argv[1:]; s = Sinov('korinish' + ('-' + F[0] if F else ''), 8)
    for p in SAH:
        if F and F[0] not in p: continue
        for t in ('uz', 'ru', 'en'):
            for w, h in ((1366, 768), (390, 844)):
                for r in ('light', 'dark'): s.qosh(holat, p, t, w, h, r)
            s.qosh(holat, p, t, 683, 384, 'light', 2)
        s.qosh(klav, p)
    s.yur()
