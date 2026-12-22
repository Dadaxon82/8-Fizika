"""Brauzer sinovi: barcha avtomatik topshiriqlar, test, reja, saqlash.  python tools/sinov_js.py <bo'lim>"""
import sys, os, glob, json
from playwright.sync_api import sync_playwright
ILDIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SAYT = os.path.join(ILDIZ, "sayt")
if not os.path.isdir(SAYT): SAYT = os.path.dirname(ILDIZ)  # repozitoriyda sayt ildizda turadi
B = "http://localhost:8109/8-Fizika/"
ARGS = ['--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader']
FILL = """()=>{const out={n:0,ok:0,bad:[],empty:0,wrong:0};
document.querySelectorAll('.mcard .sub[data-ans], .doc-sec > .sub[data-ans], .step-pane .sub[data-ans]').forEach(s=>{out.n++;const e=JSON.parse(s.dataset.ans),p=[...s.querySelectorAll('.pt')],b=s.querySelector('[data-check-ans]'),fb=s.querySelector('.fbk');const id=(s.closest('.mcard')?.dataset.id||s.closest('.reja')?.dataset.rid||s.closest('section')?.id)+'/'+s.dataset.b;
const set=(i,v)=>{const x=p[i].querySelector('input[type=text],select');if(x)x.value=v;else p[i].querySelectorAll('input').forEach(r=>r.checked=(r.value===String(v)))};
if(p.length!==e.length){out.bad.push(id+' soni');return}
b.click(); if(fb.classList.contains('ok'))out.bad.push(id+' bo‘sh qabul'); else out.empty++;
e.forEach((x,i)=>set(i,'v'in x?(x.v===0?'5':String(x.v*1.37+0).replace('.',','))+' '+(x.u||''):'s'in x?'zzz':(x.c?0:1)));b.click(); if(fb.classList.contains('ok'))out.bad.push(id+' xato qabul');else out.wrong++;
e.forEach((x,i)=>set(i,'v'in x?String(x.v).replace('.',',')+' '+(x.u||''):'s'in x?x.s[0]:x.c));b.click();
if(s.classList.contains('done'))out.ok++;else out.bad.push(id+' '+fb.textContent.slice(0,120)+' '+s.dataset.ans)});return out}"""


def new(p, **k):
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=ARGS); c = b.new_context(viewport=dict(width=1280, height=800), **k); pg = c.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e))); pg.on('response', lambda r: r.status >= 400 and pg.errs.append(f'{r.status} {r.url}')); pg.on('console', lambda m: m.type == 'error' and pg.errs.append('console ' + m.text[:200])); return b, c, pg


def go(pg, u): pg.goto(B + u, wait_until='load'); pg.wait_for_selector('html.f8-ready', timeout=30000)


def bank(p):
    b, c, pg = new(p); go(pg, 'masalalar.html'); r = pg.evaluate(FILL); print('bank', r['n'], 'to‘g‘ri', r['ok'], 'xato rad', r['wrong'], 'bo‘sh rad', r['empty'], r['bad'][:12], pg.errs)
    go(pg, 'mavzu-2-7.html'); print('mavzuda ko‘rindi:', pg.evaluate("document.querySelectorAll('#masalalar .mcard.solved').length"), 'mashqda:', end=' ')
    go(pg, 'mashq-2-7.html'); print(pg.evaluate("document.querySelectorAll('.mcard .sub.done').length")); b.close()


def mavzu(p, part):
    fs = sorted(os.path.basename(f) for f in glob.glob(SAYT + '/mavzu-*.html')); fs = fs[part::3]; b, c, pg = new(p); tot = [0, 0]
    pg.add_init_script("window.IntersectionObserver=class{constructor(){}observe(){}unobserve(){}disconnect(){}}")  # 3D sahnasiz tez sinov
    for f in fs:
        go(pg, f); r = pg.evaluate(FILL); tot[0] += r['n']; tot[1] += r['ok']
        q = pg.evaluate("""()=>{const z=document.querySelector('.quiz');z.querySelectorAll('.q').forEach(q=>q.querySelector(`input[value="${q.dataset.a}"]`).checked=true);z.querySelector('[data-check]').click();const m=document.querySelector('[data-mini]'),d=JSON.parse(m.dataset.mini);
 m.querySelectorAll('tbody tr').forEach((tr,i)=>{tr.querySelector('input').value=String(+L3.S[d.sc].truth(Object.assign({},d.p,{[d.k]:d.vs[i]}))[d.ask].toPrecision(3)).replace('.',',')});m.querySelector('[data-mcheck]').click();
 return [z.querySelectorAll('.q.right').length,document.querySelectorAll('.doc-sec').length,[...m.querySelectorAll('.mres')].map(x=>x.className+x.textContent).filter(x=>!/ok/.test(x)),d.vs]}""")
        if r['bad'] or q[0] != 10 or q[1] != 13 or q[2] or pg.errs: print(f, r['bad'], q, pg.errs); pg.errs.clear()
    print('mavzu', part, len(fs), 'ta sahifa, band', tot); b.close()


if __name__ == '__main__':
    with sync_playwright() as p:
        a = sys.argv[1]; bank(p) if a == 'bank' else mavzu(p, int(a))
