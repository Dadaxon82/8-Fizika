"""Mavzu va mashqdan boshqa sahifalar: bosh sahifa, bob kirishi/yakuni, laboratoriya, bank, natijalar, yakuniy bo'limlar, eski manzillar va CSV jadvallar."""
import collections, csv, glob, io, json, os, re, shutil
__all__ = []
R8 = os.environ.get("F8_ESKI", "/tmp/ref/r8")   # eski 8-Fizika nusxasi (faqat o'qiladi)
W1 = lambda x: x.split(":", 1)[-1] if False else x


def init(g):
    for k, v in g.items():
        if k not in globals(): globals()[k] = v
    global END, FOY
    END = [("qoshimcha.html", "Belgilashlar va birliklar"), ("formulalar.html", "Asosiy formulalar"), ("glossariy.html", "Glossariy"), ("indeks.html", "Indeks"), ("moslik.html", "Eski va yangi mavzular"), ("reja.html", "Taqvim-mavzu reja"), ("minnatdorlik.html", "Minnatdorlik")]


def rd(n): return [l.rstrip("\n") for l in open(os.path.join(P.BOOK, n), encoding="utf-8")]


def bolim(lines, title):
    i = next(i for i, l in enumerate(lines) if l.startswith("#BIRUSTUN " + title)); j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith("#BIRUSTUN")), len(lines))
    return lines[i + 1:j]


# ---------- Bob sahifasi: kirish, matn, loyiha, xulosa, nazorat ----------
def bob_page(b):
    x = b["x"]; n = b["n"]; ts = [t for t in TOPICS if t["bob"] == n]; naz = [r for r in BANK if r["src"] == "N" and r["bob"] == n]; a, z = BPAGE[n]; B = lambda k: "".join(P.blocks(x.get(k, []), "K"))
    baho = [l.split("|") for l in x["BAHO"] if "|" in l]; link = lambda s: ", ".join(f'<a href="{TBY[m]["file"]}">{m}</a>' if m in TBY else m for m in re.split(r",\s*", s.strip()))
    rows = [(I(p[0][:1].upper() + p[0][1:] if p[0][:1].isalpha() else p[0]), link(p[1]), f'<select data-save="bb:{n}:{i}" aria-label="Bahoyim: {i + 1}-band"><option value="">— tanlang —</option><option value="2">Ishonchim komil</option><option value="1">Qisman</option><option value="0">Takrorlashim kerak</option></select>') for i, p in enumerate(baho)]
    H = hero([("index.html", "Bosh sahifa"), (None, f"{n}-bob")], f"{n}-BOB", b["title"], BIZOH[n], [("c", f'<span class="notranslate">F8-B{n:02d}</span>'), ("g", f"Darslik, {betr(a, z)}"), ("a", f"{len(ts)} ta mavzu va mashq")], read=True)
    S = [("maqsadlar", "Ushbu bobda", "<p>Siz:</p>" + "".join(P.blocks(b["goals"], "K"))), ("savollar", "Mavzuga kirish", B("KIRISH") + f'<textarea class="mtext" data-save="bk:{n}" rows="3" aria-label="Bobgacha bo‘lgan fikrlarim" placeholder="Hozircha nimalarni bilasiz? Fikringizni yozing, bob oxirida qaytib o‘qiysiz."></textarea>'),
         ("matn", f"Ilmiy-ommabop matn: {x['MATN_t']}", P.fig_html(f"!cover{n} {b['title']}", "K") + B("MATN")),
         ("mavzular", "Bob mavzulari", '<ol class="raqamsiz">' + "".join(f'<li><a href="{t["file"]}"><b>{t["n"]}.</b> {t["title"]}</a> · <a href="{t["mfile"]}">{t["n"]}-mashq</a></li>' for t in ts) + "</ol>"),
         ("loyiha", f"Loyiha: {x['LOYIHA_t']}", B("LOYIHA")), ("xulosa", "Xulosa", B("XULOSA")), ("nazorat", "Nazorat savollari", f'<details class="wtop"><summary>Buyruq so‘zlar nimani bildiradi?</summary>{B("BUYRUQ")}</details>' + "".join(map(problem_card, naz))),
         ("baho", "O‘zini o‘zi baholash", '<p>Har bir gapni o‘qing va o‘zingizga halol baho bering. Tanlov shu qurilmada saqlanadi.</p>' + table(["Men bajara olaman", "Mavzu", "Bahoyim"], rows)), ("refleksiya", "Refleksiya", B("REFLEKSIYA") + f'<textarea class="mtext" data-save="br:{n}" rows="3" aria-label="Refleksiya" placeholder="Fikringizni yozing"></textarea>')]
    s, toc = numbered(S)
    return page(f"{n}-bob. {b['title']}", BIZOH[n], "index.html#mavzular", H + doc(toc, s, pager((f"bob-{n - 1}.html", f"{n - 1}-bob") if n > 1 else None, (ts[0]["file"], f"{ts[0]['n']}. {ts[0]['title']}"))))


def end_page(file, title, lead, S):
    i = [f for f, _ in END].index(file); s, toc = numbered(S); pv = END[i - 1] if i else ("index.html#mavzular", "Mavzular")
    return page(title, f"Fizika 8: {title}", "index.html#mavzular", hero([("index.html", "Bosh sahifa"), ("index.html#yakun", "Qo‘shimcha"), (None, title)], "QO‘SHIMCHA BO‘LIMLAR", title, lead) + doc(toc, s, pager(pv, END[i + 1] if i + 1 < len(END) else None)))


ALIF = ["a", "b", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "x", "y", "z", "o‘", "g‘", "sh", "ch"]


def alif_key(w):
    w = strip(w).lower(); k = []
    while w:
        d = next((d for d in ("o‘", "g‘", "sh", "ch") if w.startswith(d)), w[0]); k.append(ALIF.index(d) if d in ALIF else 100 + ord(d)); w = w[len(d):]
    return k


def harf(w): w = strip(w); return w[:2].capitalize() if w[:2].lower() in ("o‘", "g‘", "sh", "ch") else w[0].upper()


def atamalar():
    d = {}
    for t in TOPICS:
        for a, b in topic_terms(t):
            k = a.lower(); e = d.setdefault(k, dict(a=a, b=b, ts=[])); t in e["ts"] or e["ts"].append(t)
    for a, (b, n, _) in BK.TERMS.items():
        e = d.setdefault(a.lower(), dict(a=a, b=b, ts=[])); TBY[n] in e["ts"] or e["ts"].append(TBY[n])
    return sorted(d.values(), key=lambda e: alif_key(e["a"]))


def yakun():
    end = rd("end.txt"); front = rd("front.txt"); out = {}
    bl = "".join(P.blocks(bolim(end, "Belgilashlar"), "K"))
    out["qoshimcha.html"] = end_page("qoshimcha.html", "Belgilashlar va birliklar", "Fizik kattaliklar, birliklarga qo‘shimchalar va doimiylar.", [("belgi", "Belgilashlar va birliklar", bl + '<p class="muted">Manba: darslik, 63-bet.</p>'), ("eslat", "Katta va kichik harf farqi", "<p>Birlik oldidagi harf ma’noni o‘zgartiradi: 1 mA = 0,001 A, 1 MA esa 1 000 000 A. Shuning uchun javob tekshiruvi katta-kichik harfni farqlaydi.</p>")])
    f = "".join(P.blocks([re.sub(r"^## (\d)-bob", r"## \1-bob", l) for l in bolim(end, "Asosiy formulalar")], "K")); fs = re.split(r"(?=<h3>)", f)
    out["formulalar.html"] = end_page("formulalar.html", "Asosiy formulalar", "Kitobdagi asosiy formulalar boblar bo‘yicha.", [(f"f{b['n']}", f"{b['n']}-bob. {b['title']}", re.sub(r"<h3>.*?</h3>", "", next(x for x in fs if x.startswith(f"<h3>{b['n']}-bob"))) + ul([f'<a href="{t["file"]}#nazariya">{t["n"]}. {t["title"]}</a>' for t in TOPICS if t["bob"] == b["n"] and FORMULA[t["n"]]])) for b in BOBLAR])
    g = collections.OrderedDict()
    for e in atamalar(): g.setdefault(harf(e["a"]), []).append(e)
    ln = lambda e: ", ".join(f'<a href="{t["file"]}">{t["n"]}</a>' for t in e["ts"])
    out["glossariy.html"] = end_page("glossariy.html", "Glossariy", "Atamalar alifbo tartibida. Qavs ichida atama o‘tilgan mavzu.", [(f"g{i}", h, "".join(f'<p><b>{e["a"]}</b> — {e["b"]} <span class="muted">({ln(e)})</span></p>' for e in es)) for i, (h, es) in enumerate(g.items())])
    out["indeks.html"] = end_page("indeks.html", "Indeks", "Atama, mavzu raqami va darslikdagi beti.", [(f"i{i}", h, ul([f'{e["a"]} — ' + ", ".join(f'<a href="{t["file"]}">{t["n"]}</a> ({t["bet"]}-bet)' for t in e["ts"]) for e in es])) for i, (h, es) in enumerate(g.items())])
    out["moslik.html"] = end_page("moslik.html", "Eski va yangi mavzular", "Darslikning 67-betidagi moslik jadvali va avvalgi sayt sahifalari.", [("moslik", "Avvalgi saytdagi mavzular", table(["Avvalgi sahifa", "Yangi mavzu", "Arxivdagi nusxa"], [(f"{i}-mavzu", f'<a href="{t["file"]}">{t["n"]}. {t["title"]}</a>', f'<a href="arxiv/mavzu{i}.html">arxiv</a>') for i, t in enumerate(TOPICS, 1)]))])
    out["minnatdorlik.html"] = end_page("minnatdorlik.html", "Minnatdorlik", "Manbalar va ochiq vositalar.", [("manbalar", "Manbalar", ul(["«Fizika. 8-sinf» o‘quv qo‘llanmasi, yangi talqin (67 bet) — mavzular, masalalar, tajribalar va rasmlar manbasi.", "«Fizika. 8-sinf. Mashq daftari» (96 bet) — mashqlar manbasi.", "«Fizika 7» elektron darsligi (Meliqo‘ziyev D.J.) — sayt tuzilmasi, dizayni va zichlik modeli; matni CC BY-NC-SA 4.0, kodi MIT.", "Avvalgi «Fizika 8» elektron darsligi (Meliqo‘ziyev D.J.) — arxiv sahifalari, simulyatorlar va taqvim-mavzu reja."])),
        ("vositalar", "Ochiq kodli vositalar", ul(['<span lang="en">Three.js r128</span> (MIT) — 3D modellar.', '<span lang="en">KaTeX</span> (MIT) — formulalar.', "Ochiq litsenziyali shriftlar (vendor/fonts)."]))])
    out["reja.html"] = reja_page()
    return out


OLDUZ = str.maketrans({"ş": "sh", "ç": "ch", "ö": "o‘", "ğ": "g‘", "Ş": "Sh", "Ç": "Ch", "Ö": "O‘", "Ğ": "G‘"})


def reja_page():
    from bs4 import BeautifulSoup
    sp = BeautifulSoup(open(os.path.join(R8, "reja.html"), encoding="utf-8").read(), "html.parser"); S = []
    for s in sp.select("section.doc-sec"):
        h = s.h2; h.span.extract() if h.span else None; t = re.sub(r"\s+", " ", h.get_text(" ")).strip().translate(OLDUZ); h.extract()
        for a in s.find_all("a"):
            m = re.match(r"mavzu(\d+)\.html", a["href"])
            if m: T = TOPICS[int(m[1]) - 1]; a["href"] = T["file"]; a.string = f"{T['n']}. {strip(T['title'])}"
            m = re.match(r"(lab|amaliy)(\d)\.html", a["href"])
            if m: a["href"] = ESKI_LAB[a["href"]]
        S.append((s["id"], t, re.sub(r"\s+", " ", s.decode_contents()).translate(OLDUZ)))
    return end_page("reja.html", "Taqvim-mavzu reja", "Yillik reja: 68 dars, haftasiga 2 soat. Avvalgi nashrdan olingan, havolalar yangi mavzularga bog‘langan.", S)


ESKI_LAB = {"lab1.html": "lab-2-4.html", "lab2.html": "lab-2-7.html", "lab3.html": "lab-2-9.html", "lab4.html": "lab-3-2.html", "lab5.html": "lab-5-8.html", "amaliy1.html": "lab-2-6.html", "amaliy2.html": "lab-2-3.html"}


# ---------- Laboratoriya ----------
MEZON = [("1. Jihoz va xavfsizlik", "Kerakli jihozlar tanlangan, ortiqchasi yo‘q"), ("2. O‘lchash", "Asbob ko‘rsatishi to‘g‘ri o‘qilgan"), ("3. Hisob va birliklar", "Hisoblash ustunlari to‘g‘ri"), ("4. Jadval tahlili", "Barcha qator to‘ldirilgan, shart o‘zgartirilgan"), ("5. Dalilli xulosa", "Xulosa o‘lchangan sonlarga tayangan")]


def lab_page(L):
    t = TBY[L["n"]]; data = dict(id=L["id"], sc=L["sc"], p=L["p"], cols=L["cols"], rows=L["rows"], demo=L["demo"], equip=L["equip"]); i = LABS.index(L); box = t["tajriba"][0]
    H = hero([("index.html", "Bosh sahifa"), ("laboratoriya.html", "3D laboratoriya"), (None, f"{L['no']}-ish")], f"3D LABORATORIYA · {L['bob']}-BOB", L["title"], "Maqsad: " + L["maqsad"] + ".", [("c", f'<span class="notranslate">{L["id"]}</span>'), ("g", f"Darslik, {betr(t['bet'], t['bend'])}"), ("a", f"Mavzu {t['n']}")])
    eq = "".join(f'<label><input type="checkbox" value="{k}"> <span>{a[0]}</span></label>' for k, a in enumerate(L["equip"])); cols = "".join(f'<th>{c[1]}{(", " + c[2]) if c[2] else ""}</th>' for c in L["cols"])
    rub = table(["Mezon", "2 ball belgisi", "Ball (0–2)"], [(a, b, f'<span data-r="{k}">—</span>') for k, (a, b) in enumerate(MEZON)] + [("<b>Jami</b>", "", '<b data-r="sum">—</b>')]).replace('class="t"', 'class="t rubric"')
    S = [("maqsad", "Maqsad va xavfsizlik", f'<p>Bu ishda {L["maqsad"]}.</p><div class="callout warn"><b>Xavfsizlik</b>{L["xavf"]}</div><p class="muted">Tajriba virtual: asbob ko‘rsatishi 3D modeldagi hisobdan olinadi, uni o‘zingiz o‘qiysiz. Real natijalar biroz farq qilishi tabiiy.</p>'),
         ("ish", "Tajriba", '<div class="lab-modes" role="group" aria-label="Rejim"><button class="primary" type="button" data-labmode="demo" aria-pressed="true">Avval kuzataman</button><button class="secondary" type="button" data-labmode="self" aria-pressed="false">O‘zim bajaraman</button></div>' + v3(L["sc"], L["p"], L["ctl"], L["title"])
          + '<div class="lab-demo"><div class="demo-cap" aria-live="polite"></div><div class="ans-row"><button class="secondary" type="button" data-demo="pause">Pauza</button><button class="secondary" type="button" data-demo="play">Davom etish</button><button class="secondary" type="button" data-demo="prev">Oldingi qadam</button><button class="secondary" type="button" data-demo="again">Qayta ko‘rish</button><button class="primary" type="button" data-labmode="self">O‘zim bajaraman</button><span class="mcount demo-n"></span></div></div>'
          + f'<div class="lab-self" hidden><h3>1-qadam. Jihozlarni tanlang</h3><div class="equip">{eq}</div><div class="ans-row"><button class="primary" type="button" data-equip>Tanlovni tekshirish</button></div><div class="fbk eqfb" hidden aria-live="polite"></div>'
          + f'<h3>2-qadam. O‘lchang va jadvalni to‘ldiring</h3><p class="muted">«O‘rnatish» tugmasi modelni shu qator shartiga keltiradi. Ko‘rsatishni modeldagi asbobdan o‘qing, hisoblash ustunlarini o‘zingiz to‘ldiring.</p><div class="tw"><table class="t lt"><thead><tr><th>№</th>{cols}<th>Amal</th></tr></thead><tbody></tbody></table></div><div class="ans-row"><button class="secondary" type="button" data-help>Yordam</button></div><div class="fbk lhelp info" hidden></div>'
          + f'<h3>3-qadam. Xulosa</h3><p><b>{L["xulosa"][0]}</b></p><textarea class="mtext lxul" rows="3" aria-label="Xulosa"></textarea><details class="sol"><summary>Namuna xulosa bilan solishtirish</summary><p>{L["xulosa"][1]}</p></details><h3>Baholash (10 ball)</h3><p class="muted">Dastlabki to‘rt mezon avtomatik tekshiriladi (8 ball). Xulosani dastur baholamaydi: «o‘qituvchi tekshiruvi kutilmoqda» holatida qoladi.</p>{rub}<div class="ans-row"><button class="primary" type="button" data-labsave>Natijani saqlash</button><button class="secondary" type="button" data-again>Yana sinayman</button><button class="secondary" type="button" data-print>Chop etish</button><button class="secondary" type="button" data-csv>CSV yuklab olish</button></div><div class="fbk lsave" hidden aria-live="polite"></div></div>'
          + f'<script type="application/json" class="labdata">{json.dumps(data, ensure_ascii=False)}</script>'),
         ("kitob", "Kitobdagi tajriba", "".join(P.blocks(box[1:], "K"))), ("savol", "Muhokama", f'<p>{L["savol"]}</p><p>Mavzu: <a href="{t["file"]}">{t["n"]}. {t["title"]}</a></p>')]
    s, toc = numbered(S); lk = lambda j: (LABS[j]["file"], f"{j + 1}-ish") if 0 <= j < len(LABS) else None
    return page(L["title"], L["maqsad"], "laboratoriya.html", H + doc(toc, s, pager(lk(i - 1), lk(i + 1))), three=True, attrs=f' data-lab="{L["id"]}"')


def lab_index():
    from bs4 import BeautifulSoup
    old = BeautifulSoup(open(os.path.join(R8, "laboratoriya.html"), encoding="utf-8").read(), "html.parser"); body = lambda i: "".join(str(x) for x in old.find(id=i).find_all(["ul", "ol"], recursive=False)).translate(OLDUZ)
    cards = "".join(card_link(L["file"], f"{L['no']}-ish · {L['bob']}-bob", L["title"], f"Mavzu {L['n']}. Darslik, {L['bet']}-bet.") for L in LABS)
    kat = "".join(f'<h3>{b["n"]}-bob. {b["title"]}</h3><ul>' + "".join(f'<li><a href="model.html?sahna={t["sc"]}&amp;mode=demo">{SAHNA[t["sc"]]["title"]}</a> <span class="muted">· {t["n"]}-mavzu</span></li>' for t in TOPICS if t["bob"] == b["n"]) + "</ul>" for b in BOBLAR)
    S = [("ishlar", "Laboratoriya ishlari", f'<p>Har bir ish ikki rejimda bajariladi: «Avval kuzataman» — model qadamlab ko‘rsatadi; «O‘zim bajaraman» — jihoz tanlaysiz, asbobdan o‘qiysiz, jadvalni to‘ldirasiz.</p><div class="bobgrid">{cards}</div>'),
         ("modellar", "3D modellar katalogi", kat + '<h3>7-sinfdan takrorlash</h3><ul><li><a href="model-zichlik.html?mode=demo">Interaktiv model: zichlik (3D)</a> <span class="muted">· 8 sahna, 8-sinf mavzusi emas</span></li></ul>'),
         ("xavfsizlik", "Xavfsizlik qoidalari", '<div class="callout warn"><b>Eng muhimi</b>Uyda 220 V li tarmoq, rozetka va ochilgan asboblar bilan tajriba o‘tkazilmaydi. Faqat batareya (9 V gacha) ishlatiladi.</div>' + body("xavfsizlik")), ("hisobot", "Hisobot tuzilishi", body("hisobot")),
         ("simulyatorlar", "Avvalgi simulyatorlar", f'<p>Oldingi nashrdagi interaktiv sahifalar saqlangan: <a href="arxiv/index.html">arxivni ochish</a>. Ularning ayrimlari tashqi xizmatlardan foydalanadi va internetni talab qiladi.</p>')]
    s, toc = numbered(S)
    return page("3D laboratoriya", "Fizika 8: 3D laboratoriya ishlari va modellar", "laboratoriya.html", hero([("index.html", "Bosh sahifa"), (None, "3D laboratoriya")], "3D LABORATORIYA", "3D laboratoriya", "Asboblarni o‘zingiz boshqaring, ko‘rsatishni o‘qing va xulosani dalil bilan yozing.", [("c", f"{len(LABS)} ta ish"), ("g", f"{len(TOPICS)} ta mavzu modeli"), ("a", "Zichlik modeli: 8 sahna")]) + doc(toc, s))


# ---------- Bank, natijalar ----------
def masalalar_page():
    opt = lambda d: "".join(f'<option value="{k}">{v}</option>' for k, v in d); sel = lambda n, l, d: f'<label><span>{l}</span><select name="{n}"><option value="">Hammasi</option>{opt(d)}</select></label>'
    f = ('<form class="mfilter" role="search" onsubmit="return false"><label><span>Qidirish</span><input type="search" name="q" placeholder="so‘z yoki ID: reostat, 2.7-mashq"></label>' + sel("src", "Manba", SRC.items()) + sel("bob", "Bob", [(b["n"], f"{b['n']}-bob. {b['title']}") for b in BOBLAR]) + sel("mavzu", "Mavzu", [(t["n"], f"{t['n']}. {strip(t['title'])}") for t in TOPICS])
         + sel("tur", "Turi", TUR.items()) + sel("daraja", "Daraja", DARAJA.items()) + sel("holat", "Holat", [("yangi", "Boshlanmagan"), ("qisman", "Boshlangan"), ("bajarildi", "Bajarilgan")]) + '<label><span>Bet</span><input type="number" name="bet" min="1" max="96" placeholder="masalan, 23"></label><label><span>Kitobdagi raqam</span><input type="search" name="ref" placeholder="masalan, 2-bob, 16-savol"></label></form><p class="mcount" aria-live="polite"></p>')
    nb = sum(len(r["subs"]) for r in BANK); na = sum(1 for r in BANK for s in r["subs"] if s["parts"])
    H = hero([("index.html", "Bosh sahifa"), (None, "Masalalar")], "MASALALAR", "Masalalar banki", "Darslik va mashq daftaridagi barcha topshiriqlar bir joyda. Javobni birligi bilan yozing: vergul ham, nuqta ham, teng kuchli birliklar ham qabul qilinadi.", [("c", f"{len(BANK)} ta topshiriq"), ("g", f"{nb} ta band"), ("a", f"{na} ta band avtomatik tekshiriladi")])
    return page("Masalalar banki", "Fizika 8: darslik va mashq daftari topshiriqlari", "masalalar.html", H + f'<div class="container" style="padding:1.5rem 0 3rem"><div class="doc-sec"><h2 class="sr-only">Topshiriqlar ro‘yxati</h2>{f}<div class="mlist">{"".join(map(problem_card, BANK))}</div></div></div>')


def natijalar_page():
    ids = dict(topics=[[t["id"], t["n"], strip(t["title"]), t["file"], [r["id"] for r in t["z"]["R"]]] for t in TOPICS], probs=[[r["id"], TBY[r["topic"]]["id"], len(r["subs"]), sum(1 for s in r["subs"] if s["parts"])] for r in BANK], labs=[[L["id"], L["title"], L["file"]] for L in LABS])
    H = hero([("index.html", "Bosh sahifa"), (None, "Natijalarim")], "NATIJALARIM", "Natijalarim", "Natijalar faqat shu qurilmadagi brauzerda saqlanadi. Ism so‘ralmaydi, hech narsa yuborilmaydi.")
    b = '<div class="ans-row noprint"><button class="primary" type="button" data-print>Hisobotni chop etish</button><button class="secondary" type="button" data-csvall>CSV yuklab olish</button><button class="secondary" type="button" data-wipe>Natijalarni tozalash</button></div><div class="wipe-ask fbk no" hidden role="alertdialog" aria-label="Tozalashni tasdiqlash"><p>Barcha javob, taxmin va laboratoriya natijalari shu qurilmadan o‘chadi. Buni qaytarib bo‘lmaydi.</p><button class="primary" type="button" data-wipe-ok>Ha, o‘chirilsin</button> <button class="secondary" type="button" data-wipe-no>Bekor qilish</button></div><div class="natija" aria-live="polite"><p class="muted">Yuklanmoqda…</p></div>'
    return page("Natijalarim", "Fizika 8: o‘quvchi natijalari", "natijalarim.html", H + f'<div class="container" style="padding:1.5rem 0 3rem"><div class="doc-sec"><h2 class="sr-only">Hisobot</h2>{b}</div></div><script type="application/json" id="f8ids">{json.dumps(ids, ensure_ascii=False)}</script>')


# ---------- Bosh sahifa ----------
def index_page():
    c = []
    for b in BOBLAR:
        n = b["n"]; ts = [t for t in TOPICS if t["bob"] == n]; np_ = sum(r["bob"] == n for r in BANK); nl = sum(L["bob"] == n for L in LABS)
        li = "".join(f'<li><a href="{t["file"]}"><b>{t["n"]}</b> {t["title"]}</a> <span class="muted">· {t["bet"]}-bet</span><ul class="mashq-li"><li><a href="{t["mfile"]}">{t["n"]}-mashq</a></li></ul></li>' for t in ts)
        c.append(f'<div class="card" id="bob{n}"><span class="badge">darslik, {BPAGE[n][0]}–{BPAGE[n][1]}-betlar</span><h3>{n}-BOB. {b["title"]}</h3><p class="muted">{BIZOH[n]}</p><ul>{li}</ul><p><a href="bob-{n}.html">Bobga kirish, xulosa va nazorat savollari →</a></p><p class="muted small">{len(ts)} ta mavzu · {len(ts)} ta mashq · {np_} ta topshiriq · {nl} ta laboratoriya</p></div>')
    nb = sum(len(t["z"]["R"]) for t in TOPICS); anc = "".join(f'<span id="{x}"></span>' for x in ("darslik", "model", "laboratoriya", "mashq", "simulyatorlar"))
    b = f"""<section class="hero7">{anc}<div class="container"><div><span class="eyebrow">8-SINF · FIZIKA · INTERAKTIV 3D DARSLIK</span>
<h1>Fizika 8. <span class="grad">Kuzat, o‘lcha, tushuntir</span></h1><p class="lead">Elektr va magnit hodisalarni 3D modelda kuzating, asbobdan o‘qing, hisoblang va xulosangizni dalil bilan ayting.</p>
<div class="actions"><a class="primary btn" href="#mavzular">Mavzular</a><a class="secondary btn" href="laboratoriya.html">3D laboratoriya</a><a class="secondary btn" href="masalalar.html">Masalalar</a><a class="secondary btn" href="natijalarim.html">Natijalarim</a></div>
<div class="chips"><span class="chip c">{len(BOBLAR)} bob · {len(TOPICS)} mavzu</span><span class="chip g">{nb} ta reja bandi (3D)</span><span class="chip a">{len(LABS)} ta laboratoriya</span><span class="chip v">{len(BANK)} ta topshiriq</span></div></div></div></section>
<div class="container" style="padding:2rem 0 3rem"><section class="doc-sec" id="mavzular"><h2>Mavzular</h2><p class="muted">Tartib darslik mundarijasi bo‘yicha. Har mavzuda nazariya, 3D model, reja bandlari, test va topshiriqlar bor; mashq sahifasi mashq daftaridagi asl raqamlarni saqlaydi.</p><div class="bobgrid">{''.join(c)}<div class="card" id="yakun"><span class="badge">darslik, 62–67-betlar</span><h3>Qo‘shimcha ma’lumotlar</h3><ul><li><a href="masalalar.html?manba=U">Umumiy test (15 savol)</a></li>{''.join(f'<li><a href="{f}">{n}</a></li>' for f, n in END)}<li><a href="laboratoriya.html#xavfsizlik">Xavfsizlik qoidalari</a></li></ul></div></div></section>
<section class="doc-sec gap" id="sinab"><h2>Sinab ko‘ring: Om qonuni</h2><p>Kuchlanishni ikki marta oshiring. Ampermetr ko‘rsatishi qanday o‘zgaradi? Avval taxmin qiling.</p>{v3("om", {"U": 6, "R": 12}, "U,R")}<p><a href="mavzu-2-7.html">Mavzuni ochish: 2.7. {TBY['2.7']['title']} →</a></p></section>
<section class="doc-sec gap" id="manba"><h2>Manbalar</h2>{ul(['«Fizika. 8-sinf» o‘quv qo‘llanmasi, yangi talqin: 5 bob, 41 mavzu, 67 bet.', '«Fizika. 8-sinf. Mashq daftari»: 41 mashq, 96 bet.'])}<p class="muted">Muallif izohi va «Muallif mashqi» yorlig‘i kitoblarda bo‘lmagan qo‘shimchalarni bildiradi. Batafsil: <a href="annotatsiya.html">Darslik haqida</a>.</p></section>
<section class="doc-sec gap" id="muallif"><h2>Mualliflar</h2><h3>Kitoblar</h3><p>Asos: 8-sinf uchun «yangi talqin» o‘quv qo‘llanmasi va mashq daftari (loyiha nusxalari). Kitob muqovasida muallif ismi ko‘rsatilmagan.</p><h3>Elektron nashr tuzuvchisi</h3><div class="author"><img src="img/muallif.webp" alt="Elektron nashr tuzuvchisi surati" width="96" height="96" loading="lazy"><div><b>{AUTHOR_FULL}</b><p class="muted">«Fizika 7» va avvalgi «Fizika 8» elektron darsliklarining muallifi.</p></div></div></section></div>"""
    return page("Kuzat, o‘lcha, tushuntir", "Fizika 8: 8-sinf uchun interaktiv 3D elektron darslik", "index.html#mavzular", b, three=True).replace("<title>Kuzat, o‘lcha, tushuntir — Fizika 8</title>", "<title>Fizika 8. Kuzat, o‘lcha, tushuntir</title>")


def annot_page():
    wk = open(os.path.join(P.WB, "kirish.txt"), encoding="utf-8").read().split("\n")
    i = next(i for i, l in enumerate(wk) if l.startswith("#SAHIFA Kirish")); a = [l for l in wk[:i] if not l.startswith("#SAHIFA")]; b = wk[i + 1:]; fx = lambda L: "".join(P.blocks([re.sub(r"^#BOLIM ", "## ", l) for l in L if l.strip() and (not l.startswith("#") or l.startswith("#BOLIM"))], "W"))
    fr = "".join(P.blocks([l for l in rd("front.txt") if not l.startswith("#")], "K"))
    S = [("tuzilma", "Sayt tuzilmasi", ul(["<b>Mavzu sahifasi</b> — 13 bo‘lim: kirishdan o‘qituvchi rejasigacha.", "<b>Mashq sahifasi</b> — 9 bo‘lim, topshiriqlar daftardagi asl raqami bilan.", "<b>Bob sahifasi</b> — kirish savollari, ilmiy-ommabop matn, loyiha, xulosa va nazorat savollari.", "<b>Laboratoriya</b> — kuzatish va mustaqil bajarish rejimlari.", "<b>Masalalar banki</b> — qidiruv, javob tekshiruvi, 3 pog‘onali yordam, 8 bosqichli usul.", "<b>Natijalarim</b> — faqat qurilmada saqlanadi, chop etish va CSV mavjud."])),
         ("kitob", "Darslikdan foydalanish", fr), ("daftar", "Mashq daftaridan foydalanish", fx(a)), ("daftar2", "Mashq bajarish va xavfsizlik", fx(b)),
         ("modellar", "3D modellar haqida", "<p>Har sahnada bitta hisob ko‘rinishni, sonlarni, jadvalni, grafikni va tekshiruvni boshqaradi. Shartli tasvir, o‘zgartirilgan masshtab va cheklovlar model ostida yozilgan. WebGL ishlamasa, model sonlari, jadvali va savoli matn ko‘rinishida qoladi.</p>"),
         ("huquq", "Manbalar va litsenziya", f'<p>Mavzu matni va topshiriqlar «yangi talqin» o‘quv qo‘llanmasi hamda mashq daftaridan olingan, reja bandlari, test va «Muallif mashqi» topshiriqlari elektron nashr uchun yozilgan. Elektron nashr mazmuni {LIC}, kodi MIT litsenziyasi ostida. Kitob PDF fayllari saytga qo‘yilmagan.</p>'),
         ("cheklov", "Cheklovlar", ul(["Virtual o‘lchash real tajriba o‘rnini bosmaydi.", "Izoh va chizma talab qiladigan javoblar avtomatik baholanmaydi: o‘quvchi namuna bilan solishtiradi.", "Narx va tariflar shartli qiymat.", "Natijalar boshqa qurilmaga ko‘chmaydi.", "Ovoz qurilmadagi tizim ovozidan olinadi; o‘zbekcha ovoz bo‘lmagan qurilmada tugma bu haqda xabar beradi."]))]
    s, toc = numbered(S)
    return page("Darslik haqida", "Fizika 8: tuzilma, manbalar va cheklovlar", "annotatsiya.html", hero([("index.html", "Bosh sahifa"), (None, "Darslik haqida")], "DARSLIK HAQIDA", "Darslik haqida", "Tuzilma, manbalar, foydalanish va cheklovlar.") + doc(toc, s))


def oqituvchi_page():
    rows = [(f'<a href="{t["file"]}#oqituvchi">{t["n"]}. {t["title"]}</a>', f'<span class="notranslate">{t["id"]}</span>', str(t["bet"]), str(t["w"]["bet"]), str(len(t["z"]["R"])), str(len(t["recs"]) + len(t["wrecs"])), f'<a href="{t["lab"]["file"]}">{t["lab"]["no"]}-ish</a>' if t.get("lab") else "mini-tajriba") for t in TOPICS]
    S = [("xarita", "Mavzular xaritasi", table(["Mavzu", "ID", "Darslik beti", "Daftar beti", "Reja bandi", "Topshiriq", "Laboratoriya"], rows)),
         ("dars", "Darsda foydalanish", ul(["Har mavzuning 13-bo‘limida 45 daqiqalik reja, jihozlar, xavfsizlik, savollar va baholash mezoni bor.", "Reja bandini proyektorda birga bajaring: avval sinf taxminini oling, keyin modelni ishga tushiring.", "Uy vazifasi uchun filtrli havola yuboring: <code>masalalar.html?mavzu=2.7</code>, <code>masalalar.html?bob=3&amp;daraja=yuqori</code>.", "Yillik taqsimot: <a href=\"reja.html\">taqvim-mavzu reja</a>."])),
         ("baho", "Laboratoriya mezonlari", table(["Mezon", "0", "1", "2"], [(MEZON[0][0], "Asosiy jihoz tanlanmagan", "1–2 xato", "To‘liq to‘g‘ri"), (MEZON[1][0], "Yarmidan kami to‘g‘ri", "Kamida yarmi to‘g‘ri", "Hammasi to‘g‘ri"), (MEZON[2][0], "Yarmidan kami to‘g‘ri", "Kamida yarmi to‘g‘ri", "Hammasi to‘g‘ri, birligi mos"), (MEZON[3][0], "To‘ldirilmagan", "Qisman to‘ldirilgan", "To‘liq to‘ldirilgan"), (MEZON[4][0], "Xulosa yo‘q", "Fikr bor, dalil yo‘q", "O‘lchangan songa tayangan (o‘qituvchi baholaydi)")])),
         ("natija", "Natijalarni yig‘ish", "<p>O‘quvchi «Natijalarim» sahifasidan hisobotni chop etadi yoki CSV yuklab beradi. CSV da o‘quvchi ismi bo‘lmaydi, uni o‘qituvchi o‘zi belgilaydi. Birinchi urinish va yordam olingan bandlar alohida ko‘rsatiladi.</p>"), ("javob", "Javoblar", "<p>Avtomatik tekshirish va mustaqil ishlash uchun javoblar sahifa kodida bor, shuning uchun sayt nazorat ishi uchun emas, mashq uchun mo‘ljallangan. Nazoratda sonlarni o‘zgartirib bering.</p>")]
    s, toc = numbered(S)
    return page("O‘qituvchi uchun", "Fizika 8: o‘qituvchi uchun yo‘riqnoma", "oqituvchi.html", hero([("index.html", "Bosh sahifa"), (None, "O‘qituvchi uchun")], "O‘QITUVCHI UCHUN", "O‘qituvchi uchun", "Mavzular xaritasi, dars rejalari va baholash.") + doc(toc, s))


def zichlik_page():
    return f"""<!doctype html>
<html lang="uz-Latn"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Interaktiv model: zichlik (3D) — {SITE}</title><meta name="description" content="Interaktiv model: zichlik (3D), 7-sinfdan takrorlash">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">{HEAD_JS}<script src="js/alifbo.js?v={VER}"></script>
<link rel="stylesheet" href="vendor/fonts/fonts.css?v={VER}"><link rel="stylesheet" href="css/model3d.css?v={VER}"></head>
<body><div id="stage"><div id="labels"></div><div id="lupa" hidden><span>Lupa</span></div><div id="hud" aria-live="polite"></div></div>
<div class="top"><button class="ibtn" id="full" type="button" aria-label="To‘liq ekran" title="To‘liq ekran (F)">⛶</button><nav id="scenes" aria-label="Sahnalar"></nav></div>
<aside id="side" aria-label="Boshqaruv paneli"></aside><div id="cap" role="status"></div><div id="loader">3D MODEL TAYYORLANMOQDA…</div>
<script src="vendor/three/three.min.js"></script><script src="js/f8.js?v={VER}"></script><script src="js/darslik8.js?v={VER}"></script><script src="js/model-zichlik.js?v={VER}"></script></body></html>
"""


def model_html():
    data = {t["sc"]: [t["n"], strip(t["title"]), t["file"], ",".join(SAHNA[t["sc"]]["ctl"]), SAHNA[t["sc"]]["def"]] for t in TOPICS}
    b = f'<div class="container model-full"><nav class="crumbs" aria-label="Yo‘l"><a href="index.html">Bosh sahifa</a> / <a href="laboratoriya.html">3D laboratoriya</a> / <a data-back href="laboratoriya.html#modellar">mavzu</a></nav><h1 class="mtitle">3D model</h1><div data-sahna-host></div><script type="application/json" id="sahnalar">{json.dumps(data, ensure_ascii=False)}</script></div>'
    return page("3D model", "Fizika 8: mavzu modeli to‘liq oynada", "laboratoriya.html", b, three=True)


def notfound():
    return page("Sahifa topilmadi", "404", "", '<div class="container" style="padding:4rem 0"><h1>Sahifa topilmadi</h1><p>Manzil o‘zgargan bo‘lishi mumkin. <a href="index.html">Bosh sahifaga qaytish</a> yoki <a href="moslik.html">eski va yangi mavzular jadvali</a>.</p><p lang="ru">Страница не найдена. <a href="index.html?lang=ru">Вернуться на главную</a>.</p><p lang="en">Page not found. <a href="index.html?lang=en">Back to the home page</a>.</p></div>').replace("<head>", '<head><base href="/8-Fizika/">', 1)


def pages():
    d = {"index.html": index_page(), "laboratoriya.html": lab_index(), "masalalar.html": masalalar_page(), "natijalarim.html": natijalar_page(), "annotatsiya.html": annot_page(), "oqituvchi.html": oqituvchi_page(), "model.html": model_html(), "model-zichlik.html": zichlik_page(), "404.html": notfound()}
    for b in BOBLAR: d[f"bob-{b['n']}.html"] = bob_page(b)
    for L in LABS: d[L["file"]] = lab_page(L)
    d.update(yakun()); return d


# ---------- Eski manzillar ----------
MIG = []


def arxiv(OUT):
    """Eski saytdagi sahifalar arxiv/ ga ko'chadi; ildizdagi eski nomlar yangi sahifaga olib boradi; interaktiv/ o'z joyida qoladi."""
    if not os.path.isdir(R8): return
    A = os.path.join(OUT, "arxiv"); os.makedirs(A, exist_ok=True); MIG.clear()
    for d in ("css", "js", "img", "vendor"): shutil.copytree(os.path.join(R8, d), os.path.join(A, d), dirs_exist_ok=True)
    shutil.copytree(os.path.join(R8, "interaktiv"), os.path.join(OUT, "interaktiv"), dirs_exist_ok=True)
    note = '<div style="background:#fff3cd;color:#4a3800;padding:.6rem 1rem;text-align:center;font:600 15px system-ui">Bu avvalgi nashrning arxiv nusxasi. <a style="color:#003a8c" href="../{0}">Yangi darslikdagi sahifani ochish</a></div>'
    names = sorted(os.path.basename(f) for f in glob.glob(os.path.join(R8, "*.html")) if not f.endswith("404.html"))
    M = {f"mavzu{i}.html": t["file"] for i, t in enumerate(TOPICS, 1)}; M.update(ESKI_LAB)
    for n in names:
        s = open(os.path.join(R8, n), encoding="utf-8").read(); new = M.get(n, n)
        s = re.sub(r'((?:href|src|data-[\w-]+)=")interaktiv/', r"\1../interaktiv/", s).replace("'interaktiv/", "'../interaktiv/"); s = re.sub(r"(<body[^>]*>)", lambda m: m[1] + note.format(new), s, count=1).replace("<head>", '<head><meta name="robots" content="noindex">', 1)
        open(os.path.join(A, n), "w", encoding="utf-8").write(s)
        if n in M:
            open(os.path.join(OUT, n), "w", encoding="utf-8").write(f'<!doctype html><html lang="uz-Latn"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Sahifa ko‘chdi — Fizika 8</title><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{new}"><script>location.replace("{new}"+location.search)</script></head><body><p>Bu sahifa ko‘chdi: <a href="{new}">yangi manzil</a> · <a href="arxiv/{n}">avvalgi nusxa</a></p></body></html>')
        why = "avvalgi 1–41 tartib yangi 41 mavzuga bir xil ketma-ketlikda mos" if n.startswith("mavzu") else "shu mavzudagi virtual laboratoriya" if n in ESKI_LAB else "manzil saqlangan, mazmun yangilangan"
        MIG.append([n, new, why])
    for f in sorted(glob.glob(os.path.join(R8, "interaktiv", "*.html"))): MIG.append(["interaktiv/" + os.path.basename(f), "interaktiv/" + os.path.basename(f), "eski simulyator o‘z manzilida saqlangan"])
    # arxiv app.js ovoz ro'yxatini so'raydi; eski repoda u yo'q, bo'sh ro'yxat 404 xatosining oldini oladi
    os.makedirs(os.path.join(A, "audio", "uz"), exist_ok=True)
    with open(os.path.join(A, "audio", "uz", "manifest.json"), "w", encoding="utf-8") as fh: fh.write('{"files":[]}')
    # eski ichki havolalardagi bo'limlar: index#...
    for x, y in (("darslik", "#mavzular"), ("mavzular", "#mavzular"), ("model", "#sinab"), ("laboratoriya", "laboratoriya.html"), ("mashq", "masalalar.html"), ("simulyatorlar", "laboratoriya.html#simulyatorlar"), ("muallif", "#muallif")): MIG.append([f"index.html#{x}", f"index.html#{x}", f"langar saqlangan, tegishli bo‘lim: {y}"])


# ---------- CSV jadvallar ----------
def wcsv(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f: csv.writer(f).writerows([[("'" + c if c and isinstance(c, str) and c[0] in "=+-@" and not re.match(r"-?[\d.,]+$", c) else c) for c in r] for r in rows])


def jadvallar(ROOT, OUT):
    H = os.path.join(ROOT, "hujjat"); os.makedirs(H, exist_ok=True); done = "tayyor"
    q = [["Manba", "PDF beti", "Bosma bet", "Tur", "Bob", "Asl raqam", "Nomi", "ID", "Bog‘langan ID", "Sayt manzili", "Holat"]]; K, W = "Darslik", "Mashq daftari"
    add = lambda src, bet, tur, bob, no, nom, id_, bog, url, st=done: q.append([src, bet, bet, tur, bob, no, plain(nom), id_, bog, url, st])
    for p, tur, nom, url, st in ((1, "muqova", "Muqova", "index.html#manba", "sayt muqovasi bilan almashtirilgan"), (2, "mundarija", "Mundarija", "index.html#mavzular", done), (3, "mundarija", "Mundarija (davomi)", "index.html#mavzular", done), (4, "yo‘riqnoma", "Bu kitobdan qanday foydalaniladi", "annotatsiya.html#kitob", done), (62, "umumiy test", "Umumiy test", "masalalar.html?manba=U", done), (63, "ma’lumotnoma", "Belgilashlar va birliklar", "qoshimcha.html", done), (64, "ma’lumotnoma", "Asosiy formulalar", "formulalar.html", done), (65, "ma’lumotnoma", "Glossariy", "glossariy.html", done), (66, "ma’lumotnoma", "Glossariy (davomi)", "glossariy.html", done), (67, "ma’lumotnoma", "Eski va yangi mavzular", "moslik.html", done)): add(K, p, tur, "", "", nom, "", "", url, st)
    for b in BOBLAR:
        n = b["n"]; a, z = BPAGE[n]; add(K, a, "bob kirishi", n, f"{n}-bob", b["title"], f"F8-B{n:02d}", "", f"bob-{n}.html"); naz = [r for r in BANK if r["src"] == "N" and r["bob"] == n]
        for p in range(max(t["bend"] for t in TOPICS if t["bob"] == n), z + 1): add(K, p, "bob yakuni (loyiha, xulosa, nazorat, baholash)", n, "", b["title"], f"F8-B{n:02d}", "; ".join(r["id"] for r in naz if r["bet"] == p), f"bob-{n}.html#loyiha")
    for i, t in enumerate(TOPICS):
        for p in range(t["bet"], t["bend"] + 1): add(K, p, "mavzu", t["bob"], t["n"], t["title"], t["id"], t["wid"], t["file"])
        for r in t["z"]["R"]: add("Elektron nashr", "", "reja bandi", t["bob"], "", r["t"], r["id"], t["id"], f"{t['file']}#{r['id']}")
        for x in t["tajriba"]: add(K, t["bet"], "tajriba", t["bob"], t["n"], x[0], t["lab"]["id"] if t.get("lab") else "", t["id"], (t["lab"]["file"] if t.get("lab") else t["file"] + "#lab"))
        for x in t["topsh"]: add(K, t["bet"], "faollashtiruvchi topshiriq", t["bob"], t["n"], x[0], "", t["id"], t["file"] + "#lab")
        for p in range(t["w"]["bet"], t["wend"] + 1): add(W, p, "mashq", t["bob"], f"{t['n']}-mashq", t["w"]["title"], t["wid"], t["id"], t["mfile"])
    for r in BANK:
        t = TBY[r["topic"]]; add(W if r["src"] == "W" else K, r["bet"], "topshiriq", r["bob"], r["ref"], TUR[r["tur"]], r["id"], t["wid"] if r["src"] == "W" else t["id"], (t["mfile"] if r["src"] == "W" else t["file"]) + "#" + r["id"])
    for p, tur, nom, url in ((1, "muqova", "Muqova", "index.html#manba"), (2, "mundarija", "Mundarija", "index.html#mavzular"), (3, "yo‘riqnoma", "Majmuadan foydalanish", "annotatsiya.html#daftar"), (4, "yo‘riqnoma", "Kirish va xavfsizlik", "annotatsiya.html#daftar2"), (94, "glossariy", "Glossariy", "glossariy.html"), (95, "glossariy", "Glossariy (davomi)", "glossariy.html"), (96, "glossariy", "Glossariy (davomi)", "glossariy.html")): add(W, p, tur, "", "", nom, "", "", url)
    for src, N in ((K, 67), (W, 96)):  # har bir PDF beti tasniflangan bo'lsin
        have = {r[1] for r in q[1:] if r[0] == src}; miss = [p for p in range(1, N + 1) if p not in have]
        for p in miss:
            t = max((t for t in TOPICS if (t["bet"] if src == K else t["w"]["bet"]) <= p), key=lambda t: ORD.index(t["n"])); add(src, p, "mavzu davomi" if src == K else "mashq davomi", t["bob"], t["n"], t["title"], t["id"] if src == K else t["wid"], "", t["file"] if src == K else t["mfile"])
    wcsv(os.path.join(H, "QAMROV.csv"), q)
    m = [["ID", "Manba", "Bet", "Mashq yoki bo‘lim", "Topshiriq", "Kichik band", "Tur", "Daraja", "Tekshiruv usuli", "Birlik", "Aniqlik", "Mavzu ID", "Havola"]]
    for r in BANK:
        t = TBY[r["topic"]]; f = t["mfile"] if r["src"] == "W" else t["file"]
        for s in r["subs"]:
            ps = s["parts"] or []; m.append([r["id"] + ("-" + s["l"] if s["l"] else ""), SRC[r["src"]], r["bet"], r["ref"].split(", ")[0], r["ref"].split(", ")[-1], s["l"], TUR[r["tur"]], DARAJA[r["daraja"]], " + ".join("son" if "v" in p else "so‘z" if "s" in p else "tanlov" for p in ps) or "namuna javob va o‘zini baholash", "; ".join(p["u"] for p in ps if p.get("u")), "; ".join(f"±{p.get('t', .02) * 100:g} %" for p in ps if "v" in p), t["id"], f"{f}#{r['id']}"])
    wcsv(os.path.join(H, "MASALALAR.csv"), m)
    o = [["Model ID", "Mavzu", "Mashq", "Sahna", "O‘zgartiriladigan kattalik", "Natija", "Qonun", "Cheklov", "Nazorat misoli", "Sinov holati"]]
    for t in TOPICS:
        S = SAHNA[t["sc"]]; ch = S.get("chk") or []
        o.append([f"F8-X-{t['sc']}", t["n"], t["n"] + "-mashq", S["title"], "; ".join(f"{c['l']}{', ' + c['u'] if c.get('u') else ''}" for c in S["ctl"].values()), "; ".join(v[0] + (", " + v[1] if v[1] else "") for v in S["read"].values()), plain(S["law"]), S["lim"], json.dumps(ch, ensure_ascii=False)[:300], "hisob tekshirildi (gen/sahna_meta.js)"])
    for k, nom, naz in (("hajm", "Bir xil hajm, har xil massa", "bir xil hajm: massa zichlikka proporsional"), ("kub", "Kub", "2 cm, 21,6 g: 8 cm³ va 2,7 g/cm³"), ("tosh", "Tosh", "75 g, 40 → 70 mL: 30 cm³ va 2,5 g/cm³"), ("suyuqlik", "Suyuqlik", "80/180 g, 125 mL: 100 g, 800 kg/m³"), ("suzish", "Suzish", "600/1000: 60 %"), ("aysberg", "Aysberg", "920/1025: 89,76 % va 10,24 %"), ("minora", "Zichlik minorasi", "qatlamlar zichlik bo‘yicha"), ("kema", "Temir kema", "o‘rtacha zichlik 1000 dan kichik")): o.append([f"F8-X-zichlik-{k}", "7-sinfdan takrorlash", "", nom, "massa, hajm yoki modda", "zichlik, suzish holati", "ρ = m/V", "ideallashtirilgan jism va suyuqlik", naz, "SINOVLAR.md ga qarang"])
    wcsv(os.path.join(H, "MODELLAR.csv"), o)
    wcsv(os.path.join(H, "MIGRATSIYA.csv"), [["Eski manzil", "Yangi manzil", "Moslik sababi", "Tekshiruv natijasi"]] + [[a, b, c, "fayl mavjud" if os.path.exists(os.path.join(OUT, b.split("#")[0])) else "TOPILMADI"] for a, b, c in MIG])
    print("CSV:", len(q) - 1, len(m) - 1, len(o) - 1, len(MIG))
