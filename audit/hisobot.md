# 8-Fizika: yakuniy audit hisoboti

Sana: 03.01.2027. Tarmoq: `8-fizika-yakuniy-audit`. Tasdiqlovchi: Dadaxon ustoz.

**Holati: tasdiqlangan hamma tuzatish kiritildi va qayta sinaldi, jumladan oxirgi 10 ilmiy qator, 84 namunaviy yechim va 100 ovoz bo‘lagi.** `main` o‘zgarmagan: birlashtirish va nashr uchun ustozning alohida roziligi kerak. Nazariya ovozi 51 mavzudan faqat bittasida (1.1) bor, yozuvlarni esa inson hali tinglamagan. Shuning uchun darslik hali «to‘liq tayyor» emas.

## 1. Qisqa xulosa

- **Qamrov.** 262 sahifa uch tilda, ya’ni 786 holatning hammasi brauzerda ochildi. 39 032 ta sinov natijasi yozildi, yana 4 363 tasi taqqoslash uchun o‘zgartirilmagan nusxada olingan.
- **Til tanlagichi.** Yuqori panelida bitta umumiy tanlagich bor sahifa holatlari: 462 → 786. 51 ichki va 9 mustaqil laboratoriyada, topshiriq, model va to‘liq ekran oynalarida ichki tanlagich 0 ta.
- **Tarjima.** Tarjimasiz 109 sahifadan 107 tasiga ruscha va inglizcha lug‘at qo‘shildi, ikki eski manzil tanlangan tilni yangi sahifaga uzatadi (N-10, N-39). Mavzulardagi doimiy yozuvlar (N-17), laboratoriya xabarlari (N-16), 3D sahna va interaktiv rasm yozuvlari (N-43), darslik rasmlari (N-46) tarjima qilindi. Yetishmagan kalit qolmadi. Bitta joy ataylab qoldirildi: 3D sahna yuklanguncha bir lahza ko‘rinadigan (WebGL siz qurilmada esa doimiy) 51 rasm to‘plamidagi birliklar o‘zbekcha (10-bo‘lim).
- **Nazariya ovozi.** 153 nazariy bayondan 3 tasining yozuvi bor: 1.1-mavzu uch tilda, 546 bo‘lak. O‘qish matni 153 tasi uchun tayyor. Qolgan 150 tasini yozishdan oldin 1.1 ni tinglab baholash kerak (N-01).
- **Mashq, masala, laboratoriya va yordam ovozi.** 4 653 bo‘lakdan 4 653 tasi haqiqiy tugma bilan ijro etildi va texnik sinovdan o‘tdi. Shundan 100 tasi yangidan yozildi: topshiriq matni tuzatilgani uchun eskisi unga mos emas edi (N-41). Yozuvlarni inson hali tinglamagan.
- **Fizika.** 922 sonli topshiriqning asosiy javobi mustaqil hisoblandi, 922 tasi mos. «Yangi vaziyat» savollarining 922 tasidan 922 tasi mos (47 kalit tuzatildi). Matn, formula, belgi va kalitlarda jami 497 xato tasdiqlangan edi, hammasi tuzatildi. Ulardan 10 tasida ikki to‘g‘ri yechim bor edi yoki manbalar zid: taklif qilingan varianti kiritildi, ustoz ko‘rib chiqadi (2-bo‘lim).
- **Nuqsonlar.** 53 nuqsondan 51 tasi tuzatildi, 2 tasi qisman tuzatildi, 0 tasi ochiq: [nuqsonlar.md](nuqsonlar.md).
- **Jadvaldan tashqari matn o‘zgarishlari.** Tarjima va sinov paytida o‘zbekcha matnda yana 157 ta kichik o‘zgarish qilindi (310 joy): imlo, birlik, eskirgan son, noaniq yozuv. Ular tasdiqlangan jadvalda yo‘q edi, shuning uchun avvalgi va hozirgi matni bilan alohida berildi: [qoshimcha-ozgarishlar.csv](qoshimcha-ozgarishlar.csv). Ma’qul kelmaganini qaytarish mumkin.

## 2. Ustozdan kutilayotgan qarorlar

| № | Qaror | Nega kerak | Taklif |
| ---: | --- | --- | --- |
| 1 | `main` ga birlashtirish va nashr qilish | Alohida roziliksiz bajarilmaydi | Avval tarmoqdagi nusxani ko‘rib chiqish (12-bo‘lim), so‘ng qaror |
| 2 | 10 ilmiy qatorni ko‘rib chiqish | Ikki to‘g‘ri yechim bor yoki manbalar zid edi (F-035, F-090, F-098, F-107, F-213, F-243, F-258, F-347, F-461, F-479). 02.01.2027 da olingan ruxsat bilan taklif qilingan varianti kiritildi | Avvalgi va hozirgi holati shu bo‘lim oxiridagi jadvalda, to‘liq asosi [ilmiy-tuzatishlar.csv](ilmiy-tuzatishlar.csv) da. Ma’qul kelmaganini qaytarish mumkin |
| 3 | 1.1 nazariyasi va 100 yangi bo‘lakni tinglab baholash | Ular avvalgi yozuvlardagi modellar bilan yozildi: o‘zbekcha MMS-TTS, ruscha Piper Dmitri, inglizcha Piper LJSpeech. Texnik sinovdan o‘tdi, lekin inson tinglamagan. MMS-TTS litsenziyasi (CC BY-NC 4.0) faqat notijorat foydalanishga ruxsat beradi | `mavzu-1-1.html` da «Tinglash», `mashq-1-3.html#W4` va `masala-2-1.html#M9` da «Ovozli shartni tinglash». Ma’qul bo‘lsa, qolgan 50 mavzu nazariyasi ham shu usulda yoziladi |
| 4 | Nazariya ovozining hajmi | 1.1 nazariyasi uch tilda 13,4 MB. Hamma nazariya ≈47 soat, hozirgi sifatda (32 kbit/s) ≈683 MB. Saytning hozirgi 428 MB hajmi bilan birga ≈1098 MB bo‘ladi, GitHub Pages chegarasi esa 1 GB | 24 kbit/s (≈512 MB) yoki qisqaroq bayon matni |
| 5 | 84 ijodiy topshiriqning yangi namunasi (N-22) | Namuna endi o‘z shartini bajaradi, lekin yangi qiymatlarni audit tanladi (1.1 W10 dagi usulda) | `W10` va `M12` larning «Yechim namunasi»ni ko‘rib chiqish; qiymatlar [fizika.csv](fizika.csv) izohida ham bor |
| 6 | `masala-6-8` M6 javobi (N-21) | Kod xatosi tuzatildi, endi javob 60 %. Son topshiriqning o‘z yechimidan olingan | Javobni tasdiqlash |
| 7 | 157 ta qo‘shimcha matn o‘zgarishi | Tasdiqlangan jadvalda yo‘q edi | [qoshimcha-ozgarishlar.csv](qoshimcha-ozgarishlar.csv) ni ko‘rib chiqish |
| 8 | 1–2-bobning kirish matni, xulosasi, nazorat savollari va 2-bob formulalari | Hali yozilmagan, sahifada «Tayyorlanmoqda» deb turibdi | Muallif matni kerak |
| 9 | `README.md` matni | Eski tuzilishni tasvirlaydi: 5 bob, 41 mavzu va hozir yo‘q papkalar | Yangi tuzilishga moslab yozish |
| 10 | Laboratoriya kodining asl manbasi | `js/lab/bob*.js`, `js/namuna/lab12.js` va `js/masala.js` — yig‘ilgan fayllar, manbasi loyihada yo‘q. Tuzatish to‘g‘ridan-to‘g‘ri yig‘ilgan faylga kiritildi | O‘zgarishlarni asl manbaga ham ko‘chirish, aks holda keyingi yig‘ishda yo‘qoladi |
| 11 | Telefondagi jadvallar (N-45) | 400 px gacha ekranda 7-Fizika namunasi jadval so‘zini istalgan harfdan bo‘ladi. 8-Fizikada so‘z butun qoladi, sig‘magan jadval o‘z ichida yon tomonga suriladi | Shu usulni qoldirish |
| 12 | Tugma rangi | Kontrast talabi uchun gradient oxiri `#0e7490` qilindi, 7-Fizikada eski rang | Shu rangni qoldirish |
| 13 | Alifbo | Yangi alifbo haqidagi qonun (O‘RQ-1184) 2027-yil 22-apreldan kuchga kiradi, darsliklar unda alohida aytilmagan | 8-Fizikada yalpi imlo almashtirilmadi; 7-Fizikada yangi harflar bor, umumiy qaror kerak |

Alifbo haqidagi qonun: [lex.uz](https://lex.uz/uz/docs/8548754). Kichikroq savollar [nuqsonlar.md](nuqsonlar.md) oxiridagi «Muallif e’tiboriga» bo‘limida.

O‘nta ilmiy qator (2-qator): nima uchun savol bo‘lgani va nima kiritilgani:

| ID | Joyi | Savol | Kiritilgani |
| --- | --- | --- | --- |
| F-035 | `mavzu-1-7`, nazariya | 1 100 000 m³ suv uchta g‘orda deyilgan edi, lekin 20 × 300 × 40 m li uchta g‘orga ko‘pi bilan 720 000 m³ sig‘adi | Suv 720 000 m³, texnik xonalar bilan umumiy hajm 1 100 000 m³. Namunada Δt ≈ 107,5 °C: suv 140 dan 32,5 °C gacha sovishi kerak |
| F-090, F-098 | `mavzu-2-1` jadvali, `masala-2-1` M9 | Misning solishtirma erish issiqligi: 134 kJ/kg (OpenStax, HyperPhysics) yoki 200–210 kJ/kg ([AZoM](https://www.azom.com/properties.aspx?ArticleID=597)), 206 kJ/kg (Engineering Toolbox) | 134 o‘rniga 205 kJ/kg; M9 javobi 2,889 kg o‘rniga 3,265 kg |
| F-107 | `mavzu-2-2`, nazariya | Bug‘lanish tezligi 38,14 kg/(m²·h) sharoitsiz berilgan. Quyosh nurining o‘zi (1 kW/m²) soatiga ko‘pi bilan 1,5 kg suv bug‘latadi | Shu taqqoslash va «suvga boshqa manbadan ham issiqlik berilgan» degan izoh qo‘shildi |
| F-213 | `mavzu-4-3-oqituvchi`, xatolar jadvali | «kW ni A ga bo‘lib, 1000 ni unutish»: quvvat amperga emas, voltga bo‘linadi | «W ni kW ga o‘tkazishda 1000 ga bo‘lishni unutish: 3,52 o‘rniga 3520» |
| F-243 | `mavzu-4-8`, nazariya | «Tejash kam, qizish ko‘p»: shu laboratoriyada esa manbadan olinadigan energiya 3 marta kamayadi | «Manbadan olinadigan energiya kamayadi, lekin uning katta qismi reostatda bekorga issiqlikka aylanadi» |
| F-258 | `mavzu-4-9`, nazariya | Kabel qarshiligi 0,1 mΩ: haqiqiydan taxminan 10 marta kichik | 1 mΩ; 1000 A da 1000 J, 2500 A da 6250 J. O‘qituvchi sahifasi ham moslandi |
| F-347 | `mavzu-5-6`, nazariya | «Ortiqcha yuk qancha katta bo‘lsa, shuncha uzoq kutdi: 1 dan 6 minutgacha»: nimani kutgani aytilmagan | «…asbobni qayta yoqishdan oldin shuncha uzoq kutdi». Manba sahifasida faqat 1–6 minutlik tiklash oralig‘i ortiqcha yukka bog‘liqligi aytilgan; «katta bo‘lsa, uzoqroq» degan yo‘nalish muallif matnidan qoldirildi, uni ustoz tasdiqlashi kerak |
| F-461 | 6.7 va 6.8 topshiriqlari | FIK «F» bilan belgilangan edi, boshqa boblarda η; F shu bobda kuch belgisi ham | η, 16 topshiriqda |
| F-479 | `mashq-6-9` W5, `masala-6-9` M3 | Amplituda «M» bilan belgilangan edi, nazariyada Uₘ | Uₘ |

## 3. Versiya va muhit

| | |
| --- | --- |
| Loyiha | GitHub: `Dadaxon82/8-Fizika`, sayt manzili `https://dadaxon82.github.io/8-Fizika/` |
| Asos | `main`, commit `48b11c3` (o‘zgartirilmagan) |
| Tekshirilgan dastlabki nusxa | Commit `dc4c609`: ishchi papkadagi yangi nashr hech narsa o‘zgartirilmasdan saqlangan |
| Sinalgan oxirgi kod | Commit `3e9e34e`, 1–4-bob suratlari (`1a34fde`, 01.01.2027) bilan birga. Undan keyin, 02.01.2027 da, saytda yana uch narsa o‘zgardi: bosh sahifa (`3e45d80`), tanlanayotgan test variantining foni (`d6228d6`) va oxirgi tuzatishlar (`940bea5`: 84 namunaviy yechim, `1ae57eb`: 10 ilmiy qator, `f2a1d65`: yangi ovoz). Oxirida boshqa ishda tayyorlangan o‘zgarishlar ham birlashtirildi (`4298af0`, birlashma `16fb9f7`; 7-bo‘lim), ularni ko‘rikdan o‘tkazishda topilgan nuqson esa `f59c621` da tuzatildi (N-53). Eng keyin 6-bob suratlari qo‘yildi (`4909c97`). Qolgan commitlar faqat `audit/` papkasiga tegadi |
| Oxirgi tuzatishlar sinovi | O‘zgargan sahifalar `f2a1d65` da uch tilda qayta sinaldi va eski natijalar o‘rnini oldi: 1 122 topshiriq uch tilda yechildi; matni o‘zgargan 15 sahifa va `mavzu-1-1` ning ko‘rinishi, tili, joylashuvi, belgilari va jadvallari tekshirildi; yozuvi o‘zgargan 28 mavzuning (35 sahifa) topshiriq bayonlari va 1.1 nazariyasi haqiqiy tugma bilan ijro etildi; «Tinglash», pauza, tarmoq uzilishi va til almashishi takrorlandi; havolalar va lug‘at kalitlari butun sayt bo‘yicha ko‘rildi |
| Birlashgan nusxa sinovi | `16fb9f7` va `f59c621` da, yangi natijalar eskisining o‘rnini oldi: hamma sahifa uch tilda xatosiz ochildi; 1 122 topshiriq uch tilda qayta yechildi; surati, matni yoki kodi o‘zgargan 33 sahifaning ko‘rinishi, joylashuvi, belgilari va jadvallari, shu sahifalar va lug‘ati o‘zgargan yana 14 mavzuning tili va testlari tekshirildi; javob bloklari, «Natijalarim», 56 hash manzil, laboratoriya xabarlari, nazariya pleyeri hamda 1.1, 5.1, 5.6 dagi hamma ovoz tugmasi takrorlandi; havolalar va lug‘at kalitlari butun sayt bo‘yicha ko‘rildi. Boshqa sinovlar takrorlanmadi |
| 6-bob suratlari sinovi | `4909c97` da faqat 6.1–6.10 mavzulari o‘zgargan: «Haqiqiy suratlarda» bo‘limi va uning tarjimasi. Shu 10 sahifa uch tilda qayta sinaldi, yangi natijalar eskisining o‘rnini oldi: ochilishi, til almashishi, ko‘rinishi, joylashuvi, jadvallari, belgilari, ekran o‘quvchisi uchun nomlari va testlari. Havolalar va lug‘at kalitlari butun sayt bo‘yicha ko‘rildi, 20 surat izohi bilan solishtirildi, izohlardagi hisoblar uch tilda o‘qib chiqildi. Topshiriq, laboratoriya va ovoz o‘zgarmagani uchun ular takrorlanmadi |
| Bosh sahifa sinovi | Yangi bosh sahifa qo‘shilgach, `index.html` ga tegishli hamma sinov `3e45d80` da qayta o‘tkazildi va eski natijalar o‘rnini oldi; 32 ta yangi sinov (`BOSH-*`) qo‘shildi. Havolalar, 56 hash manzil va nashrdan keyingi kesh butun sayt bo‘yicha takrorlandi |
| Sichqoncha ostidagi yozuvlar sinovi | `d6228d6` da o‘tkazildi (`USTI-*`): 78 testli sahifa, telefonda bosish va yetti xil sahifadagi boshqa tugma, havola va jadvallar. Qolgan sinovlar takrorlanmadi, chunki o‘zgarish bitta rang qoidasi |
| Yakuniy sinov tartibi | Hamma bob, umumiy sahifalar, og‘ir va ko‘rinish sinovlari 01–02.01.2027 da boshidan oxirigacha qayta o‘tkazildi. Sinov `2d18d8c` kodida boshlandi va ikki nuqson topdi. Birinchisi: `model-zichlik.html` da telefonda qo‘shni yozuvlar ustma-ust tushgan, `2f858cd` da tuzatildi (faqat `js/model-zichlik.js`). Ikkinchisi: `mavzu-4-13.html` ning ruscha nusxasi 401–416 px enda yon tomonga surilgan, `3e9e34e` da yetti mavzudagi jadval umumiy o‘ramga olindi (faqat shu yetti HTML). Har tuzatishdan keyin sinov yangi kodda davom etdi; o‘zgargan sahifalarning matn, ko‘rinish, test va panel sinovlari `3e9e34e` da qayta o‘tkazildi. Tezlik eng oxirida, boshqa sinovlar to‘xtagandan keyin o‘lchandi |
| Brauzer | Chromium 149.0.7827.55 (Playwright 1.61.0), har sinov uchun alohida bo‘sh profil va sun’iy o‘quvchi ma’lumotlari |
| Ekranlar | 1366×768 va 390×844 (telefon emulyatsiyasi), yorug‘ va qorong‘i, 200 % kattalashtirish; yozuv va qutilar joyi 683 px da ham, yuqori panel 320 dan 1366 px gacha o‘n xil enda; sahifa va jadval siljishi 320 dan 912 px gacha o‘n ikki xil enda |
| Kompyuter | Windows 11 Pro 10.0.22621, Intel Core i7-11700K, 16 GB xotira, NVIDIA GeForce RTX 3050 |
| Qurilma ovozlari | Faqat inglizcha va turkcha. O‘zbekcha va ruscha ovoz o‘rnatilmagan, ular sun’iy ovoz bilan sinaldi |
| Server | Mahalliy statik server, `/8-Fizika/` yo‘li GitHub Pages dagidek |
| Ovoz vositalari | Yangi yozuvlar: o‘zbekcha MMS-TTS (`facebook/mms-tts-uzb-script_cyrillic`), ruscha Piper `ru_RU-dmitri-medium`, inglizcha Piper `en_US-ljspeech-medium`; 24 kHz, mono, 32 kbit/s, avvalgi yozuvlar bilan bir xil. Modellar kompyuterda ishladi, matn hech qayerga yuborilmadi |
| Hisob vositalari | Python 3.13.14 (NumPy 2.5.5, PyAV 19.0.2, scikit-learn 1.9.1), Node.js 24.17.0 |

## 4. Qamrov

| Ko‘rsatkich | Dastlab | Hozir |
| --- | ---: | ---: |
| Sayt fayllari (audit papkasisiz) | 882 | 1 260 |
| Hajmi, bayt | 377 845 596 | 428 404 784 |
| HTML / JS / MP3 | 262 / 278 / 156 | 262 / 387 / 237 |
| Brauzerda ochilgan sahifa holatlari | 786 | 786 |
| Shundan ochilish va tarjima mezonlarining hammasidan o‘tgani | 358 | 786 |
| Bitta umumiy tanlagichli holatlar | 462 | 786 |
| RU va EN lug‘atida yetishmagan kalitlar | 7 | 0 |
| Mavzu sahifalarida RU va EN da o‘zbekcha qolgan doimiy yozuvlar | 1 612 | 0 |
| Tarjimasiz laboratoriya xabari qoliplari | 242 | 0 |
| Inglizcha sahifalarda vergul bilan qolgan o‘nli sonlar | 104 | 0 |
| Uzilgan mahalliy havolalar | 0 / 12 511 | 0 / 12 827 |
| Hash manzillar: kerakli sahna ochilishi | 112 / 112 | 112 / 112 |
| Uch tilda tekshirgichdan o‘tkazilgan topshiriqlar | 3 366 | 3 366 |
| To‘g‘ri javob rad etilgan holatlar (asosiy savol) | 1 182 | 0 |
| Noto‘g‘ri javob qabul qilingan holatlar | 1 128 | 0 |
| Yozib olingan nazariy bayon | 0 / 153 | 3 / 153 |
| Sinov qatorlari | 4 363 | 39 032 |

Har sahifaning vazifasi, bobi, mavzusi, ota sahifasi va majburiy tekshiruvlari: [royxat.csv](royxat.csv). Bitta tanlagichli holatlar: 260 sahifa uch tilda (780) va ikki eski manzildan yo‘naltirilgan 6 holat. Menyudan ochilmaydigan sahifalar uchta: `404.html` va yo‘naltiruvchi `namuna-1-2.html`, `namuna-1-2-oqituvchi.html`. Yangi sahifa yaratilmadi, sahifa o‘chirilmadi; dastlabki 156 MP3 faylning hammasi joyida, 81 ta yangisi qo‘shildi.

## 5. Natijalar

Holatlar: PASS — o‘tdi, FAIL — nuqson bor, BLOCKED — tashqi sabab bilan tekshirib bo‘lmadi, NOT_RUN — o‘tkazilmagan, N/A — sahifaga tegishli emas. «Bajarilgan» = (PASS + FAIL) / (jami − N/A), «Muvaffaqiyatli» = PASS / (jami − N/A).

### 5.1. Hamma sahifalar

Ustunlar bo‘yicha, har ustunda 786 holat ([sahifalar.csv](sahifalar.csv)):

| Tekshiruv | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Matn | 786 | 330 | 0 | 0 | 450 | 6 | 42,3 % | 42,3 % |
| Audio | 786 | 309 | 282 | 0 | 0 | 195 | 100,0 % | 52,3 % |
| Tinglash | 786 | 0 | 0 | 0 | 459 | 327 | 0,0 % | 0,0 % |
| 3D | 786 | 576 | 0 | 0 | 0 | 210 | 100,0 % | 100,0 % |
| Test | 786 | 555 | 0 | 0 | 0 | 231 | 100,0 % | 100,0 % |
| Ilmiy javob | 786 | 618 | 0 | 0 | 144 | 24 | 81,1 % | 81,1 % |
| Havola | 786 | 786 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Mobil ko‘rinish | 786 | 780 | 0 | 0 | 0 | 6 | 100,0 % | 100,0 % |
| **Yakuniy holat** | 786 | 180 | 282 | 0 | 324 | 0 | 58,8 % | 22,9 % |

Bitta ustunda FAIL bo‘lsa, sahifa holati ham FAIL. Qolgan FAIL holatlarning sabablari (bitta holatda bir nechta sabab bo‘lishi mumkin):

| Sabab | Sahifa holatlari |
| --- | ---: |
| [N-01](nuqsonlar.md#n-01). Nazariya bayoni yozib olinmagan edi (153 tadan 0 tasi bor) | 150 |
| [N-03](nuqsonlar.md#n-03). Qo‘shimcha sahifalardagi ovoz tugmasi jim edi, yozib olingan bayoni ham yo‘q | 132 |

FAIL qolmagan va to‘liq bajarilgan ustunlar: 3D, Test, Havola, Mobil ko‘rinish. «Matn» ustunida ham FAIL yo‘q, 450 holatdagi NOT_RUN sababi: til va lug‘at sinovlari o‘tgan, lekin matnni muharrir boshdan oxirigacha o‘qimagan. Qolgan FAIL larning sababi bitta: nazariya va qo‘shimcha sahifalar bayonining yozuvi yo‘q (N-01, N-03). «Tinglash» ustuni NOT_RUN: yozuvni inson eshitib tasdiqlashi kerak, shu sabab boshqa hamma tekshiruvdan o‘tgan, ovozi bor sahifaning yakuniy holati ham NOT_RUN. Sahifalarning o‘zi buzilmagan: 786 holatning hammasi ochiladi, kerakli fayllar yuklanadi, konsol toza.

### 5.2. Boblar va sahifa turlari

Boblar bo‘yicha yakuniy holat:

| Bob | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1-bob | 135 | 36 | 36 | 0 | 63 | 0 | 53,3 % | 26,7 % |
| 2-bob | 63 | 15 | 18 | 0 | 30 | 0 | 52,4 % | 23,8 % |
| 3-bob | 66 | 12 | 30 | 0 | 24 | 0 | 63,6 % | 18,2 % |
| 4-bob | 216 | 42 | 90 | 0 | 84 | 0 | 61,1 % | 19,4 % |
| 5-bob | 120 | 24 | 48 | 0 | 48 | 0 | 60,0 % | 20,0 % |
| 6-bob | 144 | 30 | 54 | 0 | 60 | 0 | 58,3 % | 20,8 % |
| Umumiy sahifalar | 42 | 21 | 6 | 0 | 15 | 0 | 64,3 % | 50,0 % |

Sahifa guruhlari bo‘yicha yakuniy holat:

| Guruh | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mavzu | 153 | 0 | 150 | 0 | 3 | 0 | 98,0 % | 0,0 % |
| Mashq | 153 | 0 | 0 | 0 | 153 | 0 | 0,0 % | 0,0 % |
| Masala | 153 | 0 | 0 | 0 | 153 | 0 | 0,0 % | 0,0 % |
| O‘qituvchi qo‘llanmasi | 153 | 153 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Qo‘shimcha mavzu | 81 | 0 | 81 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Umumiy sahifalar | 42 | 21 | 6 | 0 | 15 | 0 | 64,3 % | 50,0 % |
| Mustaqil laboratoriya | 27 | 0 | 27 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Bob | 18 | 0 | 18 | 0 | 0 | 0 | 100,0 % | 0,0 % |
| Eski manzil (yo‘naltiruvchi) | 6 | 6 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |

Birinchi olti sahifaning avvalgi va tuzatilgan ko‘rinishi (telefon kengligidagi rasmlar 390 px da olingan, 27.12.2026):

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

### 5.3. Audio

[audio.csv](audio.csv): 4 806 qator, shundan 4 653 tasi mashq, masala, laboratoriya va yordam bo‘lagi, 153 tasi nazariy bayon (3 tasi yozilgan, 150 tasi yozilmagan).

| Mezon | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ijro | 4806 | 4656 | 150 | 0 | 0 | 0 | 100,0 % | 96,9 % |
| Til mosligi | 4806 | 4656 | 0 | 150 | 0 | 0 | 96,9 % | 96,9 % |
| Tinglash | 4806 | 0 | 0 | 150 | 4656 | 0 | 0,0 % | 0,0 % |
| Sinxronlik | 4806 | 4656 | 0 | 150 | 0 | 0 | 96,9 % | 96,9 % |
| Oflayn natija | 4806 | 12 | 0 | 150 | 4644 | 0 | 0,2 % | 0,2 % |

Ijro bo‘yicha bo‘limlar:

| Bo‘lim | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mashq | 1530 | 1530 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Masala | 1836 | 1836 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya | 1233 | 1233 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Yordam izohi | 54 | 54 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Nazariya | 153 | 3 | 150 | 0 | 0 | 0 | 100,0 % | 2,0 % |

Har bo‘lak haqiqiy tugma bosilib ishga tushirildi: to‘g‘ri fayl va bayt oralig‘i so‘ralgani, signal chiqqani va vaqt o‘sgani o‘lchandi. Til mosligi ovoz tembri bo‘yicha avtomatik tekshirildi. Yangi ruscha va inglizcha yozuvlarning 422 bo‘lagi nutqni matnga aylantiradigan dasturga (faster-whisper, eng kichik model, kompyuterning o‘zida) tinglatilib, o‘qish matni bilan solishtirildi: o‘xshashlik medianasi ruschada 0,85, inglizchada 0,95. Past chiqqanlari qisqa va sonli bo‘laklar, chunki dastur sonni raqam bilan yozadi. O‘zbekcha yozuvlar bu usulda tekshirilmadi. Bu inson tinglashining o‘rnini bosmaydi. Yozuvi yo‘q joyda shu tildagi qurilma ovozi ishlatiladi, u ham bo‘lmasa, sababi tanlangan tilda aytiladi; bunday zaxira «Ijro» ustunida muvaffaqiyat deb sanalmadi.

Uch tildagi yozuvni tinglab ko‘rish: `mavzu-1-1.html` da «Tinglash» (nazariya), `mashq-1-1.html#W2` va `masala-1-1.html#M1` da «Ovozli shartni tinglash», `mavzu-1-1.html#lab` da «Ovozli tushuntirish» tugmasi. Tinglab turib yuqoridagi UZ, RU, EN ni bossangiz, bayon yangi tilda davom etadi.

### 5.4. Fizika

[fizika.csv](fizika.csv): 3 436 qator.

| Turi | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sonli topshiriq | 606 | 606 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Yangi vaziyat | 922 | 922 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Sifat savoli | 110 | 110 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Grafik topshiriq | 101 | 101 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Tajriba topshirig‘i | 103 | 103 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ijodiy topshiriq | 102 | 102 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Hayotiy topshiriq | 100 | 100 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Test | 780 | 780 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Formula yoki ta’rif | 524 | 524 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya modeli | 51 | 51 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Nazorat hisobi | 4 | 4 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Javob bloklari | 33 | 0 | 0 | 0 | 33 | 0 | 0,0 % | 0,0 % |

FAIL qator qolmadi. Tuzatilgan 497 xatoning avvalgi va hozirgi matni [ilmiy-tuzatishlar.csv](ilmiy-tuzatishlar.csv) da.

Nazorat misoli laboratoriyada tekshirildi: 12 V va 6 Ω da 2 A va 24 W, 12 Ω da 1 A va 12 W. «Javob bloklari» qatori masalalar banki, qo‘shimcha sahifalar, 3–6-bob sahifalari va 1.2-mavzudagi 811 savolga tegishli: kalit yechim matni bilan solishtirildi va tekshirgichi sinaldi, lekin har savol mustaqil yechilmadi, shuning uchun NOT_RUN.

### 5.5. Sinovlar

[sinovlar.csv](sinovlar.csv): har qatorda qadamlar, kutilgan va olingan natija bor. Hozirgi nusxadagi 39 032 sinov:

| Sinov guruhi | Jami | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Bajarilgan | Muvaffaqiyatli |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sahifaning ochilishi va tarjimasi | 786 | 786 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Til almashtirish | 2860 | 2860 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Til: yangilash, o‘tish, ortga qaytish | 31 | 31 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Interaktiv rasmlar tarjimasi | 102 | 102 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Mundarija va «o‘qilgan» belgisi | 2032 | 2032 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Natijalar sahifasi | 11 | 11 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Masalalar filtri: til va manzil | 30 | 30 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Masalalar qidiruvi | 19 | 19 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Glossariy tartibi | 3 | 3 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ichki oynalar: til yuqoridan | 162 | 162 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Eski manzildan yo‘naltirish | 7 | 7 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Inglizcha sahifalarda o‘nli belgi | 260 | 260 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Nazariya pleyeri | 58 | 58 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| «Tinglash»: bob va qo‘shimcha sahifalar | 198 | 198 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Yozuvi yo‘q topshiriqda ovoz tugmasi | 27 | 27 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Bayon: pauza, tarmoq, til | 90 | 90 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ikki ovoz va til almashishi | 39 | 39 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.1 bayoni, to‘liq ijro | 198 | 198 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.1 laboratoriya bayoni, to‘liq ijro | 48 | 48 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Topshiriq bayonlari | 3366 | 3366 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya va nazariya bayonlari | 1386 | 1236 | 150 | 0 | 0 | 0 | 100,0 % | 89,2 % |
| Yordam izohlari ovozi | 54 | 54 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.1 va 3.2 laboratoriyalari | 227 | 227 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.2 laboratoriyasi hisobi | 12 | 12 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Qolgan 8 mustaqil laboratoriya | 456 | 456 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 51 ichki laboratoriya | 2907 | 2907 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriya xabarlari tarjimasi | 102 | 102 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriyadagi ilmiy tuzatishlar | 18 | 18 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 1.9: to‘g‘ri va noto‘g‘ri usul | 12 | 12 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Yakuniy hisob: noto‘g‘ri usul rad etiladi | 5 | 5 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Laboratoriyadagi birliklar | 102 | 102 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 3D sahnadagi yozuv taxtachalari | 36 | 32 | 0 | 0 | 0 | 4 | 100,0 % | 100,0 % |
| Nazorat misoli | 4 | 4 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Topshiriq sahnalari | 612 | 612 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Qo‘shimcha va umumiy sahnalar | 369 | 369 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Model sahnalari: asbob ekranlari | 99 | 99 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Zichlik modeli | 33 | 33 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Chizilgan rasmlardagi yozuvlar | 520 | 168 | 0 | 0 | 0 | 352 | 100,0 % | 100,0 % |
| Topshiriq kartasidagi yozuvlar | 204 | 204 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Mavzu sahnalaridagi yozuvlar | 148 | 148 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| 3D ochilmaganda zaxira ko‘rinish | 74 | 74 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| O‘n savollik testlar | 1089 | 1089 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Topshiriq tekshirgichi | 3366 | 3366 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Javob bloklari tekshirgichi | 99 | 99 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Inglizcha «10,046» yozuvi: mashq va masalalar | 135 | 135 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Inglizcha «10,046» yozuvi: laboratoriyalar | 4 | 4 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Hash manzillar: ochilish | 112 | 112 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Hash manzillar: bosish, yangilash, ortga | 95 | 95 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Havola va takror nomlar | 262 | 262 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Nashrdan keyingi kesh | 18 | 18 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: dastlabki olti sahifa | 288 | 288 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: hamma sahifa | 8636 | 8636 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: umumiy panel o‘n xil ekran enida | 780 | 780 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: sahifa va jadval siljishi, 320–912 px | 780 | 780 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| SI belgilarining registri | 780 | 780 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: sochilgan quti, ustma-ust, kesilgan va bo‘lingan yozuv | 2340 | 2340 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ko‘rinish: 3D model yorliqlarining joyi | 390 | 384 | 0 | 0 | 0 | 6 | 100,0 % | 100,0 % |
| Ko‘rinish: chizma va grafikdagi yozuvlarning joyi | 528 | 516 | 0 | 0 | 0 | 12 | 100,0 % | 100,0 % |
| Ko‘rinish: topshiriq sahnasidagi yozuvlarning joyi | 612 | 612 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Kitob rasmlarining til nusxalari | 104 | 104 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Ekran o‘quvchisi nomlari | 780 | 780 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Bosh sahifa: nomlar, sonlar, qidiruv, suratlar | 32 | 32 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |
| Sichqoncha ostidagi yozuvlar: test varianti, tugma, havola | 95 | 95 | 0 | 0 | 0 | 0 | 100,0 % | 100,0 % |

Yiqilgan qatorlar: 150 tasi yozilmagan nazariya (N-01). Birinchi o‘tishda yiqilib, takrorda o‘tgan qatorlar 30 ta, ularning birinchi natijasi `sinovlar.csv` izohida saqlangan. 12 tasi `mavzu-1-2` va `mavzu-1-6` joylashuvida: bu tajribalar 10 va 9 qadamli, sinov esa «Keyingi»ni 7 marta bosib, mustaqil rejimga yetmagan edi, sinov tuzatildi; 1 tasi `model-zichlik.html` da haqiqiy nuqson edi: telefonda qo‘shni yozuvlar ustma-ust tushgan, kod tuzatilib qayta sinaldi; 1 tasi `mavzu-4-13` ning ruscha sahifasida haqiqiy nuqson edi: 412 px enda jadval sahifani yon tomonga surgan, kod tuzatilib qayta sinaldi; 1 tasi `qoshimcha-4-7` ning ruscha 3D sahnasida: mezon doira ichidagi ommetr belgisini (Ω, GOST 2.729-68) tarjima qilinmagan birlik deb olgan, ko‘rsatkich esa «Ом» bilan yozilgan, mezon aniqlashtirildi; 11 tasi laboratoriya ovozida: yuklangan kompyuterda ovoz 9 s ichida boshlanmagan yoki sinov «to‘xtatish»ni kech bosib, bayon tugab ketgan; 4 tasi kompyuter yuklamasi sabab bir marta yiqilgan: `TEST-mavzu-4-3-n4.3-en-xato`, `TEST-mavzu-4-3-n4.3-en-togri`, `CHJ-qoshimcha-6-1-en-390-2d`, `YOR-qoshimcha-5-6-en-390`. Bundan tashqari, 27 sahifaning sinovi kompyuter yuklamasi ostida ikki urinishda ham oxiriga yetmagan (asosan laboratoriya ovozi), keyin har biri yolg‘iz, boshidan takrorlandi: `AUDM: 1-2 ru`, `AUDM: 1-6 ru`, `AUDM: 1-7 en`, `AUDM: 1-7 uz`, `AUDM: 1-8 ru`, `AUDM: 3-2 en`, `AUDM: 3-3 uz`, `AUDM: 3-4 en`, `TEST: mavzu-4-1.html ru`, `TEST: qoshimcha-4-14.html en`, `TEST: qoshimcha-4-14.html ru`, `LABB: 5-4 oddiy ru`, `AUDM: 5-2 uz`, `AUDM: 5-4 ru`, `AUDM: 5-3 ru`, `AUDM: 5-4 en`, `AUDM: 5-5 en`, `AUDM: 5-5 uz`, `AUDM: 5-6 uz`, `AUDM: 5-6 en`, `AUDM: 5-7 en`, `AUDM: 5-7 uz`, `AUDM: 5-8 en`, `AUDM: 5-8 ru`, `AUDM: 6-1 ru`, `AUDM: 6-1 en`, `LAB: ru telefon 390`. 16 hash manzil va `mashq-4-10` ning inglizcha topshiriqlari (10 holat) ham birinchi safar 15–20 s ichida ochilmagan: o‘sha paytda ikki og‘ir sinov birga yurib, xotira to‘lgan edi. Bittadan yurgizilgan qayta sinovda hammasi o‘tgan.

## 6. Ustuvor ochiq nuqsonlar

| ID | Nuqson | Holati |
| --- | --- | --- |
| [N-01](nuqsonlar.md#n-01) | Nazariya bayoni yozib olinmagan edi (153 tadan 0 tasi bor) | Qisman: 1.1-mavzu uch tilda yozildi, qolgan 150 bayon qaror kutadi |

## 7. Kiritilgan tuzatishlar

| Fayl | Nima o‘zgardi | Nuqson |
| --- | --- | --- |
| `index.html`, `css/bosh.css`, `js/bosh.js`, `js/bosh-malumot.js`, `js/til/index.js` | Yangi bosh sahifa: boblar surat bilan, har mavzuda uch tugma, qidiruv. Qo‘shishda topilgan nuqsonlari tuzatildi | N-27, N-51 |
| `js/f8.js` | Til tanlash tartibi, «orqaga» qaytish va erta bosish; nazariya pleyeri avval yozuvni oladi; ovoz yo‘qligi haqidagi xabarlar; formulalarning o‘qilishi; inglizcha rejimda sof sonlarda o‘nli nuqta | N-02, N-04 – N-07, N-09, N-11 – N-13, N-19 |
| `js/masala.js` | Javob SI ga bir marta o‘tkaziladi; bayon yangi tilda davom etadi; yozuv bo‘lmasa yoki yuklanmasa, sababi aytiladi; sahnadagi murakkab birliklar tarjimasi; sahna yozuvlari kadrda to‘liq qoladi; inglizcha sahifada «10,046» ham o‘qiladi | N-04 – N-06, N-13, N-20, N-41, N-43, N-48, N-53 |
| `js/lab/bob1.js` – `bob6.js`, `js/namuna/lab12.js` | Bayon, xabar, izoh va jadval til bilan birga yangilanadi; laboratoriyadagi ilmiy tuzatishlar; 1.1 va 1.9 yakuniy hisobining chegarasi; 3D taxtachalar tarjimasi; chizma va 2D ko‘rinish yozuvlari sig‘adi; inglizcha «4,186» yozuvi o‘qiladi | N-04 – N-06, N-13, N-16, N-34, N-40, N-43, N-48, N-53 |
| `js/lab3d.js`, `js/sahna8.js`, `js/sahna8b.js`, `js/sahna8c.js`, `js/model-zichlik.js` | 3D ochilmagandagi zaxira matni, asbob ekranlaridagi son va birlik, «Diffuziya» sahnasi, zichlik modeli tarjimasi; yorliqlar joyi va telefondagi ko‘rish burchagi | N-38, N-39, N-42, N-43, N-47, N-48, N-50 |
| `js/darslik8.js`, `js/app.js` | Test natijasi va qadam izohi yangi tilga o‘tadi; manzil hashi o‘zgarsa, sahna va filtr yangilanadi; mundarijadagi «o‘qilgan» belgisi saqlanadi | N-13, N-28, N-43 |
| `js/uch/` (51 fayl) | Topshiriq matni, 47 javob kaliti, yordam formulalari, belgilar izohi, birliklar, 85 ta namunaviy yechim, 6.8 M6 hisob kodi, misning erish issiqligi | N-18, N-21 – N-23, N-29 – N-31, N-33, N-35 – N-37 |
| `js/ovoz/` (29 fayl) | 1.1 dagi uch inglizcha yozuvning bosqich vaqtlari; matni o‘zgargan 100 bo‘lak yangi yozuvga ulandi; 1.1 nazariyasining 546 bo‘lagi qo‘shildi | N-01, N-08, N-41 |
| `ovoz/` (81 yangi fayl) | Matni tuzatilgan 100 topshiriq bo‘lagi (`*-2.mp3`) va 1.1 nazariyasi (`1-1-*-nazariya.mp3`). Avvalgi 156 fayl o‘zgarmadi | N-01, N-41 |
| `js/til/` (153 mavjud lug‘at) | Kalitsiz yorliqlar, laboratoriya xabarlari, 7 yetishmagan kalit, «Сила тока», o‘nli belgi, tarjima tahriri | N-14 – N-19, N-32 – N-36 |
| `js/til/` (107 yangi lug‘at) | Qo‘shimcha sahifalarning ruscha va inglizcha matni: 13 859 noyob matn | N-10 |
| `mavzu-*.html` (51 sahifa) | Yorliqlarga kalit, tasdiqlangan ilmiy tuzatishlar, `mavzu-1-1` da ovoz xaritasining joyi, erta bosilgan til tugmasini eslab qoladigan skript; `mavzu-4-2` da takror nom; yetti sahifadagi jadval umumiy uslubga olindi | N-01, N-12, N-17, N-24, N-26, N-34 |
| `mashq-*.html`, `masala-*.html` (102 sahifa) | Erta bosilgan til tugmasini eslab qoladigan skript, fayl versiyasi | N-12 |
| `mavzu-*-oqituvchi.html` (51 sahifa) | Til tanlagichi va tarjima; javob kaliti hozirgi mashqlarga moslandi | N-10, N-32 |
| `bob-*.html` (6), `qoshimcha-*.html` (27), `lab-*.html` (9), 14 umumiy sahifa | Til tanlagichi va tarjima; 33 sahifada ishlaydigan ovoz tugmasi; amaldagi sonlar; `model-zichlik.html` da umumiy panel | N-03, N-10, N-12, N-27, N-39, N-50 |
| `namuna-1-2.html`, `namuna-1-2-oqituvchi.html` | Eski manzil til va hashni yangi sahifaga uzatadi | N-39 |
| `css/v3.css`, `css/darslik.css`, `css/styles.css`, `css/namuna.css`, `css/model3d.css` | Oq yozuvli tugmalarning rangi; tanlanayotgan test variantining foni; xabar oynasi pleyer ustini yopmaydi; tor ekranda yozuv o‘raladi; 3D zaxira ko‘rinishi; havola-kartochkalar; telefondagi jadval, tanlov va maydon namunasi; kamera tugmalari va sekundomer joyi; yuqori paneldagi uzun nom | N-09, N-25, N-26, N-42, N-44, N-45, N-47, N-48, N-49, N-50, N-52 |
| `img/kitob/` (88 yangi fayl), 26 sahifa | Darslik rasmlarining ruscha va inglizcha nusxasi; rasm manzili lug‘atga ulandi | N-46 |

O‘zgargan har skript va uslub `?v=6` bilan chaqiriladi, qolganlari `?v=4` da qoldi. Audit sayt tuzilishi va dizaynini o‘zgartirmadi, yangi sahifa va ikkinchi tarjima tizimi qo‘shmadi. Bosh sahifaning yangi ko‘rinishi alohida ishda tayyorlangan, 02.01.2027 da ustoz topshirig‘i bilan shu tarmoqqa olindi.

**Ochiq aytiladigan xato.** Muallif qarorini kutayotgan ikki qator (F-461, 6.7–6.8 da FIK belgisi; F-213, `mavzu-4-3-oqituvchi`) tatbiq paytida ruxsatsiz kiritib yuborilgan edi. Yakuniy tekshiruvda aniqlandi va muallif matniga qaytarildi (`abff29f`, `7d2f9be`). Shundan so‘ng o‘nta muallif qatorining hammasi dastlabki nusxa bilan solishtirildi: farq yo‘q edi. 02.01.2027 da o‘ntasini ham kiritishga alohida ruxsat olindi (2-bo‘lim).

**Birlashtirilgan boshqa ish.** 02.01.2027 da papkada boshqa ishda tayyorlangan o‘zgarishlar ham bor edi (`4298af0`), ular `16fb9f7` da shu tarmoqqa qo‘shildi: 5-bobning sakkiz mavzusiga 16 ta hayotiy surat (uch tilda izoh, muallif va litsenziya havolasi bilan), 4.6, 4.10 va 4.12 suratlariga litsenziya havolasi; 18 ta savolda «Yordam» formulasi savolning o‘ziga moslashtirildi; 3D namoyish izohlaridagi formulalar formula ko‘rinishida chiqadi; javob birligi ruscha yoki inglizcha yozilsa ham, inglizcha sahifada son minglik vergul bilan yozilsa ham qabul qilinadi; «Natijalarim» da 51 mavzuning testi, mashq daftari va masalalari ham ko‘rinadi; laboratoriya xabarlari, birlik va belgi nomlarining tarjimasi to‘ldirildi; bo‘lim havolasi o‘z joyida ochiladi, keng jadval klaviatura bilan suriladi, menyu Esc bilan yopiladi. Ikkala ishda ham o‘zgargan to‘rt fayl (`js/til/mavzu-2-2.js`, `js/til/mavzu-4-8.js`, `js/til/mavzu-5-6.js`, `mavzu-5-6.html`) kalitma-kalit birlashtirildi, hech bir o‘zgarish tushib qolmadi. Shu kuni kechqurun 6-bobning o‘n mavzusiga ham 20 ta hayotiy surat xuddi shunday izoh va havolalar bilan qo‘yildi (`4909c97`), boshqa sahifalarga tegilmadi.

Umumiy modullar o‘zgargani uchun hamma bob oxirgi kodda qayta sinaldi: 786 sahifa holati, 1 122 topshiriq, 780 test savoli, 51 ichki va 9 mustaqil laboratoriya, ulangan hamma ovoz bo‘lagi. Ilgari ishlagan joyda yangi yiqilish qolmadi.

## 8. Avvalgi kuzatuvlar bilan solishtirish

| Avvalgi kuzatuv | Qayta tekshiruv | Hozirgi holati |
| --- | --- | --- |
| 882 fayl, 377 845 596 bayt, 262 HTML, 278 JS, 156 MP3 | Bir xil. `.git` dan boshqa hamma papka, jumladan `vendor/` ham hisobga kirgan | 1 260 fayl: 107 lug‘at, 94 surat fayli va darslik rasmlarining 88 ta ruscha, inglizcha nusxasi, bosh sahifaning uch fayli va 81 ta ovoz fayli qo‘shildi, ishchi papkada o‘chirilgan besh fayl (README, LICENSE va boshqalar) 02.01.2027 da qaytarildi. `audit/` alohida sanaladi |
| 10 003 mahalliy havola mavjud | 12 511 havola, uzilgani 0 | 12 827 havola, uzilgani 0. Farq sababi: 10 003 = 5 608 sahifa havolasi + 2 565 skript + 1 710 uslub va ikonka + 120 rasm; 2 481 sahifa ichidagi `#` havola va 27 `iframe` sanalmagan edi |
| JS sintaksisi to‘g‘ri | 278 fayl va sahifalar ichidagi 287 skript to‘g‘ri | 387 fayl va 291 skript to‘g‘ri. Brauzerda konsol xatosi 0 |
| 153 asosiy sahifada `js/til/` va `js/ovoz/` ulangan | 459 holatda lug‘at yuklandi va qo‘llandi; ovoz bo‘laklari haqiqiy tugma bilan ijro etildi | Saqlandi. Nazariya bo‘laklari hozircha faqat 1.1 xaritasida bor (N-01) |
| RU va EN ning har birida 20 178 kalitdan 7 tasi yetishmaydi | Tasdiqlandi: aynan o‘sha 7 kalit | Tuzatildi: 260 lug‘atda yetishmagan kalit 0 (N-14). Qo‘shimcha topilgan kalitsiz yorliqlar (N-17) va laboratoriya xabarlari (N-16) ham tarjima qilindi |
| 109 qo‘shimcha sahifada til tanlagichi yo‘q | Tasdiqlandi | Tuzatildi: 107 sahifaga tanlagich va lug‘at qo‘shildi, ikki eski manzil tilni yangi sahifaga uzatadi (N-10, N-39) |
| 1.1, 4.4 va 6.9 laboratoriyalarida sahna va tarjima ishlagan, ichki tanlagich 0 | 51 ichki laboratoriya uch tilda: sahna chizildi, ichki tanlagich 0 | Saqlandi. Faqat ma’lum shartda chiqadigan xabarlar va 3D taxtachalar tarjimasiz edi, tuzatildi (N-16, N-43) |
| `V.speak()` faqat `synthSay` ni chaqiradi; UZ va RU ishlamagan, EN ishlagan | Tasdiqlandi. Sinov kompyuterida o‘zbekcha va ruscha qurilma ovozi yo‘q | Tuzatildi: pleyer avval yozuvni, so‘ng faqat shu tildagi qurilma ovozini oladi, ikkalasi ham bo‘lmasa sababini aytadi (N-02) |
| `mavzu-4-2.html` da `id="manba"` ikki marta | Tasdiqlandi | Tuzatildi (N-24) |
| 109 dinamik hash manzili | 136 havola, 56 noyob manzil; hammasi kerakli sahna yoki filtrni ochdi | Saqlandi. 109 = 54 ta `model.html` + 55 ta `model-zichlik.html` havolasi; 27 ta `masalalar.html#mavzu=` havolasi sanalmagan edi |
| `.gitignore`, README va `.github/workflows` ko‘rinmaydi | `.gitignore`, `.nojekyll`, `README.md`, `LICENSE`, `LICENSE-CODE` tarmoqda bor, ishchi papkadan esa auditgacha o‘chirilgan. `.github/workflows` tarixda bo‘lmagan | Besh fayl ham 02.01.2027 da ruxsat bilan tarmoqdagi nusxasidan qaytarildi, matni o‘zgarmadi. `.github/workflows` yaratilmadi |
| Tarjimasiz qatorlar: 4.2 (1), 4.4 (3), 4.5 (1), 4.11 (1), 6.5 (1) | Aynan shu yettita | Tuzatildi: [nuqsonlar.md](nuqsonlar.md#n-14) |

## 9. Tezlik

Ikkala nusxa bir xil sharoitda, navbatma-navbat, bo‘sh kesh bilan o‘lchandi (Chromium 149.0.7827.55, stolda 5 marta, telefon emulyatsiyasida 3 marta, mediana). Chapda dastlabki, o‘ngda hozirgi son.

| Sharoit | Sahifa | Tayyor bo‘lishi, ms | Birinchi ko‘rinish, ms | Eng katta blok (LCP), ms | Yuklangan hajm, KB | 3D kadr oralig‘i, ms (p95) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| stol | `index.html` | 524 → 1 113 | 352 → 568 | 460 → 568 | 1 310 → 2 317 | — |
| stol | `bob-1.html` | 278 → 427 | 196 → 184 | 288 → 408 | 560 → 625 | — |
| stol | `mavzu-1-1.html` | 1 056 → 1 148 | 276 → 272 | 836 → 948 | 5 090 → 5 120 | 17 → 17 |
| stol | `mashq-1-1.html` | 619 → 537 | 256 → 252 | 472 → 476 | 1 513 → 1 537 | — |
| stol | `masala-1-1.html` | 606 → 564 | 252 → 236 | 516 → 528 | 1 529 → 1 553 | — |
| stol | `lab-3-2.html` | 611 → 847 | 220 → 256 | 220 → 812 | 1 305 → 1 389 | 18 → 18 |
| stol | `mavzu-4-1.html` | 1 399 → 1 572 | 304 → 340 | 1 136 → 1 372 | 5 210 → 5 246 | 18 → 18 |
| stol | `mavzu-6-5.html` | 1 470 → 1 566 | 368 → 372 | 1 440 → 1 436 | 5 133 → 5 164 | 18 → 18 |
| telefon emulyatsiyasi | `index.html` | 8 050 → 11 911 | 2 668 → 3 096 | 2 668 → 3 096 | 1 310 → 2 117 | — |
| telefon emulyatsiyasi | `bob-1.html` | 4 093 → 4 947 | 2 124 → 1 936 | 2 124 → 1 936 | 560 → 625 | — |
| telefon emulyatsiyasi | `mavzu-1-1.html` | 29 176 → 29 420 | 2 512 → 2 352 | 5 068 → 5 020 | 5 090 → 5 120 | 20 → 20 |
| telefon emulyatsiyasi | `mashq-1-1.html` | 8 706 → 8 646 | 2 028 → 2 084 | 3 760 → 3 800 | 1 513 → 1 537 | — |
| telefon emulyatsiyasi | `masala-1-1.html` | 8 554 → 8 815 | 2 104 → 1 892 | 3 688 → 3 588 | 1 529 → 1 553 | — |
| telefon emulyatsiyasi | `lab-3-2.html` | 7 932 → 8 486 | 1 768 → 2 092 | 1 768 → 2 092 | 1 305 → 1 389 | 18 → 20 |
| telefon emulyatsiyasi | `mavzu-4-1.html` | 29 979 → 30 537 | 2 384 → 2 280 | 5 044 → 5 088 | 5 210 → 5 246 | 19 → 20 |
| telefon emulyatsiyasi | `mavzu-6-5.html` | 29 220 → 29 578 | 2 148 → 2 440 | 4 852 → 5 032 | 5 133 → 5 164 | 19 → 20 |

Asosiy oqim sahifani ochishga sarflagan protsessor vaqti, ms (stol, har til 4 marta, mediana):

| Sahifa | UZ | RU | EN |
| --- | ---: | ---: | ---: |
| `index.html` | 462 → 750 | 446 → 822 | 468 → 681 |
| `bob-1.html` | 262 → 256 | 280 → 393 | 223 → 344 |
| `mavzu-1-1.html` | 850 → 871 | 1 072 → 1 162 | 1 003 → 1 234 |
| `mashq-1-1.html` | 283 → 250 | 359 → 320 | 307 → 312 |
| `masala-1-1.html` | 285 → 322 | 379 → 361 | 310 → 315 |
| `lab-3-2.html` | 363 → 382 | 288 → 436 | 364 → 436 |
| `mavzu-4-1.html` | 1 006 → 1 113 | 975 → 1 105 | 1 053 → 905 |
| `mavzu-6-5.html` | 885 → 966 | 1 130 → 1 090 | 935 → 1 019 |

- **Bosh sahifa** endi suratli: 1 310 KB o‘rniga kompyuterda 2 317 KB, telefonda 2 117 KB yuklanadi (telefonda bosh surat ko‘rsatilmaydi va yuklanmaydi). U to‘liq tayyor bo‘lguncha stolda 524 ms o‘rniga 1 113 ms, telefon emulyatsiyasida 8,1 s o‘rniga 11,9 s ketadi; protsessor ishi 213–376 ms ga ko‘p. Matn telefonda 2,7 s o‘rniga 3,1 s da ko‘rinadi, suratlar undan keyin keladi. Yengillashtirish kerak bo‘lsa, bob suratlarini kichraytirish eng oson yo‘l.
- Qolgan sahifalar avvalgidan 24–84 KB ko‘proq yuklanadi (eng ko‘pi `lab-3-2.html`): uch tilli lug‘at va til kodi hisobiga. 1–6-boblarga qo‘shilgan suratlar bu songa kirmaydi: ular o‘quvchi o‘sha joyga yaqinlashganda yuklanadi. `mavzu-1-1` ning ovoz xaritasi o‘lchovdan keyin nazariya yozuvi hisobiga yana 45 KB ga kattalashdi (GitHub Pages siqib yuborganda 10 KB ga yaqin); tezlik qayta o‘lchanmadi.
- Tayyor bo‘lish vaqtining farqi stolda −82 dan 236 ms gacha, telefon emulyatsiyasida −0,1 dan 0,9 s gacha (musbat son — sekinroq).
- 1-bob sahifasi va 3.2 laboratoriyasida RU va EN uchun protsessor ishi ko‘pi bilan 148 ms ga oshdi: ilgari ularda tarjima yo‘q edi, endi matn almashgach brauzer sahifani qayta joylashtiradi. Avvaldan uch tilli bo‘lgan sahifalarda RU va EN dagi farq −148 dan 231 ms gacha, o‘zbekchada hamma sahifada −33 dan 107 ms gacha.
- Mavzu sahifasi og‘ir: `mavzu-1-1` da 5,0 MB yuklanadi, shundan 3,2 MB — 3D jihozlar fayli (`js/lab/jihoz.js`). Sekin tarmoqda matn 2,4 s da ko‘rinadi, laboratoriya 29 s da tayyor bo‘ladi. Dastlabki nusxada ham shunday edi. Faylni bo‘lib yuklash alohida ish sifatida ko‘rib chiqilishi mumkin.
- Telefon qatorlari emulyatsiya: 390×844, protsessor 4 marta sekinlashtirilgan, 1,6 Mbit/s, kechikish 150 ms. Haqiqiy telefonda o‘lchanmagan.
- O‘lchov paytida kompyuterda boshqa dasturlar ham ishlagan (umumiy yuklama 19–99 %), shuning uchun mutlaq vaqtlar taxminiy.

## 10. Cheklovlar va bajarilmagan ishlar

- **Tinglash.** Yozuvlarni inson tinglamagan, shuning uchun «Tinglash» ustuni hamma joyda NOT_RUN. Tashkiliy yo‘li: `audio.csv` dagi bo‘laklarni ona tilida gapiradigan odam eshitib, holatini yozadi.
- **Nazariya ovozi.** 153 nazariy bayondan 3 tasi (1.1, uch tilda) yozilgan. Qolgan 150 tasining o‘qish matni avtomatik loyiha, uni muharrir o‘qimagan. Qo‘shimcha sahifalar, mustaqil laboratoriyalar va model sahnalarida ham yozuv yo‘q (N-03).
- **Yangi yozuvlar sifati.** O‘zbekcha sintez ba’zi urg‘ularni boshqacha qo‘yishi mumkin. Ruscha matnda urg‘usi xato chiqqan 20 ga yaqin so‘z tuzatildi, lekin hamma so‘z quloq bilan tekshirilmagan.
- **Muharrir o‘qishi.** 1.1 dan boshqa 50 mavzuning uch tildagi matni va 107 sahifaning yangi ruscha, inglizcha tarjimasini ona tilida so‘zlashadigan muharrir boshdan oxirigacha o‘qimagan. Sonlar, birliklar, kalitlar, 42 asosiy atama va tarjimasiz qolgan joylar avtomatik tekshirilgan. 250 ta tasodifiy satr va ko‘p sahifada takrorlanadigan 239 qolip gap o‘qib chiqilgan, fizik mazmuni ko‘rib chiqilgan.
- **Qo‘shimcha savollar.** 811 savol mustaqil yechilmagan: kaliti yechim matniga mosligi va tekshirgichi sinalgan.
- **Yordam formulalari.** Birinchi yordamdagi formulalarning 84 tasi ko‘p bosqichli, ularni avtomatik hisoblab bo‘lmadi; 36 tasi javobning o‘zini emas, oraliq kattalikni beradi: bunday yordam dastlabki auditda maqbul deb topilgan, bu safar har biri alohida qayta ko‘rilmadi. Buzilgan yozuv qolmagan.
- **Taqqoslash.** 7-Fizika namunasi bilan panel, til tanlagichi, uslub fayllari va sahifa tuzilishi solishtirildi: yuqori panel va uslub bir xil, bo‘lim sarlavhalari farq qiladi. Mazmun va ko‘rinish sahifama-sahifa solishtirilmadi. Asl bosma darslik berilmagan, u bilan taqqoslash bajarilmadi.
- **Rasm va grafiklar.** Chizmalardagi fizik mazmun hamma mavzuda ko‘z bilan tekshirilmagan. `img/masala/` dagi 51 rasm to‘plami 3D sahna yuklanguncha yoki WebGL ishlamasa chiqadi, undagi birliklar lotincha, to‘rt rasmda o‘zbekcha so‘z ham bor: ular tarjima qilinmadi. 1–6-boblarga qo‘shilgan suratlarning ko‘rinishi, izohi va tarjimasi sinaldi, litsenziyasi esa bu auditda qayta tekshirilmadi. Yangilik matnlarining manbalari ham qayta tekshirilmagan (ikkitasidan tashqari).
- **Qurilmalar.** Haqiqiy telefon, Safari va Firefox da sinalmagan. Telefon natijalari emulyatsiyaga tegishli.
- **Ekran o‘quvchisi.** Nomlar, sarlavhalar tartibi va klaviatura bilan boshqarish avtomatik tekshirildi, haqiqiy ekran o‘quvchisi bilan ishlatib ko‘rilmadi.
- **Internetsiz ishlash.** Sahifa ochiq turganda avval yuklangan yozuvlar ishlaydi. Sahifani internetsiz yangidan ochib bo‘lmaydi: saytda oflayn kesh (service worker) yo‘q.
- **Xotira bloklangan brauzer.** Til bitta sahifada almashadi, lekin boshqa sahifaga faqat manzildagi `?lang=` orqali o‘tadi.
- **Kesh.** GitHub Pages fayllarni 10 daqiqa saqlaydi. Sinovda eski nusxani ochgan brauzer sayt yangilangach sahifani qayta yuklaganda hamma o‘zgargan faylni darhol oldi, xato chiqmadi (`KESH-*`, 18 sahifa).
- **`masalalar.html` kontrasti.** Sahifa juda uzun: 390 px da dastlabki 80 000 piksel (9 028 matn bo‘lagidan 1 662 tasi), 1366 px da 2 598 tasi o‘lchandi.
- **Bosh sahifaning umumiy fayllari.** `css/bosh.css` va `js/bosh.js` 6-, 9-, 10-Fizika va 11-Astronomiya kitoblarida ham aynan shunday: birini o‘zgartirsangiz, qolganlarini ham tenglashtiring. Asosiy tugma rangi 02.01.2027 da beshala kitobda bir xil qilindi.
- **Bob sarlavhasidagi suratlar.** Manzili uslub o‘zgaruvchisi orqali beriladi, Chromium da oltalasi ham yuklandi. Safari va Firefox da tekshirilmagan; yuklanmasa, sarlavha to‘q fonda suratsiz ko‘rinadi.
- **Audit papkasi.** `audit/` `main` ga birlashtirilsa, GitHub Pages uni ham ochiq nashr qiladi. Kerak bo‘lmasa, birlashtirishdan oldin chiqarib tashlash lozim.

## 11. Tasdiq holati

| Bosqich | Holati |
| --- | --- |
| Kodga tegmasdan dastlabki audit | Tugadi (27.12.2026) |
| Sinov sahifalarini uch tilda tuzatish va sinash | Tugadi; 27.12.2026 da ustoz qolgan 50 mavzu va 106 sahifaga tayyor ilmiy tuzatishlar bilan birga tatbiq etishni tasdiqladi |
| Qolgan mavzu va sahifalarga tatbiq etish | Tugadi: 1–6-bob va umumiy sahifalar |
| Oxirgi kodda to‘liq qayta sinov | Tugadi (01–02.01.2027): `2d18d8c` da boshlandi, topilgan ikki nuqson tuzatilib, `3e9e34e` da yakunlandi |
| Yangi bosh sahifani audit tarmog‘iga qo‘shish | Tugadi: 02.01.2027 da ruxsat berildi, `3e45d80` da qo‘shildi va uch tilda sinaldi |
| 10 ilmiy qator | Kiritildi: 02.01.2027 da ruxsat berildi; ustoz ko‘rib chiqadi |
| 100 bo‘lak va 1.1 nazariyasining ovozi | Yozildi: 02.01.2027 da ruxsat berildi; inson tinglashi kerak |
| Qolgan 50 mavzu nazariyasining ovozi | Boshlanmagan: 1.1 ni tinglab baholash va alohida ruxsat kerak |
| Boshqa ishda tayyorlangan o‘zgarishlarni birlashtirish | Birlashtirildi va sinaldi: 02.01.2027, `16fb9f7`; 6-bob suratlari `4909c97` |
| Tarmoqni GitHub’ga yuborish | Ruxsat berilgan (01.01.2027), faqat `8-fizika-yakuniy-audit` tarmog‘iga |
| `main` ga birlashtirish va nashr | Bajarilmagan: alohida rozilik kerak |

## 12. Qayta sinash

Ishchi papkani tarmoqdagi oxirgi holatga keltirish:

```powershell
git -C "S:\Git-loixa\8-Fizika" pull --ff-only origin 8-fizika-yakuniy-audit
```

Papkada commit qilinmagan o‘zgarish shu fayllarga tegsa, `pull` to‘xtaydi va hech narsani buzmaydi.

Saytni mahalliy serverda ochish:

```powershell
python "S:\Git-loixa\8-Fizika\audit\sinov\server.py" 8460
```

Har bobdan ko‘rib chiqish uchun sahifalar:

- `http://127.0.0.1:8460/8-Fizika/index.html?lang=ru`: bosh sahifa
- `http://127.0.0.1:8460/8-Fizika/mavzu-1-9.html?lang=en#lab`: laboratoriya va yakuniy hisob
- `http://127.0.0.1:8460/8-Fizika/mavzu-2-1-oqituvchi.html?lang=ru`: o‘qituvchi sahifasi
- `http://127.0.0.1:8460/8-Fizika/masala-3-1.html?lang=uz`: masalalar
- `http://127.0.0.1:8460/8-Fizika/mavzu-4-3.html?lang=ru`: surat, test va laboratoriya
- `http://127.0.0.1:8460/8-Fizika/mavzu-5-2.html?lang=en#suratlar`: 5-bobning yangi suratlari
- `http://127.0.0.1:8460/8-Fizika/mavzu-6-7.html?lang=ru#suratlar`: 6-bobning yangi suratlari
- `http://127.0.0.1:8460/8-Fizika/mavzu-1-1.html?lang=uz`: «Tinglash», nazariyaning yangi ovozi
- `http://127.0.0.1:8460/8-Fizika/mashq-1-3.html?lang=uz#W10`: yangi namunaviy yechim
- `http://127.0.0.1:8460/8-Fizika/masala-2-1.html?lang=ru#M9`: misning erish issiqligi, yangi ovoz
- `http://127.0.0.1:8460/8-Fizika/masala-5-1.html?lang=uz#M1`: tuzatilgan «Yangi vaziyat» kaliti
- `http://127.0.0.1:8460/8-Fizika/mavzu-6-9.html?lang=en`: o‘zgaruvchan tok
- `http://127.0.0.1:8460/8-Fizika/model.html?lang=ru#sahna=om`: 3D model
- `http://127.0.0.1:8460/8-Fizika/masalalar.html?lang=en`: masalalar banki

Har birida yuqoridagi UZ, RU, EN tugmasini bosib ko‘ring.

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
| [nuqsonlar.md](nuqsonlar.md) | 53 nuqson: ta’siri, takrorlash yo‘li, sababi, joyi, tuzatishi, avvalgi va keyingi dalil, qayta sinov |
| [sahifalar.csv](sahifalar.csv) | 786 sahifa holati, 8 tekshiruv bo‘yicha |
| [audio.csv](audio.csv) | 4 806 qator: har ovoz bo‘lagi va yozilmagan nazariy bayon |
| [fizika.csv](fizika.csv) | 3 436 qator: mustaqil hisob, og‘ish, xulosa |
| [sinovlar.csv](sinovlar.csv) | 43 395 sinov: qadam, kutilgan va olingan natija |
| [royxat.csv](royxat.csv) | 262 sahifaning vazifasi, bobi, ota sahifasi, tillari, majburiy tekshiruvlari |
| [ilmiy-tuzatishlar.csv](ilmiy-tuzatishlar.csv) | 497 tasdiqlangan ilmiy xato: avvalgi matn, uch tildagi tuzatish, asosi, holati va kiritilgan matn |
| [qoshimcha-ozgarishlar.csv](qoshimcha-ozgarishlar.csv) | 157 ta qo‘shimcha o‘zbekcha matn o‘zgarishi: avvalgi va hozirgi matni, sababi |
| [bayon/](bayon/) | 51 fayl: nazariyaning uch tildagi o‘qish matni (UZ 19,7, RU 13,7, EN 14,0 soat) |
| [sinov/README.md](sinov/README.md) | Sinov skriptlari va ularni ishga tushirish |
| [dalil/](dalil/) | 12 rasm: birinchi olti sahifaning avvalgi va tuzatilgan ko‘rinishi |
| [4-bob-rasmlar-manba-2027-01-01.json](4-bob-rasmlar-manba-2027-01-01.json) | 4-bob suratlarining manbalari (Dadaxon ustoz qo‘shgan) |
