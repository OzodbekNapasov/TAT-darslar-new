# -*- coding: utf-8 -*-
"""Excel 18-dars (yakuniy ish): 35 ta variant.

Natija (18-dars papkasida):
  18-dars - 35 variantli tarqatma (talabaga).pdf     A4 ikki yarim: mavzu, jadval va bitta qator izoh (ko'rsatmasiz)
  18-dars - 35 variant javoblari (o'qituvchi).xlsx   har bir variant uchun kutilgan natijalar va ma'lumotlar
  18-dars - tayyor fayllar/18-variant-NN.xlsx       ma'lumot kiritilgan tayyor fayl (formula va formatsiz)
  18-dars - tayyor fayllar (35 variant).zip         shu 35 fayl bitta arxivda
Ishga tushirish:  python yasash_35.py
Tasodifiy sonlar har doim bir xil chiqadi (seed), shuning uchun qayta yaratish xavfsiz.
"""
import random
import sys
import zipfile
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_build"))
from tarqatma import make_pdf  # noqa: E402

OUT = HERE / "18-dars. Yakuniy ish"

# (mavzu, 6 ta nom, (narx_min, narx_max, qadam), (soni_min, soni_max))
T = [
    ("Dorixona: og'riq qoldiruvchilar", ["Paratsetamol", "Ibuprofen", "Analgin", "Ketorol", "Diklofenak", "Sitramon"], (3000, 25000, 100), (5, 40)),
    ("Dorixona: antibiotiklar", ["Amoksitsillin", "Azitromitsin", "Seftriakson", "Sefazolin", "Siprofloksatsin", "Doksitsiklin"], (8000, 60000, 500), (3, 30)),
    ("Dorixona: vitaminlar", ["Vitamin C", "Vitamin D3", "B12 vitamini", "Kalsiy D3", "Magniy B6", "Multivitamin"], (10000, 80000, 500), (3, 25)),
    ("Dorixona: allergiyaga qarshi", ["Loratadin", "Suprastin", "Setirizin", "Dimedrol", "Tavegil", "Klaritin"], (4000, 30000, 500), (5, 35)),
    ("Dorixona: oshqozon dorilari", ["Omeprazol", "Almagel", "Mezim", "Festal", "No-shpa", "Smekta"], (5000, 40000, 500), (5, 35)),
    ("Dorixona: shamollashga qarshi", ["Aspirin", "Teraflyu", "Koldreks", "Strepsils", "Nazivin", "Ambroksol"], (4000, 45000, 500), (5, 40)),
    ("Tibbiy jihozlar: o'lchash asboblari", ["Tonometr", "Termometr", "Glyukometr", "Pulsoksimetr", "Tarozi", "Bo'y o'lchagich"], (90000, 1500000, 10000), (2, 10)),
    ("Bog'lov materiallari", ["Doka bint", "Elastik bint", "Leykoplastir", "Paxta", "Steril salfetka", "Gips bint"], (1500, 20000, 100), (10, 80)),
    ("Bir martalik buyumlar", ["Shprits 5 ml", "Shprits 10 ml", "Qo'lqop", "Niqob", "Xalat", "Tomizgich"], (500, 15000, 100), (20, 150)),
    ("Laboratoriya reaktivlari", ["Glyukoza testi", "Gemoglobin testi", "Xolesterin", "Bilirubin", "Kreatinin", "Mochevina"], (120000, 600000, 5000), (2, 12)),
    ("Laboratoriya idishlari", ["Probirka", "Pipetka", "Kolba", "Stakan", "Petri kosachasi", "Buyum oynasi"], (2000, 30000, 500), (10, 100)),
    ("Tez yordam sumkasi", ["Jgut", "Nashatir spirti", "Yod", "Vodorod peroksid", "Brilliant yashili", "Validol"], (3000, 30000, 500), (3, 20)),
    ("Oshxona: don mahsulotlari (1 kg)", ["Guruch", "Grechka", "Un", "Mosh", "Makaron", "Manka"], (8000, 40000, 500), (10, 80)),
    ("Oshxona: sabzavot va mevalar (1 kg)", ["Olma", "Banan", "Pomidor", "Bodring", "Kartoshka", "Piyoz"], (4000, 30000, 500), (10, 100)),
    ("Oshxona: sut mahsulotlari", ["Sut", "Qatiq", "Kefir", "Tvorog", "Qaymoq", "Pishloq"], (6000, 60000, 500), (5, 50)),
    ("Statsionar: palata jihozlari", ["Karavot", "Tumbochka", "Stul", "Matras", "Choyshab", "Adyol"], (60000, 1800000, 10000), (2, 15)),
    ("Hamshira xonasi: kanselyariya", ["Daftar", "Ruchka", "Papka", "Qog'oz A4 (pachka)", "Marker", "Stepler"], (1500, 45000, 500), (5, 60)),
    ("Kompyuter xonasi jihozlari", ["Sichqoncha", "Klaviatura", "Flesh-xotira", "USB kabel", "Kartrij", "Quloqchin"], (15000, 400000, 5000), (2, 20)),
    ("Dezinfeksiya vositalari", ["Xlorli eritma", "Antiseptik", "Suyuq sovun", "Spirt", "Dezinfeksiya salfetkasi", "Qo'l antiseptigi"], (5000, 60000, 500), (5, 40)),
    ("Emlash xonasi: vaksinalar", ["BTsJ", "Gepatit B", "Qizamiq", "Poliomiyelit", "AKDS", "Gripp"], (25000, 180000, 1000), (10, 90)),
    ("Fizioterapiya jihozlari", ["Massaj to'pi", "Ortopedik yostiq", "Elastik lenta", "Ingalyator", "Isitgich", "Gantel"], (20000, 600000, 5000), (2, 20)),
    ("Bolalar bo'limi buyumlari", ["Termometr", "Emizik", "Shisha", "Tomizg'ich", "Taglik", "Salfetka"], (3000, 80000, 500), (5, 60)),
    ("Stomatologiya kabineti", ["Plomba", "Anestetik", "Tish cho'tkasi", "Tish pastasi", "Chayqov", "Og'iz oynasi"], (8000, 250000, 1000), (3, 40)),
    ("Jarrohlik asboblari", ["Qaychi", "Pinset", "Skalpel", "Jarrohlik ignasi", "Jarrohlik ipi", "Qisqich"], (15000, 350000, 1000), (3, 30)),
    ("Tez yordam mashinasi jihozlari", ["Kislorod balloni", "Nosilka", "Shina", "Kateter", "Niqob", "Elektrod"], (20000, 900000, 5000), (2, 12)),
    ("Infuziya eritmalari", ["Natriy xlorid", "Glyukoza 5%", "Ringer", "Reopoliglyukin", "Kaliy xlorid", "Eufillin"], (8000, 70000, 500), (10, 80)),
    ("Ko'z kabineti", ["Ko'z tomchisi", "Linza eritmasi", "Ko'zoynak ramkasi", "Salfetka", "Ko'z yuvish idishi", "A vitamini"], (6000, 150000, 1000), (3, 30)),
    ("Terapiya: kundalik dorilar", ["Enalapril", "Amlodipin", "Metformin", "Atorvastatin", "Aspirin kardio", "Furosemid"], (5000, 70000, 500), (5, 45)),
    ("Ro'yxatga olish: blanklar", ["Retsept blanki", "Ambulator karta", "Yo'llanma", "Ma'lumotnoma", "Muhr", "Siyoh"], (500, 40000, 100), (20, 200)),
    ("Sanitariya buyumlari", ["Chelak", "Latta", "Supurgi", "Axlat paketi", "Sovun", "Sochiq"], (2000, 40000, 500), (5, 60)),
    ("Reanimatsiya sarf materiallari", ["Datchik", "Elektrod", "Kateter", "Tizim", "Niqob", "Tomizg'ich"], (5000, 300000, 1000), (3, 40)),
    ("Ginekologiya kabineti", ["Ko'zgu", "Qo'lqop", "Test chiziq", "Salfetka", "Jel", "Choyshab"], (3000, 120000, 500), (5, 60)),
    ("Fitoterapiya: o'simlik choylari", ["Romashka", "Yalpiz", "Qalampirmunchoq", "Choy gul", "Zirk", "Arslonquyruq"], (4000, 30000, 500), (5, 50)),
    ("Tibbiy kiyim", ["Xalat", "Bosh kiyim", "Niqob", "Poyabzal", "Qo'lqop", "Fartuk"], (4000, 150000, 1000), (5, 50)),
    ("Sport tibbiyoti", ["Elastik bint", "Sovutuvchi sprey", "Massaj moyi", "Kinezio lenta", "Malham", "Issiq kompress"], (8000, 90000, 500), (3, 40)),
]
assert len(T) == 35


def som(v):
    return f"{int(v):,}".replace(",", " ")


def make_variant(k, spec):
    rnd = random.Random(1800 + k)
    mavzu, nomlar, (p1, p2, st), (q1, q2) = spec
    rows = []
    for nom in nomlar:
        narx = rnd.randrange(p1, p2 + 1, st)
        soni = rnd.randint(q1, q2)
        rows.append((nom, narx, soni, narx * soni))
    jami = [r[3] for r in rows]
    tot, avg = sum(jami), sum(jami) / len(jami)
    big = max(rows, key=lambda r: r[3])
    small = min(rows, key=lambda r: r[3])
    return dict(k=k, mavzu=mavzu, rows=rows, tot=tot, avg=avg, big=big, small=small,
                top=max(rows, key=lambda r: r[3]))


def card_variant(v):
    k = v["k"]
    # Excel ko'rinishi: ustun harflari, qator raqamlari; formula kataklari bo'sh va kulrang, funksiya qavs ichida
    rows = ['<tr class="cl"><td></td>' + "".join(f"<td>{c}</td>" for c in "ABCDE") + "</tr>",
            '<tr><td class="rn">3</td><th>№</th><th>Nomi</th><th>Narxi (so\'m)</th><th>Soni</th>'
            '<th>Jami (so\'m)<br><span class="fh">(C × D)</span></th></tr>']
    rows += [f'<tr><td class="rn">{3 + i}</td><td class="n">{i}</td><td>{n}</td><td class="n">{som(p)}</td>'
             f'<td class="n">{q}</td><td class="f"></td></tr>' for i, (n, p, q, _) in enumerate(v["rows"], 1)]
    rows += ['<tr><td class="rn">10</td><td colspan="5" style="border:none"></td></tr>']
    rows += [f'<tr><td class="rn">{r}</td><td></td><td colspan="3"><b>{t}</b> <span class="fh">({f})</span></td><td class="f"></td></tr>'
             for r, t, f in ((11, "Umumiy summa", "СУММ"), (12, "O'rtacha", "СРЗНАЧ"), (13, "Eng katta", "МАКС"), (14, "Eng kichik", "МИН"))]
    return {
        "mavzu": v["mavzu"],
        "extra": '<table class="dt">' + "".join(rows) + "</table>",
        "note": f"kulrang kataklarga formula yoziladi, qaysi formula ekani qavs ichida; ustunli diagramma. Fayl: <b>Familiya_18_{k}.xlsx</b>",
    }


def ready_xlsx(v, path):
    """Talabaga tayyor fayl: ma'lumot kiritilgan, formula va format yo'q."""
    wb = Workbook()
    ws = wb.active
    ws.title = f"{v['k']}-variant"
    ws.append([v["mavzu"]])
    ws.append([])
    ws.append(["№", "Nomi", "Narxi (so'm)", "Soni", "Jami (so'm)"])
    for i, (n, p, q, _) in enumerate(v["rows"], 1):
        ws.append([i, n, p, q])
    for t, r in (("Umumiy summa", 11), ("O'rtacha", 12), ("Eng katta", 13), ("Eng kichik", 14)):
        ws.cell(row=r, column=2, value=t)
    for col, w in zip("ABCDE", [5, 24, 14, 8, 16]):
        ws.column_dimensions[col].width = w
    wb.save(path)


def teacher_xlsx(vs, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Javoblar"
    head = ["Variant", "Mavzu", "Umumiy summa (E11)", "O'rtacha (E12)", "Eng katta (E13)", "Eng katta summali nom", "Eng kichik (E14)", "Saralangandan keyin 1-qator"]
    ws.append(head)
    for v in vs:
        ws.append([v["k"], v["mavzu"], v["tot"], round(v["avg"], 2), v["big"][3], v["big"][0], v["small"][3], v["top"][0]])
    d = wb.create_sheet("Ma'lumotlar")
    d.append(["Variant", "Mavzu", "№", "Nomi", "Narxi", "Soni", "Jami"])
    for v in vs:
        for i, (n, p, q, j) in enumerate(v["rows"], 1):
            d.append([v["k"], v["mavzu"], i, n, p, q, j])
    thin = Side(style="thin", color="000000")
    for sh, widths in ((ws, [9, 40, 20, 16, 16, 26, 16, 26]), (d, [9, 40, 5, 22, 12, 8, 14])):
        for c in sh[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="D9E1F2")
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        for col, w in zip("ABCDEFGH", widths):
            sh.column_dimensions[col].width = w
        for row in sh.iter_rows():
            for c in row:
                c.border = Border(left=thin, right=thin, top=thin, bottom=thin)
                if isinstance(c.value, (int, float)) and c.column >= 3 and sh is ws:
                    c.number_format = "#,##0"
        sh.freeze_panes = "A2"
    for col in "CDEG":
        for c in ws[col][1:]:
            c.number_format = "#,##0.##"
    wb.save(path)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    vs = [make_variant(k, T[k - 1]) for k in range(1, 36)]
    pdf = make_pdf(OUT / "18-dars - 35 variantli tarqatma (talabaga).pdf", "18", "Excel: yakuniy amaliy ish",
                   [card_variant(v) for v in vs], plain=True)
    teacher_xlsx(vs, OUT / "18-dars - 35 variant javoblari (o'qituvchi).xlsx")
    rd = OUT / "18-dars - tayyor fayllar"
    rd.mkdir(exist_ok=True)
    for v in vs:
        ready_xlsx(v, rd / f"18-variant-{v['k']:02d}.xlsx")
    with zipfile.ZipFile(OUT / "18-dars - tayyor fayllar (35 variant).zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(rd.glob("*.xlsx")):
            z.write(f, f.name)
    print("tayyor:", pdf.name)
