# -*- coding: utf-8 -*-
"""Skrinshotlarni tayyorlash: vazifalar panelini qirqish (1366x768 -> 1366x728) va JPG siqish.
Ishlatilishi: python shotprep.py <papka>"""
import sys
from pathlib import Path
from PIL import Image

for f in sorted(Path(sys.argv[1]).glob("*.jpg")):
    im = Image.open(f)
    if im.size == (1366, 768):
        im = im.crop((0, 0, 1366, 728))
    im.save(f, quality=84, optimize=True)
    print(f.name, im.size, f.stat().st_size // 1024, "KB")
