# -*- coding: utf-8 -*-
"""Hamma sahifa x 3 til: yuklanish, xatolar, til, tarjimasiz matn, mobil siljish. Faqat o'qiydi.
Ishlatish: python -X utf8 krol.py <baza-url> <natija.json> [--faqat regex] [--ish 8]"""
from yol import BAZA, ILDIZ, NATIJA
import argparse, asyncio, json, re, sys, time, glob, os
from playwright.async_api import async_playwright
ap = argparse.ArgumentParser(); ap.add_argument('base'); ap.add_argument('out'); ap.add_argument('--root', default=ILDIZ); ap.add_argument('--faqat', default=''); ap.add_argument('--ish', type=int, default=10); ap.add_argument('--rasm', default='')
a = ap.parse_args()
PAGES = [os.path.basename(p) for p in sorted(glob.glob(a.root + '/*.html'))]
if a.faqat: PAGES = [p for p in PAGES if re.search(a.faqat, p)]
ARGS = ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']
SNAP = r'''() => {
  const out = [], at = [], N = s => s.replace(/\s+/g, ' ').trim();
  const skip = 'script,style,noscript,textarea,.katex,.notranslate,[translate=no],[lang]:not(html)';
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while (n = w.nextNode()) { const t = N(n.data); if (!t || !/\p{L}{2,}/u.test(t)) continue; const p = n.parentElement; if (!p || p.closest(skip)) continue; out.push([t, p.closest('[data-i]') ? 1 : 0, p.tagName + (p.className && typeof p.className === 'string' ? '.' + p.className.split(' ')[0] : ''), (p.closest('section[id],main,header,footer') || {}).id || (p.closest('header') ? 'header' : p.closest('footer') ? 'footer' : '')]); }
  for (const e of document.querySelectorAll('[aria-label],[title],[alt],[placeholder],meta[name=description],meta[property="og:title"]')) { if (e.closest('.notranslate,[translate=no]') && !e.closest('.hdr-tools')) continue; for (const k of ['aria-label', 'title', 'alt', 'placeholder', 'content']) { const v = e.getAttribute(k); if (v && /\p{L}{2,}/u.test(v)) at.push([k, N(v), e.tagName]); } }
  const H = document.documentElement;
  return { lang: H.lang, dl: H.dataset.lang, theme: H.dataset.theme, title: document.title, sw: document.querySelectorAll('.lang-switch').length, btn: document.querySelectorAll('button[data-lang]').length, frames: document.querySelectorAll('iframe').length,
    miss: window.F8I ? [...F8I.missing] : null, ready: H.classList.contains('f8-ready'), canv: [...document.querySelectorAll('canvas')].map(c => [c.width, c.height]), sx: document.scrollingElement.scrollWidth - innerWidth, txt: out, at,
    kerr: [...document.querySelectorAll('.katex-error')].map(e => e.textContent.slice(0, 80)), raw: (document.body.innerText.match(/\\\(|\$\$/g) || []).length };
}'''
async def main():
    t0 = time.time(); R = {}
    async with async_playwright() as p:
        brs = [await p.chromium.launch(channel='chromium', headless=True, args=ARGS) for _ in range(2)]
        Q = asyncio.Queue()
        for i, x in enumerate(PAGES):
            for l in ('uz', 'ru', 'en'): Q.put_nowait((x, l))
        async def worker(k):
            br = brs[k % len(brs)]
            while not Q.empty():
                pg_name, lang = Q.get_nowait(); cx = await br.new_context(viewport={'width': 1366, 'height': 768}, service_workers='block'); pg = await cx.new_page(); err, req, ext = [], [], []
                pg.on('console', lambda m: err.append([m.type, m.text[:240]]) if m.type in ('error', 'warning') else None); pg.on('pageerror', lambda e: err.append(['pageerror', str(e)[:240]]))
                pg.on('response', lambda r: req.append([r.status, r.url]) if r.status >= 400 else None); pg.on('requestfailed', lambda r: req.append(['fail', r.url, r.failure])); pg.on('request', lambda r: ext.append(r.url) if not r.url.startswith((a.base, 'data:', 'blob:')) else None)
                r = {'page': pg_name, 'lang': lang}
                try:
                    s = time.time(); await pg.goto(a.base + pg_name + '?lang=' + lang, wait_until='load', timeout=45000)
                    try: await pg.wait_for_function('!document.querySelector(\'script[src*="darslik8.js"]\') || document.documentElement.classList.contains("f8-ready")', timeout=20000)
                    except Exception: r['ready_timeout'] = True
                    r['ms'] = round((time.time() - s) * 1000); await pg.wait_for_timeout(350)
                    if await pg.locator('.nl').count():
                        try: await pg.wait_for_function('!!window.__lab', timeout=15000)
                        except Exception: r['lab_yoq'] = True
                    d = await pg.evaluate(SNAP); r.update(d); r['url'] = pg.url
                    if a.rasm: await pg.screenshot(path=f'{a.rasm}/{pg_name[:-5]}-{lang}.png')
                    await pg.set_viewport_size({'width': 390, 'height': 844}); await pg.wait_for_timeout(250)
                    r['sx390'] = await pg.evaluate('''() => { const m = document.scrollingElement.scrollWidth - document.documentElement.clientWidth; if (m <= 0) return [m, []]; const W = document.documentElement.clientWidth; return [m, [...document.querySelectorAll('body *')].filter(e => { const b = e.getBoundingClientRect(); if (b.right <= W + 1 || !b.width) return false; for (let q = e.parentElement; q && q !== document.body; q = q.parentElement) { const o = getComputedStyle(q).overflowX; if (o !== 'visible') return false; } return true; }).slice(0, 4).map(e => e.tagName + '.' + (e.className.baseVal ?? e.className) + ':' + Math.round(e.getBoundingClientRect().right))]; }''')
                except Exception as e: r['xato'] = str(e)[:300]
                r['err'], r['req'], r['ext'] = err, req, ext; R[pg_name + '|' + lang] = r; await cx.close()
        await asyncio.gather(*[worker(k) for k in range(a.ish)])
        for b in brs: await b.close()
    json.dump(R, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False); print('holat', len(R), 'vaqt', round(time.time() - t0, 1), 's'); yakun(R)
def yakun(R):
    """Mezonlar bo'yicha hisob: nechta holatda buzilgan. Tarjimasiz yozuv - RU/EN sahifada o'zbekcha nusxadagi bilan bir xil ko'ringan, o'zbekcha so'z bor matn."""
    Y = os.path.dirname(os.path.abspath(__file__)); f = [x for x in (Y + '/sozlar.json', Y + '/natija/sozlar.json') if os.path.exists(x)]; UZ = set(json.load(open(f[0], encoding='utf-8'))['uz']) if f else set(); W = re.compile(r"[^\W\d_]+(?:[‘’'][^\W\d_]+)*"); K = {}; KIM = re.compile(r'(?<![A-Za-z])(?:[A-Z][a-z]?[₀-₉]*){2,}[²³]?[⁺⁻]?(?![a-zʻ‘’])')  # kimyoviy formula uch tilda bir xil
    def tj(k, v):
        p, t = k.split('|'); u = R.get(p + '|uz')
        if t == 'uz' or not u or v.get('dl') != t or v.get('sw') != 1: return []
        A = {x[0] for x in u['txt']}; return [x[0] for x in v['txt'] if x[0] in A and x[2] != 'CODE' and x[0].strip() not in (('NaCl',) if t == 'ru' else ('NaCl', 'kilo', 'Solenoid')) and any(len(w) > 2 and w.lower() in UZ for w in W.findall(KIM.sub(' ', x[0]))) and not re.search('Meliqo|Dadaxon|Hayot simfoniyasi|BSB|O‘zbekiston|Uzbekistan', x[0]) and not re.fullmatch(r'(?:[\w-]+\.)+[a-z]{2,4}(?:/\S*)?', x[0].strip())]
    M = {'ochilmadi': lambda k, v: v.get('xato'), 'tanlangan til emas': lambda k, v: v.get('dl') != k.split('|')[1], 'umumiy tanlagich bitta emas': lambda k, v: v.get('sw') != 1, 'tarjimasiz yozuv bor': tj, 'konsol xatosi': lambda k, v: any(e[0] in ('error', 'pageerror') for e in v['err']),
         'yuklanmagan fayl': lambda k, v: v['req'], '1366 px da siljish': lambda k, v: (v.get('sx') or 0) > 0, '390 px da siljish': lambda k, v: (v.get('sx390') or [0])[0] > 0}
    for n, q in M.items(): b = [k for k, v in R.items() if q(k, v)]; print(f'  {n}: {len(b)} holat', ', '.join(b[:4]) + (' …' if len(b) > 4 else ''))
asyncio.run(main())
