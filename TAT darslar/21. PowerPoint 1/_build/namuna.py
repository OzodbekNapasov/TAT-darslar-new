# -*- coding: utf-8 -*-
"""21-dars namunasi: oddiy matnli taqdimot (PowerPoint COM orqali, haqiqiy 16:9 Office maketlari)."""
import sys
from pathlib import Path
import win32com.client

OUT = Path(__file__).resolve().parent.parent / "namuna" / "Qol_yuvish.pptx"
app = win32com.client.Dispatch("PowerPoint.Application")
app.Visible = True
pres = app.Presentations.Add(WithWindow=-1)
L = pres.SlideMaster.CustomLayouts


def slide(i, layout):
    return pres.Slides.AddSlide(i, L(layout))


s = slide(1, 1)
s.Shapes(1).TextFrame.TextRange.Text = "Qo'l yuvish: 6 qadam"
s.Shapes(2).TextFrame.TextRange.Text = "Hamshira uchun gigiena qoidasi"

s = slide(2, 2)
s.Shapes(1).TextFrame.TextRange.Text = "Nima uchun qo'l yuviladi?"
s.Shapes(2).TextFrame.TextRange.Text = ("Qo'lda ko'zga ko'rinmaydigan mikroblar bo'ladi\r"
                                        "Bemorga yuqish xavfi kamayadi\r"
                                        "Shifoxona infeksiyasi oldi olinadi\r"
                                        "Har bir bemordan oldin va keyin yuviladi")

s = slide(3, 2)
s.Shapes(1).TextFrame.TextRange.Text = "Qadamlar"
s.Shapes(2).TextFrame.TextRange.Text = ("Kaftlarni sovunlab ishqalang\r"
                                        "Barmoqlar orasini yuving\r"
                                        "Qo'lning orqasini unutmang\r"
                                        "Bosh barmoqni alohida ishqalang\r"
                                        "Tirnoqlarni kaftda ishqalang\r"
                                        "Toza suv bilan yuvib, quriting")

s = slide(4, 2)
s.Shapes(1).TextFrame.TextRange.Text = "Qancha vaqt?"
s.Shapes(2).TextFrame.TextRange.Text = ("Sovunli yuvish: kamida 40-60 soniya\r"
                                        "Antiseptik bilan: 20-30 soniya\r"
                                        "Qo'l quruq bo'lgach, ish boshlanadi")

s = slide(5, 1)
s.Shapes(1).TextFrame.TextRange.Text = "E'tiboringiz uchun rahmat"
s.Shapes(2).TextFrame.TextRange.Text = "Savollar bormi?"

pres.SaveAs(str(OUT))
print("saqlandi:", OUT, "slaydlar:", pres.Slides.Count, "o'lcham:", pres.PageSetup.SlideWidth, "x", pres.PageSetup.SlideHeight)
