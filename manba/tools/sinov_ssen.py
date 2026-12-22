"""Ssenariy sinovlari: z — zichlik, s — mavzu/mashq oqimi, l — laboratoriya va natijalar, w — kengliklar, k — WebGLsiz va klaviatura."""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(__file__))
from sinov_js import *
OK = [0, 0]


def t(name, c, info=''):
    OK[0 if c else 1] += 1
    print(('  ✓ ' if c else '  ✗ ') + name + ('' if c else f'  → {info}'))


def zich(p):
    b, c, pg = new(p); u = 'model-zichlik.html?lang=uz&mode=practice&scene=tosh'; pg.goto(B + u); pg.wait_for_function("window.ZICHLIK && !document.querySelector('#loader')", timeout=40000)
    t('nazorat hisoblari', pg.evaluate("""()=>{const z=ZICHLIK,c=(a,b)=>Math.abs(a-b)<1e-3;return c(z.kub(2),8)&&c(z.rho(21.6,8),2.7)&&c(z.kub(4),64)&&c(2.7*64,172.8)&&c(z.siqish(40,70),30)&&c(z.rho(75,30),2.5)&&c(z.tara(180,80),100)&&c(z.rho(100,125)*1000,800)&&c(z.botgan(600,1000),.6)&&c(z.kuch(1000,1000,.001,1),0)&&c(z.botgan(920,1025),.89756)&&z.rho(5,0)===null&&z.rho(NaN,2)===null}"""))
    t('birliklar', pg.evaluate("""()=>['2,7 g/cm³','2.7 g/cm^3','2700 kg/m³','2,7*10^3 kg/m3'].every(x=>F8.check(x,[2.7,'g/cm³'],.01).ok)&&!F8.check('2700 kg',[2.7,'g/cm³'],.01).ok&&F8.check('0,5 A',[.5,'A']).ok&&F8.check('500 mA',[.5,'A']).ok&&!F8.check('500 MA',[.5,'A']).ok&&/kichik|Kichik/i.test(F8.check('500 ma',[.5,'A']).msg)&&F8.check('5e-1 A',[.5,'A']).ok&&F8.check('5·10⁻¹ A',[.5,'A']).ok&&F8.check('-3 μC',[-3,'μC']).ok&&!F8.check('3 μC',[-3,'μC']).ok&&F8.check('0,5 kW·soat',[1.8,'MJ']).ok&&F8.check('0 N/C',[0,'N/C']).ok&&F8.check('0',[0,'N/C']).ok&&F8.check('220 000 Ω',[220,'kΩ']).ok"""))
    pg.click('[data-go]'); pg.wait_for_selector('#ansIn', timeout=40000); hud = pg.inner_text('#hud'); t('tosh: 75,0 g va V₁ = 40 ml ko‘rinadi, V₂ yashirin (lupadan o‘qiladi)', '75,0 g' in hud and '40 ml' in hud and '70' not in hud, hud)
    pg.fill('#ansIn', '70 ml'); pg.click('#ansGo'); m = pg.inner_text('#ansFb'); t('xato 70 → ayirma eslatmasi', 'ayirma' in m, m)
    pg.fill('#ansIn', ''); pg.click('#ansGo'); t('bo‘sh javob', 'nol deb' in pg.inner_text('#ansFb'), pg.inner_text('#ansFb'))
    pg.fill('#ansIn', '30 cm³'); pg.click('#ansGo'); t('hajm 30 cm³', 'Hajm to‘g‘ri' in pg.inner_text('#ansFb'), pg.inner_text('#ansFb'))
    pg.fill('#ansIn', '2,5 g/cm³'); pg.click('#ansGo'); t('zichlik 2,5 g/cm³', pg.locator('#ansFb.ok').count() == 1 and '2,50' in pg.inner_text('#ansFb'), pg.inner_text('#ansFb')); pg.screenshot(path='/tmp/z_tosh.jpg', type='jpeg', quality=75)
    t('xato yo‘q', not pg.errs, pg.errs); b.close()


def sahnalar(p, mds):
    b, c, pg = new(p); pg.set_viewport_size(dict(width=500, height=420)); bad = []
    for md in mds:
        for s in ('hajm', 'kub', 'tosh', 'suyuqlik', 'suzish', 'aysberg', 'minora', 'kema'):
            i = ['hajm', 'kub', 'tosh', 'suyuqlik', 'suzish', 'aysberg', 'minora', 'kema'].index(s)
            if s == 'hajm': pg.goto(B + f'model-zichlik.html?mode={md}&scene={s}'); pg.wait_for_function("window.ZICHLIK && !document.querySelector('#loader')", timeout=40000)
            else: pg.click(f'#scenes .btn >> nth={i}')
            pg.wait_for_timeout(250); tx = pg.inner_text('body')
            if 'NaN' in tx or 'Infinity' in tx or 'undefined' in tx or pg.locator('#scenes .btn.on').inner_text()[0] != str(i + 1): bad.append((md, s))
    t('8 sahna ochildi: ' + mds[0], not bad, bad)
    n0 = pg.evaluate("performance.getEntriesByType('resource').length")
    for k in range(10): pg.click(f'#scenes .btn >> nth={k % 8}'); pg.wait_for_timeout(60)
    t('10 marta almashtirish: xato va yangi yuklama yo‘q', pg.evaluate("performance.getEntriesByType('resource').length") == n0 and not pg.errs, pg.errs); b.close()


def ssen(p):
    b, c, pg = new(p); go(pg, 'mavzu-2-7.html'); t('13 bo‘lim tartibda', pg.evaluate("[...document.querySelectorAll('.doc-sec')].map(e=>e.id).join()") == 'kirish,nazariya,model3d,reja,noaniqlik,si,xatolar,test,blits,masalalar,lab,adabiyot,oqituvchi')
    t('zichlik oldindan yuklanmagan', pg.evaluate("!document.querySelector('iframe.m3d').src")); r = '.reja >> nth=0'; R = pg.locator(r); R.scroll_into_view_if_needed(); R.locator('[role=tab]').nth(1).click(); R.locator('[data-save-tx]').click(); t('tanlovsiz taxmin rad', 'tanlang' in R.locator('.step-pane:not([hidden]) .fbk').first.inner_text())
    R.locator('.opt-list input').nth(0).check(); R.locator('.tsab').fill('menimcha shunday'); R.locator('[data-save-tx]').click(); R.locator('[role=tab]').nth(4).click(); t('taxmin tushuntirishda chiqdi', 'menimcha shunday' in R.locator('.tx-back').inner_text())
    R.locator('[role=tab]').nth(5).click(); R.locator('[data-xato="1"]').click(); t('xato: tajribaga qaytish', 'Tajribani qaytarib' in R.locator('.fbk[data-right]').inner_text()); R.locator('[data-redo]').click(); t('3-qadamga qaytdi', R.locator('[role=tab]').nth(2).get_attribute('aria-selected') == 'true')
    R.locator('[role=tab]').nth(2).focus(); pg.keyboard.press('ArrowRight'); t('klaviatura: keyingi qadam', R.locator('[role=tab]').nth(3).get_attribute('aria-selected') == 'true')
    pg.locator('#model3d .v3').scroll_into_view_if_needed(); pg.wait_for_function("document.querySelector('#model3d .v3')._v"); pg.evaluate("document.querySelector('#model3d .v3')._v.set({U:12,R:12})"); t('12 V, 12 Ω → 1 A', '1,000' in pg.inner_text('#model3d .v3-read'), pg.inner_text('#model3d .v3-read'))
    m = pg.locator('#masalalar .mcard').first; mid = m.get_attribute('data-id'); a = json.loads(m.locator('.sub').first.get_attribute('data-ans'))[0]; m.locator('input').first.fill('220 V'); m.locator('[data-check-ans]').first.click(); t('masala: to‘g‘ri', m.locator('.fbk.ok').count() == 1, a)
    m2 = pg.locator('#masalalar .mcard').nth(1); [m2.locator('[data-hint]').first.click() for _ in range(3)]; t('3 yordam ochildi', m2.locator('.hints').first.locator('li:not([hidden])').count() == 3)
    for lg, w in (('ru', 'Проверить'), ('en', 'Check'), ('uz', 'Tekshirish')):
        pg.click(f'.lang-switch [data-lang={lg}]'); pg.wait_for_timeout(500); t(f'til {lg}: javob saqlandi', m.locator('input').first.input_value() == '220 V' and pg.evaluate('document.documentElement.lang').startswith(lg)); x = m2.locator('[data-check-ans]').first.inner_text(); t(f'til {lg}: tugma', w in x, x)
    pg.click('[data-alif]'); pg.wait_for_timeout(300); x = pg.inner_text('#kirish h2'); h = pg.inner_text('.crumbs'); t('yangi alifbo', 'Boş sahifa' in h, h); t('havolalar buzilmagan', pg.evaluate("[...document.querySelectorAll('a[href]')].every(a=>!/[şçöğ]/.test(a.getAttribute('href')))")); pg.click('[data-alif]'); pg.wait_for_timeout(200); t('eski alifbo qaytdi', 'Bosh sahifa' in pg.inner_text('.crumbs'))
    pg.click('[data-zichlik]'); fr = pg.frame_locator('iframe.m3d'); fr.locator('#scenes .btn').first.wait_for(timeout=40000); t('zichlik ochildi, model qiymati o‘zgarmadi', pg.evaluate("document.querySelector('#model3d .v3')._v.p.U") == 12); pg.click('[data-zichlik-close]'); t('zichlik yopildi', pg.locator('#zichlik-oyna').is_hidden())
    pg.reload(); pg.wait_for_selector('html.f8-ready'); t('yangilangach saqlangan', pg.evaluate(f"document.querySelector('[data-id=\"{mid}\"]').classList.contains('solved')")); go(pg, 'masalalar.html?mavzu=2.7'); t('bankda ham bajarilgan', pg.evaluate(f"document.querySelector('[data-id=\"{mid}\"]').classList.contains('solved')")); t('filtr mavzu', '14 ta' in pg.inner_text('.mcount'), pg.inner_text('.mcount'))
    pg.select_option('[name=mavzu]', ''); pg.fill('[name=q]', 'siğim'); pg.wait_for_timeout(200); n1 = pg.inner_text('.mcount'); pg.fill('[name=q]', 'sig‘im'); pg.wait_for_timeout(200); t('qidiruv alifboga bog‘liq emas', n1 == pg.inner_text('.mcount') and 'Topildi: 0' not in n1, n1)
    go(pg, 'mashq-2-7.html'); t('9 bo‘lim tartibda', pg.evaluate("[...document.querySelectorAll('.doc-sec')].map(e=>e.id).join()") == 'maqsad,tushuncha,diqqat,amaliy,murakkab,model3d,tatbiq,eslatma,davomi'); pg.locator('#model3d').scroll_into_view_if_needed(); pg.wait_for_selector('.prac input'); t('mashq rejimi: javob yashirin', '?' in pg.inner_text('.v3-read'), pg.inner_text('.v3-read')); v = pg.evaluate("(()=>{const V=document.querySelector('[data-practice]')._v;return V.sc.truth(V.p).I})()"); pg.fill('.prac input', f'{v:.4g} A'.replace('.', ',')); pg.click('.prac [data-c]'); t('mashq rejimi: javob', pg.locator('.prac .fbk.ok').count() == 1, pg.inner_text('.prac')); t('xatolar yo‘q', not pg.errs, pg.errs); b.close()


def lab(p):
    b, c, pg = new(p); res = []
    for f in sorted(os.path.basename(x) for x in glob.glob(SAYT + '/lab-*.html')):
        go(pg, f); pg.evaluate("""()=>{document.querySelector('.lab-modes [data-labmode=self]').click();const L=JSON.parse(document.querySelector('.labdata').textContent),sc=L3.S[L.sc],V=document.querySelector('.v3')._v;
document.querySelectorAll('.equip label').forEach((l,i)=>l.querySelector('input').checked=!!L.equip[i][1]);document.querySelector('[data-equip]').click();
document.querySelectorAll('table.lt tbody tr').forEach(tr=>{tr.querySelector('[data-set]').click();const T=sc.truth(V.p),v=Object.assign({},V.p);L.cols.forEach(c=>{if(c[3]==='read'){v[c[0]]=+T[c[0]].toPrecision(4);tr.querySelector(`td[data-k="${c[0]}"] input`).value=String(v[c[0]]).replace('.',',')}});L.cols.forEach(c=>{if(c[3]==='calc'){v[c[0]]=Function(...Object.keys(v),'return '+c[4])(...Object.values(v));tr.querySelector(`td[data-k="${c[0]}"] input`).value=String(+v[c[0]].toPrecision(4)).replace('.',',')}});tr.querySelector('[data-row]').click()});
const x=document.querySelector('.lxul');x.value='=1+1 bog‘lanish topildi, 3 ta o‘lchash';x.dispatchEvent(new Event('input'));document.querySelector('[data-labsave]').click()}"""); s = pg.inner_text('[data-r=sum]'); t(f + ' 8/8', s.startswith('8 / 8'), s + ' ' + ' '.join(pg.locator('.why').all_inner_texts()))
    t('xulosa holati', 'o‘qituvchi tekshiruvi' in pg.inner_text('[data-r="4"]'))
    with pg.expect_download() as d: pg.click('[data-csv]')
    s = open(d.value.path(), encoding='utf-8').read(); t('CSV: formula ishga tushmaydi', "'=1+1" in s, s)
    go(pg, 'natijalarim.html'); tx = pg.inner_text('.natija'); t('natijalarda laboratoriya', tx.count('8/8') == 9, tx[-600:]);
    with pg.expect_download() as d: pg.click('[data-csvall]')
    t('umumiy CSV', 'F8-B05-M09' in open(d.value.path(), encoding='utf-8').read()); pg.screenshot(path='/tmp/natija.jpg', type='jpeg', quality=70); pg.click('[data-wipe]'); pg.click('[data-wipe-no]'); t('bekor qilish saqlaydi', pg.inner_text('.natija').count('8/8') == 9); pg.click('[data-wipe]'); pg.click('[data-wipe-ok]'); t('tozalash', pg.evaluate("Object.keys(localStorage).filter(k=>k.startsWith('f8:')).length") == 0); t('xatolar yo‘q', not pg.errs, pg.errs); b.close()


def keng(p):
    b, c, pg = new(p); bad = []
    for u in ('index.html', 'mavzu-2-7.html', 'mashq-2-7.html', 'mavzu-1-3.html', 'mashq-4-4.html', 'masalalar.html?mavzu=2.9', 'natijalarim.html', 'lab-2-9.html', 'bob-2.html', 'qoshimcha.html', 'formulalar.html', 'oqituvchi.html', 'laboratoriya.html', 'model.html?sahna=om', 'reja.html'):
        go(pg, u); pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        for w in (320, 360, 390, 768, 1024, 1440):
            pg.set_viewport_size(dict(width=w, height=800)); pg.wait_for_timeout(120); r = pg.evaluate("""()=>{const W=document.documentElement.clientWidth,o=document.documentElement.scrollWidth;if(o<=W+1)return null;const e=[...document.querySelectorAll('main *')].filter(x=>{if(x.getBoundingClientRect().right<=W+1)return false;for(let q=x.parentElement;q;q=q.parentElement)if(/auto|scroll|hidden|clip/.test(getComputedStyle(q).overflowX))return false;return true}).slice(0,4).map(x=>x.tagName+'.'+x.className+':'+x.textContent.slice(0,30));return [o,e]}""")
            if r: bad.append((u, w, r))
    t('6 kenglik × 15 sahifa: gorizontal siljish yo‘q', not bad, bad); b.close()


def qulay(p):
    b, c, pg = new(p); pg.add_init_script("HTMLCanvasElement.prototype.getContext=(o=>function(t,...a){return /webgl/.test(t)?null:o.call(this,t,...a)})(HTMLCanvasElement.prototype.getContext)"); go(pg, 'mashq-2-7.html'); pg.locator('#model3d').scroll_into_view_if_needed(); pg.wait_for_selector('.prac input'); t('WebGLsiz: xabar, boshqaruv, savol', '3D ko‘rinish ochilmadi' in pg.inner_text('#model3d') and pg.locator('#model3d input[type=range]').count() == 2); v = pg.evaluate("(()=>{const V=document.querySelector('[data-practice]')._v;return V.sc.truth(V.p).I})()"); pg.fill('.prac input', f'{v:.4g} A'); pg.click('.prac [data-c]'); t('WebGLsiz: tekshiruv ishlaydi', pg.locator('.prac .fbk.ok').count() == 1); t('xatolar yo‘q (WebGLsiz)', not pg.errs, pg.errs); b.close()
    b, c, pg = new(p); pg.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('yopiq')}})"); go(pg, 'mavzu-1-1.html'); t('xotira yopiq: ogohlantirish', 'saqlanadi' in pg.inner_text('.f8-notice')); t('xotira yopiq: xato yo‘q', not pg.errs, pg.errs); b.close()
    b, c, pg = new(p, reduced_motion='reduce'); go(pg, 'mavzu-2-4.html'); pg.locator('#model3d').scroll_into_view_if_needed(); pg.wait_for_function("document.querySelector('#model3d .v3')._v"); t('kam harakat: model o‘zi yurmaydi', pg.evaluate("document.querySelector('#model3d .v3')._v.paused"))
    pg.goto(B + 'mavzu-1-1.html'); pg.keyboard.press('Tab'); t('birinchi Tab — asosiy mazmunga o‘tish', pg.evaluate("document.activeElement.className") == 'skip-link'); pg.wait_for_selector('html.f8-ready')
    r = pg.evaluate("""()=>[...document.querySelectorAll('button,input,select,textarea')].filter(e=>!(e.textContent||'').trim()&&!e.getAttribute('aria-label')&&!e.closest('label')&&!(e.id&&document.querySelector(`label[for="${e.id}"]`))).map(e=>e.outerHTML.slice(0,120))"""); t('nomsiz boshqaruv yo‘q', not r, r[:5]); r = pg.evaluate("[...document.querySelectorAll('img')].filter(i=>!i.alt).length"); t('rasmlarda matn bor', r == 0, r)
    sm = pg.evaluate("[...document.querySelectorAll('main button, main .btn, main select')].filter(e=>e.offsetHeight&&e.offsetHeight<43.5).map(e=>e.className+':'+e.offsetHeight+e.innerText.slice(0,20)).slice(0,12)"); t('tugmalar ≥ 44 px', not sm, sm); b.close()


if __name__ == '__main__':
    with sync_playwright() as p: {'z': zich, 's': ssen, 'l': lab, 'w': keng, 'k': qulay, 'zd': lambda p: sahnalar(p, ['demo']), 'zp': lambda p: sahnalar(p, ['practice'])}[sys.argv[1]](p)
    print(sys.argv[1], 'o‘tdi', OK[0], 'o‘tmadi', OK[1])
