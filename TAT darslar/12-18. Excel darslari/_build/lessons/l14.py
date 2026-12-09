from kit import *

N = 14
TITLE = "14-Dars: Sodda formulalar — hisoblashni Excel’ga topshiramiz"
DESC = "Excel formulalari: = belgisi, + − * /, katak manzili, marker bilan nusxalash, Jami, formulalarni ko‘rsatish."
KICKER = "14-mavzu • Microsoft Excel • 3-dars"
SPLASH = "Sodda formulalar:<br>= + − * /"
NAV = "Sodda formulalar"
H1 = "<span>Sodda formulalar:</span> = + − * /"
HERO = ("Excel kalkulyator emas — u <strong>jadval ichida</strong> hisoblaydi. Formula doim <b>=</b> belgisi bilan boshlanadi, "
        "<b>katak manzillari</b> bilan ishlaydi va son o‘zgarsa natijani <b>o‘zi qayta hisoblaydi</b>. Hamma rasmlar — <b>haqiqiy Excel</b>dan.")

SECTIONS = []

SECTIONS.append(("sec-what", "Formula nima", "Formula nima?",
 "Katak ichiga <b>=</b> yozsangiz, Excel uni formula deb biladi va hisoblab natijani ko‘rsatadi.",
 fig("14-d4.png", "D4 katakka <b>=B4*C4</b> yozildi. Katakda <b>natija</b> (221000), <b>formula qatorida</b> formulaning o‘zi ko‘rinadi.")
 + table(["Amal", "Belgi", "Misol", "Natija"],
         [["Qo‘shish", "<code>+</code>", "<code>=A1+A2</code>", "ikki katak yig‘indisi"],
          ["Ayirish", "<code>−</code>", "<code>=B4-B5</code>", "farq"],
          ["Ko‘paytirish", "<code>*</code> (Shift+8)", "<code>=B4*C4</code>", "narx × soni"],
          ["Bo‘lish", "<code>/</code>", "<code>=D4/C4</code>", "bo‘linma"]])
 + callout(("Eslab qoling:", "formulada <b>son</b> emas, <b>katak manzili</b> yoziladi (<code>=B4*C4</code>). Shunda katakdagi son o‘zgarsa, natija ham o‘zgaradi. <code>=8500*26</code> deb yozsangiz — bu qotib qolgan, o‘zgarmaydi."), warn=False)))

SECTIONS.append(("sec-f2", "Manzillar rangi", "Formula ichidagi katak manzillari",
 "<span class=\"key-cap\">F2</span> bosib formulani tahrirlash rejimiga o‘tsangiz, Excel formuladagi manzillarni <b>rangli</b> ko‘rsatadi.",
 fig("14-f2.png", "<b>F2</b> bosildi: <code>B5</code> ko‘k, <code>C5</code> qizil. Jadvaldagi mos kataklar ham shu rangda ramkaga olingan.")
 + callout(("Xato topishning eng yaxshi usuli:", "formula noto‘g‘ri natija bersa, <b>F2</b> bosing — qaysi kataklarga murojaat qilayotgani ko‘rinadi.")))
)

SECTIONS.append(("sec-fill", "Marker bilan nusxalash", "Formulani pastga ko‘chirish",
 "Formulani har qatorga qaytadan yozish shart emas: <b>D4</b> ni belgilab, katakning o‘ng pastki burchagidagi <b>markerni</b> pastga torting.",
 xz([
   {"img": "14-marker.png", "rect": [527, 355, 172, 208], "t": "D4:D11 — formula hamma qatorga ko‘chdi", "en": "Fill Handle / Маркер заполнения",
    "h": "Marker D11 gacha tortilgach, har qatorda o‘zining formulasi paydo bo‘ladi: <b>=B5*C5</b>, <b>=B6*C6</b> ... Excel manzillarni <b>o‘zi siljitadi</b>. Buni <b>nisbiy manzil</b> deyiladi."},
   {"img": "14-marker.png", "rect": [255, 172, 700, 30], "t": "Formula qatori", "en": "Formula Bar / Строка формул",
    "h": "D7 katak belgilangan: formula qatorida <b>=B7*C7</b> — D4 dagi <b>=B4*C4</b> ning nusxasi, lekin <b>qatori siljigan</b>."},
   {"img": "14-marker.png", "rect": [240, 355, 288, 208], "t": "Manba: Narxi va Soni", "en": "Source cells",
    "h": "Formula shu ikki ustun kataklariga tayanadi. Narx yoki soni o‘zgarsa, <b>Jami</b> darhol yangilanadi."},
   {"img": "14-marker.png", "rect": [44, 538, 656, 26], "t": "Jami qatori", "en": "Total row",
    "h": "Jadval tagida <b>Jami:</b> yozuvi va yig‘indi turadi. Keyingi qadamda uni ko‘ramiz."},
  ], label="Formulani ko‘chirish")
 + grid2(
   opcard("🖱", "green", "Markerni tortish", [("mouse", "1", "D4 ni belgilang"),
                                             ("mouse", "2", "Katakning <b>o‘ng pastki burchagidagi kichik kvadrat</b>ga sichqonchani olib boring — kursor <b>+</b> ga aylanadi"),
                                             ("mouse", "3", "Bosib turib D11 gacha torting va qo‘yib yuboring")]),
   opcard("⌨", "blue", "Tezkor usul", [("keys", "Pastga", "D4:D11 ni belgilang → " + K("Ctrl+D") + " (yuqoridagi formula pastga ko‘chadi)"),
                                       ("mouse", "Ikki bosish", "Marker ustiga <b>ikki marta bosing</b> — formula qo‘shni ustun tugagan joygacha ko‘chadi")]))))

SECTIONS.append(("sec-total", "Jami", "Jami: yig‘indini hisoblash",
 "Jadval oxiriga yig‘indini ham formula bilan qo‘yamiz.",
 fig("14-jami.png", "D12 katakda <b>=D4+D5+D6+D7+D8+D9+D10+D11</b> formulasi, natija <b>2 277 800</b>. Narx va jami ustunlariga «Числовой» format berilgan (ming ajratilgan).")
 + callout(("Savol:", "8 ta katakni <code>+</code> bilan qo‘shish uzun. Keyingi darsda bitta funksiya — <b>СУММ</b> — shuni bir yo‘la bajaradi."))))

SECTIONS.append(("sec-show", "Formulalarni ko‘rsatish", "Formulalarni ko‘rish: Ctrl+`",
 "Hamma formulani bir vaqtda ko‘rmoqchi bo‘lsangiz — <b>«Показать формулы»</b>.",
 fig("14-formuly.png", "<b>Формулы › Показать формулы</b> (yoki " + "Ctrl+`" + " — Ё tugmasi) yoqilgan: katakchalarda natija o‘rniga formulalar ko‘rinadi.")
 + grid2(opcard("🔍", "green", "Qanday yoqiladi", [("mouse", "Lenta", "<b>Формулы › Зависимости формул › Показать формулы</b>"),
                                                  ("keys", "Tugma", K("Ctrl") + " + <span class=\"key-cap\">`</span> (klaviaturadagi <b>Ё</b> tugmasi, raqam 1 ning chapida)")]))))

SECTIONS.append(("sec-live", "O‘zgarsa", "Son o‘zgarsa nima bo‘ladi?",
 "Formulaning eng katta foydasi: <b>boshlang‘ich son o‘zgarsa, natija o‘zi yangilanadi</b>. Chiziqni sudrab farqni ko‘ring.",
 xc("14-jami.png", "14-ozgardi.png", "Oldin: narx 8 500", "Keyin: narx 10 000", "B4 dagi narx 8 500 dan 10 000 ga o‘zgartirildi. D4 (255 000) va Jami o‘zi qayta hisoblandi, boshqa hech narsa qo‘lda o‘zgartirilmadi.")
 + sub("O‘zingiz formulani yozing", ICON_GRID)
 + fxgame([
   {"q": "Jadvalda <b>B4</b> — narx, <b>C4</b> — soni. <b>D4</b> katakka jami summani hisoblaydigan formulani yozing.", "a": ["=B4*C4", "=C4*B4"], "hint": "Narx × soni; formula = bilan boshlanadi.", "exp": "Narx va sonni ko‘paytiramiz."},
   {"q": "<b>A1</b> va <b>A2</b> kataklaridagi sonlarni qo‘shadigan formulani yozing.", "a": ["=A1+A2", "=A2+A1"], "hint": "Qo‘shish belgisi +.", "exp": "Ikki katak yig‘indisi."},
   {"q": "<b>B5</b> dan <b>B6</b> ni ayiring.", "a": ["=B5-B6"], "hint": "Ayirish belgisi −.", "exp": "Farq. Tartib muhim: B5 − B6."},
   {"q": "<b>D4</b> ni <b>C4</b> ga bo‘ling.", "a": ["=D4/C4"], "hint": "Bo‘lish belgisi /.", "exp": "Jami summani soniga bo‘lsak, o‘rtacha narx chiqadi."},
   {"q": "D4 dagi <b>=B4*C4</b> formulasi <b>D5</b> ga ko‘chirildi. D5 da qanday formula bo‘ladi?", "a": ["=B5*C5"], "hint": "Qator raqami 1 ga siljiydi.", "exp": "Nisbiy manzil: B4 → B5, C4 → C5."},
   {"q": "<b>D4</b>, <b>D5</b> va <b>D6</b> kataklarini + bilan qo‘shing.", "a": ["=D4+D5+D6"], "hint": "Uchta katak.", "exp": "Yig‘indi. Uzunroq bo‘lsa, СУММ funksiyasi qulay."},
  ])))

QUIZ = [
 ["Formula qaysi belgi bilan boshlanadi?", ["+", "=", "#", "$"], 1, "Excel faqat <b>=</b> bilan boshlangan yozuvni formula deb biladi."],
 ["D4 da <b>=B4*C4</b> bor. Formula qatorida nima ko‘rinadi?", ["Natija (son)", "Formulaning o‘zi", "Hech narsa", "Xato"], 1, "Katakda natija, formula qatorida formulaning o‘zi turadi."],
 ["Formulada katak manzilini ishlatishning foydasi nima?", ["Chiroyli ko‘rinadi", "Son o‘zgarsa natija o‘zi yangilanadi", "Fayl kichrayadi", "Hech qanday"], 1, "Manzil bilan yozilgan formula jonli."],
 ["Ko‘paytirish belgisi qaysi?", ["x", "×", "*", "%"], 2, "Shift+8, yulduzcha."],
 ["Markerni pastga tortganda D4 dagi =B4*C4 qanday bo‘ladi (D5 da)?", ["=B4*C4", "=B5*C5", "=B6*C6", "=D5*C5"], 1, "Nisbiy manzil: qator raqami siljiydi."],
 ["Formulani tahrirlash rejimiga qaysi tugma o‘tkazadi?", ["F1", "F2", "F5", "F12"], 1, "F2 — tahrirlash va rangli manzillar."],
 ["Ctrl+` (Ё tugmasi) nima qiladi?", ["Formulalarni ko‘rsatadi/yashiradi", "Faylni saqlaydi", "Chop etadi", "Katakni o‘chiradi"], 0, "«Показать формулы»."],
 ["B4 dagi son o‘zgartirilsa, D4 va Jami…", ["o‘zgarmaydi", "o‘zi qayta hisoblanadi", "o‘chadi", "xato beradi"], 1, "Excel avtomatik qayta hisoblaydi."],
 ["Formula natijasi <b>#####</b> ko‘rinsa, sabab…", ["Formula xato", "Ustun tor", "Son manfiy", "Fayl buzilgan"], 1, "Ustun kengligi yetmaydi."],
 ["<code>=8500*26</code> yozuvi nima uchun yomon?", ["Noto‘g‘ri hisoblaydi", "Sonlar qotib qolgan, narx o‘zgarsa natija o‘zgarmaydi", "Excel qabul qilmaydi", "Uzun"], 1, "Manzil yozing: =B4*C4."],
]

PRACTICE = dict(
  vars=[("Dorixona: sotilgan dorilar", "Dori nomi · Narxi · Soni · Jami", "8 qator + Jami"),
        ("Bemorning kunlik ovqatlanishi", "Mahsulot · Kaloriya · Miqdor · Jami", "8 qator + Jami"),
        ("Tana vazni indeksi (TVI)", "Bemor · Vazn · Bo‘y · TVI", "formula: vazn / bo‘y²"),
        ("Dori ombori qoldig‘i", "Dori nomi · Kirim · Chiqim · Qoldiq", "formula: kirim − chiqim")],
  steps=["Jadvalni <b>A3:C11</b> ga kiriting (variantdagidek), sarlavha qatori qalin bo‘lsin.",
         "<b>D4</b> ga formulani yozing (masalan <code>=B4*C4</code>) va <span class=\"key-cap\">Enter</span> bosing.",
         "D4 ni belgilab, <b>markerni D11 gacha</b> torting — formula hamma qatorga ko‘chsin.",
         "<b>C12</b> ga «Jami:» deb yozing, <b>D12</b> ga yig‘indi formulasini yozing.",
         "<b>B</b> va <b>D</b> ustunlariga «<b>Числовой</b>» format bering (ming ajratilgan, kasrsiz).",
         "Bitta narxni o‘zgartiring — D ustuni va Jami <b>o‘zi yangilanishini</b> tekshiring.",
         "Faylni <b>Familiya_14-dars.xlsx</b> nomi bilan saqlang."],
  rubric=[["Jadval to‘g‘ri kiritilgan, sarlavha qalin", "1", "A3:C11 ni ko‘z bilan tekshirish"],
          ["D4 da to‘g‘ri formula (=B4*C4), qiymat emas", "1", "D4 ni bosganda formula qatori"],
          ["Formula D11 gacha ko‘chirilgan", "1", "D11 ni bosganda =B11*C11"],
          ["Jami formula bilan hisoblangan", "1", "D12 da =D4+...+D11"],
          ["Format va fayl nomi to‘g‘ri; narx o‘zgarsa jami yangilanadi", "1", "B4 ni o‘zgartirib ko‘rish"]],
)

TEACHER = dict(
  plan_intro="Dars <b>80 daqiqa</b>. Maqsad — talaba formulani <b>katak manzillari bilan</b> yozsin va markerni ishlata olsin.",
  plan=[["0–10", "Takrorlash", "Smart jadval, son formati savollari", "Javob beradi"],
        ["10–25", "Formula va amallar", "= belgisi, +, −, *, / ; F2 rangli manzillar", "D4 da =B4*C4 yozadi"],
        ["25–40", "Marker", "Xaritadagi bo‘laklarni ko‘rsatadi, nisbiy manzilni tushuntiradi", "Formulani D11 gacha tortadi"],
        ["40–50", "Jami va Ctrl+`", "Yig‘indi, formulalarni ko‘rsatish", "D12 da yig‘indi yozadi"],
        ["50–60", "O‘yin va trenajyor", "Formula o‘yini, 10 ta savol", "Yechadi"],
        ["60–80", "Amaliy ish", "Variantlarni tarqatadi", "Variantni bajaradi"]],
  say=[("Albatta aytib o‘ting", [
         "Formula = bilan boshlanadi va <b>katak manzillari</b> bilan yoziladi.",
         "Marker formulani ko‘chiradi, manzillar <b>o‘zi siljiydi</b>.",
         "Son o‘zgarsa natija o‘zi yangilanadi — Excel’ning asosiy kuchi.",
         "Xato topish uchun F2 yoki Ctrl+` (formulalarni ko‘rsatish)."])],
  check_intro="5 mezon, har biri 1 ball.",
  check=[("Eng ko‘p xatolar", "⚠", "red", [("keys", "1", "Formula o‘rniga tayyor son yozilgan (qo‘lda hisoblangan)"),
                                          ("keys", "2", "= belgisi unutilgan, katakda matn bo‘lib qolgan"),
                                          ("keys", "3", "Markerni D11 gacha emas, qisqaroq tortgan"),
                                          ("keys", "4", "* o‘rniga x harfi yozilgan")])],
)

QA = [
 ["Nega formula = bilan boshlanadi?", "Shunda Excel yozuvni matn emas, hisoblash deb biladi."],
 ["Marker qaysi joyda turadi?", "Belgilangan katakning o‘ng pastki burchagida kichik kvadrat. Kursor + ga aylanadi."],
 ["Formula nusxalanganda manzil nega o‘zgaradi?", "Bu nisbiy manzil: formula «ikki chap tomondagi katak» deb eslab qoladi. Qotirish ($) keyingi darslarda."],
 ["Ctrl+` bosganimda hech narsa bo‘lmadi?", "Ё tugmasi rus/ingliz klaviaturada ishlashi mumkin. Bo‘lmasa <b>Формулы › Показать формулы</b> tugmasidan foydalaning."],
 ["Formulada yulduzcha qayerda?", "Shift+8 yoki raqam klaviaturasidagi * tugmasi."],
 ["Natija <b>#ДЕЛ/0!</b> chiqdi — nega?", "Nolga bo‘lyapsiz. Bo‘luvchi katak bo‘sh yoki 0."],
 ["Jami uchun uzoq formula yozish shartmi?", "Yo‘q: СУММ funksiyasi bor (15-dars)."],
 ["Formulani o‘chirib faqat sonni qoldirsa bo‘ladimi?", "Ha: nusxalab, Maxsus qo‘yish › Qiymatlar. Keyin son qotadi."],
]
