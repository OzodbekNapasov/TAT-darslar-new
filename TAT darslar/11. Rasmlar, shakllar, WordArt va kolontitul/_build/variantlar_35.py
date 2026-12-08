# -*- coding: utf-8 -*-
"""Word yakuniy ish (11-dars): 35 ta variant, ko'rsatmasiz oddiy jadval.

Natija (11-dars/tarqatma/):
  11-dars - 35 variantli yakuniy ish (talabaga).pdf   A4 ikki yarim: mavzu, jadval (WordArt, matn, jadval, rasm) va bitta qator izoh
Rasmlar: tarqatma/rasmlar.zip (shu papkadagi 8 ta rasm).
Ishga tushirish:  python variantlar_35.py
"""
import html
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from tarqatma import make_pdf  # noqa: E402

# (mavzu, WordArt matni, matn, (1-ustun, 2-ustun), 3 qator, rasm)
T = [
    ("Qo'l gigienasi", "QO'LNI TOZA TUTING", "Qo'l yuvish infeksiyadan saqlanishning eng oddiy usuli. Qo'lni sovun bilan kamida 20 soniya yuvish kerak.",
     ("Qachon", "Nima bilan"), [("Bemorga yaqinlashishdan oldin", "Sovun va suv"), ("Muolajadan keyin", "Antiseptik"), ("Ovqatdan oldin", "Sovun va suv")], "qol-yuvish"),
    ("Qon bosimi me'yori", "QON BOSIMINI NAZORAT QILING", "Qon bosimi kuniga bir marta, bir xil vaqtda o'lchanadi. O'lchashdan oldin 5 daqiqa tinch o'tirish kerak.",
     ("Holat", "Ko'rsatkich"), [("Me'yor", "120/80"), ("Yuqori", "140/90 dan yuqori"), ("Past", "90/60 dan past")], "tonometr"),
    ("Tana harorati", "HARORATNI TO'G'RI O'LCHANG", "Tana harorati qo'ltiq ostida 5-7 daqiqa o'lchanadi. Termometr har ishlatilgandan keyin dezinfeksiya qilinadi.",
     ("Harorat", "Holat"), [("36,0 - 36,9", "Me'yor"), ("37,0 - 37,9", "Subfebril"), ("38,0 dan yuqori", "Isitma")], "tonometr"),
    ("Sog'lom ovqatlanish", "TO'G'RI OVQATLANING", "Kuniga 4-5 marta oz-ozdan ovqatlanish foydali. Ratsionda sabzavot va mevalar ko'p bo'lishi kerak.",
     ("Ovqat", "Vaqti"), [("Nonushta", "07:00 - 08:00"), ("Tushlik", "12:00 - 13:00"), ("Kechki ovqat", "18:00 - 19:00")], "ovqatlanish"),
    ("Gripp profilaktikasi", "GRIPPDAN SAQLANING", "Gripp havo-tomchi yo'li bilan yuqadi. Emlash va qo'l gigienasi kasallanish xavfini kamaytiradi.",
     ("Chora", "Qachon"), [("Emlash", "Oktabr - noyabr"), ("Niqob taqish", "Epidemiya davrida"), ("Xonani shamollatish", "Har 2 soatda")], "mikrob"),
    ("Birinchi yordam qutichasi", "BIRINCHI YORDAM", "Har bir xonadonda birinchi yordam qutichasi bo'lishi kerak. Dorilarning yaroqlilik muddati har oy tekshiriladi.",
     ("Vosita", "Nima uchun"), [("Bint", "Jarohatni bog'lash"), ("Yod", "Jarohat atrofini artish"), ("Termometr", "Haroratni o'lchash")], "dori-vositalari"),
    ("Tish gigienasi", "TISHLARINGIZNI ASRANG", "Tishlar kuniga ikki marta, kamida 2 daqiqa tozalanadi. Tish cho'tkasi har 3 oyda almashtiriladi.",
     ("Qoida", "Vaqti"), [("Tish tozalash", "Ertalab va kechqurun"), ("Og'iz chayish", "Ovqatdan keyin"), ("Stomatolog ko'rigi", "Yiliga 2 marta")], "kasalxona"),
    ("Sog'lom uyqu", "YAXSHI UXLANG", "Kattalar uchun kuniga 7-8 soat uyqu yetarli. Uxlashdan bir soat oldin telefon va televizordan voz keching.",
     ("Yosh", "Uyqu (soat)"), [("Bola", "10 - 12"), ("O'smir", "8 - 10"), ("Kattalar", "7 - 8")], "stetoskop"),
    ("Jismoniy faollik", "HARAKATDA BARAKA", "Kuniga 30 daqiqa piyoda yurish yurakni mustahkamlaydi. Mashqlarni sekin boshlab, asta-sekin oshirish kerak.",
     ("Mashq", "Davomiyligi"), [("Piyoda yurish", "30 daqiqa"), ("Badantarbiya", "15 daqiqa"), ("Suzish", "45 daqiqa")], "yurak"),
    ("Chekishning zarari", "CHEKISHNI TASHLANG", "Tamaki tutuni o'pka va yurakka zarar yetkazadi. Chekishni tashlagan odamning sog'lig'i bir necha oyda yaxshilanadi.",
     ("Muddat", "O'zgarish"), [("1 kun", "Qondagi is gazi kamayadi"), ("1 oy", "Nafas olish yengillashadi"), ("1 yil", "Yurak xavfi ikki baravar kamayadi")], "yurak"),
    ("Vitaminlar", "VITAMINLAR - SALOMATLIK", "Vitaminlar organizmga oziq-ovqat bilan kiradi. Har xil va to'g'ri ovqatlanish vitamin yetishmovchiligining oldini oladi.",
     ("Vitamin", "Manbasi"), [("C vitamini", "Limon, na'matak"), ("A vitamini", "Sabzi, jigar"), ("D vitamini", "Baliq, quyosh nuri")], "ovqatlanish"),
    ("Emlash", "EMLASH - HIMOYA", "Emlash xavfli yuqumli kasalliklardan himoya qiladi. Emlash milliy kalendar asosida bepul o'tkaziladi.",
     ("Emlash", "Yoshi"), [("Gepatit B", "Tug'ilganda"), ("BTsJ", "2-5 kunlik"), ("Qizamiq", "12 oylik")], "dori-vositalari"),
    ("Qandli diabet", "QANDNI NAZORAT QILING", "Qandli diabetda qondagi qand miqdori muntazam tekshiriladi. To'g'ri ovqatlanish va harakat qandni me'yorda saqlaydi.",
     ("Ko'rsatkich", "Me'yor (mmol/l)"), [("Och qoringa", "3,3 - 5,5"), ("Ovqatdan 2 soat keyin", "7,8 gacha"), ("Glikirlangan gemoglobin", "6% gacha")], "tonometr"),
    ("Yurak salomatligi", "YURAGINGIZNI ASRANG", "Yurak kasalliklarining asosiy sabablari: chekish, ortiqcha vazn va kam harakat. Bosim va xolesterinni nazorat qilish kerak.",
     ("Xavf omili", "Chora"), [("Ortiqcha vazn", "Parhez va harakat"), ("Yuqori bosim", "Muntazam o'lchash"), ("Stress", "Dam olish")], "yurak"),
    ("Suv ichish tartibi", "SUV - HAYOT", "Kattalar kuniga 1,5-2 litr suv ichishi kerak. Issiq kunlarda va mashqdan keyin suv ko'proq ichiladi.",
     ("Vaqt", "Miqdor"), [("Ertalab", "1 stakan"), ("Ovqatdan oldin", "1 stakan"), ("Mashqdan keyin", "2 stakan")], "ovqatlanish"),
    ("Ko'z gigienasi", "KO'ZINGIZNI ASRANG", "Kompyuterda ishlaganda har 20 daqiqada ko'zga dam berish kerak. Ekran ko'zdan 50-70 sm uzoqlikda bo'ladi.",
     ("Qoida", "Qiymat"), [("Ekrangacha masofa", "50 - 70 sm"), ("Dam olish", "Har 20 daqiqada"), ("Ko'z mashqi", "Kuniga 3 marta")], "stetoskop"),
    ("Stressni kamaytirish", "XOTIRJAM BO'LING", "Uzoq davom etgan stress sog'liqqa zarar beradi. To'g'ri nafas olish va sayr qilish asabni tinchlantiradi.",
     ("Usul", "Vaqti"), [("Chuqur nafas olish", "5 daqiqa"), ("Toza havoda sayr", "30 daqiqa"), ("Yaxshi uyqu", "7-8 soat")], "yurak"),
    ("Ona va bola salomatligi", "ONA VA BOLA", "Homilador ayol shifokor ko'rigidan muntazam o'tib turishi kerak. To'g'ri ovqatlanish ona va bola salomatligi uchun muhim.",
     ("Tekshiruv", "Muddat"), [("Birinchi ko'rik", "12 haftagacha"), ("UZI", "Har trimestrda"), ("Qon tahlili", "Har oy")], "kasalxona"),
    ("Bolalar ovqatlanishi", "BOLALAR OVQATI", "Bolaning ovqati yoshiga mos bo'lishi kerak. Shirinlik va gazli ichimliklar cheklanadi.",
     ("Yoshi", "Ovqatlanish soni"), [("1-3 yosh", "5 marta"), ("4-6 yosh", "4-5 marta"), ("7 yoshdan katta", "4 marta")], "ovqatlanish"),
    ("Allergiya", "ALLERGIYADAN EHTIYOT BO'LING", "Allergiya chang, gulchang, ovqat yoki dori sabab bo'lishi mumkin. Allergenni aniqlab, undan uzoq turish kerak.",
     ("Allergen", "Chora"), [("Chang", "Nam tozalash"), ("Gulchang", "Bahorda niqob taqish"), ("Dori", "Shifokorga aytish")], "mikrob"),
    ("Quyoshdan himoya", "QUYOSHDAN SAQLANING", "Quyosh nuri soat 11 dan 16 gacha eng kuchli bo'ladi. Bu vaqtda bosh kiyim va himoya kremi kerak.",
     ("Vosita", "Nima uchun"), [("Bosh kiyim", "Issiq urishidan"), ("Himoya kremi", "Teri kuyishidan"), ("Ko'zoynak", "Ko'zni asrash")], "kasalxona"),
    ("Dori saqlash", "DORILARNI TO'G'RI SAQLANG", "Dorilar bolalar qo'li yetmaydigan joyda saqlanadi. Yaroqlilik muddati o'tgan dori ishlatilmaydi.",
     ("Dori turi", "Saqlash joyi"), [("Tabletkalar", "Quruq, qorong'i joy"), ("Vaksinalar", "Muzlatgich (+2...+8)"), ("Malhamlar", "Salqin joy")], "dori-vositalari"),
    ("Umurtqa salomatligi", "QOMATINGIZNI TIK TUTING", "Noto'g'ri o'tirish umurtqa og'rig'iga sabab bo'ladi. Har soatda turib, 5 daqiqa mashq qilish foydali.",
     ("Qoida", "Tavsiya"), [("O'tirish", "Orqa tik, oyoq polda"), ("Tanaffus", "Har soatda 5 daqiqa"), ("Sumka", "Ikki yelkada")], "stetoskop"),
    ("Qon donorligi", "QON BERING - HAYOT BERING", "Sog'lom odam yiliga bir necha marta qon topshirishi mumkin. Bitta donor qoni bir necha bemorga yordam beradi.",
     ("Shart", "Qiymat"), [("Yoshi", "18 - 60"), ("Vazni", "50 kg dan ortiq"), ("Oraliq", "Kamida 60 kun")], "yurak"),
    ("Jarohatni parvarish qilish", "JAROHATNI TOZA TUTING", "Jarohat avval toza suv bilan yuviladi, keyin antiseptik bilan ishlanadi. Bog'lam har kuni almashtiriladi.",
     ("Bosqich", "Vosita"), [("Yuvish", "Toza suv"), ("Ishlash", "Vodorod peroksid"), ("Bog'lash", "Steril bint")], "dori-vositalari"),
    ("Issiq urishi", "ISSIQDAN EHTIYOT BO'LING", "Issiq urishida bosh og'riydi, ko'ngil ayniydi va harorat ko'tariladi. Bemor salqin joyga olib o'tiladi.",
     ("Belgi", "Yordam"), [("Bosh og'rig'i", "Salqin joyga o'tkazish"), ("Chanqoq", "Suv ichirish"), ("Yuqori harorat", "Ho'l sochiq qo'yish")], "kasalxona"),
    ("Sovuqdan saqlanish", "QISHDA ISSIQ KIYINING", "Qishda bir necha qavat kiyim kiyish issiqni yaxshi saqlaydi. Sovuq urgan joy ishqalanmaydi, asta isitiladi.",
     ("Kiyim", "Nima uchun"), [("Bosh kiyim", "Issiqlik boshdan ketadi"), ("Qo'lqop", "Barmoqlarni asrash"), ("Issiq poyabzal", "Oyoqni sovuqdan saqlash")], "mikrob"),
    ("Kompyuterda ishlash", "TO'G'RI ISHLANG", "Kompyuter oldida uzoq o'tirish ko'z va bel charchog'iga olib keladi. Ish joyi to'g'ri jihozlanishi kerak.",
     ("Qism", "Talab"), [("Ekran", "Ko'z balandligida"), ("Stul", "Suyanchiqli"), ("Yorug'lik", "Chap tomondan")], "kasalxona"),
    ("Telefon va salomatlik", "TELEFONGA BOG'LANMANG", "Telefonda uzoq vaqt o'tirish uyqu va ko'zga zarar beradi. Uxlashdan oldin telefonni chetga qo'yish kerak.",
     ("Maslahat", "Qanday"), [("Ekran vaqti", "Kuniga 2 soatgacha"), ("Uxlashdan oldin", "1 soat telefonsiz"), ("Ovqat paytida", "Telefonsiz")], "mikrob"),
    ("Bosh og'rig'i", "BOSH OG'RIG'IGA E'TIBOR", "Bosh og'rig'i charchoq, uyqusizlik yoki bosim o'zgarishidan bo'lishi mumkin. Tez-tez qaytarilsa, shifokorga murojaat qilinadi.",
     ("Sabab", "Chora"), [("Charchoq", "Dam olish"), ("Uyqusizlik", "Rejali uyqu"), ("Suv kamligi", "Ko'proq suv ichish")], "stetoskop"),
    ("Hamshiralik jarayoni", "HAMSHIRALIK JARAYONI", "Hamshiralik jarayoni besh bosqichdan iborat. Har bir bosqich hujjatda qayd etiladi.",
     ("Bosqich", "Mazmuni"), [("Baholash", "Bemor holatini o'rganish"), ("Reja", "Parvarish rejasini tuzish"), ("Bajarish", "Rejani amalga oshirish")], "stetoskop"),
    ("Bemorni parvarishlash", "BEMORGA G'AMXO'RLIK", "Yotgan bemorning holati har kuni kuzatiladi. Choyshab va kiyim toza bo'lishi kerak.",
     ("Ish", "Necha marta"), [("Harorat o'lchash", "Kuniga 2 marta"), ("Choyshab almashtirish", "Har kuni"), ("Xonani shamollatish", "Kuniga 3 marta")], "kasalxona"),
    ("Dezinfeksiya", "TOZALIK - SALOMATLIK", "Dezinfeksiya kasallik qo'zg'atuvchilarini yo'q qiladi. Eritmalar ko'rsatmaga muvofiq tayyorlanadi.",
     ("Obyekt", "Vosita"), [("Qo'l", "Antiseptik"), ("Asboblar", "Dezinfeksiya eritmasi"), ("Pol", "Xlorli eritma")], "mikrob"),
    ("Shifoxona tartibi", "SHIFOXONA TARTIBI", "Shifoxonada kun tartibiga rioya qilish bemorning tez tuzalishiga yordam beradi. Tashrif vaqti belgilangan.",
     ("Tadbir", "Vaqti"), [("Uyg'onish", "07:00"), ("Shifokor ko'rigi", "09:00 - 11:00"), ("Tashrif vaqti", "16:00 - 18:00")], "kasalxona"),
    ("Pulsni o'lchash", "PULSNI TEKSHIRING", "Puls bilak arteriyasida 1 daqiqa sanaladi. Jismoniy yuklamadan keyin puls tezlashadi.",
     ("Yosh", "Puls (zarba/daqiqa)"), [("Chaqaloq", "120 - 140"), ("Bola", "80 - 100"), ("Kattalar", "60 - 80")], "yurak"),
]
assert len(T) == 35

IZOH = ("matn Times New Roman 14, 1,5 interval, kenglik bo'yicha; jadval va rasm (rasmlar.zip) qo'shing; "
        "yuqori kolontitulda F.I.Sh. va guruh, pastda sahifa raqami. Fayl: <b>Familiya_11_%d.docx</b>")


def card(k, spec):
    mavzu, wa, matn, head, rows, rasm = spec
    e = html.escape
    inner = ('<table class="dt" style="width:auto;margin:0"><tr><th>%s</th><th>%s</th></tr>%s</table>'
             % (e(head[0]), e(head[1]), "".join("<tr><td>%s</td><td>%s</td></tr>" % (e(a), e(b)) for a, b in rows)))
    tbl = ('<table class="dt"><tr><th style="width:24mm">WordArt</th><td><b>%s</b></td></tr>'
           '<tr><th>Matn</th><td>%s</td></tr>'
           '<tr><th>Jadval</th><td>%s</td></tr>'
           '<tr><th>Rasm</th><td>%s.png</td></tr></table>' % (e(wa), e(matn), inner, rasm))
    return {"mavzu": e(mavzu), "extra": tbl, "note": IZOH % k}


if __name__ == "__main__":
    out = make_pdf(ROOT / "tarqatma" / "11-dars - 35 variantli yakuniy ish (talabaga).pdf", "11", "Word: yakuniy amaliy ish",
                   [card(k, T[k - 1]) for k in range(1, 36)], plain=True)
    print("tayyor:", out.name)
