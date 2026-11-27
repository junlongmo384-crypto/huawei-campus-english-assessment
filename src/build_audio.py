# -*- coding: utf-8 -*-
"""生成听力与朗读音频
- 每题一个 MP3（可反复单练）
- 三套 15 题模拟卷（题间留 15 秒作答时间，还原真实考试节奏）
"""
import asyncio, os, sys, subprocess, wave, shutil, random
import edge_tts
import imageio_ffmpeg

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_listening as L
import content_reading as R

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTEN_DIR = os.path.join(ROOT, "audio", "listening")
READ_DIR = os.path.join(ROOT, "audio", "reading")
TMP = os.path.join(ROOT, "_build", "_tmp")
for d in (LISTEN_DIR, READ_DIR, TMP):
    os.makedirs(d, exist_ok=True)

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
SR = 24000
SIL = b"\x00\x00"

VOICES_F = ["en-US-AriaNeural", "en-US-JennyNeural", "en-GB-SoniaNeural", "en-US-EmmaNeural", "en-GB-LibbyNeural"]
VOICES_M = ["en-US-GuyNeural", "en-US-AndrewNeural", "en-GB-RyanNeural", "en-US-BrianNeural", "en-GB-ThomasNeural"]
SOLO = VOICES_F + VOICES_M

RATES = ["-8%", "-6%", "-4%", "-2%", "+0%", "+3%"]


def run_ff(args):
    p = subprocess.run([FFMPEG, "-y", "-loglevel", "error"] + args,
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("ffmpeg failed: " + p.stderr[:500])


async def synth(text, voice, rate, out_mp3, sem):
    async with sem:
        for attempt in range(4):
            try:
                c = edge_tts.Communicate(text, voice, rate=rate)
                await c.save(out_mp3)
                if os.path.getsize(out_mp3) > 800:
                    return
            except Exception as e:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))


def mp3_to_pcm(mp3):
    w = mp3[:-4] + ".wav"
    run_ff(["-i", mp3, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", w])
    with wave.open(w, "rb") as f:
        d = f.readframes(f.getnframes())
    os.remove(w)
    return d


def write_pcm(path, pcm):
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(pcm)


def silence(sec):
    return SIL * int(SR * sec)


def encode_mp3(wav, out, bitrate="96k"):
    run_ff(["-i", wav, "-c:a", "libmp3lame", "-b:a", bitrate, "-ar", "24000", out])


async def build_listening():
    sem = asyncio.Semaphore(4)
    rng = random.Random(2026)
    tasks = []
    meta = []

    for idx, it in enumerate(L.LISTENING):
        iid = it["id"]
        plan = []            # (text, voice, rate)
        if it["kind"] == "dialogue":
            # 每段对话固定一男一女，但两条音轨的男女顺序轮换
            swap = idx % 2 == 0
            fv, mv = VOICES_F[idx % len(VOICES_F)], VOICES_M[idx % len(VOICES_M)]
            vmap = {"W": fv, "M": mv} if not swap else {"W": fv, "M": mv}
            for spk, txt in it["lines"]:
                plan.append((txt, vmap[spk], RATES[idx % len(RATES)]))
        else:
            v = SOLO[idx % len(SOLO)]
            for _spk, txt in it["lines"]:
                plan.append((txt, v, RATES[idx % len(RATES)]))
        # 问题统一用一个中性女声读，模拟"题干播报"
        plan.append(("Question: " + it["question"], "en-US-AriaNeural", "+0%"))
        meta.append((iid, plan))
        for j, (txt, voice, rate) in enumerate(plan):
            tasks.append(synth(txt, voice, rate, os.path.join(TMP, f"{iid}_{j}.mp3"), sem))

    await asyncio.gather(*tasks)

    # 合成每题
    item_wavs = {}
    for iid, plan in meta:
        segs = []
        for j in range(len(plan)):
            pcm = mp3_to_pcm(os.path.join(TMP, f"{iid}_{j}.mp3"))
            segs.append(pcm)
            if j < len(plan) - 2:
                segs.append(silence(0.55))     # 对话轮之间
            elif j == len(plan) - 2:
                segs.append(silence(0.9))      # 材料与问题之间
        full = b"".join(segs)
        w = os.path.join(TMP, f"{iid}.wav")
        write_pcm(w, full)
        item_wavs[iid] = w
        encode_mp3(w, os.path.join(LISTEN_DIR, f"{iid}.mp3"))
        print("audio ok", iid, f"{len(full)/2/SR:.1f}s", flush=True)
    return item_wavs


def build_mock_sets(item_wavs):
    for setname, ids in L.MOCK_SETS.items():
        num = setname.replace("套卷 ", "SET")
        segs = [silence(3.0)]
        for k, iid in enumerate(ids):
            with wave.open(item_wavs[iid], "rb") as f:
                segs.append(f.readframes(f.getnframes()))
            segs.append(silence(15.0 if k < len(ids) - 1 else 2.0))
        out_wav = os.path.join(TMP, f"{num}.wav")
        write_pcm(out_wav, b"".join(segs))
        encode_mp3(out_wav, os.path.join(LISTEN_DIR, f"{num}.mp3"))
        total = sum(len(s) for s in segs) / 2 / SR
        print("set ok", num, f"{total/60:.1f} min", flush=True)


async def build_reading():
    sem = asyncio.Semaphore(4)
    voices = ["en-US-AriaNeural", "en-GB-SoniaNeural", "en-US-EmmaNeural"]
    tasks, meta = [], []
    for idx, r in enumerate(R.READING):
        v = voices[idx % len(voices)]
        out = os.path.join(TMP, f"{r['id']}.mp3")
        meta.append(r["id"])
        tasks.append(synth(r["text"], v, "-15%", out, sem))
    await asyncio.gather(*tasks)
    for iid in meta:
        pcm = mp3_to_pcm(os.path.join(TMP, f"{iid}.mp3"))
        w = os.path.join(TMP, f"{iid}_r.wav")
        write_pcm(w, pcm)
        encode_mp3(w, os.path.join(READ_DIR, f"{iid}.mp3"), "112k")
        print("reading ok", iid, flush=True)


async def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "listening"):
        item_wavs = await build_listening()
        build_mock_sets(item_wavs)
    if which in ("all", "reading"):
        await build_reading()
    print("DONE")


if __name__ == "__main__":
    asyncio.run(main())
