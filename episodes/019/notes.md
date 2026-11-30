# Ep 019 notes: Correlation is not causation (Tue 1 Dec 2026, slot C)

Curriculum v4 W3 #4 "Correlation is not causation" (SCHEDULE.csv 2026-12-01 C). Previewed in ep 014 notes. Supporting source (tier 4): fund-manager `docs/curriculum.md` has no dedicated lesson; day 66 "Correlation and diversification" (correlations shift) and day 107 (regression / testing skill) used for links; `docs/plan.md` reality check on spurious patterns not specific. Habit "price data tells what, not why" = PROJECT.md content rule.

## Data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 1 Dec 2026 ~00:20 Berlin (commit f098c9d; no rows after 28 Nov). Window 28 Nov 2025 to 27 Nov 2026 (as eps 011, 013 to 015, 018). Level correlation: Pearson correlation of closing levels on dates where both series have a close. Return correlation: as ep 014 (simple returns between consecutive common dates). Script: run scratch `stats.py`.

| Spoken | Value |
|---|---|
| Gold level vs S&P 500 level about minus a half | -0.508 |
| Gold daily returns vs S&P about plus 0.37 | +0.366 (250 returns; same as ep 014) |
| Stocks drifted up, gold drifted down | SPX 28 Nov 2025 6849.09 -> 27 Nov 2026 7297.49 = +6.55%; GOLD -13.8% over the same window (first to last common date) |
| Brent level vs S&P about plus 0.4 | +0.380 |
| Brent daily returns about minus 0.37 | -0.368 (ep 014) |
| Random paths: about four pairs in ten with level correlation beyond ±0.5 | Simulation: 10,000 pairs of independent Gaussian random walks, 250 steps each (numpy seed 1): 39.7% with |corr of levels| > 0.5; 7.3% > 0.8; 0.0% for the steps (returns) themselves |
Not spoken: US10Y level vs SPX level +0.79 while daily changes -0.15; DAX level 0.77 vs returns 0.56.

Spurious regression of trending series: Granger, C. and Newbold, P. (1974), "Spurious regressions in econometrics", Journal of Econometrics 2(2); Yule (1926) "Why do we sometimes get nonsense-correlations between time-series?". CFA L2 Quant (time series: nonstationary series, unit roots, spurious correlation).

## Lesson claims and sources
- Causation vs correlation; confounder (common cause), reverse causation, coincidence/data mining. CFA L1 Quant (correlation does not imply causation; spurious correlation); standard statistics texts. Ice cream / drowning (classic textbook illustration); firefighters / damage (classic illustration).
- S&P 500 and Nasdaq 100 move together because they share many large companies (common holdings): index methodology (S&P DJI, Nasdaq); ep 016 lesson on look-through. Daily correlation 0.94 (ep 014).
- Performance chasing: Sirri, E. and Tufano, P. (1998), "Costly Search and Mutual Fund Flows", Journal of Finance 53(5): flows respond strongly (and convexly) to past performance. Also Chevalier and Ellison (1997), JPE. Script: "the research mainly shows the other direction".
- Leinweber, D. (2007), "Stupid Data Miner Tricks: Overfitting the S&P 500", Journal of Investing 16(1) (first circulated 1995): butter production in Bangladesh explained about 75% of the variation in the S&P 500 (annual, about 1983 to 1993); adding US cheese production and the sheep population raised the fit to about 99%. Script: "most of the ups and downs ... over about a decade"; "almost perfect". Out-of-sample sentence softened to "has no reason to keep working on new data" (no claim about a specific failure date).
- Bond price falls when rates rise because new bonds pay more: ep 003 (FULL, TAUGHT row 32).
- Stock prices tend to fall before recessions: the S&P 500 is a component of The Conference Board Leading Economic Index (leading indicator); Stock and Watson (2003) "Forecasting output and inflation: the role of asset prices", JEL: asset prices sometimes lead but unstable. Script: "often fall before a recession starts" and "Investors may simply see the trouble coming" (possible explanation, stated with "may"). Predictive (Granger) causality ≠ causation: Granger (1969), Econometrica.
- Out-of-sample decay of published effects: McLean, R. D. and Pontiff, J. (2016), "Does Academic Research Destroy Stock Return Predictability?", Journal of Finance 71(1): returns fall about 26% out of sample and 58% post-publication. Script: "Real effects tend to survive it, though often smaller."
- Shleifer, A. (1986), "Do Demand Curves for Stocks Slope Down?", Journal of Finance 41(3): S&P 500 additions 1976-1983, about +2.8% abnormal return on the announcement day. Script: "almost three percent on average". Index funds must buy; no news about the business (Shleifer's identification argument). Smaller recently: Patel, N. and Welch, I. (2017), "Extended Stock Returns in Response to S&P 500 Index Changes", Review of Asset Pricing Studies 7(2); Greenwood and Sammon (2024), "The Disappearing Index Effect" (NBER WP 30748 / Journal of Finance). Script: "More recent studies find the jump has become much smaller. One study points mainly to markets becoming easier to trade" (Greenwood and Sammon, Journal of Finance 2025: decline mostly consistent with higher market liquidity / more elastic demand).
- Randomised experiments in medicine (control group) as gold standard: standard.

## Counter-view (critic check 4)
- Fisher, R. A. (1957/1958), letters in BMJ and "Cancer and Smoking", Nature 182 (1958): argued a common genetic cause (constitutional hypothesis) could explain smoking/lung cancer association. Later evidence (cohort studies, Doll and Hill; US Surgeon General 1964) settled causation. Script: "He was wrong."
- Hill, A. B. (1965), "The Environment and Disease: Association or Causation?", Proceedings of the Royal Society of Medicine 58(5): the Bradford Hill considerations (strength, consistency, temporality, plausibility, experiment, etc.).
- Pearl, J. (2009), Causality (2nd ed.); Pearl and Mackenzie (2018), The Book of Why. Script: "formal tools for reasoning about cause from data".

## Question map (only FULL concepts; TAUGHT.md grades)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Interview: chart of 20-year co-movement | levels vs changes / two trends (FULL ep019 trap three, gold/oil data, simulation); data mining / lucky winners (FULL ep017, ep019 trap four, Leinweber); out-of-sample testing (FULL ep019 check three); common cause, reverse causation (FULL ep019); mechanism (FULL ep019 check one) | ep019, ep017 |
| Q1 ice cream / drowning | common cause (FULL ep019: def, mechanism, two examples) | ep019 |
| Q2 levels vs daily returns | correlation (FULL ep014), two trends trap (FULL ep019) | ep019 |
| Q3 fund flows | reverse causation (FULL ep019: def, firefighters, fund flows) | ep019 |
| Q4 R squared (previous episode) | R squared (FULL ep018) | ep018 |

## TAUGHT.md updates
New FULL: causation vs correlation; common cause (confounder); reverse causation; spurious correlation of trending levels (correlate returns, not levels); data mining applied to correlations (cumulative with ep017); four checks toward cause (mechanism, timing, out of sample, natural experiment); natural experiment (index inclusion). LIGHT: predictive does not mean causal (Granger idea, one paragraph without its own worked example beyond recessions) — graded LIGHT to be safe; Bradford Hill, Pearl (counter-view).
