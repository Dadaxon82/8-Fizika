# Sinov skriptlari

Skriptlar saytni brauzerda ochadi, tugmalarni haqiqiy bosadi, ovoz signalini o‘lchaydi va natijani JSON fayliga yozadi. Sayt fayllarini o‘zgartirmaydi.

## O‘rnatish

Python 3.11 yoki yangiroq va Node.js kerak.

```powershell
pip install playwright numpy pillow lxml av scikit-learn
```

```powershell
playwright install chromium
```

## Ishga tushirish

Bitta terminalda sayt serveri ishlab turadi:

```powershell
python "S:\Git-loixa\8-Fizika\audit\sinov\server.py" 8460
```

`server.py` GitHub Pages kabi ishlaydi: ovoz faylini bo‘laklab beradi, katta-kichik harfni farqlaydi, topilmagan sahifaga `404.html` ni qaytaradi. `python -m http.server` buning o‘rnini bosmaydi: ovozni butunlay yuboradi, shuning uchun oflayn sinov noto‘g‘ri xato chiqaradi. 8460 band bo‘lsa, boshqa port yozing va `F8_BAZA` ni ham moslang.

Ikkinchi terminalda shu papkaga o‘tiladi va qisqartmalar beriladi: `$L` — loyiha papkasi, `$N` — natijalar papkasi.

```powershell
cd "S:\Git-loixa\8-Fizika\audit\sinov"; $L = "S:\Git-loixa\8-Fizika"; $N = "$env:TEMP\8-fizika-sinov"; mkdir $N -Force | Out-Null
```

Eng qisqa tekshiruv (taxminan ikki daqiqa):

```powershell
python til_holat.py; python nazariya.py
```

Har sinov oxirida PASS, FAIL va BLOCKED soni chiqadi, FAIL qatorlar alohida yoziladi. `node uch_json.cjs $L $N\uch.json` topshiriqlarni JSON ga chiqaradi: `uch.json` kerak bo‘lgan skriptlardan oldin bir marta bajariladi.

Boshqa manzil yoki papka uchun muhit o‘zgaruvchilari: `F8_BAZA` (sayt manzili, oxirida `/`), `F8_ILDIZ` (loyiha papkasi), `F8_CHIQISH` (natijalar papkasi, sayt tashqarisida bo‘lsin).

Brauzer sinovlarini bittalab o‘tkazing: bir vaqtda bir nechtasi 16 GB xotirani to‘ldirib, brauzerni yopib qo‘yishi mumkin.

## Skriptlar

| Skript | Nima tekshiradi | `sinovlar.csv` dagi raqami | Buyruq |
| --- | --- | --- | --- |
| [krol.py](krol.py) | Hamma sahifa uch tilda ochiladi: xato, yuklanmagan fayl, tanlagich soni, tarjimasiz matn, telefonda siljish | `KROL-` | `python krol.py http://127.0.0.1:8460/8-Fizika/ $N\krol.json` |
| [havola_tekshir.py](havola_tekshir.py) | Fayllar, havolalar, sahifa ichidagi nishonlar, takror `id`, lug‘at kalitlari, ovoz xaritasi | `HAV-` | `python havola_tekshir.py $L --out $N` |
| [marshrut.py](marshrut.py) | 56 noyob hash manzil kerakli sahna yoki filtrni ochadimi (avval `havola_tekshir.py`) | `MAR-` | `python marshrut.py $N\statik.json $N\marshrut.json http://127.0.0.1:8460/8-Fizika/` |
| [yonalish.py](yonalish.py) | Hash manzillar: haqiqiy bosish, yangilash, ortga va oldinga | `YON-` | `python yonalish.py` |
| [til_holat.py](til_holat.py) | UZ → RU → EN → UZ: matn, javob, urinish, ball va tajriba holati; yangilash, o‘tish, ortga | `TIL-` | `python til_holat.py` |
| [raqam_til.py](raqam_til.py) | Uch tildagi matnlarda sonlar tengligi | — | `python raqam_til.py $L $N\raqam.json` |
| [lugat_tekshir.py](lugat_tekshir.py) | Yetishmagan kalitlar, «Силы тока», inglizcha o‘nli vergul | — | `python lugat_tekshir.py` |
| [nazariya.py](nazariya.py) | Nazariya pleyeri: yozuv, zaxira ovoz, til, pauza, tarmoq | `NAZ-` | `python nazariya.py` |
| [ovoz_holat.py](ovoz_holat.py) | Masala va laboratoriya bayoni: pauza, davom, tez bosish, til, tarmoqsiz ish | `OVH-` | `python ovoz_holat.py` |
| [eski_ovoz.py](eski_ovoz.py) | Ikki ovoz ustma-ustligi, sahna yuklanganda va til almashganda bayon | `OVK-` | `python eski_ovoz.py 1-1` |
| [ovoz_top.py](ovoz_top.py) | Bitta mavzu topshiriqlari bayoni boshidan oxirigacha | `AUD-` | `python ovoz_top.py 1-1` |
| [ovoz_lab.py](ovoz_lab.py) | Bitta laboratoriya bayoni boshidan oxirigacha | `AUD-` | `python ovoz_lab.py 1-1` |
| [ovoz_hamma.py](ovoz_hamma.py) | Hamma sahifadagi har ovoz tugmasi: fayl, bayt oralig‘i, signal, to‘xtash | `AUDM-`, `AUDT-` | `python ovoz_hamma.py topshiriq 0/1`<br>`python ovoz_hamma.py mavzu 0/1` |
| [xato_ovozi.py](xato_ovozi.py) | Tekshirgichning 18 xil izohi ovozi | `AUDX-` | `python xato_ovozi.py` |
| [sinxron.py](sinxron.py) | Bosqich chegaralari yozuvdagi pauzaga tushadimi | — | `python sinxron.py $L $N\uch.json $N\sinxron.json` |
| [til_ovozi.py](til_ovozi.py) | Har bo‘lak o‘z tilidagi ovoz bilan yozilganmi (tembr bo‘yicha) | — | `python til_ovozi.py $L $N\uch.json $N\sinxron.json $N\til-ovozi.json` |
| [lab_sinov.py](lab_sinov.py) | 1.1 va 3.2 laboratoriyalari: ish tartibi, chegaralar, saqlash, to‘liq ekran | `LAB-` | `python lab_sinov.py`<br>`python lab_sinov.py webglsiz` |
| [lab_ichki.py](lab_ichki.py) | 51 ichki laboratoriya uch tilda | `LABI-` | `python lab_ichki.py 0/1`<br>`python lab_ichki.py 0/1 webglsiz` |
| [lab_boshqa.py](lab_boshqa.py) | Qolgan 8 mustaqil laboratoriya | `LAB-` | `python lab_boshqa.py` |
| [lab12_hisob.py](lab12_hisob.py) | 1.2 laboratoriyasi ko‘rsatishi mustaqil hisob bilan | `LAB12-` | `python lab12_hisob.py` |
| [lab_xabar.py](lab_xabar.py) | Laboratoriyaning shartli xabarlari tarjima qilinganmi | `LAB-` | `python lab_xabar.py` |
| [lab12_xabar.py](lab12_xabar.py) | Xuddi shu, 1.2 laboratoriyasi uchun | — | `python lab12_xabar.py` |
| [lab_matn.py](lab_matn.py) | Laboratoriya kodidagi hamma yozuv lug‘atda bormi | — | `python lab_matn.py` |
| [lab_bayon.py](lab_bayon.py) | Laboratoriya bayonining ekrandagi matni | — | `python lab_bayon.py $N\lab-bayon.json` |
| [nazorat.py](nazorat.py) | Nazorat misoli: 12 V, 6 Ω va 12 Ω | `NAZORAT-` | `python nazorat.py` |
| [sahna_top.py](sahna_top.py) | 1 122 topshiriq sahnasi chizilishi | `SAHNA-` | `python sahna_top.py 0/1`<br>`python sahna_top.py 0/1 webglsiz` |
| [sahna_boshqa.py](sahna_boshqa.py) | Bosh sahifa, qo‘shimcha sahifalar va model sahnalari | `SAHNB-` | `python sahna_boshqa.py`<br>`python sahna_boshqa.py webglsiz` |
| [topshiriq.py](topshiriq.py) | 1 122 topshiriq tekshirgichi: bo‘sh, noto‘g‘ri, to‘g‘ri javob (avval `fizika_avto.py`) | `TOP-` | `python topshiriq.py http://127.0.0.1:8460/8-Fizika/ $N\top.json "(mashq\|masala)-"` |
| [test_hamma.py](test_hamma.py) | O‘n savollik testlar: ball, qayta urinish, til | `TEST-` | `python test_hamma.py` |
| [bank.py](bank.py) | Javob bloklarining kaliti yechim matniga mosmi | — | `python bank.py` |
| [bank_sinov.py](bank_sinov.py) | Javob bloklari tekshirgichi | `BANK-` | `python bank_sinov.py` |
| [fizika_avto.py](fizika_avto.py) | 1 122 topshiriqning mustaqil hisobi | — | `node uch_json.cjs $L $N\uch.json`<br>`python fizika_avto.py $N\uch.json $N\fizika.json` |
| [matn_fizika.py](matn_fizika.py) | Test kalitlari va matndagi sonli tengliklar | — | `python matn_fizika.py $N\matnfiz.json` |
| [yordam_tekshir.py](yordam_tekshir.py) | Birinchi va ikkinchi yordamdagi formulalar | — | `python yordam_tekshir.py $N\uch.json $N\yordam.json` |
| [oqituvchi_kalit.py](oqituvchi_kalit.py) | O‘qituvchi sahifasidagi kalit hozirgi mashqlarga mosmi | — | `python oqituvchi_kalit.py $L $N\uch.json $N\fizika.json $N\kalit.json` |
| [ga_gacha.py](ga_gacha.py) | «N ga oshdi» va «N gacha oshdi» | — | `python ga_gacha.py $N\uch.json $L $N\gacha.json` |
| [matn_yig.py](matn_yig.py) | Nazariyaning o‘qish matnini yig‘adi | — | `python matn_yig.py 0/1 $N\matn.json` |
| [korinish.py](korinish.py) | Sinov sahifalari: siljish, kontrast, klaviatura, 200 % | `KOR-` | `python korinish.py` |
| [korinish_hamma.py](korinish_hamma.py) | Qolgan sahifalar: siljish, kontrast, til tugmalari | `KORH-` | `python korinish_hamma.py 0/1` |
| [nomlar.py](nomlar.py) | Ekran o‘quvchisi uchun nomlar, sarlavha tartibi | `NOM-` | `python nomlar.py` |
| [vergul_en.py](vergul_en.py) | Inglizcha sahifa, laboratoriya va topshiriqlarda o‘nli belgi nuqtami (156 sahifa) | `VERGUL-` | `python vergul_en.py` |
| [tezlik.py](tezlik.py) | Ikki nusxaning tezligi bir xil sharoitda; `oqim` rejimi asosiy oqimning protsessor vaqtini o‘lchaydi | — | `python tezlik.py <eski manzil> <yangi manzil>`<br>`python tezlik.py <eski manzil> <yangi manzil> 4 oqim` |
| [kesh.py](kesh.py) | Eski nusxani ochgan brauzerda sahifa yangilansa, yangi modul yuklanadimi | `KESH-` | `python kesh.py <eski nusxa papkasi> $L` |

Yordamchi fayllar: `yadro.py` (brauzer, bosish, ovozni o‘lchash), `yol.py` (yo‘llar), `uch_json.cjs` (topshiriqlarni JSON ga chiqarish), `sozlar.json` (tarjimasiz o‘zbekcha so‘zni topish uchun ro‘yxat).
