# -*- coding: utf-8 -*-
"""Bosh sahifa: mavzu va bob nomlari ichki sahifalardagi bilan bir xilmi, sonlari fayllarga mosmi; qidiruv har mavzu va atamani uch tilda, har xil yozilishda topadimi;
til almashganda natija ham almashadimi; klaviatura bilan ochiladimi; telefonda ko'rinmaydigan rasm yuklanmaydimi.
Ishlatish: python bosh_sahifa.py   (F8_ILDIZ, F8_BAZA, F8_CHIQISH)"""
import glob, html, re
from lxml import html as LH
from yadro import *
ILD = ILDIZ; TIL = ('uz', 'ru', 'en')
def o(p): return open(f'{ILD}/{p}', encoding='utf-8').read()
def hujjat(p): return LH.document_fromstring(o(p).encode('utf-8'), parser=LH.HTMLParser(encoding='utf-8'))
def lugat(p): s = o(f'js/til/{p}.js'); return json.JSONDecoder().raw_decode(s[s.index('{'):])[0]['sahifa']
toza = lambda s: re.sub(r'\s+', ' ', re.sub('[‘’ʻʼ`]', "'", html.unescape(re.sub(r'<[^>]+>', '', s or '')))).strip()
def sarlavha(p, t):
    e = hujjat(p + '.html').xpath('//h1')[0]; return re.sub(r'^\d+\.\d+\.?\s*', '', toza(e.text_content() if t == 'uz' else lugat(p)[t][e.get('data-i')]))
def manba():
    """glossariy atamalari va mavzulardagi «Bilimlar xaritasi → Hodisa»: {(mavzu, uz, ru, en)}"""
    R = set(); L = lugat('glossariy')
    for p in hujjat('glossariy.html').xpath('//main//section//p[b and @data-i]'):
        q = [toza(p.xpath('./b')[0].text_content())] + [toza((re.search(r'<b>(.*?)</b>', L[t].get(p.get('data-i'), ''), re.S) or ['', ''])[1]) for t in ('ru', 'en')]
        for a in p.xpath('.//a/@href')[:1]: R.add((a.replace('mavzu-', '').split('.html')[0].replace('-', '.'), *q))
    for f in sorted(glob.glob(ILD + '/mavzu-?-*.html')):
        b = os.path.basename(f)[:-5]
        if 'oqituvchi' in b: continue
        for e in hujjat(b + '.html').xpath('//ol[@class="n-xarita"]/li[b]')[:9]:
            if toza(e.xpath('./b')[0].text_content()) == 'Hodisa': L = lugat(b); R.add((b[6:].replace('-', '.'), toza(e.text_content())[6:].strip(), *[toza(re.sub(r'<b>.*?</b>', '', L[t].get(e.get('data-i'), ''), count=1)) for t in ('ru', 'en')])); break
    return R
QATOR = r"""()=>({m:[...document.querySelectorAll('li.mv')].map(l=>({r:l.id.slice(1).replace('-','.'),b:l.querySelector('.mvt b').textContent.trim(),n:l.querySelector('.mvt span').textContent,h:[...l.querySelectorAll('a')].map(a=>a.getAttribute('href')),t:[...l.querySelectorAll('a')].map(a=>a.textContent.replace(/\s+/g,' ').trim())})),
 b:[...document.querySelectorAll('.bobb')].map(s=>({i:s.id,e:s.querySelector('.eyebrow').textContent,h:s.querySelector('h3').textContent,n:s.querySelectorAll('li.mv').length})),c:[...document.querySelectorAll('.chips .chip')].map(e=>e.textContent)})"""
IZLA = r"""window.__izla=s=>{const i=document.querySelector('#qidiruv input'),u=document.querySelector('#qidiruv .toclist');i.value=s;i.dispatchEvent(new Event('input',{bubbles:true}));return[...u.children].map(l=>({t:l.textContent.replace(/\s+/g,' ').trim(),h:l.querySelector('a')?l.querySelector('a').getAttribute('href'):null}))}"""
HAMMASI = r"""()=>{const L={uz:0,ru:1,en:2}[F8I.lang],U=r=>'mavzu-'+r.replace('.','-')+'.html',X=[];let n=0;
 for(const x of BOSH.m){n+=2;const a=__izla(x[0]),b=__izla(x[L+1]);if(!a[0]||a[0].h!==U(x[0])||!a[0].t.startsWith(x[0]+' '+x[L+1]))X.push(x[0]);if(!b.some(y=>y.h===U(x[0])))X.push(x[L+1])}
 for(const x of BOSH.a){n++;if(!__izla(x[L+2]).some(y=>y.h&&y.h.split('#')[0]===U(x[0])&&y.t.includes(x[L+2])))X.push(x[0]+' '+x[L+2])}return[n,X]}"""
# bir guruhdagi yozilishlar bir xil va bo'sh bo'lmagan natija berishi kerak
GURUH = {'uz': [['o‘lchash', "o'lchash", 'oʻlchash', 'olchash', 'ölçash', 'O‘LCHASH', '  o‘lchash '], ['Joul–Lens', 'Joul-Lens', 'joul lens'], ['kVt·soat', 'kVt soat', 'kvtsoat'], ['ketma-ket', 'ketma ket'], ['sig‘im', "sig'im", 'sigim']],
         'ru': [['теплоёмкость', 'теплоемкость', 'ТЕПЛОЁМКОСТЬ'], ['Джоуля–Ленца', 'Джоуля-Ленца', 'джоуля ленца'], ['кВт·ч', 'кВт ч', 'кВтч'], ['Киловатт-час', 'киловатт час']],
         'en': [['Ohm’s law', "ohm's law", 'ohms law'], ['Joule–Lenz', 'joule-lenz', 'joule lenz'], ['Ampère force', 'ampere force'], ['kWh', 'kwh'], ['Earth’s', "earth's"]]}
YOQ = {'uz': 'Hech narsa topilmadi. Boshqa so‘z bilan urinib ko‘ring.', 'ru': 'Ничего не найдено. Попробуйте другое слово.', 'en': 'Nothing found. Try another word.'}
OCH = lambda t, h='': f'index.html?lang={t}{h}'
async def nom(s, t):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, OCH(t)); D = await pg.evaluate(QATOR); await cx.close()
    x = [(m['r'], toza(m['n']), sarlavha('mavzu-' + m['r'].replace('.', '-'), t)) for m in D['m']]; x = [q for q in x if q[1] != q[2]]
    s.yoz(f'BOSH-nom-{t}', 'index.html', t, 'Har mavzu qatoridagi nom shu mavzu sahifasining sarlavhasi bilan solishtiriladi', '51 ta nom bir xil', f'{len(D["m"])} ta nom, farq {len(x)}: {x[:3]}', len(D['m']) == 51 and not x, rejim='bosh sahifa')
    y = [m['r'] for m in D['m'] if m['h'] != [f'{k}-{m["r"].replace(".", "-")}.html' for k in ('mavzu', 'mashq', 'masala')] or m['b'] != m['r'] or not all(q.startswith(m['r'] + '. ') for q in m['t'])]
    s.yoz(f'BOSH-havola-{t}', 'index.html', t, 'Har qatordagi uch tugma: mavzu, mashq daftari, masalalar', 'raqami va manzili shu mavzuniki, 153 havola', f'{sum(len(m["h"]) for m in D["m"])} havola, xato {y[:5]}', not y and len(D['m']) == 51, rejim='bosh sahifa')
    z = [b['i'] for b in D['b'] if toza(b['h']) not in sarlavha('bob-' + b['i'][3:], t) or [int(q) for q in re.findall(r'\d+', b['e'])] != [int(b['i'][3:]), b['n']]]
    s.yoz(f'BOSH-bob-{t}', 'index.html', t, 'Olti bob sarlavhasi bob sahifasi bilan, mavzular soni qatorlar bilan solishtiriladi', 'olti bob mos', f'{[(b["e"], b["h"]) for b in D["b"]][:2]}…; xato {z}', len(D['b']) == 6 and not z, rejim='bosh sahifa')
    K = [[len(glob.glob(ILD + '/bob-?.html')), len([f for f in glob.glob(ILD + '/mavzu-?-*.html') if 'oqituvchi' not in f])], [sum('id="lab"' in o(os.path.basename(f)) for f in glob.glob(ILD + '/mavzu-?-*.html')) + len(glob.glob(ILD + '/lab-*.html'))], [sum(o(os.path.basename(f)).count('data-rid="') for f in glob.glob(ILD + '/qoshimcha-*.html'))],
         [sum(o(os.path.basename(f)).count('class="q"') for f in glob.glob(ILD + '/mavzu-?-*.html') if 'oqituvchi' not in f)], [sum(len({a or b for a, b in re.findall(r'"id":"(M\d+)"|\b(M\d+):\[', o('js/uch/' + os.path.basename(f)))}) for f in glob.glob(ILD + '/js/uch/*.js'))]]
    C = [[int(q) for q in re.findall(r'(?<![A-Za-z])\d+(?!D\b)', c)] for c in D['c']]; s.yoz(f'BOSH-son-{t}', 'index.html', t, 'Bob, mavzu, 3D laboratoriya, reja bandi, test savoli va masala soni fayllardan sanaladi', f'yozilgan sonlar fayllardagiga teng: {K}', f'{D["c"]} → {C}', C == K, rejim='bosh sahifa')
async def qidiruv(s, t):
    cx = await s.kontekst(skriptlar=(IZLA,)); pg = await s.sahifa(cx, OCH(t)); n, x = await pg.evaluate(HAMMASI); s.yoz(f'BOSH-qidir-{t}', 'index.html', t, 'Har mavzu raqami va nomi, har atama qidiriladi', 'hammasi topiladi, havolasi o‘z mavzusiga boradi', f'{n} so‘rov, topilmagan {len(x)}: {x[:5]}', n > 200 and not x, rejim='bosh sahifa: qidiruv')
    X = []
    for g in GURUH[t]:
        r = [[y['h'] for y in await pg.evaluate('s=>__izla(s)', q)] for q in g]; X += [(q, len(a)) for q, a in zip(g, r) if a != r[0] or not a or None in a]
    s.yoz(f'BOSH-yozilish-{t}', 'index.html', t, 'Bir so‘z har xil yoziladi: tutuq belgisi, chiziqcha, katta harf, «ё» va «е», «è» va «e»', 'har yozilishda bir xil natija', f'{sum(map(len, GURUH[t]))} yozilish, {len(GURUH[t])} guruh; farq {X[:4]}', not X, rejim='bosh sahifa: qidiruv')
    a = await pg.evaluate("()=>[__izla('zzqq'),__izla('a').length,__izla('').length,__izla('ma').length,__izla('a').length]"); ok = [q['t'] for q in a[0]] == [YOQ[t]] and a[1] == a[2] == a[4] == 0 and 0 < a[3] <= 20
    s.yoz(f'BOSH-chegara-{t}', 'index.html', t, 'Yo‘q so‘z, bitta harf, bo‘sh maydon va juda ko‘p natijali «ma» yoziladi', f'«{YOQ[t]}»; bitta harfda va bo‘sh maydonda ro‘yxat bo‘sh; ko‘pi bilan 20 natija', f'«{a[0][0]["t"] if a[0] else ""}»; {a[1:]}', ok, rejim='bosh sahifa: qidiruv')
    await pg.set_viewport_size({'width': 320, 'height': 640}); e = await pg.evaluate("()=>{const n=__izla('ma').length,w=innerWidth;return[n,document.documentElement.scrollWidth-w,[...document.querySelectorAll('#qidiruv .toclist li, #qidiruv .toclist a')].filter(x=>x.getBoundingClientRect().right>w+.5).length]}")
    s.yoz(f'BOSH-tor-{t}', 'index.html', t, '320 px enli ekranda natijalar ro‘yxati ochiladi', 'sahifa yon tomonga siljimaydi, natija chetdan chiqmaydi', f'{e[0]} natija, siljish {e[1]} px, chiqqani {e[2]}', e[0] > 0 and e[1] <= 0 and e[2] == 0, rejim='bosh sahifa: qidiruv', qurilma='320×640'); await cx.close()
async def til(s):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, OCH('uz')); await pg.click('#qidiruv input'); await pg.keyboard.type('diffuz', delay=20); N = "()=>[F8I.lang,document.querySelector('#qidiruv input').value,[...document.querySelectorAll('#qidiruv .toclist li')].map(l=>l.textContent.replace(/\\s+/g,' ').trim()),[...document.querySelectorAll('#qidiruv .toclist a')].map(a=>a.getAttribute('href'))]"; R = [await pg.evaluate(N)]
    for t in ('ru', 'en', 'uz'): await pg.click(f'.lang-switch [data-lang={t}]'); await pg.wait_for_function('t=>F8I.lang===t', arg=t); await pg.wait_for_timeout(200); R.append(await pg.evaluate(N))
    ok = all(r[1] == 'diffuz' and r[3] == R[0][3] and r[3] for r in R) and R[0][2] == R[3][2] and re.search('[А-я]', R[1][2][0]) and 'topic' in R[2][2][0] and not pg.xato
    s.yoz('BOSH-til-almash', 'index.html', 'uz', '«diffuz» yoziladi, til UZ → RU → EN → UZ almashtiriladi', 'yozilgan so‘z va havolalar saqlanadi, natija matni tanlangan tilda', [(r[0], r[2][:1]) for r in R], bool(ok), rejim='bosh sahifa: qidiruv'); await cx.close()
async def klaviatura(s, t, suz):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, OCH(t)); await pg.focus('#qidiruv input'); await pg.keyboard.type(suz, delay=20); await pg.keyboard.press('Tab')
    f = await pg.evaluate("()=>{const e=document.activeElement,c=getComputedStyle(e);return[e.closest('#qidiruv .toclist')?e.getAttribute('href'):null,c.outlineStyle!=='none'&&parseFloat(c.outlineWidth)>0||c.boxShadow!=='none']}"); await pg.keyboard.press('Enter'); await pg.wait_for_url('**/mavzu-*'); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")'); u = pg.url.split('/')[-1]; l = await pg.evaluate('F8I.lang')
    await pg.go_back(); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")'); q = await pg.evaluate("()=>[F8I.lang,document.querySelector('#qidiruv input').value.length>1,document.querySelectorAll('#qidiruv .toclist a').length>0]")
    s.yoz(f'BOSH-klaviatura-{t}', 'index.html', t, f'«{suz}» yoziladi, Tab va Enter bosiladi, so‘ng ortga qaytiladi', 'fokus birinchi natijada va ko‘rinadi, mavzu shu tilda ochiladi; qaytilganda til saqlanadi, maydon va ro‘yxat bir-biriga mos', f'fokus {f}; ochildi {u}, til {l}; qaytganda {q}', f[0] is not None and f[1] and u.split('#')[0].split('?')[0] == f[0].split('#')[0] and l == t and q[0] == t and q[1] == q[2] and not pg.xato, rejim='bosh sahifa: klaviatura'); await cx.close()
async def rasm(s, w, h):
    cx = await s.kontekst(w, h, skriptlar=()); pg = await cx.new_page(); R = {}; pg.on('response', lambda r: R.__setitem__(r.url.split('/')[-1].split('?')[0], r.status) if '/img/' in r.url else None); await pg.goto(BAZA + OCH('uz'), wait_until='networkidle'); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")')
    b = await pg.evaluate("()=>{const i=document.querySelector('.hrasm img');return[i.getClientRects().length>0,i.currentSrc.split('/').pop().slice(0,20),i.naturalWidth]}"); k = await pg.evaluate("()=>[...document.querySelectorAll('.bobh')].map(e=>(getComputedStyle(e).backgroundImage.match(/url\\(\"?([^\")]+)/)||[])[1]).map(u=>u&&u.split('/').pop())"); tor = w <= 560
    ok = len(k) == 6 and all(R.get(x) == 200 for x in k) and (not b[0] and 'zanjir.jpg' not in R if tor else b[0] and b[2] > 600 and R.get('zanjir.jpg') == 200)
    s.yoz(f'BOSH-rasm-{w}', 'index.html', 'uz', 'Sahifa ochiladi, yuklangan suratlar sanaladi', 'olti bob surati yuklanadi; bosh surat ' + ('tor ekranda ko‘rsatilmaydi va yuklanmaydi' if tor else 'ko‘rinadi'), f'bob suratlari {[R.get(x) for x in k]}, bosh surat {"ko‘rinadi" if b[0] else "yashirin"}, {"yuklandi" if "zanjir.jpg" in R else "yuklanmadi"}', ok, rejim='bosh sahifa: rasmlar', qurilma=f'{w}×{h}'); await cx.close()
async def royxat(s):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, OCH('uz')); B = await pg.evaluate('()=>BOSH'); await cx.close(); M = manba(); q = lambda r: tuple(toza(x).lower() for x in r); MQ = {q(x) for x in M}; x = [a[0] + ' ' + a[2] for a in B['a'] if q((a[0], *a[2:5])) not in MQ]
    s.yoz('BOSH-royxat', 'index.html', 'uz', 'Qidiruvdagi har atama glossariy yoki mavzudagi «Bilimlar xaritasi → Hodisa» bilan uch tilda solishtiriladi', 'atama, tarjimalari va mavzu raqami manbasidagidek', f'{len(B["a"])} atama, manbasiga mos kelmagani {len(x)}: {x[:5]}', len(B['a']) >= 100 and not x, rejim='bosh sahifa: qidiruv')
if __name__ == '__main__':
    s = Sinov('bosh-sahifa', 4)
    for t in TIL: s.qosh(nom, t); s.qosh(qidiruv, t)
    s.qosh(til); s.qosh(royxat); [s.qosh(klaviatura, t, x) for t, x in (('uz', 'ampermetr'), ('ru', 'амперметр'), ('en', 'ammeter'))]; [s.qosh(rasm, w, h) for w, h in ((390, 844), (560, 900), (1366, 768))]; s.yur()
