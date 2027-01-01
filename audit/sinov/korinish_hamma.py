# -*- coding: utf-8 -*-
"""Sinov sahifalaridan boshqa hamma sahifa: 390×844 va 1366×768, kunduzgi va tungi (rang tugmasi bilan), 200 % kattalashtirish.
Siljish, qirqilgan yozuv, panel ustma-ustligi, til tugmalari; kontrast rangga bog'liq, tilga emas, shuning uchun u o'zbekcha holatda piksel bo'yicha o'lchanadi.
Lug'ati ulangan (js/til/) sahifalar uch tilda, qolganlari o'zbekcha holatda o'lchanadi.
Ishlatish: python korinish_hamma.py <qoldiq>/<bo'luvchi> [ish]"""
import glob, re, sys
import korinish as K
from yadro import *
QO, BO = map(int, sys.argv[1].split('/')) if __name__ == '__main__' else (0, 1); ISH = int(sys.argv[2]) if len(sys.argv) > 2 else 4; ILD = ILDIZ
B = sorted(os.path.basename(f) for f in glob.glob(ILD + '/*.html')); B = [b for b in B if b not in K.SAH and not b.startswith('namuna-')]
class _Uch:  # til tanlagichi bor sahifa: lug'ati ulangan
    def match(s, b): return 'js/til/' in open(f'{ILD}/{b}', encoding='utf-8').read()
ASOSIY = _Uch()
def tayyor(b): return '!!window.__lab||!!window.__namuna' if re.match(r'mavzu-\d+-\d+\.html', b) else '!!window.__ms' if re.match(r'(mashq|masala)-\d', b) else 'document.readyState==="complete"'
RANG = "()=>{document.querySelectorAll('style').forEach(e=>{if(e.textContent.startsWith('*,*::before,*::after{-webkit-text-fill'))e.remove()});scrollTo(0,0);const b=document.querySelector('.theme-btn');if(b)b.click();return[document.documentElement.dataset.theme,!!b]}"
async def bet(s, b, til, w, h, dpr=1):
    asosiy = bool(ASOSIY.match(b)); cx = await s.kontekst(w, h, skriptlar=(), device_scale_factor=dpr); pg = await cx.new_page(); pg.set_default_timeout(15000); pg.xato = []; pg.on('pageerror', lambda e: pg.xato.append(str(e)[:160])); await pg.goto(BAZA + f'{b}?lang={til}', wait_until='load', timeout=60000); await pg.wait_for_function(tayyor(b), timeout=30000); await pg.evaluate('window.F8I&&F8I.ready')
    await pg.evaluate("()=>document.querySelectorAll('.reveal,[data-reveal]').forEach(e=>e.classList.add('in','visible'))"); await pg.wait_for_timeout(450); q = f'{w}×{h}' + (' (200 %)' if dpr == 2 else '')
    for rang in ('light', 'dark') if dpr == 1 else ('light',):
        if rang == 'dark':
            r = await pg.evaluate(RANG); await pg.wait_for_timeout(700)
            if r[0] != 'dark': s.yoz(f'KORH-rang-{b[:-5]}-{til}-{w}', b, til, 'Rang tugmasi bosiladi', 'tungi rejim yoqiladi', r, False, qurilma=q, rang=rang, rejim='ko‘rinish'); break
        o = await pg.evaluate(K.OLCH); I = f'{b[:-5]}-{til}-{w}{"z" if dpr == 2 else ""}-{rang}'
        s.yoz('KORH-siljish-' + I, b, til, 'Sahifa ochiladi, o‘lchanadi', 'gorizontal siljish yo‘q, yozuvlar qirqilmagan, panel elementlari ustma-ust emas', f"siljish {o['sx']} px; qirqilgan {o['qir']}; ustma-ust {o['us']}; istisno {pg.xato[:1]}", o['sx'] <= 1 and not o['qir'] and not o['us'] and not pg.xato, qurilma=q, rang=rang, rejim='ko‘rinish')
        if asosiy: s.yoz('KORH-til-tugma-' + I, b, til, 'UZ/RU/EN tugmalari o‘lchanadi', '3 ta tugma ekranda, bosiladi, kamida 24×24 px, tanlangani belgilangan', o['tb'], len(o['tb']) == 3 and all(x[3] and x[4] and x[1] >= 24 and x[2] >= 24 for x in o['tb']) and [x[0] for x in o['tb'] if x[5] == 'true'] == [til], qurilma=q, rang=rang, rejim='ko‘rinish')
        if til == 'uz' and dpr == 1: await pg.evaluate('()=>Promise.race([Promise.all(document.getAnimations().filter(a=>isFinite(a.effect.getComputedTiming().endTime)).map(a=>a.finished.catch(()=>0))),new Promise(r=>setTimeout(r,4000))])'); n, jami, past = await K.kontrast(pg); s.yoz('KORH-kontrast-' + I, b, til, 'Hamma ko‘rinadigan matnning fonga nisbatan kontrasti piksel bo‘yicha o‘lchanadi', 'oddiy matn ≥ 4,5:1, yirik matn ≥ 3:1', f'{n}/{jami} matn bo‘lagi, past {len(past)}: {past[:6]}', not past, qurilma=q, rang=rang, rejim='ko‘rinish')
    await cx.close()
if __name__ == '__main__':
    s = Sinov(f'korinish-hamma-{QO}', ISH); FAQAT = sys.argv[3:]
    if FAQAT == ['qayta']:  # avval o'tmagan holatlar (sahifa, til, o'lcham) to'liq takrorlanadi
        s = Sinov('korinish-hamma-qayta', ISH); X = set()
        for f in glob.glob(CHIQISH + '/korinish-hamma-[01].json'):
            for r in json.load(open(f, encoding='utf-8')):
                if r['holat'] == 'PASS': continue
                m = re.match(r"bet:\('([^']+)', '(\w+)', (\d+), (\d+)(?:, (\d))?\)", r['id'])  # brauzer yopilib bajarilmagan holat: o'lcham faqat ID da
                if m: X.add((m[1], m[2], int(m[3]), int(m[4]), int(m[5] or 1)))
                else: w, h = map(int, r['qurilma'].split(' ')[0].split('×')); X.add((r['sahifa'], r['til'], w, h, 2 if '200' in r['qurilma'] else 1))
        print(len(X), 'holat takrorlanadi', flush=True)
        for x in sorted(X): s.qosh(bet, *x)
        s.yur(); sys.exit()
    for i, b in enumerate(B):
        if i % BO != QO or (FAQAT and not any(b.startswith(f) if f.endswith('.') else f in b for f in FAQAT)): continue
        for t in (('uz', 'ru', 'en') if ASOSIY.match(b) else ('uz',)): s.qosh(bet, b, t, 1366, 768); s.qosh(bet, b, t, 390, 844); s.qosh(bet, b, t, 683, 384, 2)
    s.yur()
