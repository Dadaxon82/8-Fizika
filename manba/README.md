# Manba

Tayyor sayt repozitoriy ildizida, bu papkada uni yig‘adigan qism turadi.

- `gen/` yig‘uvchi (Python 3, beautifulsoup4 kerak); `gen/mazmun/` har mavzuning qo‘shimcha mazmuni (reja, test, kundalik misol)
- `gen/yechim.txt` 304 ta hisoblash bandining 8 bosqichli yechimi; `gen/test_yangi.txt` 36 ta test savoli. Format `tools/tuzat.py` boshida
- `tools/tuzat.py` yig‘ilgan saytni yakuniy tuzatadi: yechimlar, testlar, formula va birliklar, rasm izohlari. Yechimdagi har bir sonni qayta hisoblab, saytdagi javob bilan solishtiradi; mos kelmasa hech narsa yozmaydi
- `i18n/src`, `i18n/reja` ruscha va inglizcha lug‘atlar (format `gen/tarjima.py` boshida); `i18n/matn` boblar matnining tarjimasi (format `DAVOM.md` da)
- `hujjat/` jadvallar: QAMROV, MASALALAR, MODELLAR, MIGRATSIYA
- `tools/` sinovlar

## Qayta yig‘ish
Darslik va daftar matnlari repozitoriyda yo‘q. Ular yo‘li muhit o‘zgaruvchilari bilan beriladi: `F8_KITOB` (darslik manbasi), `F8_DAFTAR` (daftar manbasi), `F8_ESKI` (eski 8-Fizika nusxasi). Keyin:

    python3 gen/build.py          # natija: manba/sayt/
    python3 tools/tuzat.py        # manba/sayt/ ni yakuniy tuzatadi, bir marta

So‘ng `manba/sayt/` ichidagilar repozitoriy ildiziga ko‘chiriladi. Ildizdagi `README.md` ni almashtirmang.

## Barqaror raqamlar
Mavzu `F8-B02-M07`, mashq `F8-W02-07`, savol `F8-B01-M01-S01`. Natijalar shu raqamlar bilan brauzer xotirasida saqlanadi (`f8:` kalitlari).
