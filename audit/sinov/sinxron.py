# -*- coding: utf-8 -*-
"""Hamma ovoz bo'lagi: (1) qadam chegarasi jumlalar orasidagi pauzaga tushadimi, (2) matn uzunligiga mos pauza tanlanganmi, (3) ovoz balandligi (F0) shu til suxandoniga xosmi.
Ishlatish: python sinxron.py <loyiha> <uch.json> <natija.json> [mavzu ...]. uch.json: node uch_json.cjs <loyiha> uch.json"""
import io, json, re, sys
from concurrent.futures import ProcessPoolExecutor
import av, numpy as np
R, UCH, OUT = sys.argv[1:4]; SR = 24000
def dek(b):
    c = av.open(io.BytesIO(b), format='mp3'); y = np.concatenate([f.to_ndarray().reshape(-1) for f in c.decode(audio=0)]); return y.astype(np.float32) / (32768 if y.dtype.kind == 'i' else 1)
def pauza(x, eng=.09):
    w = SR // 100; n = len(x) // w; e = np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)); q = np.r_[False, e < max(.004, .07 * np.sqrt((x ** 2).mean())), False].astype(int); d = np.diff(q); return [(s / 100, t / 100) for s, t in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if (t - s) / 100 >= eng]
def f0(x):
    y = x[: len(x) // 3 * 3].reshape(-1, 3).mean(1); sr = SR // 3; L = 320; n = len(y) // L
    if n < 5: return 0
    F = y[:n * L].reshape(n, L); e = (F ** 2).mean(1); F = F[np.argsort(-e)[: max(5, min(200, n // 3))]]; F = (F - F.mean(1, keepdims=True)) * np.hanning(L); S = np.fft.rfft(F, 1024); A = np.fft.irfft(np.abs(S) ** 2)[:, :160]; A /= A[:, :1] + 1e-12; h = np.fft.irfft(np.abs(np.fft.rfft(np.hanning(L), 1024)) ** 2)[:160]; A /= h / h[0] + 1e-3; lo, hi = sr // 330, min(159, sr // 65); k = A[:, lo:hi].argmax(1); v = A[np.arange(len(A)), k + lo] > .55; return round(float(np.median(sr / (k[v] + lo))), 1) if v.sum() >= 4 else 0
def vazn(t): return len(re.sub(r'[^\w]', '', t)) + 5 * len(re.findall(r'\d', t)) + 4 * len(re.findall(r'[=≈·×/√²³⁻⁺°%]', t)) + 3
def tanla(P, W, d):
    """Pauzalardan n-1 tasini shunday tanlaydi: har qadam davomiyligi matn uzunligiga eng yaqin bo'lsin (dinamik dasturlash)."""
    m = [(a + b) / 2 for a, b in P]; n = len(W); T = sum(W); K = d / T
    if len(m) < n - 1: return None
    B = [{-1: (0, None)}]
    for k in range(n - 1):
        N = {}
        for j, c in enumerate(m):
            best = None
            for i, (cost, _) in B[-1].items():
                if i >= j: continue
                t = c - (m[i] if i >= 0 else 0); r = np.log(max(t, .05) / (W[k] * K)) ** 2 - .25 * min(.6, P[j][1] - P[j][0]); z = cost + r
                if best is None or z < best[0]: best = (z, i)
            if best: N[j] = best
        B.append(N)
    e = min(((c + np.log(max(d - m[j], .05) / (W[-1] * K)) ** 2, j) for j, (c, _) in B[-1].items()), default=None)
    if not e: return None
    o, j = [], e[1]
    for k in range(n - 1, 0, -1): o.append(m[j]); j = B[k][j][1]
    return o[::-1]
def bir(a):
    m, X = a; out = []; D = {}; G = {q['id']: q['gap'] for t in X['top'].values() for q in t['M']}
    for id, L in X['ovozi'].items():
        for i, l in enumerate(('uz', 'ru', 'en')):
            if l not in L: continue  # yozuvi matndan uzilgan bo'lak
            f, b0, b1, t0 = L[l]; D.setdefault(f, open(f'{R}/{f}', 'rb').read()); x = dek(D[f][b0:b1]); C = X['ovoz'][id][l]; P = pauza(x); r = dict(mavzu=m, id=id, til=l, f0=f0(x), d=round(len(x) / SR, 2)); g = G.get(id)
            if g and len(C) >= len(g) + 1:
                n = len(g); c = C[1:-1]; r['uzoq'] = [round(float(min((max(s - t, t - e, 0) for s, e in P), default=9)), 2) for t in c]; r['pauzada'] = [bool(u <= .15) for u in r['uzoq']]; K = tanla(P, [vazn(y[i]) for y in g], C[n]); r['c'] = c; r['kutilgan'] = K and [round(t, 2) for t in K]; r['n'] = n; r['ortiqcha'] = len(C) - n - 1
            elif g: r['n'] = len(g); r['c'] = C; r['xato'] = f'qadam vaqtlari {len(C)}, matn {len(g)}'
            out.append(r)
    return out
if __name__ == '__main__':
    U = json.load(open(UCH, encoding='utf-8')); M = sys.argv[4:] or sorted(U)
    with ProcessPoolExecutor(6) as ex: H = [x for r in ex.map(bir, [(m, U[m]) for m in M]) for x in r]
    json.dump(H, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False); Q = [r for r in H if 'pauzada' in r]; print(len(H), 'bo‘lak;', len(Q), 'qadamli;', sum(len(r['c']) for r in Q), 'chegara; pauzadan tashqarida', sum(p is False for r in Q for p in r['pauzada']), '; uzunligi mos emas', sum('xato' in r for r in H))
    for l in ('uz', 'ru', 'en'): v = np.array([r['f0'] for r in H if r['til'] == l and r['f0']]); print(l, 'F0 o‘rtancha', np.median(v), '5–95 %', np.percentile(v, [1, 5, 95, 99]).round(0))
