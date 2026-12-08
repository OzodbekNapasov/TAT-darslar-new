# -*- coding: utf-8 -*-
"""19-dars uchun namuna fayllar: Word hisobot (3 bet) va Excel jadval (keng, 40 qator)."""
import random
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

OUT = Path(__file__).resolve().parent.parent / "namuna"
OUT.mkdir(exist_ok=True)
R = random.Random(19)


def style_font(run, size=14, bold=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold


def para(doc, text, bold=False, align=None, size=14, after=6):
    p = doc.add_paragraph()
    r = p.add_run(text)
    style_font(r, size, bold)
    pf = p.paragraph_format
    pf.space_after = Pt(after)
    pf.line_spacing = 1.5
    if align:
        p.alignment = align
    return p


def add_page_number(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = txt
        run._r.append(el)
    style_font(run, 12)


def hisobot():
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(3), Cm(1.5), Cm(2), Cm(2)
    add_page_number(s)
    para(d, "SHAHRISABZ TIBBIYOT TEXNIKUMI", True, WD_ALIGN_PARAGRAPH.CENTER)
    para(d, "Terapiya bo'limining 2026-yil noyabr oyi bo'yicha hisoboti", True, WD_ALIGN_PARAGRAPH.CENTER, after=12)
    para(d, "1. Umumiy ma'lumot", True)
    para(d, "Hisobot davrida bo'limga 148 nafar bemor yotqizildi, 139 nafari davolanib uyiga chiqarildi. "
            "O'rtacha yotoq kuni 7,4 kunni tashkil etdi. Hamshiralar tomonidan barcha tayinlovlar o'z vaqtida bajarildi.")
    para(d, "2. Bemorlarning yosh bo'yicha taqsimoti", True)
    para(d, "Quyidagi jadvalda bemorlar yosh guruhlari bo'yicha keltirilgan. Eng ko'p murojaat 41-60 yosh guruhida kuzatildi.")
    rows = [("Yosh guruhi", "Bemorlar soni", "Ulushi (%)")]
    data = [("0-17 yosh", 12), ("18-40 yosh", 34), ("41-60 yosh", 58), ("61 yosh va katta", 44)]
    tot = sum(n for _, n in data)
    rows += [(a, str(n), f"{n / tot * 100:.1f}".replace(".", ",")) for a, n in data]
    rows.append(("Jami", str(tot), "100,0"))
    t = d.add_table(rows=len(rows), cols=3)
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.text = ""
            r = c.paragraphs[0].add_run(v); style_font(r, 13, i in (0, len(rows) - 1))
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    para(d, "", after=6)
    para(d, "3. Davolash natijalari", True)
    for k in range(1, 7):
        para(d, f"{k}) Bo'limda muolajalar sifati har hafta tekshirib borildi. Kamchiliklar aniqlanganda hamshiralar bilan "
                "suhbat o'tkazildi va ularni bartaraf etish choralari ko'rildi. Dori vositalari ombori hisobi to'liq yuritildi.")
    para(d, "4. Xulosa va takliflar", True)
    for k in range(1, 6):
        para(d, f"{k}. Kelgusi oyda bemorlar axborot tizimiga kiritiladigan ma'lumotlar sifatini yaxshilash, "
                "elektron kartalarni o'z vaqtida to'ldirish va bo'lim xodimlarining malakasini oshirish rejalashtirilgan.")
    para(d, "Bo'lim mudiri: ____________________        Sana: ____________", after=0)
    d.save(OUT / "Namuna_hisobot.docx")


def jadval():
    wb = Workbook(); ws = wb.active; ws.title = "Dorixona"
    cols = ["№", "Dori nomi", "Dozasi", "Narxi (so'm)", "Soni", "Jami (so'm)", "Yaroqlilik muddati",
            "Ishlab chiqaruvchi", "Ombor", "Izoh"]
    ws.merge_cells("A1:J1")
    ws["A1"] = "Dorixona ombori: 2026-yil dekabr holatiga"
    ws["A1"].font = Font(name="Times New Roman", size=14, bold=True); ws["A1"].alignment = Alignment(horizontal="center")
    thin = Side(style="thin", color="000000"); box = Border(left=thin, right=thin, top=thin, bottom=thin)
    for j, c in enumerate(cols, 1):
        x = ws.cell(row=3, column=j, value=c)
        x.font = Font(name="Times New Roman", bold=True); x.border = box
        x.fill = PatternFill("solid", fgColor="D9E1F2"); x.alignment = Alignment(horizontal="center", wrap_text=True)
    dori = [("Paratsetamol", "500 mg"), ("Amoksitsillin", "250 mg"), ("Ibuprofen", "200 mg"), ("Analgin", "500 mg"),
            ("Seftriakson", "1 g"), ("Omeprazol", "20 mg"), ("Loratadin", "10 mg"), ("No-shpa", "40 mg"),
            ("Dimedrol", "10 mg"), ("Diklofenak", "50 mg")]
    ishl = ["Nobel Pharm", "Jurabek Labs", "Aktiv Farm", "Remedy Group", "Tashkent Pharm"]
    for i in range(40):
        r = 4 + i; n, d_ = dori[i % len(dori)]
        narx = round(R.randint(2000, 25000), -2); soni = R.randint(10, 150)
        vals = [i + 1, n, d_, narx, soni, f"=D{r}*E{r}", f"{R.randint(1, 28):02d}.{R.randint(1, 12):02d}.{R.randint(2027, 2029)}",
                R.choice(ishl), f"{R.randint(1, 4)}-ombor", "Sovuq joyda saqlansin" if i % 7 == 0 else ""]
        for j, v in enumerate(vals, 1):
            x = ws.cell(row=r, column=j, value=v); x.font = Font(name="Times New Roman"); x.border = box
            if j in (4, 6): x.number_format = "#,##0"
    for col, w in zip("ABCDEFGHIJ", [5, 18, 10, 14, 8, 15, 18, 20, 10, 24]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A4"
    wb.save(OUT / "Namuna_jadval.xlsx")


if __name__ == "__main__":
    hisobot(); jadval(); print("tayyor:", [p.name for p in OUT.iterdir()])
