# 8-Fizika: audit va sinov bosqichi hisoboti

Sana: 27.12.2026. Tarmoq: `8-fizika-yakuniy-audit`. Tasdiqlovchi: Dadaxon ustoz.

**Holati: sinov bosqichi tugadi. Qolgan mavzularga tatbiq etish uchun tasdiq kutilmoqda.** Majburiy tekshiruvlarning bir qismi ochiq, shuning uchun darslik hali «to‘liq tayyor» emas.

## 1. Qisqa xulosa

- **Qamrov.** 262 sahifa uch tilda, ya’ni 786 holatning hammasi brauzerda ochildi. 22 025 ta sinov natijasi yozildi, yana 1 653 tasi taqqoslash uchun o‘zgartirilmagan nusxada olindi.
- **Tuzatilgan sahifalar.** Bosh sahifa, 1-bob, 1.1-mavzu (nazariya, test, ichki laboratoriya), 1.1 mashq va masalalari, 3.2 mustaqil laboratoriyasi uch tilda tuzatildi. 1-bobga tegishli mustaqil laboratoriya yo‘q, shuning uchun sinov uchun 3.2 olindi.
- **Til tanlagichi.** Yuqori panelda bitta umumiy tanlagich bor sahifa holatlari: 462 → 471. 51 ichki va 9 mustaqil laboratoriyada, topshiriq va to‘liq ekran oynalarida ichki tanlagich 0 ta.
- **Qolgan tarjima.** Qolgan 50 mavzu sahifasining har birida RU va EN da 14–17 ta doimiy yozuv o‘zbekcha turibdi (N-17), laboratoriyalarning 234 xabari (N-16) va 106 qo‘shimcha sahifa (N-10) hali tarjima qilinmagan.
- **Nazariya ovozi.** 153 nazariy bayondan 0 tasining yozuvi bor. O‘qish matni 153 tasi uchun tayyor, lekin ovozni yozish uchun model yuklab olishga ruxsat kerak. Mashq, masala, laboratoriya va yordam yozuvlarining 4 653 bo‘lagi texnik sinovdan o‘tdi. Ularni inson hali tinglamagan.
- **Fizika.** 922 sonli topshiriqning asosiy javobi mustaqil hisoblandi: 921 tasi mos, bittasini (`masala-6-8` M6) yechib bo‘lmaydi. «Yangi vaziyat» savollaridan 47 tasining kaliti noto‘g‘ri (5-bob). Matn, formula, belgi va kalitlarda jami 497 xato tasdiqlandi: 8 tasi tuzatildi, 479 tasining tuzatishi tayyor, 10 tasi muallif qarorini kutmoqda.
- **Nuqsonlar.** 40 nuqsondan 11 tasi tuzatildi, 12 tasi sinov doirasida tuzatildi, qolganlari ochiq: [nuqsonlar.md](nuqsonlar.md).

## 2. Ustozdan kutilayotgan qarorlar

| № | Qaror | Nega kerak | Taklif |
| ---: | --- | --- | --- |
| 1 | Sinov sahifalaridagi tuzatishlarni qolgan 50 mavzu va 106 qo‘shimcha sahifaga tatbiq etish | Topshiriq shartiga ko‘ra tasdiqsiz ommaviy o‘zgartirish kiritilmaydi | Bob-bob kiritish, har bobdan keyin shu sinovlarni takrorlash |
| 2 | 479 ilmiy tuzatishni kiritish | Matnlar uch tilda tayyor, har birining asosi yozilgan: [ilmiy-tuzatishlar.csv](ilmiy-tuzatishlar.csv) | Avval yuqori darajali 76 tasi, so‘ng qolganlari |
| 3 | 10 joyda muallif tanlovi | Ikki to‘g‘ri yechim bor yoki manbalar zid: F-035, F-090, F-098, F-107, F-213, F-243, F-258, F-347, F-461, F-479 | Har biri jadvalda variantlari bilan yozilgan |
| 4 | Nazariya ovozini yozish usuli | Avvalgi yozuvlar qaysi modellar bilan qilingani saytda ko‘rsatilgan. Ularni yuklab olish kerak: o‘zbekcha MMS-TTS ≈145 MB, ruscha Piper Dmitri ≈63 MB, inglizcha Piper LJSpeech ≈63–114 MB (HuggingFace). MMS-TTS litsenziyasi (CC BY-NC 4.0) faqat notijorat foydalanishga ruxsat beradi | Ruxsat berilsa, avval 1.1 uch tilda yoziladi va tinglash uchun taqdim etiladi |
| 5 | Nazariya ovozining hajmi | Hamma nazariya ≈45 soat, hozirgi sifatda (32 kbit/s) ≈643 MB. Hozirgi 378 MB bilan birga GitHub Pages ning 1 GB chegarasidan oshadi | 24 kbit/s (≈482 MB) yoki qisqaroq bayon matni |
| 6 | 84 ijodiy topshiriqning namunaviy yechimi (N-22) | Namuna topshiriqning o‘z shartini bajarmaydi | Qiymatlarni shartga mos qilib qayta tanlash, 1.1 W10 dagi kabi |
| 7 | `masala-6-8` M6 (N-21) | Qaysi kattalik o‘lchanishi kerakligi yozilmagan | Muallif shartni aniqlashtiradi |
| 8 | O‘chirilgan `README.md`, `LICENSE`, `LICENSE-CODE`, `.gitignore`, `.nojekyll` | Ular GitHub’dagi nusxada bor, yangi nashrda esa yo‘q; ataylab o‘chirilganmi, noma’lum | Litsenziya fayllarini qaytarish; `README` ni yangi tuzilishga moslab yozish |
| 9 | Laboratoriya kodining asl manbasi | `js/lab/bob*.js`, `js/namuna/lab12.js` va `js/masala.js` — yig‘ilgan fayllar, manbasi loyihada yo‘q. Tuzatish to‘g‘ridan-to‘g‘ri yig‘ilgan faylga kiritildi | O‘zgarishlarni asl manbaga ham ko‘chirish, aks holda keyingi yig‘ishda yo‘qoladi |
| 10 | Tugma rangi | Kontrast talabi uchun gradient oxiri `#0e7490` qilindi, 7-Fizikada eski rang | Shu rangni qoldirish |
| 11 | Alifbo | Yangi alifbo haqidagi qonun (O‘RQ-1184) 2027-yil 22-apreldan kuchga kiradi, darsliklar unda alohida aytilmagan | 8-Fizikada imlo o‘zgartirilmadi; 7-Fizikada yangi harflar bor, umumiy qaror kerak |

Alifbo haqidagi qonun: [lex.uz](https://lex.uz/uz/docs/8548754). Kichikroq savollar [nuqsonlar.md](nuqsonlar.md) oxiridagi «Muallif e’tiboriga» bo‘limida.

## 3. Versiya va muhit

| | |
| --- | --- |
| Loyiha | GitHub: `Dadaxon82/8-Fizika`, sayt manzili `https://dadaxon82.github.io/8-Fizika/` |
| Asos | `main`, commit `48b11c3` |
| Tekshirilgan dastlabki nusxa | Commit `dc4c609`: ishchi papkadagi yangi nashr hech narsa o‘zgartirilmasdan saqlangan |
| Tuzatilgan nusxa | Commit `f5ae8c4` (umumiy modullar), `d0b6750` (1.1-mavzu), `6b91ba4` (bosh sahifa, 1-bob, 3.2 laboratoriyasi) |
| Audit vaqtidagi boshqa ish | Ishchi papkada 1.2–1.5, 1.9 va 1.10-mavzularga fotosuratlar qo‘shilgan (`mavzu-1-*.html`, `js/til/mavzu-1-*.js`, `img/foto/`). Ular auditga tegishli emas, bu commitlarga kirmagan va sinalmagan. Shu mavzularga oid sinovlar o‘zgarishdan oldin yoki `6b91ba4` ning toza nusxasida o‘tgan, 262 sahifaning yakuniy ochilish sinovi ham toza nusxada |
| Brauzer | Chromium 149.0.7827.55 (Playwright 1.61.0), har sinov uchun alohida bo‘sh profil va sun’iy o‘quvchi ma’lumotlari |
| Ekranlar | 1366×768 va 390×844 (telefon emulyatsiyasi), yorug‘ va qorong‘i, 200 % kattalashtirish |
| Kompyuter | Windows 11 Pro 10.0.22621, Intel Core i7-11700K, 16 GB xotira, NVIDIA GeForce RTX 3050 |
| Qurilma ovozlari | Faqat inglizcha va turkcha. O‘zbekcha va ruscha ovoz o‘rnatilmagan |
| Server | Mahalliy statik server, `/8-Fizika/` yo‘li GitHub Pages dagidek |
| Hisob vositalari | Python 3.13.14 (NumPy 2.5.5, PyAV 19.0.2, scikit-learn 1.9.1), Node.js 24.17.0 |

## 4. Qamrov

| Ko‘rsatkich | Dastlab | Hozir |
| --- | ---: | ---: |
| Sayt fayllari (audit papkasisiz) | 882 | 885 |
| Hajmi, bayt | 377 845 596 | 377 946 689 |
| HTML / JS / MP3 | 262 / 278 / 156 | 262 / 281 / 156 |
| Brauzerda ochilgan sahifa holatlari | 786 | 786 |
| Shundan ochilish mezonlarining hammasidan o‘tgani | 358 | 368 |
| Bitta umumiy tanlagichli holatlar | 462 | 471 |
| RU va EN lug‘atida yetishmagan kalitlar | 7 | 7 (matni tayyor, N-14) |
| Mavzu sahifalarida RU va EN da o‘zbekcha qolgan doimiy yozuvlar | 1 612 | 1 582 (50 mavzu, N-17) |
| Inglizcha sahifalarda vergul bilan qolgan o‘nli sonlar | 104 | 104 (32 sahifa, N-19) |
| Uzilgan mahalliy havolalar | 0 / 12 511 | 0 / 12 511 |
| Hash manzillar: kerakli sahna ochilishi | 112 / 112 | 112 / 112 |
| Uch tilda tekshirgichdan o‘tkazilgan topshiriqlar | 3 366 | 3 366 |
| To‘g‘ri javob rad etilgan holatlar (asosiy savol) | 1 182 | 3 (yechib bo‘lmaydigan `masala-6-8` M6) |
| Noto‘g‘ri javob qabul qilingan holatlar | 1 128 | 0 |
| Yozib olingan nazariy bayon | 0 / 153 | 0 / 153 |
| Sinov qatorlari | 1 653 | 22 025 |

Har sahifaning vazifasi, bobi, mavzusi, ota sahifasi va majburiy tekshiruvlari: [royxat.csv](royxat.csv). Bitta tanlagichli holatlar: 153 asosiy sahifa va uch tuzatilgan sahifa uch tilda, yana `mavzu-1-2` ga yo‘naltiriladigan eski manzil (3 holat). Menyudan ochilmaydigan sahifalar uchta: `404.html` va eski manzildan yo‘naltiruvchi `namuna-1-2.html`, `namuna-1-2-oqituvchi.html`.

## 5. Natijalar

Holatlar: PASS — o‘tdi, FAIL — nuqson bor, BLOCKED — tashqi sabab bilan tekshirib bo‘lmadi, NOT_RUN — o‘tkazilmagan, N/A — sahifaga tegishli emas. «Bajarilgan» = (PASS + FAIL) / (jami − N/A), «Muvaffaqiyatli» = PASS / (jami − N/A).

### 5.1. Sinov sahifalari

| Sahifa | Til | Matn | Audio | Tinglash | 3D | Test | Ilmiy javob | Havola | Mobil ko‘rinish | Yakuniy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `index.html` | UZ | PASS | — | — | PASS | — | PASS | PASS | PASS | PASS |
| `index.html` | RU | PASS | — | — | PASS | — | PASS | PASS | PASS | PASS |
| `index.html` | EN | PASS | — | — | PASS | — | PASS | PASS | PASS | PASS |
| `bob-1.html` | UZ | PASS | FAIL | — | — | — | PASS | PASS | PASS | FAIL |
| `bob-1.html` | RU | PASS | FAIL | — | — | — | PASS | PASS | PASS | FAIL |
| `bob-1.html` | EN | PASS | FAIL | — | — | — | PASS | PASS | PASS | FAIL |
| `mavzu-1-1.html` | UZ | PASS | FAIL | NOT_RUN | PASS | PASS | PASS | PASS | PASS | FAIL |
| `mavzu-1-1.html` | RU | PASS | FAIL | NOT_RUN | PASS | PASS | PASS | PASS | PASS | FAIL |
| `mavzu-1-1.html` | EN | PASS | FAIL | NOT_RUN | PASS | PASS | PASS | PASS | PASS | FAIL |
| `mashq-1-1.html` | UZ | PASS | PASS | NOT_RUN | PASS | PASS | PASS | PASS | PASS | NOT_RUN |
| `mashq-1-1.html` | RU | PASS | PASS | NOT_RUN | PASS | PASS | PASS | PASS | PASS | NOT_RUN |
| `mashq-1-1.html` | EN | PASS | PASS | NOT_RUN | PASS | PASS | PASS | PASS | PASS | NOT_RUN |
| `masala-1-1.html` | UZ | PASS | PASS | NOT_RUN | PASS | PASS | PASS | PASS | PASS | NOT_RUN |
| `masala-1-1.html` | RU | PASS | PASS | NOT_RUN | PASS | PASS | PASS | PASS | PASS | NOT_RUN |
| `masala-1-1.html` | EN | PASS | PASS | NOT_RUN | PASS | PASS | PASS | PASS | PASS | NOT_RUN |
| `lab-3-2.html` | UZ | PASS | FAIL | — | PASS | — | PASS | PASS | PASS | FAIL |
| `lab-3-2.html` | RU | PASS | FAIL | — | PASS | — | PASS | PASS | PASS | FAIL |
| `lab-3-2.html` | EN | PASS | FAIL | — | PASS | — | PASS | PASS | PASS | FAIL |

Bu sahifalarda bitta ochiq FAIL turi qoldi: ovoz. `mavzu-1-1` da nazariya yozuvi yo‘q (N-01), `bob-1` va `lab-3-2` da yozib olingan bayon umuman yo‘q (N-03). Mashq va masalaning yozuvlari ishlaydi, lekin ularni inson tinglab tasdiqlashi kerak, shuning uchun yakuniy holati NOT_RUN.

Ko‘rinishi rasmlarda (telefon kengligidagi rasmlar 390 px da olingan):

| Rasm | Nuqson |
| --- | --- |
| [Bosh sahifa, ruscha: avval va keyin](dalil/bosh-sahifa-ru.webp) | [N-10](nuqsonlar.md#n-10) |
| [1-bob sahifasi, ruscha: avval va keyin](dalil/bob-1-ru.webp) | [N-10](nuqsonlar.md#n-10), [N-27](nuqsonlar.md#n-27) |
| [3.2 laboratoriyasi, inglizcha: avval va keyin](dalil/lab-3-2-en.webp) | [N-10](nuqsonlar.md#n-10) |
| [Test natijasi til almashgandan keyin: avval o‘zbekcha qolgan, endi ruscha](dalil/test-natijasi-ru.webp) | [N-13](nuqsonlar.md#n-13) |
| [1.1 laboratoriyasidagi maslahat: avval o‘zbekcha, endi ruscha](dalil/laboratoriya-xabari-ru.webp) | [N-16](nuqsonlar.md#n-16) |
| [`masala-1-1` M9: to‘g‘ri javob (9,26 soat) avval rad etilgan, endi qabul qilinadi](dalil/tekshirgich-masala-1-1-m9.webp) | [N-20](nuqsonlar.md#n-20) |
| [Bosh sahifa uch tilda](dalil/uch-til-bosh-sahifa.webp) | — |
| [1-bob uch tilda](dalil/uch-til-bob-1.webp) | — |
| [1.1-mavzu uch tilda](dalil/uch-til-mavzu-1-1.webp) | — |
| [1.1 mashq daftari uch tilda](dalil/uch-til-mashq-1-1.webp) | — |
| [1.1 masalalari uch tilda](dalil/uch-til-masala-1-1.webp) | — |
| [3.2 laboratoriyasi uch tilda](dalil/uch-til-lab-3-2.webp) | — |

### 5.2. Hamma sahifalar

Ustunlar bo‘yicha, har ustunda 786 holat ([sahifalar.csv](sahifalar.csv)):

| Tekshiruv | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Matn | 786 | 18 | 422 | 0 | 340 | 6 | 56,4 % | 2,3 % |
| Audio | 786 | 306 | 285 | 0 | 0 | 195 | 100,0 % | 51,8 % |
| Tinglash | 786 | 0 | 0 | 0 | 459 | 327 | 0,0 % | 0,0 % |
| 3D | 786 | 400 | 176 | 0 | 0 | 210 | 100,0 % | 69,4 % |
| Test | 786 | 446 | 109 | 0 | 0 | 231 | 100,0 % | 80,4 % |
| Ilmiy javob | 786 | 102 | 417 | 208 | 47 | 12 | 67,1 % | 13,2 % |
| Havola | 786 | 771 | 15 | 0 | 0 | 0 | 100,0 % | 98,1 % |
| Mobil ko‘rinish | 786 | 569 | 5 | 206 | 0 | 6 | 73,6 % | 72,9 % |
| **Yakuniy holat** | 786 | 3 | 755 | 0 | 28 | 0 | 96,4 % | 0,4 % |

Sahifa guruhlari bo‘yicha yakuniy holat:

| Guruh | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mavzu | 153 | 0 | 153 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Mashq | 153 | 0 | 138 | 0 | 15 | 0 | 90,2 % | 0,0 % |
| Masala | 153 | 0 | 140 | 0 | 13 | 0 | 91,5 % | 0,0 % |
| O‘qituvchi qo‘llanmasi | 153 | 0 | 153 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Qo‘shimcha mavzu | 81 | 0 | 81 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Umumiy sahifalar | 42 | 3 | 39 | 0 | 0 | 0 | 100,0 % | 7,1 % |
| Mustaqil laboratoriya | 27 | 0 | 27 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Bob | 18 | 0 | 18 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Eski manzil (yo‘naltiruvchi) | 6 | 0 | 6 | 0 | 0 | 0 | 100,0 % | 0,0 % |

Bitta ustunda FAIL bo‘lsa, sahifa holati ham FAIL. Asosiy sabablar to‘rtta: nazariya yozuvi yo‘qligi (153 holat), 106 sahifaning tarjima qilinmagani, 50 mavzu sahifasidagi tarjimasiz doimiy yozuvlar (100 holat) va tasdiqni kutayotgan ilmiy tuzatishlar (deyarli har mashq va masala sahifasida kamida bittadan). Sahifalarning o‘zi buzilmagan: 786 holatning hammasi ochiladi, sahifaga kerakli fayllarning hammasi yuklanadi. Konsol xatosi faqat ikki eski yo‘naltiruvchi manzilda chiqadi (ikonka so‘rovi, N-39).

### 5.3. Audio

[audio.csv](audio.csv): 4 806 qator, shundan 4 653 tasi yozilgan bo‘lak, 153 tasi yozilmagan nazariy bayon.

| Mezon | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ijro | 4806 | 4653 | 153 | 0 | 0 | 0 | 100,0 % | 96,8 % |
| Til mosligi | 4806 | 4653 | 0 | 153 | 0 | 0 | 96,8 % | 96,8 % |
| Tinglash | 4806 | 0 | 0 | 153 | 4653 | 0 | 0,0 % | 0,0 % |
| Sinxronlik | 4806 | 4653 | 0 | 153 | 0 | 0 | 96,8 % | 96,8 % |
| Oflayn natija | 4806 | 9 | 0 | 153 | 4644 | 0 | 0,2 % | 0,2 % |

Ijro bo‘yicha bo‘limlar:

| Bo‘lim | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mashq | 1530 | 1530 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Masala | 1836 | 1836 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya | 1233 | 1233 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Yordam izohi | 54 | 54 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Nazariya | 153 | 0 | 153 | 0 | 0 | 0 | 100,0 % | 0,0 % |

Har bo‘lak haqiqiy tugma bosilib ishga tushirildi: to‘g‘ri fayl va bayt oralig‘i so‘ralgani, signal chiqqani va vaqt o‘sgani o‘lchandi. Til mosligi ovoz tembri bo‘yicha avtomatik tekshirildi. Bu inson tinglashining o‘rnini bosmaydi. Oflayn ishlash 1.1 dagi uch bo‘lakda uch tilda sinaldi.

Uch tildagi yozuvni tinglab ko‘rish: `mashq-1-1.html#W2` va `masala-1-1.html#M1` da «Ovozli shartni tinglash», `mavzu-1-1.html#lab` da «Ovozli tushuntirish» tugmasi. Tinglab turib yuqoridagi UZ, RU, EN ni bossangiz, bayon yangi tilda davom etadi.

### 5.4. Fizika

[fizika.csv](fizika.csv): 3 436 qator.

| Turi | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sonli topshiriq | 606 | 459 | 147 | 0 | 0 | 0 | 100,0 % | 75,7 % |
| Yangi vaziyat | 922 | 838 | 84 | 0 | 0 | 0 | 100,0 % | 90,9 % |
| Sifat savoli | 110 | 106 | 4 | 0 | 0 | 0 | 100,0 % | 96,4 % |
| Grafik topshiriq | 101 | 75 | 26 | 0 | 0 | 0 | 100,0 % | 74,3 % |
| Tajriba topshirig‘i | 103 | 88 | 15 | 0 | 0 | 0 | 100,0 % | 85,4 % |
| Ijodiy topshiriq | 102 | 15 | 87 | 0 | 0 | 0 | 100,0 % | 14,7 % |
| Hayotiy topshiriq | 100 | 88 | 12 | 0 | 0 | 0 | 100,0 % | 88,0 % |
| Test | 780 | 772 | 8 | 0 | 0 | 0 | 100,0 % | 99,0 % |
| Formula yoki ta’rif | 524 | 485 | 39 | 0 | 0 | 0 | 100,0 % | 92,6 % |
| Laboratoriya modeli | 51 | 46 | 5 | 0 | 0 | 0 | 100,0 % | 90,2 % |
| Nazorat hisobi | 4 | 4 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Javob bloklari | 33 | 0 | 0 | 0 | 33 | 0 | 0,0 % | 0,0 % |

Bu jadvalda FAIL javob noto‘g‘ri degani emas: topshiriqning shartida, yordamida, belgisida yoki namunaviy yechimida tuzatiladigan xato bor. Asosiy javobi hisoblanmaydigan topshiriq bitta: `masala-6-8` M6.

Nazorat misoli laboratoriyada tekshirildi: 12 V va 6 Ω da 2 A va 24 W, 12 Ω da 1 A va 12 W. «Javob bloklari» qatori qo‘shimcha sahifalardagi 811 savolga tegishli: kalit yechim matni bilan solishtirildi va tekshirgichi sinaldi, lekin har savol mustaqil yechilmadi, shuning uchun NOT_RUN.

### 5.5. Sinovlar

[sinovlar.csv](sinovlar.csv): har qatorda qadamlar, kutilgan va olingan natija bor. Hozirgi nusxadagi 22 025 sinov:

| Sinov guruhi | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sahifaning ochilishi | 786 | 368 | 418 | 0 | 0 | 0 | 100,0 % | 46,8 % |
| Til almashtirish | 66 | 66 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Til: yangilash, o‘tish, ortga qaytish | 31 | 31 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Nazariya pleyeri | 58 | 58 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Bayon: pauza, tarmoq, til | 90 | 90 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ikki ovoz va til almashishi | 39 | 27 | 12 | 0 | 0 | 0 | 100,0 % | 69,2 % |
| 1.1 bayoni, to‘liq ijro | 198 | 198 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.1 laboratoriya bayoni, to‘liq ijro | 48 | 48 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Topshiriq bayonlari | 3366 | 3366 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya va nazariya bayonlari | 1386 | 1233 | 153 | 0 | 0 | 0 | 100,0 % | 89,0 % |
| Yordam izohlari ovozi | 54 | 54 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.1 va 3.2 laboratoriyalari | 227 | 227 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.2 laboratoriyasi hisobi | 12 | 12 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Qolgan 8 mustaqil laboratoriya | 136 | 136 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 51 ichki laboratoriya | 2907 | 2907 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya xabarlari tarjimasi | 102 | 2 | 100 | 0 | 0 | 0 | 100,0 % | 2,0 % |
| Nazorat misoli | 4 | 4 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Topshiriq sahnalari | 612 | 612 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Qo‘shimcha va umumiy sahnalar | 127 | 125 | 2 | 0 | 0 | 0 | 100,0 % | 98,4 % |
| O‘n savollik testlar | 846 | 846 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Topshiriq tekshirgichi | 3366 | 3222 | 144 | 0 | 0 | 0 | 100,0 % | 95,7 % |
| Javob bloklari tekshirgichi | 35 | 35 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Hash manzillar: ochilish | 112 | 112 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Hash manzillar: bosish, yangilash, ortga | 95 | 93 | 2 | 0 | 0 | 0 | 100,0 % | 97,9 % |
| Havola va takror nomlar | 262 | 261 | 1 | 0 | 0 | 0 | 100,0 % | 99,6 % |
| Inglizcha sahifalarda o‘nli belgi | 156 | 116 | 40 | 0 | 0 | 0 | 100,0 % | 74,4 % |
| Nashrdan keyingi kesh | 10 | 10 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: sinov sahifalari | 288 | 288 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: qolgan sahifalar | 6034 | 6028 | 6 | 0 | 0 | 0 | 100,0 % | 99,9 % |
| Ekran o‘quvchisi nomlari | 572 | 568 | 4 | 0 | 0 | 0 | 100,0 % | 99,3 % |

FAIL qatorlarning har biri ochiq nuqson bilan bog‘langan. Xotira yetishmay brauzer yopilib qolgan holatlar to‘liq takrorlandi; hisobga takroriy natija kirdi.

## 6. Ustuvor ochiq nuqsonlar

| ID | Nuqson | Holati |
| --- | --- | --- |
| [N-01](nuqsonlar.md#n-01) | Nazariya bayoni yozib olinmagan (153 tadan 0 tasi bor) | Ochiq: ovoz yaratish vositasiga ruxsat kerak |
| [N-04](nuqsonlar.md#n-04) | Ikki ovoz bir vaqtda yangrardi, laboratoriya yuklanganda esa bayon uzilib qolardi | Qisman: umumiy pleyerlar va 1.1, 1.3–1.10 laboratoriyalari tuzatildi |
| [N-05](nuqsonlar.md#n-05) | Til almashganda bayon yangi tilda davom etmasdi | Qisman: umumiy pleyerlar va 1.1, 1.3–1.10 laboratoriyalari tuzatildi |
| [N-10](nuqsonlar.md#n-10) | 109 qo‘shimcha sahifada til tanlagichi va tarjima yo‘q | Qisman: 3 sahifa tuzatildi, 106 tasi tasdiqni kutadi |
| [N-16](nuqsonlar.md#n-16) | Ichki laboratoriyaning shartli xabarlari RU va EN da o‘zbekcha chiqadi | Qisman: 1.1 tuzatildi |
| [N-17](nuqsonlar.md#n-17) | Mavzu sahifalaridagi doimiy yozuvlar RU va EN da o‘zbekcha qoladi | Qisman: 1.1 tuzatildi, 50 mavzu tasdiqni kutadi |
| [N-21](nuqsonlar.md#n-21) | `masala-6-8` M6 topshirig‘ini yechib bo‘lmaydi | Ochiq: muallif qarori kerak |
| [N-29](nuqsonlar.md#n-29) | 5-bobdagi 47 ta «Yangi vaziyat» savolining saqlangan javobi noto‘g‘ri | Ochiq: javoblar tayyor, tasdiq kutilmoqda |
| [N-30](nuqsonlar.md#n-30) | 16 ta topshiriqning birinchi yordamidagi formula buzilgan yoki boshqa topshiriqniki | Ochiq: tuzatish tayyor |
| [N-31](nuqsonlar.md#n-31) | 6.2 mavzusida burchak «°C» bilan yozilgan (7 yechim) | Ochiq: tuzatish tayyor |
| [N-34](nuqsonlar.md#n-34) | Nazariya, test va laboratoriya matnidagi ilmiy xatolar (64 ta ochiq) | Qisman: 1.1 dagi 4 tasi tuzatildi |
| [N-35](nuqsonlar.md#n-35) | Topshiriq matnidagi xatolar (169 ta ochiq, 9 tasi yuqori darajali) | Qisman: 1.1 dagi 4 tasi tuzatildi |

## 7. Kiritilgan tuzatishlar

| Fayl | Nima o‘zgardi | Nuqson |
| --- | --- | --- |
| `js/f8.js` | Til tanlash tartibi, «orqaga» qaytish va erta bosish; nazariya pleyeri avval yozuvni oladi; ovoz yo‘qligi haqidagi xabarlar; formulalarning o‘qilishi | N-02, N-04 – N-07, N-09, N-11 – N-13 |
| `js/masala.js` | Javob SI ga bir marta o‘tkaziladi; bayon yangi tilda davom etadi; ovoz yuklanmasa, xabar chiqadi | N-04 – N-06, N-13, N-20 |
| `js/lab/bob1.js` | 1.1 va 1.3–1.10 laboratoriyalarining bayoni, til almashganda izoh va jadval; 1.1 yakuniy hisobining chegarasi | N-04 – N-06, N-13, N-40 |
| `js/darslik8.js` | Test natijasi va qadam izohi yangi tilga o‘tadi; «±15,» yozuvidagi ortiqcha vergul olib tashlandi | N-13 |
| `js/uch/1-1.js` | 1.1 topshiriqlari: W2, W10, M4, M6 matni, W10 namunaviy yechimi, belgilar izohi, birlik ko‘paytuvchilari | N-18, N-22, N-23, N-35 |
| `js/ovoz/1-1.js` | W9, M2 va M3 inglizcha yozuvlarining bosqich vaqtlari | N-08 |
| `js/til/mavzu-1-1.js` | Tarjimadagi ma’no xatolari, uch ilmiy tuzatish, yorliqlar va laboratoriya xabarlari | N-16 – N-18, N-34 |
| `js/til/index.js`, `js/til/bob-1.js`, `js/til/lab-3-2.js` (yangi) | RU va EN lug‘atlari: 130, 71 va 100 matn | N-10 |
| `index.html`, `bob-1.html`, `lab-3-2.html` | Umumiy panelda bitta til tanlagichi, matnlarga kalit; topshiriqlar soni 816 emas, 1 122; `bob-1` xatboshilari o‘qiladigan qilindi | N-03, N-10, N-12, N-27 |
| `mavzu-1-1.html`, `mashq-1-1.html`, `masala-1-1.html` | Yorliqlarga kalit, uch ilmiy tuzatish, sahifa yuklanayotganda bosilgan til tugmasini eslab qoladigan skript | N-12, N-17, N-34 |
| `mavzu-1-1-oqituvchi.html` | Kalitda 35 °C uchun 24 mm o‘rniga hisobdagi 23 mm | N-34 |
| `css/v3.css`, `css/darslik.css`, `css/styles.css` | Oq yozuvli tugmalarning rangi; xabar oynasi pleyer ustini yopmaydi | N-09, N-25 |

Umumiy modul o‘zgargani uchun boshqa boblar ham qayta sinaldi: 786 holat, 1 122 topshiriq, 780 test savoli, 51 laboratoriya va hamma ovoz bo‘lagi. Ilgari ishlagan joyda yangi yiqilish topilmadi.

## 8. Avvalgi kuzatuvlar bilan solishtirish

| Avvalgi kuzatuv | Qayta tekshiruv | Farq sababi yoki keyingi holat |
| --- | --- | --- |
| 882 fayl, 377 845 596 bayt, 262 HTML, 278 JS, 156 MP3 | Bir xil. `.git` dan boshqa hamma papka, jumladan `vendor/` ham hisobga kirgan | Farq yo‘q (`dc4c609`). Hozir 885 fayl: uchta lug‘at qo‘shildi. `audit/` alohida sanaladi |
| 10 003 mahalliy havola mavjud | 12 511 havola, uzilgani 0 | 10 003 = 5 608 sahifa havolasi + 2 565 skript + 1 710 uslub va ikonka + 120 rasm. Avval 2 481 sahifa ichidagi `#` havola va 27 `iframe` sanalmagan |
| JS sintaksisi to‘g‘ri | 278 fayl va sahifalar ichidagi 287 skript to‘g‘ri; hozir 281 fayl va 287 skript | Farq yo‘q. Brauzerdagi haqiqiy xatolar alohida tekshirildi: darslik sahifalarida konsol xatosi yo‘q, faqat ikki eski yo‘naltiruvchi manzil ikonka so‘rab 404 oladi (N-39) |
| 153 asosiy sahifada `js/til/` va `js/ovoz/` ulangan | 459 holatda lug‘at yuklandi va qo‘llandi; ovoz bo‘laklari haqiqiy tugma bilan ijro etildi | Fayllar ulangan, lekin ovoz xaritalarida nazariya bo‘laklari yo‘q (N-01) |
| RU va EN ning har birida 20 178 kalitdan 7 tasi yetishmaydi | Tasdiqlandi: aynan o‘sha 7 kalit | 20 178 — har sahifadagi noyob kalitlar yig‘indisi; ishlatilishi 22 177 marta; loyiha bo‘yicha noyobi 9 002. Qo‘shimcha topildi: kalitsiz yorliqlar (N-17) va tarjimasiz laboratoriya xabarlari (N-16) |
| 109 qo‘shimcha sahifada til tanlagichi yo‘q | Tasdiqlandi. Hozir 106 | `index`, `bob-1`, `lab-3-2` tuzatildi (N-10) |
| 1.1, 4.4 va 6.9 laboratoriyalarida sahna va tarjima ishlagan, ichki tanlagich 0 | 51 ichki laboratoriya uch tilda: sahna chizildi, ichki tanlagich 0 | Holat saqlandi. Avval ko‘rinmagan nuqson: faqat ma’lum shartda chiqadigan xabarlar tarjimasiz (N-16) |
| `V.speak()` faqat `synthSay` ni chaqiradi; UZ va RU ishlamagan, EN ishlagan | Tasdiqlandi | Sinov kompyuterida o‘zbekcha va ruscha qurilma ovozi yo‘q. Endi pleyer avval yozuvni, so‘ng faqat shu tildagi qurilma ovozini oladi, ikkalasi ham bo‘lmasa sababini aytadi (N-02) |
| `mavzu-4-2.html` da `id="manba"` ikki marta | Tasdiqlandi | O‘zgartirilmadi: sinov sahifasi emas, tuzatish tayyor (N-24) |
| 109 dinamik hash manzili | 136 havola, 56 noyob manzil; hammasi kerakli sahna yoki filtrni ochdi | 109 = 54 ta `model.html` + 55 ta `model-zichlik.html` havolasi. Avval 27 ta `masalalar.html#mavzu=` havolasi sanalmagan |
| `.gitignore`, README va `.github/workflows` ko‘rinmaydi | `.gitignore`, `.nojekyll`, `README.md`, `LICENSE`, `LICENSE-CODE` GitHub’dagi `main` da bor, ishchi papkadan esa auditgacha o‘chirilgan. `.github/workflows` tarixda bo‘lmagan | Qaytarilmadi va yangisi yaratilmadi, muallif qarori kerak. `_` bilan boshlanadigan fayl yo‘qligi uchun `.nojekyll` siz ham sayt to‘liq nashr bo‘ladi |
| Tarjimasiz qatorlar: 4.2 (1), 4.4 (3), 4.5 (1), 4.11 (1), 6.5 (1) | Aynan shu yettita | RU va EN matni tayyor: [nuqsonlar.md](nuqsonlar.md#n-14) |

## 9. Tezlik

Ikkala nusxa bir xil sharoitda, navbatma-navbat, bo‘sh kesh bilan o‘lchandi (Chromium 149.0.7827.55, stolda 5 marta, telefon emulyatsiyasida 3 marta, mediana). Chapda tuzatishdan oldingi, o‘ngda hozirgi son.

| Sharoit | Sahifa | Tayyor bo‘lishi, ms | Birinchi ko‘rinish, ms | Eng katta blok (LCP), ms | Yuklangan hajm, KB | 3D kadr oralig‘i, ms (p95) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| stol | `index.html` | 529 → 575 | 448 → 380 | 468 → 624 | 1 310 → 1 387 | — |
| stol | `bob-1.html` | 515 → 571 | 424 → 388 | 540 → 604 | 560 → 620 | — |
| stol | `mavzu-1-1.html` | 1 139 → 1 161 | 304 → 460 | 1 040 → 1 044 | 5 121 → 5 140 | 17 → 17 |
| stol | `mashq-1-1.html` | 601 → 626 | 408 → 432 | 624 → 632 | 1 513 → 1 530 | — |
| stol | `masala-1-1.html` | 648 → 677 | 404 → 440 | 636 → 704 | 1 529 → 1 546 | — |
| stol | `lab-3-2.html` | 566 → 688 | 368 → 412 | 368 → 728 | 1 305 → 1 382 | 17 → 17 |
| telefon emulyatsiyasi | `index.html` | 7 356 → 7 719 | 1 472 → 1 584 | 1 472 → 1 584 | 1 310 → 1 387 | — |
| telefon emulyatsiyasi | `bob-1.html` | 3 508 → 4 345 | 1 376 → 1 532 | 1 376 → 1 532 | 560 → 620 | — |
| telefon emulyatsiyasi | `mavzu-1-1.html` | 31 101 → 31 811 | 3 136 → 4 280 | 6 920 → 8 584 | 5 090 → 5 110 | 20 → 22 |
| telefon emulyatsiyasi | `mashq-1-1.html` | 8 560 → 8 613 | 1 792 → 1 688 | 3 708 → 2 904 | 1 513 → 1 530 | — |
| telefon emulyatsiyasi | `masala-1-1.html` | 8 690 → 8 723 | 1 816 → 1 700 | 3 852 → 2 916 | 1 529 → 1 546 | — |
| telefon emulyatsiyasi | `lab-3-2.html` | 7 676 → 8 277 | 1 384 → 1 860 | 1 384 → 1 860 | 1 305 → 1 382 | 19 → 20 |

Asosiy oqim sahifani ochishga sarflagan protsessor vaqti, ms (stol, har til 4 marta, mediana):

| Sahifa | UZ | RU | EN |
| --- | ---: | ---: | ---: |
| `index.html` | 397 → 432 | 400 → 501 | 402 → 468 |
| `bob-1.html` | 298 → 334 | 299 → 394 | 312 → 349 |
| `mavzu-1-1.html` | 952 → 1 043 | 1 447 → 1 452 | 1 359 → 1 328 |
| `mashq-1-1.html` | 330 → 315 | 393 → 361 | 350 → 341 |
| `masala-1-1.html` | 304 → 314 | 485 → 488 | 413 → 426 |
| `lab-3-2.html` | 404 → 422 | 358 → 515 | 372 → 371 |

- Uch tilli lug‘at va til kodi hisobiga sahifalar 17–77 KB ko‘proq yuklanadi.
- Tayyor bo‘lish vaqtining farqi stolda 22 dan 122 ms gacha, telefon emulyatsiyasida 0,0 dan 0,8 s gacha (musbat son — sekinroq).
- Bosh sahifa, 1-bob va 3.2 da RU va EN uchun protsessor ishi ko‘pi bilan 157 ms ga oshdi: ilgari ularda tarjima yo‘q edi, endi matn almashgach brauzer sahifani qayta joylashtiradi. Avvaldan uch tilli bo‘lgan 1.1, mashq va masala sahifalarida RU va EN dagi farq −32 dan 13 ms gacha, o‘zbekchada hamma sahifada −15 dan 91 ms gacha.
- Mavzu sahifasi og‘ir: 1.1 da 5,0 MB yuklanadi, shundan 3,2 MB — 3D jihozlar fayli (`js/lab/jihoz.js`). Sekin tarmoqda matn 4,3 s da ko‘rinadi, laboratoriya esa 32 s da tayyor bo‘ladi. Oldingi nusxada ham shunday edi, tatbiq bosqichida faylni bo‘lib yuklashni ko‘rib chiqish mumkin.
- Telefon qatorlari emulyatsiya: 390×844, protsessor 4 marta sekinlashtirilgan, 1,6 Mbit/s, kechikish 150 ms. Haqiqiy telefonda o‘lchanmagan.
- O‘lchov paytida kompyuterda boshqa dasturlar ham ishlagan (umumiy yuklama 26–68 %), shuning uchun mutlaq vaqtlar taxminiy. Bloklangan vaqt (TBT) shu yuklamaga juda sezgir chiqdi (bir sahifada 3,6 dan 25,7 s gacha), shu sabab uning o‘rniga protsessor vaqti olindi.

## 10. Cheklovlar va bajarilmagan ishlar

- **Tinglash.** Yozuvlarni inson tinglamagan. Shuning uchun «Tinglash» ustuni hamma joyda NOT_RUN. Tashkiliy yo‘li: `audio.csv` dagi bo‘laklarni ona tilida gapiradigan odam eshitib, holatini yozadi.
- **Nazariya ovozi.** 153 bayondan 0 tasi yozilgan. O‘qish matnlaridan faqat 1.1 niki (3 ta) tahrirlangan, qolgan 150 tasi avtomatik loyiha.
- **Muharrir o‘qishi.** 1.1 dan boshqa 50 mavzuning o‘zbekcha, ruscha va inglizcha matni imlo va uslub bo‘yicha to‘liq o‘qilmagan. Fizik mazmuni, sonlari va kalitlari tekshirilgan.
- **Tarjima.** 106 qo‘shimcha sahifada 5 678 noyob matn (taxminan 242 ming belgi) tarjima qilinishi kerak.
- **Qo‘shimcha savollar.** 811 savol mustaqil yechilmagan: kaliti yechim matniga mosligi va tekshirgichi sinalgan.
- **Taqqoslash.** 7-Fizika namunasi bilan panel, til tanlagichi, uslub fayllari va sahifa tuzilishi solishtirildi: yuqori panel va uslub bir xil, bo‘lim sarlavhalari farq qiladi. Mazmun va ko‘rinish sahifama-sahifa solishtirilmadi. Asl bosma darslik berilmagan, u bilan taqqoslash bajarilmadi.
- **Rasm va grafiklar.** Chizmalardagi fizik mazmun hamma mavzuda ko‘z bilan tekshirilmagan. Yangilik matnlarining manbalari ham qayta tekshirilmagan (ikkitasidan tashqari).
- **Qurilmalar.** Haqiqiy telefon, Safari va Firefox da sinalmagan. Telefon natijalari emulyatsiyaga tegishli.
- **Ekran o‘quvchisi.** Nomlar, sarlavhalar tartibi va klaviatura bilan boshqarish avtomatik tekshirildi, haqiqiy ekran o‘quvchisi bilan ishlatib ko‘rilmadi.
- **Internetsiz ishlash.** Sahifa ochiq turganda avval yuklangan yozuvlar ishlaydi. Sahifani internetsiz yangidan ochib bo‘lmaydi: saytda oflayn kesh (service worker) yo‘q.
- **Xotira bloklangan brauzer.** Til bitta sahifada almashadi, lekin boshqa sahifaga faqat manzildagi `?lang=` orqali o‘tadi.
- **Kesh.** Yangi fayl versiyasi (`?v=5`) faqat sinov sahifalarida. GitHub Pages fayllarni 10 daqiqa saqlaydi. Sinovda eski nusxani ochgan brauzer yangilangan sinov sahifalarini darhol yangi modul bilan ochdi, qolgan sahifalar esa kesh muddati tugaguncha eski modul bilan, xatosiz ishladi (`KESH-*`).
- **`masalalar.html` kontrasti.** Sahifa juda uzun: dastlabki 80 000 piksel (9 039 matn bo‘lagidan 1 661 tasi) o‘lchandi.
- **Audit papkasi.** `audit/` `main` ga birlashtirilsa, GitHub Pages uni ham ochiq nashr qiladi. Kerak bo‘lmasa, birlashtirishdan oldin chiqarib tashlash lozim.

## 11. Tasdiq holati

| Bosqich | Holati |
| --- | --- |
| Kodga tegmasdan dastlabki audit | Tugadi |
| Sinov sahifalarini uch tilda tuzatish va sinash | Tugadi, ustoz tasdig‘ini kutmoqda |
| Qolgan mavzu va sahifalarga tatbiq etish | Boshlanmagan: tasdiq kerak |
| Nazariya ovozini yozish | Boshlanmagan: model yuklab olishga ruxsat kerak |
| Tarmoqni GitHub’ga yuborish | Faqat `8-fizika-yakuniy-audit` tarmog‘iga |
| `main` ga birlashtirish va nashr | Bajarilmagan: alohida rozilik kerak |

## 12. Qayta sinash

Avval sayt mahalliy serverda ochiladi:

```powershell
python "S:\Git-loixa\8-Fizika\audit\sinov\server.py" 8460
```

Sinov sahifalari:

- `http://127.0.0.1:8460/8-Fizika/index.html?lang=uz`
- `http://127.0.0.1:8460/8-Fizika/bob-1.html?lang=uz`
- `http://127.0.0.1:8460/8-Fizika/mavzu-1-1.html?lang=uz` (laboratoriya: `#lab`)
- `http://127.0.0.1:8460/8-Fizika/mashq-1-1.html?lang=uz`
- `http://127.0.0.1:8460/8-Fizika/masala-1-1.html?lang=uz`
- `http://127.0.0.1:8460/8-Fizika/lab-3-2.html?lang=uz`

`lang=ru` va `lang=en` bilan ham ochib ko‘ring.

Avtomatik sinovlar (o‘rnatish va har skriptning vazifasi: [sinov/README.md](sinov/README.md)):

```powershell
cd "S:\Git-loixa\8-Fizika\audit\sinov"
python til_holat.py
python nazariya.py
python ovoz_top.py 1-1
python korinish.py
```

## 13. Fayllar

| Fayl | Mazmuni |
| --- | --- |
| [hisobot.md](hisobot.md) | Shu hujjat |
| [nuqsonlar.md](nuqsonlar.md) | 40 nuqson: ta’siri, takrorlash yo‘li, sababi, joyi, tuzatishi, avvalgi va keyingi dalil, qayta sinov |
| [sahifalar.csv](sahifalar.csv) | 786 sahifa holati, 8 tekshiruv bo‘yicha |
| [audio.csv](audio.csv) | 4 806 qator: har ovoz bo‘lagi va yozilmagan nazariy bayon |
| [fizika.csv](fizika.csv) | 3 436 qator: mustaqil hisob, og‘ish, xulosa |
| [sinovlar.csv](sinovlar.csv) | 23 678 sinov: qadam, kutilgan va olingan natija |
| [royxat.csv](royxat.csv) | 262 sahifaning vazifasi, bobi, ota sahifasi, tillari, majburiy tekshiruvlari |
| [ilmiy-tuzatishlar.csv](ilmiy-tuzatishlar.csv) | 497 tasdiqlangan xato: hozirgi matn, uch tildagi taklif, asos |
| [bayon/](bayon/) | 51 fayl: nazariyaning uch tildagi o‘qish matni (UZ 18,6, RU 12,9, EN 13,2 soat) |
| [sinov/README.md](sinov/README.md) | Sinov skriptlari va ularni ishga tushirish |
| [dalil/](dalil/) | 12 rasm: sinov sahifalarining avvalgi va hozirgi ko‘rinishi |
