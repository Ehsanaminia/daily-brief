"""Road to CIO, episode 064 (DD-2 Bootstrap at work): free show-notes script.

Needs only numpy (pip install numpy). Run: python3 bootstrap.py
ALL RETURNS BELOW ARE MADE UP for teaching. Replace them with your own fund's
monthly returns minus the safe rate (excess returns) to try it on real data.

Part 1: how sure is a 3-year track record? Bootstrap the Sharpe ratio.
Part 2: plain vs block bootstrap: why redrawing single months makes the worst
        losing streak look too mild when calm and stormy spells cluster.
"""
import numpy as np

rng = np.random.default_rng(64)


def sharpe(excess_monthly):
    """Yearly Sharpe ratio from monthly EXCESS returns (return minus safe rate)."""
    return excess_monthly.mean() / excess_monthly.std(ddof=1) * np.sqrt(12)


# ---------- Part 1: a made-up fund with 36 months of excess returns ----------
# True average excess return 0.5% a month and swing 4% a month (made up),
# so the true yearly Sharpe ratio is about 0.43. We only see 36 months.
fund = rng.normal(0.005, 0.04, 36)
fund = fund - fund.mean() + 0.0125  # made-up record: it happened to show 1.25% a month
print("Part 1: made-up 3-year fund")
print(f"  measured Sharpe ratio (on excess returns): {sharpe(fund):.2f}")

draws = np.array([sharpe(rng.choice(fund, size=fund.size, replace=True))
                  for _ in range(10_000)])
lo, hi = np.percentile(draws, [5, 95])
print(f"  bootstrap 90% range: {lo:.2f} to {hi:.2f}")
print(f"  share of redraws with Sharpe below zero: {np.mean(draws < 0):.1%}")

# Same fund, but a 12-year record with the same monthly average and swing
long = rng.normal(0, 1, 144)
long = (long - long.mean()) / long.std(ddof=1) * fund.std(ddof=1) + fund.mean()
draws_long = np.array([sharpe(rng.choice(long, size=long.size, replace=True))
                       for _ in range(10_000)])
lo2, hi2 = np.percentile(draws_long, [5, 95])
print(f"  same fund over 12 years: 90% range {lo2:.2f} to {hi2:.2f}"
      f" (width {hi2 - lo2:.2f} vs {hi - lo:.2f})")


# ---------- Part 2: plain vs block bootstrap on a clustered series ----------
def worst_drawdown(returns):
    wealth = np.cumprod(1 + returns)
    peak = np.maximum.accumulate(wealth)
    return (wealth / peak - 1).min()


# Made-up 20 years of monthly returns with calm and stormy spells:
# calm months: average +1.2%, swing 2%; stormy months: average -2%, swing 5%.
# A calm spell ends with chance 4% a month, a storm with chance 12% a month.
rng = np.random.default_rng(64)  # fresh seed so Part 2 is reproducible on its own
n = 240
storm = np.zeros(n, dtype=bool)
state = False
for t in range(n):
    if rng.random() < (0.04 if not state else 0.12):
        state = not state
    storm[t] = state
hist = np.where(storm, rng.normal(-0.02, 0.05, n), rng.normal(0.012, 0.02, n))


def plain_bootstrap(x):
    return rng.choice(x, size=x.size, replace=True)


def block_bootstrap(x, block=12):
    """Moving-block bootstrap (Kunsch 1989): glue together random 12-month blocks."""
    out = []
    while len(out) < x.size:
        start = rng.integers(0, x.size - block + 1)
        out.extend(x[start:start + block])
    return np.array(out[:x.size])


plain = np.array([worst_drawdown(plain_bootstrap(hist)) for _ in range(5_000)])
blocks = np.array([worst_drawdown(block_bootstrap(hist)) for _ in range(5_000)])
print("\nPart 2: made-up 20-year history with stormy spells")
print(f"  real worst fall from a peak:        {worst_drawdown(hist):.0%}")
print(f"  plain bootstrap, typical worst fall: {np.median(plain):.0%}")
print(f"  block bootstrap, typical worst fall: {np.median(blocks):.0%}")
