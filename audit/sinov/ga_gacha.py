# -*- coding: utf-8 -*-
"""O'zbekcha «<son> <birlik> ga oshdi/kamaydi/tushdi…» iborasi: ruscha matn «до» desa, oxirgi qiymat nazarda tutilgan va «gacha» kerak; «на» desa, o'zgarish miqdori (to'g'ri yozilgan).
Ishlatish: python ga_gacha.py <uch.json> <loyiha> <natija.json>"""
import json, re, sys, glob, os
U = json.load(open(sys.argv[1], encoding='utf-8')); ROOT = sys.argv[2]; sys.stdout.reconfigure(encoding='utf-8')
toz = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).replace('‘', "'").replace('’', "'").replace('ʻ', "'")
FE = r"(?:oshdi|oshir\w*|oshgan\w*|oshsa|ko'tar\w*|kamay\w*|tush(?:di|ir\w*|gan\w*|sa)\w*|pasay\w*|ort(?:di|ir\w*|gan\w*|sa)\w*|sur(?:il\w*|di)|uzay\w*|yetkaz\w*|qisqar\w*|sovi\w*|isi\w*|qiz(?:di|dir\w*|igan)\w*)"
NA = re.compile(r"([−\-]?\d[\d  ]*(?:,\d+)?(?:·10[⁻⁰-⁹¹²³]+)?)\s*(%|[°a-zA-ZμΩ·/²³]+)?\s+ga\s+(?:\w+\s+){0,2}?" + FE)
R = []
def kor(joy, uz, ru, en):
    u, r, e = toz(uz), toz(ru or ''), toz(en or '')
    for m in NA.finditer(u):
        n = m[1].strip(); nn = re.escape(n).replace(r'\ ', r'\s*'); d = re.search(r'\bдо\s+(?:почти\s+|примерно\s+)?' + nn, r); a = re.search(r'\bна\s+(?:почти\s+|примерно\s+)?' + nn, r); te = re.search(r'\bto\s+(?:about\s+)?' + re.escape(n.replace(',', '.')), e); by = re.search(r'\bby\s+(?:about\s+)?' + re.escape(n.replace(',', '.')), e)
        R.append(dict(joy=joy, ibora=m[0], ru='до' if d else 'на' if a else '?', en='to' if te else 'by' if by else '?', uz=u[max(0, m.start() - 60):m.end() + 40], rus=r[:260], eng=e[:260]))
def yur(o, y):
    if isinstance(o, list) and len(o) == 3 and all(isinstance(z, str) for z in o): kor(y, *o)
    elif isinstance(o, list): [yur(x, f'{y}[{i}]') for i, x in enumerate(o)]
    elif isinstance(o, dict): [yur(x, f'{y}.{k}') for k, x in o.items()]
for mv, X in U.items():
    for b, t in X['top'].items():
        for M in t['M']: yur({k: v for k, v in M.items() if k not in ('sahna', 'yordam')}, f"{b}:{M['id']}")
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'nazariya-uch.json'), encoding='utf-8')) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'nazariya-uch.json')) else []
for s, k, uz, ru, en in T: kor(f'{s}#{k}', uz, ru, en)
json.dump(R, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
from collections import Counter
print(len(R), Counter((r['ru'], r['en']) for r in R))
