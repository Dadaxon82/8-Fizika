"""gen/mazmun/b*.txt (muallif matni) → mavzu yozuvlari."""
import glob, os, re
import parse as P
I = P.inline
A = {}
def sp(s): return [x.strip() for x in s.split(" // ")]
def val(s):
    m = re.match(r"([-\d.]+(?:e-?\d+)?)\s*(.*)$", s.strip()); assert m, s
    return float(m[1]), m[2].strip()
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "mazmun", "b*.txt"))):
    t = r = None
    for n, l in enumerate(open(f, encoding="utf-8"), 1):
        l = l.rstrip("\n")
        if not l.strip(): continue
        if l[0] == "@":
            k, sc = l[1:].split(); t = A[k] = dict(sc=sc, N=[], H=[], R=[], X=[], T=[], B=[]); r = None; continue
        c, x = l[0], l[2:].strip()
        try:
            if c == "S": t["S"] = I(x)
            elif c == "N": t["N"].append(I(x))
            elif c == "H": h, b = x.split("|", 1); t["H"].append(("H", I(h), I(b)))
            elif c == "F": t["H"].append(("F", x))
            elif c == "R":
                m = re.match(r"(.*?) @(\S+) #(\S+)$", x); r = dict(t=I(m[1]), p={a: float(b) for a, b in (q.split("=") for q in m[2].split(","))}, ctl=m[3]); t["R"].append(r)
            elif c == "t":
                q, *o = sp(x); right = [i for i, y in enumerate(o) if y.endswith("*")]; assert len(right) == 1; r["tx"] = (I(q), [I(y.rstrip("*")) for y in o], right[0])
            elif c in "qbke": r[c] = I(x)
            elif c == "x": a, b = sp(x); r["x"] = (I(a), I(b))
            elif c == "y": a, v, b = sp(x); r["y"] = (I(a), None if v == "-" else val(v), I(b), b)
            elif c == "U": a, q, v, b = sp(x); t["U"] = (I(a), I(q), val(v), I(b))
            elif c == "I": t["I"] = tuple(I(y) for y in sp(x))
            elif c == "X": t["X"].append(tuple(I(y) for y in sp(x)))
            elif c == "T": q = sp(x); assert len(q) == 6; t["T"].append([I(y) for y in q])
            elif c == "B": t["B"].append(tuple(I(y) for y in sp(x)))
            elif c == "A": t["A"] = tuple(I(y) for y in sp(x))
            else: raise ValueError(c)
        except Exception as e: raise SystemExit(f"{f}:{n}: {e!r} {l[:90]}")
if __name__ == "__main__": print(len(A), sum(len(t["R"]) for t in A.values()))
