"""Build one episode MP3 (free tools: edge-tts + ffmpeg; Piper only as a last-resort voice).
usage: build_episode.py <episode_dir>
script.txt: paragraphs separated by a blank line; a line like `[pause 7]` inserts 7 s of silence (for quiz answers).
meta.json: {"number": 2, "title": "...", "date": "2026-11-24", "description": "..."}"""
import asyncio, json, os, pathlib, re, subprocess, sys, tempfile, time

import edge_tts

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from names import label, mp3_name


ROOT = pathlib.Path(__file__).resolve().parents[1]
# Andrew is the voice (Ehsan, 29 Nov). publish.py may pick a last-resort voice through these settings.
ENGINE = os.environ.get("VOICE_ENGINE", "edge")   # edge or piper
VOICE = os.environ.get("VOICE_NAME", "en-US-AndrewMultilingualNeural")
TRIES = int(os.environ.get("TTS_TRIES", "15"))
DEADLINE = float(os.environ.get("TTS_DEADLINE", "inf"))  # stop retrying at this time (publish.py: 04:40 Berlin)
RATE = "+12%"  # Ehsan, 27 Nov: 5 to 10% faster than the +4% used in eps 1-5
GAP = 0.45     # seconds of silence between paragraphs

if os.path.exists("/root/.ccr/ca-bundle.crt"):
    os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
PROXY = os.environ.get("HTTPS_PROXY")  # edge-tts does not read it by itself


def silence(path, seconds):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", str(seconds), str(path)], check=True)


_piper = None


def speak_piper(text, wav_path):
    """Offline voice (last resort only). Downloads the voice model once."""
    global _piper
    import wave
    from piper import PiperVoice, SynthesisConfig
    if _piper is None:
        d = pathlib.Path.home() / ".piper"
        d.mkdir(exist_ok=True)
        if not (d / f"{VOICE}.onnx").exists():
            subprocess.run([sys.executable, "-m", "piper.download_voices", VOICE, "--download-dir", str(d)], check=True)
        _piper = PiperVoice.load(str(d / f"{VOICE}.onnx"))
    with wave.open(str(wav_path), "wb") as w:
        _piper.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=0.89))  # about +12%


async def speak(text, mp3, tries=TRIES):  # Andrew: keep trying, about 15 minutes per request
    if ENGINE == "piper":
        return speak_piper(text, mp3)
    err = None
    for n in range(tries):
        try:
            await edge_tts.Communicate(text, VOICE, rate=RATE, proxy=PROXY).save(str(mp3))
            return
        except Exception as e:  # voice service sometimes rate-limits: back off and retry
            err = e
            print(f"  voice service error ({type(e).__name__}), retry {n + 1}/{tries}", flush=True)
            if time.time() >= DEADLINE:
                break
            await asyncio.sleep(min(90, 5 * 2 ** n, max(0, DEADLINE - time.time()) + 1))
    raise err


MAX_CHARS = 2500  # fewer, larger requests: the voice service throttles many small ones


def batch(items):
    """Join neighbouring paragraphs (up to MAX_CHARS) into one voice request; pauses stay where they are."""
    out = []
    for kind, val in items:
        if kind == "s" and out and out[-1][0] == "s" and len(out[-1][1]) + len(val) < MAX_CHARS:
            out[-1] = ("s", out[-1][1] + "\n\n" + val)
        else:
            out.append((kind, val))
    return out


def parse(text):
    items, para = [], []
    for line in text.splitlines() + [""]:
        m = re.fullmatch(r"\s*\[pause\s+([\d.]+)\]\s*", line)
        if m or not line.strip():
            if para:
                items.append(("s", " ".join(para))); para = []
            if m:
                items.append(("p", float(m.group(1))))
        else:
            para.append(line.strip())
    return items


async def main(ep):
    ep = pathlib.Path(ep).resolve()
    meta = json.loads((ep / "meta.json").read_text())
    items = batch(parse((ep / "script.txt").read_text()))
    work = pathlib.Path(tempfile.mkdtemp(prefix="brief-"))
    files = []
    for i, (kind, val) in enumerate(items):
        wav = work / f"{i:03d}.wav"
        if kind == "s":
            src = work / f"{i:03d}.{'wav' if ENGINE == 'piper' else 'mp3'}"
            await speak(val, src)
            if ENGINE == "edge":
                await asyncio.sleep(1.5)  # be gentle with the free voice service
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ar", "24000", "-ac", "1", str(wav)], check=True)
            files.append(wav)
            gap = work / f"{i:03d}g.wav"; silence(gap, GAP); files.append(gap)
        else:
            silence(wav, val); files.append(wav)
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{f}'\n" for f in files))
    out = ROOT / "audio" / mp3_name(meta)
    out.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:a", "libmp3lame", "-b:a", "48k", "-ac", "1",
                    "-metadata", f"title=Road to CIO {label(meta)}: {meta['title']}", "-metadata", "artist=Road to CIO",
                    str(out)], check=True)
    secs = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)]))
    words = sum(len(v.split()) for k, v in items if k == "s")
    print(f"{out.name}: {secs/60:.1f} min, {out.stat().st_size/1e6:.1f} MB, {words} spoken words")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
