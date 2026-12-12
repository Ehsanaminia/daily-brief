"""Ep 062 market numbers from News Lab prices.csv (commit d357b8b, saved 12 Dec 2026 11:56 UTC).
Run: python3 markets_calc.py /home/user/market-news-lab/data/prices.csv"""
import csv, sys
p = sys.argv[1] if len(sys.argv) > 1 else "/home/user/market-news-lab/data/prices.csv"
d = {(r["date"], r["symbol"]): (float(r["close"]), r["change_pct"]) for r in csv.DictReader(open(p))}
for s in ["SPX","NDX","DAX","SX5E","BRENT","GOLD","US10Y","BTC","DXY"]:
    fri, wk, thu = d.get(("2026-12-11", s)), d.get(("2026-12-04", s)), d.get(("2026-12-10", s))
    out = f"{s}: Fri 11 Dec {fri[0]:.3f} (file change {fri[1]}%)"
    if thu: out += f", vs Thu {100*(fri[0]/thu[0]-1):+.2f}%"
    if wk: out += f", week vs Fri 4 Dec {wk[0]:.3f}: {100*(fri[0]/wk[0]-1):+.2f}%"
    if s == "US10Y": out += f", change {fri[0]-wk[0]:+.3f} pts"
    print(out)
print("BTC Sat 12 Dec snapshot", d[("2026-12-12","BTC")])
