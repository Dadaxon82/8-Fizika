"""Tarjimasi yo'q bo'laklar:  python tools/atomlar.py [sahifa-regex] [chiqish fayli]"""
import sys, json, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/gen')
from tarjima import Lugat
L = Lugat(R); d = json.load(open(R + '/i18n/src/_todo.json')); out = {}
rx = re.compile(sys.argv[1] if len(sys.argv) > 1 else '.')
for p, v in d.items():
    if rx.search(p):
        for x in v.values(): L.atoms(x['uz'], out)
o = sorted(out, key=lambda k: 0) if len(sys.argv) > 2 else sorted(out, key=lambda k: -out[k])
print(len(o), 'bo‘lak,', sum(map(len, o)), 'belgi', file=sys.stderr)
if len(sys.argv) > 2: open(sys.argv[2], 'w').write('\n'.join(o) + '\n')
else: print('\n'.join(f'{out[k]}|{k}' for k in o))
