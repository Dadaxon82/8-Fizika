# -*- coding: utf-8 -*-
"""WebGL o'chiq: 3D sahna o'rnidagi zaxira matni til bilan birga almashadimi va tugmalar uni yopmaydimi.
Ishlatish: python zaxira_til.py <parallel> [sahifa ...]   (F8_ILDIZ, F8_BAZA, F8_CHIQISH)"""
import glob, re, sys
from yadro import *
ILD = ILDIZ; PAR = int(sys.argv[1]) if len(sys.argv) > 1 else 3
def o(p): return open(os.path.join(ILD, p), encoding='utf-8').read()
SAH = sys.argv[2:] or [f'{b}.html' for b in sorted(os.path.basename(f)[:-5] for f in glob.glob(ILD + '/*.html')) if 'class="v3' in o(b + '.html')]
OL = r"""()=>[...document.querySelectorAll('.v3-nogl')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const R=[...r.getClientRects()],s=e.closest('.v3-stage'),B=[...s.querySelectorAll('.v3-cam .v3-btn')].filter(b=>b.offsetParent).map(b=>b.getBoundingClientRect());
 return{m:e.innerText.trim(),yopiq:B.some(b=>R.some(x=>x.right>b.left+1&&x.left<b.right-1&&x.bottom>b.top+1&&x.top<b.bottom-1)),toshdi:s.scrollHeight>s.clientHeight+1||s.scrollWidth>s.clientWidth+1}})"""
TIL = {'uz': re.compile('^3D ko‘rinish ochilmadi'), 'ru': re.compile('^3D-вид не открылся'), 'en': re.compile('^The 3D view did not open')}
async def bir(s, b):
    for en, eni in ((1366, 768), (390, 844)):
        cx = await s.kontekst(w=en, h=eni, skriptlar=()); pg = await s.sahifa(cx, b + '?lang=uz'); await pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        n = await pg.evaluate("async()=>{const V=[...document.querySelectorAll('.v3')];for(const e of V){L3.ensure(e)}await new Promise(r=>setTimeout(r,300));return V.length}"); Y = []; M = None
        for til in ('uz', 'ru', 'en', 'uz'):
            if Y: await pg.evaluate("t=>document.querySelector(`.f8-til [data-lang='${t}'],.lang-switch [data-lang='${t}'],[data-lang='${t}']`).click()", til); await pg.wait_for_function("t=>document.documentElement.lang.startsWith(t)", arg=til); await pg.wait_for_timeout(350)
            X = await pg.evaluate(OL); y = [(i, x['m'][:60]) for i, x in enumerate(X) if not TIL[til].search(x['m'])]; M = M or [x['m'] for x in X]
            Y.append((til, len(X), 'til mos emas' if y else 'til mos', y[:2], 'tugma yopgan: %d' % sum(x['yopiq'] for x in X), 'toshgan: %d' % sum(x['toshdi'] for x in X), 'uz avvalgidek' if til == 'uz' and [x['m'] for x in X] == M else ''))
        ok = bool(Y[0][1]) and all(y[1] == Y[0][1] and not y[3] and y[4].endswith(' 0') and y[5].endswith(' 0') for y in Y) and Y[-1][-1] == 'uz avvalgidek'
        s.yoz(f'ZAXIRA-{b[:-5]}-{en}', b, 'uz→ru→en→uz', f'WebGL o‘chiq, {en} px: zaxira matni til bilan almashadi', 'har tilda o‘z matni, tugma yopmagan, toshmagan', f'{n} sahna; {Y}', ok if Y[0][1] else 'N/A', rejim='WebGLsiz'); await cx.close()
if __name__ == '__main__':
    s = Sinov('zaxira-til', PAR, ['--disable-3d-apis']); [s.qosh(bir, b) for b in SAH]; print(len(SAH), 'sahifa'); s.yur()
