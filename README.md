# Fizika 8 — interaktiv elektron darslik

8-sinf o‘quvchilari uchun xalqaro talablar (Cambridge Lower Secondary Science, Cambridge IGCSE Physics 0625, NGSS MS-PS) asosidagi fizika elektron darsligi. Tuzilma va dizayn [Umumiy fizika](https://github.com/Dadaxon82/Umumiy-fizika) darsligi asosida.

## Tarkibi

| Bo‘lim | Mavzular | Laboratoriya ishlari |
|---|---|---|
| I. Issiqlik hodisalari | 1–6 | L1, L2 |
| II. Moddaning agregat holatlari | 7–10 | L3, L4 |
| III. Elektr hodisalari | 11–20 | L5–L10 |
| IV. Elektromagnit hodisalar | 21–24 | L11, L12 |
| V. Yorug‘lik hodisalari | 25–30 | L13–L16 |

| Sahifa | Fayl |
|---|---|
| Bosh sahifa | `index.html` |
| Darslik haqida va xalqaro dasturlarga muvofiqlik | `annotatsiya.html` |
| 30 ta mavzu: maqsad, reja, nazariya, misollar, interaktiv model, tipik xatolar, test, savollar, adabiyotlar, 45 daqiqalik dars rejasi | `mavzu1.html` … `mavzu30.html` |
| Laboratoriyaga kirish: o‘lchash, xatoliklar, grafik, xavfsizlik, hisobot | `laboratoriya.html` |
| 16 ta laboratoriya ishi: maqsad, jihozlar, tartib, o‘lchash jadvali, virtual model, xavfsizlik, hisobot | `lab1.html` … `lab16.html` |

Hozircha bu — tuzilma: nazariya, misollar, testlar va bajarish tartibi bo‘limlarida «Tayyorlanmoqda» belgisi turibdi.

## Sahifalarni yig‘ish

HTML sahifalar qo‘lda tahrirlanmaydi — ular `gen/` dagi Python skriptlardan yig‘iladi:

```bash
python gen/build.py .          # barcha sahifalarni yaratish
python tools/check_pages.py .  # ichki havolalarni tekshirish
```

- `gen/dastur.py` — bo‘limlar, mavzular va laboratoriya ishlari ro‘yxati (mazmun shu yerga qo‘shiladi)
- `gen/build.py` — sahifa shablonlari; `gen/common.py` — sarlavha, navigatsiya, footer
- `css/`, `js/`, `vendor/` — Umumiy fizika darsligidagi dizayn, interaktiv modellar (`js/sims.js`), KaTeX va shriftlar
