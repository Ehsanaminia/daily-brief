# Ep 025 notes: Statistics on one page (Thu 3 Dec 2026, slot A)

Curriculum v5 switch day (WRITER.md s2; STATUS.md Next episodes): A = MM W3 #8 "Review on one page" + markets. Gap queue item (ep 015 t-distribution correction) done here. Supporting sources: CFA L1 Quantitative Methods (sampling, confidence intervals, t-distribution, hypothesis testing, simple regression, simulation) (tier 1); BKM Investments ch. 5 (tier 2); fund-manager docs/curriculum.md lesson 75 "What makes a backtest misleading?" (tier 4).

## Data (News Lab prices.csv, main, re-fetched 3 Dec 2026 ~04:00 Berlin, commit 4d75ca6 at 2026-12-02 17:43 UTC)
- Commit 4d75ca6 revised the 1 Dec rows (the 1 Dec 11:05 UTC midday snapshot) to full closes and added 2 Dec rows. 2 Dec rows were saved at 18:43 Berlin: European cash markets closed (Xetra 17:30 CET), US still open -> only DAX and Euro Stoxx 50 used for 2 Dec; US, gold, oil, FX for 2 Dec not used.
- Tue 1 Dec closes (change_pct column): SPX 7404.20 (+0.81%) "about eight tenths, about seven thousand four hundred"; NDX 27523.77 (+1.69%) "about one and seven tenths"; DAX 25558.80 (+0.73%), SX5E 6137.36 (+0.74%) "both about seven tenths"; GOLD 3627.70 (-1.04%) "about one percent, about 3,630"; EURUSD 1.088293 (-0.46%) "about half a percent, about one dollar and nine cents"; BTC 59621.58 (+0.14%) "almost unchanged, near sixty thousand"; BRENT 94.79 (-0.91%) "about 94.80, down less than one percent".
- US10Y 30 Nov 4.923 -> 1 Dec 5.054: +13.1 bp "about thirteen"; file change_pct +2.66 = percent change of the yield (5.054/4.923-1 = 2.66%) "about two point seven percent". Last close >= 5.0 before 1 Dec: 19 Nov (5.052); 20 to 30 Nov all below 5 -> "back above five percent for the first time since the nineteenth of November".
- Midday snapshot: old row 1 Dec BRENT 89.440002, -6.5% (commit 42b2f05, 11:05 UTC), reported in ep 021 "near eighty-nine dollars, about six and a half percent"; revised close 94.790001 (-0.91%).
- Wed 2 Dec: DAX 25801.24 (+0.95%) "about one percent"; SX5E 6210.59 (+1.19%) "about one and a fifth percent".
- No reasons given for any move (CRITIC check 3).

## Lesson claims and sources
- Samples, sampling error vs bias, confidence interval width drivers: ep 015 (CFA L1 Quant).
- **Correction of ep 015 (Gap queue):** ep 015 built a 3-year fund range with the normal multiplier (~2). With n = 3, df = 2, the 95% t multiplier is 4.30 vs 1.96 (z): about 2.2 times wider -> "more than twice as wide". t-distribution: fatter tails because the standard deviation is estimated; converges to normal as n grows; for n >= 30 close to normal (CFA L1 Quant, "Estimation and inference"; Student 1908). Spoken without formula.
- Null hypothesis, test statistic ~2, P value, multiple testing (1,000 no-skill managers -> ~50 at 5%): ep 017.
- Regression, beta = slope, intercept = leftover return (raw-return regression; not called alpha here), R squared, beta has a range and changes: ep 018. (CRITIC check 9: "leftover return", not alpha.)
- Correlation vs causation, common cause (ice cream/drowning), reverse causation, correlate changes not levels: ep 019.
- Backtest, overfitting, out of sample, survivorship, point-in-time: ep 022.
- Monte Carlo, bootstrap, garbage in: ep 021. Percent vs pp vs bp, axis, start date, log scale: ep 023.
- The "12% a year, beat the market, 90% chance of beating cash" fund is an invented illustration, said as "picture a fund".
- Counter-view: judgment with short records; Bayesian updating (ep 015 row 146 LIGHT, used only as counter-view, not quizzed).

## Questions: concepts needed (TAUGHT.md grades)
| Question | Concepts | Grade / where | Result |
|---|---|---|---|
| Q1 three-year range wider | confidence interval (row 145 FULL ep015; re-explained here), t-distribution (NEW, FULL here: def, mechanism (volatility estimated), example (3 years, >2x wider)) | PASS |
| Q2 1,000 managers | multiple testing (row 153 FULL ep017; re-explained here) | PASS |
| Q3 yield 2.7% vs bp | basis point, percent vs pp (rows 49, 180 FULL ep023; within 4 eps; worked in markets segment) | PASS |
| Q4 trending lines | spurious correlation of levels (row 165 FULL ep019; re-explained here in question five of the page) | PASS |
| Interview | confidence interval, t-distribution, null/test statistic, benchmark (row 99), beta (row 137), multiple testing — all FULL and re-explained here | PASS |
- Teaser: ep 026 W5 #1 Risk premium (STATUS.md Next episodes). Matches.

## Critic round 1 (4 FIX + 4 FAIL, all verified and applied with the critic's text)
Numbers per sentence (recap bp line, picture-a-fund line, 1,000 managers line); "last eight days" -> "three days" (W3 block ran 30 Nov to 2 Dec); ep 015's range described as "two times the noise of the average" (ep 015: 20%/√3 ≈ 11.5, ×2; range −13 to +33), in lesson and Q1; small-sample caveat on "about two stands out" (check 9); benchmark cue added to the interview question (row 99, last explained ep 017).
Round 2: 1 FIX (Q2 'five percent significance test' -> 'usual significance test'; answer gives one in twenty), applied with the critic's text; critic: passes with this change.
