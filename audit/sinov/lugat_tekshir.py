# -*- coding: utf-8 -*-
"""Lug'atlardagi uch xil xatoni sanaydi: (1) sahifada bor, lug'atda yo'q kalitlar; (2) ruscha «Силы тока» atamasi; (3) inglizcha formulalardagi o'nli vergul.
Ishlatish: python lugat_tekshir.py [loyiha papkasi]"""
from yol import BAZA, ILDIZ, NATIJA
import collections, glob, json, os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else ILDIZ; yoq, sila, vergul = [], collections.Counter(), collections.Counter()
for f in sorted(glob.glob(R + '/js/til/*.js')):
    p = os.path.basename(f)[:-3]; s = open(f, encoding='utf-8').read(); m = re.search(r'F8LUGAT\s*=\s*(\{.*\})\s*;?\s*$', s, re.S)
    if not m or not os.path.exists(f'{R}/{p}.html'): continue
    L = json.loads(m[1]); H = open(f'{R}/{p}.html', encoding='utf-8').read(); K = set(re.findall(r'data-i="([0-9a-f]{8})"', H)) | {x.split(':')[1] for a in re.findall(r'data-ia="([^"]+)"', H) for x in a.split() if ':' in x}
    for t in ('ru', 'en'):
        for k in sorted(K - set(L['sahifa'][t])): yoq.append((p, t, k))
    sila[p] += sum(re.sub(r'<[^>]+>|\d', '', v).strip() == 'Силы тока' for q in ('sahifa', 'ui') for v in L[q]['ru'].values())  # alohida yorliq (gap ichidagi to'g'ri kelishik emas)
    vergul[p] += sum(bool(re.search(r'\d\{,\}\d', L['sahifa']['en'].get(k, ''))) for k in K)  # shu sahifada ko'rinadigan matnlar
sila, vergul = +sila, +vergul
print(f'Yetishmagan kalit: {len({(p, k) for p, t, k in yoq})} ta ({len(yoq)} til holati):'); [print('  ', *x) for x in yoq]
print(f'«Силы тока»: {len(sila)} sahifa: ' + ', '.join(sorted(sila))); print(f'Inglizcha formulada o‘nli vergul bor matn: {sum(vergul.values())} ta, {len(vergul)} sahifa: ' + ', '.join(f'{p} ({n})' for p, n in sorted(vergul.items())))
