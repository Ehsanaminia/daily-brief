"""Studio step, run by GitHub Actions (.github/workflows/publish.yml).
For every episode whose meta.json says "publish": true and has no "audio_url" yet:
  1. build the MP3 (build_episode.py), or reuse one already in audio/ or already uploaded to its Release,
  2. upload it to a GitHub Release named ep-NNN (keeps big files out of the repo),
  3. write audio_url, audio_bytes and audio_seconds back into meta.json.
Voice: Andrew (Ehsan, 29 Nov). If the voice service refuses, the episode waits for the next run.
Night runs retry Andrew every 10 minutes until 04:40 Berlin. Last resort (from 04:40 Berlin, also in the middle of an episode, or env LAST_RESORT=1): try Andrew briefly,
then a female voice (edge Ava, then Piper lessac), then Piper ryan ("Brian"), so Ehsan has audio at 05:30.
Ehsan, 29 Nov: "use Brian or someone else only as last resort; instead of Brian try a girl first".
EARLY_DEPLOY=1 (set by publish.yml on main): don't keep finished episodes waiting for ones that fail. As soon as something is ready and
the next episode fails, or READY_WAIT minutes have passed, the run stops here, the workflow puts the feed online and starts a new run for the rest.
One failing episode does not stop the others; failures are listed in failed.txt and the next run retries them.
"rebuild": true in meta.json (script changed after its MP3 was uploaded) skips the reuse of the old Release MP3 and overwrites it.
Episodes without "publish": true are never built (a draft stays a draft).
Needs: GH_TOKEN and GITHUB_REPOSITORY (both set automatically inside Actions), ffmpeg, edge-tts."""
import json, os, pathlib, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build"))
from names import label, mp3_name, tag as release_tag
REPO = os.environ["GITHUB_REPOSITORY"]


ANDREW = "en-US-AndrewMultilingualNeural"
BACKUPS = [("edge", ANDREW, "4"), ("edge", "en-US-AvaMultilingualNeural", "4"),
           ("piper", "en_US-lessac-high", "1"), ("piper", "en_US-ryan-high", "1")]


def berlin_hhmm():
    from datetime import datetime
    from zoneinfo import ZoneInfo
    return int(datetime.now(ZoneInfo("Europe/Berlin")).strftime("%H%M"))


def last_resort():
    """Backup voices only near the deadline: 04:40-11:59 Berlin (or LAST_RESORT=1)."""
    return os.environ.get("LAST_RESORT") == "1" or 440 <= berlin_hhmm() < 1200


def seconds_to_last_resort():
    """Seconds until the next 04:40 Berlin."""
    from datetime import datetime, timedelta
    from zoneinfo import ZoneInfo
    now = datetime.now(ZoneInfo("Europe/Berlin"))
    end = now.replace(hour=4, minute=40, second=0, microsecond=0)
    return ((end if now < end else end + timedelta(days=1)) - now).total_seconds()


def run(*cmd, env=None):
    subprocess.run(cmd, check=True, env=env)


def build(meta_path, meta):
    """Build the MP3 with Andrew; in last-resort mode fall through the backup voices. Returns the voice used."""
    err = None
    voices = list(BACKUPS) if last_resort() else [("edge", ANDREW, "15")]
    patient = not last_resort()  # Andrew only, until 04:40 Berlin
    while voices:
        engine, voice, tries = voices.pop(0)
        env = dict(os.environ, VOICE_ENGINE=engine, VOICE_NAME=voice, TTS_TRIES=tries)
        env.pop("TTS_DEADLINE", None)
        if patient:  # build_episode.py stops retrying at 04:40, also in the middle of an episode
            env["TTS_DEADLINE"] = str(time.time() + seconds_to_last_resort())
        try:
            run(sys.executable, str(ROOT / "build" / "build_episode.py"), str(meta_path.parent), env=env)
            return voice
        except Exception as e:
            err = e
            print(f"  voice {voice} failed for {label(meta)}", flush=True)
            if patient and last_resort():  # 04:40 passed during this episode: go on with the backup voices now
                patient, voices = False, list(BACKUPS)
    raise err


def publish(meta_path, meta):
    tag = release_tag(meta)
    mp3 = ROOT / "audio" / mp3_name(meta)
    if not mp3.exists() and not meta.get("rebuild"):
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
    meta.pop("rebuild", None)
    meta.update(audio_url=f"https://github.com/{REPO}/releases/download/{tag}/{mp3.name}",
                audio_bytes=mp3.stat().st_size, audio_seconds=secs)
    meta_path.write_text(json.dumps(meta, ensure_ascii=False) + "\n")
    print(f"published {tag}: {secs // 60} min, {mp3.stat().st_size / 1e6:.1f} MB", flush=True)


def pending():
    out = []
    for meta_path in sorted((ROOT / "episodes").glob("*/meta.json")):
        meta = json.loads(meta_path.read_text())
        if meta.get("publish") and not meta.get("audio_url"):
            out.append((meta_path, meta))
    return out


# on GitHub this is on unless EARLY_DEPLOY=0; scheduled runs use the default branch's workflow file, which does not set it
EARLY = os.environ.get("EARLY_DEPLOY", "1" if os.environ.get("GITHUB_ACTIONS") else "0") == "1"
READY_WAIT = 10  # minutes a finished episode may wait for the next one before the feed goes online


def attempt():
    """One pass over the open episodes. Returns (number published, list of failures or episodes still open)."""
    done, failed, first_ready = 0, [], None
    todo = pending()
    for i, (meta_path, meta) in enumerate(todo):
        if EARLY and done and (failed or time.monotonic() - first_ready > READY_WAIT * 60):
            failed += [f"{label(m)} {m['title']}: next run" for _, m in todo[i:]]
            print("putting the finished episodes online first", flush=True)
            break
        try:
            publish(meta_path, meta)
            done += 1
            first_ready = first_ready or time.monotonic()
        except Exception as e:  # keep going: the other episodes still get published
            failed.append(f"{label(meta)} {meta['title']}: {e}")
            print(f"FAILED {label(meta)}: {e}", flush=True)
    print(f"{done} episode(s) published, {len(failed)} still open", flush=True)
    return done, failed


# GitHub's timed runs proved unreliable here, so the run itself keeps retrying at night:
# every 10 minutes until 04:40 Berlin, then one last round with the backup voices.
done, failed = attempt()
while failed and not (EARLY and done) and (berlin_hhmm() >= 2200 or berlin_hhmm() < 440) and os.environ.get("GITHUB_ACTIONS"):
    print("waiting 10 minutes before retrying with Andrew", flush=True)
    time.sleep(600)
    if EARLY:  # pick up episodes pushed in the meantime (The Flow, about 03:20 Berlin)
        subprocess.run(["git", "pull", "--rebase", "origin", "main"])
    done, failed = attempt()
if failed and not (EARLY and done) and 440 <= berlin_hhmm() < 500 and os.environ.get("GITHUB_ACTIONS"):
    done, failed = attempt()  # last resort round (backup voices)
(ROOT / "failed.txt").write_text("".join(f + "\n" for f in failed))
# tell the workflow to start another run for the rest (only after progress, so this can't loop for ever)
if EARLY and os.environ.get("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write(f"more={'true' if done and failed else 'false'}\n")
