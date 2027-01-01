# -*- coding: utf-8 -*-
"""1) 510 test savolining kaliti: data-a <-> izohdagi harf, uch tilda. 2) Hamma sahifa matnidagi sonli tengliklar (a·b/c = d) qayta hisoblanadi."""
from yol import BAZA, ILDIZ, NATIJA
import re, glob, json, os, sys, math, collections
from lxml import html as LH
R = ILDIZ + '/'; OUT = sys.argv[1]
def doc(p): return LH.document_fromstring(open(p, encoding='utf-8').read().encode(), parser=LH.HTMLParser(encoding='utf-8'))
def lug(p):
    f = R + 'js/til/' + os.path.basename(p)[:-5] + '.js'
    if not os.path.exists(f): return {}
    s = open(f, encoding='utf-8').read(); return json.loads(s[s.index('{'):s.rindex('}') + 1])
def N(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()
quiz, qx, eqs, eqx = [], [], 0, []
SUPT = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
def prep(s, en):
    s = re.sub(r'<sup>([^<]*)</sup>', r'^(\1)', s); s = re.sub(r'<[^>]+>', ' ', s); s = s.replace('&nbsp;', ' ').replace('&minus;', '−').replace('&middot;', '·')
    s = s.replace('{,}', ',').replace('\\,', ' ').replace('\\;', ' ').replace('\\cdot', '·').replace('\\times', '·').replace('\\approx', '≈').replace('\\left', '').replace('\\right', '')
    for _ in range(3): s = re.sub(r'\\d?frac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'\\text\{([^}]*)\}', r' \1 ', s); s = re.sub(r'\\(?:mathrm|sqrt)\{([^}]*)\}', lambda m: ('√(' + m[1] + ')') if 'sqrt' in m[0] else m[1], s)
    s = re.sub(r'\^\{([^}]*)\}', r'^(\1)', s); s = re.sub('([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)', lambda m: '^(' + m[1].translate(SUPT) + ')', s)
    s = re.sub(r'(?<=\d)[\u00a0\u202f ](?=\d{3}(?!\d))', '', s); s = re.sub(r'(?<=\d)[\u00a0\u202f ](?=\d{3}(?!\d))', '', s)
    s = s.replace('−', '-').replace('×', '·').replace('⋅', '·').replace(':', ' : ')
    return re.sub(r'(\d),(\d)', r'\1.\2', s) if not en else re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', s)
TOK = re.compile(r'\s*(\d+(?:\.\d+)?|[()+\-·/^√])')
def val(e):
    t, i = [], 0; e = e.strip()
    while i < len(e):
        m = TOK.match(e, i)
        if not m: return None
        t.append(m[1]); i = m.end()
        while i < len(e) and e[i].isspace(): i += 1
    py = ''.join({'·': '*', '^': '**', '√': 'math.sqrt'}.get(x, x if not re.match(r'\d', x) else str(float(x))) for x in t)
    if 'sqrt' in py and 'sqrt(' not in py: return None
    try: v = eval(py, {'math': math}); return float(v) if not isinstance(v, complex) else None
    except Exception: return None
EXPR = r'(?:[\d.()+\-·/^√]|\s(?=[\d()+\-·/^√]))+'
EQ = re.compile(r'(?<![\w.,^])(' + EXPR + r')\s*([=≈])\s*(' + EXPR + r')')
def tekshir(page, lang, s):
    global eqs
    t = prep(s, lang == 'en')
    # ketma-ket tengliklar: qismlarga bo'lib qo'shnilarini solishtirish
    parts = re.split(r'([=≈])', t)
    for i in range(0, len(parts) - 2, 2):
        a = re.search(r'(' + EXPR + r')\s*(?:[^\W\d_°%Ω/·²³]{0,6}(?:/[^\W\d_]{1,4})?|°C|%|Ω)?\s*$', parts[i]); b = re.match(r'\s*(' + EXPR + ')', parts[i + 2])
        if not a or not b: continue
        x, y = a[1].strip(), b[1].strip(); x = re.sub(r'^[)+·/^]+', '', x); 
        while x.count('(') < x.count(')'): 
            j = x.find(')'); x = x[j + 1:].lstrip('+·/^ ')
        while y.count('(') > y.count(')'): y = y[:y.rfind('(')].rstrip('+-·/^ √')
        x, y = x.strip().rstrip('+-·/^ '), y.strip().rstrip('+-·/^ ')
        if not re.search(r'[+\-·/^√]', x[1:] if x else '') and not re.search(r'[+\-·/^√]', y[1:] if y else ''): continue
        u, v = val(x), val(y)
        if u is None or v is None: continue
        eqs += 1
        if abs(u - v) > .02 * max(abs(u), abs(v), 1e-30):
            r = u / v if v else 0; lg = math.log10(abs(r)) if r else 9; eqx.append((page, lang, x, parts[i + 1], y, round(u, 6), round(v, 6), '10^n' if abs(lg - round(lg)) < .01 else '', N(s)[:200]))
def sahifa(p):
    global quiz, qx, eqs, eqx
    quiz, qx, eqs, eqx = [], [], 0, []
    d = doc(p); pg = os.path.basename(p); L = lug(p).get('sahifa', {})
    for q in d.xpath('//*[contains(concat(" ",@class," ")," quiz ")]//*[contains(concat(" ",@class," ")," q ")]'):
        if q.get('data-a') is None: continue
        a = int(q.get('data-a')); op = q.xpath('.//label/span'); fb = q.xpath('.//*[contains(@class,"fb")]'); r = {'p': pg, 'q': N(q.xpath('string(./p)')), 'a': a, 'o': [N(o.text_content()) for o in op], 'fb': N(fb[0].text_content()) if fb else ''}; quiz.append(r)
        if not 0 <= a < len(op): qx.append((pg, r['q'], 'indeks')); continue
        for l in ('uz', 'ru', 'en'):
            T = lambda e: N(L.get(l, {}).get(e.get('data-i'), '')) if l != 'uz' else N(e.text_content())
            ol, f = T(op[a])[:1], re.search(r'(?:javob|ответ|answer)\s*:?\s*([A-Z\u0410-\u0415])\b', T(fb[0])) if fb else None
            if L or l == 'uz':
                if fb and (not f or f[1] != ol): qx.append((pg, l, r['q'][:60], 'variant ' + ol, 'izohda ' + (f[1] if f else '—')))
                if len({T(o)[2:].strip() for o in op}) != len(op): qx.append((pg, l, r['q'][:60], 'takror variant'))
    seen = set()
    for e in d.xpath('//*[@data-i]'): seen.add(e.get('data-i'))
    if L:
        for e in d.xpath('//*[@data-i]'): tekshir(pg, 'uz', LH.tostring(e, encoding='unicode', with_tail=False))
        for l in ('ru', 'en'):
            for k in seen: tekshir(pg, l, L.get(l, {}).get(k, ''))
    else:
        for e in d.xpath('//p|//li|//td|//th|//h1|//h2|//h3|//h4|//summary|//figcaption|//*[contains(@class,"formula")]|//*[contains(@class,"sol")]/div|//dd'): tekshir(pg, 'uz', LH.tostring(e, encoding='unicode', with_tail=False))
    return quiz, qx, eqs, eqx
if __name__ == '__main__':
    import multiprocessing as mp
    with mp.Pool(4) as H: N_ = H.map(sahifa, sorted(glob.glob(R + '*.html')), chunksize=4)
    quiz, qx, eqs, eqx = [x for n in N_ for x in n[0]], [x for n in N_ for x in n[1]], sum(n[2] for n in N_), [x for n in N_ for x in n[3]]
    json.dump({'quiz': quiz, 'qx': qx, 'eqs': eqs, 'eqx': eqx}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
    print('test savollari', len(quiz), 'kalit nomuvofiqligi', len(qx)); [print('  ', *x) for x in qx[:20]]
    print('sonli tenglik', eqs, 'mos emas', len(eqx)); sn = set()
    for x in eqx:
        k = (x[0], x[2], x[4])
        if k in sn: continue
        sn.add(k); print('  ', *x[:8]) if len(sn) <= 70 else None
    print('noyob', len(sn))
