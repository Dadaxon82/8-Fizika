# -*- coding: utf-8 -*-
"""Audio xaritasi: har segment baytlari, vaqti, fayl uzunligi, qadamlar tartibi, ustma-ustlik, chekkalardagi ovoz (kesilgan so'z), sukut.
Ishlatish: python -X utf8 audio_havola_tekshir.py <loyiha> <natija.json>"""
import collections, glob, io, json, os, re, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, av
ROOT, OUT = sys.argv[1], sys.argv[2]; FR = 96; SPF = 576; SR = 24000; BPS = 4000  # 32 kbit/s
def js(p):
    s = open(p, encoding='utf-8').read(); r = {}
    for m in re.finditer(r'window\.(F8OVOZI?)=', s):
        d, _ = json.JSONDecoder().raw_decode(s[m.end():]); r[m[1]] = d
    return r
def dekod(b):
    c = av.open(io.BytesIO(b), format='mp3'); x = [f.to_ndarray().reshape(-1) for f in c.decode(audio=0)]; y = np.concatenate(x)
    return y.astype(np.float32) / (32768 if y.dtype.kind == 'i' else 1)
def bir(mv):
    M = js(f'{ROOT}/js/ovoz/{mv}.js'); T, I = M['F8OVOZ'], M['F8OVOZI']; out = []; pcm = {}
    if set(T) != set(I): out.append({'mavzu': mv, 'xato': ['F8OVOZ va F8OVOZI kalitlari farqli: %s' % sorted(set(T) ^ set(I))]})
    for kid in T:
        for til in ('uz', 'ru', 'en'):
            C, S = T[kid].get(til), I.get(kid, {}).get(til); e = []; r = {'mavzu': mv, 'id': kid, 'til': til}
            if not C or not S: out.append({**r, 'xato': ['segment yo‘q']}); continue
            f, b0, b1, t0 = S; p = f'{ROOT}/{f}'
            if not os.path.isfile(p): out.append({**r, 'xato': ['fayl yo‘q ' + f]}); continue
            size = os.path.getsize(p); dur = size / BPS
            r.update(fayl=f, b0=b0, b1=b1, bosh=round(t0, 3), tugash=round(t0 + (b1 - b0) / BPS, 3), fayl_uz=round(dur, 3), qadam=C)
            if til not in f: e.append('fayl tili mos emas')
            if not (0 <= b0 < b1 <= size): e.append('bayt oralig‘i fayldan tashqarida')
            if b0 % FR or b1 % FR: e.append('kadr chegarasida emas')
            if abs(b0 / BPS - t0) > .03: e.append(f'vaqt va bayt mos emas: {b0 / BPS:.3f} / {t0}')
            if any(y <= x for x, y in zip(C, C[1:])) or C[0] != 0: e.append('qadam vaqtlari o‘suvchi emas')
            segd = (b1 - b0) / BPS
            if C[-1] > segd + .08: e.append(f'oxirgi qadam {C[-1]} segmentdan ({segd:.2f}) uzun')
            if segd - C[-1] > 1.0: e.append(f'segment oxirida {segd - C[-1]:.2f} s xaritalanmagan')
            if f not in pcm: pcm[f] = dekod(open(p, 'rb').read())
            x = pcm[f]; i0, i1 = int(t0 * SR), int((t0 + segd) * SR); y = x[i0:i1]
            if len(y) < SR * .3: e.append('juda qisqa'); y = np.zeros(SR)
            rms = lambda z: float(np.sqrt(np.mean(z * z))) if len(z) else 0.0
            full = rms(y); w = int(.02 * SR); env = np.array([rms(y[k:k + w]) for k in range(0, len(y) - w, w)])
            r.update(rms=round(full, 4), pik=round(float(np.abs(y).max()), 3), sukut=round(float((env < .1 * full).mean()), 3))
            if full < .01: e.append('sukut yoki juda past ovoz')
            if r['pik'] >= .999: r['kesik'] = int((np.abs(y) >= .999).sum())
            # chekkadagi ovoz: birinchi/oxirgi 40 ms dagi energiya katta bo'lsa, so'z kesilgan bo'lishi mumkin
            r['bosh_e'] = round(rms(y[:int(.04 * SR)]) / (full or 1), 2); r['oxir_e'] = round(rms(y[-int(.04 * SR):]) / (full or 1), 2)
            # qadam chegarasida ovoz bormi: +-30 ms
            q = [round(rms(y[max(0, int((c - .03) * SR)):int((c + .03) * SR)]) / (full or 1), 2) for c in C[1:-1]]; r['chegara_e'] = q
            r['xato'] = e; out.append(r)
    # ustma-ustlik va xaritalanmagan bo'shliq
    for til in ('uz', 'ru', 'en'):
        sg = sorted((r['b0'], r['b1'], r['id'], r['fayl']) for r in out if r.get('til') == til and 'b0' in r)
        for fl in {s[3] for s in sg}:
            z = [s for s in sg if s[3] == fl]
            for p, q in zip(z, z[1:]):
                if q[0] < p[1] and p[:2] != q[:2]: out.append({'mavzu': mv, 'til': til, 'id': p[2] + '/' + q[2], 'xato': ['segmentlar ustma-ust']})
    return out
if __name__ == '__main__':
    t = time.time(); mv = sorted((os.path.basename(p)[:-3] for p in glob.glob(ROOT + '/js/ovoz/*.js')), key=lambda s: [int(x) for x in s.split('-')])
    with ProcessPoolExecutor(6) as ex: R = [x for r in ex.map(bir, mv) for x in r]
    json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
    print('segment', sum('b0' in r for r in R), 'xatoli', sum(bool(r['xato']) for r in R), 'vaqt', round(time.time() - t, 1), 's')
    print(collections.Counter(re.sub(r'[\d.]+', 'N', x) for r in R for x in r['xato']).most_common(20))
    used = {r['fayl'] for r in R if 'fayl' in r}; allf = {'ovoz/' + os.path.basename(p) for p in glob.glob(ROOT + '/ovoz/*.mp3')}; print('xaritada yo‘q fayllar', sorted(allf - used), '| ishlatilgan', len(used))
    tur = collections.Counter(('mashq' if r['id'][0] == 'W' else 'masala' if r['id'][0] == 'M' else 'yordam/xato' if r['id'].startswith('x-') else 'laboratoriya' if r['id'].startswith('lab') else 'boshqa', r['til']) for r in R if 'b0' in r); print(dict(tur))
