# -*- coding: utf-8 -*-
"""21-dars: PowerPoint 1 - taqdimot yaratish, slayd, maket, dizayn, matn."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402

ICON = '<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>'

S = []

S.append(section(
    "sec-nima", "1-Qism", "Taqdimot nima va qachon kerak",
    "<strong>Taqdimot</strong> — ketma-ket ko'rsatiladigan <strong>slaydlar</strong> to'plami. U gapirayotgan odamga yordam beradi: asosiy fikrni ekranda ko'rsatadi, qolganini ma'ruzachi og'zaki aytadi.",
    table(["Vaziyat", "Taqdimot nima uchun"], [
        ["Referat yoki mustaqil ishni himoya qilish", "Asosiy fikr va raqamlar ekranda"],
        ["Bemorlar uchun suhbat (gigiena, parhez)", "Rasm va qisqa qoidalar tushunarli bo'ladi"],
        ["Bo'lim yig'ilishi, konferensiya", "Hisobotni qisqa va ko'rgazmali ko'rsatish"],
    ]) +
    callout("", "Eng katta xato: slaydga <b>butun matnni</b> yozib qo'yish va uni o'qib chiqish. Slayd — eslatma, hujjat emas.")
))

S.append(section(
    "sec-oyna", "2-Qism", "PowerPoint oynasi",
    "Namuna fayl: <strong>Qol_yuvish.pptx</strong> (5 slayd, hali bezatilmagan). Quyidagi oynalar haqiqiy PowerPoint'dan olingan.",
    shot("pp-1-oyna.jpg", "<b>1-rasm.</b> PowerPoint oynasi. <b>Chapda</b> slaydlar paneli (kichik nusxalar), <b>o'rtada</b> tanlangan slayd, <b>pastda</b> izoh maydoni. Yuqorida yorliqlar: Главная, Вставка, Конструктор, Переходы, Анимация, Слайд-шоу va boshqalar.") +
    table(["Yorliq", "Nima uchun", "Qaysi darsda"], [
        ["<b>Главная</b>", "Yangi slayd, maket, shrift, abzats", "Bugun"],
        ["<b>Конструктор</b>", "Tayyor dizayn (tema), ranglar, fonlar", "Bugun"],
        ["<b>Вставка</b>", "Rasm, jadval, diagramma, shakl, video", "22-dars"],
        ["<b>Переходы va Анимация</b>", "Slaydlar almashishi va harakatlar", "23-dars"],
        ["<b>Слайд-шоу</b>", "Namoyishni boshlash", "23-dars"],
    ])
))

S.append(section(
    "sec-slayd", "3-Qism", "Yangi slayd va maket",
    "<strong>Maket</strong> — slayddagi joylashuv shabloni: sarlavha qayerda, matn qayerda, rasm uchun joy bormi. Maket tanlansa, matn qutilari tayyor bo'ladi, ularni qo'lda chizish shart emas.",
    steps(
        "<b>Главная</b> yorlig'ida <b>Создать слайд</b> tugmasi ostidagi strelkani bosing. Maketlar ro'yxati chiqadi.",
        "Kerakli maketni tanlang. Eng ko'p ishlatiladigani: <b>Заголовок и объект</b> (sarlavha va ro'yxat).",
        "Keyin maketni almashtirish kerak bo'lsa, shu slaydda <b>Макет</b> tugmasini bosing va boshqasini tanlang."
    ) +
    shots(("pp-2-yangi-slayd.jpg", "<b>2-rasm.</b> \"Создать слайд\": yangi slayd shu maketda qo'shiladi."),
          ("pp-3-maket.jpg", "<b>3-rasm.</b> \"Макет\": joriy slayd maketini almashtiradi.")) +
    table(["Maket", "Qachon ishlatiladi"], [
        ["Титульный слайд", "Birinchi slayd: mavzu va muallif"],
        ["<b>Заголовок и объект</b>", "Oddiy slayd: sarlavha + ro'yxat"],
        ["Заголовок раздела", "Katta bo'limni ajratish"],
        ["Два объекта / Сравнение", "Ikki ustun yoki taqqoslash"],
        ["Только заголовок", "Rasm yoki sxema qo'yiladigan slayd"],
        ["Пустой слайд", "Hamma narsani o'zingiz joylashtirasiz"],
    ]) +
    callout("good", "Yangi slayd tez qo'shish: " + kc("Ctrl + M") + ". Slaydni nusxalash: " + kc("Ctrl + D") + " (chap paneldagi slayd tanlangan bo'lsa).")
))

S.append(section(
    "sec-dizayn", "4-Qism", "Dizayn: tema tanlash",
    "Tema butun taqdimotning <strong>rangi, shrifti va fonini</strong> bir marta o'zgartiradi. Har bir slaydni alohida bo'yash shart emas.",
    steps(
        "<b>Конструктор</b> yorlig'iga o'ting.",
        "<b>Темы</b> qatoridan bittasini bosing. Tema hamma slaydga qo'llanadi.",
        "Ranglar yoqmasa, o'ng tomondagi <b>Варианты</b> va <b>Цвета</b> tugmalaridan boshqa rang tanlang."
    ) +
    shots(("pp-4-konstruktor.jpg", "<b>4-rasm.</b> \"Конструктор\" yorlig'i, chapda temalar qatori."),
          ("pp-5-tema.jpg", "<b>5-rasm.</b> Tema bosildi: hamma slaydning foni va shrifti birdan o'zgardi.")) +
    table(["Qoida", "Nima uchun"], [
        ["Fon va matn <b>kontrast</b> bo'lsin (to'q fonda och matn yoki aksincha)", "Orqa qatordan ham o'qiladi"],
        ["Butun taqdimotda <b>bitta tema</b>", "Har xil dizayn chalkashtiradi"],
        ["Haddan ortiq bezakli temadan qoching", "Bezak fikrni bosib ketadi"],
        ["Proyektorda to'q fon ko'pincha yaxshi ko'rinadi, qog'ozga chiqarilsa och fon tejaydi", "Chop etish rejasiga qarab tanlang"],
    ])
))

S.append(section(
    "sec-matn", "5-Qism", "Matn: ekranda nimani yozamiz",
    "Slayddagi matn <strong>qisqa</strong> bo'lishi kerak. Quyidagi qoidalar 90 foiz taqdimotni yaxshilaydi.",
    table(["Qoida", "Qiymat"], [
        ["Bitta slaydda bitta fikr", "Sarlavha shu fikrni aytsin"],
        ["Qatorlar soni", "4-6 qator, ortiq emas"],
        ["Bir qatorda so'zlar", "6-8 so'z"],
        ["Shrift o'lchami", "Matn kamida <b>24</b>, sarlavha <b>36-44</b>"],
        ["Shrift turi", "Bitta turdagi: 2 tadan ko'p emas"],
        ["Katta harf bilan yozish", "Faqat qisqa sarlavhada, butun matnni emas"],
    ]) +
    '<p class="section-desc" style="margin-top:1rem">Shrift o\'lchamini tezda o\'zgartirish: matnni belgilang va ' + kc("Ctrl + Shift + >") + ' (kattalashtirish) yoki ' + kc("Ctrl + Shift + <") + ' (kichraytirish) bosing.</p>' +
    shot("pp-7-matn-slayd.jpg", "<b>6-rasm.</b> Yaxshi slayd namunasi: sarlavha va 6 ta qisqa qator, matn katta va fon bilan kontrast. Har bir qator bitta amal.") +
    callout("warn", "Tibbiy taqdimotda raqam, doza yoki bemor ma'lumotini ekranda ko'rsatayotgan bo'lsangiz, <b>manbani tekshiring</b>. Bemorning ismi va tashxisi ochiq taqdimotga yozilmaydi.")
))

S.append(section(
    "sec-tartib", "6-Qism", "Slaydlarni tartibga solish",
    "Taqdimot tayyor bo'lgach, slaydlar ketma-ketligini <strong>Сортировщик слайдов</strong> rejimida ko'rish qulay.",
    steps(
        "<b>Вид</b> yorlig'ini ochib, <b>Сортировщик слайдов</b> tugmasini bosing.",
        "Slaydni <b>sudrab</b> boshqa joyga qo'ysangiz, tartib o'zgaradi.",
        "Keraksiz slaydni tanlab <b>Delete</b> bosing. Qaytarish: " + kc("Ctrl + Z"),
        "<b>Обычный</b> tugmasi oddiy ko'rinishga qaytaradi."
    ) +
    shot("pp-6-sortirovshik.jpg", "<b>7-rasm.</b> Slaydlar saralagichi: hamma slayd bir ekranda. Tartibni o'zgartirish va umumiy dizaynni tekshirish uchun qulay.")
))

S.append(section(
    "sec-xato", "7-Qism", "Tez-tez uchraydigan xatolar",
    "Bu xatolar talabalarda eng ko'p uchraydi.",
    table(["Xato", "Nima qilish kerak"], [
        ["Slaydga butun matn yozilgan", "Asosiy so'zlarni qoldiring, qolganini og'zaki ayting"],
        ["Shrift juda kichik (14-16)", "Kamida 24 qiling; sig'masa, matnni qisqartiring"],
        ["Har slaydda har xil rang va shrift", "Konstruktor > bitta tema tanlang"],
        ["Matn qutisini o'zi chizdim, tekis emas", "Maket tanlang: joylashuv tayyor bo'ladi"],
        ["Fon bilan matn rangi o'xshash", "Kontrastli tema yoki rang tanlang"],
        ["Fayl nomi \"Taqdimot1\"", "Familiya_21_mavzu.pptx deb saqlang"],
    ])
))

S.append(section(
    "sec-amaliy", "8-Qism", "Amaliy topshiriq",
    "Har bir talaba o'z mavzusida <strong>5 slaydli</strong> taqdimot yasaydi (4 variant).",
    downloads([
        ("namuna/Qol_yuvish.pptx", "Qol_yuvish.pptx", "Namuna, 5 slayd"),
        ("tarqatma/21-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
    ]) +
    callout("", "Talabaga tayyor namunani ochib, uning ustida mashq qilish ruxsat. Keyin o'z mavzusida noldan yasaydi.")
))

S.append(section(
    "sec-reja", "9-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "Taqdimot nima ekanini tushuntiradi", "Namunani ochadi"],
        ["10-25", "Oyna va maket", "Yangi slayd va maketni ko'rsatadi", "3 ta slayd qo'shadi, maketlarni almashtiradi"],
        ["25-40", "Dizayn", "Mavzuni tanlashni ko'rsatadi", "Tema va rang tanlaydi"],
        ["40-55", "Matn", "Qoidalarni aytadi, yaxshi/yomon slaydni solishtiradi", "Slaydlarni qisqartiradi, shriftni 24+ qiladi"],
        ["55-90", "Variant", "Tarqatma beradi", "O'z mavzusida 5 slayd yasaydi"],
    ]),
    teacher=True
))

S.append(section(
    "sec-baho", "10-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Variantdagi 5 ta talab bo'yicha.",
    table(["Baho", "Shart"], [
        ["5", "5 slayd, bitta tema, maketlar to'g'ri, shrift 24+, fayl nomi to'g'ri"],
        ["4", "4 ta talab bajarilgan"],
        ["3", "Slaydlar bor, lekin dizayn yoki shrift qoidasi buzilgan"],
        ["2", "3 slaydgacha, tema qo'llanmagan"],
    ]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "Taqdimot nima?", "o": ["Bitta uzun hujjat", "Ketma-ket ko'rsatiladigan slaydlar to'plami", "Jadval", "Rasm arxivi"], "a": 1,
     "e": "Taqdimot slaydlardan iborat, ma'ruzachiga yordam beradi."},
    {"q": "Yangi slayd tez qo'shadigan tugmalar qaysi?", "o": ["Ctrl + N", "Ctrl + M", "Ctrl + S", "Ctrl + P"], "a": 1,
     "e": "Ctrl + M: PowerPoint'da yangi slayd qo'shadi."},
    {"q": "Maket nima?", "o": ["Slayd rangi", "Slayddagi joylashuv shabloni", "Animatsiya", "Fayl turi"], "a": 1,
     "e": "Maket sarlavha, matn va rasm joylarini belgilaydi."},
    {"q": "Hamma slaydning rangi va shriftini birdan o'zgartirish uchun qaysi yorliqqa o'tiladi?", "o": ["Вставка", "Конструктор", "Рецензирование", "Слайд-шоу"], "a": 1,
     "e": "Конструктор yorlig'idagi Темы butun taqdimotga qo'llanadi."},
    {"q": "Slayddagi matn uchun tavsiya etilgan eng kichik shrift?", "o": ["10", "14", "24", "8"], "a": 2,
     "e": "24 pt va undan katta: orqa qatordan o'qiladi."},
    {"q": "Bitta slaydda nechta qator yozish tavsiya etiladi?", "o": ["15-20", "4-6", "30", "Cheklov yo'q"], "a": 1,
     "e": "4-6 qator. Ko'p matn o'qilmaydi."},
    {"q": "Slaydlar tartibini tez o'zgartirish uchun qaysi rejim qulay?", "o": ["Сортировщик слайдов", "Режим чтения", "Страницы заметок", "Обычный"], "a": 0,
     "e": "Saralagichda hamma slayd ko'rinadi va ularni sudrab joyini almashtirish mumkin."},
    {"q": "Matn va fon rangi o'xshash bo'lsa nima bo'ladi?", "o": ["Chiroyli ko'rinadi", "Matn o'qilmaydi", "Hech narsa o'zgarmaydi", "Slayd o'chadi"], "a": 1,
     "e": "Kontrast bo'lmasa matn fonga qo'shilib ketadi."},
    {"q": "Ochiq taqdimotga nima yozilmaydi?", "o": ["Mavzu nomi", "Bemorning ismi va tashxisi", "Gigiena qoidasi", "Manba nomi"], "a": 1,
     "e": "Shaxsiy tibbiy ma'lumot tarqatilmaydi."},
    {"q": "Qaysi fayl nomi to'g'ri?", "o": ["Taqdimot1.pptx", "yangi.pptx", "Aliyev_21_qol_yuvish.pptx", "1.pptx"], "a": 2,
     "e": "Familiya, dars raqami va mavzu ko'rsatilgan nomni keyin oson topasiz."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-nima", "1. Taqdimot", False), ("sec-oyna", "2. Oyna", False), ("sec-slayd", "3. Slayd va maket", False),
         ("sec-dizayn", "4. Dizayn", False), ("sec-matn", "5. Matn", False), ("sec-tartib", "6. Tartib", False),
         ("sec-xato", "7. Xatolar", False), ("sec-amaliy", "8. Amaliy ish", False),
         ("sec-reja", "9. Dars rejasi", True), ("sec-baho", "10. Baholash", True)]

PAGE = {
    "n": 21, "title": "PowerPoint 1: taqdimot yaratish", "short": "PowerPoint 1",
    "cover": "PowerPoint 1:<br>taqdimot yaratish",
    "badge": "21-Dars • PowerPoint 1",
    "hero_title": "<span>PowerPoint</span> 1: slayd, maket, dizayn va matn",
    "hero_desc": "Birinchi darsda taqdimotning asosi: <strong>yangi slayd</strong> qo'shish, <strong>maket</strong> va <strong>tema</strong> tanlash, slayddagi matnni to'g'ri yozish va slaydlar tartibini sozlash. Hamma rasm haqiqiy PowerPoint'dan olingan.",
    "desc": "PowerPoint'da taqdimot yaratish: slayd, maket, tema, matn qoidalari, slaydlarni tartiblash.",
    "color": "#fb923c", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "11-Qism",
}

VARIANTS = [
    {"intro": "Mavzu: \"Arterial qon bosimini o'lchash\". Fayl: Familiya_21_1.pptx",
     "tasks": ["Titulli slayd + 4 ta oddiy slayd (jami 5).", "<b>Конструктор</b>dan bitta tema tanlang (hamma slaydda bir xil).",
               "Maketlar: 1-slayd Titulli, qolganlari \"Заголовок и объект\". Bitta slaydni \"Только заголовок\"ga o'zgartirib ko'ring.",
               "Matn kamida 24 shriftda, har slaydda 6 qatordan ortiq emas."],
     "answers": ["Tanlangan tema nomi:", "Eng qisqa slayd:"]},
    {"intro": "Mavzu: \"Sog'lom ovqatlanish\". Fayl: Familiya_21_2.pptx",
     "tasks": ["5 slayd yarating: mavzu, 3 ta qoida, xulosa.", "Temani tanlang va <b>Варианты</b> orqali rangini o'zgartiring.",
               "<b>Сортировщик слайдов</b>da 2 va 3-slaydlar o'rnini almashtiring.",
               "Fayl nomi: Familiya_21_2.pptx"],
     "answers": ["Almashgan slaydlar:", "Rang varianti:"]},
    {"intro": "Mavzu: \"Gripp profilaktikasi\". Fayl: Familiya_21_3.pptx",
     "tasks": ["5 slayd: mavzu, belgilar, profilaktika, qachon shifokorga, xulosa.", "Temani qo'llang va hamma slaydda tekshiring.",
               "Qolgan slaydlardan biriga <b>Два объекта</b> maketini qo'llang.",
               "Matn va fon rangi kontrastini tekshiring."],
     "answers": ["Maket:", "Kontrast yetarlimi:"]},
    {"intro": "Mavzu: \"Birinchi yordam\". Fayl: Familiya_21_4.pptx",
     "tasks": ["5 slayd: mavzu, qon ketishi, kuyish, hushdan ketish, xulosa.", "Tema tanlang, sarlavhalarni 36 shriftdan kichik qilmang.",
               "Slayd nusxasi: 2-slaydni <b>Ctrl + D</b> bilan nusxalang va keraksiz nusxani o'chiring.",
               "Hamma slaydda bir qatorda 8 so'zdan oshmasin."],
     "answers": ["Sarlavha shrifti:", "Slayd soni oxirida:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "21-dars - variantlar (talabaga).pdf", "21", "PowerPoint 1: taqdimot yaratish", VARIANTS)
    print("tayyor")
