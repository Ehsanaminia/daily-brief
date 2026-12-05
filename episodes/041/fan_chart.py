"""Ep 041 show notes: a made-up pension fund, simulated with Monte Carlo (numpy only).
Fund: 1,000 million euros, pays out 50 million a year (end of year), 20 years.
Portfolio: about 60% shares / 40% bonds. Assumed yearly return: average 6%, volatility 11%,
drawn from a normal curve (a simplification: real returns have fat tails).
These are made-up teaching inputs, not a forecast. Change them and see what moves.
Run: python3 fan_chart.py   (optional: pip install matplotlib for the picture)"""
import numpy as np

def simulate(mean=0.06, vol=0.11, years=20, start=1000.0, payout=50.0, paths=10_000, seed=1):
    rng = np.random.default_rng(seed)
    r = rng.normal(mean, vol, size=(paths, years))
    value = np.empty((paths, years + 1)); value[:, 0] = start
    for t in range(years):
        value[:, t + 1] = np.maximum(value[:, t] * (1 + r[:, t]) - payout, 0.0)
    return value

def report(value, label):
    end = value[:, -1]
    p5, p50, p95 = np.percentile(end, [5, 50, 95])
    print(f"{label}: after {value.shape[1]-1} years, middle {p50:,.0f} m, "
          f"worst 5% below {p5:,.0f} m, best 5% above {p95:,.0f} m; "
          f"chance of ending below the start: {np.mean(end < value[0,0]):.0%}; "
          f"chance of running out: {np.mean(end <= 0):.1%}")

if __name__ == "__main__":
    v = simulate(); report(v, "Base case (6% average, 11% swing)")
    report(simulate(mean=0.04), "Garbage in? average 4% instead of 6%")
    report(simulate(vol=0.16), "Wilder: 16% swing")
    # Same returns, different order: one crash of -30% in year 1 vs in year 20, otherwise +7.9% a year
    calm = np.full(20, 0.079)
    for name, crash_year in [("crash in year 1", 0), ("crash in year 20", 19)]:
        r = calm.copy(); r[crash_year] = -0.30; x = 1000.0
        for t in range(20): x = x * (1 + r[t]) - 50
        print(f"Same returns, {name}: ends at {x:,.0f} m")
    try:
        import matplotlib.pyplot as plt
        pct = np.percentile(v, [5, 25, 50, 75, 95], axis=0); yrs = np.arange(v.shape[1])
        plt.fill_between(yrs, pct[0], pct[4], alpha=0.2, label="5% to 95%")
        plt.fill_between(yrs, pct[1], pct[3], alpha=0.4, label="25% to 75%")
        plt.plot(yrs, pct[2], label="middle path"); plt.legend()
        plt.xlabel("years"); plt.ylabel("million euros"); plt.title("Fan chart: made-up pension fund")
        plt.savefig("fan_chart.png", dpi=120); print("saved fan_chart.png")
    except ImportError:
        print("(install matplotlib to draw the fan chart)")
