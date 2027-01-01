# -*- coding: utf-8 -*-
"""Mashq va masalalardagi 1122 topshiriqning 3D sahnasi: suratdagi yozuvlar (Canvas yorliqlari) har qadamda sahna chetidan kesilmaydi va bir-birini yopmaydi. Uch tilda, 1366 va 390 px.
Har topshiriqning kamerasi bor hamma qadami o'lchanadi (boshlanish va har qadamning oxiri).
Ishlatish: python sahna_yorliq.py [ish] [tillar: uz,ru,en] [sahifa regex]"""
import glob, re, sys
from yadro import *
ILD = ILDIZ
KUZAT = "(()=>{const P=CanvasRenderingContext2D.prototype,f=P.fillText;P.fillText=function(t,...a){const c=this.canvas;if(c.height===88)c.__t=String(t);return f.call(this,t,...a)}})()"
OCH = """async id=>{const M=window.__ms;if(!(M.ochiq&&M.ochiq.id===id))document.querySelector(`[data-och="${id}"]`).click();for(let i=0;i<100&&!(M.K&&M.K.s&&M.K.host&&M.K.host.isConnected);i++)await new Promise(r=>setTimeout(r,40));
 const K=M.K;if(!K||!K.s)return null;K.toxta();const W=K.host.clientWidth,H=K.host.clientHeight,X=[];let n=0,hol=0;const V=new THREE.Vector3();
 const kes=(a,b)=>Math.min(a[3],b[3])-Math.max(a[1],b[1])>3&&Math.min(a[4],b[4])-Math.max(a[2],b[2])>3,N=Math.max(K.s.kam.length,(M.ochiq.gap||[]).length+1);
 for(let q=-1;q<N;q++){K.h.q=q;K.h.a=q<0?0:1;K.rakurs(Math.max(0,q),true);K.chiz(0);hol++;const L=[],f=H/2/Math.tan(K.cam.fov*Math.PI/360);K.cam.updateMatrixWorld();
  K.s.g.traverse(o=>{if(!o.isSprite||!o.material.map)return;for(let p=o;p;p=p.parent)if(!p.visible)return;const t=(o.material.map.image||{}).__t;if(!t||o.material.opacity<.05)return;o.updateWorldMatrix(true,false);V.setFromMatrixPosition(o.matrixWorld);const z=-V.clone().applyMatrix4(K.cam.matrixWorldInverse).z;if(z<=0)return;V.project(K.cam);
   const e=o.matrixWorld.elements,sx=Math.hypot(e[0],e[1],e[2])*f/z,sy=Math.hypot(e[4],e[5],e[6])*f/z,x=(V.x+1)/2*W,y=(1-V.y)/2*H;L.push([t,x-sx*o.center.x,y-sy*(1-o.center.y),x+sx*(1-o.center.x),y+sy*o.center.y])});
  const Q=L.filter(r=>r[3]>2&&r[1]<W-2&&r[4]>2&&r[2]<H-2);n+=Q.length;
  Q.forEach((r,i)=>{const d=Math.max(-r[1],r[3]-W,-r[2],r[4]-H);if(d>1.5)X.push(['kesilgan',q,r[0],Math.round(d)+' px']);Q.forEach((u,j)=>{if(j>i&&kes(r,u))X.push(['ustma-ust',q,r[0],u[0]])})})}
 K.yurit();return[n,hol,X,W,H]}"""
async def bet(s, b, til, eni):
    cx = await s.kontekst(eni, 844 if eni < 500 else 768, skriptlar=(KUZAT,), reduced_motion='reduce'); pg = await s.sahifa(cx, f'{b}?lang={til}', '!!window.__ms'); ids = await pg.evaluate('__ms.tp.M.map(q=>q.id)'); n = hol = 0; X = []; yoq = []
    for id in ids:
        o = await pg.evaluate(OCH, id)
        if not o: yoq.append(id); continue
        n += o[0]; hol += o[1]; X += [(id, *x) for x in o[2]]
    S = {t: sum(x[1] == t for x in X) for t in ('kesilgan', 'ustma-ust')}
    s.yoz(f'SYOR-{b[:-5]}-{til}-{eni}', b, til, f'{len(ids)} topshiriq sahnasi, {hol} holat: har yozuvning joyi o‘lchanadi', 'kesilgan va ustma-ust tushgan yozuv 0', f'{n} yozuv; ' + '; '.join(f'{k} {v}' for k, v in S.items()) + (f'; misol: {X[:4]}' if X else '') + (f'; ochilmagan {yoq}' if yoq else ''), not X and not yoq and n > 0, qurilma=f'{eni}×{844 if eni < 500 else 768}', **({'sharh': json.dumps(X, ensure_ascii=False)} if os.environ.get('F8_TOLA') else {})); await cx.close()
if __name__ == '__main__':
    A = sys.argv[1:]; T = A[1].split(',') if len(A) > 1 else ['uz', 'ru', 'en']; RX = A[2] if len(A) > 2 else ''; s = Sinov('sahna-yorliq', int(A[0]) if A else 3)
    for b in sorted(os.path.basename(f) for f in glob.glob(ILD + '/ma*-*-*.html') if re.match(r'(mashq|masala)-\d+-\d+\.html$', os.path.basename(f))):
        if not RX or re.search(RX, b): [s.qosh(bet, b, t, e) for t in T for e in (1366, 390)]
    s.yur()
