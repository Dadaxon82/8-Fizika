# -*- coding: utf-8 -*-
"""Kesh sinovi: o'quvchi avval eski nashrni ochgan (fayllar 10 daqiqa keshda), so'ng sayt yangilanadi va u sahifani yangilaydi.
Yangi HTML eski skript bilan aralashib qolmasligi kerak: o'zgargan fayllar yangi `?v=` bilan chaqirilgani uchun darhol yuklanadi.
Ishlatish: python kesh.py <eski nusxa papkasi> <yangi nusxa papkasi>   (eski nusxa: git worktree add ../eski dc4c609)"""
import hashlib, http.server, mimetypes, os, sys, threading
from urllib.parse import unquote, urlsplit
from yadro import *
import yadro
for t, e in (('text/javascript', '.js'), ('image/webp', '.webp'), ('font/woff2', '.woff2'), ('audio/mpeg', '.mp3'), ('image/svg+xml', '.svg')): mimetypes.add_type(t, e)
ESKI, YANGI = sys.argv[1:3]; ILDIZ = [ESKI]; JURNAL = []; PFX = '/8-Fizika/'
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
    def do_GET(self):
        p = unquote(urlsplit(self.path).path); q = p[len(PFX):] or 'index.html'; f = os.path.join(ILDIZ[0], q) if p.startswith(PFX) and '..' not in p else ''
        if f and not os.path.isfile(f) and ILDIZ[0] == ESKI and q not in OZ: f = os.path.join(YANGI, q)  # eski nusxada faqat matnli fayllar saqlangan bo'lsa, o'zgarmagan rasm va shriftlar yangisidan olinadi
        k = 200 if os.path.isfile(f) else 404; d = open(f, 'rb').read() if k == 200 else b'404'; et = '"' + hashlib.md5(d).hexdigest() + '"'
        if k == 200 and self.headers.get('If-None-Match') == et: k, d = 304, b''
        JURNAL.append((self.path[len(PFX):], k)); self.send_response(k); self.send_header('Cache-Control', 'max-age=600'); self.send_header('ETag', et); self.send_header('Content-Type', mimetypes.guess_type(f)[0] or 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(d))); self.end_headers(); self.wfile.write(d)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); yadro.BAZA = f'http://127.0.0.1:{srv.server_port}{PFX}'
def ozgargan():
    """ikki nusxada farq qiladigan (yoki yangi) js va css fayllar"""
    r = set()
    for pp in ('js', 'css'):
        for d, _, fs in os.walk(os.path.join(YANGI, pp)):
            for x in fs:
                q = os.path.relpath(os.path.join(d, x), YANGI).replace('\\', '/'); a = os.path.join(ESKI, q)
                if not os.path.exists(a) or open(a, 'rb').read().replace(b'\r\n', b'\n') != open(os.path.join(YANGI, q), 'rb').read().replace(b'\r\n', b'\n'): r.add(q)
    return r
OZ = ozgargan(); HOLAT = "()=>({yangi:!!(window.F8V&&F8V.yozuvYoq),tanlagich:document.querySelectorAll('.lang-switch').length,til:document.documentElement.lang,manba:[...document.querySelectorAll('script[src],link[rel=stylesheet]')].map(e=>e.getAttribute('src')||e.getAttribute('href'))})"
s = Sinov('kesh', 1)
async def bir(s, sah, sinovda):
    cx = await s.kontekst(skriptlar=()); xato = []; pg = await cx.new_page(); pg.set_default_timeout(30000); pg.on('pageerror', lambda e: xato.append(str(e)[:120])); pg.on('console', lambda m: xato.append(m.text[:120]) if m.type == 'error' else None); u = yadro.BAZA + sah + '.html?lang=ru'
    ILDIZ[0] = ESKI; await pg.goto(u, wait_until='load'); await pg.wait_for_timeout(400); eski = await pg.evaluate(HOLAT); xato.clear()
    ILDIZ[0] = YANGI; JURNAL.clear(); await pg.reload(wait_until='load'); await pg.wait_for_function("document.documentElement.classList.contains('f8-ready')"); await pg.click('.lang-switch [data-lang=ru]'); await pg.wait_for_function("F8I.lang==='ru'"); await pg.wait_for_timeout(500); y = await pg.evaluate(HOLAT); J = [x[0] for x in JURNAL if x[1] == 200]
    chaq = [m for m in y['manba'] if m.split('?')[0] in OZ]; yuk = [m for m in chaq if m in J]
    ol = f"modul {'yangi' if y['yangi'] else 'eski'}, tanlagich {eski['tanlagich']} → {y['tanlagich']}, til {y['til']}, o‘zgargan {len(chaq)} fayldan {len(yuk)} tasi yangidan yuklandi, xato {len(xato)}" + (': ' + xato[0] if xato else '')
    if sinovda: s.yoz(f'KESH-{sah}', sah + '.html', 'ru', 'Eski nusxa ochiladi (kesh to‘ladi), sayt yangilanadi, sahifa yangilanadi, RU bosiladi', 'yangi HTML yangi modul bilan ishlaydi: o‘zgargan hamma fayl darhol yuklanadi, bitta tanlagich, xato 0', ol, y['yangi'] and y['tanlagich'] == 1 and y['til'] == 'ru' and len(yuk) == len(chaq) > 0 and not xato, rejim='kesh: nashrdan keyin yangilash')
    else:
        s.yoz(f'KESH-{sah}', sah + '.html', 'ru', 'Eski nusxa ochiladi (kesh to‘ladi), sayt yangilanadi, sahifa yangilanadi, RU bosiladi', 'fayl versiyasi ko‘tarilmagan sahifa 10 daqiqagacha eski modul bilan xatosiz ishlaydi', ol, y['tanlagich'] == 1 and not xato, rejim='kesh: nashrdan keyin yangilash')
        c = await cx.new_cdp_session(pg); await c.send('Network.clearBrowserCache'); xato.clear(); await pg.reload(wait_until='load'); await pg.wait_for_function("document.documentElement.classList.contains('f8-ready')"); await pg.wait_for_timeout(500); z = await pg.evaluate(HOLAT)
        s.yoz(f'KESH-{sah}-muddat', sah + '.html', 'ru', 'Kesh muddati tugaydi, sahifa yana yangilanadi', 'yangi modul yuklanadi, xato 0', f"modul {'yangi' if z['yangi'] else 'eski'}, tanlagich {z['tanlagich']}, xato {len(xato)}", z['yangi'] and z['tanlagich'] == 1 and not xato, rejim='kesh: muddat tugagach')
    await cx.close()
# o'zgargan hamma fayl ?v=6 bilan chaqiriladi, shuning uchun hamma tur sahifada yangi modul darhol yuklanishi kerak
for p in ('index', 'bob-1', 'mavzu-1-1', 'mashq-1-1', 'masala-1-1', 'lab-3-2', 'mavzu-2-1', 'masala-5-1', 'mashq-6-7', 'bob-3', 'qoshimcha-4-1', 'lab-4-5', 'mavzu-3-2-oqituvchi', 'masalalar', 'model', 'model-zichlik', 'natijalarim', 'reja'): s.qosh(bir, p, True)
if __name__ == '__main__': print('o‘zgargan fayllar:', len(OZ), sorted(OZ)); s.yur(); [print('  ', r['holat'], r['id'], r['olingan'][:300]) for r in s.R]
