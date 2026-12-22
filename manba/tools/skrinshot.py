"""Haqiqiy skrinshotlar: python tools/skrinshot.py kompyuter|telefon <papka>  (sayt http://localhost:8109/8-Fizika/ da ochiq bo'lsin)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from sinov_js import *
K, OUT = sys.argv[1:3]; S = 'http://localhost:8109/8-Fizika/'; os.makedirs(OUT, exist_ok=True)
W, H = (1280, 800) if K == 'kompyuter' else (390, 844)
with sync_playwright() as p:
    b, c, pg = new(p); pg.set_viewport_size(dict(width=W, height=H))
    def sh(n): pg.screenshot(path=f'{OUT}/{n}-{K}.jpg', type='jpeg', quality=82)
    def go(u, w=900): pg.goto(S + u); pg.wait_for_timeout(w)
    go('index.html', 2500); sh('1-bosh-sahifa')
    go('mavzu-2-7.html', 1200); sh('2-mavzu')
    go('mashq-2-7.html', 1200); sh('3-mashq')
    pg.goto(S + 'model-zichlik.html?lang=uz&mode=practice&scene=tosh'); pg.wait_for_function("window.ZICHLIK && !document.querySelector('#loader')", timeout=40000)
    pg.click('[data-go]'); pg.wait_for_selector('#ansIn', timeout=40000); pg.fill('#ansIn', '70'); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200); sh('4-zichlik-3d')
    go('mavzu-2-7.html'); pg.evaluate("localStorage.setItem('x','1')")
    pg.goto(S + 'natijalarim.html'); pg.wait_for_timeout(900); sh('5-natijalar')
    if K == 'kompyuter':
        for l in ('ru', 'en'):
            go('mavzu-3-3.html'); pg.click(f'button[data-lang={l}]'); pg.wait_for_timeout(900); sh('6-mavzu-' + l)
    b.close()
