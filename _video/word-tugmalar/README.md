# 10-dars video roligi: Word tezkor klavishlari

Remotion (React) bilan yasalgan 1920×1080, 30 fps video. Ovoz: edge-tts, `uz-UZ-MadinaNeural`.

## Tuzilishi
- `src/shortcuts.json`: 33 ta amal, `../../TAT darslar/10. .../dars.html` ichidagi `SHORTCUTS` massividan olingan
- `src/narration.json`: diktor matni (tugma nomlari talaffuz uchun: Kontrol, En, Dablyu...)
- `scripts/gen_audio.py`: ovoz fayllarini `public/audio/` ga yozadi va `src/timing.json` ni yangilaydi
- `src/word/variants.tsx`: har bir amal uchun Word oynasidagi animatsiya (rus tilidagi interfeys)
- `src/Scenes.tsx`: kirish, bo‘lim, amal va yakun sahnalari

## Qayta yaratish
Diktor matnini o‘zgartirsangiz, avval o‘sha amalning `public/audio/<id>.mp3` faylini o‘chiring, keyin:

```bash
python -I scripts/gen_audio.py "$(pwd -W)/node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe"
npx remotion studio
npx remotion render WordTugmalar out/word-tugmalar.mp4
```
