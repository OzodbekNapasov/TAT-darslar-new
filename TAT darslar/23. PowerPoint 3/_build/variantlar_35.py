# -*- coding: utf-8 -*-
"""PowerPoint 23-dars (yakuniy ish): 35 ta taqdimot mavzusi.

Natija (23. PowerPoint 3/tarqatma/):
  23-dars - 35 variantli yakuniy ish (talabaga).pdf     bitta A4: № | mavzu | F.I.Sh. jadvali va bitta qator izoh
  23-dars - 35 variant royxati (o'qituvchi).xlsx        variant, mavzu, F.I.Sh., baho ustunlari
Ishga tushirish:  python variantlar_35.py
"""
import html
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "_build"))
from tarqatma import html_to_pdf  # noqa: E402

OUT = ROOT / "tarqatma"

MAVZULAR = [
    "Qo'l yuvish qoidalari", "Sog'lom ovqatlanish", "Gripp profilaktikasi", "Qon bosimini o'lchash",
    "Birinchi yordam", "Tish gigienasi", "Uyqu gigienasi", "Jismoniy faollik", "Chekishning zarari",
    "Vitaminlar", "Emlash kalendari", "Qandli diabet", "Yurak va qon tomirlar", "Suv ichish tartibi",
    "Ko'z gigienasi", "Stress va uni kamaytirish", "Ona va bola salomatligi", "Bolalar ovqatlanishi",
    "Allergiya", "Quyosh va terini himoya qilish", "Infeksiyaning oldini olish", "Dori vositalarini saqlash",
    "Tana haroratini o'lchash", "Umurtqa salomatligi", "Qon donorligi", "Isitma va birinchi yordam",
    "Jarohatni parvarish qilish", "To'g'ri o'tirish qoidalari", "Bosh og'rig'i", "Kompyuterda ishlash gigienasi",
    "Telefon va salomatlik", "Issiq urishi", "Qishda sovuqdan saqlanish", "Hamshiralik jarayoni",
    "Bemorni parvarishlash",
]
assert len(MAVZULAR) == 35

IZOH = ("kamida 7 slayd: titul, mavzu bo'yicha slaydlar, rasm, jadval yoki diagramma, animatsiya va o'tish, xulosa. "
        "Fayl: <b>Familiya_23_N.pptx</b> (N: variant raqami)")

CSS = """
@page { size: A4; margin: 0; }
body { margin: 0; font-family: "Times New Roman", Times, serif; color: #000; }
.page { width: 210mm; height: 296mm; padding: 10mm 14mm; box-sizing: border-box; overflow: hidden; }
h1 { font-size: 16pt; margin: 0 0 1mm; }
p { font-size: 12pt; margin: 0 0 3mm; }
table { border-collapse: collapse; width: 100%; font-size: 12.5pt; }
th, td { border: 1px solid #000; padding: 0.8mm 2.5mm; text-align: left; }
th { background: #eee; }
td.n { text-align: center; width: 12mm; }
td.f { width: 70mm; }
"""


def pdf(path):
    rows = "".join('<tr><td class="n">%d</td><td>%s</td><td class="f"></td></tr>' % (k, html.escape(m))
                   for k, m in enumerate(MAVZULAR, 1))
    doc = ('<!doctype html><html lang="uz"><head><meta charset="utf-8"><title>23-dars mavzular</title><style>%s</style></head><body>'
           '<div class="page"><h1>23-dars. PowerPoint: yakuniy ish, taqdimot mavzulari</h1>'
           '<p><b>Izoh:</b> %s</p>'
           '<table><tr><th>№</th><th>Taqdimot mavzusi</th><th>F.I.Sh.</th></tr>%s</table></div></body></html>'
           % (CSS, IZOH, rows))
    return html_to_pdf(doc, path)


def teacher_xlsx(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Mavzular"
    ws.append(["Variant", "Taqdimot mavzusi", "F.I.Sh.", "Baho"])
    for k, m in enumerate(MAVZULAR, 1):
        ws.append([k, m, "", ""])
    thin = Side(style="thin", color="000000")
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="FCE4D6")
        c.alignment = Alignment(horizontal="center", vertical="center")
    for col, w in zip("ABCD", [9, 36, 34, 8]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows():
        for c in row:
            c.border = Border(left=thin, right=thin, top=thin, bottom=thin)
    ws.freeze_panes = "A2"
    wb.save(path)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    p = pdf(OUT / "23-dars - 35 variantli yakuniy ish (talabaga).pdf")
    teacher_xlsx(OUT / "23-dars - 35 variant royxati (o'qituvchi).xlsx")
    print("tayyor:", p.name)
