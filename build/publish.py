"""Studio step, run by GitHub Actions (.github/workflows/publish.yml).
For every episode whose meta.json says "publish": true and has no "audio_url" yet:
  1. build the MP3 (build_episode.py), or reuse one already in audio/ or already uploaded to its Release,
  2. upload it to a GitHub Release named ep-NNN (keeps big files out of the repo),
  3. write audio_url, audio_bytes and audio_seconds back into meta.json.
Voice: Andrew (Ehsan, 29 Nov). If the voice service refuses, the episode waits for the next run.
Last resort (env LAST_RESORT=1, set by the workflow only for scheduled runs from 04:40 Berlin): try Andrew briefly,
then a female voice (edge Ava, then Piper lessac), then Piper ryan ("Brian"), so Ehsan has audio at 05:30.
Ehsan, 29 Nov: "use Brian or someone else only as last resort; instead of Brian try a girl first".
One failing episode does not stop the others; failures are listed in failed.txt and the next run retries them.
Episodes without "publish": true are never built (a draft stays a draft).
Needs: GH_TOKEN and GITHUB_REPOSITORY (both set automatically inside Actions), ffmpeg, edge-tts."""
import json, os, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build"))
from names import label, mp3_name, tag as release_tag
REPO = os.environ["GITHUB_REPOSITORY"]


ANDREW = "en-US-AndrewMultilingualNeural"
LAST_RESORT = os.environ.get("LAST_RESORT") == "1"
VOICES = [("edge", ANDREW, "4"), ("edge", "en-US-AvaMultilingualNeural", "4"),
          ("piper", "en_US-lessac-high", "1"), ("piper", "en_US-ryan-high", "1")] if LAST_RESORT else [("edge", ANDREW, "15")]


def run(*cmd, env=None):
    subprocess.run(cmd, check=True, env=env)


def build(meta_path, meta):
    """Build the MP3 with Andrew; in last-resort mode fall through the backup voices. Returns the voice used."""
    err = None
    for engine, voice, tries in VOICES:
        env = dict(os.environ, VOICE_ENGINE=engine, VOICE_NAME=voice, TTS_TRIES=tries)
        try:
            run(sys.executable, str(ROOT / "build" / "build_episode.py"), str(meta_path.parent), env=env)
            return voice
        except Exception as e:
            err = e
            print(f"  voice {voice} failed for {label(meta)}", flush=True)
    raise err


def publish(meta_path, meta):
    tag = release_tag(meta)
    mp3 = ROOT / "audio" / mp3_name(meta)
    if not mp3.exists():
        # an earlier run may have uploaded the MP3 but failed before saving meta.json: reuse it
        mp3.parent.mkdir(exist_ok=True)
        subprocess.run(["gh", "release", "download", tag, "-p", mp3.name, "-D", str(mp3.parent), "-R", REPO],
                       capture_output=True)
    if not mp3.exists():
        voice = build(meta_path, meta)
        if voice != ANDREW:
            meta["voice"] = voice  # backup voice used: STATUS.md and the next writer run mention it
    secs = int(float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)])))
    # create the release, or add the file to it if a previous run already created it
    if subprocess.run(["gh", "release", "view", tag, "-R", REPO], capture_output=True).returncode == 0:
        run("gh", "release", "upload", tag, str(mp3), "--clobber", "-R", REPO)
    else:
        run("gh", "release", "create", tag, str(mp3), "-R", REPO,
            "--title", f"Road to CIO {label(meta)}: {meta['title']}", "--notes", meta["description"])
    meta.update(audio_url=f"https://github.com/{REPO}/releases/download/{tag}/{mp3.name}",
                audio_bytes=mp3.stat().st_size, audio_seconds=secs)
    meta_path.write_text(json.dumps(meta, ensure_ascii=False) + "\n")
    print(f"published {tag}: {secs // 60} min, {mp3.stat().st_size / 1e6:.1f} MB", flush=True)


done, failed = 0, []
for meta_path in sorted((ROOT / "episodes").glob("*/meta.json")):
    meta = json.loads(meta_path.read_text())
    if not meta.get("publish") or meta.get("audio_url"):
        continue
    try:
        publish(meta_path, meta)
        done += 1
    except Exception as e:  # keep going: the other episodes still get published
        failed.append(f"{label(meta)} {meta['title']}: {e}")
        print(f"FAILED {label(meta)}: {e}", flush=True)
print(f"{done} episode(s) published, {len(failed)} failed")
(ROOT / "failed.txt").write_text("".join(f + "\n" for f in failed))
