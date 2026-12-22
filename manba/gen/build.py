"""Fizika 8 elektron darsligini yig'adi:  python3 gen/build.py   (natija: sayt/)
Bitta manba (bank.py + mazmun/*.txt + lablar.py + sahna.json) → mavzu, mashq, bank, laboratoriya sahifalari va CSV jadvallar."""
import csv, json, os, re, shutil, sys, zlib, html as _h
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "sayt"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse as P, common, bank as BK, mazmun as MZ, lablar, i18n
from common import head, header, footer, hero, sec, doc, ul, table, card_link, esc, SPEAKER, AUTHOR_FULL, V as VER, HEAD_JS, SITE
I = P.inline; TOPICS, BOBLAR, BANK, DAFTAR = BK.TOPICS, BK.BOBLAR, BK.BANK, BK.DAFTAR
SAHNA = json.load(open(os.path.join(ROOT, "gen", "sahna.json"), encoding="utf-8"))
PAGES = {}
BPAGE = {1: (5, 15), 2: (16, 31), 3: (32, 41), 4: (42, 51), 5: (52, 61)}
BIZOH = {1: "Jismlar nima uchun elektrlanadi, zaryadlar qanday ta’sirlashadi va chaqmoqdan qanday saqlanish kerak.", 2: "Tok, kuchlanish, qarshilik va Om qonuni; zanjirlarni yig‘ish, o‘lchash va hisoblash.",
         3: "Tok bajargan ish, asbob quvvati, elektr to‘lovi va xonadondagi xavfsizlik.", 4: "Metall, eritma, vakuum va gazda tokni qaysi zarralar tashishi va buning qo‘llanilishi.", 5: "Magnitlar, tokning magnit maydoni, elektromagnit, rele va dvigatelning ishlashi."}
DARAJA = {"asos": "Asosiy bilim", "orta": "Amaliy", "yuqori": "Murakkab"}
TUR = {"hisob": "Hisoblash", "test": "Test", "tanlov": "Tanlov", "jadval": "Jadval", "grafik": "Grafik va sxema", "izoh": "Izoh va dalil"}
SRC = {"K": "Darslik", "N": "Bob nazorati", "U": "Umumiy test", "W": "Mashq daftari"}
STEP7 = ["Qiziqtir", "Taxmin qil", "Bajar", "Kuzat", "Tushuntir", "Xatoni tekshir", "Yangi vaziyatda qo‘lla"]
LIC = "CC BY-NC-SA 4.0"
strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\\\(|\\\)|\$\$", "", s)).strip()
plain = lambda s: strip(re.sub(r"\\\((.*?)\\\)", lambda m: re.sub(r"\\text\{([^}]*)\}|\\[a-z]+\s?|[{}]", r"\1", m[1]), s))
jattr = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("&", "&amp;").replace("'", "&#39;")
fnum = lambda v: (str(int(v)) if float(v).is_integer() and abs(v) < 1e15 else repr(v)).replace(".", ",")
ORD = [t["n"] for t in TOPICS]; TBY = BK.TBY
for i, t in enumerate(TOPICS):
    b, m = t["n"].split("."); t["file"] = f"mavzu-{b}-{m}.html"; t["mfile"] = f"mashq-{b}-{m}.html"; t["z"] = MZ.A[t["n"]]; t["sc"] = t["z"]["sc"]; w = DAFTAR[t["n"]]
    t["w"] = w; t["wid"] = w["id"]; t["recs"] = [r for r in BANK if r["topic"] == t["n"] and r["src"] != "W"]; t["wrecs"] = [r for r in BANK if r["topic"] == t["n"] and r["src"] == "W"]
    for k, r in enumerate(t["z"]["R"], 1): r["id"] = f"{t['id']}-R{k:02d}"; r["sc"] = t["sc"]
    t["bend"] = max([t["bet"]] + [r["bet"] for r in t["recs"] if r["src"] == "K"]); t["wend"] = max([w["bet"]] + [r["bet"] for r in t["wrecs"]])
LABS = []
for k, (n, L) in enumerate(lablar.L.items(), 1):
    t = TBY[n]; box = t["tajriba"][0]; L.update(n=n, no=k, id=f"F8-L{k:02d}", tid=t["id"], bob=t["bob"], title=P.uzq(L.get("nom") or re.sub(r"\s*\(o'qituvchi ko'rsatadi\)", "", box[0])), file=f"lab-{t['n'].replace('.', '-')}.html", bet=t["bet"]); LABS.append(L); t["lab"] = L
FORMULA = {}  # mavzu → asosiy formulalar (kitob va daftardan)
for t in TOPICS:
    fs = []
    for src in [x for b in t["formula"] for x in b[1:]] + t["w"]["formula"]:
        if src.startswith("$$"):
            for x in src[2:].rstrip("$").split(";;"):
                h = f"$${P.tex(x)}$$"
                if h not in fs: fs.append(h)
    FORMULA[t["n"]] = fs


def betr(a, b): return f"{a}-bet" if a == b else f"{a}–{b}-betlar"


# ================= Topshiriq kartasi =================
Q = r"(?<![\w,^{-])(\d[\d ]*(?:,\d+)?(?:·10\^\{?[-−–]?\d+\}?)?)\s?(kW·soat|mm²|cm²|m²|MΩ|kΩ|Ω·m|Ω|mA|μA|A|kV|mV|MV|V|nC|μC|mC|kC|C|μN|mN|N/C|N|km/h|m/s|km|cm|mm|μm|m|minut|soat|sekund|min|s|kW|MW|W|MJ|kJ|J|kg|mg|g|μF|pF|nF|F|mT|T|°C|%|nm|kun|so'm)(?![\w'])"
SI = {"mA": ("A", -3), "μA": ("A", -6), "kV": ("V", 3), "mV": ("V", -3), "MV": ("V", 6), "nC": ("C", -9), "μC": ("C", -6), "mC": ("C", -3), "kC": ("C", 3), "μN": ("N", -6), "mN": ("N", -3), "km": ("m", 3), "cm": ("m", -2), "mm": ("m", -3), "μm": ("m", -6), "mm²": ("m²", -6), "cm²": ("m²", -4),
      "kΩ": ("Ω", 3), "MΩ": ("Ω", 6), "kW": ("W", 3), "MW": ("W", 6), "kJ": ("J", 3), "MJ": ("J", 6), "g": ("kg", -3), "mg": ("kg", -6), "μF": ("F", -6), "pF": ("F", -12), "nF": ("F", -9), "mT": ("T", -3)}
TIM = {"min": 60, "minut": 60, "soat": 3600, "kW·soat": 3.6e6}


def givens(txt):
    out = []
    for a, u in re.findall(Q, re.sub(r"\*|\$", "", txt)):
        x = (a.strip(), u)
        if x not in out: out.append(x)
    return out[:7]


def cut_expr(sol):
    """Yechimdan o'rniga qo'yish ifodasini oladi, yakuniy sonni olib tashlaydi."""
    m = re.findall(r"\$([^$]+)\$", sol)
    for e in m:
        p = re.split(r"\s*[=≈]\s*", e)
        if len(p) >= 2 and re.search(r"\d.*(?:[·/+–-]|\\frac).*\d", p[-2] if len(p) > 2 else p[0]):
            k = p[-2] if len(p) > 2 else p[0]
            return "$" + (p[0] + " = " if len(p) > 2 else "") + k + "$"
    return ""


def topic_formula(r):
    return "".join(f'<span class="fx">{x}</span>' for x in (r.get("fx") or FORMULA[r["topic"]] or [])[:4])


def hints(r, s):
    t = TBY[r["topic"]]; g = givens(r["rawq"] + " " + s["raw"] + (" " + r["text"] if False else "")); f = topic_formula(r)
    lab = ", ".join(filter(None, [p.get("l", "") for p in s["parts"]]))
    a = ("Shartdan ma’lum kattaliklarni ajrating: " + "; ".join(f"{x} {P.uzq(u)}" for x, u in g) + "." if g else "Shartni qayta o‘qing va ma’lum kattaliklarni ustunga yozing.") + (f" Topish kerak: {P.uzq(lab)}." if lab else "")
    b = f"Kerakli bog‘lanish: {f} " if f else f'Kerakli tushuncha «{t["title"]}» mavzusida: <a href="{t["file"]}#nazariya">qisqacha nazariyani oching</a>.'
    e = cut_expr(s["sol"]); big = [x for x in g if x[1] in SI or x[1] in TIM]
    c = f"Sonlarni o‘rniga qo‘ying: {I(e)}. Hisoblashni o‘zingiz yakunlang." if e else ("Birliklarni moslang: " + "; ".join(si_txt(*x) for x in big[:3]) + ". Keyin formulaga qo‘yib hisoblang." if big else f'3D modelda shunga o‘xshash holatni qo‘yib, natijani solishtiring: <a href="{t["mfile"]}#model3d">modelni ochish</a>.')
    return [a, b, c]


def si_txt(a, u):
    if u in TIM: return f"1 {P.uzq(u)} = {TIM[u]:,.0f} {'J' if 'W' in u else 's'}".replace(",", " ")
    b, e = SI[u]; return f"1 {u} = \\(10^{{{e}}}\\) {b}"


def steps8(r, s):
    g = givens(r["rawq"] + " " + s["raw"]); f = topic_formula(r); e = cut_expr(s["sol"]); conv = [x for x in g if x[1] in SI or x[1] in TIM]
    un = sorted({p["u"] for p in s["parts"] if "v" in p and p["u"]}); lab = ", ".join(filter(None, [p.get("l", "") for p in s["parts"]]))
    st = ["<b>Berilganlar.</b> " + ("; ".join(f"{a} {P.uzq(u)}" for a, u in g) if g else "Shart, jadval yoki rasmdagi ma’lumotlar."),
          "<b>Topish kerak.</b> " + (P.uzq(lab) + ". " if lab else "") + (f"Javob birligi: {', '.join(un)}." if un else "Javob birliksiz son."),
          "<b>Birliklar.</b> " + ("; ".join(si_txt(*x) for x in conv[:4]) + "." if conv else "Hamma kattaliklar mos birliklarda, o‘tkazish shart emas."),
          "<b>Qonun yoki formula.</b> " + (f or "Mavzudagi asosiy tushuncha va qoidalardan foydalaning."),
          "<b>Noma’lumni ifodalash.</b> Formuladan izlanayotgan kattalikni chap tomonda yolg‘iz qoldiring.",
          "<b>Qiymatlarni qo‘yish.</b> " + (I(e) if e else "Qiymatlarni birliklari bilan o‘rniga qo‘ying."),
          f"<b>Hisoblash va yaxlitlash.</b> {s['model']}",
          "<b>Tekshirish.</b> " + (f"Birlik {', '.join(un)} chiqdimi? " if un else "") + "Topilgan qiymatni formulaga qaytarib qo‘ying: shartdagi son chiqishi kerak. Natija kattaligi hayotiy tasavvurga mosligini baholang."]
    return '<ol class="steps8">' + "".join(f"<li>{x}</li>" for x in st) + "</ol>"


def part_html(p, pid, one):
    lb = f'<span class="plab">{P.uzq(p["l"])}</span>' if p.get("l") else ""; al = esc(P.uzq(p["l"]) if p.get("l") else "Javobingiz", quote=True)
    if "v" in p:
        ph = f"son va birlik, masalan: 12,5 {p['u']}" if p["u"] and p["u"] not in ("ta", "marta") else f"son ({p['u']})" if p["u"] else "faqat son"
        return f'<label class="pt">{lb}<input type="text" inputmode="text" autocomplete="off" aria-label="{al}" placeholder="{esc(ph)}"></label>'
    if "s" in p: return f'<label class="pt">{lb}<input type="text" autocomplete="off" aria-label="{al}" placeholder="so‘z yoki belgi"></label>'
    if p.get("r"): return f'<div class="opt-list pt" role="radiogroup" aria-label="Javob variantlari">' + "".join(f'<label><input type="radio" name="{pid}" value="{i}"> <span>{"ABDE"[i]}) {o}</span></label>' for i, o in enumerate(p["o"])) + "</div>"
    return f'<label class="pt">{lb}<select aria-label="{al}"><option value="">— tanlang —</option>' + "".join(f'<option value="{i}">{P.uzq(o)}</option>' for i, o in enumerate(p["o"])) + "</select></label>"


def js_parts(ps):
    out = []
    for p in ps:
        d = {k: p[k] for k in ("v", "u", "t", "c", "s") if k in p}
        if p.get("l"): d["l"] = P.uzq(p["l"])
        out.append(d)
    return out


def problem_card(r, pre=""):
    t = TBY[r["topic"]]; subs = []; anynum = any("v" in p for s in r["subs"] for p in (s["parts"] or []))
    for s in r["subs"]:
        sid = f"{r['id']}{'-' + s['l'] if s['l'] else ''}"; pid = pre + sid; lab = f'<b class="bl">{s["l"]})</b> ' if s["l"] else ""
        q = f'<div class="bq">{lab}{s["q"]}</div>' if s["q"] or lab else ""
        if s["parts"]:
            num = any("v" in p for p in s["parts"]); hs = hints(r, s) if r["tur"] != "test" else hints(r, s)[:2]
            inp = "".join(part_html(p, pid, len(s["parts"]) == 1) for p in s["parts"])
            body = (f'<div class="parts">{inp}</div><div class="ans-row"><button class="primary" type="button" data-check-ans>Tekshirish</button><button class="secondary" type="button" data-hint>Yordam ({len(hs)})</button></div>'
                    f'<div class="fbk" aria-live="polite" hidden></div><ol class="hints" hidden>{"".join(f"<li hidden>{x}</li>" for x in hs)}</ol>'
                    + (f'<details class="sol"><summary>Yechish usuli (8 bosqich)</summary>{steps8(r, s)}</details>' if num else f'<details class="sol"><summary>Javob va izoh</summary><div>{s["model"]}</div></details>'))
            subs.append(f'<div class="sub" data-b="{s["l"]}" data-ans=\'{jattr(js_parts(s["parts"]))}\'>{q}{body}</div>')
        else:
            subs.append(f'<div class="sub" data-b="{s["l"]}" data-model="1">{q}<textarea class="mtext" rows="2" aria-label="Javobingiz" placeholder="Javobingizni yozing; chizmani daftarga chizib, bu yerda tavsiflang"></textarea>'
                        f'<details class="sol"><summary>Namuna javob bilan solishtirish</summary><div>{s["model"]}</div><p class="muted">Mezon: asosiy fikr to‘g‘ri, sabab yoki dalil keltirilgan, atama va birliklar o‘rinli.</p>'
                        f'<div class="ans-row"><button class="secondary" type="button" data-self="ok">Javobim mos</button><button class="secondary" type="button" data-self="re">Qayta o‘ylab ko‘raman</button></div></details></div>')
    modes = '<div class="ans-row mmode"><button class="secondary" type="button" data-mode="self" aria-pressed="true">O‘zim yechaman</button><button class="secondary" type="button" data-mode="learn" aria-pressed="false">Yechish usulini o‘rganaman</button></div>' if anynum else ""
    blob = esc(P.uzq(re.sub(r"\s+", " ", re.sub(r"[*$|]", " ", r["text"]))).lower(), quote=True)
    return (f'<article class="mcard" id="{pre}{r["id"]}" data-id="{r["id"]}" data-bob="{r["bob"]}" data-topic="{r["topic"]}" data-bet="{r["bet"]}" data-src="{r["src"]}" data-tur="{r["tur"]}" data-daraja="{r["daraja"]}" data-ref="{esc(r["ref"].lower(), quote=True)}" data-q="{blob}">'
            f'<div class="mh"><b class="notranslate">{r["id"]}</b><span class="chip c">{SRC[r["src"]]}, {r["bet"]}-bet</span><span class="chip">{r["ref"]}</span><span class="chip">{DARAJA[r["daraja"]]}</span><span class="chip v">{TUR[r["tur"]]}</span><span class="mst"></span></div>'
            f'{f"<div class=cond>{r["cond"]}</div>" if r["cond"] else ""}{modes}{"".join(subs)}</article>')


# ================= 3D bloklar =================
def v3(sc, p, ctl, title=None, extra=""):
    return f'<div class="v3" data-scene="{sc}" data-p=\'{jattr(p)}\' data-ctl="{ctl}"{f" data-title=\"{esc(title, quote=True)}\"" if title else ""}{extra}><p class="muted">3D model yuklanmoqda… (JavaScript kerak)</p></div>'


def model_block(t, mode):
    S = SAHNA[t["sc"]]; mt = S["title"]
    if mode == "demo":
        r0 = t["z"]["R"][0]; tour = []
        for r in t["z"]["R"]:
            tour.append([r["p"], strip(plain(r["b"]))]); c = r["ctl"].split(",")[0]; d = S["ctl"][c]
            nv = (1 - int(r["p"].get(c, 0))) if "opts" in d and len(d["opts"]) == 2 else (min(len(d["opts"]) - 1, int(r["p"].get(c, 0)) + 1) if "opts" in d else d["max"])
            tour.append([{**r["p"], c: nv}, plain(r["e"])])
        own = (f'<p>Avval taxmin qiling, keyin bitta kattalikni o‘zgartirib, asbob ko‘rsatishini va grafikni kuzating. Modeldagi qonun: <b>{S["law"]}</b>.</p>'
               + v3(t["sc"], r0["p"], ",".join(S["ctl"]), mt, ' data-main="1"') + f'<div class="m3d-bar"><button class="voice-btn" type="button" data-tour=\'{jattr(tour)}\'>{SPEAKER}<span>Ovozli namoyish</span></button><a class="secondary btn" href="model.html?sahna={t["sc"]}&amp;mode=demo" target="_blank" rel="noopener">To‘liq oynada ochish ↗</a></div><div class="tour-cap" role="status" hidden></div>'
               + f'<p class="muted lim"><b>Modelning cheklovi:</b> {S["lim"]}.</p>')
    else:
        own = (f'<p>Model mashq rejimida: javob yashirilgan. Berilganlarni boshqaruvdan o‘qing, noma’lumni hisoblang va tekshiring. Bu <b>Muallif mashqi</b>, daftardagi topshiriqlar soniga kirmaydi.</p>'
               + v3(t["sc"], S["def"], ",".join(S["ctl"]), mt, f' data-practice="F8-X-{t["sc"]}"') + f'<div class="m3d-bar"><a class="secondary btn" href="model.html?sahna={t["sc"]}&amp;mode=practice" target="_blank" rel="noopener">To‘liq oynada ochish ↗</a><a class="secondary btn" href="#diqqat">Mashqqa qaytish ↑</a></div><p class="muted lim"><b>Qonun:</b> {S["law"]}. <b>Cheklov:</b> {S["lim"]}.</p>')
    m = "demo" if mode == "demo" else "practice"
    z = (f'<div class="zich"><button class="secondary zbtn" type="button" data-zichlik aria-expanded="false" aria-controls="zichlik-oyna"><b>Interaktiv model: zichlik (3D)</b><small>7-sinfdan takrorlash · 8 sahna</small></button>'
         f'<div id="zichlik-oyna" hidden><div class="m3d-wrap"><iframe class="m3d" title="Interaktiv model: zichlik (3D)" data-src="model-zichlik.html?mode={m}&amp;scene={"hajm" if m == "demo" else "tosh"}" loading="lazy" allow="fullscreen"></iframe></div>'
         f'<div class="m3d-bar"><button class="voice-btn" type="button" data-m3d-tour>{SPEAKER}<span>Ovozli namoyish</span></button><a class="secondary btn" href="model-zichlik.html?mode={m}" target="_blank" rel="noopener">To‘liq oynada ochish ↗</a><button class="secondary" type="button" data-zichlik-close>Zichlik modelini yopish</button></div></div></div>')
    return own + z


def sub_num(q, v, sol, b="", tol=None):
    x, u = v; tol = tol if tol is not None else .03
    return (f'<div class="sub" data-b="{b}" data-ans=\'{jattr([dict(v=x, u=u, t=tol)])}\'><p>{q}</p><div class="parts">{part_html(dict(v=x, u=u), "", 1)}</div><div class="ans-row"><button class="primary" type="button" data-check-ans>Tekshirish</button></div>'
            f'<div class="fbk" hidden aria-live="polite"></div><details class="sol"><summary>Yechim</summary><p>{sol}</p></details></div>')


def reja_block(r, k):
    q, opts, a = r["tx"]; o = "".join(f'<label><input type="radio" name="{r["id"]}-tx" value="{i}"> <span>{x}</span></label>' for i, x in enumerate(opts)); ya = r["y"]
    panes = [f'<p>{r["q"]}</p>',
             f'<p><b>{q}</b></p><div class="opt-list">{o}</div><textarea class="mtext tsab" rows="1" aria-label="Taxminimning sababi" placeholder="Nima uchun shunday deb o‘ylaysiz?"></textarea><div class="ans-row"><button class="primary" type="button" data-save-tx>Taxminimni saqlash</button></div><div class="fbk info" hidden aria-live="polite"></div>',
             f'<p>{r["b"]}</p><p class="muted small">Bir vaqtda faqat bitta kattalikni o‘zgartiring, qolganlariga tegmang. Modelni barmoq, sichqoncha yoki strelkalar bilan aylantirish mumkin.</p>',
             f'<p>{r["k"]}</p><textarea class="mtext" rows="2" aria-label="Kuzatuvim" placeholder="Kamida ikki o‘lchash natijasini yozing"></textarea>',
             f'<p>{r["e"]}</p><div class="fbk info tx-back" hidden></div>',
             f'<p><b>Fikr:</b> «{r["x"][0]}»</p><div class="ans-row"><button class="secondary" type="button" data-xato="1">Qo‘shilaman</button><button class="secondary" type="button" data-xato="0">Qo‘shilmayman</button><button class="secondary" type="button" data-redo>↺ Tajribani qaytarish</button></div><div class="fbk" hidden aria-live="polite" data-right="0" data-why="{esc(r["x"][1], quote=True)}"></div>',
             sub_num(ya[0], ya[1], ya[2]) if ya[1] else f'<div class="sub" data-model="1" data-b=""><p>{ya[0]}</p><textarea class="mtext" rows="2" aria-label="Xulosam va dalilim" placeholder="Xulosa va dalil"></textarea><details class="sol"><summary>Namuna javob</summary><p>{ya[2]}</p></details></div>']
    tabs = "".join(f'<button type="button" role="tab" id="{r["id"]}-t{i}" aria-controls="{r["id"]}-p{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{i + 1}. {n}</button>' for i, n in enumerate(STEP7))
    ps = "".join(f'<div class="step-pane" role="tabpanel" id="{r["id"]}-p{i}" aria-labelledby="{r["id"]}-t{i}"{"" if i == 0 else " hidden"}>{x}</div>' for i, x in enumerate(panes))
    return (f'<div class="reja" id="{r["id"]}" data-rid="{r["id"]}" data-tx="{a}"><h3><span class="rid notranslate">{r["id"]}</span><span>{k}-band. {r["t"]}</span></h3>{v3(r["sc"], r["p"], r["ctl"])}'
            f'<div class="steps7" role="tablist" aria-label="O‘rganish qadamlari">{tabs}</div>{ps}<div class="step-nav"><button class="secondary" type="button" data-step="-1">← Oldingi qadam</button><button class="primary" type="button" data-step="1">Keyingi qadam →</button></div></div>')


# ================= Test (10 savol) =================
def seeded(seq, key):
    s = list(seq); h = zlib.crc32(key.encode())
    for i in range(len(s) - 1, 0, -1): h = (h * 1103515245 + 12345) & 0x7FFFFFFF; j = h % (i + 1); s[i], s[j] = s[j], s[i]
    return s


def topic_terms(t):
    """[(atama, ta'rif, muallif izohi?)] — kitob va daftardagi tayanch so'zlar"""
    out = []
    for l in [x for b in t["terms"] for x in b[1:]] + t["w"]["terms"]:
        l = l.strip()
        if l.startswith("&"): k = P.uzq(l[1:].strip()); d = BK.TERMS.get(k); d and out.append((k, d[0]))
        else:
            m = re.match(r"\*\*(.+?)\*\* – (.*)", l)
            if m: out.append((P.uzq(m[1]), I(m[2])))
    seen = set(); return [x for x in out if not (x[0] in seen or seen.add(x[0]))]


ALLT = sorted(BK.TERMS)


def test10(t):
    items = [(q, [r_, a, b, c], ex) for q, r_, a, b, c, ex in t["z"]["T"]]; used = " ".join(strip(q) for q, *_ in items).lower()
    tt = topic_terms(t); pool = [x for x in tt if x[0] in BK.TERMS] + [(k, BK.TERMS[k][0]) for k in ALLT if BK.TERMS[k][1][0] == t["n"][0]] + tt
    seen = set(); two = []
    for k, d in pool:
        if k in seen or len(two) == 2: continue
        seen.add(k); same = [x for x in ALLT if x != k and k.lower() not in x.lower() and x.lower() not in k.lower()]
        same = sorted(same, key=lambda x: (BK.TERMS[x][1][0] != t["n"][0], zlib.crc32((t["n"] + x).encode())))[:3]
        two.append((f"Qaysi atamaning ta’rifi berilgan: «{d.rstrip('.;')}»?", [k] + same, f"Bu — <b>{k}</b>. Boshqa atamalarning ta’rifi <a href=\"glossariy.html\">glossariyda</a>."))
    out = []
    for i, (q, o, ex) in enumerate(items + two):
        so = seeded(range(4), t["id"] + str(i)); a = so.index(0)
        out.append(f'<div class="q" data-a="{a}" role="group" aria-label="{i + 1}-savol"><p>{i + 1}. {q}</p>' + "".join(f'<label><input type="radio" name="{t["id"]}-q{i}" value="{j}"> <span>{"ABDE"[j]}) {o[x]}</span></label>' for j, x in enumerate(so)) + f'<div class="fb">To‘g‘ri javob: <b>{"ABDE"[a]}</b>. {ex}</div></div>')
    assert len(out) == 10, (t["n"], len(out))
    return f'<div class="quiz" data-tid="{t["id"]}">{"".join(out)}<div class="actions"><button class="primary" type="button" data-check>Tekshirish</button><button class="secondary" type="button" data-reset-quiz>Qayta urinish</button></div><div class="quiz-result" aria-live="polite"></div></div>'


# ================= Mavzu sahifasi =================
def masala_html(box):
    b = [x for x in box if x.strip() and not x.startswith("%%")]; sh = b[0] or ""; body = b[1:] if b[0] else b[1:]
    if box[0]: sh = box[0]; body = b[1:]
    else: sh = b[0]; body = b[1:]
    return f'<div class="misol"><p class="cond"><b>Yechilgan misol.</b> {I(sh)}</p><details><summary>Yechimni ochish</summary>{"".join(P.blocks(body, "K"))}</details></div>'


def nazariya(t):
    z = t["z"]; h = []
    for x in z["H"]: h.append(f"<h3>{x[1]}</h3><p>{x[2]}</p>" if x[0] == "H" else (P.fig_html(next((l for l in t["main"] + [y for b in t["tajriba"] + t["savol"] for y in b] if l.startswith("!" + x[1] + "@") or l.startswith("!" + x[1] + " ")), "!" + x[1]), "K")))
    m = t["main"]; i = 0
    while i < len(m):  # kitobdagi jadvallar (son va nomlar) — asl holida
        if m[i].startswith("!t"):
            j = i + 1
            while j < len(m) and m[j].startswith("|"): j += 1
            h += P.blocks(m[i:j], "K"); i = j
        else: i += 1
    if FORMULA[t["n"]]:
        izoh = [x for b in t["formula"] for x in b[1:] if not x.startswith("$$") and "–" in x]
        h.append("<h3>Formula va birliklar</h3>" + "".join(f'<div class="formula">{f}</div>' for f in FORMULA[t["n"]]) + "".join(f"<p>{I(x)}</p>" for x in izoh))
    h += [masala_html(b) for b in t["masala"]]
    for b in t["diqqat"]: h.append(f'<div class="callout warn"><b>Diqqat</b>{" ".join(I(x) for x in b if x.strip())}</div>')
    return "".join(h)


def mini(t):
    """Qo'shimcha mini-tajriba: birinchi reja bandi boshqaruvi bo'yicha 4 qator, natija modeldan o'qiladi yoki hisoblanadi."""
    S = SAHNA[t["sc"]]; ask = S["ask"]; r = t["z"]["R"][0]; c = next((x for x in r["ctl"].split(",") if "opts" not in S["ctl"][x]), None) or next(k for k in S["ctl"] if "opts" not in S["ctl"][k])
    if c not in ask["rnd"]: c = next((x for x in ask["rnd"] if "opts" not in S["ctl"][x]), c)
    d = S["ctl"][c]; lo, hi, st = d["min"], d["max"], d.get("st") or 1; lo = lo if lo > 0 else (st if lo == 0 else (st if hi > 0 else lo)); base = {**S["def"], **ask.get("fix", {})}
    vs = []
    for f in (.1, .3, .55, .85):
        x = round(d["min"] + round((lo + (hi - lo) * f - d["min"]) / st) * st, 6)
        if x not in vs: vs.append(x)
    data = dict(id=t["id"] + "-MT", sc=t["sc"], k=c, vs=vs, p=base, ask=ask["k"], u=ask["u"], tol=ask.get("tol", .02), abs=ask.get("abs", 0)); rl = S["read"][ask["k"]]
    rows = "".join(f'<tr><td>{i}</td><td>{fnum(v)}</td><td><input type="text" inputmode="decimal" autocomplete="off" aria-label="{i}-qator: {esc(rl[0], quote=True)}"></td><td class="mres"></td><td><button class="secondary" type="button" data-mset="{v}">Modelga qo‘yish</button></td></tr>' for i, v in enumerate(vs, 1))
    return (f'<div class="mini" data-mini=\'{jattr(data)}\'><p><b>Taxmin:</b> {d["l"]} ortsa, natija qanday o‘zgaradi? Avval ayting, keyin jadvalni to‘ldiring. Har qatorda modelni sozlang, ko‘rsatishni <a href="#model3d">3D modeldan</a> o‘qing yoki hisoblang.</p>'
            f'<div class="tw" tabindex="0" role="region" aria-label="Mini-tajriba jadvali"><table class="t"><thead><tr><th>№</th><th>{d["l"]}{", " + d["u"] if d.get("u") else ""}</th><th>{rl[0]}{", " + rl[1] if rl[1] and not rl[1].startswith("×") else ""}</th><th>Natija</th><th>Amal</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<div class="ans-row"><button class="primary" type="button" data-mcheck>Jadvalni tekshirish</button></div><div class="fbk" hidden aria-live="polite"></div><p class="muted">Xulosangizni bir gapda daftarga yozing: qaysi kattalik o‘zgardi, natija qanday bog‘landi?</p></div>')


def lab_sec(t):
    h = ""
    if t.get("lab"):
        L = t["lab"]; h += card_link(L["file"], f"{L['no']}-laboratoriya", L["title"], "Maqsad: " + L["maqsad"] + ".")
    for b in t["tajriba"]:
        h += f'<details class="kitob-taj"><summary>Kitobdagi tajriba: {P.uzq(b[0])} (darslik, {betr(t["bet"], t["bend"])})</summary>{"".join(P.blocks(b[1:], "K"))}</details>'
    for b in t["topsh"]:
        h += f'<h3>Kitobdagi topshiriq: {P.uzq(b[0])}</h3>{"".join(P.blocks(b[1:], "K"))}'
    return h + f'<h3>Qo‘shimcha mini-tajriba (Muallif mashqi)</h3>' + mini(t)


XAVF = {1: "Real tajribada faqat ishqalash bilan elektrlangan buyumlardan foydalaning. Momaqaldiroqda ochiq joyda kuzatuv o‘tkazilmaydi.", 2: "Faqat 1,5–12 V li manbalar. Zanjir yig‘ib bo‘lingach ulanadi, qisqa tutashuvga yo‘l qo‘yilmaydi.", 3: "220 V li tarmoq bilan o‘quvchi tajriba o‘tkazmaydi. Qizigan asboblarga tegilmaydi.", 4: "Eritmalar 9 V dan oshmagan kuchlanishda, shamollatilgan xonada tekshiriladi. Vakuum, gaz va uchqun tajribalari faqat virtual.", 5: "Kuchli magnitlarni barmoq orasiga qisib olishdan, telefon va bank kartasiga yaqinlashtirishdan saqlaning. G‘altak tokini uzoq ulab turmang."}
JIHOZ = {1: "elektroskop, shisha va ebonit tayoqcha, shoyi va jun mato, yengil sharchalar", 2: "batareyalar, lampochka, kalit, simlar, ampermetr, voltmetr, rezistorlar", 3: "past kuchlanishli manba, lampochka, ampermetr, voltmetr, asbob yorliqlari rasmlari", 4: "ikki elektrod, 6 V li batareya, osh tuzi, distillangan suv, milliampermetr", 5: "tasma magnitlar, kompas, qog‘oz qisqichlar, mis sim, temir mix, batareya"}


def teacher(t):
    z = t["z"]; n = len(z["R"]); per = 30 // n
    rows = [("0–5", "Kirish", f"«{z['S']}» savoli. O‘quvchilar taxmini doskaga yoziladi.")]; m = 5
    for k, r in enumerate(z["R"], 1): rows.append((f"{m}–{m + per}", f"{k}-band: {r['t']}", "Juftlikda 7 qadam. Taxmin saqlangach model ochiladi, natija daftarga yoziladi.")); m += per
    rows += [("35–42", "Mustahkamlash", f"Testdan 3–5 savol va {t['n']}-mashqning birinchi topshirig‘i."), ("42–45", "Yakun", "«Bugun nimani bilib oldim?» — bir gap. Uy vazifasi e’lon qilinadi.")]
    ev = [(z["N"][i], f"{i + 1}-reja bandi", "Taxmin va o‘lchash yozuvi; «Yangi vaziyat» savoli") for i in range(min(3, n))]
    w = t["wrecs"]; e = [r for r in w if r["d"] == "D"]; y = [r for r in w if r["d"] == "M"]; ref = lambda L: ", ".join(r["ref"].split(", ")[1].split("-")[0] + "-" for r in L) or "1-"
    return (f'<h3>45 daqiqalik reja</h3>{table(["Daqiqa", "Bosqich", "Faoliyat"], rows)}<h3>Jihozlar</h3><p>Internetsiz ham ochiladigan shu sahifa, proyektor yoki o‘quvchi qurilmasi; imkon bo‘lsa: {JIHOZ[t["bob"]]}.</p>'
            f'<h3>Xavfsizlik</h3><p>{XAVF[t["bob"]]}</p><h3>Muhokama savollari</h3>{ul([a for a, _ in z["B"]] + [z["A"][0]])}'
            f'<h3>Natija, faoliyat, baholash</h3>{table(["Ta’lim natijasi", "Faoliyat", "Baholash dalili"], ev)}'
            f'<h3>Baholash mezoni</h3>{table(["Ball", "Belgisi"], [("2", "Hisob, birlik va izoh to‘g‘ri, o‘lchashga tayangan"), ("1", "Fikr to‘g‘ri, lekin birlik yoki dalil yetishmaydi"), ("0", "Javob yo‘q yoki qonunga zid")])}'
            f'<h3>Tabaqalashtirish</h3>{ul([f"Yordam kerak bo‘lsa: «Yechish usulini o‘rganaman» rejimi va mashqdagi {ref(e)}topshiriq.", f"Tez bajarganlarga: mashqdagi {ref(y)}topshiriq va o‘z tajriba rejasini tuzish.", "Matn o‘qish qiyin bo‘lsa: «Tinglash» tugmasi, og‘zaki javob yoki rasm chizish."])}'
            f'<h3>Uy vazifasi</h3><p>{t["n"]}-mashqdan ikki topshiriq va testdagi xato savollarni qayta ishlash. Uyda elektr tarmog‘i bilan tajriba topshirilmaydi.</p>')


QOSH = [f'<span lang="en">BIPM. The International System of Units (SI Brochure), 9th ed., 2019.</span> <a href="https://www.bipm.org/en/publications/si-brochure" rel="noopener" target="_blank">bipm.org</a>', '<span lang="en">OECD. PISA 2025 Science Framework.</span> <a href="https://pisa-framework.oecd.org/science-2025/" rel="noopener" target="_blank">pisa-framework.oecd.org</a>']


def pager(p, n):
    a = f'<a class="secondary btn" href="{p[0]}">← {p[1]}</a>' if p else "<span></span>"; b = f'<a class="primary btn" href="{n[0]}">{n[1]} →</a>' if n else "<span></span>"
    return f'<nav class="pager" aria-label="Sahifalar">{a}{b}</nav>'


def numbered(S): return [sec(i, str(k), h, b) for k, (i, h, b) in enumerate(S, 1)], [(i, h) for i, h, _ in S]


def topic_page(t):
    z = t["z"]; i = ORD.index(t["n"]); prev = TOPICS[i - 1] if i else None; nxt = TOPICS[i + 1] if i + 1 < len(TOPICS) else None; B = BOBLAR[t["bob"] - 1]; tt = topic_terms(t); rc, wr = t["recs"], t["wrecs"]
    H = hero([("index.html", "Bosh sahifa"), (f"index.html#bob{t['bob']}", f"{t['bob']}-bob"), (None, t["n"])], f"{t['bob']}-BOB · {B['title']}", f"{t['n']}. {t['title']}", z["S"],
             [("c", f'<span class="notranslate">{t["id"]}</span>'), ("g", f"Darslik, {betr(t['bet'], t['bend'])}"), ("a", f"Mashq daftari, {betr(t['w']['bet'], t['wend'])}")], read=True)
    H = H.replace('</div></div></section>', f'</div><p class="hero-link"><a class="secondary btn" href="{t["mfile"]}">{t["n"]}-mashq →</a></p></div></section>', 1) if '</div></div></section>' in H else H
    n = z["U"]; ai = z["I"]
    S = [("kirish", "Bugun nimani bilib olaman?", f'<p>{z["S"]}</p><textarea class="mtext" data-save="kr:{t["id"]}" rows="1" aria-label="Dastlabki taxminim" placeholder="Dastlabki taxminingizni yozing"></textarea><h3>Dars oxirida men:</h3>{ul(z["N"])}'
          + (f'<h3>Tayanch tushunchalar</h3>{ul([f"<b>{a}</b> — {b}" for a, b in tt])}' if tt else "") + ("<h3>Asosiy formulalar</h3>" + "".join(f'<div class="formula">{f}</div>' for f in FORMULA[t["n"]]) if FORMULA[t["n"]] else "")
          + f'<p class="muted small">Manba: darslik, {betr(t["bet"], t["bend"])}; <a href="{t["mfile"]}">{t["n"]}-mashq</a> — mashq daftari, {betr(t["w"]["bet"], t["wend"])}.</p>'),
         ("nazariya", "Qisqacha nazariya", nazariya(t)), ("model3d", f"Interaktiv model: {SAHNA[t['sc']]['title'][0].lower() + SAHNA[t['sc']]['title'][1:] if not re.match('Om |Kulon|Joul|Lorens|Amper|Yer', SAHNA[t['sc']]['title']) else SAHNA[t['sc']]['title']} (3D)", model_block(t, "demo")),
         ("reja", f"Reja bandlari ({len(z['R'])} ta, 3D)", '<p class="muted">Har bir band o‘z boshlang‘ich holati bilan ochiladi. Taxminingiz saqlanadi va «Tushuntir» qadamida o‘lchash bilan solishtiriladi.</p>' + "".join(reja_block(r, k) for k, r in enumerate(z["R"], 1))),
         ("noaniqlik", "O‘lchash noaniqligi", f"<p>{n[0]}</p>" + sub_num(f"<b>Amaliy topshiriq.</b> {n[1]}", n[2], n[3], "noan")),
         ("si", "Sun’iy intellekt bilan ishlash", f'<p>Sun’iy intellekt yordamchisi shunday javob berdi. U tayyor misol: internet kerak emas.</p><blockquote class="ai-say">{ai[0]}</blockquote><div class="xm" data-xm="si:{t["id"]}"><p>Bu javobga qanday baho berasiz? Manba, birlik, hisob yoki tajribaga tayaning.</p><textarea class="mtext" rows="2" aria-label="Bahoyim va dalilim" placeholder="Qaysi joyi shubhali? Qanday tekshirish mumkin?"></textarea><details class="sol"><summary>Tahlilni ko‘rish</summary><p>{ai[1]}</p></details></div>'
          + '<h3>Tekshirish ro‘yxati</h3>' + ul(["Formula darslikdagi formula bilan bir xilmi?", "Birliklar mos keladimi va son hayotiy kattalikka o‘xshaydimi?", "Xulosani 3D modelda yoki tajribada tekshirish mumkinmi?"]) + '<p class="muted small">Sun’iy intellektga ism, maktab, manzil, telefon raqami va suratingizni yozmang. Xizmatlardan kattalar ruxsati bilan foydalaning.</p>'),
         ("xatolar", "Tipik xatolar", "".join(f'<div class="xm" data-xm="xt:{t["id"]}:{k}"><p><b>{k}.</b> «{a}»</p><textarea class="mtext" rows="1" aria-label="Qarshi misol yoki dalil" placeholder="Qarshi misol yoki dalil yozing"></textarea><details class="sol"><summary>Sababi va to‘g‘ri tushuncha</summary><p>{b}</p></details></div>' for k, (a, b) in enumerate(z["X"], 1))),
         ("test", "Bilimingizni tekshiring", '<p class="muted">10 savol. Tekshirgandan keyin har bir javobning izohi ochiladi.</p>' + test10(t)),
         ("blits", "Blits-so‘rov", "".join(f'<details class="blits"><summary>{k}. {a}</summary><p>{b}</p></details>' for k, (a, b) in enumerate(z["B"], 1)) + '<p class="muted">Avval javobni ovoz chiqarib ayting, keyin savolni bosib izohni oching.</p>'),
         ("masalalar", "Topshiriqlar", f'<p class="muted">Darslikdan {len(rc)} ta, mashq daftaridan {len(wr)} ta topshiriq. Natija bitta joyda saqlanadi: shu yerda, mashq sahifasida va masalalar bankida bir xil ko‘rinadi.</p>' + "".join(problem_card(r) for r in rc)
          + f'<details class="wtop"><summary>Mashq daftari: {t["n"]}-mashq topshiriqlari ({len(wr)} ta)</summary>{"".join(problem_card(r) for r in wr)}</details><p class="ans-row"><a class="secondary btn" href="{t["mfile"]}">{t["n"]}-mashq sahifasi →</a><a class="secondary btn" href="masalalar.html?mavzu={t["n"]}">Masalalar bankida ochish →</a></p>'),
         ("lab", "3D laboratoriya", lab_sec(t)),
         ("adabiyot", "Adabiyotlar", ul([f"«Fizika. 8-sinf» o‘quv qo‘llanmasi (yangi talqin), {t['bob']}-bob, {t['n']}-mavzu, {betr(t['bet'], t['bend'])}.", f"«Fizika. 8-sinf. Mashq daftari», {t['n']}-mashq, {betr(t['w']['bet'], t['wend'])}.", "Rasmlar: shu ikki nashrdan; 3D modellar elektron nashr uchun yaratilgan."] + QOSH).replace("<ul", '<ul class="novoice"', 1)),
         ("oqituvchi", "O‘qituvchi uchun", teacher(t))]
    s, toc = numbered(S); assert len(s) == 13
    d = doc(toc, s, pager((prev["file"], f"{prev['n']}. {prev['title']}") if prev else None, (t["mfile"], f"{t['n']}-mashq"))).replace("<ol>", '<ol class="raqam">', 1)
    return page(f"{t['n']}. {t['title']}", strip(plain(z["S"])), "index.html#mavzular", H + d, three=True)


# ================= Mashq sahifasi =================
def mashq_page(t):
    w, z, wr = t["w"], t["z"], t["wrecs"]; i = ORD.index(t["n"]); nxt = TOPICS[i + 1] if i + 1 < len(TOPICS) else None; B = BOBLAR[t["bob"] - 1]; tt = topic_terms(t)
    H = hero([("index.html", "Bosh sahifa"), (f"index.html#bob{t['bob']}", f"{t['bob']}-bob"), (t["file"], f"{t['n']}-mavzu"), (None, f"{t['n']}-mashq")], f"MASHQ DAFTARI · {t['bob']}-BOB", f"{t['n']}-mashq. {w['title']}", z["A"][0],
             [("c", f'<span class="notranslate">{w["id"]}</span>'), ("g", f"Mashq daftari, {betr(w['bet'], t['wend'])}"), ("a", f"{len(wr)} ta topshiriq"), ("v", f"Darslik, {betr(t['bet'], t['bend'])}")], read=True)
    by = {k: [r for r in wr if r["d"] == k] for k in "DAM"}
    note = '<p class="muted">Topshiriqlar daftardagi asl raqami va bandlari bilan berilgan.</p>'
    izoh = "".join(P.blocks(w["izoh"], "W")); es = "".join(P.blocks(w["eslatma"], "W"))
    chk = z["X"][0]
    ref = (f'<h3>{w.get("birt", "O‘zini o‘zi baholash")}</h3>' + "".join(P.blocks(w["bir"], "W")) + f'<textarea class="mtext" data-save="bh:{w["id"]}" rows="2" aria-label="O‘z bahom" placeholder="Qisqa javob yozing"></textarea>') if w["bir"] else ""
    lbl = lambda L: f"Muallif mashqi: daftarda bu mashq uchun alohida {L} topshiriq berilmagan."
    S = [("maqsad", "Ushbu mashqda", f"<p>Siz:</p>{ul([I(x) for x in w['maq']])}{izoh}" + f'<p class="muted">Mavzuni takrorlash kerak bo‘lsa: <a href="{t["file"]}#nazariya">{t["n"]}. {t["title"]}</a>.</p>'),
         ("tushuncha", "Tayanch tushunchalar", (ul([f"<b>{a}</b> — {b}" for a, b in tt]) if tt else "") + "".join(f'<div class="formula">{f}</div>' for f in FORMULA[t["n"]]) + f'<h3>Qisqa tekshiruv</h3><div class="xm" data-xm="tq:{w["id"]}"><p>Bu fikr nima uchun noto‘g‘ri: «{chk[0]}»?</p><textarea class="mtext" rows="1" aria-label="Izohim" placeholder="Bir gapda yozing"></textarea><details class="sol"><summary>Izohni ochish</summary><p>{chk[1]}</p></details></div>'),
         ("diqqat", "Diqqatingizni jamlang!", (note + "".join(map(problem_card, by["D"]))) or lbl("boshlang‘ich")), ("amaliy", "Amaliy topshiriq", "".join(map(problem_card, by["A"])) or lbl("amaliy")), ("murakkab", "Murakkab topshiriq", "".join(map(problem_card, by["M"])) or lbl("murakkab")),
         ("model3d", f"Interaktiv model: mashq rejimi (3D)", model_block(t, "practice")),
         ("tatbiq", "Hayotda qo‘llash", f'<p><span class="chip a">Muallif mashqi</span></p><div class="xm" data-xm="tb:{w["id"]}"><p>{z["A"][0]}</p><textarea class="mtext" rows="3" aria-label="Qarorim va dalilim" placeholder="Qaror: … Dalil: …"></textarea><details class="sol"><summary>Namuna qaror</summary><p>{z["A"][1]}</p></details></div>'),
         ("eslatma", "Eslatma", es + ul(["Avval berilganlarni yozing, birliklarni SI ga keltiring, keyin formulani tanlang.", "Javobni shartdagi sonlar aniqligiga mos yaxlitlang va birligini yozing.", "Natijani formulaga qaytarib qo‘yib tekshiring."]) + "<h3>Ko‘p uchraydigan xatolar</h3>" + ul([f"«{a}» — {b}" for a, b in z["X"][1:]])),
         ("davomi", "Davomi", ref + f'<h3>Umumlashtirish</h3>{ul([x[0].upper() + x[1:] if x[0] not in "<\\" else x for x in z["N"]])}<div class="cards">{card_link(t["file"], "Mavzu", f"{t["n"]}. {t["title"]}", "Mavzuga qaytish")}'
          + (card_link(nxt["file"], "Keyingi mavzu", f"{nxt['n']}. {nxt['title']}", "O‘rganishni davom ettirish") if nxt else card_link("masalalar.html?manba=U", "Yakun", "Umumiy test", "Butun kitob bo‘yicha 15 savol")) + (card_link(f"masalalar.html?bob={t['bob']}&amp;manba=N", "Bob yakuni", f"{t['bob']}-bob nazorati", "7 ta nazorat savoli") if not nxt or nxt["bob"] != t["bob"] else "") + card_link("natijalarim.html", "Natija", "Natijalarim", "Bajarilgan bandlarni ko‘rish") + "</div>")]
    s, toc = numbered(S); assert len(s) == 9
    d = doc(toc, s, pager((t["file"], f"{t['n']}-mavzu"), (nxt["file"], f"{nxt['n']}. {nxt['title']}") if nxt else ("masalalar.html?manba=U", "Umumiy test"))).replace("<ol>", '<ol class="raqam">', 1)
    return page(f"{t['n']}-mashq. {w['title']}", f"Mashq daftari, {t['n']}-mashq: {w['title']}", "index.html#mavzular", H + d, three=True)


def page(title, desc, active, body, three=False, attrs=""):
    return head(title, desc) + header(active) + f'<main id="main"{attrs}>{body}</main>' + footer(three=three)



import sahifalar
sahifalar.init(globals())


def write(name, h, raw=False):
    PAGES[name] = h


def yoz(a):
    """Bitta sahifani belgilab yozadi (alohida jarayonda)."""
    n, h = a
    p = i18n.Page(n, h).mark(); open(os.path.join(OUT, n), "w", encoding="utf-8").write(p.html()); p.soup = None
    return p


def main():
    os.makedirs(OUT, exist_ok=True)  # hech narsa o'chirilmaydi: fayllar ustiga yoziladi
    for t in TOPICS: write(t["file"], topic_page(t)); write(t["mfile"], mashq_page(t))
    for n, h in sahifalar.pages().items(): write(n, h)
    # tarjima qatlami
    pages = []; tm = i18n.TM(ROOT)
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(PAGES.pop("404.html"))
    from multiprocessing import Pool
    with Pool() as pool: pages = pool.map(yoz, PAGES.items(), chunksize=4)
    AKT = ROOT if os.path.isdir(os.path.join(ROOT, "js")) else os.path.dirname(ROOT)  # repozitoriyda bular sayt bilan ildizda
    for d in ("css", "js", "vendor", "img"): shutil.copytree(os.path.join(AKT, d), os.path.join(OUT, d), dirs_exist_ok=True)
    figs(); rep, todo = i18n.emit(ROOT, pages, tm, full_pages=[p.name for p in pages]); i18n.emit_ui(ROOT)
    os.makedirs(os.path.join(OUT, "i18n"), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, "i18n")):
        if f.endswith((".ru.json", ".en.json", "ui.uz.json")): shutil.copy(os.path.join(ROOT, "i18n", f), os.path.join(OUT, "i18n", f))
    for f in ("LICENSE", "LICENSE-CODE", "README.md", ".nojekyll"):
        if os.path.exists(os.path.join(ROOT, f)): shutil.copy(os.path.join(ROOT, f), OUT)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    sahifalar.arxiv(OUT); sahifalar.jadvallar(ROOT, OUT)
    tot = sum(r["n"] for r in rep.values()); print("sahifa:", len(PAGES), "| matn birligi:", tot, "| RU:", sum(r["ru"] for r in rep.values()), "EN:", sum(r["en"] for r in rep.values()))


def figs():
    from PIL import Image
    d = os.path.join(OUT, "img", "kitob"); os.makedirs(d, exist_ok=True); cache = os.path.join(ROOT, ".rasm"); os.makedirs(cache, exist_ok=True)
    for b in range(1, 6): P.FIGS[f"cover{b}"] = os.path.join(P.BOOK, "fig", f"cover{b}.png")
    for n, src in P.FIGS.items():
        c = os.path.join(cache, n + ".webp")
        if not os.path.exists(c):
            im = Image.open(src).convert("RGB"); im.thumbnail((1400, 1400)); im.save(c, quality=82, method=5)
        shutil.copy(c, os.path.join(d, n + ".webp"))


if __name__ == "__main__": main()
