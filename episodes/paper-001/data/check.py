"""Data check for paper-001 (Markowitz 1952, p. 89): do shares from one industry cancel less than
shares from different industries?
Data: sp500_dataset.csv.gz inside the free Python package skfolio 1.18.13 (pip download skfolio --no-deps;
unzip). 20 large US shares, daily adjusted closes 2 Jan 1990 to 28 Dec 2022. The package says the file is for
testing and examples only and is not authoritative. Survivors, so levels flatter. Not copied into this repo.
Usage: python3 -I check.py path/to/sp500_dataset.csv.gz
"""
import sys
from itertools import combinations, product
import numpy as np, pandas as pd

GROUPS = {"Drug makers": ["JNJ", "LLY", "MRK", "PFE"], "Energy": ["CVX", "XOM", "RRC"],
          "Tech": ["AAPL", "AMD", "MSFT"], "Food, drink, household": ["KO", "PEP", "PG"],
          "Retail": ["BBY", "HD", "WMT"], "Banks": ["BAC", "JPM"]}
IND = {t: g for g, ts in GROUPS.items() for t in ts}   # GE and UNH left out: alone in their industry
px = pd.read_csv(sys.argv[1], index_col=0, parse_dates=True)[list(IND)]

def run(px, label):
    r = px.resample("W-FRI").last().pct_change().dropna()
    vol, C, S = r.std() * 52**.5, r.corr(), r.cov() * 52
    def mix(c):                       # equal parts: swing of mix, average swing of parts, share cancelled
        c = list(c); s = S.loc[c, c].values.mean() ** .5; a = vol[c].mean()
        return s, a, 1 - s / a
    wi = [C.loc[a, b] for a, b in combinations(IND, 2) if IND[a] == IND[b]]
    ac = [C.loc[a, b] for a, b in combinations(IND, 2) if IND[a] != IND[b]]
    out = {"weeks": len(r), "corr within": np.mean(wi), "corr across": np.mean(ac)}
    for k in (2, 3):
        W = [mix(c) for c in combinations(IND, k) if len({IND[t] for t in c}) == 1]
        A = [mix(c) for c in combinations(IND, k) if len({IND[t] for t in c}) == k]
        out[f"within {k}"] = (len(W), *np.mean(W, axis=0).round(3))
        out[f"across {k}"] = (len(A), *np.mean(A, axis=0).round(3))
    print("\n==", label)
    for a, b in out.items(): print(f"  {a}: {b}")
    per = {}
    for g, ts in GROUPS.items():
        o = [C.loc[a, b] for a in ts for b in IND if IND[b] != g]
        m = mix(ts)
        per[g] = [np.mean([C.loc[a, b] for a, b in combinations(ts, 2)]), np.mean(o), *m]
    print(pd.DataFrame(per, index=["corr within", "corr with others", "mix swing", "avg swing", "cancelled"]).T.round(3))
    f = mix(GROUPS["Drug makers"]); print("  four drug makers:", np.round(f, 3))
    sets = [mix(c) for c in product(*GROUPS.values())]
    print("  one from each of six industries:", len(sets), np.mean(sets, axis=0).round(3), "min/max cancelled", round(min(s[2] for s in sets),3), round(max(s[2] for s in sets),3))
    # fairer on count: four shares from four industries
    F = [mix(c) for c in combinations(IND, 4) if len({IND[t] for t in c}) == 4]
    print("  four from four industries:", len(F), np.mean(F, axis=0).round(3), "share cancelling more than the 4 drug makers:", np.mean([x[2] > f[2] for x in F]).round(3))

print(px.index[0].date(), px.index[-1].date(), px.isna().sum().sum())
run(px, "1990-2022")
run(px[:"2006-06-30"], "1990 to mid-2006"); run(px["2006-06-30":], "mid-2006 to 2022")
# crisis: daily returns in the 2008 crash and in Feb-Apr 2020
d = px.pct_change().dropna()
for a, b in [("2008-09-01", "2008-12-31"), ("2020-02-19", "2020-04-30")]:
    C = d[a:b].corr()
    w = np.mean([C.loc[x, y] for x, y in combinations(IND, 2) if IND[x] == IND[y]])
    o = np.mean([C.loc[x, y] for x, y in combinations(IND, 2) if IND[x] != IND[y]])
    C = d.corr(); w0 = np.mean([C.loc[x, y] for x, y in combinations(IND, 2) if IND[x] == IND[y]]); o0 = np.mean([C.loc[x, y] for x, y in combinations(IND, 2) if IND[x] != IND[y]])
    print(a, b, "daily corr within/across", round(w, 2), round(o, 2), "| whole period", round(w0, 2), round(o0, 2))
r = px.resample("W-FRI").last().pct_change().dropna(); v = r.std(); S = r.cov()
print("cancelled, each same-industry trio:", {c: round(1 - S.loc[list(c), list(c)].values.mean()**.5 / v[list(c)].mean(), 3)
      for c in combinations(IND, 3) if len({IND[t] for t in c}) == 1})
