"""8-sinf fizika elektron darsligi sahifalarini generatsiya qilish:  python gen/build.py .
Dizayn va tuzilma: "Umumiy fizika" interaktiv darsligi (github.com/Dadaxon82/Umumiy-fizika) asosida."""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from dastur import MODULES, TOPICS, LABS, AREA
from tours import T as TOURS
from alifbo import html_to_new

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
NT = len(TOPICS)

SIMNAME = {
    "maxwell": "Molekulalarning issiqlik harakati", "calorimeter": "Kalorimetr: issiqlik balansi", "coulomb": "Ikki nuqtaviy zaryad maydoni",
    "circuit": "Elektr zanjiri: tok kuchi, kuchlanish va qarshilik", "kirchhoff": "Tarmoqlangan zanjir", "bfield": "Tokning magnit maydoni",
    "induction": "Elektromagnit induksiya", "snell": "Yorug‘likning sinishi va to‘la ichki qaytish", "lens": "Yupqa linzada tasvir",
}
# Xalqaro o'quv dasturlari va manbalar (mazmun shu talablar asosida yoziladi)
INTL = [
    '<span lang="en">Cambridge Lower Secondary Science curriculum framework (Stages 7–9), Physics strand.</span>',
    '<span lang="en">Cambridge IGCSE™ Physics (0625) syllabus: Thermal physics; Waves; Electricity and magnetism.</span>',
    '<span lang="en">NGSS Middle School Physical Sciences: MS-PS1, MS-PS2, MS-PS3, MS-PS4.</span>',
    '<span lang="en">Hewitt P.G. Conceptual Physics. — Pearson.</span>',
    '<span lang="en">PhET Interactive Simulations, University of Colorado Boulder — phet.colorado.edu.</span>',
]
TODO = '<div class="callout info"><b>Tayyorlanmoqda</b>{}</div>'


def fix_math(html):
    f = lambda m: m.group(0).replace("<", "\\lt ")
    html = re.sub(r"\\\(.*?\\\)", f, html, flags=re.S)
    return re.sub(r"\$\$.*?\$\$", f, html, flags=re.S)


# Oddiy matndagi (formuladan tashqaridagi) "C_k", "ε_max", "U_{z}" kabi belgilar → C<sub>k</sub>.
# Formulalar, kod, skriptlar va teglar ichiga tegilmaydi.
PROTECT = re.compile(r"<script\b.*?</script>|<style\b.*?</style>|<pre\b.*?</pre>|<code\b.*?</code>|<textarea\b.*?</textarea>|<[^>]+>|\$\$.*?\$\$|\\\(.*?\\\)", re.S)
PLAIN_SUB = re.compile(r"(?<![\\A-Za-z])([A-Za-zΑ-Ωα-ω])_(?:\{([^{}<>]+)\}|([A-Za-z0-9À-ž‘’ʻ]+))")


def plain_subs(html):
    rep = lambda m: f"{m.group(1)}<sub>{m.group(2) or m.group(3)}</sub>"
    out, pos = [], 0
    for m in PROTECT.finditer(html):
        out.append(PLAIN_SUB.sub(rep, html[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(PLAIN_SUB.sub(rep, html[pos:]))
    return "".join(out)


# Matndagi yalang'och "<" (masalan, "A < 20") teg deb o'qilmasligi uchun &lt; ga aylantiriladi (skriptlardan tashqari)
SCRIPT_RE = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>)", re.S)


def esc_bare_lt(html):
    parts = SCRIPT_RE.split(html)
    return "".join(p if i % 2 else re.sub(r"<(?=[\s\d=])", "&lt;", p) for i, p in enumerate(parts))


def write(name, html):
    html = html_to_new(plain_subs(esc_bare_lt(fix_math(html))))
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def strip_tags(s):
    return re.sub(r"<[^>]+>|\\\(|\\\)|\\[a-zA-Z]+|[{}$]", "", s)



def todo(t="Bu bo‘lim matni keyingi bosqichda yoziladi."):
    return TODO.format(t)


def sim_block(sim, uid):
    steps = TOURS.get(sim, [])
    lis = "".join(f"<li data-set='{json.dumps(p)}'>{t}</li>" for p, t in steps)
    tour = (f'<div class="tour-bar"><button class="voice-btn" type="button" data-tour="tour-{uid}">{SPEAKER}<span>Ovozli namoyish</span></button>'
            f'<span class="muted" style="font-size:.82rem">Model o‘zi parametrlarni o‘zgartirib, natijani tushuntiradi; so‘ng boshqaruv sizga o‘tadi.</span></div>'
            f'<div class="tour-cap" aria-live="polite"></div><ol class="vh tour-steps" id="tour-{uid}">{lis}</ol>') if steps else ""
    return f'<div class="sim-wrap"><div class="sim-box" data-sim="{sim}"></div>{tour}</div>'


def pager(prev, nxt):
    p = card_link(prev[0], "← Oldingi", prev[1], "") if prev else "<span></span>"
    n = card_link(nxt[0], "Keyingi →", nxt[1], "").replace('class="card"', 'class="card next"') if nxt else "<span></span>"
    return f'<nav class="pager" aria-label="Sahifalar">{p}{n}</nav>'


def mod_of(n):
    for m in MODULES:
        if m[2] <= n <= m[3]:
            return m


def phet_list(items):
    return ul([f'<a href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span lang="en">{name}</span></a>' for name, slug in items])


LESSON_PLAN = table(["Vaqt, daq", "Bosqich", "Faoliyat"], [
    ["0–5", "Kirish", "Muammoli savol yoki qisqa tajriba; oldingi mavzu bilan bog‘lash"],
    ["5–20", "Yangi bilim", "Nazariy qism: hodisa, kattaliklar, birliklar va asosiy formula"],
    ["20–30", "Model / tajriba", "O‘quvchilar natijani avval bashorat qiladi, so‘ng model yoki tajribada tekshiradi"],
    ["30–40", "Mustahkamlash", "Ishlangan misol, juftlikda masala yechish, tipik xatolarni muhokama qilish"],
    ["40–45", "Refleksiya", "Nazorat savollari yoki 3 savolli tezkor test, uyga vazifa"]])


# ---------------- Mavzu sahifalari ----------------
def topic_page(L):
    n = L["n"]
    labs = [b for b in LABS if b["mavzu"] == n]
    sim = L.get("sim")
    toc = [("maqsad", "Maqsad va natijalar"), ("reja", "Reja va tayanch tushunchalar"), ("nazariya", "Nazariy qism"), ("misol", "Ishlangan misollar"),
           ("model", "Interaktiv model"), ("xatolar", "Tipik xato tushunchalar"), ("test", "Nazorat testi"), ("savollar", "Savollar va topshiriqlar"),
           ("adabiyot", "Adabiyotlar"), ("oqituvchi", "O‘qituvchi uchun")]
    S = [sec("maqsad", 1, "Maqsad va kutilayotgan natijalar", f'<p>{L["goal"]}</p>' + todo("Kutilayotgan natijalar (o‘quvchi nimani bila oladi va qila oladi) xalqaro dasturlar asosida yoziladi.")),
         sec("reja", 2, "Reja va tayanch tushunchalar", ul(L["plan"], True) + '<h3>Tayanch tushunchalar</h3><div class="chips">' + "".join(f'<span class="chip c">{t}</span>' for t in L["terms"]) + "</div>"),
         sec("nazariya", 3, "Nazariy qism", "".join(f"<h3>{n}.{k+1}. {h}</h3>{todo('Matn, rasm va formulalar tayyorlanmoqda.')}" for k, h in enumerate(L["plan"]))),
         sec("misol", 4, "Ishlangan misollar", todo("Ikki-uchta ishlangan misol: shart, yechim (yashirin) va javobni tekshirish."))]
    model = (f"<h3>{SIMNAME[sim]}</h3>" + sim_block(sim, f"m{n}") + '<p class="muted" style="font-size:.85rem">Model o‘quv maqsadida soddalashtirilgan. Natijani tajriba va nazariya bilan solishtiring.</p>') if sim else todo("Ushbu mavzu uchun interaktiv model tayyorlanmoqda.")
    if L.get("phet"):
        model += "<h3>Qo‘shimcha virtual laboratoriya (PhET, Kolorado universiteti)</h3>" + phet_list(L["phet"])
    S.append(sec("model", 5, "Interaktiv model", model))
    S.append(sec("xatolar", 6, "Tipik xato tushunchalar", todo("«Noto‘g‘ri tasavvur — to‘g‘ri tushuncha» jadvali.")))
    S.append(sec("test", 7, "Nazorat testi (o‘z-o‘zini tekshirish)", todo("10 savolli test: javob tanlanganda izoh chiqadi.")))
    rel = ("<h3>Bog‘liq laboratoriya ishlari</h3>" + ul([f'<a href="lab{b["n"]}.html">{b["n"]}-laboratoriya ishi. {b["title"]}</a>' for b in labs])) if labs else ""
    S.append(sec("savollar", 8, "Savollar va topshiriqlar", todo("Nazorat savollari, masalalar va uyga vazifa.") + rel))
    S.append(sec("adabiyot", 9, "Adabiyotlar va xalqaro dasturlar", ul(INTL)))
    S.append(f'<section class="doc-sec teacher-note" id="oqituvchi"><h2>O‘qituvchi uchun: 45 daqiqalik dars rejasi</h2>{LESSON_PLAN}</section>')
    prev = (f"mavzu{n-1}.html", f"{n-1}-mavzu") if n > 1 else ("annotatsiya.html", "Darslik haqida")
    nxt = (f"mavzu{n+1}.html", f"{n+1}-mavzu") if n < NT else ("laboratoriya.html", "Laboratoriya ishlariga kirish")
    r, mname, *_ = mod_of(n)
    chips = [("c", f"{n}-mavzu"), ("", "1 dars (45 daqiqa)"), ("v", f"{r}. {mname}")]
    body = (head(f"{n}-mavzu: {strip_tags(L['short'])}", strip_tags(L["goal"])[:160]) + header("index.html#mavzular") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#mavzular", "Mavzular"), ("", f"{n}-mavzu")], f"{n}-mavzu · {r} bo‘lim", L["title"], "", chips, read="maqsad,reja,nazariya")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer(sims=bool(sim)))
    write(f"mavzu{n}.html", body)


# ---------------- Laboratoriya sahifalari ----------------
SAFETY = {
    "issiq": ["Qaynoq suv va qizdirilgan jismlarni faqat qisqich bilan ushlang.", "Isitgichni suvsiz yoqmang; shnur va vilkaning butunligini tekshiring.", "Termometr singanda darhol o‘qituvchiga xabar bering."],
    "elektr": ["Zanjirni faqat manba o‘chirilgan holda yig‘ing; o‘qituvchi tekshirmaguncha tokni ulamang.", "Ampermetrni ketma-ket, voltmetrni parallel ulang.", "Izolyatsiyasi shikastlangan simlardan foydalanmang; ish tugagach manbani o‘chiring."],
    "optika": ["Lazer yoki yorqin nurni ko‘zga yo‘naltirmang.", "Linza va shisha plastinka sirtini barmoq bilan ushlamang — faqat chetidan tuting.", "Lampa qiziydi: uni sovigandan keyin siljiting."],
}
SAFETY["magnit"] = SAFETY["elektr"]


def lab_page(b):
    n, sim = b["n"], b.get("sim")
    toc = [("maqsad", "Ishning maqsadi"), ("jihoz", "Asbob va jihozlar"), ("nazariy", "Nazariy asos"), ("tartib", "Bajarish tartibi"), ("jadval", "O‘lchash jadvali"),
           ("hisob", "Hisoblash va xulosa"), ("model", "Virtual model"), ("savollar", "Nazorat savollari"), ("xavfsizlik", "Xavfsizlik"), ("hisobot", "Hisobot")]
    m = b["mavzu"]
    empty = [[""] * len(b["cols"]) for _ in range(3)]
    S = [sec("maqsad", 1, "Ishning maqsadi", f'<p>{b["goal"]}</p><p class="muted">Nazariy asos: <a href="mavzu{m}.html">{m}-mavzu</a>. Hajmi: 1 dars (45 daqiqa).</p><div class="callout info"><b>Tayyorgarlik</b>Darsdan oldin nazariy asosni o‘qing va o‘lchash jadvalini daftarga chizib keling. O‘lchash qoidalari: <a href="laboratoriya.html#xatolik">laboratoriya ishlariga kirish</a>.</div>'),
         sec("jihoz", 2, "Asbob va jihozlar", ul(b["equip"])),
         sec("nazariy", 3, "Nazariy asos", todo("Ish uchun zarur formula va tushunchalar.")),
         sec("tartib", 4, "Ishni bajarish tartibi", todo("Qadamma-qadam bajarish tartibi va qurilma sxemasi.")),
         sec("jadval", 5, "O‘lchash natijalari jadvali", '<p class="muted">Jadvalni daftaringizga ko‘chiring va o‘lchagan qiymatlaringizni yozing.</p>' + table(b["cols"], empty)),
         sec("hisob", 6, "Natijalarni hisoblash va xulosa", todo("Hisoblash namunasi, xatolikni baholash va xulosa yozish bo‘yicha ko‘rsatma.")),
         sec("model", 7, "Virtual model (tayyorgarlik va tekshiruv uchun)", (sim_block(sim, f"l{n}") + '<p class="muted" style="font-size:.85rem">Virtual model haqiqiy tajribaning o‘rnini bosmaydi: undan bashorat qilish va natijangizni tekshirish uchun foydalaning.</p>') if sim else todo("Ushbu ish uchun virtual model tayyorlanmoqda.")),
         sec("savollar", 8, "Nazorat savollari", todo()),
         sec("xavfsizlik", 9, "Xavfsizlik texnikasi", ul(SAFETY[b["area"]] + ["Laboratoriyada ovqatlanish va ruxsatsiz asbobni yoqish taqiqlanadi."])),
         sec("hisobot", 10, "Hisobot", ul(["Ish nomi, maqsadi, asbob va jihozlar", "Qurilma (zanjir) sxemasi", "O‘lchash natijalari jadvali (birliklari bilan)", "Hisoblash va natija", "Xulosa: natija nazariyaga mos keladimi, xatolik sabablari"], True))]
    prev = (f"lab{n-1}.html", f"{n-1}-laboratoriya") if n > 1 else ("laboratoriya.html", "Laboratoriyaga kirish")
    nxt = (f"lab{n+1}.html", f"{n+1}-laboratoriya") if n < len(LABS) else ("index.html#mavzular", "Mavzular")
    chips = [("c", f"L{n}"), ("", "1 dars (45 daqiqa)"), ("v", AREA[b["area"]]), ("a", f"{m}-mavzu")]
    body = (head(f"{n}-laboratoriya ishi: {strip_tags(b['title'])}", strip_tags(b["goal"])[:160]) + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", f"L{n}")], f"{n}-laboratoriya ishi", b["title"], "", chips, read="maqsad,jihoz")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer(sims=bool(sim)))
    write(f"lab{n}.html", body)


def lab_intro_page():
    secs = [
        ("olchash", "O‘lchash va o‘lchov asboblari", "<p>Har bir o‘lchov asbobining <b>o‘lchash chegarasi</b> va <b>bo‘lim qiymati</b> bor. Bo‘lim qiymati — shkaladagi ikki qo‘shni chiziq orasiga to‘g‘ri keladigan kattalik: ikki raqamli chiziq qiymatlari farqini ular orasidagi bo‘limlar soniga bo‘lib topiladi.</p>" + ul(["O‘lchashni boshlashdan oldin asbobning chegarasi va bo‘lim qiymatini aniqlang.", "Shkalaga tik qarab o‘qing (parallaks xatosidan saqlaning).", "Natijani doimo birligi bilan yozing."])),
        ("xatolik", "O‘lchash xatoliklari", "<p>Hech bir o‘lchash mutlaq aniq emas. Asbob xatoligi odatda bo‘lim qiymatining yarmiga teng deb olinadi. Natija \\(x = x_{o‘l} \\pm \\Delta x\\) ko‘rinishida yoziladi, nisbiy xatolik \\(\\varepsilon = \\Delta x / x \\cdot 100\\%\\).</p>" + ul(["O‘lchashni bir necha marta takrorlang va o‘rtacha qiymatni oling.", "Keskin farq qiladigan natijani qayta tekshiring."])),
        ("grafik", "Jadval va grafik", "<p>Natijalar jadvalga yoziladi: har bir ustun sarlavhasida kattalik va uning birligi ko‘rsatiladi. Grafikda o‘qlar nomlanadi, masshtab tanlanadi va nuqtalar orqali silliq chiziq o‘tkaziladi.</p>"),
        ("xavfsizlik", "Xavfsizlik qoidalari", ul(SAFETY["issiq"] + SAFETY["elektr"] + SAFETY["optika"])),
        ("hisobot", "Hisobot tuzilishi", ul(["Ish nomi va maqsadi", "Asbob va jihozlar", "Sxema yoki chizma", "O‘lchash jadvali", "Hisoblash", "Xulosa"], True)),
    ]
    toc = [(i, t) for i, t, _ in secs]
    S = [sec(i, k + 1, t, b) for k, (i, t, b) in enumerate(secs)]
    body = (head("Laboratoriya ishlariga kirish", "O‘lchash, xatoliklar, jadval va grafik, xavfsizlik va hisobot talablari") + header("laboratoriya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", "Kirish")], f"Laboratoriya praktikumi · {len(LABS)} ta ish", "Laboratoriya ishlariga kirish: o‘lchash va xavfsizlik", "Fizik kattaliklarni o‘lchash, xatoliklarni baholash, jadval va grafik, xavfsizlik qoidalari va hisobot talablari.", [("c", f"{len(LABS)} ta ish")], read="olchash,xatolik")
            + doc(toc, S, pager(("index.html#laboratoriya", "Laboratoriya ishlari"), ("lab1.html", "1-laboratoriya"))) + "</main>" + footer())
    write("laboratoriya.html", body)


def annot_page():
    rows = [[f"{r}. {name}", f"{a}–{z}", len([b for b in LABS if a <= b["mavzu"] <= z]), f'<span lang="en">{intl}</span>'] for r, name, a, z, intl in MODULES]
    secs = [
        ("haqida", "Darslik haqida", f"<p>«Fizika 8» — umumiy o‘rta ta’lim maktablarining 8-sinf o‘quvchilari uchun interaktiv elektron darslik. Darslik {len(MODULES)} bo‘lim, {NT} ta mavzu va {len(LABS)} ta laboratoriya ishidan iborat; har bir mavzuda nazariya, ishlangan misollar, interaktiv model, tipik xatolar tahlili, o‘z-o‘zini tekshirish testi va o‘qituvchi uchun dars rejasi bor.</p>"),
        ("tuzilma", "Tuzilma va xalqaro dasturlarga muvofiqlik", table(["Bo‘lim", "Mavzular", "Lab. ishlari", "Xalqaro dasturdagi mos bo‘lim"], rows)),
        ("tamoyil", "Xalqaro talablar asosidagi tamoyillar", ul([
            "<b>Tadqiqotga asoslangan o‘qitish</b> (inquiry-based learning): o‘quvchi avval bashorat qiladi, so‘ng model yoki tajribada tekshiradi.",
            "<b>Ilmiy savodxonlik</b> (PISA): hodisani ilmiy tushuntirish, tajriba rejalash, ma’lumotlarni tahlil qilish.",
            "<b>O‘lchash madaniyati</b>: SI birliklari, bo‘lim qiymati, xatolikni baholash, jadval va grafik.",
            "<b>Tipik xato tushunchalar</b> bilan maqsadli ishlash va formativ baholash (o‘z-o‘zini tekshirish testlari).",
            "<b>Hamma uchun ochiqlik</b>: ovozli o‘qish, kun/tun rejimi, klaviatura bilan boshqaruv, UZ/RU/EN tarjima."])),
        ("manbalar", "Xalqaro dasturlar va manbalar", ul(INTL)),
    ]
    S = [sec(i, k + 1, t, b) for k, (i, t, b) in enumerate(secs)]
    body = (head("Darslik haqida", "8-sinf fizika elektron darsligining tuzilmasi va xalqaro dasturlarga muvofiqligi") + header("annotatsiya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Darslik haqida")], "Annotatsiya", "Darslik haqida va xalqaro talablarga muvofiqlik", "", [("c", f"{NT} mavzu"), ("", f"{len(LABS)} laboratoriya ishi"), ("v", "8-sinf")])
            + doc([(i, t) for i, t, _ in secs], S, pager(None, ("mavzu1.html", "1-mavzu"))) + "</main>" + footer())
    write("annotatsiya.html", body)


# ---------------- Bosh sahifa ----------------
_IC = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
FEAT_IC = {
    "lec": _IC + '<path d="M24 7 41 14.5 24 22 7 14.5Z"/><path d="M7 14.5V19L24 26.5 41 19v-4.5"/><path d="M7 23.5V28L24 35.5 41 28v-4.5"/><path d="M7 32.5V37L24 44.5 41 37v-4.5"/></svg>',
    "lab": _IC + '<path d="M18 6h12M20.5 6v13L9.6 37.4A3.8 3.8 0 0 0 12.9 43h22.2a3.8 3.8 0 0 0 3.3-5.6L27.5 19V6"/><path d="M13.6 31h20.8"/><circle cx="20" cy="36.6" r="1.7" fill="currentColor" stroke="none"/><circle cx="27.6" cy="35" r="1.3" fill="currentColor" stroke="none"/><circle cx="24.4" cy="39.7" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "mt": _IC + '<rect x="9" y="6" width="30" height="37" rx="4.5"/><path d="M15.5 16.5l2.6 2.6 4.6-5M27 16.5h6"/><path d="M15.5 26.5l2.6 2.6 4.6-5M27 26.5h6"/><path d="M16 36h17"/></svg>',
    "sim": _IC + '<rect x="4.5" y="7" width="39" height="27" rx="3.5"/><path d="M17 42h14M24 34v8"/><path d="M10 21c2.5 0 3.2-7 6.4-7s3.9 14 7.6 14 4.4-14 7.6-14 3.6 7 6.4 7"/></svg>',
}


def index_page():
    mods = ""
    for r, name, a, z, _ in MODULES:
        cards = "".join(card_link(f"mavzu{L['n']}.html", f"{L['n']}-mavzu", L["short"], strip_tags(L["goal"])[:115] + "…") for L in TOPICS if a <= L["n"] <= z)
        mods += f'<h3 class="mod-h" style="margin:1.6rem 0 .8rem">{r}. {name} <span class="muted" style="font-weight:500;font-size:.9rem">· {a}–{z}-mavzular</span></h3><div class="grid grid-3">{cards}</div>'
    lab_cards = card_link("laboratoriya.html", "Kirish", "O‘lchash, xatoliklar va xavfsizlik", "Laboratoriya ishlaridan oldin o‘qiladi: bo‘lim qiymati, xatolik, jadval, grafik, hisobot.")
    lab_cards += "".join(card_link(f"lab{b['n']}.html", f"L{b['n']}", b["title"], f"{AREA[b['area']]} · {b['mavzu']}-mavzu") for b in LABS)
    nsim = len({L["sim"] for L in TOPICS if L.get("sim")})
    steps = [("1", "Savol va bashorat", "Muammoli savol: o‘quvchi natijani oldindan taxmin qiladi."), ("2", "Nazariya", "Hodisa, kattaliklar, birliklar va asosiy qonun sodda tilda tushuntiriladi."),
             ("3", "Interaktiv model", "Parametrlarni o‘zgartiring, bashoratingizni tekshiring."), ("4", "Masala", "Ishlangan misollar va tipik xatolar tahlili."),
             ("5", "Laboratoriya", "O‘lchash, jadval, grafik va xulosa."), ("6", "O‘z-o‘zini tekshirish", "Nazorat testi va savollar: nimani o‘rgandim?")]
    st = "".join(f'<article class="card"><span class="badge">QADAM {a}</span><h3>{b}</h3><p class="muted">{c}</p></article>' for a, b, c in steps)
    feats = [("lec", "#mavzular", "01", f"{NT} ta mavzu", f"{len(MODULES)} bo‘lim: issiqlik, agregat holatlar, elektr, elektromagnetizm, yorug‘lik."),
             ("lab", "#laboratoriya", "02", f"{len(LABS)} ta laboratoriya ishi", "Asbob-jihozlar, bajarish tartibi, o‘lchash jadvali va xavfsizlik."),
             ("sim", "#simulyatorlar", "03", f"{nsim} ta interaktiv model", "Brauzerda ishlaydi, ovozli namoyish bilan; PhET havolalari."),
             ("mt", "annotatsiya.html", "04", "Xalqaro talablar", "Cambridge, IGCSE va NGSS dasturlariga muvofiq tuzilma.")]
    fc = "".join(f'<a class="card feat" href="{h}"><span class="feat-ic">{FEAT_IC[i]}</span><div class="feat-head"><div class="feat-n">{n}</div><h3>{t}</h3></div><p>{d}</p></a>' for i, h, n, t, d in feats)
    html = head("Bosh sahifa", f"Fizika 8 — 8-sinf o‘quvchilari uchun xalqaro talablar asosidagi interaktiv elektron darslik: {NT} mavzu, {len(LABS)} laboratoriya ishi, interaktiv modellar.", body_cls="home") + header() + f"""<main id="main">
<section class="hero-lab"><div class="hero-photo" aria-hidden="true"><img src="img/hero-lab.webp" alt="" width="882" height="392" fetchpriority="high"></div><div class="container"><div class="eyebrow">Umumiy o‘rta ta’lim · 8-sinf · Fizika</div><h1>Issiqlik, elektr va yorug‘likni kashf eting.</h1></div></section>
<section class="intro"><div class="container"><p class="lead">Xalqaro talablar asosidagi ochiq interaktiv elektron darslik: har bir mavzu ovozli o‘qiladi, har bir qonunni brauzerdagi modelda sinab ko‘rish va laboratoriyada o‘lchab tekshirish mumkin.</p>
<div class="grid grid-4 feat-cards">{fc}</div></div></section>
<section id="darslik" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Darslik haqida</div><h2>Annotatsiya va laboratoriyaga kirish</h2><p class="muted">Darslik tuzilmasi Cambridge Lower Secondary, Cambridge IGCSE Physics va NGSS dasturlari bilan solishtirilgan.</p></div><div class="grid grid-3">
{card_link("annotatsiya.html", "Kirish", "Darslik haqida va xalqaro standartlar", "Tuzilma, o‘qitish tamoyillari va xalqaro dasturlarga muvofiqlik jadvali.")}
{card_link("laboratoriya.html", "Laboratoriya", "O‘lchash va xavfsizlik", "Bo‘lim qiymati, xatoliklar, jadval va grafik, xavfsizlik qoidalari, hisobot.")}
{card_link("#model", "O‘quv modeli", "Har bir mavzu — olti qadam", "Savol, nazariya, model, masala, laboratoriya va o‘z-o‘zini tekshirish.")}
</div></div></section>
<section id="model" class="section"><div class="container"><div class="section-head"><div class="eyebrow">O‘quv modeli</div><h2>Har bir mavzu bo‘yicha olti qadam</h2><p class="muted">Nazariya, interaktiv model, masala va laboratoriya tajribasi bitta o‘quv sikliga birlashtirilgan.</p></div><div class="grid grid-3">{st}</div></div></section>
<section id="mavzular" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Mavzular</div><h2>{NT} ta mavzu — {len(MODULES)} bo‘lim</h2><p class="muted">Har bir mavzu sahifasida “Tinglash” tugmasi bor: matn ovozda o‘qiladi.</p></div>{mods}</div></section>
<section id="laboratoriya" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Laboratoriya ishlari</div><h2>{len(LABS)} ta laboratoriya ishi</h2><p class="muted">Har birida asbob-jihozlar, bajarish tartibi, o‘lchash jadvali, virtual model va xavfsizlik qoidalari.</p></div><div class="grid grid-3">{lab_cards}</div></div></section>
<section id="simulyatorlar" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Interaktiv modellar</div><h2>Fizik jarayonlar simulyatorlari</h2><p class="muted">Quyida ikkita model; qolganlari mavzu sahifalarida.</p></div>
{sim_block("calorimeter", "i1")}<div style="margin-top:1.4rem">{sim_block("lens", "i2")}</div></div></section>
<section id="muallif" class="section"><div class="container"><div class="card author-card" style="grid-template-columns:260px minmax(0,1fr)"><img class="author-photo" src="img/muallif.webp" alt="{AUTHOR} — muallif surati" width="293" height="219" loading="lazy" style="aspect-ratio:auto;object-fit:contain"><div class="author-info"><div class="eyebrow">Muallif</div><h2>{AUTHOR}</h2><p class="muted">«Fizika 8» interaktiv elektron darsligi muallifi.</p></div></div></div></section>
</main>""" + footer(sims=True)
    write("index.html", html)


def notfound():
    hash_fix = '''<script>document.querySelectorAll('a[href^="#"]').forEach(function(a){a.href=location.href.split('#')[0]+a.getAttribute('href');});</script>'''
    html = head("Sahifa topilmadi", "404").replace('<meta charset="UTF-8">', '<meta charset="UTF-8"><base href="/8-Fizika/">', 1) + header() + '<main id="main">' + hero([("index.html", "Bosh sahifa")], "404", "Sahifa topilmadi", "So‘ralgan sahifa mavjud emas yoki ko‘chirilgan. Bosh sahifaga qayting.", []) + "</main>" + hash_fix + footer()
    write("404.html", html)


if __name__ == "__main__":
    assert [L["n"] for L in TOPICS] == list(range(1, NT + 1)) and [b["n"] for b in LABS] == list(range(1, len(LABS) + 1))
    assert all(L.get("sim", "maxwell") in SIMNAME for L in TOPICS) and all(b.get("sim", "lens") in SIMNAME for b in LABS)
    for L in TOPICS: topic_page(L)
    for b in LABS: lab_page(b)
    lab_intro_page(); annot_page(); index_page(); notfound()
    print(f"Tayyor: {NT} mavzu, {len(LABS)} laboratoriya, index, annotatsiya, laboratoriya, 404")
