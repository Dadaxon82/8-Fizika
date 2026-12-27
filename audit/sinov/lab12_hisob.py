# -*- coding: utf-8 -*-
"""1.2 laboratoriyasi: 4 truba × 3 harorat (40, 60, 80 °C). Asbob ko'rsatishi mustaqil hisob ΔL = α·L₀·Δt va o'qituvchi sahifasidagi kalit bilan solishtiriladi; nolga keltirilmagan indikator ham tekshiriladi."""
from yadro import *
ALFA = {'al': 24e-6, 'cu': 17e-6, 'br': 19e-6, 'qx': -30e-6}; KALIT = {'al': (.29, .58, .86), 'cu': (.20, .41, .61), 'br': (.23, .46, .68), 'qx': (-.36, -.72, -1.08)}
JS = """([v,T])=>{const o=__namuna.oz;o.ornat(v,'');const s0=o.siljish,n=o.nolla();o.harorat(T);o.boshla();o.qadam(20);const a=o.dL;for(let i=0;i<60;i++)o.qadam(10);return{s0,n,erta:a,T:o.termometr,ind:o.indikator,h:o.holat,bar:o.barqaror}}"""
async def hisob(s):
    cx = await s.kontekst(skriptlar=()); pg = await s.sahifa(cx, 'mavzu-1-2.html', '!!window.__namuna')
    for v, a in ALFA.items():
        for i, T in enumerate((40, 60, 80)):
            r = await pg.evaluate(JS, [v, T]); h = a * 600 * (T - 20)
            s.yoz(f'LAB12-HISOB-{v}-{T}', 'mavzu-1-2.html', 'uz', f'{v} truba, nolga keltirish, suv {T} °C, 600 s kutish', f'ΔL = α·600·{T - 20} = {h:.3f} mm; kalitda {KALIT[v][i]} mm', f"indikator {r['ind']:.3f} mm; termometr {r['T']} °C; 20 s da {r['erta']:.3f} mm", r['n'] and r['bar'] and abs(r['ind'] - h) < .003 and abs(r['ind'] - KALIT[v][i]) <= .0101 and abs(r['T'] - T) <= .1, hash='.nl', rejim='model hisobi')
    await cx.close()
s = Sinov('lab12-hisob', 1); s.qosh(hisob)
if __name__ == '__main__': s.yur()
