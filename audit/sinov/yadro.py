# -*- coding: utf-8 -*-
"""Brauzer sinovlari uchun umumiy yadro: alohida profil, haqiqiy bosish, ovoz signalini o'lchash, natijani yig'ish.
Har natija: id, sahifa, til, hash, rejim, qurilma, rang, qadam, kutilgan, olingan, holat (PASS/FAIL/BLOCKED), dalil."""
import asyncio, contextvars, json, os, sys, time, traceback
from playwright.async_api import async_playwright
ARGS = ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']
from yol import BAZA, ILDIZ, NATIJA
CHIQISH = NATIJA
# Ovozni o'lchash: WebAudio va <audio> chaqiruvlari yozib boriladi, chiqish signali AnalyserNode bilan o'lchanadi
ILGAK = r"""(() => {
  const S = window.__OV = { src: [], el: [], rng: [], syn: [], an: null, cx: null };
  const f0 = window.fetch; window.fetch = function (u, o) { const r = o && o.headers && (o.headers.Range || o.headers.range); if (r) S.rng.push([String(u), r, performance.now()]); return f0.apply(this, arguments); };
  const dec = AudioContext.prototype.decodeAudioData;
  const cn = AudioNode.prototype.connect;
  AudioNode.prototype.connect = function (d) { if (d instanceof AudioDestinationNode && !(this instanceof AnalyserNode)) { if (S.cx !== this.context) { S.cx = this.context; S.an = this.context.createAnalyser(); S.an.fftSize = 2048; } cn.call(this, S.an); } return cn.apply(this, arguments); };
  const st = AudioBufferSourceNode.prototype.start, sp = AudioBufferSourceNode.prototype.stop;
  AudioBufferSourceNode.prototype.start = function (w, off) { const cx = this.context, z = { t0: performance.now(), c0: cx.currentTime, c1: 0, off: off || 0, d: this.buffer.duration, tugadi: 0, uzildi: 0 }; S.src.push(z); this.__z = z; this.addEventListener('ended', () => { z.tugadi = z.tugadi || performance.now(); z.c1 = z.c1 || cx.currentTime; }); return st.apply(this, arguments); };
  AudioBufferSourceNode.prototype.stop = function () { if (this.__z && !this.__z.tugadi) { this.__z.uzildi = performance.now(); this.__z.c1 = this.context.currentTime; } return sp.apply(this, arguments); };
  S.rms = () => { if (!S.an) return 0; const b = new Float32Array(2048); S.an.getFloatTimeDomainData(b); let s = 0; for (const x of b) s += x * x; return Math.sqrt(s / b.length); };
  const pl = HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play = function () { if (!this.__il) { this.__il = 1; const r = { ev: [], a: this }; S.el.push(r); for (const n of ['playing', 'pause', 'ended', 'error', 'seeked']) this.addEventListener(n, () => r.ev.push([n, Math.round(performance.now()), +this.currentTime.toFixed(3), +(this.duration || 0).toFixed(3), this.src.slice(0, 40)])); } return pl.apply(this, arguments); };
  S.xabar = []; new MutationObserver(() => { const e = document.querySelector('.yaf-toast'); if (e && !e.hidden && e.textContent && S.xabar[S.xabar.length - 1] !== e.textContent) S.xabar.push(e.textContent); }).observe(document, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['hidden'] });
  S.faol = () => ({ wa: S.src.filter(z => !z.tugadi && !z.uzildi).length, au: S.el.filter(r => !r.a.paused && !r.a.ended).length });
})()"""
# Qurilma ovozi o'rnini bosuvchi soxta sintez: qaysi til ovozi bilan nima o'qilishi yoziladi
def SINTEZ(tillar): return "(()=>{const V=%s.map(l=>({lang:l,name:'Sinov '+l,localService:true,default:false}));const L=window.__SYN=[];let q=null;const s={getVoices:()=>V,speak(u){L.push({t:u.text,l:u.lang,v:u.voice&&u.voice.lang,r:u.rate,b:performance.now()});q=u;s.speaking=true;u.__x=setTimeout(()=>{s.speaking=false;q=null;u.onend&&u.onend({})},(window.__SYNMS||600)/u.rate)},cancel(){if(q){clearTimeout(q.__x);const u=q;q=null;s.speaking=false;L[L.length-1].uzildi=performance.now();setTimeout(()=>u.onerror&&u.onerror({error:'interrupted'}),0)}},pause(){},resume(){},speaking:false,addEventListener(){},removeEventListener(){}};Object.defineProperty(window,'speechSynthesis',{configurable:true,get:()=>s});window.SpeechSynthesisUtterance=function(t){this.text=t;this.rate=1}})()" % json.dumps(tillar)
JORIY = contextvars.ContextVar('joriy', default=None)  # bir ishning yozuvlari: urinish uzilsa, uning chala yozuvlari hisobotga qo'shilmaydi
class Sinov:
    def __init__(s, nom, ish=8, args=(), chiqish=None):
        s.nom, s.ish, s.args, s.R, s.ishlar, s.sanoq = nom, min(ish, int(os.environ.get('F8_ISH') or ish)), list(args), [], [], 0; s.out = chiqish or os.path.join(CHIQISH, nom + '.json'); os.makedirs(os.path.dirname(s.out), exist_ok=True)
    def yoz(s, id, sahifa, til, qadam, kutilgan, olingan, ok, hash='', rejim='', qurilma='1366×768', rang='light', dalil='', sharh=''):
        h = ok if isinstance(ok, str) else ('PASS' if ok else 'FAIL'); b = JORIY.get(); (s.R if b is None else b).append(dict(id=id, sahifa=sahifa, til=til, hash=hash, rejim=rejim, qurilma=qurilma, rang=rang, qadam=qadam, kutilgan=kutilgan, olingan=str(olingan)[:600], holat=h, dalil=dalil, sharh=sharh)); return h == 'PASS'
    def qosh(s, fn, *a, **k): s.ishlar.append((fn, a, k))
    async def kontekst(s, w=1366, h=768, rang='light', skriptlar=(ILGAK,), **kw):
        s.sanoq += 1; cx = await s.brs[s.sanoq % len(s.brs)].new_context(viewport={'width': w, 'height': h}, service_workers='block', **kw)
        for x in skriptlar: await cx.add_init_script(x)
        if rang != 'light': await cx.add_init_script("try{localStorage.setItem('yaf-theme','%s')}catch(e){}" % rang)
        return cx
    async def sahifa(s, cx, yol, tayyor='document.documentElement.classList.contains("f8-ready")'):
        pg = await cx.new_page(); pg.set_default_timeout(12000); pg.xato = []; pg.on('pageerror', lambda e: pg.xato.append(str(e)[:200])); pg.on('console', lambda m: pg.xato.append(m.text[:200]) if m.type == 'error' else None)
        await pg.goto(BAZA + yol, wait_until='load', timeout=45000); await pg.wait_for_function(tayyor, timeout=25000); await pg.evaluate('F8I.ready'); return pg
    async def _yur(s):
        t0 = time.time()
        async with async_playwright() as p:
            s.brs = [await p.chromium.launch(channel='chromium', headless=True, args=ARGS + s.args) for _ in range(2 if s.ish > 4 else 1)]
            q = asyncio.Queue(); [q.put_nowait(x) for x in s.ishlar]
            async def w():
                while not q.empty():
                    fn, a, k = q.get_nowait()
                    for urin in (1, 2):
                        buf = []; JORIY.set(buf); xato = None
                        try: await fn(s, *a, **k)
                        except Exception as e: xato = (' / '.join(f'{f.name}:{f.lineno}' for f in traceback.extract_tb(e.__traceback__) if 'sinov' in f.filename) + ' ' + str(e))[:420]
                        if xato is None or urin == 2:
                            if urin == 2:
                                for r in buf: r['sharh'] = (r['sharh'] + ' 2-urinish (birinchisi uzilgan: ' + uzilgan[:160] + ')').strip()
                            s.R.extend(buf); JORIY.set(None)
                            if xato: s.yoz(f'{fn.__name__}:{a}', str(a[0]) if a else '', str(a[1]) if len(a) > 1 else '', fn.__name__, 'sinov oxirigacha bajariladi', xato, 'FAIL', sharh='harness')
                            break
                        uzilgan = xato
            await asyncio.gather(*[w() for _ in range(s.ish)])
            for b in s.brs: await b.close()
        json.dump(s.R, open(s.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        n = {h: sum(r['holat'] == h for r in s.R) for h in ('PASS', 'FAIL', 'BLOCKED')}; print(s.nom, n, 'jami', len(s.R), 'vaqt', round(time.time() - t0, 1), 's')
        for r in s.R:
            if r['holat'] != 'PASS': print('  ', r['holat'], r['id'], r['sahifa'], r['til'], '|', r['qadam'][:90], '| kutilgan:', r['kutilgan'][:120], '| olingan:', r['olingan'][:420])
        return s.R
    def yur(s): return asyncio.run(s._yur())
