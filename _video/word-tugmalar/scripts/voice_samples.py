"""Ovoz namunalari: o'/g' belgisining yozilishi va tugma nomlarini aytish variantlari."""
import asyncio, os
import edge_tts

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "ovoz-namunalar")
os.makedirs(OUT, exist_ok=True)

GAP = "Tashxis: o{a}tkir bronxit, o{a}rta og{a}ir daraja. Qon tahlili tayyor, bemor yaxshi. Bo{a}lim mudiri ko{a}rikdan o{a}tkazdi."

SAMPLES = {
    # o'/g' belgisi
    "1-Madina-hozirgi-belgi": ("uz-UZ-MadinaNeural", GAP.format(a="‘")),
    "2-Madina-togri-belgi": ("uz-UZ-MadinaNeural", GAP.format(a="ʻ")),
    "3-Madina-oddiy-apostrof": ("uz-UZ-MadinaNeural", GAP.format(a="'")),
    "4-Sardor-togri-belgi": ("uz-UZ-SardorNeural", GAP.format(a="ʻ")),
    "5-Sardor-oddiy-apostrof": ("uz-UZ-SardorNeural", GAP.format(a="'")),
    # tugma nomlari
    "6-tugma-Kontrol-va-En": ("uz-UZ-MadinaNeural", "Kontrol va En. Kontrol va Zet. Kontrol va Dablyu."),
    "7-tugma-Ctrl-plus-harf": ("uz-UZ-MadinaNeural", "Ctrl + N. Ctrl + Z. Ctrl + W."),
    "8-tugma-Kontrol-plyus": ("uz-UZ-MadinaNeural", "Kontrol plyus en. Kontrol plyus zet. Kontrol plyus dabl-yu."),
    "9-tugma-inglizcha": ("en-US-AndrewNeural", "Control N. Control Z. Control W."),
    "10-tugma-ruscha": ("ru-RU-SvetlanaNeural", "Контрол Эн. Контрол Зэт. Контрол Дабл-ю."),
}


async def main():
    for name, (voice, text) in SAMPLES.items():
        await edge_tts.Communicate(text, voice, rate="-4%").save(os.path.join(OUT, name + ".mp3"))
        print("ok", name)


asyncio.run(main())
