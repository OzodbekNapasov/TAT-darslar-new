# -*- coding: utf-8 -*-
"""23-dars: PowerPoint 3 - animatsiya, o'tish, giperbog'lanish, namoyish, saqlash."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
sys.path.insert(0, str(ROOT.parent / "19. Chop etish" / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402
from panel import PPT, PPT_SITUATIONS, PPT_SIZE, widget  # noqa: E402

ICON = '<polygon points="5 3 19 12 5 21 5 3"/>'

S = []

S.append(section(
    "sec-farq", "1-Qism", "Animatsiya va o'tish: farqi nimada",
    "Ikkalasi ham \"harakat\", lekin ular <strong>har xil joyda</strong> ishlaydi. Ularni aralashtirmaslik uchun avval farqini bilib oling.",
    table(["", "Animatsiya", "O'tish (Переходы)"], [
        ["Nima harakatlanadi", "Slayd <b>ichidagi</b> ob'ekt: matn, rasm, diagramma", "<b>Butun slayd</b> almashadi"],
        ["Yorliq", "<b>Анимация</b>", "<b>Переходы</b>"],
        ["Misol", "Ro'yxat qatorlari birin-ketin chiqadi", "Keyingi slayd yumshoq paydo bo'ladi"],
        ["Qancha kerak", "Faqat zarur joyda", "Butun taqdimotga bir xil"],
    ]) +
    callout("warn", "Eng ko'p xato: har bir narsaga animatsiya qo'yish. Tomoshabin harakatga qarab qoladi, gapni eshitmaydi. Tibbiy taqdimotda <b>kamroq yaxshiroq</b>.")
))

S.append(section(
    "sec-anim", "2-Qism", "Animatsiya qo'shish",
    "Namuna fayl: <strong>Qol_yuvish_tayyor.pptx</strong> (22-darsdagi tayyor taqdimot). 3-slayd sarlavhasiga va ro'yxatiga animatsiya beramiz.",
    steps(
        "Animatsiya beriladigan ob'ektni bosib belgilang (masalan, sarlavha).",
        "<b>Анимация</b> yorlig'ini oching va qatordan effektni tanlang (masalan, <b>Выцветание</b>).",
        "Ob'ekt yonida <b>raqam</b> paydo bo'ladi: bu animatsiyaning tartib raqami.",
        "<b>Запуск</b> ro'yxatidan boshlanishini tanlang (pastdagi jadval).",
        "<b>Просмотр</b> tugmasi bilan natijani ko'ring."
    ) +
    shot("anim-1-yorliq.jpg", "<b>1-rasm.</b> \"Анимация\" yorlig'i: effektlar qatori, \"Параметры эффектов\", \"Запуск\", \"Длительность\". Sarlavha belgilangan.") +
    shot("anim-2-raqamlar.jpg", "<b>2-rasm.</b> Sarlavha, ro'yxatning har bir qatori va rasmga animatsiya berildi. Har birining yonida tartib raqami turibdi.") +
    shot("anim-3-galereya.jpg", "<b>3-rasm.</b> Effektlar galereyasi: <b>Вход</b> (yashil, paydo bo'lish), <b>Выделение</b> (sariq, urg'u berish), <b>Выход</b> (qizil, yo'qolish) va harakat yo'llari.") +
    table(["\"Запуск\" varianti", "Nima qiladi"], [
        ["<b>По щелчку</b>", "Siz bosganingizda boshlanadi (ma'ruzachi boshqaradi)"],
        ["<b>С предыдущей</b>", "Oldingi animatsiya bilan birga"],
        ["<b>После предыдущей</b>", "Oldingi tugaganidan keyin o'zi"],
    ]) +
    callout("good", "Ro'yxat qatorlari birin-ketin chiqishi uchun \"Параметры эффектов\" > <b>По абзацам</b> ni tanlang. Shunda ro'yxat bir lahzada emas, qadamba-qadam ochiladi: qo'l yuvish bosqichlari uchun juda qulay.")
))

S.append(section(
    "sec-otish", "3-Qism", "Slaydlar orasidagi o'tish",
    "O'tish slayd almashayotganda ko'rinadigan effektdir. U <strong>bir xil va sodda</strong> bo'lishi kerak.",
    steps(
        "<b>Переходы</b> yorlig'iga o'ting.",
        "Qatordan effektni tanlang (masalan, <b>Проявление</b>). U shu slaydga qo'llanadi.",
        "Hamma slaydda bir xil bo'lishi uchun <b>Применить ко всем</b> tugmasini bosing.",
        "Chap paneldagi slaydlar yonida <b>yulduzcha</b> paydo bo'ladi: bu o'tish yoki animatsiya borligini bildiradi."
    ) +
    shots(("tr-1-yorliq.jpg", "<b>4-rasm.</b> \"Переходы\" yorlig'i. Hali hech qanday o'tish tanlanmagan (\"Без перехода\")."),
          ("tr-2-qollangan.jpg", "<b>5-rasm.</b> \"Проявление\" tanlandi va \"Применить ко всем\" bosildi: hamma slayd yonida yulduzcha.")) +
    callout("warn", "\"Случайные\" (tasodifiy) o'tishni va ovozli effektlarni tanlamang: bu jiddiy tibbiy taqdimotga mos kelmaydi. <b>Звук</b> maydonida \"Нет звука\" qolsin.")
))

S.append(section(
    "sec-link", "4-Qism", "Giperbog'lanish (ssilka)",
    "Giperbog'lanish matn yoki rasmni bosganda boshqa slaydga, faylga yoki saytga o'tkazadi. Savollar bo'limida yoki mundarijada qulay.",
    steps(
        "Ssilka bo'ladigan matnni belgilang.",
        "<b>Ctrl + K</b> bosing (yoki " + crumb("Вставка", "Ссылка") + "). \"Вставка гиперссылки\" oynasi ochiladi.",
        "Chapdan <b>Место в документе</b> ni tanlang va kerakli slaydni bosing.",
        "<b>OK</b> bosing. Matn tagiga chizilgan va rangli bo'ladi."
    ) +
    shots(("link-1-oyna.jpg", "<b>6-rasm.</b> Ctrl + K bilan ochilgan oyna. Chapda: fayl yoki sayt, hujjatdagi joy, yangi hujjat, pochta."),
          ("link-2-slayd-tanlash.jpg", "<b>7-rasm.</b> \"Место в документе\": slaydlar ro'yxati va tanlangan slaydning kichik ko'rinishi.")) +
    shot("link-3-natija.jpg", "<b>8-rasm.</b> Natija: oxirgi qator ssilkaga aylandi (tagiga chizilgan). Slayd-shouda shu qatorni bossangiz, 4-slaydga o'tadi.") +
    table(["Ssilka manzili", "Qachon"], [
        ["Hujjatdagi slayd", "Mundarija, \"Bosh sahifaga qaytish\""],
        ["Veb-sahifa", "Manba yoki rasmiy sayt (internet kerak)"],
        ["Boshqa fayl", "Qo'shimcha jadval yoki hujjat (fayl yonida turishi kerak)"],
    ]) +
    callout("warn", "Ssilka faqat <b>slayd-shouda</b> (F5) ishlaydi. Oddiy tahrirlash ko'rinishida bossangiz, hech narsa bo'lmaydi.")
))

S.append(section(
    "sec-show", "5-Qism", "Namoyishni boshqarish",
    "Taqdimotni ko'rsatish \"Слайд-шоу\" rejimida bo'ladi. Ekran butun slayd bilan to'ladi.",
    shot("show-1-yorliq.jpg", "<b>9-rasm.</b> \"Слайд-шоу\" yorlig'i: \"С начала\", \"С текущего слайда\", \"Режим докладчика\" belgisi (ikki monitor bo'lsa, ma'ruzachi o'z ekranida izohlarni ko'radi).") +
    table(["Tugma", "Nima qiladi"], [
        [kc("F5"), "Taqdimotni <b>boshidan</b> ko'rsatadi"],
        [kc("Shift + F5"), "<b>Joriy slayddan</b> boshlaydi"],
        [kc("Space") + " yoki " + kc("Enter") + " yoki " + kc("→"), "Keyingi animatsiya yoki slayd"],
        [kc("←"), "Orqaga qaytish"],
        [kc("B"), "Ekranni qoraytiradi (diqqatni sizga qaratadi). Yana B: qaytadi"],
        [kc("Esc"), "Namoyishdan chiqish"],
    ]) +
    shot("show-2-namoyish.jpg", "<b>10-rasm.</b> Haqiqiy namoyish. Ro'yxatning hamma qatori animatsiya bilan birin-ketin chiqqan, oxirgi qator ssilka (tagi chizilgan).") +
    callout("good", "Namoyishdan oldin <b>albatta</b> bir marta F5 bilan boshidan oxirigacha o'tib chiqing: animatsiya, ssilka va video ishlashini tekshirasiz.")
))

S.append(section(
    "sec-saqlash", "6-Qism", "Saqlash va ulashish",
    "Taqdimot tayyor bo'lgach, uni qanday shaklda berish kerakligini o'ylang.",
    shot("exp-1-eksport.jpg", "<b>11-rasm.</b> \"Файл > Экспорт\": PDF/XPS, video, animatsion GIF, kompakt-diskka (papkaga) yig'ish, tarqatma materiallar.") +
    table(["Format", "Qachon", "Eslatma"], [
        ["<b>.pptx</b>", "Keyin tahrirlash kerak", "Asosiy fayl, uni saqlab qo'ying"],
        ["<b>PDF</b>", "Pochta, Telegram, chop etish", "Animatsiya va video yo'qoladi, tahrirlab bo'lmaydi"],
        ["<b>Video (MP4)</b>", "Animatsiya bilan tayyor ko'rsatuv", "Fayl katta bo'lishi mumkin"],
        ["<b>Упаковать</b>", "Boshqa kompyuterga ko'chirish", "Taqdimot va videolarni bir papkaga yig'adi"],
    ]) +
    shot("exp-2-video.jpg", "<b>12-rasm.</b> \"Создать видео\": sifat (Full HD 1080p), har bir slayd uchun vaqt (5 soniya) tanlanadi.") +
    '<h3 style="margin:1.4rem 0 0.4rem">Qog\'ozga chiqarish (19-dars bilan bog\'liq)</h3>' +
    '<p class="section-desc">Slaydlarni chop etganda ularning har birini alohida varaqqa emas, <b>bir varaqqa 3, 4 yoki 6 tadan</b> joylashtirish qulay: qog\'oz tejaladi va tomoshabinga qo\'lyozma uchun joy qoladi.</p>' +
    shot("exp-3-pechat-maket.jpg", "<b>13-rasm.</b> \"Файл > Печать\" ichida \"Раздаточные материалы\": 1, 2, 3, 4, 6, 9 slayd bir varaqda. Printer sifatida PDF printeri tanlansa, natija PDF fayl bo'ladi.") +
    "<h3 style=\"margin:1.6rem 0 0.4rem\">PowerPoint chop etish paneli: har bir tugma nima qiladi</h3>" +
    "<p class=\"section-desc\">Tugmani bosing: vazifasi, hayotiy misollar va maslahat chiqadi. Bu panel Word va Excel'nikiga o'xshaydi, lekin unda <b>slayd maketi</b> (bir varaqqa nechta slayd) va slayd oralig'i bor.</p>" +
    widget("ppt", "images/panel-powerpoint.png", PPT_SIZE, PPT, "PowerPoint chop etish paneli") +
    "<h3 style=\"margin:1.4rem 0 0.4rem\">Taqdimotda vaziyatga qarab qaysi sozlama</h3>" +
    table(["Vaziyat", "Nimalarni tanlaysiz"], PPT_SITUATIONS)
))

S.append(section(
    "sec-xato", "7-Qism", "Tez-tez uchraydigan xatolar",
    "Amaliy ishdan oldin quyidagilarni tekshiring.",
    table(["Xato", "Nima qilish kerak"], [
        ["Hamma narsa harakatlanadi, o'qib bo'lmaydi", "Faqat asosiy 2-3 joyga animatsiya qoldiring"],
        ["Animatsiya tartibi chalkash", "Ob'ekt yonidagi raqamga qarang, kerak bo'lsa tartibini o'zgartiring"],
        ["Ssilka ishlamayapti", "Slayd-shouni F5 bilan ishga tushiring"],
        ["Video boshqa kompyuterda chiqmadi", "\"Упаковать\" yoki video faylni taqdimot bilan bir papkada olib boring"],
        ["Har slaydda har xil o'tish", "\"Применить ко всем\" tugmasini bosing"],
        ["PDF'da animatsiya yo'q", "Bu normal: PDF'da faqat harakatsiz slaydlar bo'ladi"],
    ])
))

S.append(section(
    "sec-amaliy", "8-Qism", "Amaliy topshiriq",
    "Har bir talaba tayyor taqdimotga animatsiya, o'tish va ssilka qo'shadi (4 variant).",
    downloads([
        ("namuna/Qol_yuvish_tayyor.pptx", "Qol_yuvish_tayyor.pptx", "Boshlang'ich fayl"),
        ("namuna/Qol_yuvish_animatsiya.pptx", "Qol_yuvish_animatsiya.pptx", "Tayyor namuna (animatsiya, o'tish, ssilka)"),
        ("tarqatma/23-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
        ("tarqatma/23-dars - 35 variantli yakuniy ish (talabaga).pdf", "35 ta taqdimot mavzusi", "Yakuniy ish: mavzular jadvali, 1 bet"),
    ])
))

S.append(section(
    "sec-reja", "9-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "Animatsiya va o'tish farqini aytadi", "Namunani ochadi"],
        ["10-30", "Animatsiya", "Effekt, \"По абзацам\", \"Запуск\" ni ko'rsatadi", "Sarlavha va ro'yxatga animatsiya beradi"],
        ["30-45", "O'tish", "Bir xil o'tish va \"Применить ко всем\"", "Hamma slaydga o'tish qo'yadi"],
        ["45-60", "Ssilka", "Ctrl + K bilan slaydga ssilka yasaydi", "Bitta ssilka yasaydi, F5 bilan tekshiradi"],
        ["60-70", "Namoyish va saqlash", "F5, B, Esc va PDF/video eksportini ko'rsatadi", "PDF yasaydi"],
        ["70-90", "Variant", "Tarqatma beradi", "Variantni bajaradi"],
    ]),
    teacher=True
))

S.append(section(
    "sec-baho", "10-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Variantdagi 5 ta talab bo'yicha.",
    table(["Baho", "Shart"], [
        ["5", "Animatsiya (ro'yxat bo'yicha), bir xil o'tish, ishlaydigan ssilka, PDF; ortiqcha effekt yo'q"],
        ["4", "Beshtadan to'rttasi to'g'ri"],
        ["3", "Animatsiya va o'tish bor, ssilka yoki PDF yo'q"],
        ["2", "Faqat bittasi bajarilgan yoki ortiqcha effektlar bilan o'qib bo'lmaydi"],
    ]) +
    "<p class=\"section-desc\" style=\"margin-top:1rem\">Yakuniy ish: talaba jurnaldagi raqami bo'yicha mavzuni oladi va shu mavzuda o'zi taqdimot tayyorlaydi. O'qituvchi ro'yxatida mavzu, F.I.Sh. va baho ustunlari bor.</p>" +
    downloads([("tarqatma/23-dars - 35 variant royxati (o'qituvchi).xlsx", "35 mavzu ro'yxati", "O'qituvchi uchun, xlsx")]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "Animatsiya va o'tishning farqi nimada?", "o": ["Farqi yo'q", "Animatsiya ob'ektni, o'tish butun slaydni almashtirishda ishlaydi", "O'tish ob'ektga, animatsiya slaydga", "Ikkalasi ham fonni o'zgartiradi"], "a": 1,
     "e": "Animatsiya slayd ichidagi ob'ekt uchun, o'tish esa slaydlar almashishi uchun."},
    {"q": "Animatsiyalar qaysi yorliqda?", "o": ["Вставка", "Анимация", "Переходы", "Вид"], "a": 1,
     "e": "Animatsiya yorlig'ida effektlar va \"Запуск\" sozlamalari bor."},
    {"q": "Ob'ekt yonidagi raqam nimani bildiradi?", "o": ["Shrift o'lchami", "Animatsiyaning tartib raqami", "Slayd raqami", "Rasm o'lchami"], "a": 1,
     "e": "Raqam animatsiyalar qaysi tartibda ishlashini ko'rsatadi."},
    {"q": "\"Запуск: По щелчку\" nimani bildiradi?", "o": ["Avtomatik boshlanadi", "Siz bosganingizda boshlanadi", "Hech qachon ishlamaydi", "Faqat oxirida ishlaydi"], "a": 1,
     "e": "Ma'ruzachi bosganda boshlanadi, tezlikni o'zi boshqaradi."},
    {"q": "Hamma slaydga bir xil o'tish berish uchun qaysi tugma bosiladi?", "o": ["Просмотр", "Применить ко всем", "Параметры", "Звук"], "a": 1,
     "e": "\"Применить ко всем\" tanlangan o'tishni barcha slaydlarga qo'llaydi."},
    {"q": "Giperbog'lanish oynasini ochadigan tugmalar?", "o": ["Ctrl + H", "Ctrl + K", "Ctrl + L", "Ctrl + J"], "a": 1,
     "e": "Ctrl + K: \"Вставка гиперссылки\" oynasi."},
    {"q": "Taqdimotni boshidan ko'rsatadigan tugma?", "o": ["F1", "F5", "F7", "F12"], "a": 1,
     "e": "F5: boshidan. Shift + F5: joriy slayddan."},
    {"q": "Namoyish vaqtida ekranni vaqtincha qoraytirish uchun qaysi tugma bosiladi?", "o": ["B", "Z", "Q", "T"], "a": 0,
     "e": "B: ekran qorayadi, yana B bosilsa qaytadi."},
    {"q": "PDF formatga saqlangan taqdimotda nima yo'qoladi?", "o": ["Matn", "Animatsiya va video", "Rasm", "Slayd soni"], "a": 1,
     "e": "PDF faqat harakatsiz slaydlar."},
    {"q": "Taqdimotga havola qilib qo'yilgan video boshqa kompyuterda ham ochilishi uchun nima qilinadi?", "o": ["Hech narsa", "\"Упаковать\" yoki video faylni taqdimot bilan bir papkada olib borish", "Faylning nomini o'zgartirish", "Fonni almashtirish"], "a": 1,
     "e": "Havola qilib qo'yilgan video taqdimotdan tashqarida, alohida fayl bo'lib qoladi, shuning uchun u ham ko'chiriladi."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-farq", "1. Farqi", False), ("sec-anim", "2. Animatsiya", False), ("sec-otish", "3. O'tish", False),
         ("sec-link", "4. Ssilka", False), ("sec-show", "5. Namoyish", False), ("sec-saqlash", "6. Saqlash", False),
         ("sec-xato", "7. Xatolar", False), ("sec-amaliy", "8. Amaliy ish", False),
         ("sec-reja", "9. Dars rejasi", True), ("sec-baho", "10. Baholash", True)]

PAGE = {
    "n": 23, "title": "PowerPoint 3: animatsiya va namoyish", "short": "PowerPoint 3",
    "cover": "PowerPoint 3:<br>animatsiya va namoyish",
    "badge": "23-Dars • PowerPoint 3",
    "hero_title": "<span>PowerPoint</span> 3: animatsiya, o'tish, ssilka va namoyish",
    "hero_desc": "Taqdimotni jonlantirish: <strong>animatsiya</strong>, slaydlar orasidagi <strong>o'tish</strong>, <strong>giperbog'lanish</strong>, namoyishni boshqarish va uni <strong>PDF, video</strong> yoki chop etish ko'rinishida saqlash. Hamma rasm haqiqiy PowerPoint'dan olingan.",
    "desc": "PowerPoint'da animatsiya, slayd o'tishlari, giperbog'lanish, slayd-shou, PDF va video saqlash.",
    "color": "#fb923c", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "11-Qism",
}

VARIANTS = [
    {"intro": "Fayl: Qol_yuvish_tayyor.pptx. Yangi nom: Familiya_23_1.pptx",
     "tasks": ["3-slaydning ro'yxatiga <b>Выцветание</b> effektini bering va <b>По абзацам</b> ni tanlang.",
               "Hamma slaydga <b>Проявление</b> o'tishini <b>Применить ко всем</b> bilan qo'llang.",
               "F5 bilan namoyishni oxirigacha ko'rib chiqing.",
               "Taqdimotni PDF qiling: Familiya_23_1.pdf"],
     "answers": ["Animatsiya raqamlari soni:", "PDF betlar soni:"]},
    {"intro": "Fayl: Qol_yuvish_tayyor.pptx. Yangi nom: Familiya_23_2.pptx",
     "tasks": ["1-slaydning sarlavhasiga <b>Вылет</b> effekti bering, boshlanishi <b>После предыдущей</b>.",
               "Hamma slaydga <b>Сдвиг</b> o'tishini qo'llang.",
               "6-slayddagi matnni 1-slaydga o'tkazadigan ssilka yasang (<b>Ctrl + K</b>).",
               "Ssilkani F5 rejimida bosib tekshiring."],
     "answers": ["Ssilka qaysi slaydga:", "Ishladimi:"]},
    {"intro": "Fayl: Qol_yuvish_tayyor.pptx. Yangi nom: Familiya_23_3.pptx",
     "tasks": ["3-slayddagi rasmga <b>Появление</b> effekti bering.",
               "O'tish davomiyligini <b>0,70</b> qiling va hamma slaydga qo'llang.",
               "2-slayddan 4-slaydga o'tadigan ssilka yasang.",
               "F5 va <b>B</b> tugmasini sinab, yozing: B nima qiladi?"],
     "answers": ["B tugmasi:", "O'tish davomiyligi:"]},
    {"intro": "Fayl: Qol_yuvish_tayyor.pptx. Yangi nom: Familiya_23_4.pptx",
     "tasks": ["Hamma animatsiyani sinab, faqat <b>3 tadan ko'p bo'lmagan</b> eng kerakligini qoldiring.",
               "<b>Файл > Печать</b> da \"3 слайда\" maketini tanlang, printer: Microsoft Print to PDF.",
               "Natijani PDF qiling: Familiya_23_4_tarqatma.pdf",
               "Chop etilganda qog'ozning nechta varag'i chiqishini yozing."],
     "answers": ["Qoldirilgan animatsiyalar:", "Varaqlar soni:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "23-dars - variantlar (talabaga).pdf", "23", "PowerPoint 3: animatsiya va namoyish", VARIANTS)
    print("tayyor")
