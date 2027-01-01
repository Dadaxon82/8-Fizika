# -*- coding: utf-8 -*-
"""Chizma ichidagi yozuvlar joyi uch tilda: Canvas (interaktiv rasm, grafik, 3D asbob yozuvi) va SVG (laboratoriyaning 2D ko'rinishi, sahifadagi sxemalar).
Yozuv chizma chetidan kesilmaydi, boshqa yozuv ustiga tushmaydi, sekundomer yoki keyin chizilgan quti ostida qolmaydi. Interaktiv rasm surgichlari eng kichik va eng katta qiymatda,
laboratoriya namoyishining har qadamida va har variantning eng kichik va eng katta qiymatida (boshi, o'rtasi, oxiri) o'lchanadi.
Ishlatish: python chizma_joy.py [ish] [tillar: uz,ru,en] [sahifa regex] [2d|3d]   (2d: WebGL o'chirilgan brauzer, 3d: asbob yozuvlari)"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
ILGAK2 = r"""(()=>{const P=CanvasRenderingContext2D.prototype,M=window.__CH=new Map();
const yangi=c=>{const z={T:[],w:c.width,h:c.height};M.set(c,z);return z};
const katta=(x,a)=>{const t=x.getTransform(),w=Math.abs(a[2]*t.a)+Math.abs(a[3]*t.c),h=Math.abs(a[2]*t.b)+Math.abs(a[3]*t.d);return w*h>=.85*x.canvas.width*x.canvas.height};
for(const f of ['clearRect','fillRect']){const o=P[f];P[f]=function(...a){if(katta(this,a))yangi(this.canvas);return o.apply(this,a)}}
for(const p of ['width','height']){const d=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,p);Object.defineProperty(HTMLCanvasElement.prototype,p,{...d,set(v){M.delete(this);d.set.call(this,v)}})}
for(const f of ['fillText','strokeText']){const o=P[f];P[f]=function(s,x,y,mw){const z=M.get(this.canvas)||yangi(this.canvas),m=this.measureText(s);let l=-m.actualBoundingBoxLeft,r=m.actualBoundingBoxRight;if(mw&&m.width>mw){const k=mw/m.width;l*=k;r*=k}
 const t=this.getTransform(),B=[[x+l,y-m.actualBoundingBoxAscent],[x+r,y-m.actualBoundingBoxAscent],[x+l,y+m.actualBoundingBoxDescent],[x+r,y+m.actualBoundingBoxDescent]].map(([u,v])=>[t.a*u+t.c*v+t.e,t.b*u+t.d*v+t.f]),X=B.map(q=>q[0]),Y=B.map(q=>q[1]);z.w=this.canvas.width;z.h=this.canvas.height;
 if(String(s).trim()&&this.globalAlpha>.05)z.T.push([String(s),Math.min(...X),Math.min(...Y),Math.max(...X),Math.max(...Y)]);return o.apply(this,arguments)}}})()"""
OLCH = r"""()=>{const X=[];const ust=(T,nom,k)=>{T=T.filter(t=>!/^[+−-]$/.test(t[0]));for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],b=T[j],w=Math.min(a[3],b[3])-Math.max(a[1],b[1]),h=Math.min(a[4],b[4])-Math.max(a[2],b[2]),m=Math.min(a[4]-a[2],b[4]-b[2]);if(a[0]===b[0]&&Math.abs(a[1]-b[1])<3*k&&Math.abs(a[2]-b[2])<3*k)continue;if(w>2*k&&h>m*.3)X.push(['ustma-ust',nom,a[0],b[0]])}};
for(const [c,z] of window.__CH){if(!z.T.length||z.w<8)continue;const uy=c.isConnected&&c.checkVisibility(),nom=uy?'canvas '+(c.closest('[data-vizual]')?.dataset.vizual||c.className||c.closest('[class]')?.className||''):'3D yozuv',k=Math.max(1,z.w/640);
 if(c.isConnected&&!uy)continue;window.__CHN=(window.__CHN||0)+z.T.length;for(const t of z.T){if(/^[+−-]$/.test(t[0]))continue;const d=Math.max(-t[1],t[3]-z.w,-t[2],t[4]-z.h);if(d>1.5*k)X.push(['kesilgan',nom,t[0],Math.round(d)+'/'+z.w])}ust(z.T,nom,k)}
const Y=document.createElement('style');Y.textContent='.nl-stage *,main svg *{pointer-events:auto!important}';document.head.append(Y);
for(const s of document.querySelectorAll('main svg')){if(!s.checkVisibility({visibilityProperty:true})||s.closest('button,.ikon'))continue;const S=s.getBoundingClientRect();if(S.width<60)continue;const nom='svg '+(s.closest('.nl-2d')?'2D ko‘rinish':s.closest('[id]')?.id||'');
 const T=[...s.querySelectorAll('text')].filter(e=>e.textContent.trim()&&getComputedStyle(e).opacity>.05&&e.checkVisibility()).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.trim(),r.left,r.top+r.height*.14,r.right,r.bottom-r.height*.14,e]}).filter(t=>t[3]-t[1]>1);
 const O=s.closest('.nl-stage')?.getBoundingClientRect()||S;for(const t of T){const d=Math.max(O.left-t[1],t[3]-O.right,O.top-t[2],t[4]-O.bottom);if(d>1.5)X.push(['kesilgan',nom,t[0],Math.round(d)+' px']);
  const y=(t[2]+t[4])/2;if(y>0&&y<innerHeight)for(const f of [.04,.2,.5,.8,.96]){const e=document.elementFromPoint(t[1]+(t[3]-t[1])*f,y);if(!e||e===t[5]||t[5].contains(e)||e.contains(t[5])||e.closest('[data-n="str"]'))continue;const keyin=t[5].compareDocumentPosition(e)&4,z=getComputedStyle(e),q=e.closest('svg')?z.fill!=='none'&&+z.opacity*+z.fillOpacity>.5&&!/^(text|tspan)$/.test(e.tagName)&&!/rgba\(.*, 0?\.?[0-4]?\d?\)$/.test(z.fill):!!e.closest('.nl-stage');if(keyin&&q){X.push(['ostida',nom,t[0],e.tagName+'.'+(e.getAttribute('class')||e.closest('[class]')?.getAttribute('class')||'')]);break}}}
 window.__CHN=(window.__CHN||0)+T.length;for(const t of T){if(t[5].matches('.n2-ekr'))continue;for(const q of s.querySelectorAll('rect.n2-qora')){const r=q.getBoundingClientRect(),w=Math.min(r.right,t[3])-Math.max(r.left,t[1]),h=Math.min(r.bottom,t[4])-Math.max(r.top,t[2]);if(w>1.5&&h>1.5&&!(t[1]>=r.left-1&&t[3]<=r.right+1&&t[2]>=r.top-1&&t[4]<=r.bottom+1)){X.push(['ostida',nom,t[0],'ekran chetida']);break}}}
 ust(T.filter(t=>{const m=t[5].getScreenCTM();return !m||Math.abs(m.b)<.01||Math.abs(m.a)<.01}),nom,1)}
Y.remove();return X}"""
VIZ = r"""async o=>{const f=eval(o),R=new Map(),tk=t=>new Promise(r=>setTimeout(r,t)),y=h=>f().forEach(x=>{const k=JSON.stringify(x.slice(0,4));if(!R.has(k))R.set(k,[...x,h])});let n=1;y('boshi');
for(const v of document.querySelectorAll('[data-vizual],.v3')){const S=[...v.querySelectorAll('input[type=range]')],q=S.map(s=>s.value),qo=(s,x)=>{s.value=x;s.dispatchEvent(new Event('input',{bubbles:true}));s.dispatchEvent(new Event('change',{bubbles:true}))};
 for(const b of ['min','max']){S.forEach(s=>qo(s,s[b]));await tk(60);y('hammasi '+b);n++;S.forEach((s,i)=>qo(s,q[i]))}
 if(S.length>1)for(const s of S){const i=S.indexOf(s);for(const b of ['min','max']){qo(s,s[b]);await tk(45);y((s.getAttribute('aria-label')||s.name||i)+' '+b);n++}qo(s,q[i])}
 for(const s of v.querySelectorAll('select')){const e=s.value;for(const op of s.options){qo(s,op.value);await tk(45);y('tanlov '+op.text);n++}qo(s,e)}}
return [n,[...R.values()]]}"""
LAB = r"""async o=>{const f=eval(o),R=new Map(),tk=t=>new Promise(r=>setTimeout(r,t)),W=window.__lab||window.__namuna;if(!W||!document.querySelector('.nl'))return [0,[]];const n=x=>document.querySelector('.nl '+x);let c=0;
const y=h=>{c++;f().forEach(x=>{const k=JSON.stringify([x[0],x[1],String(x[2]).replace(/\d/g,'#'),String(x[3]).replace(/\d/g,'#')]);if(!R.has(k))R.set(k,[...x,h])})};
n('.nl-stage')?.scrollIntoView({block:'center',behavior:'instant'});await tk(150);const Q=W.Q||8;for(let i=0;i<Q;i++){y('namoyish '+(i+1));if(i<Q-1){n('[data-a=keyin]').click();await tk(70)}}
const b=n('[data-b="1"]');if(b&&!b.disabled){b.click();await tk(400);n('.nl-stage')?.scrollIntoView({block:'center',behavior:'instant'});y('mustaqil');const L=window.__lab&&__lab.L,oz=window.__lab&&__lab.oz;
 if(L)for(const v of L.variant)for(const q of ['min','max']){n('[data-a=qayta]').click();oz.ornat({v:v.id});await tk(20);for(const s of L.son){const e=n(`[data-s="${s.k}"]`);e.value=s[q];e.dispatchEvent(new Event('input',{bubbles:true}))}await tk(40);y(`${v.id} ${q} boshi`);n('[data-a=bosh]').click();await tk(20);for(const u of [.5,1.05]){oz.qadam(Math.max(0,L.tmax*u-oz.vaqt));await tk(50);y(`${v.id} ${q} ${u}`)}const Z=oz.oqilar();document.querySelectorAll('.nl [data-q]').forEach(e=>{if(e.dataset.q in Z)e.value=Z[e.dataset.q]});n('.nl-qayd button')?.click();await tk(20);if(oz.holat==='ishlayapti')n('[data-a=bosh]').click()}
 if(L){const g=n('.nl-graf');if(g&&g.querySelector('svg')){g.scrollIntoView({block:'center',behavior:'instant'});await tk(60);y('natija grafigi, '+oz.qaydlar.length+' qayd')}}
 else for(const t of ['al','cu','br','qx'])for(const h of [20,80]){const qb=n('[data-a=qayta]');if(qb&&!qb.disabled)qb.click();n(`[data-tr=${t}]`)?.click();await tk(30);const z=n('[data-a=nol]');if(z&&!z.disabled)z.click();const e=n('[data-a=t]');if(e){e.value=h;e.dispatchEvent(new Event('input',{bubbles:true}))}await tk(40);y(`${t} ${h}`);__namuna.oz.qadam&&__namuna.oz.qadam(600);await tk(40);y(`${t} ${h} oxiri`)}}
return [c,[...R.values()]]}"""
async def bet(s, b, til, eni, rj):
    cx = await s.kontekst(eni, 844 if eni < 500 else 768, skriptlar=(ILGAK2,), reduced_motion='reduce'); await cx.route(re.compile(r'\.(mp3|webp|jpg|png)'), lambda r: r.abort()); pg = await s.sahifa(cx, f'{b}?lang={til}'); await pg.wait_for_timeout(500)
    await pg.evaluate("async()=>{document.querySelectorAll('details').forEach(d=>d.open=true);const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)}"); await pg.wait_for_timeout(200)
    n1, X = await pg.evaluate(VIZ, OLCH); n2, Y = await pg.evaluate(LAB, OLCH); X += Y; soni = await pg.evaluate('window.__CHN||0'); S = {t: sum(x[0] == t for x in X) for t in ('kesilgan', 'ustma-ust', 'ostida')}
    s.yoz(f'CHJ-{b[:-5]}-{til}-{eni}-{rj}', b, til, f'Chizmalardagi yozuvlar joyi {n1 + n2} holatda o‘lchanadi (jami {soni} yozuv)', 'kesilgan, ustma-ust tushgan va yopilib qolgan yozuv 0', '; '.join(f'{k} {v}' for k, v in S.items()) + (f'; misol: {X[:5]}' if X else ''), 'FAIL' if X else 'PASS' if soni else 'N/A', rejim='2D' if rj == '2d' else '3D', qurilma=f'{eni}×{844 if eni < 500 else 768}', sharh=json.dumps(X, ensure_ascii=False) if os.environ.get('F8_TOLA') else ''); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; rj = A[3] if len(A) > 3 else '2d'; s = Sinov('chizma-joy-' + rj, int(A[0]) if A else 3, ['--disable-3d-apis'] if rj == '2d' else [])
    for f in sorted(glob.glob(ILD + '/*.html')):
        b = os.path.basename(f); h = open(f, encoding='utf-8').read()
        if b.startswith('namuna-') or (RX and not re.search(RX, b)) or (rj == '3d' and not re.match(r'mavzu-\d+-\d+\.html', b)) or not (re.search(r'<svg(?:(?!</svg>).)*<text', h, re.S) or 'data-vizual' in h or 'class="v3' in h): continue
        [s.qosh(bet, b, t, e, rj) for t in T for e in ((1366, 390) if rj == '2d' else (1366,))]
    s.yur()
