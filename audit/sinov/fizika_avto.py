# -*- coding: utf-8 -*-
"""1122 topshiriqni mustaqil qayta hisoblash (loyiha kodidan foydalanmaydi).
Tekshiradi: SI ga o'tkazish, formula qiymati, o'lchamlik, yechimdagi yakuniy son, «yangi» javobi, uch tildagi sonlar, tanlov sharti (chek), javob indekslari.
Ishlatish: python -X utf8 fizika_avto.py top.json natija.json"""
import json, math, re, sys, collections, unicodedata
D = json.load(open(sys.argv[1], encoding='utf-8')); OUT = sys.argv[2]
# ---- birliklar: (ko'paytiruvchi, [m kg s A mol K])
B = {}
def U(d, **k):
    for n, f in k.items(): B[n] = (f, d)
Z = (0,) * 6
def d(m=0, kg=0, s=0, a=0, mol=0, K=0): return (m, kg, s, a, mol, K)
B.update({'m': (1, d(1)), 'cm': (.01, d(1)), 'mm': (1e-3, d(1)), 'μm': (1e-6, d(1)), 'nm': (1e-9, d(1)), 'pm': (1e-12, d(1)), 'km': (1e3, d(1)), 'dm': (.1, d(1)),
 'kg': (1, d(0, 1)), 'g': (1e-3, d(0, 1)), 'mg': (1e-6, d(0, 1)), 't': (1e3, d(0, 1)), 's': (1, d(0, 0, 1)), 'ms': (1e-3, d(0, 0, 1)), 'min': (60, d(0, 0, 1)), 'h': (3600, d(0, 0, 1)), 'soat': (3600, d(0, 0, 1)), 'yil': (365.25 * 86400, d(0, 0, 1)), 'kun': (86400, d(0, 0, 1)), 'sutka': (86400, d(0, 0, 1)), 'μs': (1e-6, d(0, 0, 1)),
 'A': (1, d(0, 0, 0, 1)), 'mA': (1e-3, d(0, 0, 0, 1)), 'μA': (1e-6, d(0, 0, 0, 1)), 'kA': (1e3, d(0, 0, 0, 1)), 'C': (1, d(0, 0, 1, 1)), 'nC': (1e-9, d(0, 0, 1, 1)), 'μC': (1e-6, d(0, 0, 1, 1)), 'pC': (1e-12, d(0, 0, 1, 1)), 'mC': (1e-3, d(0, 0, 1, 1)),
 'V': (1, d(2, 1, -3, -1)), 'kV': (1e3, d(2, 1, -3, -1)), 'mV': (1e-3, d(2, 1, -3, -1)), 'MV': (1e6, d(2, 1, -3, -1)), 'Ω': (1, d(2, 1, -3, -2)), 'kΩ': (1e3, d(2, 1, -3, -2)), 'MΩ': (1e6, d(2, 1, -3, -2)),
 'N': (1, d(1, 1, -2)), 'mN': (1e-3, d(1, 1, -2)), 'kN': (1e3, d(1, 1, -2)), 'μN': (1e-6, d(1, 1, -2)), 'nN': (1e-9, d(1, 1, -2)), 'Pa': (1, d(-1, 1, -2)), 'hPa': (100, d(-1, 1, -2)), 'kPa': (1e3, d(-1, 1, -2)),
 'J': (1, d(2, 1, -2)), 'kJ': (1e3, d(2, 1, -2)), 'MJ': (1e6, d(2, 1, -2)), 'GJ': (1e9, d(2, 1, -2)), 'mJ': (1e-3, d(2, 1, -2)), 'Wh': (3600, d(2, 1, -2)), 'kWh': (3.6e6, d(2, 1, -2)), 'MWh': (3.6e9, d(2, 1, -2)), 'GWh': (3.6e12, d(2, 1, -2)),
 'W': (1, d(2, 1, -3)), 'kW': (1e3, d(2, 1, -3)), 'MW': (1e6, d(2, 1, -3)), 'mW': (1e-3, d(2, 1, -3)), 'GW': (1e9, d(2, 1, -3)), 'T': (1, d(0, 1, -2, -1)), 'mT': (1e-3, d(0, 1, -2, -1)), 'μT': (1e-6, d(0, 1, -2, -1)), 'Hz': (1, d(0, 0, -1)), 'kHz': (1e3, d(0, 0, -1)),
 'mol': (1, d(0, 0, 0, 0, 1)), 'K': (1, d(0, 0, 0, 0, 0, 1)), '°C': (1, d(0, 0, 0, 0, 0, 1)), 'Ah': (3600, d(0, 0, 1, 1)), 'mAh': (3.6, d(0, 0, 1, 1)), '1': (1, Z), '%': (.01, Z), '°': (1, Z), 'l': (1e-3, d(3)), 'ml': (1e-6, d(3)), 'som': (1, Z), 'ta': (1, Z), 'kvadrat': (1, Z)})
SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺', '0123456789-+')
def unit(u):
    u = u.strip().replace('kW·h', 'kWh').replace('A·h', 'Ah').replace('mA·h', 'mAh').replace('W·h', 'Wh').replace('Ω·mm²/m', 'Ω·mm²·m⁻¹')
    if u in B: return B[u]
    f, dim = 1.0, [0] * 6; sign = 1
    for tk in re.findall(r'[^·/()]+|/', u):
        if tk == '/': sign = -1; continue
        m = re.fullmatch(r'(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)?', tk); n = int((m[2] or '1').translate(SUP)) if m[2] else 1
        if m[1] not in B: raise KeyError('birlik ' + tk)
        g, e = B[m[1]]; f *= g ** (n * sign); dim = [x + y * n * sign for x, y in zip(dim, e)]
    return f, tuple(dim)
# ---- ifoda: o'z tahlilchisi. qiymat (son, o'lchamlik) juftligi
class P:
    def __init__(s, t, sy): s.t = t; s.i = 0; s.sy = sorted(sy, key=len, reverse=True); s.v = sy
    def ws(s):
        while s.i < len(s.t) and s.t[s.i].isspace(): s.i += 1
    def pk(s, x): s.ws(); return s.t.startswith(x, s.i)
    def eat(s, x):
        if s.pk(x): s.i += len(x); return True
        return False
    def E(s):
        a = s.T()
        while True:
            if s.eat('+'): b = s.T(); a = (a[0] + b[0], s.same(a, b))
            elif s.eat('-') or s.eat('−'): b = s.T(); a = (a[0] - b[0], s.same(a, b))
            else: return a
    def same(s, a, b):
        if a[1] is None: return b[1]
        if b[1] is None: return a[1]
        if a[1] != b[1]: raise ValueError(f'har xil o‘lchamlik qo‘shildi: {a[1]} va {b[1]}')
        return a[1]
    def T(s):
        a = s.F()
        while True:
            if s.eat('*') or s.eat('·'): b = s.F(); a = (a[0] * b[0], s.mul(a, b, 1))
            elif s.eat('/'): b = s.F(); a = (a[0] / b[0], s.mul(a, b, -1))
            else: return a
    def mul(s, a, b, k):
        x, y = a[1] or Z, b[1] or Z
        return None if a[1] is None and b[1] is None else tuple(p + k * q for p, q in zip(x, y))
    def F(s):
        if s.eat('-') or s.eat('−'): a = s.F(); return (-a[0], a[1])
        a = s.A()
        if s.eat('^'):
            b = s.F(); n = b[0]; return (a[0] ** n, None if a[1] is None else tuple(x * n for x in a[1]))
        return a
    def A(s):
        s.ws()
        if s.eat('('):
            a = s.E()
            if not s.eat(')'): raise ValueError('qavs')
            return a
        for fn in ('sqrt', '√'):
            if s.eat(fn): a = s.A(); return (math.sqrt(a[0]), None if a[1] is None else tuple(x / 2 for x in a[1]))
        m = re.compile(r'(?:\d+(?:[.,]\d+)?|\.\d+)(?:[eE][-+]?\d+)?').match(s.t, s.i)
        if m: s.i = m.end(); return (float(m[0].replace(',', '.')), None)
        for k in s.sy:
            if s.t.startswith(k, s.i): s.i += len(k); return s.v[k]
        if s.eat('π'): return (math.pi, None)
        raise ValueError('belgi: ' + s.t[s.i:s.i + 8])
def ev(t, sy):
    p = P(t, sy); r = p.E(); p.ws()
    if p.i != len(p.t): raise ValueError('qoldiq: ' + p.t[p.i:])
    return r
# ---- matndagi sonlar
def norm_txt(s, en=False):
    s = re.sub(r'<[^>]+>', ' ', s); s = s.replace('{,}', ',').replace('\\,', ' ').replace('\\;', ' ')
    s = re.sub(r'\\dfrac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}', r' (\1)/(\2) ', s); s = re.sub(r'\\text\{([^}]*)\}', r' \1 ', s)
    s = re.sub(r'(\d)[\u00a0\u202f ](?=\d{3}(?!\d))', r'\1', s); s = re.sub(r'(\d)[\u00a0\u202f ](?=\d{3}(?!\d))', r'\1', s)
    if en: s = re.sub(r'(\d)\.(\d)', r'\1,\2', s)
    s = re.sub(r'\^\{?([-−]?\d+)\}?', lambda m: '^' + m[1].replace('−', '-'), s)
    s = re.sub(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '10^' + m[1].translate(SUP), s)
    return s.replace('\\cdot', '·').replace('−', '-')
NUM = re.compile(r'(?<![\w,^])(\d+(?:,\d+)?)(?:\s*·\s*10\^(-?\d+))?|(?<![\w,])10\^(-?\d+)')
def sonlar(s, en=False):
    out = []
    for m in NUM.finditer(norm_txt(s, en)):
        if m[3] is not None: out.append(10.0 ** int(m[3]))
        else: out.append(float(m[1].replace(',', '.')) * (10.0 ** int(m[2]) if m[2] else 1))
    return out
def yaqin(a, b, t=.03): return a == b or (b and abs(a - b) <= abs(b) * t) or abs(a - b) < 1e-15
R, stat = [], collections.Counter()
for mv in sorted(D, key=lambda s: [int(x) for x in s.split('-')]):
    for bet, tp in D[mv]['top'].items():
        for q in tp['M']:
            e = []; r = {'bet': bet, 'id': q['id'], 'tur': q['tur'], 'd': q['d'], 'nom': q['nom'][0], 'shart': ' '.join(g[0] for g in q['gap'])}; stat['jami'] += 1
            for l, nm in ((1, 'ru'), (2, 'en')):
                a, b = sorted(sonlar(' '.join(g[0] for g in q['gap']))), sorted(sonlar(' '.join(g[l] for g in q['gap']), l == 2))
                if a != b: e.append(f'shartdagi sonlar {nm} da farqli: uz={a} {nm}={b}')
                for f in ('yechim', 'xato'):
                    a, b = sorted(sonlar(q[f][0])), sorted(sonlar(q[f][l], l == 2))
                    if a != b: e.append(f'{f} sonlari {nm} da farqli: uz={a} {nm}={b}')
                for i, y in enumerate(q['yordam']):
                    a, b = sorted(sonlar(y[0])), sorted(sonlar(y[l], l == 2))
                    if a != b: e.append(f'yordam{i + 1} sonlari {nm} da farqli: uz={a} {nm}={b}')
                y = q['yangi']; fld = 'shart' if 'shart' in y else 's'; a, b = sorted(sonlar(y[fld][0])), sorted(sonlar(y[fld][l], l == 2))
                if a != b: e.append(f'yangi savol sonlari {nm} da farqli: uz={a} {nm}={b}')
            M = q.get('model')
            if M:
                stat['sonli'] += 1
                try:
                    sy = {}
                    for b in M['ber']:
                        f, dm = unit(b['u'])
                        if not yaqin(b['v'] * f, b['si'], 1e-6): e.append(f"SI: {b['s']} = {b['v']} {b['u']} -> {b['v'] * f:g}, faylda {b['si']:g}")
                        sy[b['s']] = (b['si'], dm)
                    if 'Δt' not in sy and 't₁' in sy and 't₂' in sy: sy['Δt'] = (sy['t₂'][0] - sy['t₁'][0], sy['t₁'][1])
                    if 'Δt' not in sy and 't1' in sy and 't2' in sy: sy['Δt'] = (sy['t2'][0] - sy['t1'][0], sy['t1'][1])
                    fx, dx = unit(M['x']['u'])
                    try: val, dim = ev(M['ifoda'], sy)
                    except ValueError as x:
                        e.append('ifoda: ' + str(x)); val, dim = ev(M['ifoda'], {k: (v[0], None) for k, v in sy.items()})
                    dim = tuple(round(x, 6) + 0 for x in (dim or Z)); r['ifoda'] = M['x']['s'] + ' = ' + M['ifoda']; r['javob'] = val / fx; r['birlik'] = M['x']['u']; r['berilgan'] = '; '.join(f"{b['s']} = {b['v']:g} {b['u']}" for b in M['ber'])
                    if dim != tuple(float(x) for x in dx): e.append(f"o‘lchamlik: ifoda {dim}, javob birligi {M['x']['u']} {dx}")
                    # yechimdagi yakuniy son
                    for l, nm in enumerate(('uz', 'ru', 'en')):
                        s = sonlar(q['yechim'][l], l == 2)
                        if q['tur'] != 'ijod' and not any(yaqin(x, val / fx) or yaqin(x, val) for x in s): e.append(f'yechim {nm}: {val / fx:.6g} {M["x"]["u"]} topilmadi')
                    # shartda berilgan qiymatlar bormi
                    sn = sonlar(r['shart'])
                    yo = [b['s'] for b in M['ber'] if not any(yaqin(x, b['v'], 1e-6) or yaqin(x, b['si'], 1e-6) for x in sn)]
                    if yo and q['tur'] not in ('tajriba', 'ijod', 'grafik'): r['shartda_yoq'] = yo
                    y = q['yangi']
                    if 'javob' in y:
                        # Savol matnidagi son qaysi birlikda yozilgan bo'lsa (masalan, 1,5 h), o'sha birlik SI ga o'tkaziladi. Fayldagi son ba'zan SI da, ba'zan matndagidek saqlangan, shuning uchun talqin matndan olinadi.
                        stat['yangi'] += 1; sy2 = sonlar(y['shart'][0]); w = {b['s']: b['si'] for b in M['ber']}; bu = {b['s']: b['u'] for b in M['ber']}; tal = {}
                        for k, v in y['ber'].items():
                            fk = unit(bu[k])[0] if k in bu else 1; xom, sida = any(yaqin(z, v, 1e-4) for z in sy2), any(yaqin(z, v / fk, 1e-4) for z in sy2)
                            asos = re.search(re.escape(f'{v:g}'.replace('.', ',')) + r'\s*(?:kg|m|W|V|A|N|J|C|T|Ω)(?![A-Za-z²³/·])', y['shart'][0])  # matnda asosiy birlik yozilgan bo'lsa (0,3 kg; 400 W), son allaqachon SI da
                            tal[k] = '' if fk == 1 else 'matndagi birlikda' if xom and not sida and not asos else 'SI da'; w[k] = v * fk if tal[k] == 'matndagi birlikda' else v
                        if 'Δt' not in y['ber'] and 't1' in w and 't2' in w: w['Δt'] = w['t2'] - w['t1']
                        v2 = ev(M['ifoda'], {k: (v, None) for k, v in w.items()})[0] / fx; r['yangi_javob'], r['yangi_saqlangan'], r['yangi_shart'], r['yangi_talqin'] = v2, y['javob'], y['shart'][0], tal
                        if not yaqin(abs(v2), abs(y['javob']), .003): r['yangi_xato'] = f"to‘g‘ri javob {v2:.6g} {M['x']['u']}, faylda {y['javob']:.6g}"
                    if 'chek' in q:
                        c = q['chek']; r['chek'] = [c['lo'], c['hi']]
                        if not c['lo'] <= abs(val) / fx <= c['hi'] and not c['lo'] <= abs(val) <= c['hi']: r['chek_xato'] = f"namunaviy yechim {val / fx:.4g} {M['x']['u']}, talab {c['lo']:g}…{c['hi']:g}"
                except Exception as x: e.append('HISOBLANMADI: ' + repr(x)[:160])
            for s in q.get('sifat', []):
                if not 0 <= s['t'] < len(s['v']): e.append('sifat javob indeksi')
                if len({v[0] for v in s['v']}) != len(s['v']): e.append('takror variant')
            if q.get('xulosa') and not 0 <= q['xulosa']['t'] < len(q['xulosa']['v']): e.append('xulosa javob indeksi')
            r['xato'] = e; R.append(r)
json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
print(dict(stat), '| xatoli topshiriq', sum(bool(r['xato']) for r in R), '| namunasi shartga zid (chek)', sum('chek_xato' in r for r in R), '| «yangi» savolda saqlangan javob xato', sum('yangi_xato' in r for r in R), '| shartda qiymat ko‘rinmagan', sum('shartda_yoq' in r for r in R))
c = collections.Counter(re.sub(r'[-\d.,\[\]e+ ]+', ' ', x)[:60] for r in R for x in r['xato']); [print(n, k) for k, n in c.most_common(40)]
