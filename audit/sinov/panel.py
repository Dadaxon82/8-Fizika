# -*- coding: utf-8 -*-
"""Yuqori umumiy panel, hamma sahifa uch tilda, o'n xil ekran enida: sarlavha va shior til tugmalari ustiga tushmaydi, paneldan chiqib ketmaydi, tugmalar ekranda, UZ/RU/EN tugmalarining har biri bosiladigan joyda (ustini hech narsa yopmaydi), sahifa yon tomonga siljimaydi.
Ishlatish: python panel.py [ish] [tillar: uz,ru,en] [sahifa regex]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ; ENI = (320, 360, 390, 412, 430, 600, 683, 768, 1024, 1366)
JS = """()=>{const H=document.querySelector('.site-header'),U=document.querySelector('.hdr-tools'),L=document.querySelector('.lang-switch');if(!H||!U||!L)return null;const T=U.getBoundingClientRect(),h=H.getBoundingClientRect(),X=[],w=document.createTreeWalker(H,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const e=n.parentElement,t=n.textContent.trim();if(!t||e.closest('.hdr-tools,.nav-links,style,script')||!e.getClientRects().length)continue;const r=document.createRange();r.selectNodeContents(n);for(const b of r.getClientRects()){if(b.width<1)continue;
if(Math.min(b.right,T.right)-Math.max(b.left,T.left)>1&&Math.min(b.bottom,T.bottom)-Math.max(b.top,T.top)>1)X.push(`«${t.slice(0,30)}» tugmalar ustida`);if(b.top<h.top-1||b.bottom>h.bottom+1)X.push(`«${t.slice(0,30)}» paneldan chiqqan`)}}
if(T.right>innerWidth+1||T.left<-1)X.push('tugmalar ekrandan chiqqan');if(document.documentElement.scrollWidth>innerWidth)X.push('sahifa yon tomonga siljiydi');
for(const b of L.querySelectorAll('button')){const r=b.getBoundingClientRect(),q=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(!q||q.closest('button')!==b)X.push(b.textContent.trim()+' tugmasi yopilgan');if(r.height<24||r.width<24)X.push(b.textContent.trim()+' tugmasi 24 px dan kichik')}return [...new Set(X)]}"""
async def bet(s, b, til):
    cx = await s.kontekst(1366, 800, skriptlar=()); pg = await cx.new_page(); await pg.goto(BAZA + f'{b}?lang={til}', wait_until='load', timeout=60000); await pg.evaluate('document.fonts.ready.then(()=>1)'); await pg.wait_for_timeout(400); X, bor = [], True
    for e in ENI:
        await pg.set_viewport_size({'width': e, 'height': 800}); await pg.evaluate('()=>{scrollTo(0,0);return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}'); r = await pg.evaluate(JS)
        if r is None: bor = False; break
        X += [f'{e} px: {x}' for x in r]
    l = (await pg.evaluate('document.documentElement.lang'))[:2]
    s.yoz(f'PANEL-{b[:-5]}-{til}', b, til, f'Ekran eni {", ".join(map(str, ENI))} px qilib o‘zgartiriladi, har safar yuqori panel o‘lchanadi', 'yozuvlar til tugmalariga tegmaydi, UZ, RU, EN ochiq va bosiladi, sahifa siljimaydi', 'sahifada umumiy til tanlagichi yo‘q' if not bor else '; '.join(X[:6]) + (f' va yana {len(X) - 6}' if len(X) > 6 else '') if X else 'hamma kenglikda toza', bor and not X and l == til, qurilma=f'{len(ENI)} xil en'); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; s = Sinov('panel', int(A[0]) if A else 4, ['--disable-3d-apis'])
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f)
        if not b.startswith('namuna') and (not RX or re.search(RX, b)): [s.qosh(bet, b, t) for t in T]
    s.yur()
