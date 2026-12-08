# -*- coding: utf-8 -*-
"""20-dars: telefonda skanerlash (Adobe Scan), PDF yasash, PDF <-> Word. dars.html va tarqatma PDF yaratadi."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402

ICON = '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><line x1="7" y1="12" x2="17" y2="12"/>'

S = []

S.append(section(
    "sec-skaner", "1-Qism", "Skanerlash: telefon skaner o'rnini bosadi",
    "<strong>Skanerlash</strong> — qog'ozdagi hujjatni <strong>rasm yoki PDF fayl</strong> qilib saqlash. Bizning darsda buning uchun alohida qurilma shart emas: <strong>Android telefondagi Adobe Scan</strong> ilovasi yetarli.",
    table(["Usul", "Qachon qulay"], [
        ["<b>Telefonda Adobe Scan</b> (asosiy)", "Har doim yoningizda; hujjatni darhol PDF qiladi"],
        ["Skaner yoki ko'p funksiyali qurilma", "Ko'p betli hujjat, ofisda; kompyuterga ulangan bo'lishi kerak"],
    ]) +
    callout("", "Skanerlangan hujjat avval <b>rasm</b> bo'ladi. Uni Word'da tahrirlash uchun matnni tanib olish (OCR) kerak. Adobe Scan odatda matnni skanerlash paytidayoq taniydi: tekshirish uchun PDF ichidagi matnni sichqoncha bilan belgilab ko'ring. Belgilansa, matn bor.")
))

S.append(section(
    "sec-adobe", "2-Qism", "Adobe Scan bilan ishlash (Android)",
    "<strong>Adobe Scan</strong> — telefon kamerasi bilan hujjatni skanerlaydigan bepul ilova. Ilovani Play Market'dan o'rnating.",
    steps(
        "Ilovani oching. Birinchi ochilganda hisob bilan kirish so'raladi (Google, Adobe yoki elektron pochta). Kamerani ishlatishga ruxsat bering.",
        "Hujjatni <b>tekis, yorug' joyga</b> qo'ying (stol ustiga, soyasiz). Telefonni hujjat ustiga to'g'rilang.",
        "Ilova hujjat chetlarini o'zi topadi va suratga oladi. Qo'lda olish uchun doira tugmani bosing.",
        "Qo'shimcha bet kerak bo'lsa, <b>keyingi betni</b> suratga oling. Ko'p betli hujjat bitta PDF bo'ladi.",
        "Chetlarini to'g'rilang (<b>Kesish</b>), kerak bo'lsa burish va rang filtrini tanlang.",
        "<b>PDF saqlash</b> tugmasini bosing. Faylga mazmunli nom bering."
    ) +
    table(["Maslahat", "Nima uchun"], [
        ["Hujjat ostiga <b>qora yoki to'q</b> fon qo'ying", "Ilova chetlarini aniq topadi"],
        ["Soya va chaqnash tushmasin", "Matn aniq o'qiladi, OCR xato qilmaydi"],
        ["Telefonni <b>tekis</b> ushlang, hujjatga to'g'ri qarab", "Qiyshiq chiqmaydi"],
        ["Har bir betni alohida va to'liq oling", "Burchak kesilib qolmaydi"],
    ]) +
    "<h3 style=\"margin:1.4rem 0 0.4rem\">PDF'ni kompyuterga olish</h3>" +
    steps(
        "Telefonda skanerlangan PDF'ni <b>Ulashish</b> orqali Telegram'dagi <b>\"Saqlangan xabarlar\"</b> chatiga yuboring (24-dars).",
        "Kompyuterdagi Telegram Desktop'da shu chatni oching va faylni yuklab oling.",
        "Faylni <b>Yuklamalar</b> papkasidan topib, kerakli joyga ko'chiring.",
        "Faylni 3-qismdagi usullar bilan Word'ga o'tkazing."
    ) +
    callout("danger", "Adobe Scan hisob bilan ishlaydi va fayllarni <b>bulutda</b> saqlashi mumkin. <b>Bemor hujjatini (kasallik tarixi, tahlil, F.I.Sh. yozilgan qog'oz) skanerlamang.</b> Zarurat bo'lsa, ish tugagach faylni telefondan, ilovadan va bulutdan o'chiring. Dars uchun faqat namuna hujjat yoki o'zingizning shaxsiy bo'lmagan hujjatingizdan foydalaning.")
))

S.append(section(
    "sec-pdf", "3-Qism", "PDF yasash: to'rt usul",
    "PDF hamma qurilmada bir xil ochiladi, shuning uchun hujjat odatda PDF holida yuboriladi.",
    table(["Usul", "Qachon", "Qayerda"], [
        ["1. Telefonda skanerlash", "Qog'oz hujjat bor", "Adobe Scan"],
        ["2. Word'dan to'g'ridan-to'g'ri", "Hujjat Word'da tayyor", "<b>Файл > Экспорт</b>"],
        ["3. \"Microsoft Print to PDF\" printeri", "Istalgan dasturdan (Excel, brauzer)", "19-dars, Ctrl + P"],
        ["4. Saytda rasmdan PDF", "Telefon yoki skaner suratlari (JPG) bor", "ilovepdf.com, smallpdf.com"],
    ]) +
    '<h3 style="margin:1.2rem 0 0.4rem">2-usul: Word\'dan PDF</h3>' +
    steps(
        crumb("Файл", "Экспорт") + " bo'limini oching.",
        "<b>Создать документ PDF/XPS</b> tugmasini bosing.",
        "Papkani tanlang va fayl nomini yozing (masalan, <b>Aliyev_20_hisobot</b>).",
        "<b>Опубликовать</b> tugmasini bosing. PDF fayl tayyor."
    ) +
    shots(("word-3-eksport.jpg", "<b>1-rasm.</b> Word'ning \"Экспорт\" bo'limi."),
          ("word-4-pdf-saqlash.jpg", "<b>2-rasm.</b> Saqlash oynasi: nom, papka, \"Стандартная\" (internet va chop etish uchun) yoki \"Минимальный размер\".")) +
    callout("good", "\"Стандартная\" sifatni chop etish uchun, \"Минимальный размер\" esa faylni Telegram yoki pochta orqali yuborish uchun tanlang: fayl kichik bo'ladi, sifat biroz pasayadi.") +
    '<h3 style="margin:1.4rem 0 0.4rem">4-usul: rasmlardan PDF (saytda)</h3>' +
    '<p class="section-desc">Telefonda suratga olingan sahifalar (JPG) bitta PDF ga yig\'iladi. Sayt: <b>ilovepdf.com</b> > <b>JPG to PDF</b>. Faqat shaxsiy ma\'lumotsiz hujjatlar uchun.</p>' +
    shot("sayt-3-jpg-pdf.jpg", "<b>3-rasm.</b> \"JPG to PDF\" sahifasi. Katta qizil tugma fayl tanlash uchun, o'ng tomondagi belgilar Google Drive va Dropbox'dan olish uchun.")
))

S.append(section(
    "sec-word", "4-Qism", "PDF'dan Word'ga va Word'dan PDF'ga",
    "PDF'ni tahrirlab bo'lmaydi. Matnni o'zgartirish kerak bo'lsa, uni Word'ga o'tkazamiz. Buning uchta yo'li bor: <strong>Word'ning o'zida</strong>, <strong>PDF-XChange Editor</strong> yoki <strong>saytda</strong>.",
    '<h3 style="margin:0.2rem 0 0.4rem">A. Word\'ning o\'zida (internet kerak emas)</h3>' +
    steps(
        "PDF faylga sichqonchaning o'ng tugmasini bosing: <b>Открыть с помощью > Word</b>. Yoki Word'da " + crumb("Файл", "Открыть") + " orqali PDF'ni tanlang.",
        "Word ogohlantiradi: PDF tahrirlanadigan hujjatga aylantiriladi. <b>ОК</b> bosing.",
        "Bir necha soniyadan keyin matn Word'da ochiladi. Endi uni o'zgartirish mumkin."
    ) +
    shot("word-1-pdf-ochish-xabar.jpg", "<b>4-rasm.</b> Word PDF'ni ochishdan oldin ogohlantiradi: natija asl PDF'dan farq qilishi mumkin.") +
    shot("word-2-pdf-natija.jpg", "<b>5-rasm.</b> Natija. Qarang: sarlavhalardagi qalin shrift yo'qolgan, so'zlar tagida qizil chiziq paydo bo'lgan (til \"русский\" deb aniqlangan), hujjat <b>2 bet o'rniga 3 betga</b> chiqdi.") +
    callout("warn", "PDF'dan Word'ga o'tganda ko'rinish <b>to'liq saqlanmaydi</b>: shrift, jadval va betlar soni o'zgarishi mumkin. O'tkazgandan keyin hujjatni <b>tekshirib chiqing</b>, ayniqsa raqamlar va jadvalni.") +
    '<h3 style="margin:1.4rem 0 0.4rem">B. PDF-XChange Editor (kompyuterdagi dastur)</h3>' +
    '<p class="section-desc">PDF-XChange Editor PDF\'ni <b>o\'qish, matn belgilash va izoh qo\'shish</b> uchun. Fayl ustiga ikki marta bosish yoki o\'ng tugma > \"Открыть с помощью\" bilan ochiladi.</p>' +
    shot("pdfx-1-oyna.jpg", "<b>6-rasm.</b> PDF-XChange Editor'da PDF ochilgan. Yuqorida yorliqlar (Home, View, Comment, Convert va boshqalar), \"Select Text\" (matn belgilash), \"Highlight Text\" (rang bilan belgilash), \"Typewriter\" (matn yozish) va \"Sticky Note\" (izoh) asboblari.") +
    table(["Asbob", "Nima uchun"], [
        ["<b>Select Text</b>", "PDF ichidagi matnni belgilab, nusxa olish (matn bor-yo'qligini tekshirish)"],
        ["<b>Highlight Text</b>", "Muhim joyni rang bilan belgilash"],
        ["<b>Typewriter</b>", "PDF ustiga matn yozish (masalan, bo'sh joyni to'ldirish)"],
        ["<b>Sticky Note</b>", "Izoh qoldirish"],
        ["<b>Convert</b> yorlig'i", "PDF'ni boshqa formatga o'tkazish bo'limi"],
    ]) +
    '<h3 style="margin:1.4rem 0 0.4rem">C. Saytlarda (ilovepdf.com, smallpdf.com)</h3>' +
    shots(("sayt-1-pdf-word.jpg", "<b>7-rasm.</b> ilovepdf.com: \"PDF to WORD\". PDF'ni tanlaysiz, sayt Word fayl beradi."),
          ("sayt-4-smallpdf.jpg", "<b>8-rasm.</b> smallpdf.com: \"PDF to Word\". \"Choose files\" tugmasi faylni tanlash uchun; sahifada hisob ochish shart emasligi yozilgan.")) +
    shot("sayt-2-word-pdf.jpg", "<b>9-rasm.</b> ilovepdf.com: \"WORD to PDF\" (teskari yo'nalish).") +
    steps(
        "Saytni oching va qizil (yoki ko'k) tugma orqali faylni tanlang.",
        "Konvertatsiya tugmasini bosing va natijani kuting.",
        "Tayyor faylni yuklab oling va <b>ochib tekshiring</b>."
    ) +
    callout("danger", "<b>Bemor ma'lumoti bor hujjatni (kasallik tarixi, tahlil, F.I.Sh.) onlayn saytga yuklamang.</b> Yuklangan fayl begona serverga ketadi. Bunday hujjatlar uchun faqat Word, \"Print to PDF\" va kompyuterdagi dasturlardan foydalaning. Saytlar ochiq, shaxsiy ma'lumotsiz hujjatlar uchun.") +
    '<h3 style="margin:1.4rem 0 0.4rem">Skanerlangan PDF Word\'ga nega o\'tmaydi</h3>' +
    '<p class="section-desc">Skaner yoki kamera sahifani <b>rasm</b> sifatida saqlaydi. Rasmda harf emas, nuqtalar bor. Matn bor-yo\'qligini <b>Select Text</b> yoki sichqoncha bilan belgilab tekshiring: belgilanmasa, bu rasm. Matnga aylantirish usuli <b>OCR</b> deyiladi (Optical Character Recognition). Adobe Scan buni odatda o\'zi qiladi, boshqa holatda OCR sun\'iy intellekt orqali bajariladi (25-dars).</p>'
))

S.append(section(
    "sec-xato", "5-Qism", "Tez-tez uchraydigan xatolar",
    "Quyidagi holatlarni oldindan biling.",
    table(["Nima bo'ldi", "Sabab", "Nima qilasiz"], [
        ["Skanerlangan sahifa qiyshiq yoki chetlari kesilgan", "Hujjat tekis qo'yilmagan yoki telefon qiyshiq", "Qaytadan oling, Kesish bilan chetlarini to'g'rilang"],
        ["Matn xira va o'qilmaydi", "Soya tushgan yoki yorug'lik kam", "Yorug' joyda, soyasiz oling"],
        ["PDF fayl juda katta", "Ko'p rangli, yuqori sifat", "Word'dan \"Минимальный размер\" yoki oq-qora filtr"],
        ["PDF Word'da rasm bo'lib ochildi", "PDF skanerlangan (matni yo'q)", "OCR kerak (Adobe Scan yoki 25-dars)"],
        ["Word'da jadval siljib ketdi", "PDF'dan o'tishda ko'rinish o'zgargan", "Qo'lda to'g'rilang yoki asl Word faylni toping"],
        ["PDF faylni telefondan topa olmadim", "Papka tanlanmagan", "Ulashish orqali Telegram'ga yuboring, nomini yozing"],
    ])
))

S.append(section(
    "sec-amaliy", "6-Qism", "Amaliy topshiriq",
    "Har bir talaba o'z variantini oladi (4 variant). Fayllar va tarqatma:",
    downloads([
        ("namuna/Namuna_hisobot.docx", "Namuna_hisobot.docx", "Word, 2 bet"),
        ("namuna/Namuna_hisobot.pdf", "Namuna_hisobot.pdf", "PDF, 2 bet"),
        ("tarqatma/20-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
    ]) +
    callout("", "Skanerlash uchun <b>namuna hujjat</b> kerak: masalan, bosilgan Namuna_hisobot yoki o'zingiz yozgan oddiy sahifa. Bemor ma'lumoti bor hujjat skanerlanmaydi.")
))

S.append(section(
    "sec-reja", "7-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "Skaner nima ekanini va telefon bilan skanerlash g'oyasini tushuntiradi", "Telefonda Adobe Scan'ni ochadi (oldindan o'rnatilgan bo'lsin)"],
        ["10-30", "Adobe Scan", "Namuna hujjatni skanerlashni ko'rsatadi", "2 betli hujjatni skanerlab, PDF saqlaydi"],
        ["30-45", "Faylni kompyuterga olish", "Telegram \"Saqlangan xabarlar\" orqali ko'rsatadi", "PDF'ni kompyuterga oladi"],
        ["45-65", "PDF va Word", "Word'da PDF ochish, Word > PDF, PDF-XChange", "Namuna_hisobot bilan bajaradi"],
        ["65-75", "Saytlar va xavfsizlik", "ilovepdf va smallpdf'ni ko'rsatadi, bemor ma'lumoti qoidasi", "Ikki saytni ochib ko'radi (fayl yuklamasdan)"],
        ["75-90", "Variant", "Tarqatma beradi", "Variantni bajaradi"],
    ]) +
    callout("warn", "Darsga oldindan tayyorlaning: kamida har bir talabada <b>Android telefon</b> va Adobe Scan o'rnatilgan bo'lishi kerak. Telefoni yo'q talabalar juft bo'lib ishlaydi. Adobe Scan oynalari bu sahifada skrinshotsiz, qadamlar bilan berilgan: Android ilovasining ko'rinishini o'qituvchi o'z telefon ekranidan ko'rsatadi."),
    teacher=True
))

S.append(section(
    "sec-baho", "8-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Har bir variantda 4 vazifa.",
    table(["Baho", "Shart"], [
        ["5", "4 vazifa to'g'ri, fayl nomi va papka to'g'ri, xavfsizlik savoliga javob to'g'ri"],
        ["4", "3 vazifa to'g'ri, bitta kamchilik"],
        ["3", "2 vazifa bajarilgan"],
        ["2", "PDF yasay olmadi"],
    ]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "Skanerlash nima?", "o": ["Fayldan qog'oz chiqarish", "Qog'oz hujjatni fayl (rasm yoki PDF) qilish", "Internetni tezlashtirish", "Fayllarni arxivlash"], "a": 1,
     "e": "Skanerlash qog'ozdagi hujjatni kompyuter yoki telefonda fayl sifatida saqlaydi."},
    {"q": "Telefonda hujjat skanerlash uchun qaysi ilova ishlatiladi?", "o": ["Adobe Scan", "WinRAR", "Notepad", "Paint"], "a": 0,
     "e": "Adobe Scan telefon kamerasi bilan hujjatni PDF qiladi."},
    {"q": "Yaxshi skan uchun hujjat qanday qo'yiladi?", "o": ["Burchakda, qiyshiq", "Tekis va yorug' joyga, soyasiz", "Qorong'i xonada", "Qo'lda ushlab, silkitib"], "a": 1,
     "e": "Tekis, yorug' va soyasiz hujjat aniq chiqadi."},
    {"q": "Ko'p betli hujjat Adobe Scan'da qanday bitta PDF qilinadi?", "o": ["Har betni alohida saqlab", "Betlarni ketma-ket suratga olib, bitta PDF saqlab", "Faqat birinchi betni olib", "Bo'lmaydi"], "a": 1,
     "e": "Keyingi betni qo'shib, hammasi bitta PDF bo'ladi."},
    {"q": "Word hujjatidan PDF yasashning to'g'ri yo'li qaysi?", "o": ["Файл > Экспорт > Создать документ PDF/XPS", "Файл > Закрыть", "Вид > Масштаб", "Рецензирование > Правописание"], "a": 0,
     "e": "Экспорт bo'limi PDF yasash uchun mo'ljallangan."},
    {"q": "PDF'ni Word'da ochganda nima bo'lishi mumkin?", "o": ["Hech narsa o'zgarmaydi", "Shrift, jadval va betlar soni o'zgarishi mumkin", "Fayl o'chadi", "Kompyuter o'chadi"], "a": 1,
     "e": "Word PDF'ni qayta tuzadi, shuning uchun ko'rinish aynan bir xil bo'lmaydi."},
    {"q": "PDF'da matn bor-yo'qligini qanday tekshirasiz?", "o": ["Fayl nomiga qarab", "Matnni sichqoncha bilan belgilab ko'rib", "Fayl hajmiga qarab", "Printerda chiqarib"], "a": 1,
     "e": "Belgilanmasa, bu rasm: matnni tanib olish (OCR) kerak."},
    {"q": "PDF-XChange Editor'da matnni rang bilan belgilash asbobi?", "o": ["Highlight Text", "Stamp", "Sign Document", "Snapshot"], "a": 0,
     "e": "Highlight Text muhim joyni rang bilan belgilaydi."},
    {"q": "Bemor tahlili yozilgan hujjatni onlayn saytda PDF'dan Word'ga o'tkazish mumkinmi?", "o": ["Ha, tezroq bo'ladi", "Yo'q: begona serverga ketadi, faqat kompyuterdagi dasturlar", "Faqat kechasi", "Faqat Smallpdf'da"], "a": 1,
     "e": "Bemor ma'lumoti begona serverga yuklanmaydi. Word'ning o'zi yetarli."},
    {"q": "Skanerlangan PDF'ni telefondan kompyuterga qaysi yo'l bilan oson olamiz?", "o": ["Telegram \"Saqlangan xabarlar\" orqali", "Printerdan chiqarib", "Qayta yozib", "Qulf bilan"], "a": 0,
     "e": "O'zingizga yuborib, kompyuterdagi Telegram'dan yuklab olasiz."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-skaner", "1. Skaner", False), ("sec-adobe", "2. Adobe Scan", False), ("sec-pdf", "3. PDF yasash", False),
         ("sec-word", "4. PDF va Word", False), ("sec-xato", "5. Xatolar", False), ("sec-amaliy", "6. Amaliy ish", False),
         ("sec-reja", "7. Dars rejasi", True), ("sec-baho", "8. Baholash", True)]

PAGE = {
    "n": 20, "title": "Skanerlash va PDF hujjatlar", "short": "Skanerlash va PDF",
    "cover": "Skanerlash va<br>PDF hujjatlar",
    "badge": "20-Dars • Adobe Scan, PDF, Word",
    "hero_title": "<span>Skanerlash</span> (Adobe Scan) va PDF hujjatlar",
    "hero_desc": "Telefondagi <strong>Adobe Scan</strong> bilan qog'oz hujjatni PDF qilamiz, PDF'ni Word'ga va Word'ni PDF'ga o'tkazamiz (Word, PDF-XChange, ilovepdf, Smallpdf). <strong>Muhim:</strong> bemor ma'lumoti bor hujjatni skanerlamaymiz va onlayn saytga yuklamaymiz.",
    "desc": "Adobe Scan bilan skanerlash, PDF yaratish, PDF'dan Word'ga va Word'dan PDF'ga o'tkazish, PDF-XChange, ilovepdf, Smallpdf, OCR tushunchasi, xavfsizlik.",
    "color": "#34d399", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "9-Qism",
}

VARIANTS = [
    {"intro": "Fayl: Namuna_hisobot.docx. Hamma amal kompyuterda bajariladi.",
     "tasks": ["Word'da faylni oching va <b>Файл > Экспорт</b> orqali PDF yasang: <b>Familiya_20_1.pdf</b>.",
               "Saqlashda <b>\"Минимальный размер\"</b> ni tanlang. Fayl hajmini yozing.",
               "Shu faylni <b>\"Стандартная\"</b> bilan qayta saqlang (Familiya_20_1b.pdf). Qaysi biri kichik?",
               "Fayl nomi nega \"Hujjat1\" bo'lmasligi kerak?"],
     "answers": ["Minimal hajm:", "Standart hajm:"]},
    {"intro": "Fayl: Namuna_hisobot.pdf. Uni Word'da ochasiz.",
     "tasks": ["PDF'ni Word'da oching va ogohlantirishda <b>ОК</b> bosing.",
               "Hujjat nechta betga chiqdi? Asl PDF nechta bet edi?",
               "Qaysi joylar o'zgargan (shrift, qalin, tagiga chizilgan qizil chiziq)? Ikkitasini yozing.",
               "Hujjatni <b>Familiya_20_2.docx</b> nomi bilan saqlang."],
     "answers": ["Word'da betlar soni:", "O'zgargan joylar:"]},
    {"intro": "Ish brauzerda, faqat ko'rish uchun. Hech qanday fayl yuklamaysiz.",
     "tasks": ["Brauzerda <b>ilovepdf.com</b> ning \"PDF to WORD\" sahifasini oching.",
               "<b>smallpdf.com</b> ning \"PDF to Word\" sahifasini oching.",
               "Ikkala sahifada faylni tanlash tugmasining yozuvini va rangini yozing.",
               "Bemor tahlili bo'lsa, bu saytlardan foydalanish mumkinmi? Nega?"],
     "answers": ["ilovepdf tugmasi:", "smallpdf tugmasi:"]},
    {"intro": "Dastur: telefonda Adobe Scan. Faqat namuna hujjat.",
     "tasks": ["Telefonda Adobe Scan'ni oching va 2 betli <b>namuna hujjatni</b> skanerlang (shaxsiy ma'lumotsiz).",
               "Ikkala betni bitta PDF qilib saqlang: <b>Familiya_20_4.pdf</b>.",
               "PDF'ni Telegram'dagi <b>\"Saqlangan xabarlar\"</b> orqali kompyuterga oling.",
               "PDF-XChange Editor'da oching va matnni <b>Select Text</b> bilan belgilab ko'ring: matn bormi?"],
     "answers": ["PDF betlar soni:", "Matn belgilandimi:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "20-dars - variantlar (talabaga).pdf", "20", "Skanerlash va PDF", VARIANTS)
    print("tayyor")
