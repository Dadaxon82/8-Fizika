# -*- coding: utf-8 -*-
"""Tarjima mosligi, brauzersiz: python tarjima_mos.py [asl nusxa papkasi] [namuna soni]
1) o'zbekcha satrda atama bo'lsa, ruscha va inglizchasida loyihadagi atama bormi. Istisnolar xato degani emas, ular o'qib chiqiladi;
2) asl nusxa (dc4c609) papkasi berilsa: o'zbekcha matni o'zgargan, tarjimasi esa eskicha qolgan satrlar."""
from yol import BAZA, ILDIZ, NATIJA
import json, re, glob, os, sys, collections, difflib
R = ILDIZ; CH = NATIJA; ASL = sys.argv[1] if len(sys.argv) > 1 else ''; N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
A = [  # uz naqsh, ru naqsh, en naqsh
 (r"solishtirma qarshili",r"удельн\w+ сопротивлени",r"resistivit"),
 (r"solishtirma issiqlik sig",r"удельн\w+ теплоёмкост",r"specific heat"),
 (r"solishtirma yonish issiqlig",r"удельн\w+ теплот\w+ сгорани",r"specific (heat|energy)|heat of combustion|calorific|heating value"),
 (r"solishtirma erish issiqlig",r"удельн\w+ теплот\w+ плавлени",r"(specific )?latent heat|heat of fusion"),
 (r"iste['‘’ʻ]molchi",r"потребител|прибор",r"\bloads?\b|applianc|device|user"),
 (r"tok kuchi",r"сил\w* тока|\bток",r"current"),
 (r"kuchlanish",r"напряжени",r"voltage"),
 (r"(?<!solishtirma )qarshili[gk]",r"сопротивлени",r"resist"),
 (r"elektr maydon",r"электрическ\w+ пол|\bпол[еяюё]",r"field"),
 (r"magnit maydon",r"магнитн\w+ пол|\bпол[еяюё]",r"field"),
 (r"kuch chiziqlar",r"лини",r"lines?"),
 (r"quvvat",r"мощност",r"power"),
 (r"issiqlik miqdori",r"количеств\w+ теплот|теплот",r"heat"),
 (r"bug['‘’ʻ]lanish",r"испарени|парообразовани",r"evaporat|vapori[sz]"),
 (r"qaynash",r"кипени|кипит|кипячени",r"boil"),
 (r"kondensatsiya",r"конденсаци",r"condens"),
 (r"erish(?!i?sh)",r"плавлени|плавит|таяни|тае",r"melt|fusion"),
 (r"zichli[gk]",r"плотност",r"density"),
 (r"nisbiy namli",r"относительн\w+ влажност|влажност",r"humidity"),
 (r"yerga ulash",r"заземл",r"earth"),
 (r"qisqa tutash",r"коротк\w+ замыкани|закорот|КЗ",r"short[- ]circuit|short circuit|shorted|short"),
 (r"eruvchan saqlagich",r"предохранител",r"fuse"),
 (r"\bHUQ\b|\bUZO\b",r"УЗО",r"RCD"),
 (r"g['‘’ʻ]altak",r"катушк",r"coil|solenoid|reel"),
 (r"chulg['‘’ʻ]am",r"обмотк|спирал|катушк|виток|витк",r"winding|coil|turn"),
 (r"elektromagnit(?! (hodisa|induk|to['‘’ʻ]lqin|nurl|maydon|ta))",r"электромагнит",r"electromagnet"),
 (r"o['‘’ʻ]tkazgich",r"проводник|провод",r"conduct|wire"),
 (r"dielektrik",r"диэлектрик",r"insulat|dielectric"),
 (r"zaryad(?!lovchi)",r"заряд|заряж|разряд|электриз",r"charg"),
 (r"foydali ish koeffitsiyent|\bFIK\b",r"КПД|коэффициент полезного действия",r"efficien"),
 (r"ketma-ket",r"последовательн|подряд|один за другим|одну за другой|поочерёдно|по очереди",r"series|one after|in a row|consecutive|in turn"),
 (r"parallel",r"параллельн",r"parallel"),
 (r"o['‘’ʻ]zgaruvchan tok",r"переменн\w+ ток",r"alternating|\bAC\b|a\.c\."),
 (r"o['‘’ʻ]zgarmas tok",r"постоянн\w+ ток",r"direct|\bDC\b|d\.c\.|constant current|steady"),
 (r"aralashma",r"смес",r"mixture|mix"),
 (r"ichki energiya",r"внутренн\w+ энерги",r"internal energy"),
 (r"issiqlik o['‘’ʻ]tkazuvchan",r"теплопроводност|теплопровод",r"conduct"),
 (r"konveksiya",r"конвекци",r"convect"),
 (r"nurlanish",r"излучени",r"radiat|emission"),
 (r"tebranish",r"колебани|колебл",r"vibrat|oscillat"),
 (r"\bdavr\b(?! )",r"период",r"period"),
 (r"chastota",r"частот",r"frequenc"),
]
c = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip(); norm = lambda x: re.sub(r'\W+', '', x).lower()
def lug(r, p):
    f = f'{r}/js/til/{p}.js'
    if not r or not os.path.exists(f): return {b: {'ru': {}, 'en': {}} for b in ('sahifa', 'ui')}
    s = open(f, encoding='utf-8').read(); return json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
def uzb(r, p):
    f = f'{r}/{p}.html'
    if not r or not os.path.exists(f): return {}
    h = open(f, encoding='utf-8').read(); return {m[2]: c(h[m.end():h.find('</' + m[1] + '>', m.end())]) for m in re.finditer(r'<(\w+)[^>]*\bdata-i="([0-9a-f]{8})"[^>]*>', h)}
IST = collections.defaultdict(dict); ERG = {}; n = 0
for f in sorted(glob.glob(R + '/js/til/*.js')):
    p = os.path.basename(f)[:-3]; L, E, U, UE = lug(R, p), lug(ASL, p), uzb(R, p), uzb(ASL, p)
    for b in ('sahifa', 'ui'):
        for t in ('ru', 'en'):
            V = collections.defaultdict(list)
            for k, v in E[b][t].items(): V[c(v)].append(UE.get(k, '') if b == 'sahifa' else c(k))
            for k, v in L[b][t].items():
                u = U.get(k) if b == 'sahifa' else c(k); x = c(v)
                if not u or E[b][t].get(k) == v: continue
                n += 1
                for i, a in enumerate(A):
                    if re.search(a[0], u, re.I) and not re.search(a[1 if t == 'ru' else 2], x, re.I): IST[(i, t)].setdefault((u, x), []).append(p)
                e = [q for q in V.get(x, []) if q] if k not in E[b][t] and len(x) > 12 else []
                if e and norm(u) not in map(norm, e): ERG.setdefault((max(e, key=lambda q: difflib.SequenceMatcher(None, q, u).ratio()), u), {})[t] = [x, p]
soni = sum(len(v) for v in IST.values()); print(n, 'satr;', len(A), 'atama;', soni, 'istisno;', len(ERG), 'satrda tarjima eskicha' if ASL else '(asl nusxa berilmagan)')
for (i, t), v in sorted(IST.items()):
    print(f'## {A[i][0]} {t}: {len(v)}'); [print('  ', ps[0], len(ps), '|', u[:150], '->', x[:170]) for (u, x), ps in list(v.items())[:N]]
for (e, u), v in ERG.items(): print('ESKI', e[:200], '\n YANGI', u[:200], '\n ', ' | '.join(f'{t}: {x[0][:200]} ({x[1]})' for t, x in v.items()))
json.dump({'satr': n, 'atama': len(A), 'istisno': [[A[i][0], t, u, x, ps] for (i, t), v in IST.items() for (u, x), ps in v.items()], 'eskicha': [[e, u, v] for (e, u), v in ERG.items()]}, open(os.path.join(CH, 'tarjima-mos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
