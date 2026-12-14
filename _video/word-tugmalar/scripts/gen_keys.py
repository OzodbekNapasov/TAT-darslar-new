"""Barcha ruscha tugma nomlarini bitta so'rovda yaratib, gap chegaralari bo'yicha kesadi.
Natija: out/tts-raw/<id>_0.wav (gen_audio.py shularni ishlatadi).
  python -I scripts/gen_keys.py "<ffmpeg.exe to'liq yo'li>"
"""
import asyncio, json, os, re, subprocess, sys, wave
import edge_tts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "out", "tts-raw")
os.makedirs(RAW, exist_ok=True)
FFMPEG = sys.argv[1]
SR = 24000

nar = json.load(open(os.path.join(ROOT, "src", "narration.json"), encoding="utf-8"))
items = [(k, v["keys"].strip().rstrip(".") + ".") for k, v in nar["items"].items() if v.get("keys")]
text = " ".join(t for _, t in items)


def letters(t):
    return re.sub(r"[^0-9a-zа-яё]", "", t.lower())


def group_words(words):
    """So'z vaqtlarini har bir tugma iborasi bo'yicha guruhlash -> [(boshlanish, davom, matn)]"""
    out, i = [], 0
    for _, t in items:
        need, got, start, end, txt = letters(t), "", None, None, []
        while i < len(words) and len(got) < len(need):
            off, dur, w = words[i]
            got += letters(w)
            start = off if start is None else start
            end = off + dur
            txt.append(w)
            i += 1
        if got != need:
            print("mos kelmadi:", t, "->", " ".join(txt), file=sys.stderr)
            return None
        out.append((start, end - start, " ".join(txt)))
    return out


async def run():
    for attempt in range(10):
        audio, sents = bytearray(), []
        try:
            c = edge_tts.Communicate(text, nar["keyVoice"], rate=nar["rate"], boundary="WordBoundary")
            async for ch in c.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    sents.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
            groups = group_words(sents)
            if groups:
                return bytes(audio), groups
            print("so'zlarni guruhlab bo'lmadi", file=sys.stderr)
        except Exception as e:
            print("qayta urinish", e, file=sys.stderr)
        await asyncio.sleep(3 + attempt)
    raise RuntimeError("tugma nomlari yaratilmadi")


audio, sents = asyncio.run(run())
mp3 = os.path.join(RAW, "_keys_all.mp3")
open(mp3, "wb").write(audio)
tmp = os.path.join(RAW, "_keys_all.wav")
subprocess.run([FFMPEG, "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", tmp], check=True)
with wave.open(tmp) as w:
    pcm = w.readframes(w.getnframes())
for (k, _), (off, dur, t) in zip(items, sents):
    a = max(0, int((off - 0.03) * SR))
    z = min(len(pcm) // 2, int((off + dur + 0.08) * SR))
    with wave.open(os.path.join(RAW, f"{k}_0.wav"), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm[a * 2 : z * 2])
    print(k, round(dur, 2), t)
