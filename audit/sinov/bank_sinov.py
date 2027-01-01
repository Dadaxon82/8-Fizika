# -*- coding: utf-8 -*-
"""Masalalar banki va qo'shimcha sahifalardagi javob bloklari (data-ans): har blokda bo'sh, noto'g'ri, ruxsat ichidagi va tashqarisidagi, nuqtali va vergulli javob.
To'g'ri javob fayldagi kalitdan olinadi: bu sinov tekshirgichni tekshiradi, kalitning o'zi bank.py da yechim matni bilan solishtiriladi (mustaqil yechilmagan)."""
import glob, re, sys
from yadro import *
ILD = ILDIZ
B = sorted(os.path.basename(f) for f in glob.glob(ILD + '/*.html') if 'data-ans=' in open(f, encoding='utf-8').read())
JS = r"""()=>{const E=[],N={blok:0,qism:0,sonli:0,tanlov:0,soz:0};const L=x=>{const s=Math.abs(x)>=1e5||(x!==0&&Math.abs(x)<1e-3)?(()=>{const n=Math.floor(Math.log10(Math.abs(x)));return (x/10**n).toFixed(6).replace(/0+$/,'').replace(/\.$/,'')+'·10^'+n})():String(+x.toPrecision(10));return s};
 for(const s of document.querySelectorAll('.sub[data-ans]')){const e=JSON.parse(s.dataset.ans),p=[...s.querySelectorAll('.pt')],b=s.querySelector('[data-check-ans]'),f=s.querySelector('.fbk'),id=(s.closest('article,[id]')||{}).id+'/'+(s.dataset.b||'0');N.blok++;
  const yoz=(i,v)=>{const t=p[i].querySelector('input[type=text],select');if(t)t.value=v;else p[i].querySelectorAll('input').forEach(r=>r.checked=r.value===v)};
  if(!b||p.length!==e.length){E.push([id,'tugma yoki maydon soni',p.length,e.length]);continue}
  if(s.classList.contains('done'))E.push([id,'boshida yechilgan']);
  b.click();const m0=f.textContent;if(f.hidden||!m0)E.push([id,'bo‘sh javobga xabar yo‘q']);if(s.classList.contains('done'))E.push([id,'bo‘sh qabul qilindi']);
  e.forEach((x,i)=>{N.qism++;if('v' in x){N.sonli++;yoz(i,L((x.v||1)*1.37)+' '+(x.u||''))}else if('s' in x){N.soz++;yoz(i,'qwerty')}else{N.tanlov++;const o=p[i].querySelectorAll('option[value]:not([value=""]),input').length;yoz(i,String((x.c+1)%o));if(!(x.c>=0&&x.c<o))E.push([id,'kalit indeksi',x.c,o])}});b.click();if(s.classList.contains('done'))E.push([id,'noto‘g‘ri qabul qilindi',f.textContent.slice(0,80)]);
  e.forEach((x,i)=>{if('v' in x){const t=x.t||0,k=v=>F8.check(v,[x.v,x.u],x.t,x.a).ok,u=' '+(x.u||'');if(!k(L(x.v)+u))E.push([id,'to‘g‘ri rad etildi',L(x.v)+u]);if(!k(L(x.v).replace('.',',')+u))E.push([id,'vergulli rad etildi',L(x.v)]);if(t&&x.v&&!x.a){if(!k(L(x.v*(1+.9*t))+u))E.push([id,'ruxsat ichida rad etildi',L(x.v*(1+.9*t))+u]);if(k(L(x.v*(1+1.2*t))+u))E.push([id,'ruxsat tashqarisida qabul',L(x.v*(1+1.2*t))+u])}yoz(i,L(x.v).replace('.',',')+u)}else if('s' in x)yoz(i,x.s[0]);else yoz(i,String(x.c))});b.click();if(!s.classList.contains('done'))E.push([id,'to‘g‘ri yechim qabul qilinmadi',f.textContent.slice(0,120)])}
 const st=Object.entries(localStorage).filter(([k,v])=>/^(m|x|ya):/.test(k)&&/"n":/.test(v)).map(([k,v])=>JSON.parse(v)),n=st.filter(z=>z.n!==2).length;return{N,E,urinish:st.length,boshqaUrinish:n}}"""
s = Sinov('bank', 4)
async def b(s, bet, til):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, f'{bet}?lang={til}', 'window.F8&&document.readyState==="complete"'); pg.X = []; pg.on('pageerror', lambda e: pg.X.append(str(e)[:120])); await pg.wait_for_timeout(500); r = await pg.evaluate(JS); N = r['N']
    s.yoz(f'BANK-{bet[:-5]}-{til}', bet, til, 'Har blokda: bo‘sh, noto‘g‘ri, vergulli va nuqtali to‘g‘ri, ruxsat chegarasi ichi va tashi', 'bo‘sh javob urinish deb sanalmaydi, noto‘g‘ri rad etiladi, to‘g‘ri qabul qilinadi', f"{N['blok']} blok, {N['qism']} javob ({N['sonli']} sonli, {N['tanlov']} tanlov, {N['soz']} so‘z); muammo {len(r['E'])}: {r['E'][:6]}; saqlangan {r['urinish']}, urinish soni 2 emas {r['boshqaUrinish']}; istisno {pg.X[:1]}", not r['E'] and not r['boshqaUrinish'] and not pg.X, rejim='javob bloklari'); await cx.close()
F = sys.argv[1:]  # sahifa nomi qoliplari (ixtiyoriy)
for x in B:
    if F and not any(re.fullmatch(f, x[:-5]) for f in F): continue
    for t in (('uz', 'ru', 'en') if 'js/til/' in open(f'{ILD}/{x}', encoding='utf-8').read() else ('uz',)): s.qosh(b, x, t)
s.yur(); json.dump([x[:-5] for x in B], open(CHIQISH + '/bank-sahifa.json', 'w', encoding='utf-8'))
