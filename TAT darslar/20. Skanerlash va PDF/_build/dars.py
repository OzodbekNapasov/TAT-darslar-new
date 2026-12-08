# -*- coding: utf-8 -*-
"""20-dars: skanerlash, PDF yasash, PDF <-> Word. dars.html va tarqatma PDF yaratadi."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402

ICON = '<path d="M3 12h18"/><path d="M5 12V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v4"/><rect x="3" y="12" width="18" height="6" rx="1"/><line x1="7" y1="15" x2="7.01" y2="15"/>'

S = []

S.append(section(
    "sec-skaner", "1-Qism", "Skaner nima va u printerdan nimasi bilan farq qiladi",
    "Printer kompyuterdagi hujjatni <strong>qog'ozga chiqaradi</strong>. Skaner esa teskarisini qiladi: qog'ozdagi hujjatni <strong>rasm yoki PDF fayl</strong> qilib kompyuterga kiritadi.",
    table(["Qurilma", "Nima qiladi", "Misol"], [
        ["Printer", "Fayl > qog'oz", "Hisobotni chiqarish"],
        ["Skaner", "Qog'oz > fayl", "Imzolangan arizani PDF qilish"],
        ["Ko'p funksiyali qurilma (MFU)", "Printer + skaner + nusxa ko'chirish bitta qurilmada", "Canon MF4400: bizdagi qurilma"],
    ]) +
    callout("", "Skanerlangan hujjat <b>rasm</b> bo'ladi, matn emas. Ya'ni uni Word'ga o'tkazganda ham harflar o'zi chiqmaydi: avval matnni <b>taniy olish</b> (OCR) kerak. Bu haqida 4-qismda gaplashamiz.")
))

S.append(section(
    "sec-win", "2-Qism", "Windows'da skanerlash: \"Факсы и сканирование\"",
    "Windows'da skanerlash dasturi bor: <strong>Факсы и сканирование Windows</strong>. U boshlash menyusida shu nom bilan topiladi. Quyidagi oynalar haqiqiy kompyuterdan olingan.",
    shot("scan-1-oyna.jpg", "<b>1-rasm.</b> Dasturning \"Сканировать\" bo'limi. Yuqorida <b>Новое сканирование</b> tugmasi, pastda skanerlangan fayllar ro'yxati (papka Documents).") +
    steps(
        "Qog'ozni skanerga <b>yuzi bilan pastga</b> qo'ying va qopqoqni yoping.",
        "Dasturni oching, <b>Сканировать</b> bo'limiga o'ting va <b>Новое сканирование</b> tugmasini bosing.",
        "Sozlamalarni tanlang (pastdagi jadval): rang, fayl turi, aniqlik (DPI).",
        "<b>Просмотр</b> bosing: qog'ozning kichik nusxasi chiqadi, qiyshiq yoki kesilgan joyni tekshiring.",
        "Hammasi joyida bo'lsa, <b>Сканировать</b> tugmasini bosing. Fayl <b>Documents</b> papkasiga tushadi."
    ) +
    table(["Sozlama", "Tanlov", "Qachon"], [
        ["<b>Rang</b>", "Цветное / Оттенки серого / Черно-белое", "Matnli hujjat: oq-qora yoki kulrang (fayl kichik). Muhr va rangli rasm: rangli"],
        ["<b>Aniqlik (DPI)</b>", "150, 200, 300, 600", "Oddiy hujjat uchun <b>200-300</b>. 600 fayl hajmini juda oshiradi"],
        ["<b>Fayl turi</b>", "PDF, JPG, PNG", "Ko'p betli hujjat: PDF. Bitta rasm yoki muhr: JPG"],
    ]) +
    '<h3 style="margin:1.4rem 0 0.4rem">Skaner ulanmagan bo\'lsa</h3>' +
    shot("scan-2-topilmadi.jpg", "<b>2-rasm.</b> Skaner ulanmagan yoki o'chiq bo'lsa, \"Сканеры не обнаружены\" xabari chiqadi. Bizning Canon MF4400 ham ulanmaganda aynan shu xabarni beradi.") +
    steps(
        "USB kabel kompyuterga va qurilmaga <b>mahkam</b> ulanganini tekshiring.",
        "Qurilma <b>yoqilganini</b> (quvvat tugmasi) tekshiring.",
        "Dasturni yopib, qayta oching va <b>Новое сканирование</b> ni yana bosing."
    )
))

S.append(section(
    "sec-pdf", "3-Qism", "PDF yasash: uchta usul",
    "PDF hamma qurilmada bir xil ochiladi, shuning uchun hujjat odatda PDF holida yuboriladi. Uni uch yo'l bilan yasash mumkin.",
    table(["Usul", "Qachon", "Qayerda"], [
        ["1. Word'dan to'g'ridan-to'g'ri", "Hujjat Word'da tayyor", "<b>Файл > Экспорт</b> (pastda)"],
        ["2. \"Microsoft Print to PDF\" printeri", "Istalgan dasturdan (Excel, brauzer)", "19-dars, Ctrl + P"],
        ["3. Rasmdan PDF", "Telefon yoki skaner surati bor", "Sayt yoki skaner dasturi"],
    ]) +
    '<h3 style="margin:1.2rem 0 0.4rem">1-usul: Word\'dan PDF</h3>' +
    steps(
        crumb("Файл", "Экспорт") + " bo'limini oching.",
        "<b>Создать документ PDF/XPS</b> tugmasini bosing.",
        "Papkani tanlang va fayl nomini yozing (masalan, <b>Aliyev_20_hisobot</b>).",
        "<b>Опубликовать</b> tugmasini bosing. PDF fayl tayyor."
    ) +
    shots(("word-3-eksport.jpg", "<b>3-rasm.</b> Word'ning \"Экспорт\" bo'limi."),
          ("word-4-pdf-saqlash.jpg", "<b>4-rasm.</b> Saqlash oynasi: nom, papka, \"Стандартная\" (internet va chop etish uchun) yoki \"Минимальный размер\".")) +
    callout("good", "\"Стандартная\" sifatni chop etish uchun, \"Минимальный размер\" esa faylni pochta yoki Telegram orqali yuborish uchun tanlang: fayl kichik bo'ladi, sifat biroz pasayadi.") +
    '<h3 style="margin:1.4rem 0 0.4rem">3-usul: rasmlardan PDF (saytda)</h3>' +
    '<p class="section-desc">Telefonda suratga olingan yoki skanerlangan sahifalar (JPG) bitta PDF ga yig\'iladi. Sayt: <b>ilovepdf.com</b> > <b>JPG to PDF</b>.</p>' +
    shot("sayt-3-jpg-pdf.jpg", "<b>5-rasm.</b> \"JPG to PDF\" sahifasi. Katta qizil tugma fayl tanlash uchun, o'ng tomondagi belgilar Google Drive va Dropbox'dan olish uchun.")
))

S.append(section(
    "sec-word", "4-Qism", "PDF'dan Word'ga va Word'dan PDF'ga",
    "PDF'ni tahrirlab bo'lmaydi. Matnni o'zgartirish kerak bo'lsa, uni Word'ga o'tkazamiz. Buning ikki yo'li bor: <strong>Word'ning o'zida</strong> yoki <strong>saytda</strong>.",
    '<h3 style="margin:0.2rem 0 0.4rem">A. Word\'ning o\'zida (internet kerak emas)</h3>' +
    steps(
        "PDF faylga sichqonchaning o'ng tugmasini bosing: <b>Открыть с помощью > Word</b>. Yoki Word'da " + crumb("Файл", "Открыть") + " orqali PDF'ni tanlang.",
        "Word ogohlantiradi: PDF tahrirlanadigan hujjatga aylantiriladi. <b>ОК</b> bosing.",
        "Bir necha soniyadan keyin matn Word'da ochiladi. Endi uni o'zgartirish mumkin."
    ) +
    shot("word-1-pdf-ochish-xabar.jpg", "<b>6-rasm.</b> Word PDF'ni ochishdan oldin ogohlantiradi: natija asl PDF'dan farq qilishi mumkin.") +
    shot("word-2-pdf-natija.jpg", "<b>7-rasm.</b> Natija. Qarang: sarlavhalardagi qalin shrift yo'qolgan, so'zlar tagida qizil chiziq paydo bo'lgan (til \"русский\" deb aniqlangan), hujjat <b>2 bet o'rniga 3 betga</b> chiqdi.") +
    callout("warn", "PDF'dan Word'ga o'tganda ko'rinish <b>to'liq saqlanmaydi</b>: shrift, jadval va betlar soni o'zgarishi mumkin. O'tkazgandan keyin hujjatni <b>tekshirib chiqing</b>, ayniqsa raqamlar va jadvalni." ) +
    '<h3 style="margin:1.4rem 0 0.4rem">B. Saytda (ilovepdf.com)</h3>' +
    shots(("sayt-1-pdf-word.jpg", "<b>8-rasm.</b> \"PDF to WORD\": PDF'ni tanlaysiz, sayt Word fayl beradi."),
          ("sayt-2-word-pdf.jpg", "<b>9-rasm.</b> \"WORD to PDF\": teskari yo'nalish.")) +
    steps(
        "Saytni oching va qizil tugma orqali faylni tanlang.",
        "Konvertatsiya tugmasini bosing va natijani kuting.",
        "Tayyor faylni yuklab oling va <b>ochib tekshiring</b>."
    ) +
    callout("danger", "<b>Bemor ma'lumoti bor hujjatni (kasallik tarixi, tahlil, F.I.Sh.) onlayn saytga yuklamang.</b> Yuklangan fayl begona serverga ketadi. Bunday hujjatlar uchun faqat Word, \"Print to PDF\" va kompyuterdagi dasturlardan foydalaning. Saytlar ochiq, shaxsiy ma'lumotsiz hujjatlar uchun.") +
    '<h3 style="margin:1.4rem 0 0.4rem">Skanerlangan PDF Word\'ga nega o\'tmaydi</h3>' +
    '<p class="section-desc">Skaner sahifani <b>rasm</b> sifatida saqlaydi. Rasmda harf emas, nuqtalar bor. Shuning uchun PDF\'ni Word\'da ochsangiz, matn emas, rasm chiqadi. Tekshirish: PDF ichidagi matnni sichqoncha bilan belgilab ko\'ring. Belgilanmasa, bu rasm. Matnga aylantirish usuli <b>OCR</b> deyiladi (Optical Character Recognition). U 25-darsda sun\'iy intellekt bilan ko\'riladi.</p>'
))

S.append(section(
    "sec-xato", "5-Qism", "Tez-tez uchraydigan xatolar",
    "Quyidagi holatlarni oldindan biling.",
    table(["Nima bo'ldi", "Sabab", "Nima qilasiz"], [
        ["\"Сканеры не обнаружены\"", "Kabel ulanmagan yoki qurilma o'chiq", "USB va quvvatni tekshiring, dasturni qayta oching"],
        ["Skanerlangan fayl juda katta (20 MB)", "Aniqlik 600 DPI yoki rangli tanlangan", "Matn uchun 200-300 DPI va oq-qora tanlang"],
        ["Sahifa qiyshiq chiqdi", "Qog'oz burchakka to'g'ri qo'yilmagan", "Qog'ozni belgilangan burchakka tekis qo'ying, qayta skanerlang"],
        ["PDF Word'da rasm bo'lib ochildi", "PDF skanerlangan (matni yo'q)", "OCR kerak (25-dars)"],
        ["Word'da jadval siljib ketdi", "PDF'dan Word'ga o'tishda ko'rinish o'zgargan", "Qo'lda to'g'rilang yoki asl Word faylni toping"],
        ["PDF faylni topa olmadim", "Papka tanlanmagan", "Saqlashda papkani o'zingiz tanlang"],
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
    callout("", "Saytlarda faqat <b>namuna fayllar</b> bilan ishlang. Skaner ulanmagan bo'lsa, dastur oynasini ochib, xabarni va sozlamalarni ko'rish yetarli.")
))

S.append(section(
    "sec-reja", "7-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "Printer, skaner va MFU farqini tushuntiradi", "Qurilmaga qaraydi, nomini o'qiydi"],
        ["10-30", "Skaner", "\"Факсы и сканирование\" dasturini ochadi, sozlamalarni ko'rsatadi", "Dasturni ochib, \"Сканеры не обнаружены\" xabarini ko'radi"],
        ["30-50", "Word > PDF", "Экспорт va fayl nomlashni ko'rsatadi", "Namuna_hisobot'dan PDF yasaydi"],
        ["50-70", "PDF > Word", "Word'da PDF ochishni va farqlarni ko'rsatadi", "PDF'ni Word'da ochib, nima o'zgarganini yozadi"],
        ["70-90", "Variant", "Tarqatma beradi, xavfsizlikni eslatadi", "Variantni bajaradi"],
    ]) +
    callout("warn", "Skaner ulanmagan bo'lsa, ish davomida aniq ko'rsating: skanerlash qadamlari tushunarli bo'lishi uchun dastur oynasi va xabari ko'rsatiladi. Imkoni bo'lsa, haqiqiy qog'ozni skanerlab, natijani talabalarga ko'rsating."),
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
    {"q": "Skaner nima qiladi?", "o": ["Fayldan qog'oz chiqaradi", "Qog'oz hujjatni fayl (rasm yoki PDF) qiladi", "Internetni tezlashtiradi", "Fayllarni arxivlaydi"], "a": 1,
     "e": "Skaner qog'ozdagi hujjatni kompyuterga fayl sifatida kiritadi."},
    {"q": "Canon MF4400 qanday qurilma?", "o": ["Faqat printer", "Faqat skaner", "Ko'p funksiyali qurilma (printer, skaner, nusxa)", "Monitor"], "a": 2,
     "e": "MFU - bitta qurilmada bir nechta vazifa."},
    {"q": "Windows'da skanerlash dasturi qanday nomlanadi?", "o": ["Paint", "Факсы и сканирование Windows", "Блокнот", "Проводник"], "a": 1,
     "e": "Bu dastur boshlash menyusida shu nom bilan topiladi."},
    {"q": "Oddiy matnli hujjat uchun qaysi aniqlik (DPI) yaxshi?", "o": ["50", "200-300", "2400", "Farqi yo'q"], "a": 1,
     "e": "200-300 DPI o'qish uchun yetarli, fayl esa katta bo'lmaydi."},
    {"q": "\"Сканеры не обнаружены\" xabari chiqdi. Birinchi nima qilasiz?", "o": ["Windows'ni qayta o'rnatasiz", "USB kabel va qurilma quvvatini tekshirasiz", "Hujjatni o'chirasiz", "Printerni sindirasiz"], "a": 1,
     "e": "Ko'pincha kabel ulanmagan yoki qurilma o'chiq bo'ladi."},
    {"q": "Word hujjatidan PDF yasashning to'g'ri yo'li qaysi?", "o": ["Файл > Экспорт > Создать документ PDF/XPS", "Файл > Закрыть", "Вид > Масштаб", "Рецензирование > Правописание"], "a": 0,
     "e": "Экспорт bo'limi PDF yasash uchun mo'ljallangan."},
    {"q": "PDF'ni Word'da ochganda nima bo'lishi mumkin?", "o": ["Hech narsa o'zgarmaydi", "Shrift, jadval va betlar soni o'zgarishi mumkin", "Fayl o'chadi", "Kompyuter o'chadi"], "a": 1,
     "e": "Word PDF'ni qayta tuzadi, shuning uchun ko'rinish aynan bir xil bo'lmaydi."},
    {"q": "Skanerlangan PDF'ni Word'da ochsangiz matn o'rniga rasm chiqdi. Sabab nima?", "o": ["Word buzilgan", "Skaner sahifani rasm sifatida saqlaydi, matn yo'q", "PDF juda kichik", "Printer o'chiq"], "a": 1,
     "e": "Matnni chiqarish uchun OCR (matnni taniy olish) kerak."},
    {"q": "Bemor tahlili yozilgan hujjatni PDF'dan Word'ga o'tkazish uchun nima qilasiz?", "o": ["Istalgan saytga yuklayman", "Word'ning o'zida ochaman, onlayn saytga yuklamayman", "Telegram guruhga tashlayman", "Do'stimga yuboraman"], "a": 1,
     "e": "Bemor ma'lumoti begona serverga yuklanmaydi. Word'ning o'zi yetarli."},
    {"q": "Qaysi fayl nomi to'g'ri?", "o": ["Hujjat1.pdf", "yangi.pdf", "Aliyev_20_hisobot.pdf", "1.pdf"], "a": 2,
     "e": "Familiya, dars raqami va mazmun ko'rsatilgan nomni keyin oson topasiz."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-skaner", "1. Skaner", False), ("sec-win", "2. Skanerlash", False), ("sec-pdf", "3. PDF yasash", False),
         ("sec-word", "4. PDF va Word", False), ("sec-xato", "5. Xatolar", False), ("sec-amaliy", "6. Amaliy ish", False),
         ("sec-reja", "7. Dars rejasi", True), ("sec-baho", "8. Baholash", True)]

PAGE = {
    "n": 20, "title": "Skanerlash va PDF hujjatlar", "short": "Skanerlash va PDF",
    "cover": "Skanerlash va<br>PDF hujjatlar",
    "badge": "20-Dars • Skaner, PDF, Word",
    "hero_title": "<span>Skanerlash</span> va PDF hujjatlar yaratish",
    "hero_desc": "Qog'ozdagi hujjatni kompyuterga qanday kiritamiz, PDF qanday yasaladi va uni Word'ga (yoki Word'dan PDF'ga) qanday o'tkazamiz. <strong>Muhim:</strong> bemor ma'lumoti bor hujjatni onlayn saytlarga yuklamaymiz. Rasmlar haqiqiy dasturlardan olingan.",
    "desc": "Skanerlash, PDF yaratish, PDF'dan Word'ga va Word'dan PDF'ga o'tkazish, ilovepdf.com, OCR tushunchasi, xavfsizlik.",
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
     "tasks": ["Brauzerda <b>ilovepdf.com</b> ning \"JPG to PDF\" sahifasini oching.",
               "Qizil tugmadagi yozuvni va fayl olishning yana ikkita manbasini yozing.",
               "\"PDF to WORD\" sahifasini oching: sahifaning bosh yozuvi nima?",
               "Bemor tahlili bo'lsa, bu saytlardan foydalanish mumkinmi? Nega?"],
     "answers": ["Tugmadagi yozuv:", "Javob:"]},
    {"intro": "Dastur: Факсы и сканирование Windows. Skaner ulanmagan bo'lishi mumkin.",
     "tasks": ["Boshlash menyusidan <b>Факсы и сканирование</b> ni oching, <b>Сканировать</b> bo'limiga o'ting.",
               "<b>Новое сканирование</b> ni bosing. Chiqqan xabarni (yoki sozlamalar oynasini) yozing.",
               "Hujjat uchun qaysi rang va aniqlikni tanlaysiz va nega?",
               "Skanerlangan fayl qaysi papkaga tushadi?"],
     "answers": ["Xabar yoki oyna:", "Papka:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "20-dars - variantlar (talabaga).pdf", "20", "Skanerlash va PDF", VARIANTS)
    print("tayyor")
