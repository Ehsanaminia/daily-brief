"""Build desk-talk.html: the growing list of trading-desk phrases. usage: make_desk_talk.py [out_dir]
Reads desk-talk/JARGON.md (seed list) and, once The Flow is live, DESK_TALK.md (two phrases a day from slot F).
A row shows from its date (Europe/Berlin), so the page grows by itself on every publish run. Newest first."""
import datetime as dt, pathlib, sys, zoneinfo
from html import escape

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "_site"
TODAY = dt.datetime.now(zoneinfo.ZoneInfo("Europe/Berlin")).date()


def table(path):
    """Rows of the first markdown table in path, as dicts keyed by lower-case header."""
    if not path.exists():
        return []
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip().startswith("|")]
    if len(lines) < 2:
        return []
    cells = lambda l: [c.strip() for c in l.strip("|").split("|")]
    head = [h.lower() for h in cells(lines[0])]
    return [dict(zip(head, cells(l))) for l in lines[2:]]


def pick(row, *starts):
    for k, v in row.items():
        if any(k.startswith(s) for s in starts):
            return v
    return ""


items = {}
for src, rows in (("seed", table(ROOT / "desk-talk" / "JARGON.md")), ("flow", table(ROOT / "DESK_TALK.md"))):
    for r in rows:
        try:
            day = dt.date.fromisoformat(pick(r, "added", "date")[:10])
        except ValueError:
            continue
        phrase = pick(r, "phrase")
        if not phrase or day > TODAY:
            continue
        key = phrase.lower()
        if key in items and src == "seed":   # the Flow's dated use of a phrase wins over the seed row
            continue
        items[key] = dict(n=len(items), day=day, phrase=phrase, group=pick(r, "group") or "From The Flow",
                          meaning=pick(r, "plain meaning", "meaning"), life=pick(r, "real-life"),
                          desk=pick(r, "on the desk", "a pm would say"), episode=pick(r, "episode"),
                          source=pick(r, "source"))

rows = sorted(items.values(), key=lambda i: (-i["day"].toordinal(), i["n"]))   # newest day first, file order within a day
groups = sorted({i["group"] for i in rows})
cards = []
for i in rows:
    new = ' <span class="new">new</span>' if i["day"] == TODAY else ""
    parts = [f'<p>{escape(i["meaning"])}</p>']
    if i["life"]:
        parts.append(f'<p><i>Real life:</i> {escape(i["life"])}</p>')
    if i["desk"]:
        parts.append(f'<p><i>On the desk:</i> {escape(i["desk"])}</p>')
    meta = f'{i["day"]:%a %d %b %Y} · {escape(i["group"])}' + (f' · episode {escape(i["episode"])}' if i["episode"] else "")
    cards.append(f'<article data-g="{escape(i["group"])}"><h2>{escape(i["phrase"])}{new}</h2>{"".join(parts)}'
                 f'<small>{meta}<br>Source: {escape(i["source"])}</small></article>')

opts = "".join(f'<option>{escape(g)}</option>' for g in groups)
html = (
    '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Desk Talk · Road to CIO</title><link rel="icon" href="cover-rtc.png">'
    '<style>body{margin:0;background:#0b1b2b;color:#f5f7fa;font:16px/1.45 system-ui,sans-serif}'
    'main{max-width:720px;margin:auto;padding:16px}h1{margin:0 0 4px;color:#f2b84b}a{color:#f2b84b}'
    '.bar{display:flex;gap:8px;margin:12px 0}.bar input,.bar select{flex:1;min-width:0;padding:10px;border-radius:8px;'
    'border:1px solid #1e3c58;background:#102a40;color:inherit;font:inherit}'
    'article{padding:12px 0;border-top:1px solid #1e3c58}h2{font-size:1.1em;margin:0 0 4px}p{margin:4px 0}'
    'small{color:#96afc6;display:block;margin-top:6px}i{color:#96afc6;font-style:normal}'
    '.new{font-size:.7em;background:#f2b84b;color:#0b1b2b;border-radius:4px;padding:1px 6px;vertical-align:middle}'
    'footer{color:#96afc6;padding:24px 0}</style><main>'
    '<p><a href="./">← Road to CIO</a></p><h1>Desk Talk</h1>'
    f'<p>What people on a trading desk actually say, in plain English. {len(rows)} phrases so far, new ones most days. '
    'The "On the desk" lines are made-up examples, not reports of real markets.</p>'
    '<div class="bar"><input id="q" type="search" placeholder="Search phrases" aria-label="Search phrases">'
    f'<select id="g" aria-label="Group"><option value="">All groups</option>{opts}</select></div>'
    f'{"".join(cards)}<footer>Educational, not financial advice.</footer></main>'
    '<script>const q=document.getElementById("q"),g=document.getElementById("g");function f(){const t=q.value.toLowerCase();'
    'document.querySelectorAll("article").forEach(a=>{a.hidden=!(a.textContent.toLowerCase().includes(t)&&(!g.value||a.dataset.g===g.value))})}'
    'q.oninput=f;g.onchange=f;</script>')
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "desk-talk.html").write_text(html, encoding="utf-8")
print(f"desk-talk.html: {len(rows)} phrases (as of {TODAY}) in {OUT}")
