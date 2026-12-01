from kit import *

N = 15
TITLE = "15-Dars: Funksiyalar — СУММ, СРЗНАЧ, МАКС, МИН, СЧЁТ, СЧЁТЗ"
DESC = "Excel funksiyalari: СУММ, СРЗНАЧ, МАКС, МИН, СЧЁТ, СЧЁТЗ, Мастер функций (fx), Автосумма va holat satri."
KICKER = "15-mavzu • Microsoft Excel • 4-dars"
SPLASH = "Funksiyalar:<br>СУММ, СРЗНАЧ, МАКС, МИН, СЧЁТ, СЧЁТЗ"
NAV = "Funksiyalar"
H1 = "<span>Funksiyalar:</span> СУММ, СРЗНАЧ, МАКС, МИН, СЧЁТ, СЧЁТЗ"
HERO = ("Funksiya — Excel’ning <strong>tayyor formulasi</strong>. Uzun <code>=B4+C4+D4+E4+F4</code> o‘rniga <code>=СУММ(B4:F4)</code> yozasiz. "
        "Bu darsda <b>6 ta funksiya</b>ni, <b>fx</b> tugmasini (Мастер функций) va <b>Автосумма</b>ni o‘rganamiz. Hamma rasmlar — <b>haqiqiy Excel</b>dan.")

SECTIONS = []

SECTIONS.append(("sec-what", "Funksiya nima", "Funksiya nima?",
 "Funksiya nomi, qavs ichida <b>diapazon</b> (kataklar guruhi): <code>=СУММ(B4:F4)</code>. <b>B4:F4</b> — «B4 dan F4 gacha».",
 table(["Funksiya", "Inglizcha", "Nima qiladi", "Misol"],
       [["<b>СУММ</b>", "SUM", "Yig‘indi", "<code>=СУММ(B4:F4)</code>"],
        ["<b>СРЗНАЧ</b>", "AVERAGE", "O‘rtacha qiymat", "<code>=СРЗНАЧ(B4:F4)</code>"],
        ["<b>МАКС</b>", "MAX", "Eng katta son", "<code>=МАКС(B4:F4)</code>"],
        ["<b>МИН</b>", "MIN", "Eng kichik son", "<code>=МИН(B4:F4)</code>"],
        ["<b>СЧЁТ</b>", "COUNT", "Nechta <b>son</b> bor", "<code>=СЧЁТ(B4:F11)</code>"],
        ["<b>СЧЁТЗ</b>", "COUNTA", "Nechta <b>to‘lgan katak</b> bor (matn ham)", "<code>=СЧЁТЗ(A4:A11)</code>"]])
 + callout(("Eslab qoling:", "bu kompyuterda Excel <b>rus tilida</b>, shuning uchun funksiya nomlari ruscha (СУММ). Inglizcha Excel’da SUM, AVERAGE... deb yoziladi, ish mantiqi bir xil. Nomni <b>lotin harflarida</b> yozsangiz ishlamaydi."), warn=True)))

SECTIONS.append(("sec-master", "fx va Автосумма", "Funksiyani qanday kiritish: fx va Σ",
 "Funksiyani qo‘lda yozish shart emas — Excel yordam beradi.",
 figs(("15-master.png", "<b>fx</b> tugmasi (formula qatorining chap tomonida) → <b>«Вставка функции»</b> (Мастер функций). Kategoriyani tanlab, ro‘yxatdan funksiyani toping; pastda <b>qisqa izoh</b> chiqadi."),
      ("15-avtosumma.png", "<b>Главная › Σ (Автосумма)</b> ro‘yxati: Сумма, Среднее, Счётчик, Максимум, Минимум — eng ko‘p kerak bo‘ladiganlar bir joyda."))
 + grid2(opcard("✍", "green", "3 ta usul", [("keys", "1. Qo‘lda", "Katakka <code>=СУММ(</code> yozing, kataklarni sichqoncha bilan belgilang, <span class=\"key-cap\">Enter</span>"),
                                          ("mouse", "2. fx", "fx tugmasi → funksiyani tanlash → diapazonni ko‘rsatish"),
                                          ("keys", "3. Автосумма", "Katakni tanlang → " + K("Alt+=") + " (yoki Σ tugmasi) — Excel qatorni o‘zi belgilaydi")]))))

SECTIONS.append(("sec-func", "Funksiyalar jadvalda", "Hammasi birga: jadvalda funksiyalar",
 "Har bir shifokor uchun haftalik hisob: <b>Jami, O‘rtacha, Eng ko‘p, Eng kam</b>. Rasmning qismlarini bosing.",
 xz([
   {"img": "15-hammasi.png", "rect": [598, 344, 95, 194], "t": "G: Jami — СУММ", "en": "SUM / СУММ",
    "h": "<b>G4:</b> <code>=СУММ(B4:F4)</code>. Dushanbadan jumagacha qabul qilingan bemorlar yig‘indisi. Formula pastga ko‘chirilgan."},
   {"img": "15-hammasi.png", "rect": [694, 344, 115, 194], "t": "H: O‘rtacha — СРЗНАЧ", "en": "AVERAGE / СРЗНАЧ",
    "h": "<b>H4:</b> <code>=СРЗНАЧ(B4:F4)</code>. Kasr bir xona bilan (20,2). Formatni «Увеличить/Уменьшить разрядность» tugmalari boshqaradi."},
   {"img": "15-hammasi.png", "rect": [809, 344, 115, 194], "t": "I: Eng ko‘p — МАКС", "en": "MAX / МАКС",
    "h": "<b>I4:</b> <code>=МАКС(B4:F4)</code>. Qaysi kuni eng ko‘p bemor kelgan."},
   {"img": "15-hammasi.png", "rect": [925, 344, 106, 194], "t": "J: Eng kam — МИН", "en": "MIN / МИН",
    "h": "<b>J4:</b> <code>=МИН(B4:F4)</code>. Eng kam bemor kelgan kun."},
   {"img": "15-hammasi.png", "rect": [255, 172, 700, 30], "t": "Formula qatori", "en": "Formula Bar",
    "h": "I8 katak belgilangan: <code>=МАКС(B8:F8)</code>. Formula pastga ko‘chirilganda qator raqami o‘zi o‘zgargan."},
  ], label="Funksiyalar jadvalda")))

SECTIONS.append(("sec-count", "СЧЁТ va СЧЁТЗ", "СЧЁТ va СЧЁТЗ: nimasi bilan farq qiladi",
 "Ikkalasi ham «sanaydi», lekin <b>nimani</b> — shunisi muhim.",
 fig("15-schet.png", "G13 — <code>=СЧЁТЗ(A4:A11)</code> = <b>8</b> (to‘lgan kataklar, shifokorlar ismi matn). G14 — <code>=СЧЁТ(B4:F11)</code> = <b>40</b> (faqat sonlar). G15 — <code>=СУММ(G4:G11)</code> = <b>791</b>.")
 + table(["Funksiya", "Nimani sanaydi", "A4:A11 (ismlar)", "B4:F11 (sonlar)"],
         [["<b>СЧЁТ</b>", "faqat <b>sonlar</b>ni", "0 (matn son emas)", "40"],
          ["<b>СЧЁТЗ</b>", "<b>bo‘sh bo‘lmagan</b> kataklarni (matn ham, son ham)", "8", "40"]])
 + callout(("Qoida:", "<b>Matn</b>ni sanash kerak bo‘lsa — <b>СЧЁТЗ</b>, <b>son</b>larni — <b>СЧЁТ</b>. «Ro‘yxatda nechta shifokor bor?» — СЧЁТЗ."))))

SECTIONS.append(("sec-status", "Holat satri", "Tez natija: holat satri",
 "Formula yozmasdan ham natijani ko‘rish mumkin: kataklarni belgilang — <b>pastdagi holat satrida</b> Среднее, Количество, Сумма chiqadi.",
 fig("15-status.png", "B4:F4 belgilangan: pastki o‘ngda <b>Среднее: 20,2 • Количество: 5 • Сумма: 101</b>. Bu tez tekshirish usuli, lekin natija <b>katakka yozilmaydi</b>.")
 + sub("Funksiyani o‘zingiz yozing", ICON_GRID)
 + fxgame([
   {"q": "<b>B4:F4</b> kataklardagi sonlar <b>yig‘indisini</b> hisoblang (G4 uchun).", "a": ["=СУММ(B4:F4)"], "hint": "Yig‘indi — СУММ.", "exp": "СУММ — yig‘indi."},
   {"q": "<b>B4:F4</b> ning <b>o‘rtachasini</b> hisoblang.", "a": ["=СРЗНАЧ(B4:F4)"], "hint": "O‘rtacha — СРЗНАЧ.", "exp": "СРЗНАЧ — o‘rtacha arifmetik."},
   {"q": "<b>B4:F4</b> ichidagi <b>eng katta</b> sonni toping.", "a": ["=МАКС(B4:F4)"], "hint": "МАКС.", "exp": "МАКС — eng katta."},
   {"q": "<b>B4:F4</b> ichidagi <b>eng kichik</b> sonni toping.", "a": ["=МИН(B4:F4)"], "hint": "МИН.", "exp": "МИН — eng kichik."},
   {"q": "<b>B4:F11</b> da nechta <b>son</b> kiritilganini sanang.", "a": ["=СЧЁТ(B4:F11)", "=СЧЕТ(B4:F11)"], "hint": "Faqat sonlar — СЧЁТ.", "exp": "СЧЁТ faqat sonlarni sanaydi."},
   {"q": "<b>A4:A11</b> da nechta shifokor ismi (<b>matn</b>) borligini sanang.", "a": ["=СЧЁТЗ(A4:A11)", "=СЧЕТЗ(A4:A11)"], "hint": "Matn ham sanaladi — СЧЁТЗ.", "exp": "СЧЁТЗ — bo‘sh bo‘lmagan kataklar."},
  ])))

QUIZ = [
 ["Yig‘indini qaysi funksiya hisoblaydi?", ["СРЗНАЧ", "СУММ", "МАКС", "СЧЁТ"], 1, "СУММ (inglizcha SUM)."],
 ["<code>=СРЗНАЧ(B4:F4)</code> nimani beradi?", ["Yig‘indi", "O‘rtacha", "Eng katta", "Sonlar soni"], 1, "СРЗНАЧ — o‘rtacha qiymat."],
 ["Eng katta sonni topadigan funksiya?", ["МИН", "МАКС", "СУММ", "СЧЁТ"], 1, "МАКС (MAX)."],
 ["<b>B4:F4</b> yozuvi nimani bildiradi?", ["Faqat B4 va F4", "B4 dan F4 gacha bo‘lgan kataklar", "Ikki ustun", "Xato"], 1, "Ikki nuqta — «dan ... gacha»."],
 ["Matn kiritilgan kataklarni ham sanash uchun qaysi funksiya?", ["СЧЁТ", "СЧЁТЗ", "СУММ", "МИН"], 1, "СЧЁТЗ bo‘sh bo‘lmagan hamma kataklarni sanaydi."],
 ["СЧЁТ funksiyasi nimani sanaydi?", ["Hamma kataklarni", "Faqat sonlarni", "Faqat matnni", "Bo‘sh kataklarni"], 1, "СЧЁТ faqat son qiymatlarini sanaydi."],
 ["Автосумма tezkor tugmasi?", ["Ctrl+S", "Alt+=", "Ctrl+T", "F2"], 1, "Alt va = tugmalari."],
 ["fx tugmasi qayerda?", ["Formula qatorining chap tomonida", "Faylda", "Holat satrida", "Varaq nomida"], 0, "U Мастер функций (Вставка функции) oynasini ochadi."],
 ["Holat satrida nimalar ko‘rinadi (kataklar belgilanganda)?", ["Rasm", "Среднее, Количество, Сумма", "Matn", "Hech narsa"], 1, "Tez tekshirish uchun, lekin katakka yozilmaydi."],
 ["Funksiya nomi lotin harflarida yozilsa (SUM)…", ["Ishlaydi", "Rus Excel’da ishlamaydi (#ИМЯ?)", "Faylni buzadi", "Hamma joyda ishlaydi"], 1, "Rus interfeysida ruscha nom kerak."],
]

PRACTICE = dict(
  vars=[("Shifokorlar qabul qilgan bemorlar", "Shifokor · Du Se Chor Pay Ju · Jami · O‘rtacha · Eng ko‘p · Eng kam", "СУММ, СРЗНАЧ, МАКС, МИН"),
        ("Bo‘limlarning dori sarfi", "Bo‘lim · 5 kunlik sarf · Jami · O‘rtacha · Eng ko‘p · Eng kam", "СЧЁТЗ, СЧЁТ"),
        ("Laboratoriya tahlillari", "Tahlil · 5 kun natijalari · Jami · O‘rtacha · Eng ko‘p · Eng kam", "6 ta funksiya"),
        ("Tez yordam chaqiruvlari", "Brigada · Du Se Chor Pay Ju · Jami · O‘rtacha · Eng ko‘p · Eng kam", "6 ta funksiya")],
  steps=["Jadvalni <b>A3:F11</b> ga kiriting, sarlavha qatorini qalin qiling.",
         "<b>G4</b>: <code>=СУММ(B4:F4)</code>, <b>H4</b>: <code>=СРЗНАЧ(B4:F4)</code>, <b>I4</b>: <code>=МАКС(B4:F4)</code>, <b>J4</b>: <code>=МИН(B4:F4)</code>.",
         "<b>G4:J4</b> ni belgilab 11-qatorgacha torting.",
         "<b>H</b> ustunida <b>1 ta kasr xona</b> qoldiring.",
         "<b>A13:F13</b> ni birlashtirib «Ro‘yxatdagilar soni:» yozing; <b>G13</b>: <code>=СЧЁТЗ(A4:A11)</code>.",
         "<b>G14</b>: <code>=СЧЁТ(B4:F11)</code>; <b>G15</b>: <code>=СУММ(G4:G11)</code>.",
         "<b>fx</b> tugmasidan (Мастер функций) kamida bitta funksiyani kiriting.",
         "Faylni <b>Familiya_15-dars.xlsx</b> nomi bilan saqlang."],
  rubric=[["Jadval to‘g‘ri, sarlavha qalin", "1", "ko‘z bilan"],
          ["G:J ustunlarida to‘g‘ri funksiyalar", "1", "G4, H4, I4, J4 ni bosib tekshirish"],
          ["Formulalar 11-qatorgacha ko‘chirilgan, H da 1 kasr xona", "1", "G11, H11 ni tekshirish"],
          ["СЧЁТЗ va СЧЁТ to‘g‘ri ishlatilgan", "1", "G13 = 8, G14 = 40"],
          ["G15 yig‘indi, fayl nomi to‘g‘ri", "1", "G15 = 791 (1-variant)"]],
)

TEACHER = dict(
  plan_intro="Dars <b>80 daqiqa</b>. Maqsad — talaba 6 funksiyani farqlasin va diapazonni (<b>B4:F4</b>) to‘g‘ri ko‘rsata olsin.",
  plan=[["0–10", "Takrorlash", "Formula, marker, nisbiy manzil", "Javob beradi"],
        ["10–25", "Funksiya nima", "Jadvalni ko‘rsatadi, СУММ ni namoyish qiladi", "G4 ga =СУММ(B4:F4) yozadi"],
        ["25–40", "fx va Автосумма", "Мастер функций rasmini, Alt+= ni ko‘rsatadi", "fx bilan kiritib ko‘radi"],
        ["40–50", "СЧЁТ / СЧЁТЗ", "Farqini tushuntiradi: matn va son", "G13, G14 ni yozadi"],
        ["50–60", "O‘yin va trenajyor", "Funksiya o‘yini, 10 ta savol", "Yechadi"],
        ["60–80", "Amaliy ish", "Variantlarni tarqatadi", "Variantni bajaradi"]],
  say=[("Albatta aytib o‘ting", [
         "Funksiya = tayyor formula; <b>qavs ichida diapazon</b>.",
         "Ruscha Excel’da funksiya nomlari ruscha, <b>lotin harfida emas</b>.",
         "СЧЁТ — sonlar, СЧЁТЗ — to‘lgan kataklar (matn ham).",
         "Holat satri — tez tekshirish; katakka yozish uchun funksiya kerak."])],
  check_intro="5 mezon, har biri 1 ball.",
  check=[("Eng ko‘p xatolar", "⚠", "red", [("keys", "1", "Funksiya nomi lotin harfida yozilgan (#ИМЯ?)"),
                                          ("keys", "2", "Diapazon noto‘g‘ri: B4:F4 o‘rniga B4:F11 yoki A4:F4 (ism ham kiradi)"),
                                          ("keys", "3", "СЧЁТ o‘rniga СЧЁТЗ (yoki teskarisi)"),
                                          ("keys", "4", "Formula pastga ko‘chirilmagan")])],
)

QA = [
 ["Nega <b>#ИМЯ?</b> xatosi chiqadi?", "Funksiya nomi noto‘g‘ri yozilgan (masalan lotin harfida). Ruscha nomni yozing."],
 ["B4:F4 va B4;F4 farqi nima?", "Ikki nuqta — oraliq (B4, C4, D4, E4, F4). Nuqta-vergul — faqat B4 va F4."],
 ["Автосумма nima uchun noto‘g‘ri qatorni oladi?", "Excel yuqoridagi/chapdagi sonlarni oladi. Diapazonni sichqoncha bilan tuzatib <span class=\"key-cap\">Enter</span> bosing."],
 ["СРЗНАЧ bo‘sh kataklarni hisobga oladimi?", "Yo‘q, faqat sonlarni. 0 yozilgan katak esa hisoblanadi."],
 ["СЧЁТ bilan СЧЁТЗ ni qanday eslab qolish mumkin?", "«З» — «заполненные» (to‘ldirilgan). СЧЁТЗ = to‘lgan kataklar."],
 ["Funksiyani nusxalasam diapazon o‘zgaradimi?", "Ha, nisbiy manzil bo‘lsa pastga siljiydi (14-dars)."],
 ["O‘rtacha 20,2 emas 20 ko‘rinsa?", "Katak formati kasrsiz. Разрядность tugmasi bilan kasr xonani qo‘shing."],
 ["fx dan foydalanishning foydasi?", "Funksiyani bilmasangiz ham ro‘yxatdan topasiz, izoh ko‘rasiz, argumentlarni oyna orqali kiritasiz."],
]
