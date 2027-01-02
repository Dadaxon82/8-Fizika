# -*- coding: utf-8 -*-
"""Til almashtirish: UZ → RU → EN → UZ. Har o'tishda matn to'liq shu tilda, javob/urinish/ball/bosqich/tajriba holati o'zgarmaydi; yangilash, o'tish va ortga qaytish."""
import sys, re
from yadro import *
SZ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sozlar.json'), encoding='utf-8'))
SZ['uz'] = [w for w in SZ['uz'] if w not in ('pisa', 'timss', 'integral', 'par', 'antenna', 'global', 'lava', 'radial', 'solenoid', 'non', 'galvani', 'abu', 'aziz', 'aziza', 'dilnoza', 'jasur', 'malika', 'sardor', 'zumrad', 'huq', 'uzo', 'bipm', 'oecd', 'framework', 'brochure')]  # uch tilda ham bir xil yoziladigan nomlar
YORDAM = "window.__SZ={uz:new Set(%s),en:new Set(%s)};" % (json.dumps(SZ['uz'], ensure_ascii=False), json.dumps(SZ['en'])) + r"""
window.__holat = () => { const vis = e => e.getClientRects().length > 0, F = [...document.querySelectorAll('main input,main textarea,main select')].filter(e => !e.closest('.f8-player'));
  return { maydon: F.map(e => [e.type || e.tagName, e.value, e.checked || false, e.disabled]), det: [...document.querySelectorAll('main details')].map(e => e.open), tab: [...document.querySelectorAll('main [role=tab]')].map(e => e.getAttribute('aria-selected')), pr: [...document.querySelectorAll('main button[aria-pressed]')].map(e => e.getAttribute('aria-pressed')), pane: [...document.querySelectorAll('main .step-pane,main .mustaqil,main .tushun,main .fbk,main .nl-oz,main .nl-dm')].map(e => e.hidden), sinf: [...document.querySelectorAll('main .q,main .ms-item')].map(e => e.className), tr: document.querySelectorAll('main tbody tr').length, ls: Object.keys(localStorage).filter(k => /^f8m?:/.test(k) && !/til|lang|rate/.test(k)).sort().map(k => k + '=' + localStorage.getItem(k)) }; };
// Aralash til: ko'rinadigan matn va o'qiladigan atributlar. Suratdagi asbob yozuvining aynan iqtibosi (5.4 vattmetr ekrani, 5.6 shchit yorlig'i) aralash til emas
window.__aralash = l => { const bad = [], N = s => s.replace(/\s+/g, ' ').trim(), rx = /[^\W\d_]+(?:[‘’'][^\W\d_]+)*/gu; const wrd = s => (s.match(/[\p{L}]+(?:[‘’'][\p{L}]+)*/gu) || []).map(x => x.toLowerCase());
  const chk = (s, qayer) => { const w = wrd(s.replace(/(?:[\w-]+\.)+(?:org|com|edu|gov|net|uz|ru|int|eu|fi|de)\b\S*/g, ' ').replace(/\b(?:Aziz|Азиз|NaCl|[Tt]errarium)\b/g, ' ').replace(/Ekranida WATT(?= belgisi)|plitaga \(Stove\)/g, ' ').replace(/Fizika\. (?:Hayot simfoniyasi|8-sinf)/g, ' ').replace(/\b[\w-]+\.html(?:[#?]\S*)?/g, ' ').replace(l === 'en' ? /^\s*kilo\s*$/ : /$^/, ' ').replace(/[“«](?:elektron|kahrabo|kilo|кахрабо)[”»]/gi, ' ')).filter(x => x.length > 2); if (!w.length) return; const uz = w.filter(x => __SZ.uz.has(x)), en = w.filter(x => __SZ.en.has(x)), ru = w.filter(x => /[а-яё]/.test(x)); if ((l !== 'uz' && uz.length) || (l === 'uz' && (en.length || ru.length)) || (l === 'en' && ru.length) || (l === 'ru' && en.length > 1)) bad.push([qayer, N(s).slice(0, 90), (l === 'uz' ? en.concat(ru) : uz.length ? uz : en.concat(ru)).slice(0, 4).join(',')]); };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while (n = tw.nextNode()) { const p = n.parentElement; if (!p || !n.data.trim() || p.closest('script,style,noscript,textarea,.katex-mathml,.lang-switch,#manba a,.n-fk .notranslate,[lang]:not(html)')) continue; chk(n.data, p.tagName + '.' + String(p.className.baseVal ?? p.className).split(' ')[0]); }
  for (const e of document.querySelectorAll('body [aria-label],body [title],body [alt],body [placeholder]')) { if (e.matches('.lang-switch')) continue; for (const k of ['aria-label', 'title', 'alt', 'placeholder']) { const v = e.getAttribute(k); if (v) chk(v, '@' + k); } }
  return bad.filter(b => !/\.(?:jpe?g|png|svg|webp)\b|Mikko M|Zhifeng Ren/i.test(b[1])).filter(b => !/\.jpg|Meliqo|Hayot simfoniyasi|Dadaxon|Fizika\. 8-sinf|BSB|Uzbekistan|O‘zbekiston/.test(b[1])); };
// Sahifadagi hamma boshqaruvga qiymat beradi (o'quvchi ishi o'rnida sun'iy ma'lumot)
window.__toldir = () => { const ev = (e, t) => e.dispatchEvent(new Event(t, { bubbles: true })); document.querySelectorAll('main details').forEach(d => { d.open = true; }); const nomlar = new Set();
  document.querySelectorAll('main input,main textarea,main select').forEach((e, i) => { if (e.disabled || e.closest('.f8-player,.nl-boshq,.mustaqil[hidden]')) return; if (e.type === 'radio') { if (nomlar.has(e.name)) return; nomlar.add(e.name); const g = [...document.querySelectorAll(`input[name="${e.name}"]`)]; g[i % g.length].click(); } else if (e.type === 'checkbox') { if (i % 2) e.click(); } else if (e.tagName === 'SELECT') { if (e.options.length > 1) { e.selectedIndex = 1 + i % (e.options.length - 1); ev(e, 'change'); } } else if (e.type === 'range') { e.value = +e.min + (+e.max - +e.min) * .4; ev(e, 'input'); ev(e, 'change'); } else { e.value = e.inputMode === 'decimal' ? '12,5' : 'Sinov yozuvi ' + i; ev(e, 'input'); ev(e, 'change'); } });
  const b = document.querySelector('main [data-check]'); if (b) b.click(); };"""
ORIG = r"""l => { const D = window.F8LUGAT.sahifa[l], bad = []; const A = z => z.replace(/[‘’]/g, "'"), H = new Set(Object.values(window.F8LUGAT.ui[l] || {}).map(z => A(String(z).trim()))); const N = h => { const d = document.createElement('div'); d.innerHTML = h; return d.innerHTML; }; for (const e of document.querySelectorAll('[data-i]:not([data-tq]):not(.mtitle):not([data-back])')) { const v = D[e.dataset.i]; if (/^(?:<a href="#g\d+">.<\/a>|<span class="num">\d+<\/span>.)$/u.test(v || '')) continue; if (v == null) { bad.push(e.dataset.i + ' yo‘q'); continue; } if (/\\\(|\$\$/.test(v)) continue; const x = e.tagName === 'TITLE' ? e.textContent : e.closest('.toc') ? e.innerHTML.replace(/ class="(?:on)?"/g, '') : e.innerHTML; if (A(N(x)) !== A(N(v)) && x !== v && !e.querySelector('input,select,textarea') && !(e.closest('.nl,.ms,.v3') && H.has(A(e.textContent.trim())))) bad.push(e.dataset.i + ':' + x.slice(0, 50)); } return bad.slice(0, 5); }"""
def farq(a, b): return [f"{k}[{i}] {x}→{y}" for k in a for i, (x, y) in enumerate(zip(a[k], b[k]) if isinstance(a[k], list) else [(a[k], b[k])]) if x != y][:5] + [f'{k} soni {len(a[k])}→{len(b[k])}' for k in a if isinstance(a[k], list) and len(a[k]) != len(b[k])]
QOLGAN = r"""(()=>{const q=window.__Q||(window.__Q=['ru','en'].map(l=>Object.values(F8LUGAT.sahifa[l]||{}).concat(Object.values(F8LUGAT.ui[l]||{})).join('\u0001').replace(/&nbsp;/g,'\u00a0').replace(/&amp;/g,'&').replace(/[’‘]/g,"'")).join('\u0001'));return[...F8I.missing].filter(x=>!q.includes(x.trim().replace(/[’‘]/g,"'")))})()"""  # so‘ralgan, lekin tarjimasi yo‘q satrlar; lug‘atdagi tayyor tarjimaning bo‘lagi hisobga kirmaydi
async def tayyorla(pg, nom):
    if nom.startswith('mavzu'): await pg.wait_for_function('!!window.__lab||!!window.__namuna||!document.querySelector(".nl")', timeout=25000)
    if nom.startswith('lab-'): await pg.evaluate("document.querySelector('.v3').scrollIntoView()"); await pg.wait_for_selector('.v3-on', timeout=20000)
    if re.match(r'(mashq|masala)-', nom): await pg.wait_for_function('!!window.__ms')
async def ishlat(pg, nom):
    """Sahifada o'quvchi ishini bajaradi: javoblar, tekshirish, xabarlar."""
    if nom == 'mavzu-1-2':  # alohida modul: namoyish, faraz, truba, nolga keltirish, qayd
        await pg.evaluate("async()=>{const q=s=>document.querySelector('.nl '+s),W=ms=>new Promise(r=>setTimeout(r,ms));for(let i=0;i<20&&q('[data-b=\"1\"]')&&q('[data-b=\"1\"]').disabled;i++){q('[data-a=keyin]').click();await W(20)}const m=q('[data-b=\"1\"]');if(m)m.click();await W(200)}")
    elif re.fullmatch(r'mavzu-\d-\d+', nom):
        await pg.evaluate("()=>{for(let i=0;i<20&&document.querySelector('.nl [data-b=\"1\"]').disabled;i++)document.querySelector('.nl [data-a=keyin]').click();document.querySelector('.nl [data-b=\"1\"]').click()}"); await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{const q=s=>document.querySelector('.nl '+s);const s=q('[data-s]');s.value=s.max;s.dispatchEvent(new Event('input',{bubbles:true}));q('[data-a=bosh]').click();const T=__lab.oz;T.qadam(__lab.L.tmax*.6);}") ; await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const q=s=>document.querySelector('.nl '+s);document.querySelectorAll('.nl [data-q]').forEach((e,i)=>{if(e.tagName==='SELECT')e.selectedIndex=e.options.length-1;else e.value=['45,0','120','30','7'][i%4]});q('.nl-qayd').requestSubmit();q('[data-a=tek]').click();q('[data-a=yv]').value='2,5';q('[data-a=ytek]').click()}")
    if nom == 'lab-3-2':
        await pg.evaluate("""async()=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];for(let i=0;i<12;i++){$('[data-tq=next]').click();await W(40);if(!$('.mustaqil').hidden)break}$$('.equip input').forEach((l,i)=>{l.checked=i<2||i===4});$('[data-equip]').click();$('[data-help]').click();const tr=$$('table.lt tbody tr');tr[0].querySelector('[data-set]').click();const I=t=>[...t.querySelectorAll('input')];I(tr[0])[0].value='0';I(tr[0])[1].value='0';tr[0].querySelector('[data-row]').click();I(tr[1])[0].value='7';tr[1].querySelector('[data-row]').click();$('.lxul').value='Shar ichida maydon yo‘q, tashqarida kamayadi.';$('.lxul').dispatchEvent(new Event('input'));await W(50);$('[data-labsave]').click()}""")
    await pg.evaluate('__toldir()')
    if re.match(r'(mashq|masala)-', nom):
        id = 'W4' if nom.startswith('mashq') else 'M2'
        await pg.evaluate("id=>{if(!(__ms.ochiq&&__ms.ochiq.id===id))__ms.och(id)}", id); await pg.wait_for_selector(f'article#{id}.och [data-a=tingla]'); await pg.evaluate("""()=>{const q=(k,v)=>{const e=document.querySelector(`.och [data-k="${k}"]`);if(!e)return;e.value=v;e.dispatchEvent(new Event(e.tagName==='SELECT'?'change':'input',{bubbles:true}))};q('formula','a=b');q('javob','5 kg');q('erkin','Mening xulosam')}""")
        b = pg.locator(f'article#{id} [data-a=tek], article#{id} [data-a=tekshir], article#{id} .ms-ong button.primary').first
        if await b.count(): await b.click()
    await pg.wait_for_timeout(350)
async def almash(s, nom, rang='light'):
    cx = await s.kontekst(skriptlar=(YORDAM,), rang=rang); pg = await s.sahifa(cx, nom + '.html'); await tayyorla(pg, nom); await ishlat(pg, nom); h0 = await pg.evaluate('__holat()'); y0 = await pg.evaluate('scrollY'); n = sum(len(v) for v in h0.values() if isinstance(v, list))
    S = lambda ad, til, *a: s.yoz(f'TIL-{nom}-{ad}', nom + '.html', til, *a, rejim='til almashtirish', rang=rang)
    x = await pg.evaluate("__aralash('uz')"); S('uz-boshi', 'uz', 'Sahifa ochiladi, javoblar kiritiladi', 'matn faqat o‘zbekcha', x[:4] or 'toza', not x)
    for i, (a, b) in enumerate((('uz', 'ru'), ('ru', 'en'), ('en', 'uz'))):
        await pg.click(f'.lang-switch [data-lang={b}]'); await pg.wait_for_function('l=>F8I.lang===l&&document.documentElement.lang.startsWith(l)', arg=b); await pg.wait_for_timeout(500)
        h = await pg.evaluate('__holat()'); d = farq(h0, h); S(f'{a}-{b}-holat', b, f'{a.upper()} → {b.upper()} bosiladi', f'{n} ta javob, urinish, bosqich va saqlangan qiymat o‘zgarmaydi', d or 'farq yo‘q', not d)
        x = await pg.evaluate('l=>__aralash(l)', b); m = await pg.evaluate(QOLGAN); o = await pg.evaluate(ORIG, b) if b != 'uz' else []
        S(f'{a}-{b}-matn', b, f'{a.upper()} → {b.upper()} dan keyin ko‘rinadigan matn, tugma, xabar, alt va aria-label', 'faqat tanlangan tilda, tarjimasiz kalit yo‘q', f'aralash: {x[:4]}; tarjimasiz: {m[:3]}; lug‘atdan farq: {o[:3]}' if x or m or o else 'toza', not (x or m or o))
        t = await pg.evaluate("()=>({l:document.documentElement.lang,p:[...document.querySelectorAll('.lang-switch button')].map(b=>b.dataset.lang+':'+b.getAttribute('aria-pressed')).join(' '),n:document.querySelectorAll('.lang-switch').length,ichki:document.querySelectorAll('main .lang-switch,main [data-lang],.nl [data-lang],.ms [data-lang],.v3 [data-lang]').length,t:document.title,y:scrollY})")
        S(f'{a}-{b}-selektor', b, 'Til tanlagichi va html[lang]', '1 ta umumiy tanlagich, ichki tanlagich 0 ta, html[lang] mos, faol tugma mos', t, t['n'] == 1 and t['ichki'] == 0 and t['l'].startswith(b) and f'{b}:true' in t['p'] and t['p'].count('true') == 1)
        if i == 1:  # EN da sahifani yangilash
            u = pg.url; await pg.reload(); await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")'); await pg.evaluate('F8I.ready'); await tayyorla(pg, nom); await pg.wait_for_timeout(300); r = await pg.evaluate("()=>({l:F8I.lang,h:document.documentElement.lang,ls:__holat().ls})")
            S('en-yangilash', b, 'EN holatida sahifa yangilanadi', 'til EN qoladi, saqlangan javoblar o‘zgarmaydi', f"til {r['l']}, saqlangan yozuvlar {len(r['ls'])} ta, mos: {r['ls'] == h['ls']}", r['l'] == 'en' and r['ls'] == h['ls']); await ishlat(pg, nom); h0 = await pg.evaluate('__holat()')
    if pg.xato: S('konsol', 'uz', 'konsol', 'xato yo‘q', pg.xato[:3], False)
    await cx.close()
async def yol(s):
    """Bosh sahifa → bob → mavzu → mashq, ortga/oldinga; eski ?lang= yangi tanlovni bekor qilmaydi."""
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'index.html?lang=ru'); L = lambda: pg.evaluate("()=>[F8I.lang,location.pathname.split('/').pop()+location.search+location.hash]"); Z = []
    async def kut(): await pg.wait_for_load_state(); await pg.wait_for_function('window.F8I&&document.documentElement.classList.contains("f8-ready")', timeout=20000); await pg.evaluate('F8I.ready'); await pg.wait_for_timeout(150); return await L()
    S = lambda ad, til, *a: s.yoz(f'TIL-yol-{ad}', 'index.html → bob-1 → mavzu-1-1 → mashq-1-1', til, *a, rejim='navigatsiya')
    await pg.click('main a[href="bob-1.html"]'); a = await kut(); S('otish-1', 'ru', '?lang=ru bilan bosh sahifa, 1-bobga o‘tish', 'RU saqlanadi', a, a[0] == 'ru' and a[1] == 'bob-1.html')
    await pg.click('main a[href="mavzu-1-1.html"]'); a = await kut(); S('otish-2', 'ru', '1-bobdan 1.1-mavzuga', 'RU saqlanadi', a, a[0] == 'ru')
    await pg.click('.lang-switch [data-lang=en]'); await pg.wait_for_function("F8I.lang==='en'"); await pg.click('main a[href="mashq-1-1.html"]'); a = await kut(); S('otish-3', 'en', 'Mavzuda EN tanlanadi, mashqqa o‘tiladi', 'EN', a, a[0] == 'en')
    await pg.click('.lang-switch [data-lang=uz]'); await pg.wait_for_function("F8I.lang==='uz'"); await pg.go_back(); a = await kut(); S('orqaga-1', 'uz', 'Mashqda UZ tanlanadi, «orqaga»', 'mavzu UZ da ochiladi', a, a[0] == 'uz' and a[1].startswith('mavzu-1-1'))
    await pg.go_back(); a = await kut(); await pg.go_back(); a2 = await kut(); S('orqaga-2', 'uz', 'Yana ikki marta «orqaga»: tarixdagi manzil ?lang=ru', 'eski ?lang=ru yangi UZ tanlovini bekor qilmaydi', [a, a2], a[0] == 'uz' and a2[0] == 'uz' and 'index.html' in a2[1])
    await pg.click('.lang-switch [data-lang=en]'); await pg.wait_for_function("F8I.lang==='en'"); await pg.go_forward(); a = await kut(); S('oldinga', 'en', 'Bosh sahifada EN, so‘ng «oldinga»', 'bob EN da ochiladi', a, a[0] == 'en' and a[1].startswith('bob-1')); await cx.close()
async def manzil(s):
    S = lambda ad, sah, til, *a: s.yoz(f'TIL-url-{ad}', sah, til, *a, rejim='manzil parametrlari')
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'mashq-1-1.html?x=1&lang=ru&y=2#W3', '!!window.__ms'); a = await pg.evaluate("()=>[F8I.lang,location.search+location.hash,__ms.ochiq&&__ms.ochiq.id]"); S('ochish', 'mashq-1-1.html', 'ru', '?x=1&lang=ru&y=2#W3 ochiladi', 'RU, W3 ochiq', a, a[0] == 'ru' and a[2] == 'W3')
    for l, k in (('en', '?x=1&lang=en&y=2#W3'), ('uz', '?x=1&y=2#W3')):
        await pg.click(f'.lang-switch [data-lang={l}]'); await pg.wait_for_function('l=>F8I.lang===l', arg=l); a = await pg.evaluate("()=>[F8I.lang,location.search+location.hash,__ms.ochiq&&__ms.ochiq.id]"); S('saqlash-' + l, 'mashq-1-1.html', l, f'{l.upper()} tanlanadi', f'manzil {k}, W3 ochiqligicha', a, a == [l, k, 'W3'])
        await pg.reload(); await pg.wait_for_function('!!window.__ms'); await pg.evaluate('F8I.ready'); a = await pg.evaluate("()=>[F8I.lang,location.search+location.hash]"); S('yangilash-' + l, 'mashq-1-1.html', l, 'Sahifa yangilanadi', f'{l.upper()} va manzil saqlanadi', a, a == [l, k])
    await cx.close()
    for saq, q, kut in ((None, 'xx', 'uz'), ('ru', 'xx', 'ru'), ('ru', 'en', 'en'), ('en', '', 'en'), (None, '', 'uz'), ('zz', '', 'uz')):
        cx = await s.kontekst(skriptlar=()); 
        if saq: await cx.add_init_script(f"localStorage.getItem('f8-til3')||localStorage.setItem('f8-til3','{saq}')")
        for nom in ('index', 'mavzu-1-1'):
            pg = await s.sahifa(cx, f'{nom}.html' + (f'?lang={q}' if q else '')); a = await pg.evaluate("()=>[F8I.lang,document.documentElement.lang]"); S(f'tartib-{saq}-{q or "yoq"}-{nom}', nom + '.html', kut, f'saqlangan: {saq}, havolada: {q or "yo‘q"}', f'{kut} tanlanadi', a, a[0] == kut); await pg.close()
        await cx.close()
async def yopiq_xotira(s):
    cx = await s.kontekst(skriptlar=("Object.defineProperty(window,'localStorage',{get(){throw new DOMException('denied','SecurityError')}});Object.defineProperty(window,'sessionStorage',{get(){throw new DOMException('denied','SecurityError')}})",))
    for nom in ('index', 'bob-1', 'mavzu-1-1', 'mashq-1-1', 'masala-1-1', 'lab-3-2'):
        pg = await s.sahifa(cx, nom + '.html?lang=ru'); a = await pg.evaluate('F8I.lang'); await pg.click('.lang-switch [data-lang=en]'); await pg.wait_for_function("F8I.lang==='en'"); b = await pg.evaluate("()=>[document.documentElement.lang,document.querySelector('h1').textContent.slice(0,40)]")
        s.yoz(f'TIL-xotira-{nom}', nom + '.html', 'en', 'Brauzer xotirasi butunlay yopiq, ?lang=ru, so‘ng EN', 'sahifa ishlaydi, til almashadi, xato yo‘q', [a, b, pg.xato[:2]], a == 'ru' and b[0] == 'en' and not pg.xato, rejim='localStorage yopiq'); await pg.close()
    await cx.close()
async def kech_sahna(s, nom, kut):
    """three.js 2,5 s kechikadi, shu orada til ikki marta almashadi: sahna oxirgi tilni oladi."""
    cx = await s.kontekst(skriptlar=(YORDAM,)); pg = await cx.new_page(); pg.xato = []
    async def sekin(r): await asyncio.sleep(2.5); await r.continue_()
    await pg.route('**/three.min.js', sekin); await pg.goto(BAZA + nom + '.html', wait_until='commit'); await pg.wait_for_selector('.lang-switch button'); await pg.wait_for_timeout(300)
    t = await pg.evaluate("()=>[!!window.THREE,!!window.F8I]"); await pg.evaluate("()=>document.querySelector('.lang-switch [data-lang=en]').click()"); await pg.wait_for_timeout(120); await pg.evaluate("()=>document.querySelector('.lang-switch [data-lang=ru]').click()")
    await pg.wait_for_function('document.documentElement.classList.contains("f8-ready")', timeout=20000); await tayyorla(pg, nom); await pg.wait_for_timeout(600); l = await pg.evaluate("()=>[F8I.lang,document.documentElement.lang]"); x = await pg.evaluate("__aralash('ru')"); m = await pg.evaluate(QOLGAN)
    s.yoz(f'TIL-kech-{nom}', nom + '.html', 'ru', '3D kutubxona kechikadi, bu orada EN, so‘ng RU bosiladi', 'sahna va panel oxirgi tilda (RU)', f'bosishdan oldin [THREE, F8I] {t}; til {l}; aralash {x[:3]}; tarjimasiz {m[:3]}', l[0] == 'ru' and not x and not m, rejim='sekin tarmoq'); await cx.close()
if __name__ == '__main__':
    F = sys.argv[1:]; SAH = [x for x in F if x not in ('almash', 'yol')]; F = [x for x in F if x not in SAH]  # almash dan keyin sahifa nomlari berilishi mumkin
    s = Sinov('til-holat' + ('-' + '-'.join(F) if F else '') + (f'-{SAH[0]}-{len(SAH)}' if SAH else ''), 4 if SAH else 6); NOM = SAH or ('index', 'bob-1', 'lab-3-2', 'mavzu-1-1', 'mashq-1-1', 'masala-1-1')
    if not F or 'almash' in F: [s.qosh(almash, n) for n in NOM]
    if not F or 'yol' in F: s.qosh(yol); s.qosh(manzil); s.qosh(yopiq_xotira); s.qosh(kech_sahna, 'mavzu-1-1', ''); s.qosh(kech_sahna, 'lab-3-2', '')
    s.yur()
