"""Sayt HTMLida tarjima belgisi (data-i) qo'yilmay qolgan matnlar:  python tools/belgisiz.py"""
import glob, os, re, collections
from bs4 import BeautifulSoup, NavigableString, Comment, Doctype
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sayt'); R = R if os.path.isdir(R) else os.path.join(R, '..', '..'); C = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(R, '*.html'))):
    for n in BeautifulSoup(open(f, encoding='utf-8'), 'html.parser').find_all(string=True):
        if isinstance(n, (Comment, Doctype)):
            continue
        P = list(n.parents)
        if any(p.name in ('script', 'style', 'template') or p.get('data-i') or p.get('translate') == 'no' or 'notranslate' in (p.get('class') or []) for p in P if p.name != '[document]'):
            continue
        t = re.sub(r'\\\(.*?\\\)|\$\$.*?\$\$', ' ', str(n), flags=re.S)
        if re.search(r'[^\W\d_]{3,}', t):
            C[re.sub(r'\d+', 'N', t.strip())[:90]].append(os.path.basename(f))
for k, v in sorted(C.items(), key=lambda x: -len(x[1])):
    print(len(v), v[0], '|', k)
print('belgisiz matn turi', len(C))
