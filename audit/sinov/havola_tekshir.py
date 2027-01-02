# -*- coding: utf-8 -*-
"""8-Fizika statik auditi: sahifalar, havolalar, nishonlar, takroriy id, lug'at kalitlari, audio xaritasi.
Loyihaga hech narsa yozmaydi. Natija: --out papkasidagi JSON.
Ishlatish: python -X utf8 havola_tekshir.py <loyiha papkasi> --out <papka>"""
import argparse, collections, json, os, re, sys, time
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import unquote, urlsplit
from lxml import html as LH

ap = argparse.ArgumentParser(); ap.add_argument('root'); ap.add_argument('--out', required=True); a = ap.parse_args()
ROOT = os.path.abspath(a.root); OUT = a.out; os.makedirs(OUT, exist_ok=True)
T0 = time.time()
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()

FILES = {}
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if x not in ('.git', 'audit')]
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), ROOT).replace('\\', '/'); FILES[p] = os.path.getsize(os.path.join(d, f))
LOWER = {p.lower(): p for p in FILES}
HTMLS = sorted(p for p in FILES if p.endswith('.html') and '/' not in p)

def guruh(p):
    n = p[:-5]
    m = re.fullmatch(r'mavzu-(\d)-(\d+)', n)
    if m: return 'mavzu', m[1], f'{m[1]}.{m[2]}'
    m = re.fullmatch(r'mashq-(\d)-(\d+)', n)
    if m: return 'mashq', m[1], f'{m[1]}.{m[2]}'
    m = re.fullmatch(r'masala-(\d)-(\d+)', n)
    if m: return 'masala', m[1], f'{m[1]}.{m[2]}'
    m = re.fullmatch(r'mavzu-(\d)-(\d+)-oqituvchi', n)
    if m: return 'oqituvchi', m[1], f'{m[1]}.{m[2]}'
    m = re.fullmatch(r'qoshimcha-(\d)-(\d+)', n)
    if m: return 'qoshimcha-mavzu', m[1], f'{m[1]}.{m[2]}'
    m = re.fullmatch(r'lab-(\d)-(\d+)', n)
    if m: return 'alohida-lab', m[1], f'{m[1]}.{m[2]}'
    m = re.fullmatch(r'bob-(\d)', n)
    if m: return 'bob', m[1], ''
    m = re.fullmatch(r'namuna-(\d)-(\d+)(-oqituvchi)?', n)
    if m: return 'namuna', m[1], f'{m[1]}.{m[2]}'
    return 'umumiy', '', ''

def lugat(p):
    s = rd(p).strip(); i = s.index('{'); return json.loads(s[i:].rstrip().rstrip(';'))

def bir(p):
    s = rd(p); doc = LH.document_fromstring(s.encode('utf-8'), parser=LH.HTMLParser(encoding='utf-8'))
    g, bob, mv = guruh(p); r = {'p': p, 'g': g, 'bob': bob, 'mavzu': mv, 'bytes': len(s.encode('utf-8'))}
    r['title'] = (doc.findtext('.//title') or '').strip()
    ids = collections.Counter(e.get('id') for e in doc.iter() if isinstance(e.tag, str) and e.get('id'))
    r['ids'] = sorted(ids); r['dup'] = {k: v for k, v in ids.items() if v > 1}
    r['lang_switch'] = len(doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," lang-switch ")]'))
    r['scripts'] = [x.get('src') for x in doc.iter('script') if x.get('src')]
    r['til'] = [x.split('?')[0] for x in r['scripts'] if '/til/' in x]; r['ovoz'] = [x.split('?')[0] for x in r['scripts'] if '/ovoz/' in x]
    r['nl'] = [e.get('data-lab') for e in doc.iter() if isinstance(e.tag, str) and e.get('data-lab') is not None]
    r['v3'] = [e.get('data-scene') for e in doc.iter() if isinstance(e.tag, str) and e.get('data-scene')]
    r['iframe'] = [e.get('src') or e.get('data-src') for e in doc.iter('iframe')]
    r['listen'] = len(doc.xpath('//*[@data-f8-listen]')); r['tour'] = len(doc.xpath('//*[@data-tour]')); r['dv'] = len(doc.xpath('//*[@data-v]'))
    r['uz_majbur'] = "localStorage.setItem('f8-lang','uz')" in s
    # havolalar
    links = []
    for e in doc.iter():
        if not isinstance(e.tag, str): continue
        for at in ('href', 'src', 'data-src', 'poster', 'srcset'):
            v = e.get(at)
            if v is None: continue
            if at == 'data-src' and e.tag != 'iframe': continue
            links.append((e.tag, at, v))
    uslub = [e.get('href').split('?')[0] for e in doc.iter('link') if e.get('rel') == 'stylesheet' and '//' not in e.get('href')]
    for m in re.finditer(r'(?:(--[\w-]+)\s*:\s*)?url\(([^)]+)\)', s):  # maxsus xossadagi (--r:url(…)) manzil uni var() bilan chaqirgan uslub faylidan hisoblanadi
        u = m[2].strip('\'"'); q = m[1] and next((h for h in uslub if 'var(' + m[1] in open(os.path.join(ROOT, h), encoding='utf-8').read()), None)
        links.append(('style', 'url', os.path.normpath(os.path.join(os.path.dirname(q), u)).replace('\\', '/') if q else u))
    r['links'] = links
    # lug'at kalitlari
    ki = [(e.get('data-i')) for e in doc.iter() if isinstance(e.tag, str) and e.get('data-i')]
    kia = [q.split(':')[1] for e in doc.iter() if isinstance(e.tag, str) and e.get('data-ia') for q in e.get('data-ia').split()]
    r['ki'] = ki; r['kia'] = kia
    if r['til']:
        L = lugat(r['til'][0]); miss = {}
        for t in ('ru', 'en'):
            S = L['sahifa'].get(t, {}); miss[t] = sorted({k for k in ki + kia if k not in S}); miss[t + '_bosh'] = sorted(k for k in set(ki + kia) if k in S and not str(S[k]).strip())
        r['miss'] = miss; r['lug'] = {t: [len(L['sahifa'].get(t, {})), len(L['ui'].get(t, {}))] for t in ('ru', 'en')}
        r['lug_keys_equal'] = {'sahifa': set(L['sahifa']['ru']) == set(L['sahifa']['en']), 'ui': set(L['ui']['ru']) == set(L['ui']['en'])}
    return r

if __name__ == '__main__':
    with ProcessPoolExecutor(8) as ex: P = list(ex.map(bir, HTMLS, chunksize=8))
    IDS = {r['p']: set(r['ids']) for r in P}
    bad, frag, ext, ok = [], [], collections.Counter(), 0
    for r in P:
        for tag, at, v in r['links']:
            v0 = v; v = v.strip()
            if not v or v.startswith(('data:', 'mailto:', 'tel:', 'javascript:', 'blob:')): continue
            u = urlsplit(v)
            if u.scheme or v.startswith('//'): ext[u.netloc] += 1; continue
            t = unquote(u.path) or r['p']; t = os.path.normpath(t).replace('\\', '/')
            if t not in FILES: bad.append([r['p'], tag, at, v0, 'registr' if t.lower() in LOWER else 'yoq']); continue
            ok += 1
            if u.fragment: frag.append([r['p'], tag, v0, t, unquote(u.fragment), unquote(u.fragment) in IDS.get(t, ())])
    json.dump({'P': P, 'bad': bad, 'frag': frag, 'ext': ext, 'files': FILES}, open(os.path.join(OUT, 'statik.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('fayl', len(FILES), 'bayt', sum(FILES.values()), 'html', len(HTMLS))
    print('guruhlar', dict(collections.Counter(r['g'] for r in P)))
    print('mahalliy havola OK', ok, '| buzuq', len(bad)); [print('  ', x) for x in bad[:20]]
    print('hash havola', len(frag), '| oddiy id topildi', sum(x[5] for x in frag), '| topilmadi', sum(not x[5] for x in frag))
    print('takroriy id:', {r['p']: r['dup'] for r in P if r['dup']})
    print('til tanlagich soni taqsimoti:', dict(collections.Counter((r['g'], r['lang_switch']) for r in P)))
    print('til ulangan', sum(bool(r['til']) for r in P), 'ovoz ulangan', sum(bool(r['ovoz']) for r in P))
    print('data-i + data-ia jami', sum(len(r['ki']) + len(r['kia']) for r in P if r['til']), 'sahifa ichida noyob', sum(len(set(r['ki'] + r['kia'])) for r in P if r['til']), 'loyihada noyob', len({k for r in P if r['til'] for k in r['ki'] + r['kia']}))
    for t in ('ru', 'en'): print('yetishmagan', t, {r['p']: r['miss'][t] for r in P if r['til'] and r['miss'][t]}, 'bosh', {r['p']: r['miss'][t + '_bosh'] for r in P if r['til'] and r['miss'][t + '_bosh']})
    print('lugat ru/en kalitlari teng emas:', [(r['p'], r['lug_keys_equal']) for r in P if r['til'] and not all(r['lug_keys_equal'].values())][:10])
    print('uz majburlangan sahifalar', sum(r['uz_majbur'] for r in P), '| tashqi hostlar', dict(ext.most_common(8)))
    print('vaqt', round(time.time() - T0, 1), 's')
