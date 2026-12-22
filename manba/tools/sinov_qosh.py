"""Qo'shimcha sinov /8-Fizika/ yo'lidan:  python tools/sinov_qosh.py och|tun|yol|katta"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from sinov_js import *
K = sys.argv[1]; S = 'http://localhost:8109/8-Fizika/'; ok = bad = 0
def t(n, c, i=''):
    global ok, bad
    ok += bool(c); bad += not c; print('  ✓' if c else '  ✗', n, '' if c else str(i)[:1500])
PG = ['index.html', 'mavzu-2-7.html', 'mashq-2-7.html', 'mavzu-5-5.html', 'mashq-4-4.html', 'bob-3.html', 'laboratoriya.html', 'lab-2-4.html', 'masalalar.html', 'natijalarim.html', 'glossariy.html', 'oqituvchi.html', 'moslik.html', 'model-zichlik.html']
CON = """()=>{const L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};const P=s=>{const m=s.match(/[\\d.]+/g);return m?m.map(Number):[0,0,0,0]};
const mix=(a,b,k)=>[0,1,2].map(i=>a[i]*k+b[i]*(1-k));const R={};
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(e.closest('svg,canvas,script,style,.katex-mathml,[hidden],noscript,template,option'))continue;const cs=getComputedStyle(e);const r=e.getBoundingClientRect();if(!r.width||!r.height||cs.visibility=='hidden'||r.width<3)continue;
let op=1,st=[],skip=false;for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x);op*=+c.opacity;if(c.backgroundImage!='none'){skip=true;break}const b=P(c.backgroundColor),al=b.length>3?b[3]:1;if(al>0){st.push([b,al]);if(al==1)break}}
if(skip||op<.6||e.closest('button:disabled'))continue;let bg=[255,255,255];if(st.length&&st[st.length-1][1]<1&&document.documentElement.dataset.theme=='dark')bg=[10,15,30];st.reverse().forEach(([b,al])=>bg=mix(b,bg,al));
const f=P(cs.color);const fg=mix(f,bg,(f.length>3?f[3]:1)*op);const a=L(fg),b=L(bg),q=(Math.max(a,b)+.05)/(Math.min(a,b)+.05),fs=parseFloat(cs.fontSize),big=fs>=24||fs>=18.66&&+cs.fontWeight>=700;
if(q<(big?3:4.5)-.02){const k=e.tagName+'.'+e.className+' '+cs.color+' / '+bg.map(Math.round);R[k]=R[k]||[q.toFixed(2),n.textContent.trim().slice(0,30)]}}return R}"""
with sync_playwright() as p:
    b, c, pg = new(p)
    if K in ('och', 'tun'):
        pg.add_init_script(f"try{{localStorage.setItem('yaf-theme','{'dark' if K=='tun' else 'light'}')}}catch(e){{}}")
        pg.set_viewport_size(dict(width=1100, height=800)); A = {}
        for u in PG:
            pg.goto(S + u); pg.wait_for_timeout(500)
            if u == PG[0]: print(pg.evaluate("[document.documentElement.outerHTML.slice(0,200),getComputedStyle(document.body).backgroundColor]"))
            for k, v in pg.evaluate(CON).items(): A.setdefault(k, (u, *v))
        t(f'kontrast ({K}), 14 sahifa', not A, '\n'.join(f'{k} {v}' for k, v in A.items()))
    if K == 'yol':
        E = []; pg.on('response', lambda r: E.append((r.status, r.url)) if r.status >= 400 else None)
        ex = []; pg.on('request', lambda r: ex.append(r.url) if not r.url.startswith(('http://localhost:8109/8-Fizika/', 'data:', 'blob:')) else None)
        for u in PG + ['mavzu1.html', 'mavzu27.html', 'lab3.html', 'amaliy1.html']:
            pg.goto(S + u); pg.wait_for_timeout(500)
            if u in ('mavzu1.html', 'mavzu27.html', 'lab3.html', 'amaliy1.html'): t('eski manzil ' + u + ' → ' + pg.url.split('/')[-1], pg.url.split('/')[-1] != u, pg.url)
        t('404 yo‘q', not E, E[:8]); t('/8-Fizika/ dan tashqari so‘rov yo‘q', not ex, sorted(set(ex))[:8])
    if K == 'katta':
        pg.set_viewport_size(dict(width=640, height=400))  # 1280 px ekranda 200% kattalashtirishga teng
        for u in PG:
            pg.goto(S + u); pg.wait_for_timeout(300); w = pg.evaluate("document.documentElement.scrollWidth-innerWidth"); t('200%: ' + u, w <= 1, w)
        pg.goto(S + 'mavzu-2-7.html?lang=ru'); pg.wait_for_timeout(300); pg.set_viewport_size(dict(width=360, height=700))
        for l in ('ru', 'en'):
            for u in ('index.html', 'mavzu-2-7.html', 'mashq-2-7.html', 'lab-2-4.html', 'masalalar.html'):
                pg.goto(S + u); pg.evaluate(f"document.querySelector('[data-lang={l}].on, button[data-lang={l}]').click()"); pg.wait_for_timeout(500); w = pg.evaluate("document.documentElement.scrollWidth-innerWidth"); t(f'360 px {l}: {u}', w <= 1, w)
    t('JS xatosi yo‘q', not pg.errs, pg.errs[:4]); b.close()
print(K, 'o‘tdi', ok, 'o‘tmadi', bad)
