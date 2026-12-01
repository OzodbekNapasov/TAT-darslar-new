from kit import *

N = 17
TITLE = "17-Dars: Diagrammalar va sparklaynlar — ma’lumotni rasmga aylantirish"
DESC = "Excel diagrammalari: grafik, doiraviy, ustunli, sarlavha va o‘q nomlari, foiz yorliqlari va sparklaynlar."
KICKER = "17-mavzu • Microsoft Excel • 6-dars"
SPLASH = "Diagrammalar va sparklaynlar:<br>sonlarni rasmga aylantiramiz"
NAV = "Diagrammalar va sparklaynlar"
H1 = "<span>Diagrammalar</span> va sparklaynlar: sonlarni rasmga aylantiramiz"
HERO = ("Harorat varag‘ida 30 ta son bor, lekin <strong>isitma qachon ko‘tarilgani</strong> darhol ko‘rinmaydi. <b>Diagramma</b> shuni bir qarashda ko‘rsatadi. "
        "Bu darsda <b>grafik</b>, <b>doiraviy</b> va <b>ustunli</b> diagrammani hamda katak ichidagi mitti <b>sparklayn</b>ni yasaymiz. Hamma rasmlar — <b>haqiqiy Excel</b>dan.")

SECTIONS = []

SECTIONS.append(("sec-which", "Qaysi diagramma", "Qaysi diagramma qachon kerak?",
 "Diagrammani <b>ma’lumot turiga</b> qarab tanlang.",
 table(["Diagramma", "Rus nomi", "Qachon ishlatiladi", "Tibbiy misol"],
       [["<b>Grafik</b>", "График", "Vaqt bo‘yicha o‘zgarish (dinamika)", "Bemorning 5 kunlik harorati"],
        ["<b>Doiraviy</b>", "Круговая", "Butunning <b>ulushlari</b> (foizlar)", "Bemorlarning bo‘limlar bo‘yicha ulushi"],
        ["<b>Ustunli</b>", "Гистограмма", "Bir necha qiymatni <b>solishtirish</b>", "Har bo‘limdagi bemorlar soni"],
        ["<b>Sparklayn</b>", "Спарклайн", "Katak ichidagi mitti grafik", "Har bemor harorati chizig‘i yonma-yon"]])
 + fig("17-xom.png", "Boshlang‘ich jadval: yuqorida 6 ta bemorning 5 kunlik harorati, pastda bo‘limlar bo‘yicha bemorlar soni (A11:B16). <b>Dinamika</b> ustuni hozircha bo‘sh.")))

SECTIONS.append(("sec-line", "Grafik", "Grafik diagramma (1 bemor harorati)",
 "<b>Qodirova Shahnoza</b>ning 5 kunlik harorati: 3-kuni ko‘tarilib, keyin pasaygan.",
 grid2(opcard("📈", "green", "Qadamlar", [("mouse", "1", "<b>A3:F4</b> ni belgilang (sarlavha qatori + bemor qatori)"),
                                          ("mouse", "2", "<b>Вставка › Диаграммы</b> → <b>График</b>"),
                                          ("mouse", "3", "Diagramma sarlavhasini bosib yozing"),
                                          ("mouse", "4", "Diagramma yonidagi <b>+</b> tugmasi → <b>Названия осей</b> → o‘qlarga nom bering")]))
 + xz([
   {"img": "17-grafik.png", "rect": [117, 303, 402, 44], "t": "Manba: belgilangan katak diapazoni", "en": "Source Data / Исходные данные",
    "h": "Diagramma <b>belgilangan kataklardan</b> yasaladi: A3:F4 — kun nomlari va Qodirovaning harorati. Rangli ramkalar Excel qaysi kataklarni olganini ko‘rsatadi."},
   {"img": "17-grafik.png", "rect": [330, 68, 330, 95], "t": "Вставка › Диаграммы", "en": "Insert › Charts",
    "h": "Diagramma turlari shu guruhda: ustunli, grafik, doiraviy, gorizontal... Ustiga sichqonchani olib borsangiz — ko‘rinishi chiqadi."},
   {"img": "17-grafik.png", "rect": [740, 292, 335, 34], "t": "Diagramma sarlavhasi", "en": "Chart Title / Название диаграммы",
    "h": "Sarlavha diagrammani <b>nima haqida</b> ekanini aytadi. Ustiga ikki marta bosib o‘zgartiring."},
   {"img": "17-grafik.png", "rect": [680, 330, 30, 270], "t": "Vertikal o‘q nomi", "en": "Axis Title / Название оси",
    "h": "Vertikal o‘q: <b>Harorat, °C</b>. O‘q nomi birlikni ko‘rsatadi — bo‘lmasa son nimani anglatishi noma’lum."},
   {"img": "17-grafik.png", "rect": [740, 335, 350, 245], "t": "Grafik chizig‘i", "en": "Line / Линия",
    "h": "Harorat 3-kuni <b>38,5</b> ga ko‘tarilgan (eng yuqori nuqta), 4-kuni pasaygan. Ko‘tarilish va pasayish chiziqda yaqqol ko‘rinadi."},
   {"img": "17-grafik.png", "rect": [885, 580, 55, 22], "t": "Gorizontal o‘q nomi", "en": "Horizontal Axis Title",
    "h": "Gorizontal o‘q: <b>Kun</b>. Qiymatlar 1-kun ... 5-kun deb belgilangan."},
  ], label="Grafik diagramma")))

SECTIONS.append(("sec-pie", "Doiraviy", "Doiraviy diagramma va foizlar",
 "Bo‘limlar bo‘yicha bemorlar ulushi. Eng ko‘p bemor — <b>Nevrologiya (40%)</b>.",
 fig("17-krug.png", "<b>A11:B16</b> belgilab <b>Вставка › Круговая</b>. Foizlar uchun <b>Подписи данных</b> yoqilgan va «Показывать значение» o‘rniga «<b>доли</b>» (foiz) tanlangan.")
 + grid2(opcard("🥧", "blue", "Foiz yorliqlari", [("mouse", "1", "Diagrammani tanlang"),
                                                   ("mouse", "2", "<b>+</b> tugmasi → <b>Подписи данных</b> belgisi"),
                                                   ("mouse", "3", "Yorliqni o‘ng tugma bilan bosing → <b>Формат подписей данных</b> → <b>Доли</b> (foiz) ni belgilang")]))
 + callout(("Diqqat:", "doiraviy diagramma <b>bitta qator</b> ma’lumot uchun (ulushlar yig‘indisi 100%). Vaqt bo‘yicha o‘zgarish uchun uni ishlatmang — grafik kerak."))))

SECTIONS.append(("sec-col", "Ustunli", "Ustunli diagramma (solishtirish)",
 "Bir nechta qiymatni yonma-yon solishtirish uchun eng qulay.",
 fig("17-ustun.png", "<b>A11:B16</b> bo‘yicha <b>Гистограмма</b>: Nevrologiya (28) boshqalardan sezilarli ko‘p. Qiymat balandligi — ustun balandligi.")
 + callout(("Maslahat:", "ustunlar nomlari uzun bo‘lsa, diagrammani kengaytiring yoki <b>Столбчатая</b> o‘rniga gorizontal turni tanlang."))))

SECTIONS.append(("sec-spark", "Sparklayn", "Sparklayn: katak ichidagi grafik",
 "Har bir bemorning harorat chizig‘ini <b>bitta katakda</b> ko‘rish.",
 fig("17-sparklayn.png", "<b>G4:G9</b> da sparklaynlar: <b>Вставка › Спарклайны › График</b>, diapazon <code>B4:F9</code>. <b>Eng yuqori nuqta</b> qizil rangda belgilangan (Конструктор › Максимальная точка).")
 + grid2(opcard("✨", "green", "Qadamlar", [("mouse", "1", "<b>G4:G9</b> ni belgilang"),
                                           ("mouse", "2", "<b>Вставка › Спарклайны › График</b>"),
                                           ("mouse", "3", "«Диапазон данных» ga <code>B4:F9</code> yozing → <b>OK</b>"),
                                           ("mouse", "4", "<b>Конструктор › Максимальная точка</b> — eng yuqori nuqta belgilanadi")]))
 + callout(("Farqi:", "oddiy diagramma — alohida <b>obyekt</b> (varaq ustida suzadi). Sparklayn — <b>katak ichida</b>, jadval bilan birga ko‘chadi va kattalashadi."))))

QUIZ = [
 ["Vaqt bo‘yicha o‘zgarishni (harorat, qon bosimi) ko‘rsatish uchun?", ["Doiraviy", "Grafik", "Ustunli", "Hech biri"], 1, "Dinamika uchun — grafik."],
 ["Bo‘limlar bo‘yicha bemorlar <b>ulushini</b> ko‘rsatish uchun?", ["Grafik", "Doiraviy", "Sparklayn", "Jadval"], 1, "Butunning qismlari — doiraviy."],
 ["Bir necha bo‘limni <b>solishtirish</b> uchun?", ["Ustunli", "Doiraviy", "Spark", "Chiziq"], 0, "Ustunli diagramma."],
 ["Diagramma yasash uchun qaysi yorliqdan foydalaniladi?", ["Главная", "Вставка", "Вид", "Данные"], 1, "<b>Вставка › Диаграммы</b>."],
 ["Diagramma yonidagi <b>+</b> tugmasi nima uchun?", ["Faylni saqlash", "Sarlavha, o‘q nomlari, yorliq kabi elementlarni qo‘shish", "Chop etish", "Diagrammani o‘chirish"], 1, "Elementlar ro‘yxati shu tugma ostida."],
 ["Doiraviy diagrammada foizlarni ko‘rsatish?", ["Подписи данных › доли", "Фильтр", "Закрепить", "Сортировка"], 0, "<b>Подписи данных</b> va foiz (<b>доли</b>)."],
 ["Sparklayn qayerda joylashadi?", ["Alohida varaqda", "Katak ichida", "Diagramma ustida", "Fayl nomida"], 1, "Katak ichida, jadval bilan birga."],
 ["Sparklaynda eng yuqori nuqtani belgilash?", ["Конструктор › Максимальная точка", "Данные › Фильтр", "Главная › Шрифт", "Вид › Масштаб"], 0, "Конструктор yorlig‘i."],
 ["O‘q nomi (masalan «Harorat, °C») nima uchun kerak?", ["Chiroyli", "Son nimani bildirishi ko‘rinadi", "Majburiy emas, foydasi yo‘q", "Rang berish"], 1, "O‘q nomisiz son nimaligi noma’lum."],
 ["Diagramma ma’lumotni qaysi kataklardan oladi?", ["Hamma varaqdan", "Belgilangan kataklardan", "Faqat birinchi qatordan", "Tasodifiy"], 1, "Avval kataklarni belgilang, so‘ng diagramma tanlang."],
]

PRACTICE = dict(
  start=True,
  vars=[("Bemorlar harorati (°C)", "Bemor · 1–5 kun · Dinamika", "grafik, doiraviy, sparklayn"),
        ("Qon bosimi", "Bemor · 1–5 kun · Dinamika", "grafik, doiraviy, sparklayn"),
        ("Bo‘limlarga bemorlar", "Bo‘lim · 5 kunlik bemorlar soni", "ustunli, doiraviy, sparklayn"),
        ("Dorilar sarfi", "Dori · 5 kunlik sarf", "ustunli, doiraviy, sparklayn")],
  steps=["<b>Boshlang‘ich fayl</b>ni oching, o‘z variantingiz varag‘ini tanlang.",
         "Birinchi qator (bemor) uchun <b>chiziqli diagramma</b> qo‘shing: belgilang → <b>Вставка › Диаграммы › График</b>.",
         "Diagrammaga <b>sarlavha</b> yozing, <b>+</b> tugmasi orqali <b>o‘q nomlari</b>ni qo‘shing.",
         "<b>A11:B16</b> bo‘yicha <b>doiraviy diagramma</b> qo‘shing, <b>foiz yorliqlari</b>ni ko‘rsating.",
         "<b>G4:G9</b> ga <b>sparklayn</b> qo‘ying: <b>Вставка › Спарклайны › График</b>, diapazon <code>B4:F9</code>.",
         "Sparklaynda <b>eng yuqori nuqta</b>ni belgilang (<b>Конструктор › Максимальная точка</b>).",
         "Faylni <b>Familiya_17-dars.xlsx</b> nomi bilan saqlang."],
  rubric=[["Grafik diagramma to‘g‘ri manbadan yasalgan", "1", "diagrammani tanlab diapazon rangli ramkada"],
          ["Sarlavha va o‘q nomlari bor", "1", "diagrammada ko‘rinadi"],
          ["Doiraviy diagramma, foizlar ko‘rsatilgan", "1", "yorliqlarda % belgisi"],
          ["Sparklaynlar G4:G9 da", "1", "har katakda mitti grafik"],
          ["Eng yuqori nuqta belgilangan, fayl nomi to‘g‘ri", "1", "sparklaynda rangli nuqta"]],
)

TEACHER = dict(
  plan_intro="Dars <b>80 daqiqa</b>. Talabalar boshlang‘ich fayl bilan ishlaydi — asosiy vazifa <b>to‘g‘ri diagramma turini tanlash</b> va uni tushunarli qilish (sarlavha, o‘q nomi, foiz).",
  plan=[["0–10", "Takrorlash", "Saralash, filtr, shartli formatlash", "Javob beradi"],
        ["10–25", "Diagramma turlari", "Jadvaldan: qachon qaysi diagramma", "Misollarni muhokama qiladi"],
        ["25–45", "Grafik va doiraviy", "Xaritadagi bo‘laklarni ko‘rsatadi; sarlavha, o‘q nomi, foiz", "Diagramma yasaydi"],
        ["45–55", "Sparklayn", "Qadamlar, eng yuqori nuqta", "G4:G9 ga sparklayn qo‘yadi"],
        ["55–60", "Trenajyor", "10 ta savol", "Yechadi"],
        ["60–80", "Amaliy ish", "Variantlarni tarqatadi", "Variantni bajaradi"]],
  say=[("Albatta aytib o‘ting", [
         "Diagramma turi <b>ma’lumot turiga</b> bog‘liq: dinamika — grafik, ulush — doiraviy, solishtirish — ustunli.",
         "Har diagrammada <b>sarlavha</b>; o‘qlarda <b>nom</b> (birlik bilan).",
         "Doiraviy diagrammada yig‘indi 100% bo‘lishi kerak.",
         "Sparklayn — katak ichidagi mitti diagramma."])],
  check_intro="5 mezon, har biri 1 ball.",
  check=[("Eng ko‘p xatolar", "⚠", "red", [("keys", "1", "Doiraviy diagramma vaqt bo‘yicha ma’lumot uchun tanlangan"),
                                          ("keys", "2", "Diagramma sarlavhasiz yoki o‘q nomlarisiz"),
                                          ("keys", "3", "Sarlavha qatorisiz belgilangan — kun nomlari 1, 2, 3 bo‘lib qoladi"),
                                          ("keys", "4", "Sparklayn diapazoni noto‘g‘ri (bemor nomi ham kirgan)")])],
)

QA = [
 ["Diagramma noto‘g‘ri sonlarni ko‘rsatyapti?", "Manba diapazonini tekshiring: diagrammani tanlasangiz, kataklar rangli ramkaga olinadi."],
 ["Diagrammani boshqa joyga ko‘chirish mumkinmi?", "Ha, uni sichqoncha bilan sudrang. Boshqa varaqqa: o‘ng tugma › Переместить диаграмму."],
 ["Doiraviy diagramma bir nechta qatorni ko‘rsata oladimi?", "Yo‘q, faqat bitta qator. Ko‘p qator uchun ustunli yoki grafik kerak."],
 ["Sarlavhani qanday o‘zgartiramiz?", "Sarlavhaga ikki marta bosing va yozing."],
 ["Sparklayn va diagrammaning farqi?", "Sparklayn katak ichida, o‘qlari va sarlavhasi yo‘q; diagramma alohida obyekt."],
 ["Diagramma rangini o‘zgartirish?", "Diagramma tanlanganda <b>Конструктор › Изменить цвета</b> yoki <b>Стили диаграмм</b>."],
 ["Jadvaldagi son o‘zgarsa diagramma ham o‘zgaradimi?", "Ha, diagramma jadvalga bog‘langan va o‘zi yangilanadi."],
 ["Diagrammani Word ga qo‘ysa bo‘ladimi?", "Ha: nusxalang (Ctrl+C) va Word’da qo‘ying (Ctrl+V)."],
]
