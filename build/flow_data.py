"""The Flow (slot F): print the day's numbers as a Markdown block for notes.md, so the writer and the critic
work from the same computed table. Free, offline: reads the News Lab CSVs only.

usage: flow_data.py <market-news-lab dir> [--asof YYYY-MM-DD] [--week]
  --asof  replay a run made on this UTC date (default: today UTC). Data up to the day before it is used; the as-of
          date is the newest stock-market day in that range. Crypto = finished UTC days up to the same day.
  --week  also print the change since the previous Friday (Sunday CIO memo), the same start date for every row.

For each market it prints: the close and its date, the daily change in %, and "size" = today's move divided by the
market's normal daily move (standard deviation of daily % changes over the previous 250 trading days). Size above 2
means a big day for that market; that is how the episode picks what to talk about, instead of the raw %.
Yields and spreads are in percent, so their change is given in basis points (1 bp = 0.01 percentage point).
It does not explain why anything moved: that needs a published source (FLOW.md)."""
import argparse, csv, datetime as dt, math, pathlib, statistics, sys

CRYPTO_CUT = None

GROUPS = [
    ("US stocks", ["SPX", "NDX"]),
    ("Europe stocks", ["SX5E", "DAX"]),
    ("Asia stocks", ["N225", "HSI"]),
    ("Emerging markets", ["EEM"]),
    ("Dollar and currencies", ["DXY", "EURUSD", "USDJPY"]),
    ("Commodities", ["GOLD", "BRENT"]),
    ("Crypto", ["BTC", "ETH"]),
]
NAMES = {"SPX": "S&P 500", "NDX": "Nasdaq 100", "SX5E": "Euro Stoxx 50", "DAX": "DAX", "N225": "Nikkei 225",
         "HSI": "Hang Seng", "EEM": "Emerging markets ETF (EEM, US-listed)", "DXY": "Dollar index (DXY)",
         "EURUSD": "Euro in dollars", "USDJPY": "Dollar in yen", "GOLD": "Gold (front-month future, USD/oz)", "BRENT": "Brent oil (front-month future, USD/bbl)",
         "BTC": "Bitcoin (USD)", "ETH": "Ether (USD)", "US10Y": "US 10-year yield (Yahoo ^TNX, %)",
         "VIX": "VIX", "US2Y": "US 2-year yield (%)", "US10Y_FRED": "US 10-year yield (%)", "BE10Y": "US 10-year breakeven inflation (%)",
         "IG_OAS": "US investment-grade credit spread (%)", "HY_OAS": "US high-yield credit spread (%)",
         "USD_BROAD": "Broad dollar index (Fed)", "BUND10Y": "German 10-year Bund yield (%)"}
RATES = {"US10Y", "US2Y", "US10Y_FRED", "BE10Y", "IG_OAS", "HY_OAS", "BUND10Y"}  # changes in basis points
POINTS = {"VIX"}  # changes in index points
CRYPTO = {"BTC", "ETH"}  # trade every day: finished UTC days only, 365-day window
STOCKS = ["SPX", "NDX", "SX5E", "DAX"]  # the as-of date is the newest day these have


def load(path, key_date, key_name, key_val, rename=None):
    out = {}
    if not path.exists():
        return out
    for r in csv.DictReader(path.open()):
        name = r[key_name]
        if rename and name in rename:
            name = rename[name]
        try:
            out.setdefault(name, {})[r[key_date][:10]] = float(r[key_val])
        except ValueError:
            pass
    return out


def fmt(v):
    return f"{v:,.0f}" if abs(v) >= 1000 else (f"{v:,.2f}" if abs(v) >= 10 else f"{v:,.4f}".rstrip("0").rstrip("."))


def line(name, series, asof, base):
    """One table row. base = the date the --week change starts from (None: no week column)."""
    crypto = name in CRYPTO
    cut = asof if not crypto else CRYPTO_CUT
    days = sorted(d for d in series if d <= cut)
    if len(days) < 2:
        return f"| {NAMES.get(name, name)} | no data | | | |" + (" |" if base else "")
    d1, d0 = days[-1], days[-2]
    v1 = series[d1]
    is_rate, is_pts = name in RATES, name in POINTS
    chg = lambda a, b: ((series[b] - series[a]) * (1 if is_pts else 100)) if (is_rate or is_pts) else (series[b] / series[a] - 1) * 100
    window = 365 if crypto else 250
    moves = [chg(a, b) for a, b in zip(days[-window - 2:-2], days[-window - 1:-1])]
    today = chg(d0, d1)
    sd = statistics.pstdev(moves) if len(moves) > 20 else float("nan")
    size = today / sd if sd and not math.isnan(sd) else float("nan")
    unit = "bp" if is_rate else ("pts" if is_pts else "%")
    wk = ""
    if base:
        start = [d for d in days if d <= base]
        if not start:
            wk = " | n/a"
        elif start[-1] == d1:
            wk = " | n/a (no value after Friday)"
        else:
            wk = f" | {chg(start[-1], d1):+.2f} {unit} since {start[-1]}"
    flag = " (UTC day)" if crypto else (" BEHIND" if d1 < asof else "")
    return (f"| {NAMES.get(name, name)} | {fmt(v1)} on {d1}{flag} | {today:+.2f} {unit} vs {d0} | "
            f"{sd:.2f} {unit} ({len(moves)} {'days' if crypto else 'trading days'}) | {size:+.1f}{' BIG' if abs(size) >= 2 else ''}{wk} |")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("lab")
    p.add_argument("--asof")
    p.add_argument("--week", action="store_true")
    a = p.parse_args()
    lab = pathlib.Path(a.lab) / "data"
    prices = load(lab / "prices.csv", "date", "symbol", "close")
    macro = load(lab / "macro.csv", "date", "series", "value", rename={"US10Y": "US10Y_FRED"})
    global CRYPTO_CUT
    today_utc = dt.datetime.now(dt.timezone.utc).date().isoformat()
    run_date = a.asof or today_utc
    # everything up to the day before the run date: a row dated the run day itself is a running snapshot
    CRYPTO_CUT = (dt.date.fromisoformat(run_date) - dt.timedelta(days=1)).isoformat()
    asof = max(d for sym in STOCKS for d in prices.get(sym, {}) if d <= CRYPTO_CUT)
    base = None
    if a.week:  # last value on or before the previous Friday, the same start for every row
        d = dt.date.fromisoformat(asof) - dt.timedelta(days=1)
        while d.weekday() != 4:
            d -= dt.timedelta(days=1)
        base = d.isoformat()
    head = "| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal)" + (" | Week change" if base else "") + " |"
    sep = "|---" * (6 if base else 5) + "|"
    print(f"## The Flow numbers, as of {asof} (build/flow_data.py, News Lab data, run {today_utc} UTC)\n")
    if base:
        print(f"Week change = newest value vs the last value on or before Friday {base}.\n")
    print("BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.\n")
    for title, syms in GROUPS + [("Bonds, credit and fear gauge", [])]:
        if title.startswith("Bonds"):
            syms = [s for s in ["US2Y", "US10Y_FRED", "BUND10Y", "BE10Y", "IG_OAS", "HY_OAS", "VIX", "USD_BROAD"] if s in macro]
            src = macro
        else:
            src = prices
        print(f"### {title}\n{head}\n{sep}")
        for s in syms:
            print(line(s, src.get(s, {}), asof, base))
        print()
    cot = lab / "cot.csv"
    if cot.exists():
        rows = list(csv.DictReader(cot.open()))
        # a report is usually public the Friday after its Tuesday: hide later ones (no look-ahead when replaying --asof)
        seen = run_date
        dates = sorted({r["report_date"] for r in rows
                        if (dt.date.fromisoformat(r["report_date"]) + dt.timedelta(days=3)).isoformat() <= seen})
        if len(dates) >= 2:
            last, prev = dates[-1], dates[-2]
            print(f"### CFTC positioning (futures, positions as of Tuesday {last}, change vs {prev}; check the real release date on cftc.gov)")
            print("| Contract | Group | Net (long minus short) | Change in a week | Open interest |\n|---|---|---|---|---|")
            idx = {(r["report_date"], r["contract"], r["group"]): r for r in rows}
            for (d, c, g), r in sorted(idx.items()):
                if d != last:
                    continue
                pr = idx.get((prev, c, g))
                ch = f"{int(r['net']) - int(pr['net']):+,}" if pr else "n/a"
                print(f"| {c} | {g} | {int(r['net']):+,} | {ch} | {int(r['open_interest']):,} |")
            print()
    print("Source files: market-news-lab data/prices.csv (Yahoo/Stooq closes), data/macro.csv (FRED, Bundesbank), "
          "data/cot.csv (CFTC Commitments of Traders). Check the News Lab commit time: a run before the US close is a snapshot.")


if __name__ == "__main__":
    sys.exit(main())
