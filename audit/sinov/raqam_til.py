# -*- coding: utf-8 -*-
"""Uch tilda sonlar tengligi: 153 asosiy + 3 sinov sahifasidagi har bir data-i xatboshisida o'zbekcha matn, RU va EN tarjimadagi sonlar to'plami bir xilmi.
Sana, tartib raqami va so'z bilan yozilgan sonlar farqi alohida ko'rib chiqiladi. Ishlatish: python raqam_til.py <loyiha> <natija.json>"""
import collections, glob, json, os, re, sys
from lxml import html as LH
R, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2]; SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
def doc(p): return LH.document_fromstring(open(p, encoding='utf-8').read().encode(), parser=LH.HTMLParser(encoding='utf-8'))
def son(s, en):
    s = re.sub(r'<span class="num">\d+</span>', ' ', s); s = re.sub(r'<sup>([^<]*)</sup>', r'^\1', s); s = re.sub(r'<[^>]+>', ' ', s).replace('&nbsp;', ' ').replace('&minus;', '−').replace('&thinsp;', ' ')
    s = s.replace('{,}', '.' if en else ',').replace('{.}', '.').replace('\\,', ' ').replace('\\;', ' ').replace('−', '-').replace('–', '-'); s = re.sub('([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)', lambda m: '^' + m[1].translate(SUP), s)
    for _ in range(3): s = re.sub(r'(?<=\d)[\u00a0\u202f\u2009 ](?=\d{3}(?!\d))', '', s)
    if en: s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', s)
    s = re.sub(r'(?<=\d),(?=\d)', '.', s); return sorted(float(x) for x in re.findall(r'\d+(?:\.\d+)?', s))
X, n = [], 0
for p in sorted(glob.glob(R + '*.html')):
    b = os.path.basename(p)[:-5]; f = R + f'js/til/{b}.js'
    if not os.path.exists(f): continue
    s = open(f, encoding='utf-8').read(); L = json.JSONDecoder().raw_decode(s, s.index('{'))[0]['sahifa']; d = doc(p)
    for e in d.xpath('//*[@data-i]'):
        uz = LH.tostring(e, encoding='unicode', with_tail=False); uz = re.sub(r'^<[^>]+>|</\w+>$', '', uz); k = e.get('data-i'); a = son(uz, False)
        for t in ('ru', 'en'):
            v = L[t].get(k)
            if v is None: continue
            n += 1; c = son(v, t == 'en')
            if a != c: X.append(dict(sahifa=b, kalit=k, til=t, uz=re.sub(r'<[^>]+>', '', uz)[:300], tarjima=re.sub(r'<[^>]+>', '', v)[:300], farq_uz=[x for x in (collections.Counter(a) - collections.Counter(c)).elements()], farq_t=[x for x in (collections.Counter(c) - collections.Counter(a)).elements()]))
json.dump(dict(solishtirildi=n, farq=X), open(OUT, 'w', encoding='utf-8'), ensure_ascii=False); print('solishtirildi', n, 'farq', len(X), collections.Counter(x['til'] for x in X))
for x in X[:0]: print(x)
