"""Statik tekshiruv: hamma ichki havola, langar, rasm, skript va shrift mavjudligi; tarqatiladigan yig'mada ortiqcha fayl yo'qligi."""
import os, re, sys, glob, json
from urllib.parse import unquote
from bs4 import BeautifulSoup
from multiprocessing import Pool
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sayt")
if not os.path.isdir(R): R = os.path.dirname(os.path.dirname(R))  # repozitoriyda sayt ildizda turadi
def rd(f):
    s = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
    ids = [e["id"] for e in s.find_all(id=True)]
    L = [(a, e[a]) for e in s.find_all(True) for a in ("href", "src", "data-src", "poster") if e.get(a) and (a != "data-src" or "." in e[a])]
    return os.path.relpath(f, R), set(ids), [i for i in set(ids) if ids.count(i) > 1], L, [e.get("src") for e in s.find_all("img") if e.get("alt") is None], bool(s.find("h1")), s.html.get("lang") if s.html else None
if __name__ == "__main__":
    F = glob.glob(R + "/*.html") + glob.glob(R + "/interaktiv/**/*.html", recursive=True)
    with Pool(4) as p: D = p.map(rd, F)
    ID = {d[0]: d[1] for d in D}; bad = []; n = 0; ext = set()
    for f, ids, dup, L, noalt, h1, lang in D:
        main = "/" not in f
        if main and (dup or noalt): bad.append((f, "takror id / alt yo'q", dup[:3], noalt[:3]))
        for a, u in L:
            if re.match(r"(https?:|mailto:|data:|javascript:|blob:|about:|//)", u):
                if a == "src" and main: ext.add((f, u))
                continue
            n += 1; p, _, h = u.partition("#"); p = p.split("?")[0]
            t = os.path.normpath(os.path.join(os.path.dirname(f), unquote(p))) if p else f
            if p.startswith("/"): bad.append((f, "mutlaq yo'l", u)); continue
            if not os.path.exists(os.path.join(R, t)): bad.append((f, "yo'q fayl", u))
            elif h and t in ID and unquote(h) not in ID[t]: bad.append((f, "yo'q langar", u))
    taq = [x for x in glob.glob(R + "/**/*", recursive=True) if x.lower().endswith((".pdf", ".docx", ".py", ".env", ".key")) and "/manba/" not in x]
    print("sahifa", len(D), "havola", n, "xato", len(bad), "tashqi src", len(ext), "ortiqcha fayl", taq[:5])
    for b in bad[:25]: print(b)
