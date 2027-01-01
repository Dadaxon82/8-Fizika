# -*- coding: utf-8 -*-
"""51 ichki laboratoriya: ta'rifdagi (matnlar, shartli xabarlar, funksiyalar ichidagi satrlar) va umumiy koddagi hamma yozuv RU/EN lug'atida bormi. Ekranga faqat ma'lum shartda chiqadigan xabarlar ham ko'rinadi.
Bu yordamchi ro'yxat, o'tdi/yiqildi sinovi emas: kod bo'laklari, CSS tanlagichlari va to'liq jumla ichida tarjima qilinadigan bo'laklar ham chiqadi, shuning uchun holati N/A.
Ekrandagi tarjimani lab_xabar.py, lab_birlik.py, kanvas_matn.py va lab_ichki.py tekshiradi."""
import sys, re, glob
from yadro import *
YIG = r"""(umumiy)=>{
  const out=new Map(),A=F8I.t,L=__lab.L;const qosh=(t,q)=>{t=String(t).trim();if(t.length>1)out.has(t)||out.set(t,q)};
  // funksiya matnidagi satrlar: "…", '…', `…${}…`
  const satr=f=>{const s=String(f),r=[];let i=0;while(i<s.length){const c=s[i];if(c==='"'||c==="'"){let j=i+1,b='';while(j<s.length&&s[j]!==c){if(s[j]==='\\'){b+=s[j+1]==='n'?'\n':s[j+1];j+=2}else b+=s[j++]}r.push(b);i=j+1}else if(c==='`'){let j=i+1,b='';while(j<s.length&&s[j]!=='`'){if(s[j]==='\\'){b+=s[j+1];j+=2}else if(s[j]==='$'&&s[j+1]==='{'){let d=1,k=j+2;while(k<s.length&&d){if(s[k]==='{')d++;else if(s[k]==='}')d--;k++}r.push(...satr(s.slice(j+2,k-1)));b+='7';j=k}else b+=s[j++]}r.push(b);i=j+1}else i++}return r};
  const yur=(o,q,d)=>{if(d>7||o==null)return;if(typeof o==='string')qosh(o,q);else if(typeof o==='function')satr(o).forEach(t=>qosh(t,q+'()'));else if(Array.isArray(o))o.forEach((x,i)=>yur(x,q+'['+i+']',d+1));else if(typeof o==='object')for(const k in o){if(['bos','joy','kam'].includes(k)&&k!=='kam')continue;yur(o[k],q+'.'+k,d+1)}};yur(L,'L',0);
  (umumiy||[]).forEach(t=>qosh(t,'umumiy'));
  const uz=t=>/[a-z]{3,}/i.test(t.replace(/<[^>]+>/g,' '))&&!/^[#.\[\w-]*$/.test(t)&&!/[{}]|=>|stroke|fill=|^\w+:\w|px|rgb|^[a-z]+(\s[a-z-]+=)/.test(t);
  const me=t=>t.replace(/([OoGg])'/g,'$1‘').replace(/'/g,'’'),qol=t=>{const v=me(t.trim());if(!uz(v))return false;F8I.missing.delete(v);A(v);return F8I.missing.has(v)};
  const tug=h=>{const e=document.createElement('template');e.innerHTML=h;const w=document.createTreeWalker(e.content,4),r=[];while(w.nextNode())r.push(w.currentNode.nodeValue);return r};
  const res=[];for(const[t,q]of out){if(!qol(t))continue;const b=/<\w/.test(t)?tug(t).filter(qol):[t];b.forEach(x=>res.push([q,me(x.trim())]))}
  return res}"""
def satrlar(k):
    """JS matnidan satr literallarini ajratadi (shablon ichidagi ${…} o'rniga 7)."""
    r, i, n = [], 0, len(k)
    while i < n:
        c = k[i]
        if c in '"\'':
            j = i + 1; b = ''
            while j < n and k[j] != c:
                if k[j] == '\\': b += k[j + 1]; j += 2
                else: b += k[j]; j += 1
            r.append(b); i = j + 1
        elif c == '`':
            j = i + 1; b = ''
            while j < n and k[j] != '`':
                if k[j] == '\\': b += k[j + 1]; j += 2
                elif k[j:j + 2] == '${':
                    d, e = 1, j + 2
                    while e < n and d: d += (k[e] == '{') - (k[e] == '}'); e += 1
                    r += satrlar(k[j + 2:e - 1]); b += '7'; j = e
                else: b += k[j]; j += 1
            r.append(b); i = j + 1
        elif c == '/' and i and k[i - 1] in '(,=:[!&|?{};' and k[i + 1] not in '/*':  # regex literal
            j = i + 1; q = False
            while j < n and (k[j] != '/' or q):
                if k[j] == '\\': j += 1
                elif k[j] == '[': q = True
                elif k[j] == ']': q = False
                j += 1
            i = j + 1
        else: i += 1
    return r
async def lab(s, m, til):
    cx = await s.kontekst(skriptlar=()); pg = await cx.new_page(); await pg.goto(BAZA + f'mavzu-{m}.html?lang={til}', wait_until='domcontentloaded', timeout=45000); await pg.wait_for_function('!!window.__lab&&!!window.F8I&&F8I.lang', timeout=40000); await pg.evaluate('F8I.ready')
    x = await pg.evaluate(YIG, s.U); s.T.append((m, til, x)); s.yoz(f'LAB-MATN-{m}-{til}', f'mavzu-{m}.html', til, 'Laboratoriya kodidagi satrlardan lug‘atda alohida kalit sifatida yo‘qlari yig‘iladi', 'ro‘yxat o‘qib chiqiladi', f'{len(x)} ta: ' + ' | '.join(t for q, t in x)[:500], 'N/A', rejim='ichki laboratoriya matnlari'); await cx.close()
F = sys.argv[1:]; s = Sinov('lab-matn' + ('-' + F[0] if F else ''), 8); s.T = []
from collections import Counter
C = Counter(); [C.update(set(satrlar(open(ILDIZ + f'/js/lab/bob{b}.js', encoding='utf-8').read()))) for b in range(1, 7)]; s.U = [t for t, n in C.items() if n >= 4 and re.search(r'[a-z]{3,}', t) and ('<' in t or re.search(r"[ '‘’.?]", t) or t[:1].isupper()) and len(t) < 400]; print('umumiy satr', len(s.U))
P = sorted((x.group(1) for f in glob.glob(ILDIZ + '/mavzu-*-*.html') if (x := re.search(r'mavzu-(\d+-\d+)\.html$', f))), key=lambda x: tuple(map(int, x.split('-'))))
for m in P:
    if F and m not in F: continue
    for t in ('ru', 'en'): s.qosh(lab, m, t)
s.yur(); json.dump(s.T, open(NATIJA + '/lab-matn-royxat.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(sum(len(x) for *_, x in s.T), 'satr', len(s.T), 'sahifa')
