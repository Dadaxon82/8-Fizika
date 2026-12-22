"""gen/build.py yig'gan saytni yakuniy tuzatadi (bir marta):  python3 tools/tuzat.py [sayt papkasi]
gen/yechim.txt dagi 8 bosqichli yechimlar, gen/test_yangi.txt dagi savollar, formulalar va izohlarni uch tilda joylaydi.
Yechimdagi har bir hisob data-ans javobi bilan solishtiriladi; mos kelmasa, hech narsa yozilmaydi."""
import glob, json, math, os, re, shutil, sys
from bs4 import BeautifulSoup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "gen"))
from i18n import fnv, norm, inner  # noqa: E402
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "sayt")
LG = ("ru", "en")
RU = {"V": "В", "A": "А", "W": "Вт", "Ω": "Ом", "J": "Дж", "C": "Кл", "N": "Н", "F": "Ф", "T": "Тл", "m": "м", "s": "с", "g": "г", "l": "л", "h": "ч", "min": "мин", "mol": "моль", "%": "%", "°C": "°C"}
PR = {"k": ("к", 1e3), "M": ("М", 1e6), "m": ("м", 1e-3), "μ": ("мк", 1e-6), "n": ("н", 1e-9), "p": ("п", 1e-12), "c": ("с", 1e-2)}
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-"); SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
GR = {"Δ": r"\Delta ", "ρ": r"\rho ", "ε": r"\varepsilon ", "μ": r"\mu ", "η": r"\eta ", "π": r"\pi ", "α": r"\alpha ", "τ": r"\tau ", "δ": r"\delta "}
UN = r"(?:°C|%|[A-Za-zμΩ][A-Za-zμΩ°²³⁻¹·/()]*)"


def tok(u):
    """birlik bo'lagi → (ruscha, SI ko'paytuvchi)"""
    if u in RU: return RU[u], {"min": 60, "h": 3600, "g": 1e-3, "l": 1e-3}.get(u, 1)
    if u[0] in PR and u[1:] in RU: return PR[u[0]][0] + RU[u[1:]], PR[u[0]][1] * (1e-3 if u[1:] == "g" else 1)
    raise ValueError("birlik: " + u)


def birlik(u, ru=True):
    f, sg, out = 1.0, 1, ""
    for x in re.findall(r"°C|%|[A-Za-zμΩ]+|[²³]|⁻¹|[·/()]", u):
        if x in "·()": out += x; continue
        if x == "/": sg = -1; out += x; continue
        if x in ("²", "³", "⁻¹"): f *= last ** {"²": 1, "³": 2, "⁻¹": -2}[x]; out += x; continue
        r, k = tok(x); last = k ** sg; f *= last; out += r
    return out if ru else f


def groups(s, fn):
    """{a}/{b} larni topib, fn(a, b) ga almashtiradi"""
    while True:
        m = re.search(r"\}/\{", s)
        if not m: return s
        i = m.start(); d = 0; a = i
        while True:
            d += (s[a] == "}") - (s[a] == "{")
            if d == 0: break
            a -= 1
        b = m.end() - 1; d = 0; e = b
        while True:
            d += (s[e] == "{") - (s[e] == "}")
            if d == 0: break
            e += 1
        s = s[:a] + fn(s[a + 1:i], s[b + 1:e]) + s[e + 1:]


def mat(s, lang="uz"):
    s = s.replace("*", "").strip(); K = []

    def keep(t): K.append(t); return f"\x01{len(K) - 1}\x01"
    big = "}/{" in s
    s = groups(s, lambda a, b: keep(r"\frac") + "{" + a + "}{" + b + "}")
    s = re.sub(r"\|([^|]+)\|", lambda m: keep(r"\lvert ") + m[1] + keep(r"\rvert "), s)
    s = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", lambda m: keep(r"\,"), s)
    s = re.sub(r"(?<=[\d}⁰¹²³⁴⁵⁶⁷⁸⁹]) (%s)" % UN, lambda m: keep(r"\ \text{" + (birlik(m[1]) if lang == "ru" else m[1]).replace("%", r"\%") + "}"), s)
    s = re.sub(r"\x01 (?=\d)", lambda m: "\x01" + keep(r"\ "), s)
    s = re.sub(r"(?<=\d),(?=\d)", "." if lang == "en" else "{,}", s)
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+", lambda m: "^{" + m[0].translate(SUP) + "}", s)
    s = re.sub(r"[₀₁₂₃₄₅₆₇₈₉]+", lambda m: "_{" + m[0].translate(SUB) + "}", s)
    for a, b in {**GR, "Ω": r"\Omega ", "·": r"\cdot ", "%": r"\%", "°": r"^\circ "}.items(): s = s.replace(a, b)
    s = re.sub(r"= \?$", r"= \\,?", s)
    if big: s = re.sub(r"\((\x01\d+\x01\{[^()]*\})\)\^2", r"\\left(\1\\right)^2", s)
    while "\x01" in s: s = re.sub(r"\x01(\d+)\x01", lambda m: K[int(m[1])], s)
    return r"\(" + (r"\displaystyle " if big else "") + s + r"\)"


def uch(s):
    """matn yoki formula → (uz, ru, en)"""
    s = s.strip()
    if s.startswith("~") or "//" in s:
        v = [x.strip() for x in s.lstrip("~").split("//")]; assert len(v) == 3, s
        v = [re.sub(r"\$([^$]+)\$", lambda m: mat(m[1], g), x).replace("&", "&amp;").replace("<", "&lt;") for x, g in zip(v, ("uz",) + LG)]
        assert not re.search(r"[А-Яа-я]", v[0] + v[2]) and re.search(r"[А-Яа-я]|^[^a-zA-Z]*$|\\\(", v[1]), s
        return v
    return [mat(s, g) for g in ("uz",) + LG]


# ---------- hisobni tekshirish ----------
def son(s):
    """tomon → (qiymat, birlik) yoki None"""
    s = s.replace("*", "").strip(); m = re.search(r"(?<=[\d}⁰¹²³⁴⁵⁶⁷⁸⁹]) (%s)$" % UN, s); u = m[1] if m else ""
    s = s[:m.start()] if m else s
    s = groups(re.sub(r"(?<=\d) (?=\d{3})", "", s), lambda a, b: f"(({a})÷({b}))").replace("÷", "/")
    s = re.sub(r"\)(?=\\sqrt)|(?<=\d)(?=\\sqrt)", lambda m: m[0] + "*", s).replace("{,}", ".")
    s = re.sub(r"(?<=\d),(?=\d)", ".", s).replace("·", "*").replace("^", "**").replace(r"\sqrt", "sqrt").replace("{", "(").replace("}", ")")
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+", lambda m: f"**({m[0].translate(SUP)})", s)
    if re.search(r"[^\d.*/+()\- ]", s.replace("sqrt", "")) or not re.search(r"\d", s): return None
    return eval(s, {"sqrt": math.sqrt, "__builtins__": {}}), u


XATO = set()
near = lambda a, b, t=.012: abs(a - b) <= t * max(abs(a), abs(b)) + 1e-40


def tekshir(items, w):
    """har bir «a = b = c» zanjirini hisoblaydi, topilgan (qiymat, birlik) larni qaytaradi"""
    got = []
    for it in items:
        if it.startswith("~"): continue
        if re.search(r"\\(lt|gt)", it):
            v = [son(x) for x in re.split(r"\\(?:lt|gt)", it)]; o = re.findall(r"\\(lt|gt)", it)
            if not all((a[0] < b[0]) == (c == "lt") for a, b, c in zip(v, v[1:], o)): XATO.add((w, it))
            continue
        v = [x for x in (son(y) for y in it.split("=")) if x]
        for a, b in zip(v, v[1:]):
            fa, fb = (birlik(x[1], False) if x[1] else 1 for x in (a, b))
            if not ((near(a[0], b[0]) and (not a[1] or fa == fb)) or (a[1] and b[1] and near(a[0] * fa, b[0] * fb)) or (a[1] == "%" and near(a[0] / 100, b[0]))): XATO.add((w, it, a, b))
        got += v
    return got


def javob_bor(ans, got, w):
    for p in ans:
        if "v" not in p: continue
        u = {"ta": "", "marta": "", "so‘m": "", "so'm": "", "oy": "", "kun": "", "yil": "", "N·m²/C²": "", "kW·soat": "kW·h", "km/soat": "km/h"}.get(p["u"], p["u"])
        ok = any(near(v, p["v"], max(p.get("t") or 0, .006)) and (x == u or not x or not u) or (x and u and near(v * birlik(x, False), p["v"] * birlik(u, False), max(p.get("t") or 0, .006))) for v, x in got)
        if not ok: XATO.add((w, "javob topilmadi", str(p), str(got)))


# ---------- SI ----------
SI = [("mm²", "m²", -6), ("cm²", "m²", -4), ("mV", "V", -3), ("kV", "V", 3), ("MV", "V", 6), ("kΩ", "Ω", 3), ("kW", "W", 3), ("kJ", "J", 3), ("km", "m", 3), ("cm", "m", -2), ("mm", "m", -3), ("mg", "kg", -6), ("g", "kg", -3)]
SI += [(p + u, u, e) for u in "CAFNT" for p, e in (("m", -3), ("μ", -6), ("n", -9), ("p", -12))]
SI = {a: (b, 10.0 ** e) for a, b, e in SI} | {"min": ("s", 60), "h": ("s", 3600)}


def yoz(x):
    if 1e-3 <= abs(x) < 1e6:
        s = f"{x:.10f}".rstrip("0").rstrip(".") if x < 1e4 else f"{x:,.0f}".replace(",", " ")
        if len(s) <= 7: return s.replace(".", ",")
    m, e = f"{x:.6e}".split("e"); m = m.rstrip("0").rstrip(".").replace(".", ",")
    p = "10" + str(int(e)).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
    return p if m == "1" else f"{m}·{p}"


def si(it):
    """berilgan kattalik → (1-bosqich yozuvi, 3-bosqich yozuvi yoki None)"""
    if it.startswith("~") or "//" in it: return it, None
    p = it.split(" = ")
    if len(p) > 2 and son(p[-1]) and son(p[-2]): return " = ".join(p[:-1]), f"{p[0]} = {' = '.join(p[-2:])}"
    m = re.fullmatch(r"(.+) = ([+-]?)([\d ,·⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+) (\S+)", it)
    if m and m[4] in SI:
        b, k = SI[m[4]]; v = son(m[3])[0] * k
        return it, f"{it} = {m[2] if m[2] == '-' else ''}{yoz(v)} {b}"
    return it, None


HEAD = [("Berilganlar.", "Дано.", "Given."), ("Topish kerak.", "Найти.", "Find."), ("Birliklar.", "Единицы.", "Units."), ("Qonun yoki formula.", "Закон или формула.", "Law or formula."),
        ("Noma’lumni ifodalash.", "Выразим неизвестную величину.", "Rearrange for the unknown."), ("Qiymatlarni qo‘yish.", "Подстановка значений.", "Substitute the values."), None, ("Tekshirish.", "Проверка.", "Check.")]
YOQ = {2: ("Hamma kattaliklar mos birliklarda, o‘tkazish shart emas.", "Все величины в согласованных единицах, перевод не нужен.", "All quantities are in matching units, no conversion is needed."),
       4: ("Formulani o‘zgartirish shart emas.", "Преобразовывать формулу не нужно.", "The formula needs no rearranging.")}


def qosh(items, sep="; "): return [sep.join(x) for x in zip(*(uch(i) for i in items))]


def uch_li(n, items):
    t = qosh(items) if items else YOQ[n]
    return [f"<b>{h}</b> {x}" for h, x in zip(HEAD[n], t)]


def bol(s): return [x.strip() for x in s.split(";") if x.strip()]


def yechimlar():
    Y = {}
    for n, l in enumerate(open(os.path.join(ROOT, "gen", "yechim.txt"), encoding="utf-8"), 1):
        l = l.rstrip("\n")
        if not l or l[0] == "#": continue
        l = re.sub(r"\|(q₁|q₂|q|k - k₀)\|(?=[·}])", r"¦\1¦", l)
        p = [x.replace("¦", "|") for x in l.split("|")]
        if p[1] == "J": Y[p[0]] = None; continue
        assert len(p) == 7, (n, len(p), l)
        Y[p[0]] = [bol(x) for x in p[1:]]
    return Y


# ---------- sahifa ----------
class Sahifa:
    def __init__(self, f):
        self.f = f; self.nom = os.path.basename(f)[:-5]; self.s = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
        self.d = {}
        for g in LG:
            p = os.path.join(OUT, "i18n", f"{self.nom}.{g}.json"); self.d[g] = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}

    def qoy(self, el, v):
        """elementga uch tilli matn qo'yadi"""
        el.clear()
        for c in list(BeautifulSoup(v[0], "html.parser").contents): el.append(c)
        k = fnv(inner(el)); el["data-i"] = k
        if el.has_attr("data-v") or el.name in ("li", "p", "figcaption", "span"): el["data-v"] = "v" + fnv(k)
        for g, x in zip(LG, v[1:]):
            if x is not None: self.d[g][k] = norm(x)
        return el

    def yangi(self, tag, v, **a):
        e = self.s.new_tag(tag, attrs={k.rstrip("_"): x for k, x in a.items()}); return self.qoy(e, v)

    def ol(self, el): return [inner(el)] + [self.d[g].get(el["data-i"]) for g in LG]

    def alt(self, im, v):
        k = fnv(norm(v[0])); im["alt"] = v[0]; im["data-ia"] = f"alt:{k}"
        for g, x in zip(LG, v[1:]): self.d[g][k] = x

    def saqla(self):
        h = str(self.s)
        with open(self.f, "w", encoding="utf-8", newline="\n") as fh: fh.write(h)
        used = set(re.findall(r'data-i="([0-9a-f]{8})"', h)) | {k for m in re.findall(r'data-ia="([^"]*)"', h) for k in re.findall(r":([0-9a-f]{8})", m)}
        for g in LG:
            p = os.path.join(OUT, "i18n", f"{self.nom}.{g}.json")
            if os.path.exists(p):
                with open(p, "w", encoding="utf-8", newline="\n") as fh: json.dump({k: v for k, v in self.d[g].items() if k in used}, fh, ensure_ascii=False, indent=0); fh.write("\n")


def yechim_qoy(P, Y, hisob):
    for card in P.s.select(".mcard[data-id]"):
        for sub in card.select(".sub[data-ans]"):
            ol = sub.select_one("ol.steps8")
            if not ol: continue
            w = card["data-id"][3:] + (f"-{sub['data-b']}" if sub.get("data-b") else "")
            y = Y[w]; hisob.add(w); li = ol.find_all("li", recursive=False); det = ol.find_parent("details")
            if y is None:
                r = P.ol(li[6]); r = [re.sub(r"^<b>.*?</b>\s*", "", x) for x in r]
                P.qoy(det.summary, ("Javob va izoh", "Ответ и пояснение", "Answer and explanation")); ol.replace_with(P.yangi("div", r)); continue
            ber, top, frm, ifo, qoyish, tek = y
            got = tekshir(qoyish, w); tekshir(tek, w); tekshir([x for x in ber], w)
            javob_bor(json.loads(sub["data-ans"]), got, w)
            b1, b3 = [], []
            for x in ber:
                a, b = si(x); b1.append(a)
                if b: tekshir([b], w); b3.append(b)
            for i, it in enumerate((b1, top, b3, frm, ifo, qoyish)):
                for j in li[i].find_all(attrs={"data-i": True}): del j["data-i"]
                P.qoy(li[i], uch_li(i, it))
            if tek: P.qoy(li[7], uch_li(7, tek))
            # yordamlar ham shu ma'lumotdan
            h = sub.select("ol.hints > li")
            if len(h) == 3:
                a, b = qosh(b1), qosh(top)
                P.qoy(h[0], [f"{x} {p}. {y} {q}." for x, y, p, q in zip(("Berilgan:", "Дано:", "Given:"), ("Topish kerak:", "Найти:", "Find:"), a, b)])
                P.qoy(h[1], [f"{x} {p}" for x, p in zip(("Kerakli bog‘lanish:", "Нужная связь:", "The relation you need:"), qosh(frm + ifo))])
                q = [" = ".join(z[:2]) for z in (i.split(" = ") for i in qoyish) if len(z) > 2 or (len(z) == 2 and re.search(r"[·/+]|\d - ", z[1]) and not re.fullmatch(r"[\d ,·⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+( \S+)?", z[1]))]
                q = [i for i in q if len(i.split(" = ")) == 2 and not re.fullmatch(r"[+-]?[\d ,·⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+( \S+)?", i.split(" = ")[1])] if q else q
                P.qoy(h[2], [f"{x} {p}. {y}" for x, p, y in zip(("Sonlarni o‘rniga qo‘ying:", "Подставьте числа:", "Substitute the numbers:"), qosh(q), ("Hisoblashni o‘zingiz yakunlang.", "Вычисление завершите сами.", "Finish the calculation yourself."))] if q
                      else ("Ifodani hisoblang va natijani shart bilan solishtiring.", "Вычислите выражение и сравните результат с условием.", "Evaluate the expression and compare the result with the problem."))


def testlar():
    T = {}
    for l in open(os.path.join(ROOT, "gen", "test_yangi.txt"), encoding="utf-8"):
        if l.strip() and l[0] != "#":
            k, *p = re.split(r"\|", l.rstrip("\n")); assert len(p) == 6, (k, len(p)); t, n = k.split(); T.setdefault(t, {})[int(n)] = [uch("~" + x) for x in p]
    return T


def test_qoy(P, t):
    for n, (q, a, *w, izoh) in t.items():
        d = P.s.select("#test .q")[n - 1]; r = int(d["data-a"]); o = w[:r] + [a] + w[r:]
        assert "Qaysi atamaning" in d.p.get_text(), (P.nom, n)
        P.qoy(d.p, [f"{n}. {x}" for x in q])
        for i, (sp, x) in enumerate(zip(d.select("label > span"), o)): P.qoy(sp, [f"{'ABDE'[i]}) {y}" for y in x])
        P.qoy(d.select_one(".fb"), [f"{h}: <b>{'ABDE'[r]}</b>. {x}" for h, x in zip(("To‘g‘ri javob", "Правильный ответ", "Correct answer"), izoh)])


FORM = {"1-5": ["E_{ichki} = 0", "E = k{|q|}/{r^2}"], "2-6": ["R = ρ{l}/{S}", "I = {U}/{R}"], "2-10": ["R_{12} = {R₁·R₂}/{R₁ + R₂}", "R = R_{12} + R₃", "I = {U}/{R}"], "3-4": ["Q = I^2·R·t", "Q = c·m·(t₂ - t₁)"], "3-5": ["I = {P}/{U}"], "3-6": ["I = {U}/{R}"],
        "4-1": ["q = I·t", "N = {q}/{e}"], "4-5": ["m = ρ·S·h", "m = k·I·t"], "4-6": ["q = I·t", "A = q·U"], "4-8": ["U = E·d", "N = {I·t}/{e}"], "5-6": ["F = N·B·I·l"]}
RASM = {"w2_4b": ("Tok kuchining vaqt bo‘yicha o‘zgarishi: q = 2·10 + 4·5 + 1·15 = 55 C.", "Изменение силы тока со временем: q = 2·10 + 4·5 + 1·15 = 55 Кл.", "Current changing with time: q = 2·10 + 4·5 + 1·15 = 55 C."),
        "w3_2": ("Xonadon quvvatining kun davomida o‘zgarishi: chiziq ostidagi yuza sarflangan energiyaga teng.", "Изменение мощности в квартире за сутки: площадь под линией равна израсходованной энергии.", "Household power over a day: the area under the line equals the energy used."),
        "w3_3": ("Elektr dvigatelda energiya oqimi: 100 J dan 15 J issiqlikka, 10 J ishqalanishga ketadi.", "Поток энергии в электродвигателе: из 100 Дж 15 Дж уходит в тепло, 10 Дж на трение.", "Energy flow in an electric motor: of 100 J, 15 J becomes heat and 10 J is lost to friction."),
        "w5_8": ("Elektr qo‘ng‘iroq: tugma bosilganda elektromagnit yakorni tortadi, bolg‘acha kosachaga uriladi va kontakt uziladi.", "Электрический звонок: при нажатии кнопки электромагнит притягивает якорь, молоточек бьёт по чашечке, контакт размыкается.", "Electric bell: when the button is pressed the electromagnet pulls the armature, the hammer strikes the gong and the contact opens.")}
KATAK = {"g": ("Grafik chizish uchun katak qog‘oz", "Клетчатая бумага для построения графика", "Graph paper for plotting")}
ORTIQ = {"2-4": ["Kuchlanish"], "2-6": ["Elektr qarshilik", "Solishtirma qarshilik"], "2-12": ["Ekvivalent sxema"], "3-2": ["Tokning ishi"], "3-6": ["Joul–Lens qonuni", "Foydali ish koeffitsiyenti"],
         "4-8": ["Elektroliz", "Termoelektron emissiya", "Ionlashish", "Rekombinatsiya"], "5-9": ["Magnit induksiya", "Amper kuchi", "Lorens kuchi"]}


def formula_div(P, x):
    v = [m.replace(r"\(\displaystyle ", "$$").replace(r"\(", "$$").replace(r"\)", "$$").replace("_{ichki}", r"_{\text{" + n + "}}") for m, n in zip(uch(x), ("ichki", "внутр", "inside"))]
    return P.yangi("div", v, **{"class": "formula", "data-v": "v"})


def nazariya(P, t):
    n = P.s.find(id="nazariya")
    if t in FORM and P.nom.startswith("mavzu"):
        h = P.yangi("h3", ("Formula va birliklar", "Формулы и единицы", "Formulas and units")); a = n.select_one(".misol")
        els = [h] + [formula_div(P, x) for x in FORM[t]]
        for e in els: a.insert_before(e) if a else n.append(e)
    if t in FORM and P.nom.startswith("mashq"):
        u = P.s.select_one("#tushuncha > ul")
        for x in reversed(FORM[t]): u.insert_after(formula_div(P, x))
    if P.nom.startswith("mashq"):
        for b in ORTIQ.get(t, []):
            e = [x for x in P.s.select("#tushuncha li") if x.b and x.b.get_text() == b]; assert e, (P.nom, b); e[0].decompose()
    if t == "2-12":  # uchta kondensator uchun yozuv ikkita kondensatornikini takrorlaydi
        for e in P.s.select("#nazariya > .formula, #tushuncha > .formula"):
            if "C_{3}" in e.get_text(): e.decompose()
    for im in P.s.select('img[alt^="To‘ldirish uchun katak"]'):
        k = os.path.basename(im["src"])[:-5]; fig = im.find_parent("figure")
        if k == "w4_5": fig.decompose(); continue   # xatosi topiladigan sxema, nazariyada chalg'itadi
        if k in RASM and fig.find_parent(id="nazariya"):
            P.alt(im, RASM[k]); fig.append(P.yangi("figcaption", RASM[k]))
            if k == "w3_3": fig.find_next_sibling("p").insert_after(fig.extract())
        elif k[0] == "g": P.alt(im, KATAK["g"])
        else: raise AssertionError((P.nom, k))
    for c in P.s.select(".callout.warn"):
        v = P.ol(c)
        if len(re.findall(r"(?:^|\s)- (?=[A-ZОʻ‘’O])", v[0])) < 2: continue
        q = [re.split(r"\s- (?=[^\s\d])", x) for x in v]; assert len({len(x) for x in q}) == 1, (P.nom, [len(x) for x in q])
        del c["data-i"]; c.attrs.pop("data-v", None); c.clear()
        m = [re.fullmatch(r"(<b>.*?</b>)\s*(.*)", x[0]) for x in q]
        c.append(P.yangi("p", [f"{x[1]} {x[2]}:" for x in m])); u = P.s.new_tag("ul"); c.append(u)
        for z in list(zip(*q))[1:]: u.append(P.yangi("li", z))


# ---------- matndagi yozuv xatolari ----------
def yozuv(s):
    def f(m):
        x = m[0]
        x = re.sub(r"/((?:\d|\{[,.]\}|[.]|\\,)+\\cdot 10\^(?:\{[^}]*\}|\d))", r"/(\1)", x)
        x = re.sub(r"(?<=[\d}]) (\\mu C|\\Omega|mm|[VACJWNms])(?=\s*(?:\}|\\cdot|/))", lambda u: r"\ \text{" + {r"\mu C": "μC", r"\Omega": "Ω"}.get(u[1], u[1]) + "}", x)
        return re.sub(r"(?<=\d) (?=\\text\{)", r"\\ ", x)
    return re.sub(r"\\\(.*?\\\)|\$\$.*?\$\$", f, s, flags=re.S)


def yozuv_qoy(P):
    n = 0
    for e in P.s.find_all(attrs={"data-i": True}):
        a = inner(e)
        if "\\" not in a or yozuv(a) == a: continue
        v = P.ol(e); n += 1; v = [x and yozuv(x) for x in v]
        for g in (0,):  # RU da birliklar kirillcha
            v[1] = v[1] and re.sub(r"\\text\{(μC|Ω|mm|[VACJWNms])\}", lambda m: r"\text{" + birlik(m[1]) + "}", v[1])
        P.qoy(e, v)
    return n


def eski_nusxa(P):
    """avvalgi saytning arxiv/ nusxasiga havolalar olib tashlanadi (u git tarixida bor)"""
    if P.nom == "laboratoriya":
        s = P.s.find(id="simulyatorlar"); P.qoy(s.p, ("Taqvim-mavzu rejadagi har bir darsning interaktiv sahifasi bor: <a href=\"reja.html\">73 ta interaktiv darsni ochish</a>. Ularning ayrimlari tashqi xizmatlardan foydalanadi va internetni talab qiladi.",
            "У каждого урока календарного плана есть интерактивная страница: <a href=\"reja.html\">открыть 73 интерактивных урока</a>. Некоторые из них используют внешние сервисы и требуют интернет.",
            "Every lesson of the calendar plan has an interactive page: <a href=\"reja.html\">open the 73 interactive lessons</a>. Some of them use external services and need the internet."))
        v = ("Interaktiv darslar", "Интерактивные уроки", "Interactive lessons"); P.qoy(s.h2, [f'<span class="num">{s.h2.span.get_text()}</span>{x}' for x in v]); P.qoy(P.s.select_one('.toc a[href="#simulyatorlar"]').parent, [f'<a href="#simulyatorlar">{x}</a>' for x in v])
    if P.nom == "moslik":
        for r in P.s.select("#moslik tr"): r.find_all(["td", "th"])[2].decompose()
    if P.nom == "minnatdorlik":
        for li in P.s.select("#manbalar li"):
            if "arxiv sahifalari" in li.get_text(): v = P.ol(li); P.qoy(li, [re.sub(r"arxiv sahifalari, |архивные страницы, |страницы архива, |archived pages, |archive pages, ", "", x) for x in v]); assert "рхив" not in P.ol(li)[1] and "rchiv" not in P.ol(li)[2], v


def main():
    fs = sorted(glob.glob(os.path.join(OUT, "*.html")))
    if "[Jami]" not in open(os.path.join(OUT, "masalalar.html"), encoding="utf-8").read(): sys.exit("Sayt allaqachon tuzatilgan.")
    Y, T, hisob, pages, z = yechimlar(), testlar(), set(), [], 0
    for f in fs:
        P = Sahifa(f)
        if not P.s.find(attrs={"data-i": True}): continue
        for e in P.s.find_all("p"):
            if e.get_text(strip=True) == "[Jami]": e.decompose()
        yechim_qoy(P, Y, hisob); eski_nusxa(P); m = re.fullmatch(r"(?:mavzu|mashq)-(\d-\d+)", P.nom)
        if m:
            nazariya(P, m[1])
            if P.nom.startswith("mavzu") and m[1] in T: test_qoy(P, T[m[1]])
        z += yozuv_qoy(P); pages.append(P)
    assert hisob == set(Y), ("yechim ishlatilmadi", set(Y) ^ hisob)
    if XATO: sys.exit("\n".join(map(str, sorted(XATO, key=str))))
    for P in pages: P.saqla()
    for f in fs:  # manzili o'zgargan sahifalar yo'naltirgichi va kesh versiyasi
        h = open(f, encoding="utf-8").read(); n = re.sub(r' · <a href="arxiv/[^"]*">[^<]*</a>', "", h).replace("?v=1", "?v=2")
        assert "arxiv/" not in n, f
        if n != h: open(f, "w", encoding="utf-8", newline="\n").write(n)
    shutil.rmtree(os.path.join(OUT, "arxiv"), ignore_errors=True)
    for d in ("css", "js"):
        if os.path.isdir(os.path.join(ROOT, d)): shutil.copytree(os.path.join(ROOT, d), os.path.join(OUT, d), dirs_exist_ok=True)
    for g, k in (("uz", 0), ("ru", 1), ("en", 2)):
        p = os.path.join(OUT, "i18n", f"ui.{g}.json"); d = json.load(open(p, encoding="utf-8"))
        for l in open(os.path.join(ROOT, "i18n", "src", "ui.tsv"), encoding="utf-8"):
            r = l.rstrip("\n").split("\t")
            if len(r) == 3: d.setdefault(fnv(r[0]), r[k])
        with open(p, "w", encoding="utf-8", newline="\n") as fh: json.dump(d, fh, ensure_ascii=False, indent=0); fh.write("\n")
    # 404: sarlavha va pastki qism tarjimasi bosh sahifadan olinadi (matnining o'zi uch tilda yozilgan)
    I = open(os.path.join(OUT, "index.html"), encoding="utf-8").read(); f4 = os.path.join(OUT, "404.html"); h = open(f4, encoding="utf-8").read(); K = ""
    for tg in ("header", "footer"):
        rx = re.compile(rf"<{tg}\b.*?</{tg}>", re.S); y = rx.search(I)[0]; K += y; h, n = rx.subn(lambda m: y, h, count=1); assert n == 1, tg
    open(f4, "w", encoding="utf-8", newline="\n").write(h)
    for g in ("ru", "en"):
        d = json.load(open(os.path.join(OUT, "i18n", f"index.{g}.json"), encoding="utf-8"))
        json.dump({k: d[k] for k in sorted(set(re.findall(r"\b[0-9a-f]{8}\b", K))) if k in d}, open(os.path.join(OUT, "i18n", f"404.{g}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"{len(Y)} yechim, {sum(map(len, T.values()))} savol, {z} yozuv tuzatildi; {len(pages)} sahifa")


if __name__ == "__main__": main()
