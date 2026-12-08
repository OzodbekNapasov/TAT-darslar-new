# -*- coding: utf-8 -*-
"""24-dars: Google Chrome va Telegram Desktop."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from qolip import (build_page, callout, crumb, downloads, kc, section, shot, shots, steps, table)  # noqa: E402
from tarqatma import make_pdf  # noqa: E402

ICON = '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'

S = []

S.append(section(
    "sec-chrome", "1-Qism", "Google Chrome oynasi",
    "Chrome — internetda ishlash uchun brauzer. Brauzer sahifalarni ochadi, ammo ularning <strong>to'g'riligiga javob bermaydi</strong>: buni siz tekshirasiz.",
    shot("chrome-2-yangi-varaq.jpg", "<b>1-rasm.</b> Chrome oynasi (yangi varaq). Yuqorida <b>varaqlar</b> (tab) qatori va \"+\" tugmasi, undan pastda <b>manzil satri</b>, chap tomonda \"orqaga\", \"oldinga\", \"yangilash\", o'ng tomonda profil va menyu (uch nuqta).") +
    table(["Qism", "Nima uchun"], [
        ["<b>Varaq (tab)</b>", "Har bir ochiq sahifa. Bir nechta sahifa bitta oynada"],
        ["<b>Manzil satri</b>", "Sayt manzilini yozasiz yoki qidiruv so'zini kiritasiz"],
        ["<b>Orqaga / Oldinga</b>", "Oldingi yoki keyingi sahifaga qaytish"],
        ["<b>Yangilash</b>", "Sahifani qayta yuklash"],
        ["<b>Profil</b>", "Kim kirganini ko'rsatadi. Ommaviy kompyuterda hisobga kirmang"],
        ["<b>Menyu (uch nuqta)</b>", "Sozlamalar, tarix, yuklanganlar"],
    ])
))

S.append(section(
    "sec-qidiruv", "2-Qism", "Qidiruv va manbani tekshirish",
    "Tibbiy savolga javob qidirsangiz, natijalarning <strong>hammasi ishonchli emas</strong>. Qaysi sahifa manba ekanini ko'ring.",
    shot("chrome-1-qidiruv.jpg", "<b>2-rasm.</b> \"qon bosimi me'yori\" qidirildi. Natija tepasida sun'iy intellekt javobi (\"Обзор от ИИ\") turibdi, pastda esa ijtimoiy tarmoq postlari. Bu ikkalasini ham <b>albatta tekshiring</b>.") +
    table(["Natija turi", "Ishonch darajasi", "Nima qilish kerak"], [
        ["Sun'iy intellekt javobi (qidiruv tepasida)", "Xato qilishi mumkin", "Manba havolasini oching, rasmiy sayt bilan solishtiring"],
        ["Ijtimoiy tarmoq posti (Instagram, Telegram)", "Past", "Tibbiy qaror uchun asos qilmang"],
        ["Vazirlik, JSST (<b>who.int</b>), universitet, tibbiy darslik", "Yuqori", "Ana shu manbalardan foydalaning"],
        ["Savdo yoki reklama sahifasi", "Past", "Dori sotish maqsadi bo'lishi mumkin"],
    ]) +
    '<h3 style="margin:1.4rem 0 0.4rem">Qidiruvni aniqlashtirish</h3>' +
    table(["Yozilishi", "Natijasi"], [
        ['<b>"qon bosimi me\'yori"</b> (qo\'shtirnoqda)', "Aynan shu ibora bor sahifalar"],
        ["<b>gripp -reklama</b> (minus)", "\"reklama\" so'zi bor sahifalarni olib tashlaydi"],
        ["<b>site:who.int gipertoniya</b>", "Faqat who.int saytida qidiradi"],
        ["<b>filetype:pdf profilaktika</b>", "Faqat PDF fayllarni topadi"],
    ]) +
    callout("warn", "Savol berayotganda bemor ism-sharifi, telefoni va tashxisini qidiruv satriga <b>yozmang</b>: bu so'rovlar saqlanadi.")
))

S.append(section(
    "sec-tab", "3-Qism", "Chrome'da tezkor tugmalar",
    "Bu tugmalar vaqtni tejaydi. Hammasini yodlash shart emas, 5-6 tasini eslab qolsangiz yetadi.",
    table(["Tugma", "Nima qiladi"], [
        [kc("Ctrl + T"), "Yangi varaq ochadi"],
        [kc("Ctrl + W"), "Joriy varaqni yopadi"],
        [kc("Ctrl + Shift + T"), "Tasodifan yopilgan varaqni qaytaradi"],
        [kc("Ctrl + Tab"), "Keyingi varaqqa o'tadi"],
        [kc("Ctrl + L"), "Manzil satrini belgilaydi (yozishga tayyor)"],
        [kc("Ctrl + F"), "Sahifa ichidan so'z qidiradi"],
        [kc("Ctrl + D"), "Sahifani xatcho'pga qo'shadi"],
        [kc("Ctrl + J"), "Yuklab olingan fayllar ro'yxatini ochadi"],
        [kc("Ctrl + H"), "Ko'rilgan sahifalar tarixini ochadi"],
        [kc("Ctrl + P"), "Sahifani chop etadi yoki PDF qiladi (19-dars)"],
        [kc("Ctrl + Shift + N"), "Inkognito oynasi ochadi"],
    ]) +
    callout("good", "Sahifani PDF qilib saqlash: " + kc("Ctrl + P") + " > printer o'rniga <b>\"PDF sifatida saqlash\"</b> ni tanlang. Bu 19-dars bilan bir xil g'oya.")
))

S.append(section(
    "sec-xavfsiz", "4-Qism", "Yuklab olish, parol va shaxsiy ma'lumot",
    "Internet xavfli joy bo'lishi mumkin. Quyidagi qoidalar ko'p muammodan saqlaydi.",
    table(["Vaziyat", "To'g'ri xatti-harakat"], [
        ["Fayl yuklab olish", "Faqat rasmiy saytdan. <b>.exe</b> va <b>.bat</b> fayllarni noma'lum saytdan ochmang"],
        ["\"Siz yutdingiz\", \"Kompyuteringiz buzilgan\" oynasi", "Yopib qo'ying: bu aldov, hech qaerga bosmang"],
        ["Chrome parolni saqlash taklifi", "Shaxsiy kompyuterda mumkin, <b>ommaviy kompyuterda yo'q</b>"],
        ["Ommaviy kompyuterda shaxsiy hisobga kirgan bo'lsangiz", "Ishni tugatgach chiqing (Выйти). Inkognito oynasidan foydalaning"],
        ["Sayt \"parol yoki karta raqami\" so'raydi", "Manzilni tekshiring (to'g'ri yozilganmi, qulf belgisi bormi)"],
        ["Brauzer tarixi va keshi", "Boshqa odam foydalanadigan kompyuterda: Ctrl + Shift + Delete bilan tozalang"],
    ]) +
    callout("danger", "Tibbiy tizim paroli va bemor ma'lumotlari faqat <b>ish kompyuterida</b>, ishonchli tarmoqda ishlatiladi. Chrome'da bunday parolni saqlab qo'ymang.")
))

S.append(section(
    "sec-opera", "5-Qism", "Opera GX brauzeri",
    "Kompyuterda Chrome'dan tashqari <strong>Opera GX</strong> brauzeri ham bor. U Chrome kabi <strong>Chromium</strong> asosida ishlaydi, shuning uchun asosiy ishlar (varaq ochish, qidiruv, xatcho'p, yuklab olish) bir xil bajariladi.",
    table(["", "Chrome", "Opera GX"], [
        ["Varaq, manzil satri, qidiruv", "Bor", "Bor, ko'rinishi biroz boshqacha"],
        ["Tezkor tugmalar (Ctrl + T, W, L, F, D)", "Ishlaydi", "Ko'pchiligi shunday ishlaydi, o'zingiz sinab ko'ring"],
        ["Xabar almashish dasturlari", "Brauzer ichida yo'q", "Yon panelda Telegram va boshqalarni ochish mumkin (versiyaga qarab)"],
        ["Resurs cheklovlari", "Yo'q", "\"GX Control\": xotira, protsessor va tarmoqni cheklash (versiyaga qarab)"],
        ["Reklama to'sgichi, VPN", "Qo'shimcha o'rnatiladi", "Ichiga qurilgan bo'lishi mumkin (sozlamalardan yoqiladi)"],
    ]) +
    callout("warn", "Brauzerning VPN yoki proksi imkoniyatini <b>tibbiy axborot tizimiga kirishdan oldin o'chiring</b>: tizim kutilmagan manzildan kirishni bloklashi mumkin. Dars uchun asosiy brauzer qilib <b>Chrome</b> ishlatiladi, Opera GX esa qo'shimcha."
    ) +
    callout("", "Opera GX'da yon paneldagi Telegram va boshqa messenjerlarga kirgan bo'lsangiz, ommaviy kompyuterda ishdan keyin <b>chiqing</b> va brauzer tarixini tozalang (4-qismdagi qoidalar shu yerda ham amal qiladi).")
))

S.append(section(
    "sec-tg", "6-Qism", "Telegram Desktop: kirish",
    "Telegram Desktop — telefondagi Telegram'ning kompyuter varianti. Dastur <b>desktop.telegram.org</b> rasmiy saytidan olinadi. Hisob telefon raqamingizga bog'liq.",
    shots(("tg-3-start.jpg", "<b>3-rasm.</b> Telegram Desktop birinchi ochilganda. \"Start Messaging\" tugmasi kirishni boshlaydi."),
          ("tg-4-kirish.jpg", "<b>4-rasm.</b> Kirish usuli: telefondagi Telegram bilan <b>QR-kodni skanerlash</b> yoki \"Log in using phone number\" (telefon raqami orqali). Rasmda QR-kod yashirilgan.")) +
    steps(
        "Telefonda Telegram'ni oching: <b>Sozlamalar > Qurilmalar > Qurilma ulash</b>.",
        "Kompyuterdagi QR-kodni telefon bilan skanerlang.",
        "Kirgandan keyin chatlaringiz kompyuterda ham ko'rinadi."
    ) +
    callout("warn", "QR-kodni yoki tasdiqlash kodini hech kimga <b>ko'rsatmang</b>: ular orqali hisobingizga kirish mumkin. Kod faqat sizning o'zingizga SMS yoki Telegram orqali keladi.")
))

S.append(section(
    "sec-menyu", "7-Qism", "Menyu va sozlamalar",
    "Chap yuqoridagi uch chiziqli tugma menyuni ochadi. Quyidagi rasmlar Telegram'ning o'zbekcha interfeysidan olingan.",
    shots(("tg-1-menyu.jpg", "<b>5-rasm.</b> Menyu: Yangi guruh, Yangi kanal, Kontaktlar, Chaqiruvlar, Saqlangan xabarlar, Sozlamalar, Tungi rejim."),
          ("tg-2-sozlamalar.jpg", "<b>6-rasm.</b> Sozlamalar bo'limlari: bildirishnomalar, maxfiylik va xavfsizlik, chat sozlamalari, chat jildlari, til.")) +
    table(["Menyu bandi", "Nima uchun"], [
        ["<b>Saqlangan xabarlar</b>", "Faqat o'zingiz ko'radigan chat. Fayl yoki eslatmani o'zingizga yuborish uchun qulay"],
        ["<b>Yangi guruh</b>", "Bir nechta odam gaplashadigan chat (masalan, o'quv guruhi)"],
        ["<b>Yangi kanal</b>", "Bir kishi yozadi, ko'pchilik o'qiydi (e'lonlar)"],
        ["<b>Kontaktlar</b>", "Telefon raqami bo'yicha odamlar"],
        ["<b>Tungi rejim</b>", "To'q ko'rinish: ko'zga yengil"],
    ]) +
    callout("good", "Sozlamalarning <b>\"Maxfiylik va xavfsizlik\"</b> bo'limida telefon raqami kimga ko'rinishi, ikki bosqichli tekshiruv va mahalliy kirish kodi (parol) sozlanadi. Ularni yoqib qo'ying.")
))

S.append(section(
    "sec-fayl", "8-Qism", "Fayl yuborish: guruh va kanal",
    "Telegram'da hujjat, rasm va taqdimot yuborish mumkin.",
    steps(
        "Chatni oching va xabar maydonidagi <b>skrepka</b> tugmasini bosing.",
        "Faylni tanlang. Yoki faylni <b>sichqoncha bilan chatga sudrab</b> tashlang.",
        "Rasm yuborganda Telegram uni siqadi. Sifat yo'qolmasligi uchun <b>\"Fayl sifatida\"</b> yuboring.",
        "Matn yozib, <b>Enter</b> bosing."
    ) +
    table(["", "Guruh", "Kanal"], [
        ["Kim yozadi", "Hamma a'zolar", "Faqat admin"],
        ["Maqsad", "Muloqot, savol-javob", "E'lon, material tarqatish"],
        ["Misol", "Hi-26-05 guruhi", "Kafedra e'lonlari"],
    ]) +
    callout("danger", "<b>Bemor ma'lumotini</b> (ism, tashxis, tahlil natijasi, rasm) umumiy guruh yoki kanalga yubormang. Telegram xabarlarini boshqalar ko'chirib olishi mumkin. Bu tibbiy sir.") +
    callout("warn", "Tanish bo'lmagan kanal yoki bot yuborgan <b>havola va faylni ochmang</b>. Tibbiy maslahat berayotgan noma'lum kanallarga ishonmang.")
))

S.append(section(
    "sec-xato", "9-Qism", "Tez-tez uchraydigan xatolar",
    "Quyidagi holatlarni oldindan biling.",
    table(["Xato", "Nima qilish kerak"], [
        ["Qidiruvdagi birinchi javobga ishonib qolish", "Manbani oching, rasmiy sayt bilan solishtiring"],
        ["Ko'p varaq ochilib, kompyuter sekinlashdi", "Keraksiz varaqlarni Ctrl + W bilan yoping"],
        ["Noto'g'ri sahifa tasodifan yopildi", "Ctrl + Shift + T"],
        ["Telegram kodini boshqaga aytish", "Hech qachon aytmang"],
        ["Rasm sifati yomonlashdi", "\"Fayl sifatida\" yuboring"],
        ["Chrome'da boshqa odam hisobi ochiq qoldi", "Chiqib (Выйти), tarixni tozalang"],
    ])
))

S.append(section(
    "sec-amaliy", "10-Qism", "Amaliy topshiriq",
    "Har bir talaba o'z variantini bajaradi (4 variant).",
    downloads([
        ("tarqatma/24-dars - variantlar (talabaga).pdf", "4 variantli tarqatma", "A4, o'rtasidan qirqiladi"),
    ]) +
    callout("", "Telegram bilan ishlashda faqat <b>\"Saqlangan xabarlar\"</b> chatidan va o'z-o'zingizga yuborishdan foydalaning. Boshqa odamlarga sinov xabari yubormang.")
))

S.append(section(
    "sec-reja", "11-Qism • Faqat o'qituvchi", "Dars rejasi (2 soat, 90 daqiqa)",
    "Har bir blokda o'qituvchi ko'rsatadi, talaba darhol takrorlaydi.",
    table(["Daqiqa", "Blok", "O'qituvchi", "Talaba"], [
        ["0-10", "Kirish", "Brauzer nima ekanini aytadi", "Chrome'ni ochadi"],
        ["10-30", "Qidiruv", "Qo'shtirnoq, minus, site: ni ko'rsatadi, manbani tekshirishni tushuntiradi", "3 ta qidiruv bajaradi"],
        ["30-45", "Tezkor tugmalar va xavfsizlik", "Ctrl + T/W/L/F/D ni ko'rsatadi", "Tugmalarni sinab ko'radi"],
        ["45-65", "Telegram", "Menyu, sozlamalar, fayl yuborish", "O'ziga \"Saqlangan xabarlar\" ga fayl yuboradi"],
        ["65-75", "Tibbiy sir", "Bemor ma'lumoti haqida qoidani aytadi", "Muhokama"],
        ["75-90", "Variant", "Tarqatma beradi", "Variantni bajaradi"],
    ]) +
    callout("warn", "Talabalar o'z telefon raqami va shaxsiy chatlarini namoyish qilmasligi kerak. Proyektorda ekranni ko'rsatganda shaxsiy chatlar yopiq bo'lsin."),
    teacher=True
))

S.append(section(
    "sec-baho", "12-Qism • Faqat o'qituvchi", "Baholash mezoni",
    "Variantdagi 4 ta vazifa bo'yicha.",
    table(["Baho", "Shart"], [
        ["5", "4 ta vazifa to'g'ri, manbani tekshirish va xavfsizlik savoliga to'g'ri javob"],
        ["4", "3 ta vazifa to'g'ri"],
        ["3", "2 ta vazifa bajarilgan"],
        ["2", "Qidiruvni yoki Telegram'ni mustaqil ocha olmadi"],
    ]),
    teacher=True, last=True
))

QUIZ = [
    {"q": "Chrome'da yangi varaq ochadigan tugmalar?", "o": ["Ctrl + N", "Ctrl + T", "Ctrl + W", "Ctrl + P"], "a": 1,
     "e": "Ctrl + T (Tab). Ctrl + N yangi oyna ochadi, Ctrl + W esa yopadi."},
    {"q": "Tasodifan yopilgan varaqni qaytarish uchun nima bosiladi?", "o": ["Ctrl + Z", "Ctrl + Shift + T", "Ctrl + Y", "Alt + F4"], "a": 1,
     "e": "Ctrl + Shift + T oxirgi yopilgan varaqni qaytaradi."},
    {"q": "Sahifa ichidan so'z qidirish uchun?", "o": ["Ctrl + F", "Ctrl + G", "Ctrl + K", "Ctrl + M"], "a": 0,
     "e": "Ctrl + F: sahifadagi matn ichidan qidiradi."},
    {"q": "Qidiruvda aniq iborani topish uchun nima qilinadi?", "o": ["Katta harf bilan yoziladi", "Qo'shtirnoq ichiga olinadi", "Oxiriga nuqta qo'yiladi", "Bo'sh qoldiriladi"], "a": 1,
     "e": "\"qon bosimi me'yori\" qo'shtirnoqda yozilsa, aynan shu ibora qidiriladi."},
    {"q": "Tibbiy savolga qaysi manba eng ishonchli?", "o": ["Instagram posti", "Noma'lum kanal", "JSST (who.int) yoki vazirlik sayti", "Reklama sahifasi"], "a": 2,
     "e": "Rasmiy tashkilotlar ma'lumotni tekshirib e'lon qiladi."},
    {"q": "Qidiruv tepasidagi sun'iy intellekt javobiga qanday munosabatda bo'lish kerak?", "o": ["Hamma narsasiga ishonish", "Manbani tekshirish", "Hech qachon o'qimaslik", "Nusxalab hujjatga qo'yish"], "a": 1,
     "e": "Sun'iy intellekt xato qilishi mumkin: manba bilan solishtiring."},
    {"q": "Ommaviy kompyuterda shaxsiy hisobdan ishlagach nima qilinadi?", "o": ["Oynani ochiq qoldiriladi", "Hisobdan chiqiladi (Выйти)", "Kompyuter o'chiriladi, chiqilmaydi", "Hech narsa"], "a": 1,
     "e": "Chiqmasangiz, keyingi odam hisobingizga kirib qolishi mumkin."},
    {"q": "Telegram'ga QR-kod orqali kirish uchun nima qilinadi?", "o": ["Kodni do'stga yuboriladi", "Telefonda Sozlamalar > Qurilmalar > Qurilma ulash orqali QR-kod skanerlanadi", "Kompyuterni qayta ishga tushiriladi", "Hech narsa"], "a": 1,
     "e": "QR-kodni faqat o'z telefoningiz bilan skanerlang."},
    {"q": "Rasm sifati yo'qolmasligi uchun Telegram'da qanday yuboriladi?", "o": ["\"Fayl sifatida\"", "Skrinshot qilib", "Matn qilib", "Bir necha marta"], "a": 0,
     "e": "Oddiy rasmni Telegram siqadi, fayl sifatida esa o'zgarishsiz boradi."},
    {"q": "Bemor tahlil natijasini o'quv guruhi chatiga yuborish mumkinmi?", "o": ["Ha, hamma tibbiyotchi", "Yo'q: bu tibbiy sir", "Faqat kechqurun", "Faqat rasm qilib"], "a": 1,
     "e": "Bemor ma'lumoti begonalarga ko'rsatilmaydi, ommaviy chatlarga yuborilmaydi."},
]
for q in QUIZ:
    assert 0 <= q["a"] < len(q["o"]), q["q"]

CHIPS = [("sec-chrome", "1. Chrome", False), ("sec-qidiruv", "2. Qidiruv", False), ("sec-tab", "3. Tugmalar", False),
         ("sec-xavfsiz", "4. Xavfsizlik", False), ("sec-opera", "5. Opera GX", False), ("sec-tg", "6. Telegram", False), ("sec-menyu", "7. Menyu", False),
         ("sec-fayl", "8. Fayl", False), ("sec-xato", "9. Xatolar", False), ("sec-amaliy", "10. Amaliy ish", False),
         ("sec-reja", "11. Dars rejasi", True), ("sec-baho", "12. Baholash", True)]

PAGE = {
    "n": 24, "title": "Google Chrome va Telegram Desktop", "short": "Chrome va Telegram",
    "cover": "Google Chrome va<br>Telegram Desktop",
    "badge": "24-Dars • Chrome, Telegram",
    "hero_title": "<span>Chrome</span> va <span>Telegram</span> Desktop bilan ishlash",
    "hero_desc": "Brauzerda (Chrome, Opera GX) qidirish va manbani tekshirish, tezkor tugmalar, xavfsizlik qoidalari. Telegram Desktop'ga kirish, menyu, fayl yuborish va <strong>tibbiy sirni saqlash</strong>. Rasmlar haqiqiy dasturlardan olingan, shaxsiy ma'lumotlar yashirilgan.",
    "desc": "Google Chrome: qidiruv, tezkor tugmalar, xavfsizlik. Telegram Desktop: kirish, menyu, fayl yuborish, tibbiy sir.",
    "color": "#60a5fa", "icon": ICON, "chips": CHIPS, "sections": S, "quiz": QUIZ, "quiz_num": "13-Qism",
}

VARIANTS = [
    {"intro": "Dastur: Google Chrome. Hech qanday hisobga kirmang.",
     "tasks": ["Chrome'da <b>gipertoniya profilaktikasi</b> deb qidiring va birinchi 3 natijaning manbasini aniqlang.",
               "Qidiruvni <b>site:who.int</b> bilan takrorlang. Natijalar nimasi bilan farq qildi?",
               "<b>Ctrl + T</b>, <b>Ctrl + L</b>, <b>Ctrl + W</b> tugmalarini Chrome'da, so'ng <b>Opera GX</b>'da ketma-ket sinab ko'ring.",
               "Qaysi manbaga ko'proq ishonasiz va nega?"],
     "answers": ["Ishonchli manba:", "site: farqi:"]},
    {"intro": "Dastur: Google Chrome.",
     "tasks": ["<b>\"qon bosimi me'yori\"</b> iborasini qo'shtirnoqda va qo'shtirnoqsiz qidiring.",
               "Sahifa ichidan <b>Ctrl + F</b> bilan \"120/80\" ni toping.",
               "Sahifani <b>Ctrl + P</b> orqali PDF qiling: Familiya_24_2.pdf",
               "Tasodifan yopilgan varaqni <b>Ctrl + Shift + T</b> bilan qaytaring."],
     "answers": ["Qo'shtirnoq farqi:", "Topilgan natijalar soni:"]},
    {"intro": "Dastur: Telegram Desktop. Faqat \"Saqlangan xabarlar\" bilan ishlang.",
     "tasks": ["Menyuni oching va <b>Saqlangan xabarlar</b> ni tanlang.",
               "Skrepka tugmasi orqali o'zingizga biror <b>namuna faylni</b> yuboring.",
               "Rasmni <b>\"Fayl sifatida\"</b> va oddiy usulda yuborib, farqini solishtiring.",
               "<b>Sozlamalar</b> ichidagi bo'limlarning nomlarini yozing (5 tasini)."],
     "answers": ["Farq:", "Bo'limlar:"]},
    {"intro": "Variant: xavfsizlik savollari. Dasturlarni oching, lekin shaxsiy ma'lumot ko'rsatmang.",
     "tasks": ["Telegram'da <b>Sozlamalar > Maxfiylik va xavfsizlik</b> bo'limini oching (ichidagi qiymatlarni daftarga yozmang).",
               "Qaysi xavfsizlik imkoniyatlari bor, ikkitasini yozing.",
               "Chrome'da ommaviy kompyuterda hisobdan chiqishni qanday bajarasiz? Yozing.",
               "Bemor tahlilini chatga yuborish mumkinmi? Nega?"],
     "answers": ["Xavfsizlik imkoniyatlari:", "Bemor tahlili:"]},
]

if __name__ == "__main__":
    (ROOT / "dars.html").write_text(build_page(PAGE), encoding="utf8")
    (ROOT / "tarqatma").mkdir(exist_ok=True)
    make_pdf(ROOT / "tarqatma" / "24-dars - variantlar (talabaga).pdf", "24", "Chrome va Telegram Desktop", VARIANTS)
    print("tayyor")
