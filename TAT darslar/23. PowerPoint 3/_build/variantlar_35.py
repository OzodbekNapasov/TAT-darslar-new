# -*- coding: utf-8 -*-
"""PowerPoint 23-dars (yakuniy ish): 35 ta variant.

Natija (23. PowerPoint 3/tarqatma/):
  23-dars - 35 variantli yakuniy ish (talabaga).pdf     A4, o'rtasidan qirqiladi
  23-dars - 35 variant royxati (o'qituvchi).xlsx        har bir variantning mavzusi, rasmi, ma'lumotlari, effektlari
Ishga tushirish:  python variantlar_35.py
"""
import random
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from tarqatma import make_pdf  # noqa: E402

OUT = ROOT / "tarqatma"

# (mavzu, 3 ta slayd sarlavhasi, ma'lumot nomi, 4 ta yorliq, (min, max, qadam), rasm)
T = [
    ("Qo'l yuvish qoidalari", ["Nima uchun qo'l yuviladi?", "6 qadam", "Qachon yuvish kerak?"], "Qo'l yuvish davomiyligi (soniya)", ["Sovun bilan", "Antiseptik bilan", "Suv bilan", "Quritish"], (10, 60, 5), "qol-yuvish"),
    ("Sog'lom ovqatlanish", ["Ovqat piramidasi", "Kunlik ratsion", "Zararli odatlar"], "Mahsulot guruhlari ulushi (%)", ["Sabzavot", "Meva", "Don", "Go'sht"], (10, 40, 5), "ovqatlanish"),
    ("Gripp profilaktikasi", ["Gripp belgilari", "Qanday oldini olamiz?", "Qachon shifokorga?"], "Belgilar uchrashi (%)", ["Harorat", "Yo'tal", "Holsizlik", "Tumov"], (20, 90, 5), "mikrob"),
    ("Qon bosimini o'lchash", ["Me'yor ko'rsatkichlari", "O'lchash tartibi", "Ko'p uchraydigan xatolar"], "Bosim guruhlari (%)", ["Past", "Me'yor", "Yuqori", "Juda yuqori"], (5, 60, 5), "tonometr"),
    ("Birinchi yordam", ["Birinchi yordam nima?", "Qon ketganda", "Kuyganda"], "Murojaatlar (holat soni)", ["Qon ketishi", "Kuyish", "Hushdan ketish", "Sinish"], (5, 40, 5), "stetoskop"),
    ("Tish gigienasi", ["Tishni qanday tozalaymiz?", "Cho'tka va pasta", "Tish kasalliklari"], "Tozalash vaqti (soniya)", ["Yuqori tishlar", "Pastki tishlar", "Chap tomon", "O'ng tomon"], (20, 40, 5), "kasalxona"),
    ("Uyqu gigienasi", ["Uyqu nima uchun kerak?", "Sog'lom uyqu qoidalari", "Uyqusizlik sabablari"], "Uyqu davomiyligi (soat)", ["Bola", "O'smir", "Kattalar", "Keksalar"], (6, 12, 1), "stetoskop"),
    ("Jismoniy faollik", ["Harakat foydasi", "Mashqlar turlari", "Haftalik reja"], "Haftalik mashq (daqiqa)", ["Yurish", "Yugurish", "Suzish", "Yoga"], (30, 150, 10), "yurak"),
    ("Chekishning zarari", ["Tamaki tarkibi", "Organlarga ta'siri", "Tashlash yo'llari"], "Zarar ko'rgan organlar (%)", ["O'pka", "Yurak", "Tomirlar", "Og'iz bo'shlig'i"], (10, 70, 5), "yurak"),
    ("Vitaminlar", ["Vitaminlar turlari", "Qaysi mahsulotda?", "Yetishmovchilik belgilari"], "Vitaminga boy mahsulot (mg)", ["Limon", "Sabzi", "Sut", "Baliq"], (5, 60, 5), "ovqatlanish"),
    ("Emlash kalendari", ["Emlash nima?", "Asosiy emlashlar", "Emlashdan keyin"], "Emlash soni (dona)", ["BTsJ", "Gepatit B", "AKDS", "Qizamiq"], (10, 90, 5), "dori-vositalari"),
    ("Qandli diabet", ["Diabet nima?", "Belgilari", "Profilaktika"], "Qand miqdori (mmol/l)", ["Och qoringa", "Ovqatdan keyin", "Kechqurun", "Tunda"], (3, 9, 1), "tonometr"),
    ("Yurak va qon tomirlar", ["Yurak qanday ishlaydi?", "Xavf omillari", "Saqlash yo'llari"], "Xavf omillari (%)", ["Semizlik", "Chekish", "Stress", "Harakatsizlik"], (10, 60, 5), "yurak"),
    ("Suv ichish tartibi", ["Suvning ahamiyati", "Kuniga qancha suv?", "Suv yetishmasa"], "Ichimlik hajmi (ml)", ["Ertalab", "Tushlik", "Kechqurun", "Mashqdan keyin"], (100, 500, 50), "ovqatlanish"),
    ("Ko'z gigienasi", ["Ko'z tuzilishi", "Ko'zni asrash", "Ekran bilan ishlash"], "Ekran vaqti (soat)", ["Kompyuter", "Telefon", "Televizor", "Kitob"], (1, 8, 1), "stetoskop"),
    ("Stress va uni kamaytirish", ["Stress nima?", "Belgilari", "Kamaytirish usullari"], "Stress sabablari (%)", ["O'qish", "Oila", "Ish", "Sog'liq"], (10, 50, 5), "yurak"),
    ("Ona va bola salomatligi", ["Homiladorlikda parvarish", "Yangi tug'ilgan chaqaloq", "Emizish"], "Tekshiruvlar (marta)", ["Shifokor ko'rigi", "Tahlil", "UZI", "Emlash"], (1, 9, 1), "kasalxona"),
    ("Bolalar ovqatlanishi", ["Yosh bo'yicha ovqat", "Foydali mahsulotlar", "Zararli mahsulotlar"], "Ovqatlanish (gramm)", ["Nonushta", "Tushlik", "Poldnik", "Kechki ovqat"], (100, 400, 25), "ovqatlanish"),
    ("Allergiya", ["Allergiya nima?", "Allergenlar", "Birinchi yordam"], "Allergenlar (%)", ["Chang", "Gulchang", "Oziq-ovqat", "Dori"], (10, 50, 5), "mikrob"),
    ("Quyosh va terini himoya qilish", ["Quyosh nuri foydasi", "Kuyish xavfi", "Himoya choralari"], "Quyoshda bo'lish (daqiqa)", ["Ertalab", "Peshin", "Tushdan keyin", "Kechqurun"], (10, 60, 5), "kasalxona"),
    ("Niqob va infeksiyaning oldini olish", ["Infeksiya yo'llari", "Niqobdan foydalanish", "Masofa qoidasi"], "Yuqish yo'llari (%)", ["Havo orqali", "Qo'l orqali", "Narsalar orqali", "Suv orqali"], (10, 60, 5), "mikrob"),
    ("Dori vositalarini saqlash", ["Dori turlari", "Saqlash sharoiti", "Yaroqlilik muddati"], "Saqlash harorati (daraja)", ["Xona harorati", "Muzlatgich", "Issiq joy", "Quyosh ostida"], (2, 30, 2), "dori-vositalari"),
    ("Tana haroratini o'lchash", ["Termometr turlari", "O'lchash joylari", "Harorat me'yori"], "Harorat (daraja)", ["Qo'ltiq", "Og'iz", "Quloq", "Peshona"], (35, 38, 1), "tonometr"),
    ("Umurtqa salomatligi", ["Umurtqa tuzilishi", "To'g'ri o'tirish", "Mashqlar"], "Zo'riqish (%)", ["Bo'yin", "Yelka", "Bel", "Oyoq"], (10, 60, 5), "stetoskop"),
    ("Qon donorligi", ["Donorlik nima?", "Kim donor bo'la oladi?", "Qon guruhlari"], "Qon guruhlari ulushi (%)", ["I guruh", "II guruh", "III guruh", "IV guruh"], (5, 40, 5), "yurak"),
    ("Isitma va birinchi yordam", ["Isitma sabablari", "Uyda yordam", "Qachon tez yordam?"], "Isitma davomiyligi (soat)", ["37 daraja", "38 daraja", "39 daraja", "40 daraja"], (2, 24, 2), "tonometr"),
    ("Jarohatni parvarish qilish", ["Jarohat turlari", "Yuvish va bog'lash", "Infeksiya belgilari"], "Jarohat turlari (holat)", ["Tilinish", "Kesilish", "Ezilish", "Kuyish"], (5, 40, 5), "dori-vositalari"),
    ("To'g'ri o'tirish qoidalari", ["Noto'g'ri o'tirish zarari", "To'g'ri holat", "Tanaffus mashqlari"], "Tanaffus (daqiqa)", ["Har soatda", "Tushlikda", "Ertalab", "Kechqurun"], (2, 20, 2), "stetoskop"),
    ("Bosh og'rig'i", ["Sabablari", "Turlari", "Yordam usullari"], "Sabablar (%)", ["Charchoq", "Stress", "Ob-havo", "Uyqusizlik"], (10, 50, 5), "stetoskop"),
    ("Kompyuterda ishlash gigienasi", ["Ish joyi", "Ko'zni asrash", "Tanaffus"], "Ish vaqti (soat)", ["Ertalab", "Kunduzi", "Kechqurun", "Tunda"], (1, 6, 1), "kasalxona"),
    ("Telefon va salomatlik", ["Zararli ta'siri", "Uyqu va telefon", "Foydalanish qoidalari"], "Telefon vaqti (soat)", ["Ijtimoiy tarmoq", "Video", "O'yin", "Aloqa"], (1, 6, 1), "mikrob"),
    ("Issiq urishi", ["Belgilari", "Birinchi yordam", "Oldini olish"], "Suv ehtiyoji (litr)", ["Ertalab", "Kunduzi", "Kechqurun", "Mashqda"], (1, 4, 1), "ovqatlanish"),
    ("Qishda sovuqdan saqlanish", ["Sovuq ta'siri", "Kiyinish qoidasi", "Shamollash belgilari"], "Kunlik harorat (daraja)", ["Ertalab", "Tushda", "Kechqurun", "Tunda"], (-10, 5, 1), "mikrob"),
    ("Hamshiralik jarayoni", ["Bosqichlar", "Bemorni baholash", "Hujjatlashtirish"], "Bosqichlar vaqti (daqiqa)", ["Baholash", "Reja", "Bajarish", "Natija"], (5, 30, 5), "stetoskop"),
    ("Bemorni parvarishlash", ["Parvarish qoidalari", "Gigiena", "Muloqot"], "Parvarish (marta kuniga)", ["Harorat o'lchash", "Bosim o'lchash", "Dori berish", "Gigiena"], (1, 6, 1), "kasalxona"),
]
assert len(T) == 35

OBYEKT = ["jadval", "ustunli diagramma", "doiraviy diagramma"]
EFFEKT = ["Выцветание", "Вылет", "Появление", "Панорама"]
OTISH = ["Проявление", "Сдвиг", "Вырезание", "Панорама"]


def make(k, spec):
    mavzu, titles, dtitle, labels, (lo, hi, st), rasm = spec
    rnd = random.Random(2300 + k)
    vals = [rnd.randrange(lo, hi + 1, st) for _ in labels]
    ob = OBYEKT[k % 3]
    if ob == "doiraviy diagramma" and ("daraja" in dtitle or "mmol" in dtitle):
        ob = "ustunli diagramma"          # harorat va qand uchun doira ma'noga ega emas
    return dict(k=k, mavzu=mavzu, titles=titles, dtitle=dtitle, labels=labels, vals=vals, rasm=rasm,
                obyekt=ob, effekt=EFFEKT[k % 4], otish=OTISH[(k // 2) % 4])


def card(v):
    k = v["k"]
    tbl = ('<table class="dt"><tr><th>%s</th><th>Qiymat</th></tr>' % v["dtitle"] +
           "".join(f'<tr><td>{a}</td><td class="n">{b}</td></tr>' for a, b in zip(v["labels"], v["vals"])) + "</table>")
    ob = {"jadval": "jadval (2 ustun, 5 qator, sarlavha qatori bilan)",
          "ustunli diagramma": "ustunli diagramma (Гистограмма)",
          "doiraviy diagramma": "doiraviy diagramma (Круговая), foizlarni ko'rsating"}[v["obyekt"]]
    return {
        "intro": f"Mavzu: <b>{v['mavzu']}</b>. 4-slayd uchun <i>shartli</i> ma'lumot (o'quv uchun):",
        "extra": tbl,
        "tasks": [
            f"<b>5 slayd:</b> 1) Titulli (mavzu, F.I.Sh., guruh); 2) \"{v['titles'][0]}\"; 3) \"{v['titles'][1]}\"; 4) \"{v['titles'][2]}\"; 5) Xulosa. Har slaydda 3-4 qisqa qator, shrift kamida 24. Bitta tema (Конструктор).",
            f"<b>2-slaydga</b> <b>{v['rasm']}.png</b> rasmini qo'ying (rasmlar.zip), kichraytirib o'ngga joylashtiring.",
            f"<b>4-slaydga</b> yuqoridagi ma'lumot bilan <b>{ob}</b> yasang.",
            f"<b>3-slayd</b> ro'yxatiga <b>{v['effekt']}</b> animatsiyasini bering (По абзацам). Hamma slaydga <b>{v['otish']}</b> o'tishini qo'llang (Применить ко всем).",
            f"5-slaydda \"Boshiga qaytish\" so'zini 1-slaydga o'tkazuvchi <b>ssilka</b> qiling (Ctrl + K), F5 bilan tekshiring. Saqlang: <b>Familiya_23_{k}.pptx</b> va <b>Familiya_23_{k}.pdf</b>.",
        ],
        "answers": ["Tanlangan tema:", "Ssilka ishladimi:"],
    }


def teacher_xlsx(vs, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Variantlar"
    ws.append(["Variant", "Mavzu", "2-slayd sarlavhasi", "3-slayd sarlavhasi", "4-slayd sarlavhasi", "Rasm (2-slayd)", "4-slaydagi ob'ekt",
               "Ma'lumot nomi", "1-yorliq: qiymat", "2-yorliq: qiymat", "3-yorliq: qiymat", "4-yorliq: qiymat", "Animatsiya (3-slayd)", "O'tish (hamma slayd)"])
    for v in vs:
        pairs = [f"{a}: {b}" for a, b in zip(v["labels"], v["vals"])]
        ws.append([v["k"], v["mavzu"], *v["titles"], v["rasm"] + ".png", v["obyekt"], v["dtitle"], *pairs, v["effekt"], v["otish"]])
    thin = Side(style="thin", color="000000")
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="FCE4D6")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for col, w in zip("ABCDEFGHIJKLMN", [8, 32, 28, 28, 28, 20, 22, 30, 18, 18, 18, 18, 20, 18]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows():
        for c in row:
            c.border = Border(left=thin, right=thin, top=thin, bottom=thin)
            c.alignment = Alignment(vertical="center", wrap_text=True)
    ws.freeze_panes = "C2"
    wb.save(path)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    vs = [make(k, T[k - 1]) for k in range(1, 36)]
    pdf = make_pdf(OUT / "23-dars - 35 variantli yakuniy ish (talabaga).pdf", "23", "PowerPoint: yakuniy amaliy ish", [card(v) for v in vs])
    teacher_xlsx(vs, OUT / "23-dars - 35 variant royxati (o'qituvchi).xlsx")
    print("tayyor:", pdf.name)
