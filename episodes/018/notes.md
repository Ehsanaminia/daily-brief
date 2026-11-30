# Ep 018 notes: Regression in practice: what a beta estimate hides (Tue 1 Dec 2026, slot B)

Curriculum v4 W3 #3 "Regression in practice: what a beta estimate hides" (SCHEDULE.csv 2026-12-01 B). Supporting source (tier 4): fund-manager `docs/curriculum.md` day 107 (regression, "Test whether your returns were skill"), day 63 "CAPM, beta and alpha" (alpha only previewed here) and day 22 "Cost of capital: WACC, CAPM and beta" (interview angle "Why would two analysts get different WACCs?" -> used as "two screens, two betas"; cost of capital only mentioned as a later use).

## Data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 1 Dec 2026 ~00:20 Berlin (commit f098c9d, no rows after 28 Nov). Window: 28 Nov 2025 to 27 Nov 2026 (same as eps 011, 013 to 015). Method as ep 014: keep dates where both the asset and SPX have a close, simple returns between consecutive common dates; OLS regression of asset return on SPX return (scipy.stats.linregress). 95% range = beta ± t(0.975, n-2) x standard error. Script: run scratch `stats.py` (critic recomputes).

| Spoken | Value |
|---|---|
| About 250 dots | 250 daily returns (NDX vs SPX) |
| Nasdaq 100 beta about one and a half (ep 014) | 1.455 |
| Nasdaq range about 1.4 to about 1.5 | 1.387 to 1.522 |
| Nasdaq R squared almost ninety percent | 0.879 |
| Nasdaq leftover return about minus three percent a year; P value about seven in ten | intercept -0.0128%/day x 252 = -3.23%/yr; two-sided p = 0.693 |
| Gold beta about 0.7, range about one half to almost one | 0.710; 0.484 to 0.935 |
| Gold R squared about thirteen percent | 0.134 |
| Bitcoin beta about 1.4, R squared about a quarter | 1.414; 0.236 |
| Quarters (three-month stretches): NDX about 1.3, 1.3, 1.7, 1.5 | 28 Nov 2025-27 Feb 2026: 1.30; 27 Feb-29 May: 1.27; 29 May-28 Aug: 1.72; 28 Aug-27 Nov: 1.47 |
| Bitcoin about 3, then about 1, about 1, then about 1.3 | 3.11; 1.03; 1.04; 1.28 |
| DAX daily beta about 0.6; weekly about 0.75 | daily 0.633 (245 returns); weekly 0.755 (52 weeks, last common trading day of each ISO week) |
| Adjusted beta: 1.5 -> about 1.33 | 2/3 x 1.5 + 1/3 x 1 = 1.333 |

Not spoken: removing the three biggest S&P days of the year (5, 20, 23 Nov) barely changes NDX beta (1.45), gold 0.76, Bitcoin 1.51. Returns are price returns (no dividends); no risk-free rate subtracted (descriptive regression, not a CAPM test).

## Lesson claims and sources
- Simple linear regression by ordinary least squares: line minimizing the sum of squared vertical distances (residuals); slope, intercept, R squared (= share of variation in the dependent variable explained; equals correlation squared in simple regression). CFA L1 Quantitative Methods "Simple Linear Regression"; BKM ch. 8/9 (security characteristic line). Script: "keeps the misses ... as small as possible overall" (no formula).
- Slope of the security characteristic line = beta. CFA L1 Portfolio Management; BKM.
- Intercept = alpha (Jensen's alpha when excess returns are used); previewed only, full treatment W5 (SCHEDULE: W5 #4 CAPM and beta, Sat 5 Dec; W5 #1 Thu 3 Dec). Script: "you will meet alpha properly in the risk and return lessons from Thursday".
- Standard error / range of beta widens when R squared is low (fewer explained moves, more residual noise). CFA L1 Quant (standard error of the slope).
- Beta instability over time: Blume, M. (1971), "On the Assessment of Risk", Journal of Finance 26(1); Blume (1975), "Betas and Their Regression Tendencies", JF 30(3): betas regress toward 1. Adjusted beta 2/3 raw + 1/3: Bloomberg "Adjusted Beta" convention (Bloomberg terminal BETA function documentation; widely cited, e.g. Damodaran, Investment Valuation, ch. on risk). Reasons: estimation noise + real tendency of firms toward the average (Blume 1975).
- Asynchronous closes (Europe closes ~11:30 New York time): daily betas/correlations understated; weekly data reduces this. Burns, Engle and Mezrich (1998), Journal of Derivatives 5(4); Dimson (1979), "Risk measurement when shares are subject to infrequent trading", JFE (lagged betas). Ep 014 (LIGHT concept, re-explained here with example -> FULL).
- Provider windows differ: e.g. Bloomberg default 2 years weekly; Yahoo Finance/others use 5 years monthly (stated generally: "like two years of weekly data or five years of monthly data").
- Beta only measures systematic (market) risk; residual risk is the asset's own. CFA L1 Portfolio Management (systematic vs nonsystematic risk). Same beta, different total risk: beta = correlation x (sd asset / sd market) (notes only).
- Uses of beta: market exposure, judging skill vs market risk (ep 017), cost of equity in CAPM / WACC (CFA L1 Corporate Issuers; previewed as "later in the course").

## Counter-view (critic check 4)
- Bottom-up beta (industry average unlevered beta, relevered for the firm's debt): Damodaran, Investment Valuation (3rd ed.), ch. 8; his NYU pages on "bottom-up betas" note large standard errors of regression betas. Script: "a well-known voice for this approach".
- Fama, E. and French, K. (1992), "The Cross-Section of Expected Stock Returns", Journal of Finance 47(2): for 1963-1990, little relation between beta and average return. Script: "from the nineteen sixties on, beta did little to explain why some American shares earned more than others".

## Question map (only FULL concepts; TAUGHT.md grades)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Interview: trust a beta of 1.2? | beta (FULL ep014, re-explained ep018); regression measurement choices: window, frequency, index (FULL ep018 point three, DAX example); R squared (FULL ep018); beta range (FULL ep018 point one, CI FULL ep015); beta changes over time (FULL ep018 point two); drift toward one / adjusted beta (FULL ep018 point five); market risk of a position (beta FULL ep014) | ep018 |
| Q1 slope = beta | regression line, beta (FULL ep018) | ep018 |
| Q2 R squared 10% | R squared, beta range (FULL ep018) | ep018 |
| Q3 four quarters, four betas | beta changes over time (FULL ep018) | ep018 |
| Q4 null for alpha | null hypothesis (FULL ep017, previous episode); alpha as leftover return (FULL ep018: def, mechanism, Nasdaq example; question gives cue "leftover return") | ep017, ep018 |

## TAUGHT.md updates
New FULL: market risk vs own risk (beta sees only market risk; same beta, different total risk; Bitcoin vs Nasdaq 100) ep018 point four; regression line (least squares, slope = beta); intercept / alpha as leftover return (FULL as a regression term; CAPM alpha comes in W5); R squared; beta is an estimate with a range; beta changes over time; adjusted beta / drift toward one. Upgraded: measurement frequency / asynchronous closes (LIGHT ep014 -> FULL ep018, DAX daily vs weekly). LIGHT: bottom-up beta (counter-view). MENTIONED: cost of capital.
