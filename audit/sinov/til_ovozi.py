# -*- coding: utf-8 -*-
"""Har bir ovoz bo'lagida shu til suxandoni yangraydimi? Uch til uch xil sintez ovozi bilan yozilgan, shuning uchun boshqa til bo'lagi tembr bo'yicha ajraladi.
O'rtacha log-mel spektr, F0 va shipillash ulushi olinadi; 5 qismli tekshiruvda (mavzular bo'yicha ajratilgan) chiziqli tasnif qilinadi.
Ishlatish: python til_ovozi.py <loyiha> <uch.json> <sinxron.json> <natija.json>"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
A = sys.argv[1:]; sys.argv = ['x', A[0], A[1], 'x']; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import sinxron as S
def mel(n=36, N=512, sr=24000):
    m = lambda f: 2595 * np.log10(1 + f / 700); q = 700 * (10 ** (np.linspace(m(80), m(10500), n + 2) / 2595) - 1); f = np.fft.rfftfreq(N, 1 / sr); return np.array([np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, None) for a, b, c in zip(q, q[1:], q[2:])])
MEL = mel()
def bir(a):
    m, X = a; o = []; D = {}
    for id, L in X['ovozi'].items():
        for l in ('uz', 'ru', 'en'):
            if l not in L: continue  # yozuvi matndan uzilgan bo'lak
            f, b0, b1, _ = L[l]; D.setdefault(f, open(f'{A[0]}/{f}', 'rb').read()); x = S.dek(D[f][b0:min(b1, b0 + 80000)]); n = len(x) // 512; F = x[:n * 512].reshape(n, 512); e = (F ** 2).mean(1); F = F[e > .05 * e.max()]; P = np.abs(np.fft.rfft(F * np.hanning(512), axis=1)) ** 2; M = np.log(P @ MEL.T + 1e-7); o.append((m, id, l, np.r_[M.mean(0) - M.mean(), M.std(0)].tolist()))
    return o
if __name__ == '__main__':
    U = json.load(open(A[1], encoding='utf-8')); F0 = {(r['mavzu'], r['id'], r['til']): r['f0'] for r in json.load(open(A[2], encoding='utf-8'))}
    with ProcessPoolExecutor(6) as ex: H = [x for r in ex.map(bir, U.items()) for x in r]
    T = {'uz': 0, 'ru': 1, 'en': 2}; X = np.array([h[3] + [F0[h[:3]] / 100] for h in H]); X = (X - X.mean(0)) / (X.std(0) + 1e-9); X = np.c_[X, np.ones(len(X))]; y = np.array([T[h[2]] for h in H]); mv = sorted(U); g = np.array([mv.index(h[0]) % 5 for h in H]); B = np.zeros((len(H), 3))
    for k in range(5): q = g != k; W = np.linalg.solve(X[q].T @ X[q] + 5 * np.eye(X.shape[1]), X[q].T @ np.eye(3)[y[q]]); B[~q] = X[~q] @ W
    p = B.argmax(1); s = np.sort(B, 1); farq = s[:, 2] - s[:, 1]; R = [dict(mavzu=h[0], id=h[1], til=h[2], ovoz=['uz', 'ru', 'en'][k], ishonch=round(float(f), 2)) for h, k, f in zip(H, p, farq)]
    json.dump(R, open(A[3], 'w', encoding='utf-8'), ensure_ascii=False); N = [r for r in R if r['til'] != r['ovoz']]; print(len(R), 'bo‘lak; til suxandoniga mos', len(R) - len(N), '; boshqa', len(N), N[:8]); print('eng past ishonch', sorted(r['ishonch'] for r in R)[:8])
