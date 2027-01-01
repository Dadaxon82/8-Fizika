# -*- coding: utf-8 -*-
"""Kitob rasmlarining ruscha va inglizcha nusxalari: til tugmasi bosilganda rasm tanlangan tildagi nusxaga almashadi, yuklanadi, o'lchami va o'rni o'zgarmaydi; `alt` matni ham shu tilda.
Ishlatish: python rasm_til.py [ish]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ; BOR = {os.path.basename(f) for f in glob.glob(ILD + '/img/kitob/*.webp')}
JS = """async()=>{document.querySelectorAll('details').forEach(d=>d.open=true);const I=[...document.querySelectorAll('img[src*="img/kitob/"]')];I.forEach(e=>e.loading='eager');await Promise.all(I.map(e=>e.complete&&e.naturalWidth?1:new Promise(r=>{e.onload=e.onerror=r;setTimeout(r,9000)})));return I.map(e=>[e.getAttribute('src').split('/').pop(),e.naturalWidth+'×'+e.naturalHeight,Math.round(e.getBoundingClientRect().height),e.alt])}"""
async def bet(s, b):
    cx = await s.kontekst(1366, 768, skriptlar=(), reduced_motion='reduce'); pg = await s.sahifa(cx, b); H = {}
    for i, t in enumerate(('uz', 'ru', 'en', 'uz')):
        if i: await pg.locator(f'.lang-switch button[data-lang="{t}"]').first.click(); await pg.wait_for_function('t=>F8I.lang===t', arg=t); await pg.wait_for_timeout(400)
        R = await pg.evaluate(JS); X = []
        for n, (f, olcham, bal, alt) in enumerate(R):
            a = re.sub(r'-(ru|en)(?=\.webp$)', '', f); kut = a[:-5] + f'-{t}.webp' if t != 'uz' and a[:-5] + f'-{t}.webp' in BOR else a
            if f != kut: X.append((f, 'kutilgan ' + kut))
            if olcham.startswith('0'): X.append((f, 'yuklanmadi'))
            if i and (olcham, bal) != (H['uz'][n][1], H['uz'][n][2]): X.append((f, f'o‘lcham {H["uz"][n][1:3]} → {(olcham, bal)}'))
            if not alt.strip() or t != 'uz' and alt == H['uz'][n][3] or t == 'ru' and not re.search('[А-Яа-я]', alt): X.append((f, 'alt: ' + alt[:60]))
        H.setdefault(t, R); nus = sum(bool(re.search(r'-(ru|en)\.webp$', r[0])) for r in R)
        s.yoz(f'RASM-{b[:-5]}-{t}' + ('-qaytish' if i == 3 else ''), b, t, f'Til tugmasi bosiladi, {len(R)} kitob rasmi tekshiriladi', 'yozuvi bor rasm tanlangan tildagi nusxaga almashadi, yuklanadi, o‘lchami va o‘rni o‘zgarmaydi; `alt` shu tilda', X[:5] if X else f'{nus} ta tarjima nusxasi, qolgan {len(R) - nus} tasi umumiy', not X and len(R) > 0)
    await cx.close()
if __name__ == '__main__':
    s = Sinov('rasm-til', int(sys.argv[1]) if len(sys.argv) > 1 else 3, ['--disable-3d-apis'])
    for f in sorted(glob.glob(ILD + '/*.html')):
        if re.search(r'data-ia="alt:\w+ src:', open(f, encoding='utf-8').read()): s.qosh(bet, os.path.basename(f))
    s.yur()
