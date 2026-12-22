"""Yagona topshiriqlar bazasi: kitob savollari, nazorat, umumiy test va mashq daftari → bir xil yozuv.
Har yozuv: id, src (K/N/U/W), bob, topic, bet, ref, daraja, tur, cond (HTML), subs [{l, q (HTML), parts | None, model (HTML), raw, sol}]"""
import json, os, re, zlib
import parse as P
D = os.path.dirname(__file__)
BET = json.load(open(os.path.join(D, "betlar.json")))
BOBLAR, TOPICS, UMUMIY = P.book(); DAFTAR = P.workbook()
TBY = {t["n"]: t for t in TOPICS}
# Nazorat va umumiy test savollari qaysi mavzuga tegishli (qo'lda bog'langan)
NMAP = {1: "1.2 1.3 1.2 1.5 1.2 1.3 1.6", 2: "2.4 2.4 2.9 2.11 2.7 2.10 2.9", 3: "3.1 3.3 3.3 3.5 3.2 3.2 3.6", 4: "4.2 4.6 4.8 4.1 4.3 4.2 4.7", 5: "5.1 5.3 5.7 5.9 5.5 5.8 5.7"}
UMAP = "1.2 1.3 1.4 2.7 2.5 2.8 2.12 3.2 3.3 4.1 4.3 4.8 5.2 5.5 5.9".split()
ABDE = "ABDE"
num = lambda s: float(s)


def part(s):
    s = s.strip(); lab = ""
    if s.startswith("{"):
        m = re.match(r"\{([^}]*)\}\s*(?:@(.*))?$", s); o = [x.strip() for x in m.group(1).split("|")]
        c = [i for i, x in enumerate(o) if x.endswith("*")]; assert len(c) == 1, s
        return dict(o=[x.rstrip("*") for x in o], c=c[0], l=m.group(2) or "")
    if s.startswith('"'):
        m = re.match(r'"([^"]*)"\s*(?:@(.*))?$', s); return dict(s=m.group(1).split("/"), l=m.group(2) or "")
    m = re.match(r"([-\d.]+(?:e-?\d+)?)\s*([^=~@]*?)\s*(=)?\s*(~[\d.]+%)?\s*(=)?\s*(?:@(.*))?$", s); assert m, s
    v = float(m[1]); u = m[2].strip(); t = 0 if (m[3] or m[5]) else float(m[4][1:-1]) / 100 if m[4] else .02
    return dict(v=v, u=u, t=t, l=m[6] or "")


def split_top(s, ch=";"):
    out, d, q, cur = [], 0, False, ""
    for c in s:
        if c == "{": d += 1
        if c == "}": d -= 1
        if c == '"': q = not q
        if c == ch and not d and not q: out.append(cur); cur = ""
        else: cur += c
    return out + [cur]


JAVOB = {}
for l in open(os.path.join(D, "javob.txt"), encoding="utf-8"):
    l = l.strip()
    if not l or l.startswith("#"): continue
    m = re.match(r"([WKN]\d[\d.]*-\d+)\s*([a-h]?)\s*:\s*(.*)", l); assert m, l
    JAVOB[(m[1], m[2])] = [part(x) for x in split_top(P.uzq(m[3]) if False else m[3]) if x.strip()]
USED = set()
strip = lambda s: re.sub(r"<[^>]+>", "", s)


def blk(lines, src):
    return "".join(P.blocks([re.sub(r"\s*_{4,}\s*$", "", x) for x in lines], src))


def band(q, key, l, lines, src):
    parts = JAVOB.get((key, l)); USED.add((key, l)) if parts else None
    a = q["ans"].get(l) or q["ans"].get("") or q.get("a", "")
    return dict(l=l, q=blk(lines, src) if lines else "", parts=parts, model=P.inline(a), raw=" ".join(lines), sol=a)


def rec(q, key, id_, src, bob, topic, bet, ref, daraja, plus=False):
    gsrc = "W" if src == "W" else "K"; cond = blk(q["q"], gsrc) if q["b"] else ""
    subs = [band(q, key, l, x, gsrc) for l, x in q["b"]] if q["b"] else [band(q, key, "", q["q"], gsrc)]
    allp = [p for s in subs for p in (s["parts"] or [])]
    txt = " ".join(q["q"] + [y for b in q["b"] for y in b[1]]).lower()
    tur = "hisob" if any("v" in p for p in allp) else "grafik" if re.search(r"grafi|chizing|sxema|chizma", txt) else "jadval" if "|" in txt else "tanlov" if allp and all(s["parts"] for s in subs) else "izoh"
    return dict(id=id_, key=key, src=src, bob=bob, topic=topic, bet=bet, ref=ref, daraja=daraja, tur=tur, cond=cond, subs=subs, text=txt, rawq=" ".join(q["q"]))


def mcrec(q, key, id_, src, bob, topic, bet, ref):
    if not q["opts"]:
        return rec(q, key, id_, src, bob, topic, bet, ref, "yuqori")
    c = ABDE.index(q["a"]); txt = " ".join(q["q"]).lower()
    s = dict(l="", q=blk(q["q"], "K"), parts=[dict(o=[P.inline(x) for x in q["opts"]], c=c, l="", r=1)], model=f"<b>{q['a']})</b> {P.inline(q['opts'][c])}", raw=" ".join(q["q"]), sol=q["opts"][c])
    return dict(id=id_, key=key, src=src, bob=bob, topic=topic, bet=bet, ref=ref, daraja="orta", tur="test", cond="", subs=[s], text=txt + " " + " ".join(q["opts"]).lower(), rawq=txt)


BANK = []
for t in TOPICS:
    b, m = t["n"].split("."); mid = f"F8-B0{b}-M{int(m):02d}"; t["id"] = mid; t["bet"] = BET["mavzu"][t["n"]]
    for q in t["tasks"]:
        k = f"K{b}-{q['no']}"; numeric = any("v" in p for (kk, l), ps in JAVOB.items() if kk == k for p in ps)
        BANK.append(rec(q, k, f"{mid}-S{q['no']:02d}", "K", t["bob"], t["n"], BET["topshiriq"][k], f"{b}-bob, {q['no']}-savol", "yuqori" if q["plus"] else "orta" if numeric else "asos"))
for B in BOBLAR:
    for q, tn in zip(B["naz"], NMAP[B["n"]].split()):
        k = f"N{B['n']}-{q['no']}"; q.setdefault("b", []); q.setdefault("ans", {})
        BANK.append(mcrec(q, k, f"F8-B0{B['n']}-N{q['no']:02d}", "N", B["n"], tn, BET["topshiriq"][k], f"{B['n']}-bob nazorati, {q['no']}-savol"))
for q, tn in zip(UMUMIY, UMAP):
    q.setdefault("b", []); BANK.append(mcrec(q, f"U-{q['no']}", f"F8-U-{q['no']:02d}", "U", int(tn[0]), tn, 62, f"umumiy test, {q['no']}-savol"))
for n, w in DAFTAR.items():
    b, m = n.split("."); w["id"] = f"F8-W0{b}-{int(m):02d}"; w["bet"] = BET["mashq"][n]
    for q in w["tasks"]:
        k = f"W{n}-{q['no']}"
        r = rec(q, k, f"{w['id']}-T{q['no']:02d}", "W", int(b), n, BET["topshiriq"][k], f"{n}-mashq, {q['no']}-topshiriq", dict(D="asos", A="orta", M="yuqori")[q["d"]]); r["d"] = q["d"]; BANK.append(r)
assert len({r["id"] for r in BANK}) == len(BANK)
TERMS = {}
for t in TOPICS:
    for box in t["terms"]:
        for l in box:
            m = re.match(r"\*\*(.+?)\*\* – (.*)", l.strip())
            if m: TERMS.setdefault(P.uzq(m[1]), (P.inline(m[2]), t["n"], m[2]))
if __name__ == "__main__":
    print(len(BANK), {s: sum(r["src"] == s for r in BANK) for s in "KNUW"}, "band:", sum(len(r["subs"]) for r in BANK), "avto:", sum(bool(s["parts"]) for r in BANK for s in r["subs"]))
    print("ishlatilmagan javob:", [k for k in JAVOB if k not in USED])
    print("birliklar:", sorted({p["u"] for ps in JAVOB.values() for p in ps if "v" in p}))
    print({x: sum(r["tur"] == x for r in BANK) for x in ("hisob", "grafik", "jadval", "tanlov", "izoh", "test")}, len(TERMS))
    for n, w in DAFTAR.items():
        for x in w["terms"]:
            if x.startswith("&") and P.uzq(x[1:].strip()) not in TERMS: print("atama yo‘q", n, x)
