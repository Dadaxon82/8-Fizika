# -*- coding: utf-8 -*-
"""Masalalar banki + qo'shimcha + bob nazorati: data-ans javoblari yechim matnida bormi, savoldagi sonlar yechimda ishlatilganmi."""
from yol import BAZA, ILDIZ, NATIJA
import re, glob, os, json, sys, collections
from lxml import html as LH
R = ILDIZ + '/'
def doc(p): return LH.document_fromstring(open(p, encoding='utf-8').read().encode(), parser=LH.HTMLParser(encoding='utf-8'))
N = lambda s: re.sub(r'\s+', ' ', s or '').strip(); SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
def nums(s):
    s = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r' \1 / \2 ', s.replace('{,}', ',').replace('\\,', ' ').replace('\\cdot', '·')); s = re.sub(r'(?<=\d)[\u00a0\u202f ](?=\d{3}(?!\d))', '', s); s = re.sub(r'(?<=\d)[\u00a0\u202f ](?=\d{3}(?!\d))', '', s)
    s = re.sub(r'10\^\{?([-−]?\d+)\}?', lambda m: '10^' + m[1].replace('−', '-'), s); s = re.sub('10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '10^' + m[1].translate(SUP), s); o = []
    for m in re.finditer(r'(\d+(?:[.,]\d+)?)(?:\s*·\s*10\^(-?\d+))?', s): o.append(float(m[1].replace(',', '.')) * 10 ** int(m[2] or 0))
    return o
cnt = collections.Counter(); bad = []; attrs = collections.Counter()
for p in sorted(glob.glob(R + '*.html')):
    d = doc(p); pg = os.path.basename(p)
    for s in d.xpath('//*[contains(concat(" ",@class," ")," sub ")][@data-ans]'):
        a = s.get('data-ans'); cnt[(re.sub(r'-\d.*', '', pg[:-5]))] += 1
        for k in s.keys(): attrs[k] += 1
        J = json.loads(a); sol = s.xpath('.//details') or s.xpath('ancestor::article//details'); t = ' '.join(N(x.text_content()) for x in sol); q = ' '.join(N(x.text_content()) for x in s.xpath('.//*[contains(@class,"bq")]')) or N(s.text_content()); ident = (s.xpath('ancestor::article/@id') or [''])[0]
        for r in J:
            if 'c' in r:
                cnt['tanlov'] += 1; op = [N(x.text_content()) for x in s.xpath('.//select/option[@value!=""]')] or [N(x.text_content()) for x in s.xpath('.//input[@type="radio"]/..')]
                if op and not 0 <= r['c'] < len(op): bad.append((pg, ident, 'indeks', a, len(op)))
                elif op:
                    L = op[r['c']]; m = re.match(r'([A-EА-Е])\)', L); f = re.search(r'(?:javob|Javob)[^A-E]{0,4}([A-E])\b', t)
                    if f and m and f[1] != m[1]: bad.append((pg, ident, 'harf', L[:60], t[:120]))
            elif 'v' in r:
                cnt['sonli'] += 1; v = abs(r['v'])
                if v == 0: cnt['nol javob'] += 1; continue
                if not any(abs(x - v) <= abs(v) * .02 + 1e-12 or any(abs(x * 10 ** k - v) <= abs(v) * .02 for k in (-9, -6, -3, 3, 6, 9)) for x in nums(t)): bad.append((pg, ident, s.get('data-b'), json.dumps(r, ensure_ascii=False)[:90], q[:170], '||', t[:220]))
            else: cnt['boshqa ' + ','.join(r)] += 1
print(cnt.most_common(12)); print(attrs); print('javobi yechimda topilmagan', len(bad)); [print('  ', *b) for b in bad[:25]]
