# -*- coding: utf-8 -*-
"""19-dars: hujjatlarni printerdan chop etish (Word, Excel, PDF). dars.html va tarqatma PDF yaratadi."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (I_CHECK, I_CLOCK, build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402
from panel import (EXCEL, EXCEL_SITUATIONS, EXCEL_SIZE, SITUATIONS, WORD, WORD_SIZE, widget)  # noqa: E402

ICON = '<polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>'

S = []

S.append(section(
    "sec-umumiy", "1-Qism", "Chop etishdan oldin: to'rtta tekshiruv",
    "Qog'oz qimmat, hujjat esa ko'pincha bir marta chiqadi. Shuning uchun <strong>Print</strong> tugmasini bosishdan oldin ekrandagi ko'rinishni ko'rib oling.",
    table(["Tekshiruv", "Nimaga qaraysiz", "Qayerdan ko'rinadi"], [
        ["1. Printer", "To'g'ri printer tanlanganmi, holati \"Готово\" yoki \"Не подключен\"mi", "Chop etish oynasi, \"Принтер\" bo'limi"],
        ["2. Sahifalar soni", "Hujjat nechta betga chiqadi: 2 bet o'rniga 3 bet chiqib ketmaganmi", "Pastda \"из 2\" yozuvi"],
        ["3. Ko'rinish", "Jadval o'ngdan kesilmaganmi, matn butunmi", "O'ngdagi katta ko'rinish oynasi"],
        ["4. Nusxa va oraliq", "Nechta nusxa kerak, hamma betmi yoki bittasimi", "\"Копии\" va \"Страницы\" maydonlari"],
    ]) +
    '<p class="section-desc" style="margin-top:1rem;">Chop etish oynasi Word, Excel, PDF, PowerPoint va brauzerda <strong>bir xil tugma</strong> bilan ochiladi:</p>' +
    '<div class="op-card" style="margin-top:0.6rem"><div class="op-row"><span class="op-label">Tugma</span><span>' + kc("Ctrl + P") +
    ' &nbsp;yoki&nbsp; ' + crumb("Файл", "Печать") + '</span></div></div>' +
    callout("warn", "Bizning printer <b>Canon MF4400</b>. Kompyuter unga USB orqali ulanadi. Printer o'chiq bo'lsa, oynada <b>\"Не подключен\"</b> yozuvi chiqadi. Bu holda <b>Печать</b> tugmasi ishlamaydi: avval USB kabelni va quvvatni tekshiring.")
))

S.append(section(
    "sec-panel", "2-Qism", "Chop etish paneli: har bir tugma nima qiladi",
    "Quyida Word'ning chop etish paneli. <strong>Tugmani bosing</strong>: nima qilishi, hayotiy misollar va maslahat chiqadi. Excel, PowerPoint va PDF dasturlarida ham panel shunga o'xshash.",
    widget("word", "images/panel-pechat.png", WORD_SIZE, WORD, "Word chop etish paneli") +
    '<h3 style="margin:1.4rem 0 0.4rem">Vaziyatga qarab qaysi sozlama</h3>' +
    table(["Vaziyat", "Nimalarni tanlaysiz"], SITUATIONS) +
    callout("good", "Bosishdan oldin <b>yuqoridan pastga</b> bir marta ko'z yugurtiring: printer, nusxa, betlar, yo'nalish, o'lcham, maydon, bir varaqdagi bet soni. Shu odat ko'p qog'oz va vaqtni tejaydi.")
))

S.append(section(
    "sec-word", "3-Qism", "Word hujjatini chop etish",
    "Namuna fayl: <strong>Namuna_hisobot.docx</strong> (2 betli hisobot). Quyidagi rasmlar haqiqiy Word oynasidan olingan.",
    steps(
        "Hujjatni oching va " + kc("Ctrl + P") + " bosing. Chap tomonda sozlamalar, o'ngda hujjatning ko'rinishi turadi.",
        "<b>Принтер</b> ro'yxatidan kerakli printerni tanlang. Biz Canon MF4400 dan foydalanamiz.",
        "<b>Копии</b> maydoniga nusxa sonini yozing. Masalan, 3 ta talabaga 3 nusxa kerak bo'lsa, <b>3</b>.",
        "Qaysi betlar chiqishini tanlang (pastda tushuntirilgan).",
        "O'ng tarafdagi ko'rinishni tekshiring, keyin <b>Печать</b> tugmasini bosing."
    ) +
    shot("word-1-pechat.jpg", "<b>1-rasm.</b> Word'da chop etish oynasi. Chapda printer va sozlamalar, o'ngda 2 betning ko'rinishi, pastda \"из 2\".") +
    shot("word-2-printer-royxati.jpg", "<b>2-rasm.</b> Printerlar ro'yxati. \"Microsoft Print to PDF\" haqiqiy printer emas: u hujjatdan PDF fayl yasaydi.") +
    '<h3 style="margin:1.4rem 0 0.4rem">Qaysi betlarni chiqarish</h3>' +
    shot("word-3-sahifalar.jpg", "<b>3-rasm.</b> \"Напечатать все страницы\" ro'yxati: hammasi, joriy bet, yoki \"Настраиваемая печать\" (o'zingiz yozasiz).") +
    table(["\"Страницы\" maydoniga yozing", "Nima chiqadi"], [
        ["<b>2</b>", "faqat 2-bet"], ["<b>1-3</b>", "1, 2 va 3-betlar"], ["<b>1,3,5</b>", "faqat 1, 3 va 5-betlar"], ["<b>2-</b>", "2-betdan oxirigacha"]
    ]) +
    '<h3 style="margin:1.4rem 0 0.4rem">Qog\'ozning ikki tomoniga</h3>' +
    shot("word-4-ikki-tomonlama.jpg", "<b>4-rasm.</b> Bizning printerda ikki tomonlama chop etish o'zi ishlamaydi: \"Печать вручную на обеих сторонах\" tanlansa, Word bir tomonini chiqarib, qog'ozni o'zingiz teskari solishni so'raydi.") +
    callout("good", "Qog'oz tejash uchun: uzun hujjatni ikki tomonga chiqaring. Rasmiy ariza yoki bemor kartasi esa <b>bir tomonga</b> chiqariladi.")
))

S.append(section(
    "sec-excel", "4-Qism", "Excel jadvalini chop etish",
    "Excel'da eng ko'p uchraydigan muammo: jadval qog'ozga <strong>sig'maydi</strong> va o'ng ustunlari boshqa betga o'tib ketadi. Namuna fayl: <strong>Namuna_jadval.xlsx</strong> (10 ustun, 40 qator).",
    shot("excel-1-jadval.jpg", "<b>5-rasm.</b> Ekranda jadval chiroyli ko'rinadi: 10 ustun, 40 qator.") +
    shot("excel-2-pechat-2-bet.jpg", "<b>6-rasm.</b> Ctrl + P bosganda ko'rinadi: jadval o'ngdan kesilgan (\"Izoh\" va boshqa ustunlar yo'q) va hujjat <b>2 betga</b> bo'lingan (\"из 2\"). Bunday varaq tayyor emas.") +
    steps(
        "Ctrl + P bosing va pastdagi <b>Масштабирование</b> (\"Без масштабирования\") ro'yxatini oching.",
        "<b>Вписать все столбцы на одну страницу</b> ni tanlang. Excel jadvalni qog'oz eniga moslab kichraytiradi.",
        "Ko'rinishni tekshiring: pastda \"из 1\" bo'lishi kerak. Keyin Печать."
    ) +
    shot("excel-3-masshtab.jpg", "<b>7-rasm.</b> Masshtab ro'yxati: bitta betga sig'dirish, faqat ustunlarni sig'dirish, faqat qatorlarni sig'dirish.") +
    shot("excel-4-1-bet.jpg", "<b>8-rasm.</b> Natija: barcha 10 ustun bitta betda, pastda \"из 1\".") +
    table(["Variant", "Qachon ishlatiladi"], [
        ["Вписать лист на одну страницу", "Jadval kichik: bitta varaqqa hammasi sig'sin"],
        ["<b>Вписать все столбцы на одну страницу</b>", "Jadval uzun, lekin eni qog'ozga sig'masin (ko'pincha shu)"],
        ["Вписать все строки на одну страницу", "Juda kam ishlatiladi: qatorlar kam, ustunlar ko'p bo'lsa"],
    ]) +
    callout("", "Jadval juda keng bo'lsa, avval <b>Альбомная ориентация</b> (varaq yotiq) ni tanlang, keyin masshtabni sozlang. Jadval ko'p betga chiqsa, sarlavha har betda takrorlanishi uchun: " +
            crumb("Разметка страницы", "Печатать заголовки")) +
    '<h3 style="margin:1.6rem 0 0.4rem">Excel chop etish paneli: har bir tugma nima qiladi</h3>' +
    "<p class=\"section-desc\">Excel paneli Word'nikiga o'xshaydi, lekin unda <b>masshtab</b>, \"Страницы\" (dan - gacha) va \"Напечатать активные листы\" kabi Excel uchun xos tugmalar bor. Tugmani bosing.</p>" +
    widget("excel", "images/panel-excel.png", EXCEL_SIZE, EXCEL, "Excel chop etish paneli", css=False) +
    "<h3 style=\"margin:1.4rem 0 0.4rem\">Excel'da vaziyatga qarab qaysi sozlama</h3>" +
    table(["Vaziyat", "Nimalarni tanlaysiz"], EXCEL_SITUATIONS)
))

S.append(section(
    "sec-pdf", "5-Qism", "PDF yasash va PDF'ni chop etish",
    "PDF fayl telefon, kompyuter va printerda <strong>bir xil</strong> ko'rinadi. Shuning uchun tayyor hujjat odatda PDF qilib yuboriladi.",
    "<h3 style=\"margin:0.2rem 0 0.4rem\">A. Word'dan PDF yasash (qog'ozsiz chop etish)</h3>" +
    steps(
        "Word'da " + kc("Ctrl + P") + " bosing.",
        "Printer ro'yxatidan <b>Microsoft Print to PDF</b> ni tanlang.",
        "<b>Печать</b> tugmasini bosing. Printer o'rniga fayl saqlash oynasi ochiladi.",
        "Papkani va fayl nomini yozing, <b>Сохранить</b> bosing. PDF tayyor."
    ) +
    shots(("word-5-pdf-printer.jpg", "<b>9-rasm.</b> Printer \"Microsoft Print to PDF\" tanlangan, holati \"Готово\"."),
          ("word-6-pdf-saqlash.jpg", "<b>10-rasm.</b> Printer o'rniga fayl saqlash oynasi ochildi. Papkani tanlab, nom yozing.")) +
    callout("good", "Fayl nomiga familiya va dars raqamini qo'shing: <b>Aliyev_19_hisobot.pdf</b>. \"Hujjat1.pdf\" ni ertasiga topa olmaysiz.") +
    '<h3 style="margin:1.4rem 0 0.4rem">B. Tayyor PDF\'ni chop etish</h3>' +
    '<p class="section-desc">PDF fayl <b>PDF-XChange Editor</b> dasturida ochiladi. Chop etish yana ' + kc("Ctrl + P") + '. Bu dasturda masshtab sozlamasiga alohida e\'tibor bering.</p>' +
    shots(("pdf-1-pechat.jpg", "<b>11-rasm.</b> PDF-XChange Editor'da chop etish oynasi. \"Fit to Printer Margins\" tanlangan: bet qog'oz o'lchamiga moslanadi."),
          ("pdf-2-masshtab.jpg", "<b>12-rasm.</b> Masshtab turlari. \"Multiple Pages per Sheet\" bir varaqqa bir necha betni joylaydi.")) +
    table(["Sozlama", "Nima qiladi", "Qachon kerak"], [
        ["<b>Fit to Printer Margins</b>", "Betni qog'ozga moslaydi", "Odatdagi hujjat uchun (tavsiya)"],
        ["Multiple Pages per Sheet", "Bitta varaqqa 2 yoki 4 betni joylaydi", "Qog'oz tejash, qoralama"],
        ["None / Actual size", "Hech narsa o'zgarmaydi", "Rasmiy blank, o'lchami muhim hujjat"],
    ]) +
    "<h3 style=\"margin:1.4rem 0 0.4rem\">C. PDF'ni Chrome'dan chop etish</h3>" +
    "<p class=\"section-desc\">PDF-XChange o'rnatilmagan kompyuterda PDF fayl <b>Google Chrome</b>'da ham chop etiladi: faylni brauzer oynasiga sudrab tashlang yoki PDF faylni sichqonchaning o'ng tugmasi bilan bosib <b>Открыть с помощью > Chrome</b> ni tanlang.</p>" +
    shot("chrome-pdf-1.jpg", "<b>13-rasm.</b> Chrome'da ochilgan PDF. Yuqorida varaq raqami (1 / 2), kattalashtirish, o'ng tomonda <b>yuklab olish</b> va <b>chop etish</b> (printer belgisi) tugmalari. Chap tomonda betlarning kichik ko'rinishi.") +
    steps(
        "PDF'ni Chrome'da oching.",
        "Printer belgisini bosing yoki " + kc("Ctrl + P") + " tugmasini bosing: chop etish oynasi ochiladi.",
        "<b>Принтер</b> ro'yxatidan printerni tanlang (qog'ozsiz PDF uchun \"Сохранить как PDF\").",
        "<b>Страницы</b> bo'limida kerakli betlarni va nusxa sonini tanlang, keyin <b>Печать</b> (yoki <b>Сохранить</b>) ni bosing."
    ) +
    callout("", "Chrome'ning chop etish oynasida o'ng tomonda hujjatning ko'rinishi turadi, chapda printer, betlar, nusxa va yo'nalish sozlamalari bor: bu oyna Word'dagidan ko'rinishi bilan farq qiladi, lekin vazifasi bir xil (shu dars 1-qismidagi to'rt tekshiruv).") +
    callout("warn", "Bir varaqqa 2 bet joylanganda matn <b>kichik</b> bo'ladi, shuning uchun bunday varaq ariza yoki bemor ma'lumoti uchun yaramaydi. Oldingi odam o'zgartirgan sozlama saqlanib qolishi mumkin: har gal oynani tekshiring.")
))

S.append(section(
    "sec-xato", "6-Qism", "Tez-tez uchraydigan xatolar",
    "Quyidagi holatlarda varaqni chiqarishdan oldin to'xtang.",
    table(["Nima bo'ldi", "Sabab", "Nima qilasiz"], [
        ["Chop etish tugmasi bosiladi, lekin hech narsa chiqmaydi", "Printer \"Не подключен\" yoki o'chiq", "USB kabel va quvvatni tekshiring, keyin qayta urining"],
        ["Hujjat 1 bet o'rniga 2 betga chiqdi", "Oxirgi qator yoki jadval ikkinchi betga o'tib ketgan", "Maydonlarni kichraytiring yoki ortiqcha bo'sh qatorni o'chiring"],
        ["Jadval o'ngdan kesilgan", "Jadval qog'ozdan keng", "Альбомная ориентация yoki \"Вписать все столбцы\""],
        ["10 nusxa o'rniga 1 ta chiqdi (yoki teskarisi)", "\"Копии\" maydoni tekshirilmagan", "Bosishdan oldin \"Копии\" ga qarang"],
        ["Hamma bet chiqdi, kerak edi 1-bet", "\"Страницы\" bo'sh qolgan", "Maydonga kerakli bet raqamini yozing"],
        ["PDF faylni topa olmadim", "Saqlash papkasi tekshirilmagan", "Saqlashda papkani o'zingiz tanlang, nomini yozing"],
    ])
))

S.append(section(
    "sec-amaliy", "7-Qism", "Amaliy topshiriq",
    "Har bir talaba o'z variantini oladi (4 variant). Quyida fayllar va tarqatma.",
    downloads([
        ("namuna/Namuna_hisobot.docx", "Namuna_hisobot.docx", "Word, 2 bet"),
        ("namuna/Namuna_jadval.xlsx", "Namuna_jadval.xlsx", "Excel, 10 ustun"),
        ("namuna/Namuna_hisobot.pdf", "Namuna_hisobot.pdf", "PDF, 2 bet"),
        ("tarqatma/19-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
    ]) +
    callout("", "Amaliy ishda <b>haqiqiy printerga chiqarmaysiz</b>: printer sifatida \"Microsoft Print to PDF\" tanlanadi, natija PDF fayl bo'ladi va o'qituvchiga ko'rsatiladi."),
    last=False
))

S.append(section(
    "sec-reja", "8-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol o'zi takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "Ctrl + P ni ko'rsatadi, to'rtta tekshiruvni aytadi", "Word'da namunani ochib, oynani ko'radi"],
        ["10-30", "Word", "Printer, nusxa, bet oralig'ini tushuntiradi", "\"Страницы\" maydoniga 2, 1-2 yozib ko'radi"],
        ["30-50", "Excel", "Jadval kesilishini ko'rsatadi", "Masshtabni o'zgartirib, \"из 1\" chiqishini ko'radi"],
        ["50-70", "PDF", "Print to PDF va PDF-XChange'ni ko'rsatadi", "Fayl yasaydi va nomlaydi"],
        ["70-90", "Variant", "Tarqatmani beradi, tekshiradi", "Variantni bajaradi, natijani ko'rsatadi"],
    ]) +
    callout("warn", "Dars oldidan printer ulanganini va Namuna fayllar talabalar kompyuteriga nusxalanganini tekshiring. Printer ulanmagan bo'lsa ham dars to'liq o'tadi: hamma amal ko'rinish oynasida va PDF orqali bajariladi."),
    teacher=True
))

S.append(section(
    "sec-baho", "9-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Har bir variantda 5 ta vazifa. Baho shu bo'yicha qo'yiladi.",
    table(["Baho", "Shart"], [
        ["5", "5 ta vazifa to'liq, PDF fayllar to'g'ri nom bilan saqlangan, savollarga javob to'g'ri"],
        ["4", "4 ta vazifa to'g'ri, bitta kamchilik (masalan, fayl nomi noto'g'ri)"],
        ["3", "3 ta vazifa bajarilgan, qolgani yordam bilan"],
        ["2", "Ko'rinish oynasi bilan mustaqil ishlay olmadi"],
    ]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "Word, Excel va PDF'da chop etish oynasini qaysi tugma ochadi?", "o": ["Ctrl + S", "Ctrl + P", "Ctrl + O", "Alt + F4"], "a": 1,
     "e": "Ctrl + P (Print). Bu tugma deyarli hamma dasturda bir xil ishlaydi."},
    {"q": "Chop etish oynasida pastda \"из 2\" yozuvi nimani bildiradi?", "o": ["Hujjat 2 betga chiqadi", "2 nusxa chiqadi", "Printer 2 ta", "Masshtab 2 barobar"], "a": 0,
     "e": "\"из 2\" hujjat jami 2 betdan iboratligini ko'rsatadi."},
    {"q": "Faqat 3-betni chiqarish uchun \"Страницы\" maydoniga nima yoziladi?", "o": ["1-3", "3-", "3", "3,3"], "a": 2,
     "e": "Faqat bitta bet kerak bo'lsa, shu bet raqami yoziladi: 3."},
    {"q": "\"1,3,5\" yozilsa, qaysi betlar chiqadi?", "o": ["1-5 betlar", "Faqat 1, 3 va 5-betlar", "Faqat 1 va 5-betlar", "Hamma betlar"], "a": 1,
     "e": "Vergul alohida betlarni ajratadi, tire esa oraliqni bildiradi."},
    {"q": "Excel'da jadvalning o'ng ustunlari boshqa betga o'tib ketdi. Eng tez yechim qaysi?", "o": ["Ustunlarni o'chirish", "Shriftni 2 barobar kattalashtirish", "\"Вписать все столбцы на одну страницу\" ni tanlash", "Hujjatni qayta yozish"], "a": 2,
     "e": "Bu variant jadvalni qog'oz eniga moslab kichraytiradi, ustunlar bitta betda qoladi."},
    {"q": "\"Microsoft Print to PDF\" nima?", "o": ["Haqiqiy printer", "Hujjatdan PDF fayl yasovchi virtual printer", "Skaner dasturi", "Antivirus"], "a": 1,
     "e": "U qog'ozga chiqarmaydi: hujjatni PDF fayl qilib saqlaydi."},
    {"q": "Printer oynasida \"Не подключен\" yozuvi chiqdi. Birinchi nima qilasiz?", "o": ["Kompyuterni o'chirasiz", "USB kabel va printer quvvatini tekshirasiz", "Hujjatni o'chirasiz", "Word'ni qayta o'rnatasiz"], "a": 1,
     "e": "Ko'pincha kabel chiqib ketgan yoki printer o'chiq bo'ladi."},
    {"q": "Bir varaqqa 2 bet joylash qaysi hujjat uchun mos EMAS?", "o": ["Qoralama", "Rasmiy ariza", "O'zingizga konspekt", "Ichki eslatma"], "a": 1,
     "e": "Matn kichik bo'ladi. Rasmiy hujjat odatiy o'lchamda chiqariladi."},
    {"q": "Printerga yuborishdan oldin nimani tekshirish kerak?", "o": ["Faqat fayl nomini", "Printer, nusxa soni, bet oralig'i va ko'rinishni", "Faqat rangni", "Hech narsani"], "a": 1,
     "e": "To'rtta tekshiruv: printer, sahifalar soni, ko'rinish, nusxa va oraliq."},
    {"q": "PDF fayl nomi uchun qaysi biri eng yaxshi?", "o": ["Hujjat1.pdf", "yangi.pdf", "Aliyev_19_hisobot.pdf", "1.pdf"], "a": 2,
     "e": "Familiya, dars raqami va mazmun ko'rsatilgan nomni keyin oson topasiz."},
]

# tuzatish: ba'zi savollarda ro'yxat to'g'ri ko'rinishda bo'lishi uchun tekshiruv
for q in QUIZ:
    assert isinstance(q["o"], list) and 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-umumiy", "1. Tekshiruvlar", False), ("sec-panel", "2. Tugmalar", False), ("sec-word", "3. Word", False),
         ("sec-excel", "4. Excel", False), ("sec-pdf", "5. PDF", False), ("sec-xato", "6. Xatolar", False),
         ("sec-amaliy", "7. Amaliy ish", False), ("sec-reja", "8. Dars rejasi", True), ("sec-baho", "9. Baholash", True)]

PAGE = {
    "n": 19, "title": "Hujjatlarni printerdan chop etish", "short": "Chop etish",
    "cover": "Hujjatlarni printerdan<br>chop etish",
    "badge": "19-Dars • Word, Excel, PDF",
    "hero_title": "<span>Hujjatni</span> printerdan chop etish: Word, Excel, PDF",
    "hero_desc": "Chop etish oynasi hamma dasturda bir xil: <strong>Ctrl + P</strong>. Dars davomida printer va nusxa sonini tanlaysiz, kerakli betlarni ajratasiz, Excel jadvalini bitta betga sig'dirasiz va hujjatdan PDF fayl yasaysiz. Hamma rasm haqiqiy dasturdan olingan.",
    "desc": "Word, Excel va PDF hujjatlarni printerdan chop etish, bet oralig'i, nusxa soni, Excel jadvalini bitta betga sig'dirish, Microsoft Print to PDF.",
    "color": "#38bdf8", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "10-Qism",
}

VARIANTS = [
    {"intro": "Fayllar: Namuna_hisobot.docx va Namuna_jadval.xlsx. Printer sifatida Microsoft Print to PDF.",
     "tasks": ["Word hujjatini oching, Ctrl + P bosing, \"Страницы\" maydoniga <b>1</b> yozing va PDF qiling: <b>Familiya_19_1_word.pdf</b>.",
               "Excel jadvalida \"Вписать все столбцы на одну страницу\" ni tanlang va PDF qiling: <b>Familiya_19_1_excel.pdf</b>.",
               "Excel'da masshtabdan oldin hujjat nechta bet edi? Keyin-chi?",
               "Namuna_hisobot.pdf ni PDF-XChange Editor'da oching va chop etish oynasini ko'rsating (Print bosilmaydi)."],
     "answers": ["Masshtabdan oldin:", "Masshtabdan keyin:"]},
    {"intro": "Fayllar: Namuna_hisobot.docx va Namuna_jadval.xlsx. Printer: Microsoft Print to PDF.",
     "tasks": ["Word hujjatidan faqat <b>2-betni</b> PDF qiling: <b>Familiya_19_2_word.pdf</b>.",
               "Excel'da <b>Альбомная ориентация</b> ni tanlang, keyin \"Вписать все столбцы на одну страницу\". PDF: <b>Familiya_19_2_excel.pdf</b>.",
               "Albom ko'rinishida jadvalning shrifti kattaroq chiqdimi? Nega?",
               "\"Страницы\" maydoniga <b>1-2</b> yozsangiz nechta bet chiqadi?"],
     "answers": ["Shrift kattaroqmi:", "1-2 yozilsa betlar soni:"]},
    {"intro": "Fayllar: Namuna_hisobot.docx va Namuna_jadval.xlsx. Printer: Microsoft Print to PDF.",
     "tasks": ["Word'da <b>Копии</b> maydoniga 3 yozing. Ko'rinish oynasida nusxa soni o'zgardimi? Tekshiring.",
               "\"Печать вручную на обеих сторонах\" parametrini tanlab, qanday tushuntirish chiqishini o'qing.",
               "Word hujjatini <b>Narrow</b> (\"Узкие\") maydonlar bilan ko'ring: bet soni o'zgardimi?",
               "Hujjatni PDF qiling: <b>Familiya_19_3.pdf</b>."],
     "answers": ["Ikki tomonlama chop etishda siz nima qilasiz:", "Узкие maydonlarda bet soni:"]},
    {"intro": "Fayllar: Namuna_hisobot.pdf (PDF-XChange Editor'da oching). Printer: Microsoft Print to PDF.",
     "tasks": ["Namuna_hisobot.pdf ni oching, Ctrl + P bosing.",
               "Masshtab turini <b>Fit to Printer Margins</b> qiling va PDF qiling: <b>Familiya_19_4_a.pdf</b>.",
               "Endi masshtabni <b>Multiple Pages per Sheet</b> (2 bet) qilib PDF qiling: <b>Familiya_19_4_b.pdf</b>.",
               "Ikkala faylni solishtiring: qaysi birida matn kichikroq?"],
     "answers": ["Kichik matnli fayl:", "Nega bu usul rasmiy hujjat uchun yaramaydi:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "19-dars - variantlar (talabaga).pdf", "19", "Hujjatlarni chop etish", VARIANTS)
    print("tayyor")
