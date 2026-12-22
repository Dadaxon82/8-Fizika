"""i18n/matn tarjimalarini tekshiradi: ustunlar, o'rinbosarlar, teglar, sonlar, tushib qolgan qatorlar."""
import sys, os, re, glob, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/gen')
from tarjima import Lugat
L = Lugat(R); n = sys.argv[1] if len(sys.argv) > 1 else ''
print('xato', len(L.xato)); [print(' ', *x) for x in L.xato if x[0].startswith(n)]
print('son farqi', len(L.son)); [print(' ', *x) for x in L.son if x[0].startswith(n)]
for f in sorted(glob.glob(R + '/i18n/matn/*.uz')):
    u = json.load(open(f)); miss = [i for i, x in enumerate(u, 1) if L.get(x, 'ru') is None or L.get(x, 'en') is None]
    ru = [i for i, x in enumerate(u, 1) if (L.get(x, 'en') or '') and re.search(r'[а-яё]', re.sub(r'\\text\{[^}]*\}', '', L.get(x, 'en')), re.I)]
    print(os.path.basename(f), len(u), 'qolgan', len(miss), miss[:30], 'EN da kirill', ru[:20])
