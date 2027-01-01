# -*- coding: utf-8 -*-
"""SI belgilarining registri, hamma sahifa uch tilda: (1) bosh harfga aylantiruvchi uslub (text-transform) ichida birlik yoki kichik harfli belgi yo'q, aks holda «g/cm³» ekranda «G/CM³», «mg» esa «MG» bo'lib chiqadi;
(2) matnda KW, KG, CM, MA·soat, КВТ kabi registri buzilgan birlik yo'q. model-zichlik.html da 8 sahnaning hammasi ochiladi.
Ishlatish: python belgi.py [ish] [tillar: uz,ru,en] [sahifa regex]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
JS = r"""()=>{const X=[],A=/(?<![\p{L}])[a-zа-я]{1,2}\s?=|[ρλημωφαβγ]|\d[\s\u00a0]?(?:k|c|m|d|μ|к|с|м|д|мк)?(?:g|m|s|l|Pa|Hz|г|м|с|л|Па|Гц)(?![\p{L}])|\/(?:c|m|k|с|м|к)?(?:m|g|s|м|г|с)[²³]?(?![\p{L}])/u,
B=/(?<![\p{L}\d_-])(?:KW|KG|KJ|KM|KV|KN|KPA|KPa|KHZ|KHz|HZ|CM|MM|MG|ML|MA(?=·)|КВТ|КДЖ|КГ|КМ|СМ|ММ|МГ|МЛ|ГЦ|КПА|МА(?=·))(?![\p{L}\d_-])/u;let n=0;
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){const e=t.parentElement,s=t.textContent.trim();if(!s||e.closest('script,style,noscript,.katex,[hidden]'))continue;n++;
if(getComputedStyle(e).textTransform==='uppercase'&&A.test(s))X.push('ekranda «'+s.toUpperCase().slice(0,60)+'»');if(B.test(s))X.push('matnda «'+s.slice(0,60)+'»')}return [n,X]}"""
async def bet(s, b, til):
    cx = await s.kontekst(1366, 768, skriptlar=()); pg = await cx.new_page(); await pg.goto(BAZA + f'{b}?lang={til}', wait_until='load', timeout=60000); await pg.wait_for_timeout(500); n, X = await pg.evaluate(JS)
    if b == 'model-zichlik.html':
        for k in range(1, 9): await pg.keyboard.press(str(k)); await pg.wait_for_timeout(500); m, Y = await pg.evaluate(JS); n += m; X += [f'{k}-sahna: {y}' for y in Y]
    X = list(dict.fromkeys(X)); l = (await pg.evaluate('document.documentElement.lang'))[:2]
    s.yoz(f'BELGI-{b[:-5]}-{til}', b, til, 'Ekrandagi hamma matn o‘qiladi' + (', 8 sahna ketma-ket ochiladi' if b == 'model-zichlik.html' else ''), 'birlik va belgilar o‘z registrida (g/cm³, mg, kW, mA·soat)', f'{n} yozuv; ' + (f'registri buzilgan {len(X)}: ' + '; '.join(X[:5]) if X else 'registri buzilgani yo‘q') + ('' if l == til else f'; sahifa tili {l}'), n > 0 and not X and l == til); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; s = Sinov('belgi', int(A[0]) if A else 4, ['--use-angle=d3d11'])
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f)
        if not b.startswith('namuna') and (not RX or re.search(RX, b)): [s.qosh(bet, b, t) for t in T]
    s.yur()
