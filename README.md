# tat-darslari-2026

Shahrisabz Tibbiyot Texnikumi — "Tibbiyotda axborot texnologiyalari" (TAT) fani uchun elektron darsliklar va interaktiv amaliyotlar platformasi.

## Loyiha haqida
Ushbu platforma talabalar va o'qituvchilar uchun mo'ljallangan bo'lib, 100% offline (lokal kompyuterda internetsiz) hamda onlayn (Vercel va GitHub Pages) rejimida to'liq ishlaydi.

## Mundarija va Darslar tarkibi
- 1-Dars: Axborot haqida tushuncha. Axborot shakllari va kompyuter asoslari.
- 2-Dars: Axborot turlari, sanoq sistemalari va texnika xavfsizligi qoidalari.
- 3-Dars: Tibbiyotda ishchi o'rinlarini avtomatlashtirish (AIO, MIS, EMR).
- 4-Dars: Klaviatura va sichqoncha asoslari (TezType trenajyori).
- 5-Dars: Kompyuter va uning qurilmalari (Tashqi va ichki qurilmalar, xotira turlari, test).
- 6-Dars: Windows operatsion tizimi va unda ishlash asoslari (Dasturlar, boshqaruv).
- 7-Dars: Fayllar, papkalar bilan ishlash va ularni arxivlash usullari (ZIP, RAR).
- 8-Dars: Microsoft Office dasturlari paketi va Word matn muharriri bilan tanishuv.
- 9-Dars: Word'da matn kiritish, belgilash va rasmiy tibbiy hujjat talablari.
- 10-Dars: Microsoft Word — Tezkor klavishlar va sichqoncha amallari (33 ta amal, interaktiv trenajyor va 20 talik nazorat testi).
- 11-Dars: Word'da rasmlar, shakllar, WordArt va kolontitul (6 variantli tarqatma, trenajyor).
- 12-18-Darslar: Microsoft Excel (har birida interaktiv dars sahifasi `dars.html`, 4 variantli tarqatma PDF va o'qituvchi uchun javoblar fayli; sahifalar `12-18. Excel darslari/_build/build_dars.py` bilan yig'iladi):
  12 — tanishuv va ma'lumot kiritish; 13 — formatlash va Smart jadval; 14 — sodda formulalar; 15 — funksiyalar (SUM, AVERAGE, MAX, MIN, COUNT, COUNTA); 16 — saralash, filtr, shartli formatlash; 17 — diagrammalar va sparklaynlar; 18 — yakuniy amaliy ish (oraliq nazorat). Fayllar `yasash.py` skripti bilan yaratiladi.
- 19-Dars: Hujjatlarni printerdan chop etish (Word, Excel, PDF), Microsoft Print to PDF.
- 20-Dars: Adobe Scan (Android) bilan skanerlash, PDF yaratish, PDF va Word o'rtasida o'tkazish (Word, PDF-XChange, ilovepdf, Smallpdf).
- 21-23-Darslar: PowerPoint (1: slayd, maket, dizayn; 2: rasm, jadval, diagramma, SmartArt; 3: animatsiya, o'tish, ssilka, namoyish).
- 24-Dars: Google Chrome, Opera GX va Telegram Desktop.
- 25-Dars: Sun'iy intellekt (Gemini, ChatGPT, Claude, DeepSeek): so'rov yozish, OCR va boshqa shablonlar, xavfsizlik.
  19-25-darslar `TAT darslar/_build/qolip.py` qolipi bilan yig'iladi: har bir papkada `_build/dars.py` va haqiqiy dasturlardan olingan skrinshotlar (`images/shots`).
- Yakuniy ishlar uchun 35 variant (ko'rsatmasiz, oddiy jadval va bitta qator izoh):
  - Word 11-dars: `11. .../tarqatma/11-dars - 35 variantli yakuniy ish (talabaga).pdf` (`_build/variantlar_35.py`), havola `/11-dars-35`.
  - Excel 18-dars: `18-dars. Yakuniy ish/18-dars - 35 variantli tarqatma (talabaga).pdf`, tayyor xlsx fayllar `18-dars - tayyor fayllar/` va zip (`yasash_35.py`), havolalar `/18-dars-35`, `/18-dars-fayllar`.
  - PowerPoint 23-dars: 35 ta taqdimot mavzusi jadvali, bitta bet (`23. PowerPoint 3/tarqatma/`, `_build/variantlar_35.py`), havola `/23-dars-35`.
  - O'qituvchi uchun javoblar va ro'yxat xlsx fayllari shu papkalarda.
- O'yin markazi: "Kompyuter ustasi" — sichqoncha va klaviatura bo'yicha 7 bosqichli o'yin (nishon arenasi, basketbol, sudrab tashlash, scroll, tez yozish, tezkor tugmalar), ball, yulduz va sertifikat.
- Word amaliyoti: MS Word bo'yicha 6 ta to'liq amaliy mashg'ulot darslari va tarqatma materiallar (PDF).
- Testlar banki: 200 ta saralangan test savollari (JSON, Excel, MyTestX va matnli formatlarda).

## Dizayn: iOS qatlami (kun va tun rejimi)
Mundarijadan boshqa barcha dars, test va tarqatma sahifalari Apple iOS uslubida: tepada faqat katta mavzu sarlavhasi, shaffof navigatsiya paneli (orqaga, bo'limlar varag'i, rejim tugmasi), guruhlangan kartalar, iOS ko'k rangi.
- Rejim: qurilmaga qarab avtomatik, tugma bilan Avtomatik / Kunduzgi / Tungi tanlanadi va eslab qolinadi (`localStorage` kaliti `tat-ios-theme`).
- Manba bitta: `TAT darslar/_build/ios/` (`ios.css`, `ios.js`, `ios.py`). U har sahifaga `<!-- TAT_IOS_START -->...<!-- TAT_IOS_END -->` bloki bo'lib inline joylanadi, internetsiz ishlaydi.
- Generatorlar o'zi joylaydi: `_build/qolip.py` (19-25), 11-dars `page.py`, Excel `build_dars.py` va `yasash.py`, `WORD 6 darsi/_build/build.py`.
- Qo'lda yozilgan va eksport qilingan sahifalar (1-10, testlar, Avtomatlashtirish): `python "TAT darslar/_build/ios/apply_ios.py"`.
- `ios.css` yoki `ios.js` o'zgarsa: yuqoridagi generatorlar va `apply_ios.py` qayta ishga tushiriladi. Chop etiladigan varaqlar (`@media print`) o'zgarmaydi.
- O'yin markazi va mundarija o'z dizaynida qoladi.

## Ishga tushirish (Offline)
1. Loyiha papkasidagi `start.bat` faylini ikki marta bosing.
2. Darslar mundarijasi avtomatik tarzda kompyuteringizdagi standart brauzerda ochiladi.

## Vercel orqali deploy qilish
- Framework preset: Other
- Root directory: `./`
- Build command: bo'sh
- Output directory: bo'sh

## Repozitoriy
Loyiha ikkita GitHub reposida bir xil holatda turadi:
- `origin` (asosiy): https://github.com/OzodbekNapasov/TAT-darslar-new.git
- `tat2026` (Vercel sayti shundan olinadi): https://github.com/talabapc-tech/tat-darslari-2026.git

Sayt: https://tat-darslari-2026.vercel.app

- `1-githubga_yuklash.bat`: o'zgarishlarni ikkala repoga yuklaydi, sayt 1-2 daqiqada yangilanadi. `tat2026` ulanmagan bo'lsa, o'zi qo'shadi.
- `2-githubdan_yangilash.bat`: asosiy repodagi so'nggi versiyani kompyuterga oladi.
