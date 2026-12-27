# -*- coding: utf-8 -*-
"""Yordam (1-, 2-qadam) formulalarini topshiriqning o'z qiymatlari bilan tekshirish: formulaning chap va o'ng tomoni teng chiqishi kerak.
python yordam_tekshir.py <uch.json> <chiqish.json>"""
import json, re, sys, math, io, contextlib
SRC = open(__file__.replace('yordam_tekshir.py', 'fizika_avto.py'), encoding='utf-8').read().split('# ---- matndagi sonlar')[0]
sys_argv = sys.argv[:]; sys.argv = ['x', sys_argv[1], '-']; ns = {}; exec(SRC, ns); sys.argv = sys_argv; ev, unit = ns['ev'], ns['unit']
U = json.load(open(sys.argv[1], encoding='utf-8'))
GR = [('\\Delta ', 'Δ'), ('\\Delta', 'Δ'), ('\\alpha', 'α'), ('\\varphi', 'φ'), ('\\rho', 'ρ'), ('\\eta', 'η'), ('\\lambda', 'λ'), ('\\sigma', 'σ'), ('\\varepsilon', 'ε'), ('\\tau', 'τ'), ('\\pi', 'π'), ('\\delta', 'δ')]
def tek(f):
    """LaTeX -> ifoda"""
    old = None
    while old != f: old = f; f = re.sub(r'\\d?frac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}', r'((\1)/(\2))', f)
    f = re.sub(r'\\sqrt\{((?:[^{}]|\{[^{}]*\})*)\}', r'√(\1)', f)
    for a, b in GR: f = f.replace(a, b)
    f = f.replace('\\left', '').replace('\\right', '').replace('\\cdot', '·').replace('{,}', ',').replace('\\,', '')
    f = re.sub(r'_\{([^{}]*)\}', r'\1', f); f = re.sub(r'\^\{([^{}]*)\}', r'^(\1)', f)
    return f.replace('{', '').replace('}', '').strip()
R = []; n = ok = nomalum = 0
for mv, o in U.items():
    for bet, tp in o['top'].items():
        for M in tp['M']:
            m = M.get('model')
            if not m or not M.get('yordam'): continue
            sy = {b['s']: (b['si'], None) for b in m['ber']}
            try: x = ev(m['ifoda'], sy)[0]
            except Exception as e:
                if 'Δt' not in sy and 't1' in sy and 't2' in sy: sy['Δt'] = (sy['t2'][0] - sy['t1'][0], None)
                try: x = ev(m['ifoda'], sy)[0]
                except Exception as e2: R.append(dict(bet=bet, id=M['id'], q='ifoda', sabab=str(e2)[:80])); continue
            sy[m['x']['s']] = (x, None)
            for q in (0, 1):
                for l, nm in enumerate(('uz', 'ru', 'en')):
                    for f in re.findall(r'\\\((.*?)\\\)', M['yordam'][q][l]):
                        t = tek(f)
                        for bo in t.split(';'):
                            if '=' not in bo:
                                if l == 0 and len(bo) > 3 and re.search(r'[/·]', bo): R.append(dict(bet=bet, id=M['id'], q=q + 1, til=nm, f=f, sabab='chap tomoni yo‘q'))
                                continue
                            tom = bo.split('=')
                            try: v = [ev(z.strip(), sy)[0] for z in tom]
                            except Exception as e: 
                                if l == 0: nomalum += 1; R.append(dict(bet=bet, id=M['id'], q=q + 1, til=nm, f=f, sabab='hisoblanmadi: ' + str(e)[:60]))
                                continue
                            n += 1
                            if max(v) - min(v) <= .03 * max(abs(z) for z in v) + 1e-30: ok += 1
                            else: R.append(dict(bet=bet, id=M['id'], q=q + 1, til=nm, f=f, sabab='TENG EMAS ' + ' ≠ '.join('%.4g' % z for z in v)))
json.dump(R, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('hisoblangan tenglik', n, 'mos', ok, 'teng emas', sum('TENG EMAS' in r['sabab'] for r in R), 'hisoblanmadi', nomalum)
from collections import Counter
for r in R:
    if r.get('til', 'uz') == 'uz' and 'TENG EMAS' in r['sabab']: print(r['bet'], r['id'], 'q', r['q'], '|', r['f'], '|', r['sabab'])
print('--- chap tomoni yo‘q / hisoblanmadi')
C = Counter((r['f'] if 'f' in r else '', r['sabab']) for r in R if 'TENG EMAS' not in r['sabab'] and r.get('til', 'uz') == 'uz'); I = {}
for r in R: I.setdefault((r.get('f', ''), r['sabab']), []).append(r['bet'] + ':' + r['id'] + '/' + str(r['q']))
for k, v in C.most_common(150): print(v, k[0], '|', k[1], '|', I[k][:3])
