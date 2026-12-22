"""Tarjima lug'atlari: aniq matn, sonli qolip ({#}) va ichki matnli qolip ({*}).

i18n/src/*.txt — har qatorda «o'zbekcha|русский|English» (matnda | bo'lsa, ajratuvchi ¦). # — izoh.
Qolipdagi {*} ichidagi matn alohida tarjima qilinadi; biror bo'lagi topilmasa, butun birlik tarjima qilinmagan hisoblanadi.
"""
import glob, json, os, re
from i18n import is_neutral, norm

NUM = r"[-−]?\d{1,3}(?:[  ]\d{3})+(?:[.,]\d+)?|[-−]?\d+(?:[.,]\d+)?"
RUU = {"V": "В", "kV": "кВ", "mV": "мВ", "A": "А", "mA": "мА", "μA": "мкА", "W": "Вт", "kW": "кВт", "MW": "МВт", "Ω": "Ом", "kΩ": "кОм", "J": "Дж", "kJ": "кДж", "MJ": "МДж",
       "C": "Кл", "mC": "мКл", "μC": "мкКл", "nC": "нКл", "N": "Н", "mN": "мН", "μN": "мкН", "F": "Ф", "μF": "мкФ", "nF": "нФ", "pF": "пФ", "T": "Тл", "mT": "мТл", "μT": "мкТл",
       "m": "м", "cm": "см", "mm": "мм", "km": "км", "dm": "дм", "μm": "мкм", "nm": "нм", "s": "с", "min": "мин", "h": "ч", "kg": "кг", "g": "г", "mg": "мг", "t": "т", "l": "л", "ml": "мл", "mol": "моль", "Pa": "Па",
       "kW·h": "кВт·ч", "kW·soat": "кВт·ч", "soat": "ч", "minut": "мин", "%": "%", "°C": "°C", "e": "e", "ta": "шт.", "marta": "раза", "N·m": "Н·м", "eV": "эВ", "Mm": "Мм"}
UR = "|".join(sorted(map(re.escape, RUU), key=len, reverse=True))
UTOK = r"(?:%s)[²³]?" % UR
UEXP = r"\(?%s(?:[·/]\(?%s\)?)*\)?" % (UTOK, UTOK)


def uconv(u):
    return re.sub(UTOK, lambda m: RUU[re.sub(r"[²³]$", "", m[0])] + (m[0][-1] if m[0][-1] in "²³" else ""), u)


def neutral(s, lang):
    """So'zsiz bo'lak: EN da o'nli nuqta, RU da birlik belgilari."""
    if lang == "en":
        s = re.sub(r"(?<=\d)(?:,|\{,\})(?=\d)", ".", s)
        s = re.sub(r"(?<=[\d)]) ta\b", "", s)
        s = re.sub(r"(?<=[\d)] )marta\b", "times", s)
        return re.sub(r"(?<=\d )(?:kW·soat|soat|minut)\b", lambda m: {"kW·soat": "kW·h", "soat": "h", "minut": "min"}[m[0]], s)
    s = re.sub(r"(?<=\d)([  ]|\\ )(%s)(?![\w·/])" % UEXP, lambda m: m[1] + uconv(m[2]), s)
    s = re.sub(r"(\\\) )(%s)(?![\w·/])" % UEXP, lambda m: m[1] + uconv(m[2]), s)
    return re.sub(r"\\text\{([^{}]*)\}", lambda m: "\\text{" + (uconv(m[1]) if re.fullmatch(r"\s*" + UEXP + r"\s*", m[1]) else m[1]) + "}", s)


def birlikli(s):
    """Faqat son, birlik, belgi va formuladan iborat matn (masalan, «6 V; 30 mA» yoki «1 mA = \\(10^{-3}\\) A.»)."""
    t = re.sub(r"\\\(.*?\\\)|\$\$.*?\$\$", lambda m: " ".join(re.findall(r"\\text\{([^}]*)\}", m[0])), s, flags=re.S)
    t = re.sub(r"<[^>]+>|&\w+;", " ", t)
    t = re.sub(r"(?<![\w·/])%s(?![\w·/])" % UEXP, " ", t)
    return not re.search(r"[^\W\d_]{2,}", t)


UZTEXT = re.compile(r"\\text\{([^{}]*)\}")


def niqob(s):
    """Formula va atributli teglarni {1}, {2} … ga almashtiradi; formula ichida o'zbekcha so'z bo'lsa, u ochiq qoladi."""
    L = []

    def f(m):
        if any(not re.fullmatch(r"[\s\d.,]*(?:%s)?[\s.,]*" % UEXP, x) for x in UZTEXT.findall(m[0])):
            return m[0]
        L.append(m[0])
        return "{%d}" % len(L)
    return re.sub(r'<span class="fx">[^<]*</span>|<[a-z]+ [^>]*>|\\\(.*?\\\)|\$\$.*?\$\$', f, s, flags=re.S), L


class Lugat:
    def __init__(self, root):
        self.exact, self.pats, self.rows, self.miss = {}, [], [], {}
        self.xato, self.son = [], []   # i18n/matn tekshiruvi
        src = os.path.join(root, "i18n", "src")
        files = [os.path.join(src, "ui.tsv")] + sorted(glob.glob(os.path.join(src, "*.txt")))
        for f in files:
            for n, l in enumerate(open(f, encoding="utf-8"), 1):
                l = l.rstrip("\n")
                if not l.strip() or l.startswith("#"):
                    continue
                p = l.split("\t" if f.endswith(".tsv") else "¦" if "¦" in l else "|")
                assert len(p) == 3, (os.path.basename(f), n, len(p), l[:80])
                u = p[0]
                if u in self.exact:
                    continue
                ph = re.findall(r"\{([#*@])\}", u)
                for v in p[1:]:
                    num = re.findall(r"\{(\d)\}", v)
                    assert (num and all(1 <= int(i) <= len(ph) for i in num)) or len(re.findall(r"\{[#*@]\}", v)) == len(ph), ("o'rinbosar", os.path.basename(f), n, l[:80])
                self.exact[u] = (p[1], p[2])
                self.rows.append((os.path.basename(f), *p))
                if "{*}" in u or "{@}" in u:
                    parts = re.split(r"(\{[#*@]\})", u)
                    rx = "".join("(" + NUM + ")" if x == "{#}" else r"([\s\S]+?)" if x == "{*}" else r'([^"<>]+?)' if x == "{@}" else re.escape(x) for x in parts)
                    self.pats.append((re.compile("^" + rx + "$"), ph, p[1], p[2], len(u)))
        self._reja(root)
        self._matn(root)
        self.pats.sort(key=lambda t: -t[4])
        self.cache = {}

    def _reja(self, root):
        """i18n/reja/bN.txt — mavzu savoli, maqsadlari va reja bandlari: gen/mazmun/bN.txt bilan satrma-satr mos («ru|en»)."""
        import parse as P
        from bs4 import BeautifulSoup
        I = lambda x: norm(str(BeautifulSoup(P.inline(x), "html.parser")))
        for f in sorted(glob.glob(os.path.join(root, "i18n", "reja", "b*.txt"))):
            uz, n = {}, None
            for l in open(os.path.join(root, "gen", "mazmun", os.path.basename(f)), encoding="utf-8"):
                l = l.rstrip("\n")
                if l.startswith("@"):
                    n = l[1:].split()[0]; uz[n] = []
                elif l[:2] in ("S ", "N ", "R ", "q ", "t ", "b ", "k ", "e ", "x "):
                    uz[n].append(l[2:].split(" @")[0] if l[0] == "R" else l[2:])
            tr, n = {}, None
            for l in open(f, encoding="utf-8"):
                l = l.rstrip("\n")
                if l.startswith("#"):
                    n = l[1:].strip(); tr[n] = []
                elif l.strip():
                    tr[n].append(l)
            for n, L in tr.items():
                if L[0].startswith("="):
                    continue
                assert len(L) == len(uz[n]), ("reja satrlari mos emas", n, len(L), len(uz[n]))
                for u, l in zip(uz[n], L):
                    a = l.split("|")
                    assert len(a) == 2, ("ru|en kerak", n, l[:80])
                    U = [x.strip().rstrip("*") if i else x.strip() for i, x in enumerate(u.split(" // "))]
                    R, E = ([x.strip() for x in y.split(" // ")] for y in a)
                    assert len(R) == len(E) and len(R) in (1, len(U)), ("bo'laklar soni", n, l[:80])
                    for x, r, e in zip(U, R, E):
                        if r != "_":
                            v = tuple(neutral(I(y), g) for y, g in ((r, "ru"), (e, "en")))
                            self.exact.setdefault(I(x), v)

    def _matn(self, root):
        """i18n/matn/<nom>.uz (bo'laklar) va <nom>.tr («raqam ru|en»)."""
        for f in sorted(glob.glob(os.path.join(root, "i18n", "matn", "*.tr*"))):
            uz = json.load(open(re.sub(r"\.tr.*$", ".uz", f), encoding="utf-8"))
            for l in open(f, encoding="utf-8"):
                l = l.rstrip("\n")
                if not l.strip():
                    continue
                k, _, t = l.partition(" ")
                a = t.split("¦" if "¦" in t else "|")
                u = uz[int(k) - 1]
                w = os.path.basename(f) + ":" + k
                if len(a) != 2:
                    self.xato.append((w, "ru|en emas", t[:80])); continue
                M, F = niqob(u)
                ok = True
                v = []
                for x, g in zip(a, ("ru", "en")):
                    if sorted(re.findall(r"\{\d+\}", x)) != sorted(re.findall(r"\{\d+\}", M)) and sorted(set(re.findall(r"\{\d+\}", x))) != ["{%d}" % (i + 1) for i in range(len(F))][:0] + sorted("{%d}" % (i + 1) for i in range(len(F))):
                        self.xato.append((w, g + " o'rinbosar", M[:60], x[:60])); ok = False
                    if sorted(re.findall(r"</?[a-z]+", x)) != sorted(re.findall(r"</?[a-z]+", M)):
                        self.xato.append((w, g + " teg", M[:60], x[:60])); ok = False
                    if ok:
                        v.append(re.sub(r"\{(\d+)\}", lambda m: neutral(F[int(m[1]) - 1], g) if int(m[1]) <= len(F) else m[0], x.strip().replace("⏎", "\n")))
                    n1, n2 = (sorted(re.findall(r"\d+", re.sub(r"\{\d+\}", "", y))) for y in (M, x))
                    if n1 != n2:
                        self.son.append((w, g, M[:110], x[:110]))
                if ok:
                    self.exact.setdefault(u, tuple(v))

    def _fill(self, tr, caps, kinds, li):
        i = [0]
        bad = [False]

        def val(m):
            n = int(m[1]) - 1 if m[1] else i[0]
            i[0] += 1
            if kinds[n] == "@":   # manzil yoki sinf nomi: aynan ko'chadi
                return caps[n]
            if kinds[n] == "#":
                return neutral(caps[n], ("ru", "en")[li])
            r = self.get(caps[n], ("ru", "en")[li])
            if r is None:
                bad[0] = True
                return ""
            return r
        out = re.sub(r"\{(\d)\}|\{[#*@]\}", lambda m: val(m), tr)
        return None if bad[0] else out

    def get(self, uz, lang):
        key = (uz, lang)
        if key not in self.cache:
            self.cache[key] = self._get(uz, lang)
        return self.cache[key]

    def _get(self, uz, lang):
        li = 0 if lang == "ru" else 1
        e = self.exact.get(uz)
        if e:
            return e[li]
        nums = []
        s2 = re.sub(NUM, lambda m: (nums.append(m[0]), "{#}")[1], uz)
        e = self.exact.get(s2)
        if e and nums:
            return self._fill(e[li], nums, ["#"] * len(nums), li)
        if is_neutral(uz) or not re.search(r"[^\W\d_]", re.sub(r"<[^>]+>", "", uz)) or re.fullmatch(r"(?:%s)? ?%s" % (NUM, UEXP), uz):
            return uconv(uz) if lang == "ru" and re.fullmatch(UEXP, uz) else neutral(uz, lang)
        if birlikli(uz) and not re.fullmatch(r"%s(?:, %s)+\.?" % (UEXP, UEXP), uz):
            return neutral(uz, lang)
        if uz.endswith(".") and len(uz) > 4 and not uz.endswith(".."):
            v = self.get(uz[:-1], lang)
            if v is not None:
                return v + "."
        if ", " in uz and not re.search(r"[.!?]", uz):   # vergulli ro'yxat: hamma bo'lagi ma'lum bo'lsa
            v = [self.get(x, lang) for x in uz.split(", ")]
            if None not in v:
                return ", ".join(v)
        for rx, kinds, r, en, _ in self.pats:
            m = rx.match(uz)
            if m and all(g != uz for g in m.groups()):
                v = self._fill((r, en)[li], m.groups(), kinds, li)
                if v is not None:
                    return v
        return None

    def atoms(self, uz, out, w=1):
        """Tarjimasi yo'q birlikning eng kichik tarjima qilinmagan bo'laklarini yig'adi."""
        if self.get(uz, "ru") is not None:
            return
        for rx, kinds, r, en, _ in self.pats:
            m = rx.match(uz)
            if m and all(g != uz for g in m.groups()):
                for k, g in zip(kinds, m.groups()):
                    if k == "*":
                        self.atoms(g, out, w)
                return
        out[uz] = out.get(uz, 0) + w
