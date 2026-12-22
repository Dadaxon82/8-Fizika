# Sinovlar (2026-12-22)

Muhit: Linux, Chromium (dasturiy WebGL). Boshqa brauzer va haqiqiy telefon **sinalmagan**.

| Tekshiruv | Natija |
|---|---|
| 304 ta bosqichli yechim: har bir tenglik qayta hisoblandi va javob bilan solishtirildi | mos |
| Mavzu sahifalari: 13 bo‘lim, bandlar, testlar | 41/41 sahifa; 636/636 band; test 10/10 |
| Masalalar banki: to‘g‘ri javob qabul, xato va bo‘sh javob rad | 479/479 |
| Hamma sahifa × 3 til (o‘zbekcha 320 px, ruscha va inglizcha 360 px): formula xatosi, tarjimasiz formula, gorizontal siljish, skript xatosi | 160/160 sahifa. Zichlik modeli bu sinovda 3D kutubxonasiz ochilgan, u alohida tekshirildi |
| Ichki havola, langar, fayl | 6 674 havola. Faqat 404 sahifasida ataylab qoldirilgan mutlaq `/8-Fizika/` manzili bor |
| Mavzu 2.7 va mashq 2.7 to‘liq ssenariy (3 til, alifbo, qayta yuklash) | 29/29 |
| Zichlik modeli: hisoblar, birliklar, 8 sahna | 12/12 |
| Laboratoriya | 16/16 |
| Klaviatura, WebGL siz, xotira yopiq, kam harakat, 44 px tugma | 10/10 |
| 320, 360, 390, 768, 1024, 1440 px × 15 sahifa | siljish yo‘q |
| 200% kattalashtirishga teng kenglik (640 px), 14 sahifa | siljish yo‘q |
| Tarjimasiz qolgan matn, RU va EN | topilmadi |
| Kontrast 4,5:1, yorug‘ va qorong‘i, 14 sahifa | o‘tdi (gradiyent ustidagi matn va SVG hisobga kirmagan) |
| `/8-Fizika/` yo‘lidan ishlash | tashqi so‘rov va 404 yo‘q |
| `interaktiv/` 73 ta dars | avvalgi repozitoriy bilan bayt-bayt bir xil; ichki ishlashi qayta sinalmagan |

## Ma’lum cheklov
Masalalar banki (426 topshiriq) ruscha va inglizchaga o‘tganda tarjima taxminan 3 soniyada chiqadi.

## Tekshirilmagan
Ekran o‘quvchi dastur (NVDA, VoiceOver); Firefox, Safari, Edge; haqiqiy telefonda 3D tezligi; ovoz sifati; tarjima va yechimlarning mutaxassis ko‘rigi; sinfda o‘quvchilar bilan sinov.

## Qayta ishga tushirish
8109-portda sayt `/8-Fizika/` yo‘lida ochiq bo‘lsin (Python Playwright, beautifulsoup4 va `/usr/bin/google-chrome` kerak). `manba/` ichida: `tools/havolalar.py`, `tools/sinov_js.py bank|0|1|2`, `tools/sinov_ssen.py z|zd|zp|s|l|w|k`, `tools/sinov_qosh.py och|tun|yol|katta`, `tools/yetishmaydi.py 0..3`, `tools/sinov_til.py ru|en 0|1`, `tools/belgisiz.py`, `tools/hisob_sinov.py`.
