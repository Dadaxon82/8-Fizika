"""RU rejimida skriptlardagi tarjimasi yo'q matnlarni yig'adi:  python tools/yetishmaydi.py <bo'lak>"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(__file__))
from sinov_js import *
k = int(sys.argv[1]); M = {}
with sync_playwright() as p:
    b, c, pg = new(p); pg.add_init_script("try{localStorage.setItem('f8-lang','ru')}catch(e){}"); pg.set_viewport_size(dict(width=420, height=400))
    U = [os.path.basename(f) for f in sorted(glob.glob(SAYT + '/mashq-*.html'))] + [os.path.basename(f) for f in sorted(glob.glob(SAYT + '/lab-*.html'))] + ['natijalarim.html', 'masalalar.html', 'mavzu-2-7.html', 'model-zichlik.html', 'model-zichlik.html?mode=practice']
    for u in U[k::4]:
        if 'zichlik' in u:
            pg.goto(B + u); pg.wait_for_function("window.ZICHLIK && !document.querySelector('#loader')", timeout=40000)
            for i in range(8): pg.click(f'#scenes .btn >> nth={i}'); pg.wait_for_timeout(150)
        else:
            go(pg, u); pg.evaluate("""()=>{const h=document.querySelector('#model3d .v3, main[data-lab] .v3');if(!h)return;const V=L3.ensure(h);Object.entries(V.sc.ctl).forEach(([k,c])=>{(c.opts?c.opts.map((_,i)=>i):[c.min,c.max,(c.min+c.max)/2]).forEach(v=>V.set({[k]:v}))});document.querySelector('.prac [data-h]')?.click();document.querySelector('.prac [data-s]')?.click();document.querySelector('.prac [data-c]')?.click();document.querySelectorAll('[data-labmode=self],[data-equip],[data-help],[data-row],[data-labsave]').forEach(b=>b.click())}""")
            pg.wait_for_timeout(150)
        for m in pg.evaluate("[...F8I.missing]"): M.setdefault(m, u)
    b.close()
json.dump(M, open(f'/tmp/m_{k}.json', 'w'), ensure_ascii=False); print(k, len(M), pg.errs[:3])
