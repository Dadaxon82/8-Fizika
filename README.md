# Fizika 8 — interaktiv elektron darslik

8-sinf o‘quvchilari uchun xalqaro talablar asosidagi fizika elektron darsligi: **elektr va magnit hodisalari**. Tuzilma amaldagi 8-sinf taqvim-mavzu rejasiga (68 soat, haftasiga 2 soat) to‘liq mos va Cambridge IGCSE Physics (0625, 4-bo‘lim), Cambridge Lower Secondary Science va NGSS (MS-PS2, MS-PS3) dasturlari bilan solishtirilgan. Dizayn va sahifa shablonlari [Umumiy fizika](https://github.com/Dadaxon82/Umumiy-fizika) darsligi asosida.

## Tarkibi

| Chorak | Darslar | Mavzular | Lab./amaliy |
|---|---|---|---|
| I. Elektr zaryadlari va elektr toki | 1–18 | 12 | L1 |
| II. O‘zgarmas tok zanjirlari va elektr sig‘imi | 19–32 | 6 | L2, L3, A1, A2 |
| III. Tokning ishi, quvvati va turli muhitlarda elektr toki | 33–52 | 13 | L4 |
| IV. Elektr razryadlari va magnit hodisalari | 53–68 | 10 | L5 |

| Sahifa | Fayl |
|---|---|
| Bosh sahifa | `index.html` |
| Taqvim-mavzu reja (68 dars, har biri sahifa yoki interaktiv ilovaga havola) | `reja.html` |
| Darslik haqida va xalqaro dasturlarga muvofiqlik | `annotatsiya.html` |
| 41 ta mavzu: maqsad va natijalar, reja, nazariya (KaTeX formulalar), 2 ta ishlangan misol, interaktiv dars, model va PhET, tipik xatolar, 5 savolli test, savollar, adabiyotlar, 45 daqiqalik dars rejasi | `mavzu1.html` … `mavzu41.html` |
| Laboratoriyaga kirish: asboblar, sxemalar, xatoliklar, grafik, xavfsizlik, hisobot | `laboratoriya.html` |
| 5 ta laboratoriya ishi va 2 ta amaliy mashg‘ulot: maqsad, jihozlar, nazariya, tartib, namunaviy jadval, hisob va xulosa, interaktiv laboratoriya, savollar, xavfsizlik | `lab1–5.html`, `amaliy1–2.html` |
| 73 ta interaktiv dars (har bir mavzu, masalalar darsi, kiruvchi test, nazorat ishi va o‘quv sayohati uchun) | `interaktiv/` |

## Sahifalarni yig‘ish

HTML sahifalar qo‘lda tahrirlanmaydi — ular `gen/` dagi Python skriptlardan yig‘iladi (`interaktiv/` bundan mustasno):

```bash
python gen/build.py .          # barcha sahifalarni yaratish
python tools/check_pages.py .  # ichki havolalarni tekshirish
```

- `gen/dastur.py` — choraklar, taqvim-mavzu reja (68 dars), laboratoriya va amaliy ishlar
- `gen/m1.py` … `gen/m4.py` — choraklar bo‘yicha mavzular mazmuni
- `gen/build.py` — sahifa shablonlari; `gen/common.py` — sarlavha, navigatsiya, footer
- `css/`, `js/`, `vendor/` — Umumiy fizika darsligidagi dizayn, interaktiv modellar (`js/sims.js`), KaTeX va shriftlar
