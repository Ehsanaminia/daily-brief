"""Rebuild feed.xml and index.html from episodes/*/meta.json (newest 30 episodes). usage: make_feed.py [out_dir]
Audio comes from meta.json (audio_url/audio_bytes/audio_seconds, set by publish.py) or, for old episodes, audio/*.mp3.
Optional meta "slot" orders the episodes of one day: F (The Flow), P (Company File), A to E, S (Stories), R (The Paper), K (The Shelf).
Slots F, P, S, R and K have their own numbers and file names (build/names.py).
Episodes dated after today (Berlin) stay out of the feed until their day: Stories are written a week ahead (STORIES.md)."""
import datetime as dt, email.utils, json, pathlib, subprocess, sys
from zoneinfo import ZoneInfo
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build"))
from names import art_name, guid, label, mp3_name, slot_rank
BASE = "https://ehsanaminia.github.io/daily-brief"
KEEP = 45   # about a week at 6 to 7 episodes a day
TODAY = dt.datetime.now(ZoneInfo("Europe/Berlin")).date().isoformat()


OUT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT


def info(meta):
    """(url, bytes, seconds) or None if the episode has no audio yet."""
    if meta.get("audio_url"):
        return meta["audio_url"], meta["audio_bytes"], meta["audio_seconds"]
    mp3 = ROOT / "audio" / mp3_name(meta)
    if not mp3.exists():
        return None
    secs = int(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)])))
    return f"{BASE}/audio/{mp3.name}", mp3.stat().st_size, secs


eps = []
for p in sorted((ROOT / "episodes").glob("*/meta.json")):
    m = json.loads(p.read_text())
    if m["date"] > TODAY:
        continue   # written ahead: appears on its own day
    got = info(m)
    if got:
        eps.append((m, *got))
eps.sort(key=lambda e: (e[0]["date"], slot_rank(e[0]), e[0]["number"]), reverse=True)  # newest day first
eps, old = eps[:KEEP], eps[KEEP:]   # older episodes stay in GitHub Releases, just not in the feed

items, rows = [], []
for m, url, size, secs in eps:
    # 03:00 UTC on the episode date; slots one minute apart so AntennaPod plays F, P, A, B, C, D, E, then S, R and K
    when = dt.datetime.fromisoformat(m["date"]).replace(hour=3, minute=slot_rank(m), tzinfo=dt.timezone.utc)
    title = f"{label(m)}: {m['title']}"
    items.append(f"""    <item>
      <title>{escape(title)}</title>
      <description>{escape(m['description'])}</description>
      <pubDate>{email.utils.format_datetime(when)}</pubDate>
      <guid isPermaLink="false">{guid(m)}</guid>
      <enclosure url="{url}" length="{size}" type="audio/mpeg"/>
      <itunes:duration>{secs}</itunes:duration>
      <itunes:image href="{BASE}/art/{art_name(m)}"/>
    </item>""")
    rows.append(f'<a class="ep" href="{url}"><img src="art/{art_name(m)}" alt="" loading="lazy">'
                f'<span><b>{escape(title)}</b><small>{escape(m["date"])} · {secs // 60} min</small>{escape(m["description"])}</span></a>')

feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd">
  <channel>
    <title>Road to CIO</title>
    <link>{BASE}/</link>
    <language>en</language>
    <image><url>{BASE}/cover-rtc.png</url><title>Road to CIO</title><link>{BASE}/</link></image>
    <itunes:image href="{BASE}/cover-rtc.png"/>
    <description>Learn asset management, 10 minutes at a time. Five short episodes a day: markets news from real data, lessons from the basics to CFA and FRM level, quizzes and interview practice, on the road from beginner to CIO. Educational, not financial advice.</description>
    <itunes:author>Road to CIO</itunes:author>
    <itunes:explicit>false</itunes:explicit>
    <itunes:category text="Business"/>
{chr(10).join(items)}
  </channel>
</rss>
"""
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "feed.xml").write_text(feed)
(OUT / "index.html").write_text(
    '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Road to CIO</title><link rel="icon" href="cover-rtc.png"><link rel="apple-touch-icon" href="cover-rtc.png">'
    '<style>body{margin:0;background:#0b1b2b;color:#f5f7fa;font:16px/1.45 system-ui,sans-serif}'
    'main{max-width:720px;margin:auto;padding:16px}header{display:flex;gap:16px;align-items:center;overflow-wrap:anywhere}'
    'header img{width:120px;border-radius:12px}h1{margin:0;color:#f2b84b}a{color:#f2b84b}'
    '.ep{display:flex;gap:12px;padding:12px 0;border-top:1px solid #1e3c58;color:inherit;text-decoration:none}'
    '.ep img{width:88px;height:88px;border-radius:8px;flex:none}.ep b,.ep small{display:block}'
    '.ep small{color:#96afc6}footer{color:#96afc6;padding:24px 0}</style><main>'
    f'<header><img src="cover-rtc.png" alt="Road to CIO cover"><div><h1>Road to CIO</h1>'
    f'<p>Learn asset management, 10 minutes at a time.<br><a href="feed.xml">Podcast feed (paste into AntennaPod)</a><br><a href="desk-talk.html">Desk Talk: trading-desk phrases</a></p></div></header>'
    f'{"".join(rows)}<footer>Educational, not financial advice.</footer></main>')
print(f"feed.xml: {len(eps)} episodes in {OUT}")
