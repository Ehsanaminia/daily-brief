# Ep 022 notes: Why most backtests lie (Wed 2 Dec 2026, slot B)

Curriculum v4 W3 #6 "Why most backtests lie (overfitting, survivorship, look-ahead)" (STATUS.md Next episodes; ep 021 teaser). Supporting source (tier 4): fund-manager `docs/curriculum.md` day 75 "Backtesting a factor strategy in Python and SQL", interview question "What makes a backtest misleading?" (used as today's interview question); `docs/plan.md` (Python for portfolio backtests).

## Data experiment (scratch bt.py)
Source: market-news-lab main `data/prices.csv`, re-fetched 2 Dec 2026 ~00:20 Berlin (commit 42b2f05). SPX closes 10 Oct 2025 → 30 Nov 2026. Only 34 warm-up rows exist before 28 Nov 2025, so for N > 35 the moving average is undefined for the first up to ~65 days of the first half; those days are treated as cash (pandas NaN comparison). Robustness (critic): with warm-up days held instead, 6 of 96 beat buy-and-hold; with an expanding mean, 4 of 96; best rule is N=7 (+12.9%) in every case. Out-of-sample figures are unaffected. Test window 28 Nov 2025 → 30 Nov 2026 (as ep 021), split at the middle date 2 Jun 2026: in-sample = returns 1 Dec 2025 → 2 Jun 2026 (126 days), out-of-sample = 3 Jun → 30 Nov 2026 (125 days).
Rule: hold SPX on day t+1 if close(t) > simple moving average of last N closes (incl. t); else cash at 0% (cash interest ignored). N = 5 … 100 (96 rules). No trading costs, no dividends (price index).

| Spoken | Value |
|---|---|
| Holding the index first half about +11% | +11.1% |
| Most versions did worse | only 5 of 96 rules (5.2%) beat buy-and-hold in-sample; median rule +7.0% |
| Best: seven-day average, about +13% | N=7: +12.9% |
| Second half: holding −about 3.5% | −3.5% |
| Champion −almost 10% | N=7 out-of-sample −9.7% |
| ninety-six versions | 5..100 inclusive |
Not spoken: median rule out-of-sample −7.9%; N=100 best "slow" rule −4.7% out of sample. One small sample: script says so ("half a year is a tiny sample, and one failure does not prove...").
"Ten settings, each tried ten ways = ten billion versions": 10^10.

## Claims and sources
- Backtest definition, overfitting, data snooping, survivorship and look-ahead biases: CFA Institute, CFA Program Level I/II Quantitative Methods and Portfolio Management (backtesting: survivorship bias, look-ahead bias, data snooping/mining, overfitting; "Backtesting and Simulation" reading). Bailey, D., Borwein, J., López de Prado, M., Zhu, Q. (2014), "Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance", Notices of the AMS 61(5).
- Multiple testing link: ep 017 (TAUGHT row 153 FULL).
- Quantopian study: Wiecki, T., Campbell, A., Lent, J., Stauth, J. (2016), "All that Glitters Is Not Gold: Comparing Backtest and Out-of-Sample Performance on a Large Cohort of Trading Algorithms", Journal of Investing 25(3) (SSRN 2745220): 888 algorithms; commonly reported backtest metrics (e.g. Sharpe ratio) offer little value in predicting out-of-sample performance, R² < 0.025; the more backtests a user ran, the larger the gap between backtest and out-of-sample performance. Script: "about nine hundred", "less than three percent", "R squared below three percent". Statistic: R² of a cross-sectional regression of out-of-sample on in-sample performance metrics (Sharpe ratio = risk-adjusted metric; not named in audio).
- R squared: ep 018 (TAUGHT row 156 FULL; reviewed ep 020 Q4).
- Survivorship bias: ep 010/017 (row 109 FULL ep017). Backtests on current index constituents: CFA L1/L2 backtesting (survivorship bias); point-in-time constituent lists (S&P DJI index changes). Elton, Gruber and Blake (1996), RFS, on fund survivorship (background).
- Look-ahead bias, reporting lag: SEC Form 10-Q due 40 days after quarter end for large accelerated and accelerated filers, 45 days for others (SEC, Form 10-Q General Instructions). Script: "often published weeks later, sometimes more than a month."
- Data revisions: News Lab gold 25 Nov 2026 was 3,605.20 when ep 005 was made (STATUS.md, "Ep 5 correction told in ep 6"); file now 3535.80. GDP revisions: BEA advance/second/third estimates (bea.gov) — "sometimes a lot".
- Midday snapshot: rows dated 2026-12-01 committed 11:05 UTC (see ep 021 notes).
- Point-in-time data: standard term (CFA L2 backtesting; vendors' point-in-time databases).
- Five questions: synthesis of CFA backtesting pitfalls + ep 019 four checks (out of sample, mechanism; row 166 FULL). Forced buying = ep 019 natural experiment (row 167).
- Counter-view: Hurst, B., Ooi, Y. H., Pedersen, L. H. (2017), "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management 44(1): 1880-2016, 67 markets, positive average returns in every decade. Jensen, T. I., Kelly, B., Pedersen, L. H. (2023), "Is There a Replication Crisis in Finance?", Journal of Finance 78(5): most factors replicate; out-of-sample weaker but present. McLean and Pontiff (2016) shrinkage (ep 019 notes).
- Moving average: plain definition; CFA L1 technical analysis (moving averages, trend). Rule used for illustration only, no recommendation.

## Questions: concepts needed (TAUGHT.md grades)
- Q1 overfitting: new FULL ep022 (def, mechanism noise doesn't repeat, MA experiment, exam analogy).
- Q2 look-ahead (31 March results): new FULL ep022 (def, mechanism, results lag example, revisions example).
- Q3 survivorship in backtests on today's S&P 500: survivorship bias FULL ep017 (row 109) + re-explained for backtests here (FULL).
- Q4 R squared: FULL ep018, reviewed ep020 (within 4 episodes) and re-cued in lesson.
- Interview: overfitting, out-of-sample (row 166 FULL), survivorship, look-ahead, point-in-time, trading costs (mentioned as a check; "costs" understood plainly), mechanism (row 166). All taught here or FULL earlier.
- Teaser: ep 023 percent vs percentage points vs basis points; reading charts honestly, with this year's data: matches ep 023.

## Critic round 1 (6 FIX, applied)
Warm-up disclosure (above). Quantopian: R² < 0.025 is for backtest Sharpe ratio; volatility/drawdown features helped a little (Wiecki et al. 2016) — added to script; quiz Q4 wording "how good the backtests looked". "Authors" → "users who had run the most backtests on an algorithm". Gold revision: prices revision = error fix; economic data first release is what traded (BEA revisions). "For most companies" (fiscal years differ, e.g. Microsoft FY ends 30 Jun). "Systematic fund, factor product" → "rules-based fund" (factor not yet taught). "Out of sample" named in the lesson (row 166 exists, term now explicit).
