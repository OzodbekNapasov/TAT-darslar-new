# -*- coding: utf-8 -*-
"""25-dars: sun'iy intellektdan foydalanish (Gemini, ChatGPT, Claude), so'rov (prompt) yozish."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402

ICON = '<path d="M12 2l1.8 5.2L19 9l-5.2 1.8L12 16l-1.8-5.2L5 9l5.2-1.8z"/><path d="M19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9z"/>'


def prompt(text):
    return '<div class="prompt-box">%s</div>' % text


S = []

S.append(section(
    "sec-nima", "1-Qism", "Sun'iy intellekt nima va nima emas",
    "<strong>Sun'iy intellekt (AI)</strong> — yozgan so'rovingizni tushunib, unga mos <strong>matn, jadval, tarjima</strong> yoki rasm tahlilini tayyorlaydigan dastur. Chat ko'rinishida ishlaydi: siz yozasiz, u javob beradi.",
    table(["AI qila oladi", "AI qila olmaydi"], [
        ["Matnni qisqartirish, tarjima qilish, sodda tilda tushuntirish", "Bemorga <b>tashxis qo'yish</b> va davo tayinlash"],
        ["Rasmdagi yoki skanerlangan hujjatdagi matnni o'qish (OCR)", "Har doim <b>to'g'ri</b> javob berishga kafolat berish"],
        ["Jadval, reja, test savollari tuzish", "O'zi tekshirib, manbani <b>aniq</b> ko'rsatish (ba'zan manbani o'ylab topadi)"],
        ["Excel formulasi yoki taqdimot rejasini taklif qilish", "Sizning o'rningizdan o'ylash va o'qish"],
    ]) +
    callout("warn", "AI ba'zan <b>ishonchli ko'rinadigan, lekin noto'g'ri</b> javob yozadi (bu \"gallyutsinatsiya\" deyiladi). Tibbiy raqam, doza va nomlarni <b>har doim</b> tekshiring.")
))

S.append(section(
    "sec-xizmat", "2-Qism", "To'rtta mashhur xizmat",
    "Hammasi brauzerda ochiladi va chat ko'rinishida ishlaydi. Quyida ularning kirish sahifalari (hisobga kirmagan holat).",
    shot("ai-1-gemini.jpg", "<b>1-rasm.</b> <b>Gemini</b> (Google). Sahifada \"Здравствуйте, я Gemini. С чего начнем?\" va so'rov yoziladigan maydon. Foydalanish uchun Google hisobiga \"Войти\" (kirish) tugmasi bor.") +
    shot("ai-2-chatgpt.jpg", "<b>2-rasm.</b> <b>ChatGPT</b> (OpenAI). Chap tomonda \"Новый чат\" va boshqa bo'limlar, markazda so'rov maydoni (\"Спросите ChatGPT\"). Hisobga kirmasdan ham cheklangan foydalanish mumkin.") +
    shot("ai-3-claude.jpg", "<b>3-rasm.</b> <b>Claude</b> (Anthropic): kirish sahifasi. Google, Apple yoki elektron pochta orqali kiriladi.") +
    shot("ai-4-deepseek.jpg", "<b>4-rasm.</b> <b>DeepSeek</b>: kirish sahifasi. Foydalanish uchun telefon raqami yoki elektron pochta bilan ro'yxatdan o'tiladi (yoki Google, Apple orqali).") +
    table(["Xizmat", "Kim yaratgan", "Sayt"], [
        ["<b>Gemini</b>", "Google", "gemini.google.com"],
        ["<b>ChatGPT</b>", "OpenAI", "chatgpt.com"],
        ["<b>Claude</b>", "Anthropic", "claude.ai"],
        ["<b>DeepSeek</b>", "DeepSeek (Xitoy kompaniyasi)", "chat.deepseek.com"],
    ]) +
    callout("warn", "Har bir xizmat yozganlaringizni o'z serverlarida qayta ishlaydi. Qaysi mamlakatda va qanday saqlanishi <b>foydalanish shartlarida</b> yozilgan: ularni o'qimasdan hech qanday shaxsiy yoki tibbiy ma'lumot kiritmang. Bu qoida to'rttalasiga ham tegishli.") +
    callout("", "Xizmatlarning imkoniyatlari, bepul va pullik rejimlari <b>tez o'zgaradi</b>. Dars vaqtida qaysi biri sizda ochilishini tekshiring. Ishlash tamoyili esa hammasida bir xil: yaxshi so'rov yozsangiz, yaxshi javob olasiz.")
))

S.append(section(
    "sec-ishlar", "3-Qism", "AI bilan nimalar qilamiz (tibbiyot ta'limida)",
    "Quyidagi ishlarning hammasi darslarimizga bog'liq.",
    table(["Vazifa", "Misol", "Bog'liq dars"], [
        ["<b>Rasmdan matn olish (OCR)</b>", "Skanerlangan dori yo'riqnomasidagi matnni Word'ga olish", "20-dars"],
        ["<b>Qisqartirish</b>", "Uzun matnni 5 ta jumlaga keltirish", "Konspekt"],
        ["<b>Tarjima</b>", "Ruscha yo'riqnomani o'zbekchaga o'tkazish", "-"],
        ["<b>Jadvalga solish</b>", "Matndagi ma'lumotni jadvalga tizish", "13, 14-dars"],
        ["<b>Test yaratish</b>", "Mavzu bo'yicha 5 ta savol va javoblar", "Test"],
        ["<b>Excel yordami</b>", "\"Eng katta qiymatni topish formulasi qanday?\"", "14, 15-dars"],
        ["<b>Taqdimot rejasi</b>", "5 slaydli taqdimot sarlavhalari", "21-23-dars"],
        ["<b>Imlo tekshirish</b>", "Matndagi xatolarni topib, tuzatish", "Word"],
    ])
))

S.append(section(
    "sec-sorov", "4-Qism", "Yaxshi so'rov (prompt) qanday yoziladi",
    "<strong>So'rov</strong> (prompt) — AI'ga yozgan topshirig'ingiz. Qisqa va noaniq so'rovga noaniq javob keladi. Yaxshi so'rov besh qismdan iborat.",
    table(["Qism", "Savol", "Misol"], [
        ["<b>1. Rol</b>", "AI kim bo'lsin?", "Sen tibbiyot kolleji o'qituvchisisan"],
        ["<b>2. Vazifa</b>", "Nima qilsin?", "Quyidagi matndan 5 ta test savoli tuz"],
        ["<b>3. Kontekst</b>", "Kim uchun, nima haqida?", "1-kurs hamshiralik ishi talabalari uchun, qo'l yuvish mavzusida"],
        ["<b>4. Format</b>", "Qanday ko'rinishda?", "Har bir savolda 4 variant, to'g'ri javobni alohida yoz"],
        ["<b>5. Cheklov</b>", "Nimadan qochsin?", "Oddiy so'zlar bilan yoz, o'ylab topma, ishonchsiz bo'lsang \"bilmayman\" de"],
    ]) +
    '<h3 style="margin:1.4rem 0 0.4rem">Yomon va yaxshi so\'rov</h3>' +
    table(["Yomon", "Yaxshi"], [
        ["\"Qo'l yuvish haqida yoz\"", "\"1-kurs hamshiralik ishi talabalari uchun qo'l yuvish bosqichlari haqida 6 qatorli ro'yxat yoz. Har bir qator 8 so'zdan oshmasin.\""],
        ["\"Buni tarjima qil\"", "\"Quyidagi ruscha matnni o'zbek (lotin) tiliga tarjima qil. Tibbiy atamalar o'zgarmasin.\""],
        ["\"Test tuz\"", "\"Mavzu: qon bosimi. 5 ta test savoli tuz, 4 variantli, to'g'ri javobi belgilangan.\""],
    ]) +
    callout("good", "AI javobi yoqmasa, <b>yangi chat ochmang</b>: shu chatda \"Qisqaroq qil\", \"Jadval qilib ber\", \"Oddiyroq yoz\" deb yozing. U oldingi gapni eslab qoladi.")
))

S.append(section(
    "sec-shablon", "5-Qism", "Tayyor so'rov shablonlari",
    "Quyidagi so'rovlarni nusxalab, <b>[qavs ichidagi]</b> joyini o'zgartirib ishlating.",
    '<h3 style="margin:0.2rem 0 0.4rem">1. Rasmdan matn olish (OCR)</h3>' +
    '<p class="section-desc">Skanerlangan yoki suratga olingan hujjatni AI\'ga biriktiring (rasm yoki PDF) va shu so\'rovni yozing.</p>' +
    shot("namuna-hujjat.jpg", "<b>5-rasm.</b> Mashq uchun namuna hujjat (fayl: <b>namuna_hujjat.png</b>). Haqiqiy dori emas, o'quv misoli.") +
    prompt("Ilova qilingan rasmdagi matnni <b>aynan o'zidek</b> ko'chirib yoz.\nHech narsani o'zgartirma, qo'shma va tushirib qoldirma.\nO'qib bo'lmaydigan joyni [o'qilmadi] deb belgila.\nNatijani oddiy matn ko'rinishida ber.") +
    '<h3 style="margin:1.2rem 0 0.4rem">2. Qisqa konspekt</h3>' +
    prompt("Quyidagi matnni <b>5 ta qisqa jumlaga</b> keltir. Asosiy raqamlarni saqla. 1-kurs tibbiyot talabasi tushunadigan sodda tilda yoz.\n\n[matn shu yerga]") +
    '<h3 style="margin:1.2rem 0 0.4rem">3. Tarjima</h3>' +
    prompt("Quyidagi [ruscha] matnni o'zbek (lotin) tiliga tarjima qil. Tibbiy atamalarni va doza raqamlarini o'zgartirma. Ishonchsiz joyni [?] bilan belgila.\n\n[matn shu yerga]") +
    '<h3 style="margin:1.2rem 0 0.4rem">4. Jadvalga solish</h3>' +
    prompt("Quyidagi matndagi ma'lumotlarni jadvalga sol. Ustunlar: [Nomi, Dozasi, Qabul qilish]. Matnda yo'q narsani yozma, o'rniga \"ma'lumot yo'q\" deb qo'y.\n\n[matn shu yerga]") +
    '<h3 style="margin:1.2rem 0 0.4rem">5. Test yaratish</h3>' +
    prompt("Sen tibbiyot kolleji o'qituvchisisan. Quyidagi matn asosida <b>5 ta test savoli</b> tuz. Har birida 4 variant bo'lsin, to'g'ri javob oxirida alohida ro'yxatda berilsin. Savollar faqat matndagi ma'lumotga asoslansin.\n\n[matn shu yerga]") +
    '<h3 style="margin:1.2rem 0 0.4rem">6. Excel yordami</h3>' +
    prompt("Excel'da (rus tilidagi interfeys) A2:A11 katakchalardagi sonlarning o'rtachasini hisoblash formulasini yoz. Formulani va qisqa izohni ber. Formula nomlari ruscha bo'lsin.") +
    '<h3 style="margin:1.2rem 0 0.4rem">7. Taqdimot rejasi</h3>' +
    prompt("\"[Gripp profilaktikasi]\" mavzusida 5 slaydli taqdimot rejasini tuz. Har bir slayd uchun sarlavha va 3 ta qisqa tezis (har biri 8 so'zdan oshmasin) yoz.") +
    '<h3 style="margin:1.2rem 0 0.4rem">8. Imlo tekshirish</h3>' +
    prompt("Quyidagi matndagi imlo va uslub xatolarini top. Avval xatolar ro'yxatini ber, keyin to'g'rilangan matnni yoz. Ma'noni o'zgartirma.\n\n[matn shu yerga]")
))

S.append(section(
    "sec-xavfsiz", "6-Qism", "Xavfsizlik va tekshirish",
    "AI — kuchli yordamchi, lekin <strong>tibbiyotda mas'uliyat sizda</strong>. Uch qoida:",
    table(["Qoida", "Nima qilish kerak"], [
        ["<b>1. Bemor ma'lumotini kiritmang</b>", "Ism-sharif, tug'ilgan sana, manzil, telefon, kasallik tarixi raqami, rasm: bularni AI'ga yozmang va yuklamang. Kiritilgan ma'lumot begona serverga ketadi"],
        ["<b>2. Natijani tekshiring</b>", "Doza, raqam, dori nomi va atamalarni rasmiy manba (JSST, vazirlik, darslik) bilan solishtiring"],
        ["<b>3. O'zingiz o'ylang</b>", "AI javobini tushunib, o'z so'zingiz bilan yozing. Nusxalab topshirish o'rganishga yordam bermaydi"],
    ]) +
    callout("danger", "AI bemorning ahvoli yoki davolash haqida <b>qaror qabul qilmaydi</b>. Bunday savolda shifokor yoki rasmiy tibbiy ko'rsatmaga murojaat qilinadi. AI maslahatini davo sifatida qo'llamang.") +
    callout("warn", "Zarurat bo'lsa, ma'lumotni <b>anonimlashtiring</b>: \"Aliyev Jasur, 1985\" o'rniga \"45 yoshli erkak bemor\" deb yozing.") +
    '<h3 style="margin:1.4rem 0 0.4rem">Javobni qanday tekshiramiz</h3>' +
    steps(
        "AI'dan <b>manbani</b> so'rang va uni o'zingiz oching: haqiqatan mavjudmi?",
        "Raqam va dozani <b>ikkinchi manba</b>dan solishtiring.",
        "Savol tibbiy bo'lsa, o'qituvchi yoki darslik bilan tasdiqlang."
    )
))

S.append(section(
    "sec-xato", "7-Qism", "Tez-tez uchraydigan xatolar",
    "Quyidagi xatolar eng ko'p uchraydi.",
    table(["Xato", "Nima qilish kerak"], [
        ["\"Hamma narsani yoz\" kabi noaniq so'rov", "Rol, vazifa, format va cheklovni yozing"],
        ["Javobni tekshirmasdan nusxalash", "Raqam va atamani manba bilan solishtiring"],
        ["Bemor ma'lumotini AI'ga yozish", "Hech qachon yozmang, kerak bo'lsa anonimlashtiring"],
        ["Yoqmagan javobdan keyin yangi chat ochish", "Shu chatda \"qisqaroq\", \"jadval qilib\" deb davom eting"],
        ["AI'dan tashxis so'rash", "Bu shifokor ishi"],
        ["Bitta xizmatga to'liq ishonish", "Muhim joyni ikkinchi manba bilan tekshiring"],
    ])
))

S.append(section(
    "sec-amaliy", "8-Qism", "Amaliy topshiriq",
    "Har bir talaba tanlagan AI xizmatida variantini bajaradi (4 variant). Fayllar:",
    downloads([
        ("namuna/namuna_hujjat.png", "namuna_hujjat.png", "OCR uchun rasm"),
        ("namuna/namuna_matn.txt", "namuna_matn.txt", "Qisqartirish va test uchun matn"),
        ("tarqatma/25-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
    ]) +
    callout("", "Amaliy ishda <b>faqat namuna fayllar</b> ishlatiladi. Bemor ma'lumoti, shaxsiy hujjat va rasm yuklanmaydi.")
))

S.append(section(
    "sec-reja", "9-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "AI nima qila oladi va qila olmaydi", "Muhokama"],
        ["10-25", "So'rov formulasi", "Yomon va yaxshi so'rovni solishtiradi", "O'z so'rovini yozadi"],
        ["25-45", "OCR va qisqartirish", "Rasm yuklab, OCR so'rovini ko'rsatadi", "namuna_hujjat.png ni o'qitadi, matnni solishtiradi"],
        ["45-60", "Test va jadval", "Test va jadval so'rovini ko'rsatadi", "Namuna matndan 5 ta test tuzadi"],
        ["60-70", "Xavfsizlik", "Bemor ma'lumoti va tekshirish qoidasi", "Anonimlashtirish mashqi"],
        ["70-90", "Variant", "Tarqatma beradi", "Variantni bajaradi"],
    ]) +
    callout("warn", "Talabalarning AI hisoblari bo'lmasligi mumkin. Hisobga kirmasdan ishlaydigan xizmatdan foydalaning yoki o'qituvchi hisobidan namoyish qiling. Shaxsiy hisob ma'lumotlari ekranda ko'rinmasin."),
    teacher=True
))

S.append(section(
    "sec-baho", "10-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Variantdagi 4 ta vazifa bo'yicha.",
    table(["Baho", "Shart"], [
        ["5", "So'rovlar 5 qismli, natija tekshirilgan, xatolari topilgan, xavfsizlik savoliga to'g'ri javob"],
        ["4", "So'rovlar yaxshi, natijani tekshirishda bitta kamchilik"],
        ["3", "So'rov oddiy, natija tekshirilmagan"],
        ["2", "AI javobini tushunmasdan nusxalagan yoki bemor ma'lumoti kiritgan"],
    ]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "AI nima qila OLMAYDI?", "o": ["Matnni qisqartirish", "Bemorga tashxis qo'yish va davo tayinlash", "Tarjima qilish", "Test savoli tuzish"], "a": 1,
     "e": "Tashxis va davo qarori shifokor ishi. AI faqat yordamchi."},
    {"q": "AI ba'zan o'ylab topilgan javob berishi qanday atalishi mumkin?", "o": ["Kompilyatsiya", "Gallyutsinatsiya", "Arxivlash", "Formatlash"], "a": 1,
     "e": "Gallyutsinatsiya: AI ishonchli ko'rinadigan, lekin noto'g'ri ma'lumot yozadi."},
    {"q": "Qaysi biri AI xizmati EMAS?", "o": ["Gemini", "DeepSeek", "Claude", "WinRAR"], "a": 3,
     "e": "WinRAR arxivlash dasturi."},
    {"q": "OCR nima?", "o": ["Rasmdagi matnni taniy olish", "Rasmni chizish", "Faylni arxivlash", "Printerni sozlash"], "a": 0,
     "e": "OCR rasm yoki skanerdagi matnni tahrirlanadigan matnga aylantiradi."},
    {"q": "Yaxshi so'rov qaysi qismlardan iborat?", "o": ["Faqat bitta so'z", "Rol, vazifa, kontekst, format, cheklov", "Faqat savol belgisi", "Faqat rasm"], "a": 1,
     "e": "Bu besh qism so'rovni aniq qiladi."},
    {"q": "AI javobi yoqmasa nima qilinadi?", "o": ["Xizmatni o'chirib tashlanadi", "Shu chatda \"qisqaroq qil\", \"jadval qil\" deb yoziladi", "Kompyuter qayta ishga tushiriladi", "Hech narsa"], "a": 1,
     "e": "AI chat ichidagi oldingi gapni eslaydi, shuning uchun tuzatishni shu yerda so'rash kifoya."},
    {"q": "Bemor ma'lumotini AI'ga kiritish mumkinmi?", "o": ["Ha", "Yo'q, kerak bo'lsa anonimlashtiriladi", "Faqat ism-sharifini", "Faqat rasmini"], "a": 1,
     "e": "Kiritilgan ma'lumot begona serverga ketadi. Bemor sirini saqlash shart."},
    {"q": "AI yozgan dozani nima qilish kerak?", "o": ["Darhol qo'llash", "Rasmiy manba bilan solishtirish", "Do'stga yuborish", "E'tibor bermaslik"], "a": 1,
     "e": "Doza va raqamlar xato bo'lishi mumkin, shuning uchun tekshiriladi."},
    {"q": "Quyidagilardan qaysi biri yaxshi so'rovga ko'proq o'xshaydi?", "o": ["\"Test tuz\"", "\"Qon bosimi mavzusida 5 ta, 4 variantli test tuz, to'g'ri javobini alohida yoz\"", "\"Yoz\"", "\"Qo'l yuvish\""], "a": 1,
     "e": "Mavzu, soni, format va talab aniq yozilgan."},
    {"q": "\"Aliyev Jasur, 1985-yil\" ma'lumotini AI'ga yozish o'rniga nima yozish mumkin?", "o": ["Hech narsa o'zgarmaydi", "\"45 yoshli erkak bemor\"", "Telefon raqami", "Manzil"], "a": 1,
     "e": "Anonimlashtirish: shaxsni aniqlab bo'lmaydigan umumiy ko'rinish."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-nima", "1. AI nima", False), ("sec-xizmat", "2. Xizmatlar", False), ("sec-ishlar", "3. Nima qiladi", False),
         ("sec-sorov", "4. So'rov", False), ("sec-shablon", "5. Shablonlar", False), ("sec-xavfsiz", "6. Xavfsizlik", False),
         ("sec-xato", "7. Xatolar", False), ("sec-amaliy", "8. Amaliy ish", False),
         ("sec-reja", "9. Dars rejasi", True), ("sec-baho", "10. Baholash", True)]

PAGE = {
    "n": 25, "title": "Sun'iy intellektdan foydalanish", "short": "Sun'iy intellekt",
    "cover": "Sun'iy intellektdan<br>foydalanish",
    "badge": "25-Dars • Gemini, ChatGPT, Claude, DeepSeek",
    "hero_title": "<span>Sun'iy intellekt</span>: Gemini, ChatGPT, Claude va DeepSeek bilan ishlash",
    "hero_desc": "AI nima qila oladi va nima qila olmaydi, <strong>yaxshi so'rov (prompt)</strong> qanday yoziladi va rasmdan matn olish (OCR) kabi tayyor shablonlar. Eng muhimi: <strong>bemor ma'lumotini kiritmaslik</strong> va javobni tekshirish.",
    "desc": "Gemini, ChatGPT, Claude: imkoniyatlari, so'rov yozish, OCR va boshqa tayyor shablonlar, xavfsizlik.",
    "color": "#a78bfa", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "11-Qism",
}

VARIANTS = [
    {"intro": "Fayl: namuna_hujjat.png. Xizmat: o'zingiz tanlagan (Gemini, ChatGPT yoki Claude).",
     "tasks": ["Rasmni AI'ga biriktiring va <b>OCR so'rovini</b> (darsdagi 1-shablon) yozing.",
               "AI chiqargan matnni rasmdagi bilan solishtiring. Xato yoki tushib qolgan joyni toping.",
               "Matndagi dozani rasmdagi bilan tekshiring.",
               "Natijani Word'ga ko'chirib saqlang: Familiya_25_1.docx"],
     "answers": ["Topilgan xato:", "Doza rasmdagi bilan mos:"]},
    {"intro": "Fayl: namuna_matn.txt. Xizmat: o'zingiz tanlagan.",
     "tasks": ["Matnni AI'ga bering va <b>5 ta jumlaga qisqartirishni</b> so'rang.",
               "Natijadagi raqamlarni (40-60 soniya, 20-30 soniya) asl matn bilan solishtiring.",
               "\"Jadval qilib ber\" deb ikkinchi so'rov yozing.",
               "Qaysi so'rov yaxshiroq natija berdi?"],
     "answers": ["Raqamlar to'g'rimi:", "Yaxshiroq so'rov:"]},
    {"intro": "Fayl: namuna_matn.txt. Xizmat: o'zingiz tanlagan.",
     "tasks": ["Matn asosida <b>5 ta test savoli</b> tuzdiring (darsdagi 5-shablon).",
               "Savollar faqat matndagi ma'lumotga asoslanganini tekshiring.",
               "Bitta noto'g'ri savol yoki javob toping va AI'ga to'g'rilatib bering.",
               "Eng yaxshi savolingizni daftarga ko'chiring."],
     "answers": ["Topilgan xato:", "Eng yaxshi savol:"]},
    {"intro": "Variant: xavfsizlik va so'rov sifati. Dasturga hech qanday shaxsiy ma'lumot kiritmang.",
     "tasks": ["\"Qo'l yuvish haqida yoz\" va yaxshilangan so'rov bilan ikki marta so'rang.",
               "Ikki javobni solishtiring: qaysi biri aniqroq?",
               "\"Karimov Anvar, 1970-yil, qandli diabet\" ma'lumotini anonimlashtirib yozing.",
               "Nega bemor ma'lumotini AI'ga kiritmaslik kerak?"],
     "answers": ["Aniqroq so'rov:", "Anonim ko'rinishi:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "25-dars - variantlar (talabaga).pdf", "25", "Sun'iy intellektdan foydalanish", VARIANTS)
    print("tayyor")
