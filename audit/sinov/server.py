# -*- coding: utf-8 -*-
"""GitHub Pages ga o'xshash mahalliy server: /8-Fizika/ yo'li, Range (206), registrga sezgir yo'l, 404.html.
Fayllar xotirada keshlanadi (o'zgarsa, vaqti bo'yicha yangilanadi), shuning uchun parallel sinovda tez.
Ishlatish: python server.py [port] [port2 ...]   (odatda 8460; har port alohida jarayon; loyiha papkasi — F8_ILDIZ yoki shu skriptdan ikki papka yuqorisi)"""
from yol import BAZA, ILDIZ, NATIJA
import http.server, os, re, sys, mimetypes, time, multiprocessing as mp
from urllib.parse import unquote, urlsplit
PFX = '/8-Fizika/'
for t, e in (('text/javascript', '.js'), ('image/webp', '.webp'), ('font/woff2', '.woff2'), ('audio/mpeg', '.mp3'), ('image/svg+xml', '.svg')): mimetypes.add_type(t, e)
def ishga(ROOT, PORT):
    lst, mem = {}, {}
    def aniq(rel):
        cur = ROOT
        for part in rel.split('/'):
            if not part: continue
            c = lst.get(cur)
            if not c or time.time() - c[0] > 2:
                try: c = lst[cur] = (time.time(), set(os.listdir(cur)))
                except OSError: return None
            if part not in c[1]: return None
            cur = os.path.join(cur, part)
        return cur
    def oqi(f):
        m = os.stat(f).st_mtime_ns; c = mem.get(f)
        if not c or c[0] != m: c = mem[f] = (m, open(f, 'rb').read())
        return c[1]
    class H(http.server.BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        def log_message(self, *a): pass
        def do_HEAD(self): self.go(False)
        def do_GET(self): self.go(True)
        def go(self, body):
            p = unquote(urlsplit(self.path).path)
            if p == PFX[:-1]: self.send_response(301); self.send_header('Location', PFX); self.send_header('Content-Length', '0'); self.end_headers(); return
            f = None
            if p.startswith(PFX):
                rel = p[len(PFX):]; f = aniq(rel) if '..' not in rel.split('/') else None
                if f and os.path.isdir(f): f = aniq((rel.rstrip('/') + '/index.html').lstrip('/'))
            code = 200
            if not f or not os.path.isfile(f): code = 404; f = os.path.join(ROOT, '404.html')
            d = oqi(f); size = len(d); s, e = 0, size - 1
            r = re.fullmatch(r'bytes=(\d+)-(\d*)', self.headers.get('Range', '') or '')
            if r and code == 200:
                s = int(r[1]); e = min(int(r[2]) if r[2] else size - 1, size - 1)
                if s >= size: self.send_response(416); self.send_header('Content-Range', f'bytes */{size}'); self.send_header('Content-Length', '0'); self.end_headers(); return
                code = 206
            ct = mimetypes.guess_type(f)[0] or 'application/octet-stream'
            if ct.startswith('text/') or ct in ('image/svg+xml', 'application/json'): ct += '; charset=utf-8'
            self.send_response(code); self.send_header('Content-Type', ct); self.send_header('Accept-Ranges', 'bytes'); self.send_header('Cache-Control', 'max-age=600')
            if code == 206: self.send_header('Content-Range', f'bytes {s}-{e}/{size}')
            self.send_header('Content-Length', str(e - s + 1)); self.end_headers()
            if body:
                try: self.wfile.write(memoryview(d)[s:e + 1])
                except (ConnectionError, OSError): pass
    class S(http.server.ThreadingHTTPServer):
        daemon_threads = True; request_queue_size = 256
        def handle_error(self, *a): pass
    print(f'ochiq: http://127.0.0.1:{PORT}{PFX}', flush=True); S(('127.0.0.1', PORT), H).serve_forever()
if __name__ == '__main__':
    R = os.path.abspath(ILDIZ); P = [int(x) for x in sys.argv[1:]] or [8460]
    for x in P[1:]: mp.Process(target=ishga, args=(R, x), daemon=True).start()
    ishga(R, P[0])
