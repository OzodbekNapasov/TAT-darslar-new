# -*- coding: utf-8 -*-
"""22-dars: PowerPoint 2 - rasm, shakl, jadval, diagramma, SmartArt, video/audio, slayd ustasi."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402

ICON = '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/>'

S = []

S.append(section(
    "sec-umumiy", "1-Qism", "Slaydga nimalarni qo'yish mumkin",
    "Matn yetarli emas: rasm, jadval va diagramma fikrni <strong>tez tushuntiradi</strong>. Hammasi <strong>Вставка</strong> yorlig'ida joylashgan.",
    shot("pp-1-vstavka.jpg", "<b>1-rasm.</b> \"Вставка\" yorlig'i. Chapdan o'ngga: Таблица, Рисунки, Фигуры, SmartArt, Диаграмма, Надпись, WordArt, Мультимедиа.") +
    table(["Vosita", "Tugma", "Qachon kerak"], [
        ["Rasm", "Рисунки", "Qurilma, mahsulot, bemorga ko'rsatma"],
        ["Shakl", "Фигуры", "Strelka, ramka, \"Diqqat\" belgisi"],
        ["Jadval", "Таблица", "Taqqoslash, doza, vaqt"],
        ["Diagramma", "Диаграмма", "Raqamlar o'zgarishi, ulushlar"],
        ["SmartArt", "SmartArt", "Jarayon, ketma-ketlik, sxema"],
        ["Video va ovoz", "Мультимедиа", "Qisqa ko'rsatma videosi"],
    ]) +
    callout("", "Qoida: <b>bitta slaydda bitta asosiy ob'ekt</b>. Rasm, jadval va diagramma bir slaydda bo'lsa, birortasi ham o'qilmaydi.")
))

S.append(section(
    "sec-rasm", "2-Qism", "Rasm qo'yish va o'lchamini sozlash",
    "Namuna fayl: <strong>Qol_yuvish_tema.pptx</strong> (tema qo'llangan, matnli). 3-slaydga rasm qo'shamiz.",
    steps(
        "Rasm qo'yiladigan slaydni tanlang (3-slayd).",
        crumb("Вставка", "Рисунки", "Это устройство") + " ni bosing.",
        "Fayllar ro'yxatidan rasmni tanlang (bu yerda <b>qol-yuvish.png</b>) va <b>Открыть</b> bosing.",
        "Rasm slaydga <b>juda katta</b> tushadi. Burchakdagi doirachadan <b>burchakdan</b> tortib kichraytiring: shunda nisbat buzilmaydi.",
        "Rasmni sudrab kerakli joyga qo'ying."
    ) +
    shots(("pp-7-rasm-menyu.jpg", "<b>2-rasm.</b> \"Рисунки\" tugmasi: qurilmadan, stok yoki internetdan olish."),
          ("pp-8-rasm-fayl.jpg", "<b>3-rasm.</b> Fayl tanlash oynasi. Rasmlar kichik surat ko'rinishida chiqadi.")) +
    shots(("pp-9-rasm-katta.jpg", "<b>4-rasm.</b> Rasm qo'yilgandan keyin: u slaydga sig'madi va matnni yopib qo'ydi. Yuqorida \"Формат рисунка\" yorlig'i paydo bo'ldi."),
          ("pp-10-rasm-tayyor.jpg", "<b>5-rasm.</b> Kichraytirilib, o'ng tomonga qo'yildi: matn ochiq, rasm qo'shimcha.")) +
    callout("warn", "Rasmni kattalashtirishda <b>yon tomondagi</b> nuqtadan tortmang: rasm cho'zilib, buziladi. Faqat <b>burchakdagi</b> nuqtadan torting.")
))

S.append(section(
    "sec-shakl", "3-Qism", "Shakllar va strelkalar",
    "Shakllar sxema, ramka va ko'rsatkich chizish uchun kerak.",
    steps(
        crumb("Вставка", "Фигуры") + " ni bosing va ro'yxatdan shaklni tanlang.",
        "Slaydda sichqonchani bosib, <b>sudrab</b> shaklni chizing.",
        "Shaklning ichiga matn yozish uchun uni bosib, yozing.",
        "Rang va ramkani o'zgartirish uchun <b>Формат фигуры</b> yorlig'idan foydalaning."
    ) +
    shot("pp-3-shakllar.jpg", "<b>6-rasm.</b> Shakllar galereyasi: chiziqlar, to'rtburchaklar, asosiy shakllar, strelkalar, blok-sxema elementlari.") +
    callout("good", "Shaklni to'g'ri nisbatda (kvadrat yoki doira) chizish uchun sudrab chizayotganda <b>Shift</b> tugmasini bosib turing.")
))

S.append(section(
    "sec-jadval", "4-Qism", "Jadval",
    "Jadval ikki-uch narsani solishtirish yoki aniq qiymatlarni ko'rsatish uchun yaxshi: doza, vaqt, norma.",
    steps(
        crumb("Вставка", "Таблица") + " ni bosing.",
        "Kataklar to'rida sichqonchani suring: kerakli <b>ustun va qator</b> sonigacha belgilab, bosing.",
        "Kataklarga matn yozing. Keyingi katakka o'tish: <b>Tab</b>.",
        "Shriftni kamida 20 qiling, qatorlar soni 5-6 dan oshmasin."
    ) +
    shots(("pp-2-jadval-setka.jpg", "<b>7-rasm.</b> Jadval kataklari. Sichqoncha ustida bosish bilan o'lcham tanlanadi."),
          ("pp-12-jadval-slayd.jpg", "<b>8-rasm.</b> Tayyor jadval: 2 ustun, sarlavha qatori qizil, ma'lumotlar o'qiladi."))
))

S.append(section(
    "sec-diagramma", "5-Qism", "Diagramma va SmartArt",
    "<strong>Diagramma</strong> raqamlarni, <strong>SmartArt</strong> esa jarayon va ketma-ketlikni rasm ko'rinishida ko'rsatadi.",
    steps(
        crumb("Вставка", "Диаграмма") + " ni bosing, turini tanlang (ustunli, doiraviy, chiziqli) va <b>OK</b>.",
        "Chiqqan Excel jadvaliga o'z ma'lumotlaringizni yozing. Diagramma shunga qarab o'zgaradi.",
        "Sarlavhani va ranglarni <b>Конструктор диаграмм</b> yorlig'idan sozlang."
    ) +
    shots(("pp-5-diagramma-oyna.jpg", "<b>9-rasm.</b> Diagramma turini tanlash oynasi. Chapda turlar ro'yxati, o'ngda namuna ko'rinishi."),
          ("pp-13-diagramma-slayd.jpg", "<b>10-rasm.</b> Tayyor ustunli diagramma. Ma'lumotlar shartli (o'quv uchun).")) +
    '<h3 style="margin:1.4rem 0 0.4rem">SmartArt</h3>' +
    steps(
        crumb("Вставка", "SmartArt") + " ni bosing.",
        "Chapdan turini tanlang: <b>Список</b>, <b>Процесс</b>, <b>Цикл</b>, <b>Иерархия</b> va boshqalar.",
        "Matnni yozing. Qo'shimcha blok kerak bo'lsa, <b>Enter</b> bosing."
    ) +
    shot("pp-6-smartart-oyna.jpg", "<b>11-rasm.</b> SmartArt turlari. \"Процесс\" ketma-ket qadamlar (masalan, qo'l yuvish bosqichlari) uchun mos.") +
    callout("warn", "Diagrammaga yozilgan raqamlar <b>haqiqiy</b> bo'lishi shart. Tibbiy ko'rsatkichni o'ylab topish mumkin emas: manba va sanani yozing.")
))

S.append(section(
    "sec-video", "6-Qism", "Video va ovoz",
    "Qisqa video (ko'rsatma yoki muolaja) tushuntirishni osonlashtiradi.",
    steps(
        crumb("Вставка", "Мультимедиа", "Видео", "Это устройство") + " ni tanlang.",
        "Faylni tanlang. Eng yaxshi format: <b>MP4</b>.",
        "Videoni sinab ko'rish: shu yerdagi <b>Воспроизвести</b> tugmasi. Slayd-shouda esa " + kc("F5") + " bilan ishga tushiriladi."
    ) +
    shot("pp-4-multimedia.jpg", "<b>12-rasm.</b> \"Мультимедиа\" bo'limi: Видео, Звук va Запись экрана.") +
    callout("warn", "Kompyuterdan qo'yilgan video va ovoz odatda taqdimot <b>ichida</b> saqlanadi. Havola qilib qo'yilgani (<b>Связать с файлом</b>) esa alohida fayl bo'lib qoladi: bunday taqdimotni ko'chirsangiz, video faylni ham <b>bir papkada</b> olib boring.")
))

S.append(section(
    "sec-master", "7-Qism", "Slayd ustasi (Образец слайдов)",
    "Hamma slaydda bir xil narsa kerak bo'lsa (logo, shrift, raqam), uni <strong>bitta joyda</strong> o'zgartirasiz: slayd ustasi barcha slaydlarga ta'sir qiladi.",
    steps(
        crumb("Вид", "Образец слайдов") + " ni bosing.",
        "Chap paneldagi <b>eng yuqori</b> katta slaydni tanlang: u hamma slaydlarga tegishli.",
        "Shriftni, rangni o'zgartiring yoki logotip qo'ying.",
        "<b>Закрыть режим образца</b> tugmasi bilan chiqing."
    ) +
    shot("pp-11-obrazets.jpg", "<b>13-rasm.</b> Slayd ustasi ko'rinishi. Chap panelda maketlar, o'rtada \"Образец заголовка\" va \"Образец текста\". Bu yerda o'zgargan narsa hamma slaydda o'zgaradi.") +
    callout("good", "Texnikum logotipini slayd ustasiga qo'ysangiz, uni har bir slaydga alohida qo'yish shart emas.")
))

S.append(section(
    "sec-xato", "8-Qism", "Tez-tez uchraydigan xatolar",
    "Quyidagilarga e'tibor bering.",
    table(["Xato", "Nima qilish kerak"], [
        ["Rasm slaydga sig'maydi yoki matnni yopadi", "Burchakdan torting, rasmni o'ngga yoki pastga qo'ying"],
        ["Rasm cho'zilib, buzildi", "Burchakdagi nuqtadan torting, yondan emas"],
        ["Jadval juda mayda", "Qatorlarni kamaytiring, shrift 20+"],
        ["Diagramma ma'lumoti noto'g'ri", "Ochilgan Excel jadvalidagi raqamlarni tekshiring"],
        ["Video boshqa kompyuterda ochilmaydi", "Video faylni taqdimot bilan bir papkada olib boring"],
        ["Har slaydga logoni qo'lda qo'ydim", "Slayd ustasidan foydalaning"],
    ])
))

S.append(section(
    "sec-amaliy", "9-Qism", "Amaliy topshiriq",
    "Har bir talaba o'z mavzusidagi taqdimotga rasm, jadval va diagramma qo'shadi (4 variant).",
    downloads([
        ("namuna/Qol_yuvish_tema.pptx", "Qol_yuvish_tema.pptx", "Boshlang'ich fayl"),
        ("namuna/Qol_yuvish_tayyor.pptx", "Qol_yuvish_tayyor.pptx", "Tayyor namuna (rasm, jadval, diagramma)"),
        ("../11. Rasmlar, shakllar, WordArt va kolontitul/tarqatma/rasmlar.zip", "rasmlar.zip", "Tayyor rasmlar (8 ta)"),
        ("tarqatma/22-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
    ])
))

S.append(section(
    "sec-reja", "10-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "21-darsni qisqa takrorlaydi", "Namunani ochadi"],
        ["10-30", "Rasm va shakl", "Rasm qo'yish va kichraytirishni ko'rsatadi", "Slaydga rasm qo'yadi, joylashtiradi"],
        ["30-50", "Jadval va diagramma", "Jadval va diagramma qo'shishni ko'rsatadi", "Jadval va diagramma yasaydi"],
        ["50-60", "SmartArt va video", "Qisqa namoyish qiladi", "SmartArt'ni sinab ko'radi"],
        ["60-70", "Slayd ustasi", "Logotipni slayd ustasiga qo'yishni ko'rsatadi", "Slayd ustasini ochib ko'radi"],
        ["70-90", "Variant", "Tarqatma beradi", "Variantni bajaradi"],
    ]),
    teacher=True
))

S.append(section(
    "sec-baho", "11-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Variantdagi 5 ta talab bo'yicha.",
    table(["Baho", "Shart"], [
        ["5", "Rasm, jadval va diagramma bor, hammasi o'qiladi, ma'lumotlar to'g'ri, bitta tema"],
        ["4", "Uchta ob'ektdan ikkitasi to'g'ri, bittasida kamchilik"],
        ["3", "Ikkita ob'ekt bor"],
        ["2", "Bitta ob'ekt yoki hammasi slaydga sig'magan"],
    ]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "Rasm, jadval va diagramma qo'shiladigan yorliq qaysi?", "o": ["Главная", "Вставка", "Вид", "Переходы"], "a": 1,
     "e": "Hamma ob'ektlar Вставка yorlig'ida."},
    {"q": "Rasmni kattalashtirishda nisbat buzilmasligi uchun qayerdan tortiladi?", "o": ["Yon tomondagi nuqtadan", "Burchakdagi nuqtadan", "Yuqoridagi chiziqdan", "Farqi yo'q"], "a": 1,
     "e": "Burchakdan tortilsa, rasm eni va bo'yi birga o'zgaradi."},
    {"q": "Shaklni kvadrat yoki doira qilib chizish uchun qaysi tugma bosib turiladi?", "o": ["Ctrl", "Alt", "Shift", "Tab"], "a": 2,
     "e": "Shift nisbatni saqlaydi."},
    {"q": "Jadvalda keyingi katakka o'tish tugmasi?", "o": ["Tab", "Esc", "F5", "Home"], "a": 0,
     "e": "Tab: keyingi katakka o'tadi."},
    {"q": "Diagramma ma'lumotlarini qayerda o'zgartirasiz?", "o": ["Rasmda", "Diagramma bilan birga ochiladigan Excel jadvalida", "Video ichida", "Faylning nomida"], "a": 1,
     "e": "Diagramma ochilgan Excel jadvalidagi raqamlarga qarab chiziladi."},
    {"q": "Jarayon va ketma-ketlikni tez chizish uchun nima ishlatiladi?", "o": ["WordArt", "SmartArt", "Zamok", "Kolontitul"], "a": 1,
     "e": "SmartArt: Процесс, Цикл, Иерархия kabi tayyor sxemalar."},
    {"q": "Hamma slaydga bir xil logotip qo'yish uchun eng qulay joy?", "o": ["Har slaydga alohida", "Slayd ustasi (Образец слайдов)", "Izoh maydoni", "Fayl nomi"], "a": 1,
     "e": "Slayd ustasidagi o'zgarish barcha slaydlarga ta'sir qiladi."},
    {"q": "Video eng yaxshi qaysi formatda qo'yiladi?", "o": ["MP4", "TXT", "XLSX", "ZIP"], "a": 0,
     "e": "MP4 ko'pchilik kompyuterlarda ishlaydi."},
    {"q": "Taqdimotga havola qilib qo'yilgan video boshqa kompyuterda ham ochilishi uchun nima qilish kerak?", "o": ["Hech narsa", "Video faylni ham taqdimot bilan olib borish", "Videoni o'chirish", "Nomini o'zgartirish"], "a": 1,
     "e": "Kompyuterdan qo'yilgan video odatda taqdimot ichida saqlanadi, havola qilib qo'yilgani esa alohida fayl bo'lib qoladi."},
    {"q": "Diagrammadagi tibbiy raqamlar haqida to'g'ri qoida qaysi?", "o": ["Chiroyli chiqishi uchun o'ylab topish mumkin", "Raqamlar haqiqiy bo'lishi va manbasi ko'rsatilishi kerak", "Raqamning farqi yo'q", "Faqat rangi muhim"], "a": 1,
     "e": "Tibbiyotda noto'g'ri raqam jiddiy xato."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-umumiy", "1. Ob'ektlar", False), ("sec-rasm", "2. Rasm", False), ("sec-shakl", "3. Shakl", False),
         ("sec-jadval", "4. Jadval", False), ("sec-diagramma", "5. Diagramma", False), ("sec-video", "6. Video", False),
         ("sec-master", "7. Slayd ustasi", False), ("sec-xato", "8. Xatolar", False), ("sec-amaliy", "9. Amaliy ish", False),
         ("sec-reja", "10. Dars rejasi", True), ("sec-baho", "11. Baholash", True)]

PAGE = {
    "n": 22, "title": "PowerPoint 2: rasm, jadval, diagramma", "short": "PowerPoint 2",
    "cover": "PowerPoint 2:<br>rasm, jadval, diagramma",
    "badge": "22-Dars • PowerPoint 2",
    "hero_title": "<span>PowerPoint</span> 2: rasm, shakl, jadval va diagramma",
    "hero_desc": "Slaydni ko'rgazmali qilish: <strong>rasm</strong>, <strong>jadval</strong>, <strong>diagramma</strong>, <strong>SmartArt</strong> va <strong>video</strong> qo'shish, hamda <strong>slayd ustasi</strong> orqali hamma slaydga bir xil o'zgarish kiritish.",
    "desc": "PowerPoint'da rasm, shakl, jadval, diagramma, SmartArt, video qo'shish, slayd ustasi.",
    "color": "#fb923c", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "12-Qism",
}

VARIANTS = [
    {"intro": "Fayl: Qol_yuvish_tema.pptx. Yangi nom: Familiya_22_1.pptx",
     "tasks": ["3-slaydga <b>qol-yuvish.png</b> rasmini qo'ying, burchakdan kichraytiring va o'ngga joylashtiring.",
               "4-slaydda \"Qancha vaqt?\" uchun 3 qatorli jadval yasang.",
               "Yangi slayd qo'shing: 4 haftalik shartli ma'lumot bilan <b>ustunli diagramma</b> yasang.",
               "Diagramma sarlavhasida \"shartli ma'lumot\" yozilganini tekshiring."],
     "answers": ["Rasm qaysi tomonda:", "Diagramma turi:"]},
    {"intro": "Fayl: Qol_yuvish_tema.pptx. Yangi nom: Familiya_22_2.pptx",
     "tasks": ["2-slaydga <b>mikrob.png</b> qo'ying va matn yopilmasligini tekshiring.",
               "Yangi slaydda <b>SmartArt > Процесс</b> orqali qo'l yuvishning 3 bosqichini chizing.",
               "<b>Фигуры</b>dan strelka qo'shib, slaydlardan birida e'tibor tortadigan joyni belgilang.",
               "Hamma ob'ekt slayd chegarasi ichida ekanini tekshiring."],
     "answers": ["SmartArt turi:", "Strelka qayerda:"]},
    {"intro": "Fayl: Qol_yuvish_tema.pptx. Yangi nom: Familiya_22_3.pptx",
     "tasks": ["Yangi slaydda 3 ustun va 4 qatorli jadval yasang: bemor, harorat, vaqt (shartli ma'lumot).",
               "Jadval shriftini 20 qiling, sarlavha qatorini ajrating.",
               "Shu jadval asosida <b>chiziqli diagramma</b> yasang.",
               "Diagramma ma'lumotini ochilgan Excel jadvalida o'zgartirib ko'ring."],
     "answers": ["Jadval o'lchami:", "O'zgartirilgan qiymat:"]},
    {"intro": "Fayl: Qol_yuvish_tema.pptx. Yangi nom: Familiya_22_4.pptx",
     "tasks": ["<b>Вид > Образец слайдов</b> ni oching va shriftni o'zgartiring.",
               "Slayd ustasidan chiqing: o'zgarish hamma slaydda ko'rindimi?",
               "Birinchi slaydga <b>kasalxona.png</b> rasmini qo'ying.",
               "Rasm manbasini va muallifini slaydning pastiga yozing."],
     "answers": ["Hamma slaydda o'zgardimi:", "Manba yozuvi:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "22-dars - variantlar (talabaga).pdf", "22", "PowerPoint 2: rasm, jadval, diagramma", VARIANTS)
    print("tayyor")
