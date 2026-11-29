# Ep 014 notes: Correlation, covariance, beta (Mon 30 Nov 2026, slot B)

Curriculum v4 W2 #8 "Correlation, covariance, beta". Supporting source (tier 4): fund-manager `docs/curriculum.md` day 66 "Correlation and diversification" (interview question "Why does diversification fail in a crisis?", used) and day 63 "CAPM, beta and alpha" (beta, "Your fund beat the market. Was it skill?" angle; CAPM only previewed).

## Market data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 30 Nov 2026 ~00:20 Berlin (commit f098c9d). Window: daily closes Fri 28 Nov 2025 to Fri 27 Nov 2026 (same window as eps 011 and 013).
Method: for each pair, keep only dates where BOTH series have a close (S&P 500 trading dates), then compute simple returns between consecutive common dates (so both returns cover the same interval; Bitcoin's weekend moves fold into Monday). US10Y uses daily change in yield (percentage points). Pearson correlation; beta = cov(asset, SPX) / var(SPX). Script: run scratch `corr2.py` (critic recomputes).

| Spoken | Value |
|---|---|
| S&P 500 vs Nasdaq 100 about 0.94 | 0.937 (250 returns) |
| S&P 500 vs Euro Stoxx 50 about 0.6 (daily) | 0.595 (243) |
| Weekly S&P vs Euro Stoxx 50 about 0.7 | 0.726 Friday-to-Friday (46 intervals, 5 of them span 2 to 3 weeks because a Friday close is missing); 0.693 using the last common trading day of each week (52 weeks). Both round to about 0.7 |
| Gold about 0.37 | 0.366 (250) |
| Euro vs dollar about zero | -0.034 (250) |
| Brent about minus 0.37 | -0.368 (250) |
| Gold link weak first half, much tighter second half | 28 Nov 2025 to 29 May 2026: 0.256; 29 May to 27 Nov 2026: 0.488 |
| 20 Nov: S&P fell almost four percent; gold fell more than four and a half; Nasdaq 100 more than five and a half | SPX -3.70%, GOLD -4.62%, NDX -5.61% |
| Nasdaq 100 beta about one and a half | 1.455 |
| Bitcoin correlation about 0.5, beta about 1.4 | 0.486, 1.414 |
| Not spoken: DAX 0.563 daily / 0.738 weekly; EEM 0.818; US10Y change vs SPX -0.131 (first half -0.405, second half +0.042) | |

Descriptive only. No reason given for any co-movement ("what the data shows, not why"; "a pattern of this year, not a law").

## Lesson claims and sources
- Covariance: expected product of deviations from means; sign = direction of co-movement; magnitude depends on the units/volatility of each variable, so hard to interpret. CFA L1 Quant ("Portfolio mathematics"), BKM ch. 6/7.
- Correlation = covariance / (sd_A x sd_B), bounded -1 to +1; measures LINEAR association ("no straight-line link"). CFA L1 Quant; BKM ch. 7.
- Asynchronous trading: European closes (17:30 CET = 11:30 New York) occur early in the US session, so daily close-to-close correlations understate co-movement; lower-frequency (weekly) returns reduce the problem. Burns, Engle and Mezrich (1998), "Correlations and Volatilities of Asynchronous Data", Journal of Derivatives 5(4); Hull RMFI (correlation estimation). Data agrees: daily 0.60 vs weekly 0.73.
- Diversification example (round numbers): two assets, each 20% vol, 50/50. Portfolio sd = sqrt(w1²σ1² + w2²σ2² + 2 w1 w2 ρ σ1 σ2): ρ=1 -> 20%; ρ=0 -> sqrt(0.02) = 14.1% ("about fourteen"); ρ=-1 -> 0. Same expected return (weighted average of expected returns does not depend on ρ). CFA L1 Portfolio Management ("Portfolio risk and return: Part I"); BKM ch. 7.
- "Only free lunch in finance": phrase commonly attributed to Harry Markowitz (popularised in this wording by others); Markowitz, "Portfolio Selection", Journal of Finance 7(1), 1952, founded modern portfolio theory. Script says "a phrase linked to Harry Markowitz", not a direct quote.
- Correlations rise in down markets: Longin, F. and Solnik, B. (2001), "Extreme Correlation of International Equity Markets", Journal of Finance 56(2), 649-676: correlation increases in bear markets, not in bull markets. Also Ang and Chen (2002), JFE. Script: "correlations between markets rise in big falls, much more than in big rises".
- Beta: sensitivity of asset return to market return = cov/var(market); market beta = 1; beta 1.5 -> ~1.5% move per 1% market move on average. CFA L1 Portfolio Management (Part II, CAPM); BKM ch. 9. Beta = ρ x σ_asset / σ_market (notes only): high beta needs a tight link AND large swings; loose link + big swings = high idiosyncratic (non-market) risk.
- Aggressive (beta > 1) vs defensive (beta < 1); utilities and consumer staples typically low beta, technology typically high beta: standard textbook classification (BKM ch. 9; CFA L1 Equity "cyclical vs defensive"). Stated as "many", not all.
- High-beta funds beat in rising markets, lag in falling ones; more market risk not skill: CFA L1 Portfolio Management (alpha vs beta).
- CAPM uses beta: CFA L1 (previewed only, not taught).
- Correlation is not causation (third variable): previewed; full lesson W3 #4.
- Counter-view: practitioners who distrust historical correlations and use stress tests (e.g. Basel/BCBS stress testing principles 2018; CFA L3 risk management). Script: "a fair challenge... poor guide to a crisis".

## Question map (only FULL concepts)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Interview: why diversification fails in a crisis | diversification (FULL ep014: def, mechanism 20/14 example), correlation (FULL ep014), correlations rise in falls (FULL ep014: def, Longin-Solnik, 20 Nov example), stress test (LIGHT ep014, used only as "what I would do", not needed to answer) | ep014 Part one |
| Q1 correlation minus one | correlation (FULL ep014, leads analogy) | ep014 |
| Q2 mix lower risk when correlation high or low | diversification (FULL ep014) | ep014 |
| Q3 beta 1.5, market -10% | beta (FULL ep014: def, mechanism, Nasdaq 100 example) | ep014 |
| Q4 older term: typical distance from average | standard deviation (FULL ep011; reviewed ep012, ep013 recap) | ep011 |
| Teaser ep015 samples, CLT, confidence intervals | STATUS.md: C = 015 | |

## TAUGHT.md updates (writer)
New FULL: covariance (def + mechanism + "big number may mean volatile assets" example; graded FULL cumulatively with correlation), correlation, diversification (#35 upgraded MENTIONED/LIGHT -> FULL ep014), correlations rise in crises, beta, aggressive vs defensive (LIGHT), asynchronous trading / measurement frequency (LIGHT). Stress testing MENTIONED. CAPM MENTIONED.

## Round 1 critic fixes (30 Nov)
2 FAIL (numbers per sentence) and 5 FIX applied with the critic's text: beta sentence without spoken arithmetic; beta mechanism corrected (big enough swings can lift beta with a loose link, Bitcoin); zero correlation wording; Europe closes hours before the US close; covariance gets its own example (so FULL holds); weekly-correlation row corrected. TAUGHT: stress test LIGHT.
