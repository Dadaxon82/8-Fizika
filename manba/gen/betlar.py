"""Har bir topshiriqning bosma betini PDF matnidan topadi → gen/betlar.json (faqat bet raqamlari, matn saqlanmaydi)."""
import json, os, re, sys
import pypdf
sys.path.insert(0, os.path.dirname(__file__))
import parse as P
K = "/mnt/project-files/8-sinf-yangi-talqin/8-sinf-Fizika-yangi-talqin.pdf"; W = "/mnt/project-files/8-sinf-mashq-daftar/8-sinf-Fizika-mashq-daftar.pdf"
nz = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"[‘’'“”\"ʻʼ]", "", re.sub(r"\$[^$]*\$|\*", "", s)).lower())
pg = lambda f: [nz(x.extract_text() or "") for x in pypdf.PdfReader(f).pages]
def find(PG, t, lo, hi):
    best = (0, lo)
    w = [nz(x) for x in re.split(r"\$[^$]*\$|[|]|\s", t) if len(nz(x)) > 2][:60]
    ph = [nz(x)[:28] for x in re.split(r"\$[^$]*\$|[.?!|]", t) if len(nz(x)) > 14]
    for p in range(lo, hi + 1):
        s = sum(20 for x in ph if x in PG[p - 1]) + sum(1 for x in w if x in PG[p - 1]) / max(1, len(w))
        if s > best[0]: best = (s, p)
    return best
ST = dict(l.split(":") for l in "1.1:6 1.2:7 1.3:8 1.4:10 1.5:11 1.6:12 2.1:17 2.2:17 2.3:19 2.4:20 2.5:21 2.6:22 2.7:23 2.8:25 2.9:25 2.10:26 2.11:27 2.12:28 3.1:33 3.2:33 3.3:35 3.4:36 3.5:37 3.6:38 4.1:43 4.2:43 4.3:44 4.4:45 4.5:46 4.6:47 4.7:47 4.8:48 5.1:53 5.2:53 5.3:54 5.4:55 5.5:55 5.6:56 5.7:57 5.8:57 5.9:58".split())
WS = dict(l.split(":") for l in "1.1:5 1.2:7 1.3:9 1.4:12 1.5:15 1.6:16 2.1:20 2.2:21 2.3:23 2.4:25 2.5:28 2.6:30 2.7:32 2.8:35 2.9:37 2.10:39 2.11:41 2.12:44 3.1:47 3.2:48 3.3:51 3.4:53 3.5:55 3.6:57 4.1:60 4.2:62 4.3:64 4.4:66 4.5:68 4.6:70 4.7:71 4.8:73 5.1:75 5.2:77 5.3:79 5.4:81 5.5:83 5.6:85 5.7:87 5.8:88 5.9:91".split())
if __name__ == "__main__":
    B, T, U = P.book(); WB = P.workbook(); kp, wp = pg(K), pg(W); out = dict(mavzu={}, mashq={}, topshiriq={}); low = []
    ns = [t["n"] for t in T]; END = {1: 15, 2: 31, 3: 41, 4: 51, 5: 61}
    for i, t in enumerate(T):
        n = t["n"]; lo = int(ST[n]); s, p = find(kp, t["title"], max(1, lo - 1), lo + 1)
        h = nz(n + t["title"]); hit = [q for q in range(lo, lo + 2) if h in kp[q - 1]]; lo = hit[0] if hit else lo; ST[n] = lo; out["mavzu"][n] = lo
    for i, t in enumerate(T):
        n = t["n"]; lo = out["mavzu"][n]; hi = out["mavzu"][ns[i + 1]] if i + 1 < len(ns) and ns[i + 1][0] == n[0] else {1: 14, 2: 30, 3: 39, 4: 50, 5: 60}[t["bob"]]
        for q in t["tasks"]:
            s, p = find(kp, " ".join(q["q"] + [x for b in q["b"] for x in b[1]]), lo, hi); out["topshiriq"][f"K{t['bob']}-{q['no']}"] = p
            if s < 20: low.append(("K", t["bob"], q["no"], round(s, 2)))
    for B1 in B:
        for q in B1["naz"]:
            e = END[B1["n"]]; s, p = find(kp, " ".join(q["q"] + q["opts"] + [x for b in q.get("b", []) for x in b[1]]), e - 3, e); out["topshiriq"][f"N{B1['n']}-{q['no']}"] = p
            if s < 20: low.append(("N", B1["n"], q["no"], round(s, 2)))
    for q in U: out["topshiriq"][f"U-{q['no']}"] = 62
    wn = list(WB)
    for i, n in enumerate(wn):
        lo = int(WS[n]); out["mashq"][n] = lo; hi = int(WS[wn[i + 1]]) if i + 1 < len(wn) else 93
        for q in WB[n]["tasks"]:
            s, p = find(wp, " ".join(q["q"] + [x for b in q["b"] for x in b[1]]), lo, hi); out["topshiriq"][f"W{n}-{q['no']}"] = p
            if s < 20: low.append(("W", n, q["no"], round(s, 2)))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "betlar.json"), "w"), indent=0); print(len(out["topshiriq"]), "topshiriq; past ishonch:", low)
