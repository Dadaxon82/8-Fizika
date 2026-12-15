"""8-sinf fizika elektron darsligi sahifalarini generatsiya qilish:  python gen/build.py .
Dizayn va tuzilma: "Umumiy fizika" interaktiv darsligi (github.com/Dadaxon82/Umumiy-fizika) asosida;
mazmun tartibi — 8-sinf fizika taqvim-mavzu rejasi (68 dars)."""
import os, sys, re, json, random
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from mk import C
from dastur import MODULES, TOPICS, LABS, AREA, PLAN, KIND, dars_num
from tours import T as TOURS
from alifbo import html_to_new

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
NT = len(TOPICS)

SIMNAME = {
    "coulomb": "Ikki nuqtaviy zaryad maydoni", "circuit": "Elektr zanjiri: tok kuchi, kuchlanish va qarshilik", "kirchhoff": "Tarmoqlangan zanjir",
    "capacitor": "Kondensatorning zaryadlanishi", "vacdiode": "Vakuum diodning volt-amper tavsifi", "bfield": "Tokning magnit maydoni",
}
# Xalqaro o'quv dasturlari va manbalar
INTL = [
    '<span lang="en">Cambridge IGCSE™ Physics (0625) syllabus, Topic 4: Electricity and magnetism.</span>',
    '<span lang="en">Cambridge Lower Secondary Science curriculum framework (Stages 7–9): Physics — electricity and magnetism.</span>',
    '<span lang="en">NGSS Middle School Physical Sciences: MS-PS2 Motion and Stability: Forces and Interactions; MS-PS3 Energy.</span>',
    '<span lang="en">Hewitt P.G. Conceptual Physics. — Pearson.</span>',
    '<span lang="en">OpenStax. Physics (High School). — Houston: OpenStax, Rice University (ochiq darslik).</span>',
    '<span lang="en">PhET Interactive Simulations, University of Colorado Boulder — phet.colorado.edu.</span>',
]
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




def shuffled_quiz(items, seed):
    rnd = random.Random(seed); out = []
    for q, opts, a, ex in items:
        idx = list(range(len(opts))); rnd.shuffle(idx)
        out.append((q, [opts[i] for i in idx], idx.index(a), ex))
    return out


def sim_block(sim, uid):
    steps = TOURS.get(sim, [])
    lis = "".join(f"<li data-set='{json.dumps(p)}'>{t}</li>" for p, t in steps)
    tour = (f'<div class="tour-bar"><button class="voice-btn" type="button" data-tour="tour-{uid}">{SPEAKER}<span>Ovozli namoyish</span></button>'
            f'<span class="muted" style="font-size:.82rem">Model o‘zi parametrlarni o‘zgartirib, natijani tushuntiradi; so‘ng boshqaruv sizga o‘tadi.</span></div>'
            f'<div class="tour-cap" aria-live="polite"></div><ol class="vh tour-steps" id="tour-{uid}">{lis}</ol>') if steps else ""
    return f'<div class="sim-wrap"><div class="sim-box" data-sim="{sim}"></div>{tour}</div>'


def app_block(code, title):
    """Taqvim-mavzu reja bo'yicha interaktiv dars (interaktiv/<kod>.html) — sahifaga joylangan holda."""
    return (f'<div class="sim-wrap"><iframe src="interaktiv/{code}.html" loading="lazy" title="{esc(strip_tags(title))} — interaktiv dars" '
            f'style="display:block;width:100%;height:min(85vh,920px);border:1px solid var(--line,#cbd5e1);border-radius:14px;background:#fff"></iframe>'
            f'<p class="muted" style="font-size:.85rem;margin-top:.5rem">Animatsiyalar, tajriba modellari va mustahkamlash savollari. '
            f'<a href="interaktiv/{code}.html" target="_blank" rel="noopener">To‘liq ekranda ochish ↗</a></p></div>')


def pager(prev, nxt):
    p = card_link(prev[0], "← Oldingi", prev[1], "") if prev else "<span></span>"
    n = card_link(nxt[0], "Keyingi →", nxt[1], "").replace('class="card"', 'class="card next"') if nxt else "<span></span>"
    return f'<nav class="pager" aria-label="Sahifalar">{p}{n}</nav>'


def mod_of(d):
    for m in MODULES:
        if m[2] <= d <= m[3]:
            return m


def phet_list(items):
    return ul([f'<a href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span lang="en">{name}</span></a>' for name, slug in items])


# Har bir dars kodi qaysi sahifada yoritiladi (mavzu va laboratoriya sahifalari; qolganlari — interaktiv ilova)
PAGE = {f"dars{L['dars']}": f"mavzu{L['n']}.html" for L in TOPICS}
PAGE.update({f"dars{b['dars']}": f"{b['slug']}.html" for b in LABS})


def page_of(code):
    return PAGE.get(code, f"interaktiv/{code}.html")


def next_practice(code):
    """Mavzudan keyingi «Masalalar yechish» yoki nazorat darsi (rejadagi tartib bo'yicha)."""
    i = [c for c, _, _ in PLAN].index(code)
    return [(c, k, t) for c, k, t in PLAN[i + 1:i + 6] if k in "mn"][:2]


LESSON_PLAN = table(["Vaqt, daq", "Bosqich", "Faoliyat"], [
    ["0–5", "Kirish", "Muammoli savol yoki qisqa namoyish; oldingi mavzu bilan bog‘lash (Reja bo‘limi)"],
    ["5–20", "Yangi bilim", "Nazariy qism: hodisa, kattaliklar, birliklar va asosiy formula; o‘quvchilar bilan birga keltirib chiqarish"],
    ["20–30", "Interaktiv dars", "O‘quvchilar natijani avval bashorat qiladi, so‘ng interaktiv model yoki tajribada tekshiradi"],
    ["30–40", "Mustahkamlash", "Ishlangan misollar, juftlikda masala yechish, tipik xato tushunchalarni muhokama qilish"],
    ["40–45", "Refleksiya", "Nazorat testi (5 savol) va uyga vazifa (Savollar va topshiriqlar bo‘limi)"]])


# ---------------- Mavzu sahifalari ----------------
def topic_page(L):
    n, d = L["n"], L["dars"]
    code = f"dars{d}"
    labs = [b for b in LABS if d in b["mavzu"]]
    toc = [("maqsad", "Maqsad va natijalar"), ("reja", "Reja va tayanch tushunchalar"), ("nazariya", "Nazariy qism"), ("misol", "Ishlangan misollar"),
           ("model", "Interaktiv dars"), ("xatolar", "Tipik xato tushunchalar"), ("test", "Nazorat testi"), ("savollar", "Savollar va topshiriqlar"),
           ("adabiyot", "Adabiyotlar"), ("oqituvchi", "O‘qituvchi uchun")]
    S = [sec("maqsad", 1, "Maqsad va kutilayotgan natijalar", f'<p>{L["goal"]}</p><h3>Darsdan so‘ng o‘quvchi:</h3>{ul(L["outcomes"])}'),
         sec("reja", 2, "Reja va tayanch tushunchalar", ul([h for h, _ in L["theory"]], True) + '<h3>Tayanch tushunchalar</h3><div class="chips">' + "".join(f'<span class="chip c">{t}</span>' for t in L["terms"]) + "</div>"),
         sec("nazariya", 3, "Nazariy qism", "".join(f"<h3>{n}.{k+1}. {h}</h3>{b}" for k, (h, b) in enumerate(L["theory"])))]
    exh = "".join(f'<div class="example"><div class="ex-h">{k+1}-misol. {et}</div><div class="ex-b"><p><b>Shart.</b> {eg}</p><details><summary>Yechimni ko‘rsatish</summary><p>{es}</p></details></div></div>' for k, (et, eg, es) in enumerate(L["examples"]))
    S.append(sec("misol", 4, "Ishlangan misollar", exh + C("Mustaqil tekshiring", "Avval yechimni ochmasdan o‘zingiz yeching. So‘ng javobni solishtiring: birliklar (SI) va kattalik tartibi to‘g‘rimi?")))
    model = f"<h3>Interaktiv dars: {L['title']}</h3>" + app_block(code, L["title"])
    if L.get("sim"):
        model += f"<h3>Qo‘shimcha model: {SIMNAME[L['sim']]}</h3>" + sim_block(L["sim"], f"m{n}")
    if L.get("phet"):
        model += "<h3>Virtual laboratoriya (PhET, Kolorado universiteti)</h3>" + phet_list(L["phet"])
    S.append(sec("model", 5, "Interaktiv dars va modellar", model))
    S.append(sec("xatolar", 6, "Tipik xato tushunchalar", table(["Noto‘g‘ri tasavvur", "To‘g‘ri tushuncha"], L["mistakes"])))
    S.append(sec("test", 7, f"Nazorat testi ({len(L['quiz'])} savol, o‘z-o‘zini tekshirish)", quiz(shuffled_quiz(L["quiz"], 1000 + n), f"m{n}")))
    rel = ""
    if labs:
        rel += "<h3>Bog‘liq laboratoriya va amaliy ishlar</h3>" + ul([f'<a href="{b["slug"]}.html">{lab_name(b)}. {b["title"]}</a>' for b in labs])
    pr = next_practice(code)
    if pr:
        rel += "<h3>Mustahkamlash va nazorat</h3>" + ul([f'<a href="interaktiv/{c}.html">{t}</a> — {KIND[k].lower()}, interaktiv' for c, k, t in pr])
    S.append(sec("savollar", 8, "Savollar va topshiriqlar", ul(L["questions"], True) + rel))
    S.append(sec("adabiyot", 9, "Adabiyotlar va xalqaro dasturlar", ul(["O‘zbekiston Respublikasi umumiy o‘rta ta’lim maktablarining 8-sinfi uchun «Fizika» darsligi va taqvim-mavzu reja (amaldagi nashr)."] + INTL)))
    S.append(f'<section class="doc-sec teacher-note" id="oqituvchi"><h2>O‘qituvchi uchun: 45 daqiqalik dars rejasi</h2>{LESSON_PLAN}</section>')
    prev = (f"mavzu{n-1}.html", f"{n-1}-mavzu") if n > 1 else ("annotatsiya.html", "Darslik haqida")
    nxt = (f"mavzu{n+1}.html", f"{n+1}-mavzu") if n < NT else ("reja.html", "Taqvim-mavzu reja")
    r, mname, *_ = mod_of(int(str(d).rstrip("b")))
    chips = [("c", f"{n}-mavzu"), ("", f"{d}-dars · 45 daqiqa"), ("v", f"{r} chorak. {mname}")]
    body = (head(f"{n}-mavzu: {strip_tags(L['short'])}", strip_tags(L["goal"])[:160]) + header("index.html#mavzular") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#mavzular", "Mavzular"), ("", f"{n}-mavzu")], f"{n}-mavzu · {r} chorak", L["title"], "", chips, read="maqsad,reja,nazariya,misol")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer(sims=bool(L.get("sim"))))
    write(f"mavzu{n}.html", body)


# ---------------- Laboratoriya va amaliy ishlar ----------------
SAFETY = {
    "elektr": ["Zanjirni faqat manba o‘chirilgan (kalit ochiq) holda yig‘ing va o‘zgartiring; o‘qituvchi tekshirmaguncha tokni ulamang.", "Ampermetrni ketma-ket, voltmetrni parallel ulang; asbob o‘lchash chegarasidan oshirmang.", "Reostatni ish boshida maksimal qarshilikka qo‘ying.", "Izolyatsiyasi shikastlangan simlardan foydalanmang; ho‘l qo‘l bilan ishlamang; ish tugagach manbani o‘chiring."],
    "magnit": ["Zanjirni kalit ochiq holda yig‘ing; tokni uzoq vaqt yoqib qo‘ymang — g‘altak qizib ketadi.", "Ampermetrni ketma-ket ulang, reostatni maksimal qarshilikdan boshlang.", "Kuchli magnitlarni telefon, bank kartasi va kompyuterdan uzoq tuting.", "Qizigan sim va o‘zakka tegmang."],
}


def lab_name(b):
    return f"{b['num']}-laboratoriya ishi" if b["kind"] == "l" else f"{b['num']}-amaliy mashg‘ulot"


def lab_page(b, i):
    toc = [("maqsad", "Ishning maqsadi"), ("jihoz", "Asbob va jihozlar"), ("nazariy", "Nazariy asos"), ("tartib", "Bajarish tartibi"), ("jadval", "O‘lchash jadvali"),
           ("hisob", "Hisoblash va xulosa"), ("model", "Interaktiv laboratoriya"), ("savollar", "Nazorat savollari"), ("xavfsizlik", "Xavfsizlik"), ("hisobot", "Hisobot")]
    th = [L for L in TOPICS if L["dars"] in b["mavzu"]]
    theory_links = ", ".join(f'<a href="mavzu{L["n"]}.html">{L["n"]}-mavzu ({L["short"]})</a>' for L in th)
    model = app_block(f"dars{b['dars']}", b["title"])
    if b.get("sim"):
        model += f"<h3>Qo‘shimcha model: {SIMNAME[b['sim']]}</h3>" + sim_block(b["sim"], f"l{i}")
    model += '<p class="muted" style="font-size:.85rem">Virtual laboratoriya haqiqiy tajribaning o‘rnini bosmaydi: undan tayyorgarlik, bashorat va natijani tekshirish uchun foydalaning.</p>'
    S = [sec("maqsad", 1, "Ishning maqsadi", f'<p>{b["goal"]}</p><p class="muted">Nazariy asos: {theory_links}. Hajmi: 1 dars (45 daqiqa), taqvim-mavzu reja bo‘yicha {b["dars"]}-dars.</p>' + C("Tayyorgarlik", 'Darsdan oldin nazariy asos va bajarish tartibini o‘qing, o‘lchash jadvalini daftarga chizib keling. O‘lchash qoidalari: <a href="laboratoriya.html#xatolik">laboratoriya ishlariga kirish</a>.')),
         sec("jihoz", 2, "Asbob va jihozlar", ul(b["equip"])),
         sec("nazariy", 3, "Nazariy asos", b["theory"]),
         sec("tartib", 4, "Ishni bajarish tartibi", ul(b["steps"], True)),
         sec("jadval", 5, "O‘lchash natijalari jadvali", '<p class="muted">Quyida namunaviy (o‘quv) natijalar. Hisobotda o‘zingiz o‘lchagan qiymatlarni yozing.</p>' + table(b["cols"], b["sample"])),
         sec("hisob", 6, "Natijalarni hisoblash va xulosa", b["calc"]),
         sec("model", 7, "Interaktiv laboratoriya", model),
         sec("savollar", 8, "Nazorat savollari", ul(b["questions"], True)),
         sec("xavfsizlik", 9, "Xavfsizlik texnikasi", ul(SAFETY[b["area"]] + ["Laboratoriyada ovqatlanish, yugurish va ruxsatsiz asbobni yoqish taqiqlanadi."])),
         sec("hisobot", 10, "Hisobot", ul(["Ish nomi va maqsadi", "Asbob va jihozlar ro‘yxati", "Zanjir sxemasi", "O‘lchash natijalari jadvali (birliklari bilan)", "Hisoblashlar va (kerak bo‘lsa) grafik", "Xulosa: natija nazariyaga mos keladimi, xatolik manbalari"], True))]
    prev = (f"{LABS[i-1]['slug']}.html", lab_name(LABS[i-1])) if i > 0 else ("laboratoriya.html", "Laboratoriyaga kirish")
    nxt = (f"{LABS[i+1]['slug']}.html", lab_name(LABS[i+1])) if i < len(LABS) - 1 else ("reja.html", "Taqvim-mavzu reja")
    chips = [("c", ("L" if b["kind"] == "l" else "A") + str(b["num"])), ("", f"{b['dars']}-dars · 45 daqiqa"), ("v", AREA[b["area"]])]
    body = (head(f"{lab_name(b)}: {strip_tags(b['title'])}", strip_tags(b["goal"])[:160]) + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", lab_name(b))], lab_name(b), b["title"], "", chips, read="maqsad,nazariy,tartib")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer(sims=bool(b.get("sim"))))
    write(f"{b['slug']}.html", body)


def lab_intro_page():
    secs = [
        ("olchash", "Elektr o‘lchov asboblari", "<p>Har bir asbobning <b>o‘lchash chegarasi</b> va <b>bo‘lim qiymati</b> bor. Bo‘lim qiymati — ikki qo‘shni chiziq orasidagi kattalik: ikki raqamli chiziq qiymatlari farqini ular orasidagi bo‘limlar soniga bo‘lib topiladi.</p>" + ul(["<b>Ampermetr</b> — tok kuchini o‘lchaydi, zanjirga <b>ketma-ket</b> ulanadi; ichki qarshiligi juda kichik.", "<b>Voltmetr</b> — kuchlanishni o‘lchaydi, iste’molchiga <b>parallel</b> ulanadi; ichki qarshiligi juda katta.", "Ikkalasining «+» qismasi manbaning «+» tomoniga ulanadi.", "Ko‘rsatkichni shkalaga tik qarab o‘qing (parallaks xatosidan saqlaning) va natijani birligi bilan yozing."])),
        ("sxema", "Zanjir sxemalari", "<p>Zanjir sxemasi shartli belgilar bilan chiziladi: manba (uzun ingichka chiziq «+», qisqa qalin chiziq «−»), kalit, lampa (doira ichida ×), rezistor (to‘g‘ri to‘rtburchak), reostat (strelkali to‘rtburchak), ampermetr (doira ichida A), voltmetr (doira ichida V). Zanjirni yig‘ishdan oldin sxemani daftarga chizing va manbadan boshlab ketma-ket yig‘ing.</p>"),
        ("xatolik", "O‘lchash xatoliklari", "<p>Hech bir o‘lchash mutlaq aniq emas. Asbob xatoligi odatda bo‘lim qiymatining yarmiga teng olinadi. Natija \\(x = \\bar x \\pm \\Delta x\\) ko‘rinishida yoziladi, nisbiy xatolik \\(\\varepsilon = \\dfrac{\\Delta x}{\\bar x}\\cdot100\\ \\%\\).</p>" + ul(["O‘lchashni bir necha marta takrorlang va o‘rtacha qiymatni oling.", "Bilvosita kattalik (masalan, \\(R = U/I\\)) uchun har bir o‘lchashda hisoblab, o‘rtachasini toping.", "Keskin farq qiladigan natijani qayta tekshiring."])),
        ("grafik", "Jadval va grafik", "<p>Jadval ustuni sarlavhasida kattalik va birligi yoziladi. Grafikda o‘qlar nomlanadi va birliklari ko‘rsatiladi, qulay masshtab tanlanadi; nuqtalar orqali ular atrofidan o‘tuvchi silliq chiziq (Om qonunida — koordinata boshidan o‘tuvchi to‘g‘ri chiziq) o‘tkaziladi.</p>"),
        ("xavfsizlik", "Xavfsizlik qoidalari", ul(SAFETY["elektr"] + ["Asbob qizisa, hid yoki tutun chiqsa — darhol kalitni oching va o‘qituvchiga ayting."])),
        ("hisobot", "Hisobot tuzilishi", ul(["Ish nomi va maqsadi", "Asbob va jihozlar", "Sxema", "O‘lchash jadvali", "Hisoblash va grafik", "Xulosa"], True)),
    ]
    toc = [(i, t) for i, t, _ in secs]
    S = [sec(i, k + 1, t, b) for k, (i, t, b) in enumerate(secs)]
    nl = sum(b["kind"] == "l" for b in LABS)
    body = (head("Laboratoriya ishlariga kirish", "Elektr o‘lchov asboblari, zanjir sxemalari, xatoliklar, jadval va grafik, xavfsizlik va hisobot talablari") + header("laboratoriya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", "Kirish")], f"Laboratoriya praktikumi · {nl} laboratoriya, {len(LABS) - nl} amaliy", "Laboratoriya ishlariga kirish: o‘lchash va xavfsizlik", "Elektr o‘lchov asboblari, zanjir sxemalari, o‘lchash xatoliklari, jadval va grafik, xavfsizlik qoidalari va hisobot talablari.", [("c", f"{len(LABS)} ta ish")], read="olchash,xatolik")
            + doc(toc, S, pager(("index.html#laboratoriya", "Laboratoriya ishlari"), (f"{LABS[0]['slug']}.html", lab_name(LABS[0])))) + "</main>" + footer())
    write("laboratoriya.html", body)


# ---------------- Taqvim-mavzu reja ----------------
def plan_page():
    out, i = "", 0
    for r, name, a, z, _ in MODULES:
        rows = []
        for code, k, t in PLAN:
            if a <= dars_num(code) <= z:
                num = code[4:] if code.startswith("dars") else "—"
                link = f'<a href="{page_of(code)}">{t}</a>'
                extra = f' · <a class="muted" href="interaktiv/{code}.html">interaktiv</a>' if code in PAGE else ""
                rows.append([num, link + extra, KIND[k]])
        n_d = sum(1 for c, _, _ in PLAN if c.startswith("dars") and a <= dars_num(c) <= z and not c.endswith("b"))
        out += sec(f"chorak{r}", r, f"{r} chorak. {name} <span class=\"muted\" style=\"font-weight:500;font-size:.9rem\">· {n_d} dars</span>", table(["Dars", "Mavzu", "Turi"], rows))
    legend = "<p class=\"muted\">Har bir mavzu va laboratoriya ishi darslikda alohida sahifaga ega. Masalalar yechish, kiruvchi testlar, nazorat ishlari (BSB — bo‘lim, ChSB — chorak summativ baholash) va o‘quv sayohati interaktiv ilova sifatida ochiladi: o‘rganish va nazorat rejimlari, yangi variantlar va chop etish imkoniyati bilan.</p>"
    toc = [(f"chorak{r}", f"{r} chorak") for r, *_ in MODULES]
    body = (head("Taqvim-mavzu reja", "8-sinf fizika: 68 soatlik yillik taqvim-mavzu reja") + header("reja.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Taqvim-mavzu reja")], "Yillik reja · 68 dars (haftasiga 2 soat)", "Taqvim-mavzu reja", "", [("c", f"{NT} mavzu"), ("", f"{len(LABS)} laboratoriya va amaliy ish"), ("v", "12 masalalar darsi"), ("a", "8 nazorat ishi")])
            + doc(toc, [legend] + [out], pager(("index.html", "Bosh sahifa"), ("mavzu1.html", "1-mavzu"))) + "</main>" + footer())
    write("reja.html", body)


def annot_page():
    rows = []
    for r, name, a, z, intl in MODULES:
        nt = sum(1 for L in TOPICS if a <= int(str(L["dars"]).rstrip("b")) <= z)
        nl = sum(1 for b in LABS if a <= b["dars"] <= z)
        rows.append([f"{r} chorak. {name}", f"{a}–{z}", nt, nl, f'<span lang="en">{intl}</span>'])
    secs = [
        ("haqida", "Darslik haqida", f"<p>«Fizika 8» — umumiy o‘rta ta’lim maktablarining 8-sinf o‘quvchilari uchun interaktiv elektron darslik. U amaldagi taqvim-mavzu rejaga (68 soat, haftasiga 2 soat) to‘liq mos tuzilgan va yil davomida <b>elektr va magnit hodisalarini</b> o‘rganadi: {NT} ta mavzu, {sum(b['kind'] == 'l' for b in LABS)} ta laboratoriya ishi, {sum(b['kind'] == 'a' for b in LABS)} ta amaliy mashg‘ulot, 12 ta masalalar yechish darsi, 8 ta nazorat ishi va 4 ta kiruvchi test.</p><p>Har bir mavzu sahifasida: maqsad va kutilayotgan natijalar, reja va tayanch tushunchalar, nazariy qism (formulalar bilan), ishlangan misollar, interaktiv dars va modellar, tipik xato tushunchalar, 5 savolli nazorat testi, savollar va topshiriqlar, adabiyotlar va o‘qituvchi uchun dars rejasi.</p>"),
        ("tuzilma", "Tuzilma va xalqaro dasturlarga muvofiqlik", table(["Chorak", "Darslar", "Mavzular", "Lab./amaliy", "Xalqaro dasturdagi mos bo‘lim"], rows)),
        ("tamoyil", "Xalqaro talablar asosidagi tamoyillar", ul([
            "<b>Tadqiqotga asoslangan o‘qitish</b> (inquiry-based learning): o‘quvchi avval bashorat qiladi, so‘ng model yoki tajribada tekshiradi.",
            "<b>Ilmiy savodxonlik</b> (PISA): hodisani ilmiy tushuntirish, tajriba rejalash, ma’lumotlarni tahlil qilish va xulosa chiqarish.",
            "<b>O‘lchash madaniyati</b>: SI birliklari, bo‘lim qiymati, xatolikni baholash, jadval va grafik.",
            "<b>Tipik xato tushunchalar</b> bilan maqsadli ishlash va <b>formativ baholash</b> (har bir mavzuda o‘z-o‘zini tekshirish testi, kiruvchi testlar).",
            "<b>Summativ baholash</b>: bo‘lim (BSB) va chorak (ChSB) nazorat ishlari — o‘rganish va nazorat rejimlari bilan.",
            "<b>Xavfsizlik va hayotiy ko‘nikmalar</b>: elektr xavfsizligi, energiyani tejash, ekologiya.",
            "<b>Hamma uchun ochiqlik</b>: ovozli o‘qish, kun/tun rejimi, klaviatura bilan boshqaruv, UZ/RU/EN tarjima."])),
        ("manbalar", "Xalqaro dasturlar va manbalar", ul(INTL)),
    ]
    S = [sec(i, k + 1, t, b) for k, (i, t, b) in enumerate(secs)]
    body = (head("Darslik haqida", "8-sinf fizika elektron darsligining tuzilmasi va xalqaro dasturlarga muvofiqligi") + header("annotatsiya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Darslik haqida")], "Annotatsiya", "Darslik haqida va xalqaro talablarga muvofiqlik", "", [("c", f"{NT} mavzu"), ("", f"{len(LABS)} laboratoriya va amaliy ish"), ("v", "8-sinf · 68 soat")])
            + doc([(i, t) for i, t, _ in secs], S, pager(None, ("reja.html", "Taqvim-mavzu reja"))) + "</main>" + footer())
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
        cards = "".join(card_link(f"mavzu{L['n']}.html", f"{L['n']}-mavzu · {L['dars']}-dars", L["short"], strip_tags(L["goal"])[:115] + "…") for L in TOPICS if a <= int(str(L["dars"]).rstrip("b")) <= z)
        mods += f'<h3 class="mod-h" style="margin:1.6rem 0 .8rem">{r} chorak. {name} <span class="muted" style="font-weight:500;font-size:.9rem">· {a}–{z}-darslar</span></h3><div class="grid grid-3">{cards}</div>'
    lab_cards = card_link("laboratoriya.html", "Kirish", "O‘lchash, xatoliklar va xavfsizlik", "Laboratoriya ishlaridan oldin o‘qiladi: asboblar, sxemalar, xatolik, jadval, grafik, hisobot.")
    lab_cards += "".join(card_link(f"{b['slug']}.html", ("L" if b["kind"] == "l" else "A") + str(b["num"]) + f" · {b['dars']}-dars", b["title"], f"{lab_name(b)} · {AREA[b['area']]}") for b in LABS)
    prac = ""
    for k, title in (("m", "Masalalar yechish"), ("n", "Nazorat ishlari (BSB va ChSB)"), ("k", "Kiruvchi testlar")):
        prac += f'<h3 class="mod-h" style="margin:1.6rem 0 .8rem">{title}</h3><div class="grid grid-3">' + "".join(card_link(f"interaktiv/{c}.html", f"{c[4:]}-dars" if c.startswith("dars") else "Test", t, "Interaktiv: o‘rganish va nazorat rejimlari, yangi variantlar.") for c, kk, t in PLAN if kk == k) + "</div>"
    steps = [("1", "Savol va bashorat", "Muammoli savol: o‘quvchi natijani oldindan taxmin qiladi."), ("2", "Nazariya", "Hodisa, kattaliklar, birliklar va asosiy qonun sodda tilda tushuntiriladi."),
             ("3", "Interaktiv dars", "Animatsiya va modelda parametrlarni o‘zgartirib, bashoratni tekshirish."), ("4", "Masala", "Ishlangan misollar va tipik xatolar tahlili."),
             ("5", "Laboratoriya", "O‘lchash, jadval, grafik va xulosa."), ("6", "Baholash", "Nazorat testi, kiruvchi test va bo‘lim/chorak nazorat ishlari.")]
    st = "".join(f'<article class="card"><span class="badge">QADAM {a}</span><h3>{b}</h3><p class="muted">{c}</p></article>' for a, b, c in steps)
    feats = [("lec", "#mavzular", "01", f"{NT} ta mavzu", "4 chorak: zaryadlar va tok, zanjirlar va sig‘im, tokning ishi va muhitlarda tok, magnit hodisalari."),
             ("lab", "#laboratoriya", "02", f"{len(LABS)} ta laboratoriya va amaliy ish", "Jihozlar, bajarish tartibi, namunaviy jadval, hisob, interaktiv laboratoriya."),
             ("sim", "#mashq", "03", "73 ta interaktiv dars", "Har bir dars uchun animatsiyalar, masalalar generatori, testlar va nazorat ishlari."),
             ("mt", "reja.html", "04", "68 soatlik reja", "Taqvim-mavzu reja asosida; Cambridge IGCSE va NGSS bilan solishtirilgan.")]
    fc = "".join(f'<a class="card feat" href="{h}"><span class="feat-ic">{FEAT_IC[i]}</span><div class="feat-head"><div class="feat-n">{n}</div><h3>{t}</h3></div><p>{d}</p></a>' for i, h, n, t, d in feats)
    html = head("Bosh sahifa", f"Fizika 8 — 8-sinf o‘quvchilari uchun xalqaro talablar asosidagi interaktiv elektron darslik: elektr va magnit hodisalari, {NT} mavzu, {len(LABS)} laboratoriya va amaliy ish, 73 interaktiv dars.", body_cls="home") + header() + f"""<main id="main">
<section class="hero-lab"><div class="hero-photo" aria-hidden="true"><img src="img/hero-lab.webp" alt="" width="882" height="392" fetchpriority="high"></div><div class="container"><div class="eyebrow">Umumiy o‘rta ta’lim · 8-sinf · Fizika · 68 soat</div><h1>Elektr va magnetizm olamini kashf eting.</h1></div></section>
<section class="intro"><div class="container"><p class="lead">Taqvim-mavzu reja asosidagi, xalqaro talablarga javob beradigan ochiq interaktiv elektron darslik: zaryadlardan elektr dvigateligacha — har bir mavzu ovozli o‘qiladi, har bir qonunni interaktiv modelda sinab ko‘rish va laboratoriyada o‘lchab tekshirish mumkin.</p>
<div class="grid grid-4 feat-cards">{fc}</div></div></section>
<section id="darslik" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Darslik haqida</div><h2>Annotatsiya, reja va laboratoriyaga kirish</h2><p class="muted">Tuzilma amaldagi 8-sinf taqvim-mavzu rejasiga mos va Cambridge IGCSE Physics, NGSS dasturlari bilan solishtirilgan.</p></div><div class="grid grid-3">
{card_link("annotatsiya.html", "Kirish", "Darslik haqida va xalqaro standartlar", "Tuzilma, o‘qitish tamoyillari va xalqaro dasturlarga muvofiqlik jadvali.")}
{card_link("reja.html", "Reja", "Taqvim-mavzu reja: 68 dars", "Har bir dars — mavzu, laboratoriya, masala yoki nazorat sahifasiga havola.")}
{card_link("laboratoriya.html", "Laboratoriya", "O‘lchash va xavfsizlik", "Elektr o‘lchov asboblari, sxemalar, xatoliklar, jadval va grafik, xavfsizlik, hisobot.")}
</div></div></section>
<section id="model" class="section"><div class="container"><div class="section-head"><div class="eyebrow">O‘quv modeli</div><h2>Har bir mavzu bo‘yicha olti qadam</h2><p class="muted">Nazariya, interaktiv dars, masala, laboratoriya tajribasi va baholash bitta o‘quv sikliga birlashtirilgan.</p></div><div class="grid grid-3">{st}</div></div></section>
<section id="mavzular" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Mavzular</div><h2>{NT} ta mavzu — 4 chorak</h2><p class="muted">Har bir mavzu sahifasida “Tinglash” tugmasi bor: matn ovozda o‘qiladi.</p></div>{mods}</div></section>
<section id="laboratoriya" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Laboratoriya va amaliy ishlar</div><h2>{len(LABS)} ta ish</h2><p class="muted">Har birida asbob-jihozlar, bajarish tartibi, namunaviy o‘lchash jadvali, hisob, interaktiv laboratoriya va xavfsizlik qoidalari.</p></div><div class="grid grid-3">{lab_cards}</div></div></section>
<section id="mashq" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Mustahkamlash va baholash</div><h2>Masalalar, testlar va nazorat ishlari</h2><p class="muted">Interaktiv ilovalar: masalalar yangi sonlar bilan qayta yaratiladi, nazorat ishlarida o‘rganish va vaqtli nazorat rejimi bor.</p></div>{prac}</div></section>
<section id="simulyatorlar" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Interaktiv modellar</div><h2>Elektr jarayonlari simulyatorlari</h2><p class="muted">Quyida ikkita model; qolganlari mavzu sahifalarida.</p></div>
{sim_block("circuit", "i1")}<div style="margin-top:1.4rem">{sim_block("bfield", "i2")}</div></div></section>
<section id="muallif" class="section"><div class="container"><div class="card author-card" style="grid-template-columns:260px minmax(0,1fr)"><img class="author-photo" src="img/muallif.webp" alt="{AUTHOR} — muallif surati" width="293" height="219" loading="lazy" style="aspect-ratio:auto;object-fit:contain"><div class="author-info"><div class="eyebrow">Muallif</div><h2>{AUTHOR}</h2><p class="muted">«Fizika 8» interaktiv elektron darsligi muallifi.</p></div></div></div></section>
</main>""" + footer(sims=True)
    write("index.html", html)


def notfound():
    hash_fix = '''<script>document.querySelectorAll('a[href^="#"]').forEach(function(a){a.href=location.href.split('#')[0]+a.getAttribute('href');});</script>'''
    html = head("Sahifa topilmadi", "404").replace('<meta charset="UTF-8">', '<meta charset="UTF-8"><base href="/8-Fizika/">', 1) + header() + '<main id="main">' + hero([("index.html", "Bosh sahifa")], "404", "Sahifa topilmadi", "So‘ralgan sahifa mavjud emas yoki ko‘chirilgan. Bosh sahifaga qayting.", []) + "</main>" + hash_fix + footer()
    write("404.html", html)


if __name__ == "__main__":
    codes = [c for c, _, _ in PLAN]
    assert len(set(codes)) == len(codes) and all(os.path.exists(os.path.join(OUT, "interaktiv", c + ".html")) for c in codes), "interaktiv dars fayli yo‘q"
    assert {f"dars{L['dars']}" for L in TOPICS} == {c for c, k, _ in PLAN if k == "t"} and {f"dars{b['dars']}" for b in LABS} == {c for c, k, _ in PLAN if k in "la"}
    assert all(L["sim"] in SIMNAME for L in TOPICS if L["sim"]) and all(b["sim"] in SIMNAME for b in LABS if b["sim"])
    for L in TOPICS: topic_page(L)
    for i, b in enumerate(LABS): lab_page(b, i)
    lab_intro_page(); plan_page(); annot_page(); index_page(); notfound()
    print(f"Tayyor: {NT} mavzu, {len(LABS)} laboratoriya/amaliy, reja, index, annotatsiya, laboratoriya, 404")
