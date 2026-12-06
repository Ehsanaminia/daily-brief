# Ep 044 notes (Mon 7 Dec 2026, slot B, MM W5 #8 VaR and expected shortfall: first look)

Style: Ehsan's 6 Dec feedback (hard lessons slower): three ideas, everyday picture (flood line, two rivers) + two round-number examples each, checkpoints, recap. Names spoken: Damodaran, Taleb. No markets news (slot A only).

## Definitions and formulas (notes only, not spoken)
- VaR(α, h): loss L such that P(loss > L over horizon h) = 1 − α. One-day 99% VaR of 2m on 100m: P(loss > 2m in a day) = 1%. Expected exceedances per year ≈ 250 × 1% = 2.5 ("two or three"). 95% one-day: 250 × 5% = 12.5 ("roughly once a month").
- ES(α) = E[loss | loss ≥ VaR(α)] (average loss beyond VaR). ES is a coherent (subadditive) risk measure; VaR is not in general (Artzner, Delbaen, Eber, Heath 1999, Mathematical Finance 9(3)).
- Normal VaR: μ − z·σ (z = 1.645 at 95%, 2.326 at 99%); normal ES(95%) = μ − σ·φ(1.645)/0.05.
- Sources: CFA Level I Portfolio Management ("Measuring and managing market risk" / risk management); FRM Part I Valuation and Risk Models (VaR methods, ES); Jorion, "Value at Risk" (3rd ed., McGraw-Hill 2007). Three methods (historical simulation, parametric/variance-covariance, Monte Carlo): same sources.

## Made-up examples
- 100m fund, one-day 99% VaR 2m: on ~99 of 100 days loss < 2m; ~2-3 days a year worse.
- Fund A vs fund B: same VaR 2m; ES 2.5m vs 10m ("four times"). Fund B = crash-insurance seller from ep 039 (TAUGHT row 241).

## Real example: Damodaran US annual returns 1928-2025
Source: Damodaran Online, "Historical Returns on Stocks, Bonds and Bills: 1928-2025", S&P 500 incl. dividends (same 98 values as ep 035/039, list in ../035/frontier_calc.py). Script: `var_calc.py` in this folder. Output:
- Worst years: 1931 −43.84, 2008 −36.55, 1937 −35.34, 1974 −25.90, 1930 −25.12, 2002 −21.97, 2022 −18.04 ...
- Worst 5 of 98 (5.1%, "one year in twenty"): 5th worst = −25.12 → historical 95% yearly VaR ≈ 25% ("about a quarter or more"). Average of worst 5 = −33.35 → historical 95% ES ≈ a third. 1931, 2008, 1937 each lost more than a third (43.8, 36.6, 35.3).
- Mean 11.86, sd 19.40 (arithmetic) → normal 95% VaR = −20.06 ("about a fifth"), vs history −25. Normal 95% ES −28.2 (not spoken).
- Caveat said: 98 years is a small sample for rare events.

## Regulation
- BCBS, "Minimum capital requirements for market risk" (Jan 2016, d352) and revised (Jan 2019, d457): "a shift from value-at-risk to an expected shortfall measure of risk under stress" (bis.org/bcbs/publ/d352.htm). Basel Framework MAR33.3: "In calculating ES, a bank must use a 97.5th percentile, one-tailed confidence level"; MAR33.4 base liquidity horizon 10 days; ES calibrated to a period of stress (MAR33.8).
- BIS FSI summary, Revised market risk framework: weaknesses led to "materially undercapitalised trading book exposures in the lead-up to the Great Financial Crisis" → spoken "before the crisis, the trading risk that banks measured and held capital for was far too low". Also FSA Turner Review (March 2009) section 1.1(iv) on VaR models' reliance on short calm periods (procyclicality).
- Implementation "on different timetables" as of 7 Dec 2026: EU postponed FRTB own-funds requirements (Commission delegated acts 2024 and 2025, to 1 Jan 2027); US and UK own timetables. Spoken generically, marked "as of today".
- Backtesting: Basel traffic-light approach (MAR32 / 1996 Supplementary document): 99% one-day VaR over 250 days, 10 or more exceptions = red zone. Spoken "ten times in a year, instead of two or three, the model is too optimistic".

## Counter-view
- Taleb, N. N. (1997), interview "The World According to Nassim Taleb", Derivatives Strategy (Dec 1996/Jan 1997), and the Jorion-Taleb debate "Against Value-at-Risk": VaR gives false confidence; worse than nothing. Taleb was an options trader before writing ("former options trader and writer"). Defence: Jorion (same debate).

## Links to earlier lessons
- Bootstrap can't produce a day worse than its worst day: row 173 FULL ep021. Monte Carlo: row 170 FULL ep021. Fat tails: row 120 FULL ep011/013. Volatility clustering: row 132 FULL ep013. Bell curve: row 119 FULL ep013.
- fund-manager repo (tier 4): docs/curriculum.md day 67 "Drawdown, VaR and expected shortfall", interview question "What does a one-day 95% VaR of $5m tell you, and what doesn't it?" (used).

## Concepts needed for questions
| Question | Concepts | Grade |
|---|---|---|
| Interview | VaR (row 126 MENTIONED → FULL today), ES (new FULL), fat tails (row 120 FULL, re-explained today), volatility clustering (row 132 FULL, re-explained today), stress test (LIGHT → taught today: def + mechanism + example, see TAUGHT update), backtest of VaR (new today) | FULL |
| Q1 exceedances | VaR (FULL today) | FULL |
| Q2 same VaR, bigger ES | ES (FULL today) | FULL |
| Q3 bell curve too low | fat tails (row 120, re-explained in this lesson with Damodaran example) | FULL |
| Q4 crash-insurance seller | row 241 FULL ep039 (within last 4 episodes: 039, reviewed 042) + ES today | FULL |
Teaser: ep 045 = DC-01 Disney buys Pixar (STATUS next episodes; Monday C rotation DC).

## Round 1 critic fixes (7 Dec)
- "Added up the same way" removed: VaR is not additive across desks (diversification; Artzner et al. 1999); now "measured the same way ... so a bank can compare its desks".
- Bell curve vs fat tails: at 95% a fat-tailed shape with the same volatility can have its line closer to the middle (e.g. Student t(4) scaled: 1.51 vs 1.645 sd); at 99% and beyond it is further out (2.63 vs 2.33). Script now says the bell curve understates at high confidence levels (99%) and the average loss beyond the line.
- Damodaran yearly data: excess kurtosis about −0.03, skew about −0.45 (critic's calc); a 95% gap like −25 vs −20 appears in about 15% of simulated normal 98-year histories, so spoken as "a hint, not proof"; strong evidence for fat tails is daily data (Cont 2001, Quantitative Finance 1; ep 013).
- Stress test now taught with definition, mechanism (independent of recent calm) and examples → TAUGHT row 139 FULL ep044.
- "one-day" replaced by "daily" in sentences that already had two numbers.
