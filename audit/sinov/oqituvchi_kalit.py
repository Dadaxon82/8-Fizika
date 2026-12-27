# -*- coding: utf-8 -*-
"""O'qituvchi sahifalaridagi «N-mashq | javob» kaliti hozirgi mashq daftaridagi javob bilan solishtiriladi; mos kelmasa, shu javobli hozirgi mashq yoki masala qidiriladi.
python oqituvchi_kalit.py <ildiz> <uch.json> <fizika.json> <chiqish.json>"""
import html, json, re, sys
ROOT, UCH, FIZ, OUT = sys.argv[1:5]; U = json.load(open(UCH, encoding='utf-8')); FZ = {r['bet'] + ':' + r['id']: r for r in json.load(open(FIZ, encoding='utf-8'))}
norm = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip(); APO = lambda s: re.sub("[‘’ʻʼ`´']", "'", s)
SI = {'mm': 1e-3, 'cm': 1e-2, 'km': 1e3, 'kJ': 1e3, 'MJ': 1e6, 'kW': 1e3, 'mA': 1e-3, 'kWh': 3.6e6, 'mg': 1e-3, 'kg': 1e3, 'g': 1, 'min': 60, 'soat': 3600, 'h': 3600, 'mN': 1e-3, 'μT': 1e-6, 'mT': 1e-3, 'kN/C': 1e3, 'nC': 1e-9, 'marta': 1, 'ta': 1, 'milliard': 1e9}
def son(t):
    """matndagi birinchi son va birlik -> SI ga yaqin son"""
    m = re.search(r'(-?\d[\d  ]*(?:,\d+)?)(?:·10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?\s*([A-Za-zμΩ°%/().·²³]*)', t)
    if not m: return None
    v = float(re.sub(r'[  ]', '', m[1]).replace(',', '.')); e = m[2]
    if e: v *= 10 ** int(e.translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹', '-0123456789')))
    return v, m[3], v * SI.get(m[3], 1)
def yaqin(a, b): return a is not None and b is not None and (a == b or abs(a - b) <= .02 * max(abs(a), abs(b)))
def javob(k):
    f = FZ.get(k)
    if not f or f.get('javob') is None: return None
    return f['javob'], f['birlik'], f['javob'] * SI.get(f['birlik'], 1)
R = []
for mv in U:
    h = open(f'{ROOT}/mavzu-{mv}-oqituvchi.html', encoding='utf-8').read()
    for tr in re.findall(r'<tr>(.*?)</tr>', h, re.S):
        c = [norm(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', tr, re.S)]
        if len(c) < 4: continue
        m = re.match(r'(\d+)-mashq\b', c[1])
        if not m or APO(c[0]) not in ("Qo'llash", 'Tahlil qilish', 'Baholash', 'Yaratish', 'Tushunish', 'Bilish'): continue
        s = son(c[2])
        if not s: continue
        k = f'mashq-{mv}:W{m[1]}'; j = javob(k); M = next((x for x in U[mv]['top']['mashq-' + mv]['M'] if x['id'] == 'W' + m[1]), None)
        mos = bool(j) and (yaqin(s[2], j[2]) or yaqin(s[0], j[0]))
        nomzod = [q for q in FZ if q.split(':')[0] in ('mashq-' + mv, 'masala-' + mv) and javob(q) and yaqin(s[2], javob(q)[2]) and (s[1] == javob(q)[1] or s[1] in SI)]
        R.append(dict(sahifa=f'mavzu-{mv}-oqituvchi', qator=c[0], mashq='W' + m[1], kalit=c[2], hozirgi=(M or {}).get('nom', ['—'])[0], javob=(f'{j[0]:.4g} {j[1]}'.replace('.', ',') if j else 'sonli javobi yo‘q'), mos=mos, nomzod=nomzod[:3]))
json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('kalit qatori', len(R), 'mos', sum(r['mos'] for r in R), 'mos emas', sum(not r['mos'] for r in R), 'sahifa', len({r['sahifa'] for r in R if not r['mos']}))
for r in R: print('MOS ' if r['mos'] else 'ZID ', r['sahifa'], r['mashq'], '| kalit', r['kalit'], '| hozir', r['hozirgi'], ':', r['javob'], '| shu javobli', r['nomzod'])
