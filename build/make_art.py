"""Podcast artwork (free: Pillow + the Inter font, SIL Open Font License, in assets/fonts).
make_art.py <out_dir>  -> cover-rtc.png + cover.png (3000x3000) and art/rtc-NNN.png (1400x1400) for every episode in episodes/*/meta.json"""
import datetime as dt, json, pathlib, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from names import art_name, label, own, tagline

ROOT = pathlib.Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
NAVY_TOP, NAVY_BOTTOM = (8, 22, 38), (16, 52, 78)
WHITE, MUTED, GOLD = (245, 247, 250), (150, 175, 198), (242, 184, 75)
SLOT_COLOR = {"A": GOLD, "B": (64, 200, 180), "C": (240, 120, 100), "D": (150, 130, 230), "E": (120, 170, 240), "F": (90, 210, 120), "S": (235, 150, 200), "K": (210, 180, 110), "P": (230, 200, 80), "R": (170, 210, 250)}
# a fixed, made-up price path used only as decoration (not market data)
PATH = [0.30, 0.34, 0.31, 0.38, 0.36, 0.44, 0.41, 0.50, 0.47, 0.56, 0.53, 0.62, 0.66, 0.61, 0.72, 0.70, 0.80, 0.86]


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size)


def background(size):
    img = Image.new("RGB", (size, size))
    d = ImageDraw.Draw(img)
    for y in range(size):
        t = y / size
        d.line([(0, y), (size, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(NAVY_TOP, NAVY_BOTTOM)))
    step = size // 12
    for i in range(1, 12):  # faint chart grid
        d.line([(i * step, 0), (i * step, size)], fill=(255, 255, 255, 0) if False else (30, 60, 88), width=max(1, size // 1000))
        d.line([(0, i * step), (size, i * step)], fill=(30, 60, 88), width=max(1, size // 1000))
    return img, d


def chart(d, size, color, top, bottom):
    """Rising line with candles along the bottom of the image."""
    n = len(PATH)
    xs = [int(size * (0.06 + 0.88 * i / (n - 1))) for i in range(n)]
    ys = [int(bottom - (bottom - top) * v) for v in PATH]
    w = max(4, size // 120)
    for i in range(1, n):  # candles
        up = PATH[i] >= PATH[i - 1]
        c = color if up else MUTED
        x, y0, y1 = xs[i], ys[i - 1], ys[i]
        d.line([(x, min(y0, y1) - size // 60), (x, max(y0, y1) + size // 60)], fill=c, width=max(2, w // 3))
        d.rectangle([x - w, min(y0, y1), x + w, max(y0, y1) + 2], fill=c)
    d.line(list(zip(xs, ys)), fill=color, width=max(3, size // 250), joint="curve")
    r = size // 70
    d.ellipse([xs[-1] - r, ys[-1] - r, xs[-1] + r, ys[-1] + r], fill=WHITE, outline=color, width=r // 2)


START = dt.date(2026, 11, 21)  # pilot day
try:  # planned last lesson day from SCHEDULE.csv
    FINISH = dt.date.fromisoformat((ROOT / "SCHEDULE.csv").read_text().strip().splitlines()[-1].split(",")[0])
except Exception:
    FINISH = dt.date(2027, 8, 10)
STOPS = ["Basics", "Assets", "Risk", "Portfolio", "CIO"]


def road(d, size, color, day, y):
    """The road to CIO along the bottom: stations, and a marker for how far this episode is."""
    x0, x1 = int(size * 0.08), int(size * 0.92)
    w = max(4, size // 140)
    d.line([(x0, y), (x1, y)], fill=(40, 75, 105), width=w)
    t = min(1.0, max(0.0, (day - START).days / (FINISH - START).days))
    xm = int(x0 + (x1 - x0) * t)
    d.line([(x0, y), (xm, y)], fill=color, width=w)
    sf = font("Medium", size // 40)
    for i, name in enumerate(STOPS):
        x = int(x0 + (x1 - x0) * i / (len(STOPS) - 1))
        r = size // 90
        d.ellipse([x - r, y - r, x + r, y + r], fill=color if x <= xm else (40, 75, 105))
        tw = d.textlength(name, font=sf)
        tx = min(max(x - tw / 2, x0 - r), x1 + r - tw)
        d.text((tx, y + size // 45), name, font=sf, fill=MUTED if x > xm else WHITE)
    r = size // 45
    d.ellipse([xm - r, y - r, xm + r, y + r], fill=WHITE, outline=color, width=max(3, r // 3))
    lab = f"Day {(day - START).days + 1}"
    lf = font("Bold", size // 34)
    lw = d.textlength(lab, font=lf)
    lx = min(max(xm - lw / 2, x0), x1 - lw)
    d.text((lx, y - size // 14), lab, font=lf, fill=color)


def wrap(d, text, f, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if d.textlength(trial, font=f) <= width or not line:
            line = trial
        else:
            lines.append(line); line = word
    return lines + [line] if line else lines


def cover(path, size=3000):
    img, d = background(size)
    m = int(size * 0.08)
    d.rectangle([m, m, m + size // 6, m + size // 60], fill=GOLD)
    d.text((m, m + size // 22), "ROAD TO", font=font("Black", size // 6), fill=WHITE)
    d.text((m, m + size // 22 + int(size * 0.17)), "CIO", font=font("Black", size // 4), fill=GOLD)
    d.text((m, int(size * 0.575)), "Learn asset management,", font=font("Medium", size // 26), fill=WHITE)
    d.text((m, int(size * 0.575) + size // 18), "10 minutes at a time", font=font("Medium", size // 26), fill=WHITE)
    chart(d, size, GOLD, int(size * 0.66), int(size * 0.94))
    img.save(path, optimize=True)


def episode(meta, path, size=1400):
    slot = meta.get("slot") or ""
    color = SLOT_COLOR.get(slot, GOLD)
    img, d = background(size)
    m = int(size * 0.08)
    d.text((m, m), "ROAD TO CIO", font=font("Black", size // 18), fill=WHITE)
    day = dt.date.fromisoformat(meta["date"]).strftime("%a %-d %b %Y")
    badge = f"{tagline(meta) or slot}  ·  {day}" if slot else day
    f = font("Bold", size // 30)
    tw = d.textlength(badge, font=f)
    y = m + size // 10
    d.rounded_rectangle([m, y, m + tw + size // 20, y + size // 17], radius=size // 34, fill=color)
    d.text((m + size // 40, y + size // 90), badge, font=f, fill=NAVY_TOP)
    d.text((m - size // 80, y + size // 14), label(meta), font=font("Black", size // 4), fill=color)
    tf = font("Bold", size // 13)
    lines = wrap(d, meta["title"], tf, size - 2 * m)
    if len(lines) > 3:
        tf = font("Bold", size // 17); lines = wrap(d, meta["title"], tf, size - 2 * m)[:4]
    ty = int(size * 0.50)
    for line in lines:
        d.text((m, ty), line, font=tf, fill=WHITE); ty += int(tf.size * 1.15)
    road(d, size, color, dt.date.fromisoformat(meta["date"]), int(size * 0.88))
    img.save(path, optimize=True)


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site")
    (out / "art").mkdir(parents=True, exist_ok=True)
    cover(out / "cover-rtc.png")  # new file name so podcast apps drop the cached Daily Brief cover
    cover(out / "cover.png")
    for p in sorted((ROOT / "episodes").glob("*/meta.json")):
        meta = json.loads(p.read_text())
        episode(meta, out / "art" / art_name(meta))
        if not own(meta):
            episode(meta, out / "art" / f"{meta['number']:03d}.png")  # old name kept for links already cached
    print(f"artwork written to {out}")
