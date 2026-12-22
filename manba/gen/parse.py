"""Kitob va mashq daftari belgilash tilini (manba/*.txt) o'qib, HTML va topshiriq yozuvlariga aylantiradi."""
import re, os, html as _h
BOOK = os.environ.get("F8_KITOB", "/mnt/project-files/8-sinf-yangi-talqin/manba/")
WB = os.environ.get("F8_DAFTAR", "/mnt/project-files/8-sinf-mashq-daftar/manba/")
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
GRK = {"μ": r"\mu ", "Ω": r"\Omega ", "ρ": r"\rho ", "ε": r"\varepsilon ", "η": r"\eta ", "φ": r"\varphi ", "π": r"\pi ", "Δ": r"\Delta ", "α": r"\alpha "}
OPS = {"·": r"\cdot ", "×": r"\times ", "≈": r"\approx ", "≤": r"\le ", "≥": r"\ge ", "→": r"\to ", "–": "-", "−": "-", "%": r"\%", "…": r"\dots ", "°": r"^\circ ", "<": r"\lt ", ">": r"\gt "}


def uzq(s):
    s = re.sub(r"(?<=[oOgG])'", "‘", s)
    s = re.sub(r"(?<=\w)'(?=\w)", "’", s)
    s = re.sub(r'(^|[\s(\[«—–])"', r"\1“", s)
    return s.replace('"', "”")


UNITRE = re.compile(r"(?<=[\d}])\s+((?:[a-zA-ZμΩ°]+[²³]?)(?:[·/]\(?[a-zA-ZμΩ°]+[²³]?\)?(?:·°?[A-Za-z]+\)?)?)*(?:·soat)?)(?=$|[\s,;.)=+])")


def tex(m):
    m = m.strip()
    keep = []
    def K(t):
        keep.append(t); return f"\x00{len(keep)-1}\x00"
    m = re.sub(r'"([^"]*)"', lambda x: K(r"\text{" + uzq(x.group(1)) + "}"), m)
    m = re.sub(r"\\frac", lambda x: K(r"\frac"), m)
    def unit(x):
        u = x.group(1)
        if re.fullmatch(r"[a-zA-Z]", u) and u not in "ACVWJNFTmsg":
            return x.group(0)
        return K(r"\ \text{" + uzq(u) + "}")
    m = UNITRE.sub(unit, m)
    m = re.sub(r"(?<![\\A-Za-z])([A-Za-z]{3,})\b", lambda x: K(r"\text{" + uzq(x.group(1)) + "}"), m)
    m = m.replace("μF", K(r"\text{μF}")).replace("N·m²/C²", K(r"\text{N·m²/C²}"))
    m = re.sub(r"(\d),(\d)", r"\1{,}\2", m)
    m = re.sub(r"(?<=\d) (?=\d{3})", r"\\,", m)
    m = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+", lambda x: "^{" + x.group(0).translate(SUP) + "}", m)
    sub = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4"}
    m = re.sub("[" + "".join(sub) + "]", lambda x: "_" + sub[x.group(0)], m)
    for a, b in {**GRK, **OPS}.items():
        m = m.replace(a, b)
    m = re.sub(r"_([A-Za-z0-9])", r"_{\1}", m)
    while "\x00" in m:
        m = re.sub(r"\x00(\d+)\x00", lambda x: keep[int(x.group(1))], m)
    return m


def inline(s):
    parts = re.split(r"(\$[^$]+\$)", s.strip())
    out = []
    for p in parts:
        if p.startswith("$") and len(p) > 2:
            out.append(r"\(" + tex(p[1:-1]) + r"\)")
        else:
            p = _h.escape(uzq(p), quote=False)
            p = re.sub(r"_{4,}", "……", p)
            p = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p)
            p = re.sub(r"\*(.+?)\*", r"<i>\1</i>", p)
            out.append(p)
    return "".join(out)


FIGS = {}


def fig_html(line, src):
    m = re.match(r"!(\w+)(?:@([\d.]+))?\s*(.*)", line)
    n, _, cap = m.groups()
    FIGS[n] = next((f for f in (os.path.join(d, "fig", n + ".png") for d in ((BOOK, WB) if src == "K" else (WB, BOOK))) if os.path.exists(f)), n)
    c = inline(cap)
    alt = re.sub(r"<[^>]+>|\\\(|\\\)", "", c) or "To‘ldirish uchun katak qog‘oz"
    return f'<figure class="kfig"><img src="img/kitob/{n}.webp" alt="{_h.escape(alt, quote=True)}" loading="lazy" decoding="async">' + (f"<figcaption>{c}</figcaption>" if c else "") + "</figure>"


def table_html(rows, cap="", head=True):
    f = lambda r, t: "<tr>" + "".join(f"<{t}>{inline(c) if c.strip() else '…'}</{t}>" for c in r) + "</tr>"
    h = f"<thead>{f(rows[0], 'th')}</thead>" if head else ""
    c = f"<caption>{inline(cap)}</caption>" if cap else ""
    return f'<div class="tw" tabindex="0" role="region" aria-label="Jadval"><table class="t">{c}{h}<tbody>{"".join(f(r, "td") for r in rows[1 if head else 0:])}</tbody></table></div>'


def blocks(lines, src):
    """Oddiy bloklar: abzas, ro'yxat, jadval, rasm, formula."""
    out, i, pend = [], 0, None
    while i < len(lines):
        l = lines[i].strip(); i += 1
        if not l or l.startswith("%%") or re.fullmatch(r"_\w*\d+", l):
            continue
        if l.startswith("!t"):
            m = re.match(r"!t\s*(?:\[[^\]]*\])?\s*(.*)", l); pend = m.group(1); continue
        if l.startswith("|"):
            rows = [l]
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            out.append(table_html([r.strip("\n")[1:-1].split("|") if r.endswith("|") else r[1:].split("|") for r in rows], pend or "")); pend = None; continue
        if l.startswith("!"):
            out.append(fig_html(l, src)); continue
        if l.startswith("$$"):
            out.append("".join(f'<div class="formula">$${tex(x)}$$</div>' for x in l[2:].split(";;"))); continue
        if l.startswith("## "):
            out.append(f"<h3>{inline(l[3:])}</h3>"); continue
        if l.startswith("> "):
            out.append(f'<div class="callout">{inline(l[2:])}</div>'); continue
        if l.startswith("- ") or re.match(r"\d\. ", l):
            o = l[0] != "-"; it = [l]
            while i < len(lines) and (re.match(r"\d\. ", lines[i].strip()) if o else lines[i].strip().startswith("- ")):
                it.append(lines[i].strip()); i += 1
            t = "ol" if o else "ul"
            out.append(f"<{t}>" + "".join(f"<li>{inline(re.sub(r'^(- |[0-9]. )', '', x))}</li>" for x in it) + f"</{t}>"); continue
        out.append(f"<p>{inline(l)}</p>")
    return out


BAND = re.compile(r"^([abdefgh])\) (.*)")


def split_ans(a):
    """'a) …; b) …' → {band: matn}; bandsiz bo'lsa {'': matn}"""
    if not re.match(r"a\) ", a):
        return {"": a}
    ms = list(re.finditer(r"(?:(?<=^)|(?<=[;.?] )|(?<=[\w%°$”\"] ))([abdefgh])\) ", a))
    seq = "abdefgh"; use = []; k = 0
    for m in ms:
        if k < len(seq) and m.group(1) == seq[k]:
            use.append(m); k += 1
    d = {}
    for j, m in enumerate(use):
        e = use[j + 1].start() if j + 1 < len(use) else len(a)
        d[m.group(1)] = a[m.end():e].strip().rstrip(";").strip()
    return d


def parse_tasks(lines, src):
    """'? ' bilan boshlanuvchi topshiriqlar"""
    T, cur = [], None
    for l in lines:
        s = l.strip()
        if re.match(r"\?>? ", s):
            cur = dict(q=[re.sub(r"^\?>? ", "", s)], b=[], a="", plus=s.startswith("?>")); T.append(cur)
        elif cur is None:
            continue
        elif s.startswith("= "):
            cur["a"] = s[2:]
        elif s.startswith("%%") or not s or re.fullmatch(r"_\w*\d+", s):
            continue
        else:
            m = BAND.match(s)
            if m:
                cur["b"].append([m.group(1), [m.group(2)]])
            elif cur["b"]:
                cur["b"][-1][1].append(s)
            else:
                cur["q"].append(s)
    for t in T:
        # savolning o'zi 'a) …' bilan boshlansa
        m = BAND.match(t["q"][0])
        if m:
            t["b"].insert(0, [m.group(1), [m.group(2)] + t["q"][1:]]); t["q"] = []
        elif not t["b"] and re.search(r"(?:^|\s)a\) .*\sb\) ", t["q"][0]):
            h = t["q"][0]; i = re.search(r"(?:^|\s)a\) ", h).start()
            bs = split_ans(h[i:].strip()); t["q"][0] = h[:i].strip(); t["b"] = [[k, [v]] for k, v in bs.items()]
        t["ans"] = split_ans(t["a"]) if t["a"] else {}
    return T


def read(p):
    return open(p, encoding="utf-8").read().split("\n")


def book():
    boblar, topics = [], []
    for b in range(1, 6):
        L = read(f"{BOOK}b{b}.txt"); B = dict(n=b, goals=[], x={}, naz=[]); boblar.append(B); t = None; sect = "goals"; buf = None; mode = None
        num = 0
        def T0(): return dict(bob=b, parts=[], terms=[], formula=[], masala=[], diqqat=[], savol=[], tajriba=[], topsh=[], sections=[])
        box = None; body = None
        for l in L:
            if l.startswith("#") and not l.startswith("##"):
                m = re.match(r"#(\w+|\.)\s*(.*)", l); k, r = m.groups()
                if k == "BOB": B["title"] = uzq(r.split("|")[1]); box = B["goals"]; continue
                if k == "T":
                    n, ti = re.match(r"(\d\.\d+) ([^|]*)", r).groups(); t = T0(); t["n"] = n; t["title"] = uzq(ti.strip()); topics.append(t); t["main"] = []; box = t["main"]; continue
                if k in ("REFLEKSIYA", "LOYIHA", "XULOSA", "NAZORAT", "BAHO", "BUYRUQ", "KIRISH", "MATN", "MAVZULAR"):
                    if k == "REFLEKSIYA": t = None
                    box = B["x"].setdefault(k, []); 
                    if r.strip(): B["x"][k + "_t"] = uzq(r.strip())
                    continue
                if k == ".": box = t["main"] if t else []; continue
                if t is None: continue
                key = dict(TAYANCH="terms", FORMULA="formula", MASALA="masala", DIQQAT="diqqat", SAVOL="savol", TAJRIBA="tajriba", TOPSHIRIQ="topsh").get(k)
                if key: box = [r.strip()]; t[key].append(box)
                else: box = []
                continue
            if box is not None: box.append(l)
    # javoblar
    A, sec, bk = {}, None, 0
    for l in read(BOOK + "ans.txt"):
        if l.startswith("#BIRUSTUN"):
            bk = int(m.group(1)) if (m := re.search(r"(\d)-bob", l)) else 9; sec = "U" if bk == 9 else "S"
        elif l.startswith("#DAVOM"): sec = "N" if "Nazorat" in l else "S"
        elif l.startswith("%%") or not l.strip(): continue
        else:
            if re.match(r"1\. [ABDE]\s{2,}", l) or re.match(r"\d+\. [ABDE]\s{2,}", l):
                for n, x in re.findall(r"(\d+)\. ([ABDE])", l): A[(bk, sec, int(n))] = x
            elif (m := re.match(r"(\d+)\. (.*)", l)): A[(bk, sec, int(m.group(1)))] = m.group(2)
    for B in boblar:
        num = 0
        for t in topics:
            if t["bob"] != B["n"]: continue
            ts = parse_tasks([x for s in t["savol"] for x in s[1:]], "K")
            for q in ts:
                num += 1; q["no"] = num; q["a"] = A.get((B["n"], "S", num), ""); q["ans"] = split_ans(q["a"])
            t["tasks"] = ts
        B["naz"] = mc(B["x"].get("NAZORAT", []), A, B["n"], "N")
    U = "\n".join(read(BOOK + "end.txt")); U = U[U.index("Umumiy test"):U.index("#BIRUSTUN Belgilashlar")]
    um = mc([re.sub(r"^\d+\. ", "? ", x) for x in U.split("\n")[1:] if not x.startswith("#")], A, 9, "U")
    return boblar, topics, um


def mc(lines, A, b, sec):
    out, cur = [], None
    for l in lines:
        s = l.strip()
        if s.startswith("? "):
            m = re.match(r"\? (.*?)\s*(?:\[(\d+)\])?$", s); cur = dict(q=[m.group(1)], opts=[], ball=m.group(2), rest=[]); out.append(cur)
        elif cur is None or not s or s.startswith("%%"): continue
        elif re.match(r"[ABDE]\) ", s): cur["opts"].append(s[3:])
        else: cur["rest"].append(s)
    for i, c in enumerate(out, 1):
        c["no"] = i; c["a"] = A.get((b, sec, i), "")
        if not c["opts"]:
            c["rest"] = [re.sub(r"\s*\[(\d+|Jami:? ?\d+)\]", "", r) for r in c["rest"]]
            p = parse_tasks(["? " + c["q"][0]] + c["rest"], "K")[0]; c["q"], c["b"] = p["q"], p["b"]; c["ans"] = split_ans(c["a"])
    return out


def workbook():
    W = {}
    for b in range(1, 6):
        w = box = None
        for l in read(f"{WB}m{b}.txt"):
            if l.startswith("#") and not l.startswith("##"):
                k, r = re.match(r"#(\w+|\.)\s*(.*)", l).groups()
                if k == "T":
                    n, ti = re.match(r"(\d\.\d+) (.*)", r).groups(); w = dict(n=n, title=uzq(ti), maq=[], eslatma=[], formula=[], terms=[], raw=dict(D=[], A=[], M=[]), izoh=[], bir=[]); W[n] = w; continue
                if w is None: continue
                box = {"TAYANCH": w["terms"], "FORMULA": w["formula"], "ESLATMA": w["eslatma"], "MASHQ": w["maq"], "D": w["raw"]["D"], "A": w["raw"]["A"], "M": w["raw"]["M"], "OZI": w["bir"], "BIR": w["bir"]}.get(k)
                if k in ("OZI", "BIR"): w["birt"] = "O‘zini o‘zi baholash" if k == "OZI" else "Bir-birini baholash"
                continue
            if box is not None: box.append(l)
        for n, w in W.items():
            if int(n[0]) != b: continue
            no = 0; w["tasks"] = []
            w["izoh"] = [x for x in w["maq"] if x.strip() and not x.startswith("- ")]
            w["maq"] = [x[2:].strip().rstrip(";.") for x in w["maq"] if x.startswith("- ")]
            for d in "DAM":
                for q in parse_tasks(w["raw"][d], "W"):
                    no += 1; q["no"] = no; q["d"] = d; w["tasks"].append(q)
    return W


if __name__ == "__main__":
    B, T, U = book(); W = workbook()
    print(len(T), sum(len(t["tasks"]) for t in T), [len(b["naz"]) for b in B], len(U), sum(len(w["tasks"]) for w in W.values()), sum(max(1, len(q["b"])) for w in W.values() for q in w["tasks"]))
    for t in T:
        for q in t["tasks"]:
            bs = [x[0] for x in q["b"]] or [""]
            if set(q["ans"]) != set(bs): print("KITOB", t["n"], q["no"], bs, list(q["ans"]), q["a"][:60])
    for w in W.values():
        for q in w["tasks"]:
            bs = [x[0] for x in q["b"]] or [""]
            if set(q["ans"]) != set(bs): print("DAFTAR", w["n"], q["no"], bs, list(q["ans"]), q["a"][:60])
    for b in B:
        for q in b["naz"]:
            if not q["opts"] and set(q["ans"]) != set(x[0] for x in q["b"]): print("NAZ", b["n"], q["no"], [x[0] for x in q["b"]], list(q["ans"]))
