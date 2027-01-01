# -*- coding: utf-8 -*-
"""Ko'zga ko'rinadigan joylashuv xatolari, hamma sahifa uch tilda, 1366, 683 (200 % kattalashtirish) va 390 px: sochilgan quti (qatorga joylashgan quti ichida bloklar), yozuv ustiga tushgan yozuv, kesilgan yozuv,
so‘z o‘rtasidan bo‘lingan so‘z va sig‘magan tanlov yozuvi, maydon ichidagi sig‘magan namuna (laboratoriyaning mustaqil rejimidagi taxmin maydonlari ham), sahifaning yon tomonga siljishi. O‘zbekchada brauzer bo‘g‘inga bo‘lmaydi, shuning uchun har bo‘linish xato; rus va ingliz tilida bo‘g‘in chizig‘i bilan ko‘chirish to‘g‘ri, xato faqat «istalgan joydan bo‘lish» qoidasi.
Ishlatish: python joylashuv.py [ish] [tillar: uz,ru,en] [sahifa regex]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
JS = r"""()=>{
const X=[],kor=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>1&&r.height>1&&s.visibility!=='hidden'&&s.opacity!=='0'&&e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true,contentVisibilityAuto:true})},nom=e=>e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')+(e.id?'#'+e.id:''),qt=e=>(e.textContent||'').replace(/\s+/g,' ').trim().slice(0,60);
for(const e of document.querySelectorAll('main *, header *, footer *, body > * *')){
  if(e.closest('svg,canvas,.katex,script,style,noscript,iframe'))continue; const s=getComputedStyle(e);
  if(s.display==='inline'&&kor(e)&&e.children.length){const q=parseFloat(s.borderTopWidth)>0&&s.borderTopStyle!=='none'||s.backgroundColor!=='rgba(0, 0, 0, 0)'||s.backgroundImage!=='none'||s.boxShadow!=='none';
    if(q&&[...e.children].some(c=>/^(block|flex|grid|table|list-item)$/.test(getComputedStyle(c).display)&&kor(c)))X.push(['R1',nom(e.parentElement)+'>'+nom(e),qt(e)])}
  if(kor(e)&&e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())){
    if(/hidden|clip/.test(s.overflowX)&&e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)X.push(['R3x',nom(e),qt(e)]);
    if(/hidden|clip/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+3&&e.clientHeight>0)X.push(['R3y',nom(e),qt(e)]);
  }}
/* R4: so'z o'rtasidan bo'linish; R5: yopiq tanlovda variant yozuvi sig'maydi */
const uz=document.documentElement.lang.startsWith('uz'),c2=document.createElement('canvas').getContext('2d');
for(const e of document.querySelectorAll('main th,main td,main h1,main h2,main h3,main h4,main button,main label,main a.btn')){if(!kor(e)||e.closest('.katex,.n-fk,[translate=no]'))continue;
  if(!uz){if(getComputedStyle(e).overflowWrap==='anywhere')X.push(['R4',nom(e),qt(e)]);continue}
  const W=document.createTreeWalker(e,4);let n;while(n=W.nextNode()){if(n.parentElement.closest('.katex,svg,select,[translate=no]'))continue;const re=/[\p{L}’‘ʻ]{3,}/gu;let m;while(m=re.exec(n.textContent)){const R=document.createRange();R.setStart(n,m.index);R.setEnd(n,m.index+m[0].length);if(new Set([...R.getClientRects()].filter(r=>r.width>1).map(r=>Math.round(r.top))).size>1)X.push(['R4',nom(e),m[0]+' | '+qt(e)])}}}
for(const e of document.querySelectorAll('main td select,main th select')){if(!kor(e))continue;const z=getComputedStyle(e);c2.font=`${z.fontWeight} ${z.fontSize} ${z.fontFamily}`;const ich=e.clientWidth-parseFloat(z.paddingLeft)-parseFloat(z.paddingRight)-20,u=Math.max(...[...e.options].map(o=>c2.measureText(o.text).width));if(u>ich+1)X.push(['R5',nom(e.closest('td,th'))+'>select',`${Math.round(u)} px yozuv, ${Math.round(ich)} px joy`])}
for(const e of document.querySelectorAll('main input[placeholder]')){if(!kor(e)||!e.placeholder)continue;const z=getComputedStyle(e),pz=getComputedStyle(e,'::placeholder');c2.font=`${pz.fontWeight} ${pz.fontSize} ${pz.fontFamily}`;const ich=e.clientWidth-parseFloat(z.paddingLeft)-parseFloat(z.paddingRight),u=c2.measureText(e.placeholder).width;if(u>ich+1)X.push(['R6',nom(e.parentElement)+'>input',e.placeholder+` (${Math.round(u)} px yozuv, ${Math.round(ich)} px joy)`])}
/* R2: yozuvli bargning markazida begona yozuv */
const B=[...document.querySelectorAll('main p,main h1,main h2,main h3,main h4,main li,main td,main th,main button,main a,main label,main span')].filter(e=>!e.closest('svg,canvas,.katex,iframe,[aria-hidden=true]')&&kor(e)&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>2));
const Q=B.map(e=>{const R=document.createRange();const n=[...e.childNodes].find(n=>n.nodeType===3&&n.textContent.trim().length>2);R.selectNodeContents(n);return [e,[...R.getClientRects()].filter(r=>r.width>3&&r.height>3)]});
const yac=new Map();for(const [e,rs] of Q)for(const r of rs){const k0=Math.floor((r.top+scrollY)/60),k1=Math.floor((r.bottom+scrollY)/60);for(let k=k0;k<=k1;k++){if(!yac.has(k))yac.set(k,[]);yac.get(k).push([e,r])}}
const kv=new Set();for(const L of yac.values())for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const [a,r]=L[i],[b,q]=L[j];if(a===b||a.contains(b)||b.contains(a))continue;const w=Math.min(r.right,q.right)-Math.max(r.left,q.left),h=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(w>4&&h>Math.min(r.height,q.height)*.45){const f=e=>{for(let x=e;x;x=x.parentElement)if(getComputedStyle(x).position==='fixed'||getComputedStyle(x).position==='sticky')return 1;return 0};if(f(a)!==f(b))continue;const k=nom(a)+qt(a)+nom(b)+qt(b);if(!kv.has(k)){kv.add(k);X.push(['R2',nom(a)+' × '+nom(b),qt(a).slice(0,40)+' × '+qt(b).slice(0,40)])}}}
if(document.documentElement.scrollWidth>innerWidth)X.push(['R7','html',`${document.documentElement.scrollWidth-innerWidth} px`]);return X}"""
NOM = {'R1': 'sochilgan quti', 'R2': 'ustma-ust yozuv', 'R3x': 'eni kesilgan yozuv', 'R3y': 'bo‘yi kesilgan yozuv', 'R4': 'o‘rtasidan bo‘lingan so‘z', 'R5': 'sig‘magan tanlov yozuvi', 'R6': 'sig‘magan maydon namunasi', 'R7': 'sahifa siljishi'}
MUST = r"""async()=>{const n=x=>document.querySelector('.nl '+x),tk=t=>new Promise(r=>setTimeout(r,t)),X=[];if(!n('.nl-stage'))return X;for(let i=0;i<14&&n('[data-b="1"]')?.disabled;i++){n('[data-a=keyin]')?.click();await tk(20)}
const B=n('[data-b="1"]');if(!B||B.disabled)return [['R6','.nl','mustaqil rejim ochilmadi']];B.click();await tk(250);
for(const e of document.querySelectorAll('.nl-faraz input')){const z=getComputedStyle(e),p=getComputedStyle(e,'::placeholder'),d=document.createElement('div');d.style.cssText=`position:absolute;visibility:hidden;width:${e.clientWidth-parseFloat(z.paddingLeft)-parseFloat(z.paddingRight)}px;font:${p.fontWeight} ${p.fontSize}/${p.lineHeight} ${p.fontFamily};white-space:${p.whiteSpace}`;
d.textContent='A';document.body.append(d);const q=d.offsetHeight;d.textContent=e.placeholder;if(d.scrollWidth>d.clientWidth+1||d.offsetHeight>(e.clientHeight+q)/2+1)X.push(['R6','.nl-faraz>input',e.placeholder]);d.remove()}if(document.documentElement.scrollWidth>innerWidth)X.push(['R7','mustaqil rejim',`${document.documentElement.scrollWidth-innerWidth} px`]);return X}"""
async def bet(s, b, til, eni):
    cx = await s.kontekst(eni, 844 if eni < 500 else 768, skriptlar=()); pg = await cx.new_page()
    await pg.goto(BAZA + f'{b}?lang={til}', wait_until='load', timeout=60000); await pg.wait_for_timeout(700); await pg.evaluate("()=>document.querySelectorAll('details').forEach(d=>d.open=true)"); await pg.wait_for_timeout(300)
    l = await pg.evaluate('document.documentElement.lang'); X = await pg.evaluate(JS) + (await pg.evaluate(MUST) if re.match(r'mavzu-\d+-\d+\.html', b) else []); S = {k: sum(x[0] == k for x in X) for k in NOM}; n = await pg.evaluate("document.querySelectorAll('.cards .card,.n-kart .card,.bobgrid .card').length")
    s.yoz(f'JOY-{b[:-5]}-{til}-{eni}', b, til, 'Hamma yig‘ma bo‘lim ochiladi, qutilar va yozuvlarning joyi o‘lchanadi', 'sochilgan quti, ustma-ust, kesilgan, o‘rtasidan bo‘lingan va sig‘magan yozuv 0, sahifa siljimaydi', '; '.join(f'{NOM[k]} {v}' for k, v in S.items()) + f'; kartochka {n}' + (f'; misol: {[x[1:] for x in X][:3]}' if X else ''), not X and l[:2] == til, qurilma=f'{eni}×{844 if eni < 500 else 768}'); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; s = Sinov('joylashuv', int(A[0]) if A else 3, ['--disable-3d-apis'])
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f)
        if b.startswith('namuna-') or (RX and not re.search(RX, b)): continue
        [s.qosh(bet, b, t, e) for t in T for e in (1366, 683, 390)]
    s.yur()
