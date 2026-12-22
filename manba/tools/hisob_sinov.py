"""Matn ichidagi sonli tengliklarni qayta hisoblaydi: a·b/c = d ko'rinishidagi har bir zanjir tekshiriladi."""
import re, os, sys, glob
GEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gen"); sys.path.insert(0, GEN)
import parse as P
UN = {"k": 1e3, "m": 1e-3, "μ": 1e-6, "n": 1e-9, "p": 1e-12, "M": 1e6}
U = r"(?:kW·soat|kW·h|N·m²/C²|kg/C|mg/C|g/mol|C/mol|J/\(kg·°C\)|N/C|V/m|m/s²|m/s|km/h|Ω·mm²/m|Ω·m|mm²|cm²|m²|MΩ|kΩ|Ω|mA|μA|nA|A|kV|mV|MV|V|nC|μC|mC|C|μN|mN|N|kW|MW|W|MJ|kJ|J|mg|kg|g|μF|pF|nF|F|mT|μT|T|°C|km|cm|mm|μm|m|soat|h|min|minut|s|%|so'm|marta|ta|°)"
def ev(e):
    e = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e); e = re.sub(r"\\text\{[^}]*\}", "", e)
    e = re.sub(r"(?<=\d) (?=\d{3}\b)", "", e); e = re.sub(r"(\d),(\d)", r"\1.\2", e); e = re.sub(r"\s*" + U + r"(?![\w²])", "", e)
    e = re.sub(r"\^\{?([-−]?\d+)\}?", r"**(\1)", e.replace("²", "**2").replace("³", "**3")).replace("·", "*").replace("−", "-").replace("–", "-").replace(":", "/").replace("×", "*")
    if not re.fullmatch(r"[\d.+*/() -]+", e.strip()) or not re.search(r"\d", e): return None
    try: return float(eval(e))
    except Exception: return None
n = bad = 0
files = sorted(glob.glob(GEN + "/mazmun/b*.txt")) + [GEN + "/javob.txt"] + sorted(glob.glob(P.BOOK + "[ab][1-5n]*.txt")) + sorted(glob.glob(P.WB + "m*.txt"))
for f in files:
    for ln, l in enumerate(open(f, encoding="utf-8"), 1):
        for seg in re.findall(r"[^.;:!?|/]*(?:[.;:/][^\s][^.;:!?|/]*)*", re.sub(r"[$*]", "", l)):
            ps = re.split(r"\s*(=|≈)\s*", seg)
            v = [(ev(re.sub(r"^.*?(?=[\d(\\])", "", x) if i == 0 and False else x), x) for i, x in enumerate(ps[::2])]
            for (a, x), (b, y) in zip(v, v[1:]):
                if a is None or b is None or not re.search(r"[·/+*^−-]|frac", x): continue
                n += 1; r = abs(a / b) if b else (1 if abs(a) < 1e-9 else 9)
                import math
                k = math.log10(r) if r else 9
                if abs(k - round(k)) > .012 and not any(abs(r / z - 1) < .02 for z in (60, 1/60, 3600, 1/3600, 3.6, 1/3.6, 3.6e6, 1/3.6e6)): bad += 1; print(f.split("/")[-1], ln, x, "|", y, round(a, 5), b)
print("tengliklar:", n, "shubhali:", bad)
