// Sahna ma'lumotlarini (nomi, boshqaruv, qonun, cheklov, nazorat misoli) generator va testlar uchun JSON ga chiqaradi
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..', 'js');
const stub = new Proxy(function () { }, { get: (t, k) => k === Symbol.toPrimitive ? () => 0 : stub, apply: () => stub, construct: () => stub });
global.window = { L3: { S: {}, fmt: (v, d = 2) => Number(v).toFixed(d).replace('.', ','), A: s => s, M: () => stub }, }; global.THREE = stub; global.document = stub;
for (const f of ['sahna8.js', 'sahna8b.js']) (0, eval)(fs.readFileSync(path.join(root, f), 'utf8').replace(/window\./g, 'global.window.').replace(/= window\b/g, '= global.window'));
const S = window.L3.S, out = {}; let bad = 0;
for (const k in S) {
  const s = S[k], chk = s.chk.map(([p, key, e]) => { const v = s.ph(Object.assign({}, s.def, p))[key], ok = Math.abs(v - e) <= Math.abs(e) * .01 + 1e-9; if (!ok) { bad++; console.error('NAZORAT', k, JSON.stringify(p), key, v, e); } return { p, key, exp: e, got: +(+v).toPrecision(5), ok }; });
  const rl = {}; const lab = s.read({ p: Object.assign({}, s.def), t: 0 }); lab.forEach(r => { rl[r[0]] = [r[1], r[3]]; });
  if (!(s.ask.k in rl)) { bad++; console.error('ASK kaliti yo‘q', k, s.ask.k); }
  out[k] = { title: s.title, ctl: s.ctl, def: s.def, law: s.law, lim: s.lim, chk, ask: s.ask, read: rl, anim: !!s.anim, dyn: !!s.dyn };
}
fs.writeFileSync(path.join(__dirname, 'sahna.json'), JSON.stringify(out, null, 1)); console.log(Object.keys(out).length, 'sahna; xato:', bad); process.exit(bad ? 1 : 0);
