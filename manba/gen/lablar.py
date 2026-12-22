"""9 ta laboratoriya ishi: kitobdagi TAJRIBA bandlari asosida (jadval ustunlari, qatorlar, namoyish, jihozlar).
cols: [kalit, nomi, birligi, 'set'|'read'|'calc', ruxsat (read) yoki formula (calc)]"""
L = {}


def lab(n, **k):
    L[n] = k


lab("1.5", sc="sfera", p=dict(sh=0, q=5, x=15), ctl="x,q",
    maqsad="zaryadlangan shar ichida va atrofida elektr maydon kuchlanganligi qanday taqsimlanishini aniqlaysiz",
    xavf="Bu ish faqat virtual. Yuqori kuchlanish manbai bilan real tajribani o‘qituvchi ko‘rsatadi; uyda takrorlash mumkin emas.",
    cols=[["x", "Markazdan masofa r", "cm", "set"], ["E", "Kuchlanganlik E", "N/C", "read", 15], ["K", "E·r² / 1000", "N·cm²/C", "calc", "E*x*x/1000"]],
    rows=[dict(x=[3, 8, 1]), dict(x=[12, 14, 1]), dict(x=[18, 22, 1]), dict(x=[28, 36, 1])],
    demo=[[dict(x=5), "Zond shar ichida: 10 cm li sharning ichida maydon yo‘q, kuchlanganlik nolga teng."], [dict(x=11), "Zond sirtdan sal tashqarida: maydon eng kuchli."],
          [dict(x=22), "Masofa 2 marta ortdi. Kuchlanganlik taxminan 4 marta kamaydi."], [dict(x=33), "Uzoqlashgan sari maydon zaiflashadi, lekin birdan yo‘qolmaydi."]],
    equip=[["Izolator taglikdagi metall shar", 1, "zaryad yerga o‘tib ketmasligi kerak"], ["Elektr maydon zondi", 1, "kuchlanganlikni o‘lchaydi"], ["Chizg‘ich", 1, "masofani o‘lchaydi"], ["Ampermetr", 0, "bu yerda tok yo‘q"], ["Magnit", 0, "elektr maydonni o‘lchamaydi"], ["Tarozi", 0, "massa kerak emas"]],
    xulosa=["Shar ichida va tashqarisida E qanday o‘zgardi? E·r² haqida nima deysiz?", "Shar ichida E = 0. Tashqarida masofa ortishi bilan E kamayadi, E·r² ko‘paytma esa deyarli o‘zgarmaydi. Demak, E masofa kvadratiga teskari proporsional."],
    savol="Yashin urganda metall kuzovli avtomobil ichidagi odam nima uchun himoyalangan?")
lab("2.3", sc="kuchlanish", p=dict(n=1, t=0, q=10), ctl="n,t",
    maqsad="ketma-ket ulangan elementlar batareyasining kuchlanishini o‘lchab, elementlar soniga bog‘liqligini topasiz",
    xavf="Real ishda faqat 1,5 V li elementlardan foydalaning, batareyani qisqa tutashtirmang.",
    cols=[["n", "Elementlar soni n", "ta", "set"], ["U", "Kuchlanish U", "V", "read", .06], ["U1", "U / n", "V", "calc", "U/n"]],
    rows=[dict(n=1), dict(n=[2, 3, 1]), dict(n=[4, 5, 1]), dict(n=6)],
    demo=[[dict(n=1), "Bitta element: voltmetr 1,5 V ko‘rsatadi."], [dict(n=3), "Uch element ketma-ket, «+» uchi keyingisining «–» uchiga tegib turibdi."], [dict(n=5), "Har qo‘shilgan element kuchlanishga 1,5 V qo‘shadi."], [dict(n=5, t=1), "Bitta element teskari qo‘yilsa, u qarshi ishlaydi va kuchlanish 3 V ga kamayadi."]],
    equip=[["1,5 V li elementlar", 1, "tok manbai"], ["Voltmetr", 1, "kuchlanishni o‘lchaydi"], ["Ulash simlari", 1, "zanjir yig‘ish uchun"], ["Tarozi", 0, "massa kerak emas"], ["220 V li tarmoq", 0, "bu ish uchun xavfli va keraksiz"], ["Termometr", 0, "harorat o‘lchanmaydi"]],
    xulosa=["Batareya kuchlanishi elementlar soniga qanday bog‘liq?", "Kuchlanish elementlar soniga to‘g‘ri proporsional: har bir element 1,5 V qo‘shadi, U/n nisbat o‘zgarmaydi."],
    savol="Pultda bitta batareya teskari qo‘yilsa, nima uchun u ishlamaydi?")
lab("2.4", sc="tok", p=dict(I=.5, t=60), ctl="I,t",
    maqsad="zanjirning turli qismlarida tok kuchini solishtirasiz va I = q/t nisbatni tekshirasiz",
    xavf="Ampermetrni manbaga to‘g‘ridan to‘g‘ri ulamang: u iste’molchi bilan ketma-ket turishi kerak.",
    cols=[["I", "Belgilangan tok", "A", "set"], ["t", "Vaqt t", "s", "set"], ["q", "O‘tgan zaryad q", "C", "read", .6], ["In", "q / t", "A", "calc", "q/t"]],
    rows=[dict(I=[.2, .4, .1], t=30), dict(I=[.5, .8, .1], t=60), dict(I=[1, 1.4, .1], t=60), dict(I=[1.5, 2, .1], t=120)],
    demo=[[dict(I=.5, t=30), "Ikki ampermetr zanjirning ikki joyida. Ikkalasi ham 0,5 A ko‘rsatadi."], [dict(I=.5, t=60), "Vaqt 2 marta ortdi: o‘tgan zaryad ham 2 marta ortdi."], [dict(I=1, t=60), "Tok ikki marta ortganda zaryad ham ikki marta ortadi. Ampermetrlar yana bir xil."], [dict(I=2, t=60), "q/t nisbat har safar ampermetr ko‘rsatishiga teng chiqadi."]],
    equip=[["Batareya", 1, "tok manbai"], ["Ikkita ampermetr", 1, "tokni ikki joyda o‘lchaydi"], ["Lampochka", 1, "iste’molchi"], ["Sekundomer", 1, "vaqtni o‘lchaydi"], ["Menzurka", 0, "suyuqlik yo‘q"], ["Elektroskop", 0, "zanjirdagi tokni o‘lchamaydi"]],
    xulosa=["Lampochkadan oldin va keyin tok farq qildimi? q/t nimaga teng chiqdi?", "Tok hamma joyda bir xil. q/t nisbat ampermetr ko‘rsatgan tok kuchiga teng, demak, lampochka tokni «yeb qo‘ymaydi»."],
    savol="Nima uchun ampermetrni zanjirning istalgan joyiga ulash mumkin?")
lab("2.6", sc="reostat", p=dict(x=50, mode=0), ctl="x",
    maqsad="reostat yordamida lampochkadagi tok kuchini rostlaysiz va lampochka qarshiligini o‘lchovlardan topasiz",
    xavf="Reostatni to‘liq qarshilikdan boshlab ulang: tok birdan katta bo‘lib ketmaydi.",
    cols=[["x", "Surgich holati", "%", "set"], ["I", "Tok kuchi I", "A", "read", .012], ["U", "Lampochkadagi kuchlanish U", "V", "read", .12], ["R", "U / I", "Ω", "calc", "U/I"]],
    rows=[dict(x=100), dict(x=[60, 75, 5]), dict(x=[25, 45, 5]), dict(x=0)],
    demo=[[dict(x=100), "Surgich oxirida: 40 Ω to‘liq ulangan, lampochka xira yonadi."], [dict(x=50), "Ulangan qism 20 Ω. Tok ortdi, lampochka yorishdi."], [dict(x=0), "Reostat qarshiligi nol, tok eng katta: 1,2 A."], [dict(x=25), "Surgich orqali tokni ravon o‘zgartirish mumkin, manbani almashtirish shart emas."]],
    equip=[["Reostat 40 Ω", 1, "tokni rostlaydi"], ["Ampermetr", 1, "tokni o‘lchaydi"], ["Voltmetr", 1, "lampochkadagi kuchlanishni o‘lchaydi"], ["Lampochka va 12 V li manba", 1, "zanjir uchun kerak"], ["Kompas", 0, "bu yerda keraksiz"], ["Kondensator", 0, "o‘zgarmas tokni rostlamaydi"]],
    xulosa=["Ulangan qism kamayganda tok qanday o‘zgardi? U/I nisbat-chi?", "Ulangan qism qarshiligi kamayganda tok ortadi. Lampochka uchun U/I nisbat modelda 10 Ω bo‘lib qoladi."],
    savol="Musiqa kolonkasi ovozini burovchi murvat qaysi asbobga o‘xshab ishlaydi?")
lab("2.7", sc="om", p=dict(U=2, R=12), ctl="U,R",
    maqsad="tok kuchining kuchlanishga bog‘liqligini tekshirasiz va rezistor qarshiligini aniqlaysiz",
    xavf="Real ishda rezistor qiziydi: o‘lchashlar orasida kalitni uzib qo‘ying.",
    cols=[["U", "Kuchlanish U", "V", "set"], ["I", "Tok kuchi I", "A", "read", .006], ["R1", "Qarshilik U / I", "Ω", "calc", "U/I"]],
    rows=[dict(U=[2, 4, 1]), dict(U=[5, 8, 1]), dict(U=[9, 14, 1]), dict(U=[16, 24, 1])],
    demo=[[dict(U=0), "Kuchlanish nol: tok yo‘q, nuqta koordinatalar boshida."], [dict(U=6), "6 V da ampermetr 0,50 A ko‘rsatadi."], [dict(U=12), "Kuchlanish 2 marta ortdi, tok ham 2 marta ortdi: 1,00 A."], [dict(U=24), "Barcha nuqtalar bitta to‘g‘ri chiziqda. Uning qiyaligi 1/R ga teng."]],
    equip=[["Rostlanadigan manba", 1, "kuchlanishni o‘zgartiradi"], ["Rezistor", 1, "qarshiligi aniqlanadi"], ["Ampermetr", 1, "ketma-ket ulanadi"], ["Voltmetr", 1, "parallel ulanadi"], ["Sekundomer", 0, "vaqt o‘lchanmaydi"], ["Elektromagnit", 0, "kerak emas"]],
    xulosa=["I(U) grafigi qanday chiziq bo‘ldi? U/I nisbat haqida nima deysiz?", "Grafik koordinatalar boshidan o‘tuvchi to‘g‘ri chiziq. U/I nisbat barcha o‘lchashlarda bir xil: rezistor qarshiligi kuchlanishga bog‘liq emas."],
    savol="Rezistor o‘rniga cho‘g‘lanma lampochka ulansa, grafik nima uchun egiladi?")
lab("2.9", sc="parallel", p=dict(U=12, R1=6, R2=12, K=1), ctl="R1,R2,K",
    maqsad="parallel tarmoqlardagi toklarni o‘lchab, umumiy tok bilan solishtirasiz",
    xavf="Parallel tarmoq qo‘shilsa, umumiy tok ortadi. Real ishda manbaning ruxsat etilgan tokidan oshirmang.",
    cols=[["R2", "R₂", "Ω", "set"], ["I1", "I₁", "A", "read", .015], ["I2", "I₂", "A", "read", .015], ["I", "Umumiy tok I", "A", "read", .015], ["S", "I₁ + I₂", "A", "calc", "I1+I2"]],
    rows=[dict(R2=[4, 6, 1]), dict(R2=[8, 10, 1]), dict(R2=[12, 16, 1]), dict(R2=[20, 24, 1])],
    demo=[[dict(K=0), "R₂ kaliti uzilgan: tok faqat R₁ orqali o‘tadi."], [dict(K=1, R2=12), "Kalit ulandi. R₁ dagi tok o‘zgarmadi, umumiy tok ortdi."], [dict(K=1, R2=6), "Tarmoqlar bir xil bo‘lsa, toklar ham teng."], [dict(K=1, R2=3), "Qarshiligi kichik tarmoqdan katta tok o‘tadi."]],
    equip=[["Ikkita rezistor", 1, "parallel tarmoqlar"], ["Uchta ampermetr", 1, "uchta tokni o‘lchaydi"], ["Manba 12 V", 1, "zanjirni ta’minlaydi"], ["Kalit", 1, "tarmoqni uzadi"], ["Dinamometr", 0, "kuch o‘lchanmaydi"], ["Menzurka", 0, "hajm o‘lchanmaydi"]],
    xulosa=["Umumiy tok tarmoqlardagi toklar bilan qanday bog‘langan?", "Umumiy tok tarmoqlardagi toklar yig‘indisiga teng: I = I₁ + I₂. Bir tarmoqni uzish ikkinchisidagi tokni o‘zgartirmaydi."],
    savol="Uydagi chiroqlar nima uchun parallel ulanadi?")
lab("3.2", sc="om", p=dict(U=6, R=12), ctl="U", nom="Lampochkaning quvvatini aniqlash",
    maqsad="kuchlanish va tok kuchini o‘lchab, iste’molchining quvvatini hisoblaysiz",
    xavf="Real ishda lampochka qizib turadi, qo‘l tekkizmang. Faqat past kuchlanishli manbadan foydalaning.",
    cols=[["U", "Kuchlanish U", "V", "set"], ["I", "Tok kuchi I", "A", "read", .006], ["P", "Quvvat P = I·U", "W", "calc", "I*U"]],
    rows=[dict(U=[3, 5, 1]), dict(U=[6, 9, 1]), dict(U=[10, 14, 1]), dict(U=[18, 24, 1])],
    demo=[[dict(U=6), "Iste’molchi 12 Ω li rezistor bilan almashtirilgan. 6 V da tok 0,50 A, quvvat 3 W."], [dict(U=12), "Kuchlanish 2 marta ortdi: tok 1,00 A, quvvat 12 W, ya’ni 4 marta katta."], [dict(U=3), "Kuchlanish kamayganda quvvat keskin kamayadi."]],
    equip=[["Past kuchlanishli manba", 1, "xavfsiz ta’minlash"], ["Ampermetr", 1, "ketma-ket ulanadi"], ["Voltmetr", 1, "iste’molchiga parallel ulanadi"], ["Lampochka yoki rezistor", 1, "quvvati aniqlanadi"], ["Uy tarmog‘i rozetkasi", 0, "220 V bilan tajriba o‘tkazilmaydi"], ["Kompas", 0, "kerak emas"]],
    xulosa=["Kuchlanish 2 marta ortganda quvvat necha marta ortdi? Sababi nima?", "Qarshilik o‘zgarmasa, kuchlanish bilan birga tok ham 2 marta ortadi. Shuning uchun P = I·U quvvat 4 marta ortadi."],
    savol="Lampochka ustidagi «12 V, 6 W» yozuvi nimani bildiradi?")
lab("4.2", sc="elektrolit", p=dict(x=0, n=20, U=6), ctl="x,n,U",
    maqsad="eritmalarning tok o‘tkazishini solishtirasiz va tuz miqdorining ta’sirini o‘lchaysiz",
    xavf="Real ishda 9 V dan yuqori kuchlanish ishlatmang, eritmani tatib ko‘rmang, xonani shamollating.",
    cols=[["n", "Tuz miqdori", "g/l", "set"], ["I", "Tok kuchi I", "mA", "read", 6], ["R", "Qarshilik U / I", "Ω", "calc", "6/(I/1000)"]],
    rows=[dict(n=[5, 10, 5]), dict(n=[15, 25, 5]), dict(n=[30, 45, 5]), dict(n=[60, 80, 5])],
    demo=[[dict(x=2), "Toza suv: ionlar deyarli yo‘q, lampochka yonmaydi."], [dict(x=1), "Shakar suvda eriydi, lekin ionlarga ajralmaydi. Tok yana deyarli nol."], [dict(x=0, n=10), "Osh tuzi Na⁺ va Cl⁻ ionlariga ajraldi: tok paydo bo‘ldi."], [dict(x=0, n=60), "Tuz ko‘paysa, ionlar ham ko‘payadi va tok ortadi."]],
    equip=[["Ikki elektrod", 1, "eritmaga tok kiritadi"], ["Batareya 6 V", 1, "xavfsiz manba"], ["Milliampermetr", 1, "tokni o‘lchaydi"], ["Osh tuzi, shakar, distillangan suv", 1, "solishtiriladigan moddalar"], ["Magnit", 0, "kerak emas"], ["Elektroskop", 0, "eritma tokini o‘lchamaydi"]],
    xulosa=["Qaysi modda eritmasi tok o‘tkazdi? Tuz miqdori ortganda qarshilik qanday o‘zgardi?", "Tokni osh tuzi eritmasi o‘tkazdi, chunki unda ionlar bor. Tuz ko‘paygan sari tok ortadi, eritmaning qarshiligi kamayadi."],
    savol="Nima uchun ho‘l qo‘l bilan elektr asbobga tegish xavfli?")
lab("5.8", sc="rele", p=dict(N=20, I=1, c=1), ctl="N,I,c",
    maqsad="elektromagnitning ko‘tarish kuchi o‘ramlar soni, tok va o‘zakka qanday bog‘liqligini tekshirasiz",
    xavf="Real ishda g‘altak qiziydi: tokni bir necha sekunddan ortiq ulab turmang.",
    cols=[["N", "O‘ramlar soni N", "ta", "set"], ["I", "Tok kuchi I", "A", "set"], ["n", "Ko‘tarilgan qisqichlar", "ta", "read", .5], ["x", "N·I", "A·o‘ram", "calc", "N*I"]],
    rows=[dict(N=20, I=1), dict(N=[40, 60, 10], I=1), dict(N=[70, 90, 10], I=1), dict(N=[30, 60, 10], I=2)],
    demo=[[dict(I=0), "Tok yo‘q: elektromagnit hech narsani tortmaydi."], [dict(I=1), "20 o‘ram, 1 A: 4 ta qisqich ko‘tarildi."], [dict(N=60, I=1), "O‘ramlar ko‘paydi, ko‘tarish kuchi ortdi. Rele ham ulandi."], [dict(N=60, I=1, c=0), "O‘zaksiz g‘altakning maydoni juda kuchsiz."]],
    equip=[["Izolyatsiyali mis sim", 1, "g‘altak o‘raladi"], ["Yumshoq temir mix", 1, "o‘zak"], ["Batareya va kalit", 1, "tok beradi va uzadi"], ["Qog‘oz qisqichlar", 1, "ko‘tarish kuchini solishtirish uchun"], ["Yog‘och tayoqcha", 0, "o‘zak sifatida maydonni kuchaytirmaydi"], ["Voltmetr", 0, "bu ishda kuchlanish o‘lchanmaydi"]],
    xulosa=["Ko‘tarilgan qisqichlar soni N·I ga qanday bog‘liq?", "N·I ortishi bilan ko‘tarish kuchi ortadi. Katta qiymatlarda o‘sish sekinlashadi, chunki temir o‘zak to‘yinishga yaqinlashadi."],
    savol="Kran elektromagniti nima uchun doimiy magnitdan qulayroq?")
