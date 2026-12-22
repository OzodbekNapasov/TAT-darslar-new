# -*- coding: utf-8 -*-
"""Platforma logosini barcha o'lchamlarda yasaydi.

Manba: _build/logo/logo-manba.png (shaffof fonli, 2048x2048).
Natija: TAT darslar/logo.png, logo-katta.webp (kirish oynasi), apple-touch-icon.png, favicon.ico va repo ildizidagi favicon.ico
(ildizdagisi o'z ikonkasi yo'q sahifalar uchun: brauzer uni saytdan o'zi oladi).

Ishga tushirish: python "TAT darslar/_build/logo/logo.py"
"""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
TAT = HERE.parents[1]
C, R = 1023.5, 922.5      # logo aylanasining markazi va radiusi
R_IN = 657                # ichki halqa: kitob va atom (yozuvsiz qism)


def circle(img, r):
    """Aylanadan tashqarisini silliq qirqadi."""
    a = np.array(img.convert("RGBA")).astype(float)
    y, x = np.mgrid[:a.shape[0], :a.shape[1]]
    a[..., 3] = np.clip(r + .5 - np.hypot(x - C, y - C), 0, 1) * 255
    m = int(r) + 2
    o = int(C)
    return Image.fromarray(a.round().astype("uint8")).crop((o - m + 1, o - m + 1, o + m + 1, o + m + 1))


def resize(img, n):
    return img.convert("RGBa").resize((n, n), Image.LANCZOS).convert("RGBA")


def main():
    src = Image.open(HERE / "logo-manba.png")
    full, inner = circle(src, R), circle(src, R_IN)
    resize(full, 1120).save(TAT / "logo-katta.webp", quality=88, method=6)
    # Yon panelda 50 px da turadi, 192 px zich ekranlarga ham yetadi
    resize(full, 192).save(TAT / "logo.png", optimize=True)
    # iOS shaffof joyni qora qiladi, shuning uchun fon portal rangida
    bg = Image.new("RGBA", (180, 180), "#070b18")
    bg.alpha_composite(resize(full, 164), (8, 8))
    bg.convert("RGB").save(TAT / "apple-touch-icon.png", optimize=True)
    # Brauzer yorlig'ida yozuv o'qilmaydi: kichik o'lchamlarda logoning markazi ishlatiladi
    ico = [resize(inner, n) for n in (16, 32, 48)] + [resize(full, 256)]
    for d in (TAT, TAT.parent):
        ico[-1].save(d / "favicon.ico", sizes=[i.size for i in ico], append_images=ico[:-1])


if __name__ == "__main__":
    main()
