"""Uch tilli matn qatlami (UZ / RU / EN).

Generator har sahifani o'zbekcha yaratadi; bu modul tayyor HTML dagi tarjima birliklarini (matnli bloklar va
matnli atributlar) topib, ularga barqaror kalit beradi:
    <p data-i="k1a2b3c4">…</p>              — ichki HTML tarjima qilinadi
    <input data-ia="placeholder:k…">         — atributlar tarjima qilinadi
Kalit = FNV-1a (32 bit) xeshi o'zbekcha matndan. Tarjimalar «tarjima xotirasi»da (i18n/src/*.tm.json) saqlanadi:
    {"k1a2b3c4": {"uz": "…", "ru": "…", "en": "…"}}
Natija: i18n/<sahifa>.{uz,ru,en}.json — uch faylda kalitlar bir xil (tarjimasi yo'q kalit o'zbekcha qoldiriladi va
hisobotda «tarjima qilinmagan» deb sanaladi).

Ovoz bloklari: o'qiladigan matnli bloklarga data-v="v…" qo'yiladi; voice/<sahifa>.json — o'qish tartibidagi bloklar
ro'yxati (tools/ovoz.py shu ro'yxatdan har til uchun ovoz matnini va MP3 ni yaratadi).
"""
import json, os, re, glob
from bs4 import BeautifulSoup, NavigableString, Comment, Doctype

LANGS = ("uz", "ru", "en")
INLINE = {"b", "i", "em", "strong", "span", "a", "sub", "sup", "code", "br", "s", "small", "abbr", "kbd", "mark", "u", "q", "wbr", "img"}
SKIP = {"script", "style", "svg", "math", "pre", "textarea", "select", "noscript", "template", "iframe", "canvas"}
ATTRS = ("aria-label", "title", "placeholder", "alt", "data-txe", "data-why", "data-title")
META = ("description", "og:title", "og:description")
# ovoz o'qimaydigan joylar (navigatsiya, tugmalar, yorliqlar, mundarija…)
NOVOICE = ("header", "footer", "nav", "button", "summary", ".crumbs", ".chips", ".toc", ".pager", ".mh", ".step-nav", ".steps7",
           ".v3", ".ans-row", ".lab-modes", ".mfilter", ".mcount", ".eyebrow", ".hero-tools", ".m3d-bar", ".rid", ".badge", ".skip-link",
           ".prompt-box", ".novoice", "label.lbl", ".tw.lt", "select", "svg", ".m3d-go", ".quiz .actions", ".quiz-result", "a.btn")


def fnv(s):
    h = 0x811C9DC5
    for b in s.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return f"{h:08x}"


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def _text(el):
    return el.get_text("") if hasattr(el, "get_text") else str(el)


def has_words(s):
    """Tarjima talab qiladigan so'z bormi (formula ichidagi \\text{...} ham hisobga olinadi)."""
    out = re.sub(r"\\\(.*?\\\)|\$\$.*?\$\$", " ", s, flags=re.S)
    txt = re.findall(r"\\text\{([^}]*)\}", s)
    words = re.findall(r"[^\W\d_]{2,}", out + " " + " ".join(txt))
    return any(not re.fullmatch(r"(?!BOB)[A-Z]{1,3}\d*", w) for w in words)


def is_neutral(html):
    """Faqat son, formula yoki identifikatordan iborat — uch tilda bir xil (tarjima shart emas)."""
    t = re.sub(r"<[^>]+>", " ", html)
    if re.fullmatch(r"[\sA-Z0-9\-–—·.,:;/()+=×%°#№]*", re.sub(r"\\\(.*?\\\)|\$\$.*?\$\$", "", t, flags=re.S)) and not re.search(r"\\text\{[^}]*[^\W\d_]{2,}", t) and not re.search(r"[A-Z]{4,}|BOB", t):
        return True
    return not has_words(t)


def _inline_only(el):
    for d in el.descendants:
        if isinstance(d, NavigableString):
            continue
        if d.name not in INLINE:
            return False
        if d.get("translate") == "no" or "notranslate" in (d.get("class") or []):
            return False
    return True


def _skip(el):
    for a in [el] + list(el.parents):
        if getattr(a, "name", None) in SKIP:
            return True
        if getattr(a, "get", None) and (a.get("translate") == "no" or "notranslate" in (a.get("class") or [])):
            return True
    return False


def inner(el):
    return norm("".join(str(c) for c in el.contents))


class Page:
    def __init__(self, name, html):
        self.name = name
        self.soup = BeautifulSoup(html, "html.parser")
        self.units = {}      # kalit -> o'zbekcha matn (tartibda)
        self.neutral = set()  # tarjima shart bo'lmagan kalitlar
        self.voice = []      # [{"id", "k": [kalitlar], "f": formula?}]

    def _add(self, txt):
        k = fnv(txt)
        old = self.units.get(k)
        assert old is None or old == txt, ("kalit to'qnashuvi", k, old, txt)
        self.units[k] = txt
        if is_neutral(txt):
            self.neutral.add(k)
        return k

    def mark(self):
        s = self.soup
        # <title> va meta
        if s.title and s.title.string:
            s.title["data-i"] = self._add(norm(s.title.string))
        for m in s.find_all("meta"):
            nm = m.get("name") or m.get("property")
            if nm in META and m.get("content"):
                m["data-ia"] = f"content:{self._add(norm(m['content']))}"
        body = s.body or s
        self._walk(body)
        for el in body.find_all(True):
            if any(getattr(a, "name", None) in ("script", "style", "svg", "math", "template", "pre") for a in el.parents) or el.get("translate") == "no":
                continue
            pairs = []
            for a in ATTRS:
                v = el.get(a)
                if v and has_words(v):
                    pairs.append(f"{a}:{self._add(norm(v))}")
            if el.name == "option" and not el.get("data-i") and norm(el.get_text()) and has_words(el.get_text()):
                el["data-i"] = self._add(inner(el))
            if pairs:
                el["data-ia"] = " ".join(([el["data-ia"]] if el.get("data-ia") else []) + pairs)
        self._voice()
        return self

    def _walk(self, el):
        for c in list(el.children):
            if isinstance(c, (NavigableString, Comment, Doctype)):
                continue
            if c.name == "pre" and c.find_parent(class_="prompt-box") is not None:  # nusxalanadigan SI so‘rovi ham tarjima qilinadi
                c["data-i"] = self._add(inner(c))
                continue
            if c.name == "svg":  # rasm yorliqlari ham tarjima qilinadi
                for tx in c.find_all("text"):
                    if has_words(tx.get_text()):
                        tx["data-i"] = self._add(inner(tx))
                continue
            if c.name in SKIP:
                continue
            if c.get("translate") == "no" or "notranslate" in (c.get("class") or []):
                continue
            txt = inner(c)
            direct = "".join(x for x in c.children if isinstance(x, NavigableString) and not isinstance(x, Comment))
            group = len([x for x in c.children if not isinstance(x, NavigableString)]) >= 2 and not re.sub(r"[\s/·|—–-]", "", direct)
            if txt and _inline_only(c) and not group and re.search(r"[^\W\d_]|\\\(", re.sub(r"<[^>]+>", "", txt)):
                c["data-i"] = self._add(txt)
            else:
                self._walk(c)

    def _voice(self):
        main = self.soup.find("main") or self.soup.find(id="voice-root")
        if not main:
            return
        nov = set()
        for sel in NOVOICE:
            for e in main.select(sel):
                nov.add(id(e))
        seen_tr = set()
        for el in main.find_all(attrs={"data-i": True}):
            if any(id(a) in nov for a in [el] + list(el.parents)):
                continue
            blk = el
            tr = el.find_parent("tr")
            if tr is not None:
                if id(tr) in seen_tr:
                    continue
                seen_tr.add(id(tr))
                blk = tr
                keys = [c["data-i"] for c in tr.find_all(attrs={"data-i": True})]
            else:
                keys = [el["data-i"]]
            txt = " ".join(self.units[k] for k in keys)
            if not re.search(r"[^\W\d_]", re.sub(r"<[^>]+>", "", txt)):
                continue
            vid = "v" + fnv("|".join(keys))
            blk["data-v"] = vid
            f = bool(re.fullmatch(r"\s*(\\\(.*?\\\)\s*)+", re.sub(r"<[^>]+>", "", self.units[keys[0]]), flags=re.S)) or "formula" in (blk.get("class") or [])
            self.voice.append({"id": vid, "k": keys, "f": f, "h": blk.name in ("h1", "h2", "h3", "h4")})

    def html(self):
        return str(self.soup)


# ---------------- Tarjima xotirasi ----------------
class TM:
    def __init__(self, root):
        self.root = root
        self.d = {}
        self.src = {}
        for f in sorted(glob.glob(os.path.join(root, "i18n", "src", "*.tm.json"))):
            with open(f, encoding="utf-8") as fh:
                for k, v in json.load(fh).items():
                    if k.startswith("_"):
                        continue
                    assert k not in self.d or self.d[k] == v, ("TM da takror kalit", k, f)
                    self.d[k] = v
                    self.src[k] = os.path.basename(f)
        self.used, self.stale = set(), {}
        from tarjima import Lugat
        self.lug = Lugat(root)

    def get(self, k, uz, lang):
        e = self.d.get(k)
        if e is None:
            return self.lug.get(uz, lang)
        self.used.add(k)
        if norm(e.get("uz", uz)) != norm(uz):
            self.stale[k] = (e.get("uz"), uz)
            return None
        return e.get(lang)


def emit(root, pages, tm, full_pages=()):
    """i18n/<sahifa>.{uz,ru,en}.json, voice/<sahifa>.json va qamrov hisobotini yozadi."""
    os.makedirs(os.path.join(root, "i18n"), exist_ok=True)
    os.makedirs(os.path.join(root, "voice"), exist_ok=True)
    report, todo = {}, {}
    for p in pages:
        base = p.name[:-5]
        miss = {"ru": 0, "en": 0}
        for lang in LANGS:
            out = {}
            for k, uz in p.units.items():
                if lang == "uz":
                    out[k] = uz; continue
                v = tm.get(k, uz, lang)
                if v is None:
                    miss[lang] += 1
                    if p.name in full_pages:
                        todo.setdefault(p.name, {})[k] = {"uz": uz}
                    continue
                out[k] = v
            with open(os.path.join(root, "i18n", f"{base}.{lang}.json"), "w", encoding="utf-8", newline="\n") as fh:
                json.dump(out, fh, ensure_ascii=False, indent=0, sort_keys=False)
                fh.write("\n")
        if p.voice:
            with open(os.path.join(root, "voice", f"{base}.json"), "w", encoding="utf-8", newline="\n") as fh:
                json.dump(p.voice, fh, ensure_ascii=False, indent=0)
                fh.write("\n")
        report[p.name] = dict(n=len(p.units), ru=len(p.units) - miss["ru"], en=len(p.units) - miss["en"], voice=len(p.voice))
    with open(os.path.join(root, "i18n", "src", "_todo.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(todo, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(root, "i18n", "qamrov.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(dict(pages=report, stale=sorted(tm.stale)), fh, ensure_ascii=False, indent=0)
        fh.write("\n")
    return report, todo


def emit_ui(root):
    """i18n/src/ui.tsv (uz <TAB> ru <TAB> en) → i18n/ui.{uz,ru,en}.json; kalit = fnv(uz)."""
    from tarjima import Lugat
    out = {l: {} for l in LANGS}
    for f, uz, ru, en in Lugat(root).rows:   # sahifa skriptlariga kerakli lug'atlar: ui*.tsv/txt va mavzu nomlari
        if f.startswith(("ui", "mavzular", "umumiy")) and not uz.startswith("<") :
            for l, v in zip(LANGS, (uz, ru, en)):
                out[l][fnv(uz)] = v
    for f, uz, ru, en in Lugat(root).rows:
        if f.startswith("ui"):
            for l, v in zip(LANGS, (uz, ru, en)):
                out[l][fnv(uz)] = v
    for l in LANGS:
        with open(os.path.join(root, "i18n", f"ui.{l}.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(out[l], fh, ensure_ascii=False, indent=0)
            fh.write("\n")
    return len(out["uz"])
