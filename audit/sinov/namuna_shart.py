# -*- coding: utf-8 -*-
"""Ijodiy topshiriqning «Yechim namunasi» o'z shartini bajaradimi: matndagi oxirgi hisob qayta hisoblanadi, natija talab oralig'i bilan solishtiriladi, uch tilda sonlar bir xilligi tekshiriladi.
Ishlatish: python namuna_shart.py <uch.json> <natija.json>"""
import json, math, re, sys
U = json.load(open(sys.argv[1], encoding='utf-8')); R = []
SON = r'-?\d[\d\\, ]*(?:\{,\}\d+|\{\.\}\d+)?'
def son(s): return float(re.sub(r'\\,|[\s\u202f]', '', s).replace('{,}', '.').replace('{.}', '.'))
def qiymat(f):
    """LaTeX sonli ifoda -> son (faqat kasr, ko'paytma, daraja, ildiz, qo'shish va ayirish)"""
    f = f.replace('\\left', '').replace('\\right', '').replace('{,}', '.').replace('{.}', '.').replace('\\,', '').replace('\\pi', str(math.pi)); f = re.sub(r'(?<=\d)\s+(?=\d{3})', '', f)
    while (g := re.sub(r'\\d?frac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', r'((\1)/(\2))', f)) != f: f = g
    f = re.sub(r'\\sqrt\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', r'((\1)**0.5)', f); f = re.sub(r'\^\{([^{}]*)\}', r'**(\1)', f); f = re.sub(r'\^(\d)', r'**\1', f).replace('\\cdot', '*').replace('{', '(').replace('}', ')')
    assert re.fullmatch(r'[\d.+\-*/() e]+', f), f; return eval(f)
for m, X in U.items():
    for bet, t in X['top'].items():
        for q in t['M']:
            if 'chek' not in q: continue
            lo, hi, e, oxir = q['chek']['lo'], q['chek']['hi'], [], []
            for til, y in zip(('uz', 'ru', 'en'), q['yechim']):
                F = re.findall(r'\\\((.*?)\\\)', y); k = len(F) - 1
                v = son(re.findall(r'(?:=|\\approx|^)\s*(' + SON + r')\s*$', F[k])[-1]); oxir.append(v)
                while k and '\\cdot' not in F[k] and 'frac' not in F[k]: k -= 1                       # «… = 720\) s = \(12\) min»: hisob oldingi formulada
                z = [p for p in re.split(r'=|\\approx', F[k]) if re.search(r'\d', p) and not re.search(r'[A-Za-zΑ-ω]', re.sub(r'\\(?:dfrac|frac|cdot|sqrt|left|right|pi)', '', p))]
                h, c = qiymat(z[0]), qiymat(z[-1])
                if abs(h - c) > .006 * abs(c): e.append(f'{til}: hisob {h:.5g}, yozilgan {c:.5g}')
                if not lo <= abs(v) <= hi: e.append(f'{til}: {v:g} talabdan tashqarida ({lo:g}…{hi:g})')
            if len(set(oxir)) > 1: e.append(f'tillarda har xil: {oxir}')
            R.append(dict(bet=bet, id=q['id'], lo=lo, hi=hi, birlik=q['model']['x']['u'], natija=oxir[0], holat='FAIL' if e else 'PASS', xato=e))
json.dump(R, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False); X = [r for r in R if r['xato']]; print(len(R), 'namuna; shartini bajargan', len(R) - len(X), '; zid', len(X)); [print('  ', r['bet'], r['id'], r['xato']) for r in X]
