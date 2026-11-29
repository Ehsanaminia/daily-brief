# Ep 015 notes: Samples, CLT, confidence intervals (Mon 30 Nov 2026, slot C)

Curriculum v4 W3 #1 "Samples, CLT, confidence intervals". Supporting source (tier 4): fund-manager `docs/curriculum.md` day 107 "Quantitative methods review: probability, hypothesis tests, regression" ("How would you test if a manager has skill?" — kept for the next lesson, hypothesis tests) and `docs/plan.md` (reality check on track records). Day 4 volatility link.

## Market data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 30 Nov 2026 ~00:20 Berlin (commit f098c9d). SPX daily simple returns, closes Fri 28 Nov 2025 to Fri 27 Nov 2026 (250 returns; same window as eps 011, 013, 014).

| Spoken | Value | Calc |
|---|---|---|
| Average day about three hundredths of a percent | mean 0.0298% | |
| Typical daily move about one percent | sd 0.947% | |
| Uncertainty around the average about twice the average itself | standard error = 0.947/sqrt(250) = 0.0599% ≈ 2.0 x 0.0298 | |
| Range from a small loss per day to a small gain | 95% CI 0.0298 ± 1.96 x 0.0599 = -0.088% to +0.147% per day | |
| Volatility about fifteen percent a year, roughly what the S&P showed | 0.947 x sqrt(252) = 15.0% (ep 011) | |

## Worked numbers (notes only; spoken as results)
- 95% CI half-width for a mean annual return with sd 15%: 1.96 x 15/sqrt(n). n=1: 29.4 ("about thirty points either side"); n=25: 5.9 ("about six"); n=100: 2.9 ("about three", "about a century"). Assumes independent annual returns (i.i.d.), as in textbook treatment.
- Fund example: mean 10%, sd 20%, n=3: half-width 1.96 x 20/sqrt(3) = 22.6 -> -12.6% to +32.6% ("about minus thirteen to about plus thirty-three"). Using z = 1.96; with t-distribution (2 df, t=4.30) the range would be even wider (-39.7% to +59.7%), so the spoken range is if anything generous. Script says "the usual range".
- Square root rule: 4x data -> SE / 2; 100x -> SE / 10.

## Lesson claims and sources
- Population vs sample, statistic as estimate of a parameter; sampling error vs sampling bias (more data reduces sampling error, not bias). CFA L1 Quant "Sampling and Estimation" (sampling error; biases incl. data snooping, sample selection, survivorship, look-ahead, time-period); BKM.
- Central limit theorem: for a random sample of size n from a population with mean μ and finite variance σ², the distribution of the sample mean is approximately normal for large n, with standard error σ/√n. CFA L1 Quant "Sampling and Estimation"; any statistics text.
- Dice example: one die uniform on 1..6 (mean 3.5); average of two dice triangular, peak at 3.5 (sum 7: 6 of 36 ways; double six: 1 of 36); average of 30 dice approximately normal, sd = 1.708/sqrt(30) = 0.31 vs 1.71 for one die.
- Link ep 013 binomial -> normal (de Moivre-Laplace, special case of CLT). Link ep 011 square root of time (variance of a sum of independent returns grows linearly with n; sd with sqrt n).
- Confidence interval (frequentist): procedure that covers the true parameter in (1-α) of repeated samples; width rises with σ, falls with √n, rises with confidence level. CFA L1 Quant "Sampling and Estimation".
- Equity premium uncertainty: standard error of an average annual return ≈ σ/√T; with σ ≈ 15 to 20%, decades of data still leave wide bands (BKM ch. 5; Ang, Asset Management, ch. on equity premium; Dimson, Marsh and Staunton, Triumph of the Optimists 2002). Changing population over a century ("non-stationarity"): Ang ch. 8; CFA L1 time-period bias.
- Monthly returns closer to normal than daily ("aggregational Gaussianity"): Cont, R. (2001), "Empirical properties of asset returns: stylized facts and statistical issues", Quantitative Finance 1(2), 223-236. Volatility clustering and heavy tails slow convergence: same source; Hull RMFI.
- Counter-view: Bayesian critique of the frequentist CI interpretation (a specific 95% CI does not mean 95% probability the parameter lies inside under the classical approach); Bayesian credible intervals combine a prior with data. Standard (e.g. Hoekstra et al. 2014, Psychonomic Bulletin & Review, "Robust misinterpretation of confidence intervals"; CFA L1 Quant Bayesian formula section).

## Question map (only FULL concepts)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Interview: what is the CLT and why it matters | CLT (FULL ep015: def, mechanism, dice example), square-root rule (FULL ep015), confidence interval (FULL ep015: def, width drivers, S&P example), fat tails/clusters (FULL ep013), sampling bias (FULL ep015: soup) | ep015 |
| Q1 4x data, interval width | square root rule (FULL ep015) | ep015 |
| Q2 CLT statement | CLT (FULL ep015) | ep015 |
| Q3 3-year fund average 10% | confidence interval / small sample (FULL ep015, same example) | ep015 |
| Q4 older term: does volatility grow linearly with time | square root of time (FULL ep011; ep011 Q2; within last 4 episodes 012 to 015) | ep011 |
| Teaser ep016 review incl. credit risk, mutual fund vs ETF, claim priority, underlying assets | STATUS.md gap queue Mon 30 Nov slot D | |

## TAUGHT.md updates (writer)
New FULL: population vs sample, sampling error vs sampling bias, central limit theorem, spread of an average shrinks with the square root of the number of observations (the term 'standard error' NOT yet taught), confidence interval. LIGHT: Bayesian view (prior + update). Uncertainty of average returns / short track records: FULL (def via CI, mechanism, 3-year fund example).

## Round 1 critic fixes (30 Nov)
2 FAIL (numbers per sentence) split; FIX: 'for certain' -> 'with any confidence'; added that for an average return the number of years matters, not how often you look (Merton 1980, 'On estimating the expected return on the market', JFE 8(4)); TAUGHT row avoids the term 'standard error'.
