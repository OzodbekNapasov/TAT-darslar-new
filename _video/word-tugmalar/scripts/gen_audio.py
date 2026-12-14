"""Ovoz fayllarini yaratadi: o'zbekcha matn (Sardor) + tugma nomlari ruscha (Dmitry).
Natija: public/audio/<id>.wav va src/timing.json.
Ishga tushirish (loyiha ildizidan):
  python -I scripts/gen_audio.py "<ffmpeg.exe to'liq yo'li>"
"""
import asyncio, json, math, os, random, re, struct, subprocess, sys, wave
import edge_tts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
AUD = os.path.join(ROOT, "public", "audio")
RAW = os.path.join(ROOT, "out", "tts-raw")
os.makedirs(AUD, exist_ok=True)
os.makedirs(RAW, exist_ok=True)
FFMPEG = sys.argv[1]
SR = 24000
GAP = 0.22  # tugma nomi va izoh orasidagi pauza (s)

nar = json.load(open(os.path.join(SRC, "narration.json"), encoding="utf-8"))
UZ, RU, RATE = nar["voice"], nar["keyVoice"], nar["rate"]


def uz(t: str) -> str:
    """O'zbek lotin yozuvidagi to'g'ri belgilar: o‘ g‘ -> U+02BB, tutuq belgisi -> U+02BC."""
    t = re.sub(r"([oOgG])[‘'`ʼ’]", lambda m: m.group(1) + "ʻ", t)
    return t.replace("’", "ʼ").replace("'", "ʼ")


# (fayl nomi, [(ovoz, matn), ...])
jobs = {"intro": [(UZ, nar["intro"])], "outro": [(UZ, nar["outro"])]}
for k, v in nar["sections"].items():
    jobs["sec_" + k] = [(UZ, v)]
for k, v in nar["items"].items():
    parts = []
    if v.get("keys"):
        parts.append((RU, v["keys"]))
    parts.append((UZ, v["text"]))
    jobs[k] = parts


async def tts(path, voice, text):
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return
    text = uz(text) if voice == UZ else text
    base = text.rstrip(".!")
    # Xizmat ba'zi qisqa iboralarni rad etadi: tinish belgisini o'zgartirib qayta urinamiz
    nums = {"один": "1", "четыре": "4", "двенадцать": "12"}
    num = base
    for w, d in nums.items():
        num = num.replace(w, d)
    cands = (
        [text, base, base + "!", base + ",", base.lower() + ".", base.replace(" ", "-") + ".", num + ".", num, base + "..."]
        if voice != UZ
        else [text]
    )
    for attempt in range(18):
        cand = cands[attempt % len(cands)]
        try:
            await edge_tts.Communicate(cand, voice, rate=RATE).save(path)
            return
        except Exception:
            print("qayta urinish", os.path.basename(path), file=sys.stderr)
            await asyncio.sleep(1.5 + attempt * 0.5)
    raise RuntimeError(path)


def raw_name(key, i):
    """Tugma nomlari gen_keys.py yaratgan .wav dan olinadi (bo'lsa)."""
    w = os.path.join(RAW, f"{key}_{i}.wav")
    return w if os.path.exists(w) else os.path.join(RAW, f"{key}_{i}.mp3")


async def main():
    sem = asyncio.Semaphore(2)

    async def run(p, v, t):
        async with sem:
            await tts(p, v, t)

    tasks = []
    for k, parts in jobs.items():
        for i, (v, t) in enumerate(parts):
            tasks.append(run(raw_name(k, i), v, t))
    await asyncio.gather(*tasks)


asyncio.run(main())


def pcm(src):
    """Istalgan audio -> mono 24 kHz 16-bit PCM baytlari (vaqtinchalik WAV orqali)."""
    tmp = os.path.join(RAW, "_tmp_decode.wav")
    r = subprocess.run([FFMPEG, "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", tmp], capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode(errors="ignore"))
    with wave.open(tmp) as w:
        return w.readframes(w.getnframes())


def trim(b: bytes, thr=300) -> bytes:
    """Bosh va oxiridagi jimlikni qisqartirish (30 ms qoldiriladi)."""
    n = len(b) // 2
    s = struct.unpack("<%dh" % n, b)
    a = next((i for i in range(n) if abs(s[i]) > thr), 0)
    z = next((i for i in range(n - 1, -1, -1) if abs(s[i]) > thr), n - 1)
    pad = int(0.03 * SR)
    a, z = max(0, a - pad), min(n, z + pad)
    return b[a * 2 : z * 2]


timing = {}
for k, parts in jobs.items():
    data = b""
    key_dur = 0.0
    for i, (v, t) in enumerate(parts):
        seg = pcm(raw_name(k, i))
        if len(parts) > 1 and not raw_name(k, i).endswith(".wav"):
            seg = trim(seg)
        data += seg
        if i == 0 and len(parts) > 1:
            key_dur = len(data) / 2 / SR
            data += b"\x00\x00" * int(GAP * SR)
    with wave.open(os.path.join(AUD, k + ".wav"), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data)
    timing[k] = round(len(data) / 2 / SR, 3)
    if key_dur:
        timing[k + "__key"] = round(key_dur, 3)
json.dump(timing, open(os.path.join(SRC, "timing.json"), "w", encoding="utf-8"), indent=1)


# Klaviatura, sichqoncha va "ding" tovushlari (sintez)
def synth(path, dur, f0, decay, noise):
    sr = 44100
    rnd = random.Random(7)
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        fr = bytearray()
        for i in range(int(sr * dur)):
            t = i / sr
            s = (math.sin(2 * math.pi * f0 * t) * (1 - noise) + (rnd.random() * 2 - 1) * noise) * math.exp(-t * decay)
            fr += struct.pack("<h", int(max(-1, min(1, s * 0.55)) * 32767))
        w.writeframes(bytes(fr))


synth(os.path.join(AUD, "key.wav"), 0.09, 1800, 70, 0.75)
synth(os.path.join(AUD, "click.wav"), 0.05, 3200, 120, 0.5)
synth(os.path.join(AUD, "ding.wav"), 0.5, 1318, 7, 0.0)
print("tayyor:", len(jobs), "ta ovoz, jami", round(sum(v for k, v in timing.items() if not k.endswith("__key")), 1), "s")
