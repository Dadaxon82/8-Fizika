"""Tarjima birliklarini qolip + asosiy matnga ajratadi. Qolip tarjimasi bir marta yoziladi, ichidagi matn alohida tarjima qilinadi."""
import re, json, os
W = r"([\s\S]+?)"
# (o'zbekcha qolip, ruscha, inglizcha); {n} — n-guruh: * belgisi bilan yozilgani tarjima qilinadi, aks holda aynan ko'chadi
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "i18n", "src", "qolip.tsv")
PAT = []
if os.path.exists(SRC):
    for l in open(SRC, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l.strip() or l.startswith("#"): continue
        u, r, e = l.split("\t"); kinds = re.findall(r"\{([*#])\}", u)
        rx = "".join(re.escape(x) if i % 3 == 0 else "" if False else (r"([\s\S]+?)" if x == "*" else r"([\d.,–\- ]*\d[\d.,–\- ]*)" if x == "#" else "") for i, x in enumerate(re.split(r"(\{([*#])\})", u)) if i % 3 != 1)
        PAT.append((re.compile("^" + rx + "$"), kinds, r, e))


def split(uz):
    for rx, kinds, r, e in PAT:
        m = rx.match(uz)
        if m: return (kinds, m.groups(), r, e)
    return None


def atoms(uz, out):
    s = split(uz)
    if s:
        for k, g in zip(s[0], s[1]):
            if k == "*": atoms(g, out)
    else: out.setdefault(uz, 0); out[uz] += 1
