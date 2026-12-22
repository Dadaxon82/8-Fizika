# Davomi

## Tayyor
- F8-B01-M01 … F8-B05-M09: 41 mavzu, 41 mashq, 9 laboratoriya, bank, natijalar, glossariy
- O‘zbekcha, ruscha va inglizcha: 35 979 matn birligining hammasi (100%). Tarjimani Claude qilgan, mutaxassis hali ko‘rmagan.

## Qolgan
1. Fizika o‘qituvchisi va tarjimon ko‘rigi.
2. Boshqa brauzerlar, haqiqiy telefon va ekran o‘quvchi bilan sinov.
3. Tuzuvchi nomi va litsenziyani egasi tasdiqlashi.
4. Darslik va daftar matnlarini (`F8_KITOB`, `F8_DAFTAR`) saqlab qo‘yish: ularsiz saytni qayta yig‘ib bo‘lmaydi.

## Tarjimani tuzatish
Matn `i18n/matn/b1…b6` (1–5-boblar va umumiy sahifalar) yoki `i18n/src/*.txt` da. `i18n/matn/bN.uz` o‘zbekcha qatorlar ro‘yxati, `bN.tr*` tarjima: `raqam ruscha|inglizcha`. {1}, {2} formulalar o‘rnida turadi, ularni saqlang. Tekshirish: `python tools/matn_sinov.py b1`, keyin `README.md` dagi yig‘ish tartibi.

O‘zbekcha matn o‘zgarsa, u birlik tarjimasiz qoladi va `i18n/src/_todo.json` da chiqadi. Uni `i18n/src/` dagi istalgan `.txt` faylga `uz|ru|en` ko‘rinishida qo‘shing.
