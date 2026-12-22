"""Tarjimasiz bo'laklarni raqamlangan ro'yxatga oladi:  python tools/matn_ol.py <nom> <sahifa-regex>
i18n/matn/<nom>.uz ga yozadi. Tarjima i18n/matn/<nom>.tr da: «raqam ru|en». Formula va murakkab teglar {1}, {2} … bilan belgilanadi."""
import sys, json, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/gen')
from tarjima import Lugat, niqob
L = Lugat(R); d = json.load(open(R + '/i18n/src/_todo.json')); out = {}
rx = re.compile(sys.argv[2])
for p, v in d.items():
    if rx.search(p):
        for x in v.values(): L.atoms(x['uz'], out)
o = list(out); f = f'{R}/i18n/matn/{sys.argv[1]}.uz'
assert not os.path.exists(f), 'fayl bor: ' + f
json.dump(o, open(f, 'w'), ensure_ascii=False, indent=0)
with open(f'/tmp/{sys.argv[1]}.txt', 'w') as w:
    for i, u in enumerate(o, 1): w.write(f'{i} {niqob(u)[0]}\n'.replace('\u00a0', ' ') if '\n' not in u else f'{i} {niqob(u)[0]}'.replace('\n', '⏎') + '\n')
print(len(o), sum(len(niqob(u)[0]) for u in o))
