"""RU va EN: barcha sahifalarda tarjima, 360 px sig'imi va formula xatosi:  python tools/sinov_til.py ru|en 0|1"""
import sys, os, glob
sys.path.insert(0, os.path.dirname(__file__))
from sinov_js import *
T, Q = sys.argv[1], int(sys.argv[2]); S = 'http://localhost:8109/8-Fizika/'
R = os.path.join(SAYT, 'i18n')
PG = sorted(os.path.basename(f)[:-8] for f in glob.glob(os.path.join(R, '*.ru.json')))
PG = [u for u in PG if os.path.exists(os.path.join(SAYT, u + '.html'))][Q::2]
J = r"""()=>{const m=document.querySelector('.f8-notice');const uz=/\b(uchun|bilan|qancha|necha|qanday|bo‘ladi|kerak|emas|yoki|topshiriq|javob|savol|mavzu|bob)\b/i;
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const U=[];let n;while(n=w.nextNode()){const e=n.parentElement;if(e.closest('script,style,code,noscript,template,[lang=uz]'))continue;if(uz.test(n.textContent))U.push(n.textContent.trim().slice(0,80))}
return {lang:document.documentElement.lang,w:document.documentElement.scrollWidth-innerWidth,not:!!(m&&!m.hidden),kx:document.querySelectorAll('.katex-error').length,U:U.slice(0,6)}}"""
yomon = 0
with sync_playwright() as p:
    b, c, pg = new(p); pg.set_viewport_size(dict(width=360, height=740))
    for u in PG:
        pg.goto(S + u + '.html?lang=' + T); pg.wait_for_timeout(3500 if u == 'masalalar' else 350); r = pg.evaluate(J)
        if r['lang'] != T or r['w'] > 1 or r['not'] or r['kx'] or r['U']:
            yomon += 1; print('  ✗', u, r)
    print(T, Q, 'sahifa', len(PG), 'xatoli', yomon, 'JS', pg.errs[:3]); b.close()
