# -*- coding: utf-8 -*-
"""Test (10 savol) bloki hamma sahifada, haqiqiy bosish bilan: bo'sh, hammasi xato, hammasi to'g'ri, qayta urinish, ball hisobi, til almashishi, yangilash.
Lug'ati ulangan (js/til/) sahifalar uch tilda, qolganlari o'zbekcha. Ishlatish: python test_hamma.py [ish]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ; KET = {'uz': 'ru', 'ru': 'en', 'en': 'uz'}
BOSH = {'uz': 'Avval hamma savolga javob bering', 'ru': 'Сначала ответьте на все вопросы', 'en': 'Answer every question first'}; NAT = {'uz': 'Natija: ', 'ru': 'Результат: ', 'en': 'Result: '}
TANLA = "([i,xato])=>{const Q=[...document.querySelectorAll('.quiz[data-tid]')][i],o=[];Q.querySelectorAll('.q').forEach(q=>{const a=+q.dataset.a,I=[...q.querySelectorAll('input')];if(I[0].disabled)return;const e=I[xato?(a+1)%I.length:a];e.click();o.push(I.length)});return o}"
HOLAT = "i=>{const Q=[...document.querySelectorAll('.quiz[data-tid]')][i],q=[...Q.querySelectorAll('.q')],r=Q.querySelector('.quiz-result').textContent;let s=null;for(const k of Object.keys(localStorage))if(k.endsWith('quiz:'+Q.dataset.tid))s=JSON.parse(localStorage.getItem(k));return{r,n:q.length,tog:q.filter(x=>x.classList.contains('right')).length,xat:q.filter(x=>x.classList.contains('wrong')).length,yop:q.filter(x=>x.querySelector('input').disabled).length,fb:q.filter(x=>{const f=x.querySelector('.fb');return f&&getComputedStyle(f).display!=='none'&&f.textContent.trim().length>8}).length,s,kalit:q.map(x=>+x.dataset.a),var:q.map(x=>x.querySelectorAll('input').length)}}"
async def bet(s, b, til, uch):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{b}?lang={til}', 'document.readyState==="complete"'); n = await pg.evaluate("document.querySelectorAll('.quiz[data-tid]').length")
    for i in range(n):
        T = await pg.evaluate("i=>document.querySelectorAll('.quiz[data-tid]')[i].dataset.tid", i); L = til if uch else 'uz'; Q = pg.locator('.quiz[data-tid]').nth(i); tek, qay = Q.locator('[data-check]'), Q.locator('[data-reset-quiz]'); H = lambda: pg.evaluate(HOLAT, i); I = f'TEST-{b[:-5]}-{T}-{til}'
        await pg.evaluate("()=>document.querySelectorAll('details').forEach(d=>d.open=true)"); await tek.click(); a = await H(); await pg.evaluate(TANLA, [i, True]); await tek.click(); x = await H(); await qay.click(); q = await H(); await pg.evaluate(TANLA, [i, False]); await tek.click(); t = await H(); N = a['n']
        s.yoz(I + '-bosh', b, til, 'Javob tanlanmasdan «Tekshirish» bosiladi', 'tanlangan tilda ogohlantirish, urinish hisoblanmaydi', f"«{a['r']}»; urinish {a['s']}", a['r'].startswith(BOSH[L]) and a['s'] is None, rejim='test')
        s.yoz(I + '-xato', b, til, 'Hamma savolga noto‘g‘ri variant tanlanadi', f'0/{N}, har savol xato deb belgilanadi, izoh ochiladi', f"«{x['r']}»; xato {x['xat']}, izoh {x['fb']}, urinish {x['s']}", x['xat'] == N and x['tog'] == 0 and x['fb'] == N and x['r'].startswith(NAT[L] + f'0/{N}') and x['s'] == {'best': 0, 'first': 0, 'n': 1}, rejim='test')
        s.yoz(I + '-togri', b, til, 'Qayta urinish: hammasiga to‘g‘ri variant', f'{N}/{N}, birinchi urinish bali 0 bo‘lib qoladi', f"tiklangach xato {q['xat']}, yopiq {q['yop']}; «{t['r']}»; to‘g‘ri {t['tog']}; urinish {t['s']}", q['xat'] == 0 and q['yop'] == 0 and t['tog'] == N and t['r'].startswith(NAT[L] + f'{N}/{N}') and t['s'] == {'best': N, 'first': 0, 'n': 2} and all(0 <= k < v and v >= 3 for k, v in zip(t['kalit'], t['var'])), rejim='test')
        if uch:
            k = KET[til]; await pg.evaluate("l=>document.querySelector(`.lang-switch [data-lang=${l}]`).click()", k); await pg.wait_for_function('l=>F8I.lang===l', arg=k); await pg.wait_for_timeout(120); z = await H(); await pg.reload(); await pg.wait_for_function('document.readyState==="complete"&&document.documentElement.classList.contains("f8-ready")'); y = await H()
            s.yoz(I + '-til', b, k, f'Natija turganda {til.upper()} → {k.upper()}, so‘ng sahifa yangilanadi', 'javoblar va ball saqlanadi, natija matni yangi tilda, urinish qayta hisoblanmaydi', f"«{z['r']}»; to‘g‘ri {z['tog']}; yangilangach urinish {y['s']}", z['tog'] == N and z['r'].startswith(NAT[k] + f'{N}/{N}') and z['s'] == t['s'] and y['s'] == t['s'], rejim='test')
            await pg.evaluate("l=>document.querySelector(`.lang-switch [data-lang=${l}]`).click()", til); await pg.wait_for_function('l=>F8I.lang===l', arg=til)
    if pg.xato: s.yoz(f'TEST-{b[:-5]}-{til}-konsol', b, til, 'konsol', 'xato yo‘q', [x for x in pg.xato if 'WebGL' not in x][:2] or 'xato yo‘q', not [x for x in pg.xato if 'WebGL' not in x])
    await cx.close()
if __name__ == '__main__':
    s = Sinov('test-hamma', int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8, ['--disable-3d-apis']); F = sys.argv[2:]
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f); h = open(f, encoding='utf-8').read()
        if 'data-tid=' not in h or (F and not any(b.startswith(x) if x.endswith('.') else x in b for x in F)): continue
        uch = bool(re.match(r'mavzu-\d+-\d+\.html$', b)) or 'js/til/' in h
        for t in (('uz', 'ru', 'en') if uch else ('uz',)): s.qosh(bet, b, t, uch)
    s.yur()
