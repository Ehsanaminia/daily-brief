# Ep 017 notes: Hypothesis tests and P values (Tue 1 Dec 2026, slot A)

Curriculum v4 W3 #2 "Hypothesis tests and p-values" (SCHEDULE.csv 2026-12-01 A). Gap queue items for Tue 1 Dec slot A (STATUS.md) taught in Part two. Supporting source (tier 4): fund-manager `docs/curriculum.md` day 107 "Quantitative methods review: probability, hypothesis tests, regression" ("Test whether your returns were skill"; interview question "How would you test if a manager has skill?", used as the interview corner) and day 63 ("Your fund beat the market. Was it skill?", used for the extra-risk gap item).

## Market data
Source: `Ehsanaminia/market-news-lab` main, `data/prices.csv`, re-fetched 1 Dec 2026 ~00:20 Berlin. Last commit f098c9d "Update prices for 2026-11-28" (28 Nov 04:05 UTC). **No update on 29 or 30 Nov**: Mon 30 Nov close not in the data. Rows to 28 Nov unchanged vs eps 013 to 016 (SPX 27 Nov 7297.49, GOLD 3668.50, BTC 28 Nov 60004.56).
Last close used: Fri 27 Nov 2026 (stocks, bonds, gold, oil, FX); Bitcoin Sat 28 Nov. Month = last close of October (Fri 30 Oct; Bitcoin Sat 31 Oct) to the last close in the data.

| Spoken | Data | Calc |
|---|---|---|
| S&P 500 last week about +5.5% | SPX 20 Nov 6910.39 -> 27 Nov 7297.49 | +5.60% |
| S&P 500 November so far down almost 4% | SPX 30 Oct 7580.07 -> 27 Nov 7297.49 | -3.73% |
| Nasdaq 100 down almost 6% | NDX 30 Oct 28384.85 -> 26726.39 | -5.84% |
| Gold down about 6% | GOLD 30 Oct 3898.90 -> 3668.50 | -5.91% |
| Brent down more than a fifth, about 91 dollars | BRENT 30 Oct 117.64 -> 90.84 | -22.78% |
| Bitcoin down more than a fifth, about 60,000 on Saturday | BTC 31 Oct 77434.75 -> 28 Nov 60004.56 | -22.51% |
| Euro slipped a little, about 1.10 | EURUSD 30 Oct 1.118 -> 1.097213 | -1.88% |

No reason given for any move (no published source checked): "this price data tells us what happened, not why".

## Lesson data (S&P 500 test)
Window as eps 011, 013 to 015: SPX daily closes 28 Nov 2025 to 27 Nov 2026, 250 simple daily returns. Script: run scratch `stats.py` (numpy/scipy).
| Spoken | Value |
|---|---|
| Rose about six and a half percent, not counting dividends | SPX 28 Nov 2025 close to 27 Nov 2026 close = +6.55% (price index) |
| Average day about three hundredths of a percent | mean 0.0298% |
| Typical day about one percent | sd 0.947% |
| P value about six in ten | t = 0.0298 / (0.947 / sqrt(250)) = 0.498; two-sided p = 0.619 (t, 249 df) |

Interpretation stated in script: "if the true average were zero, a year at least this far from it, up or down, would happen about six times in ten by luck alone" = two-sided p. Script adds it is not a statement about the future (no forecast).

## Fund example (round numbers, illustration)
t = (average active return / tracking error) x sqrt(years), assuming independent yearly active returns. Notes only, not spoken.
- 2% a year, TE 5%: t = 2 needs sqrt(n) = 5, n = 25 years ("about twenty-five years").
- 2% a year, TE 2%: sqrt(n) = 2, n = 4 years ("about four years").
- t of about 2 = two-sided 5% level (1.96). Grinold and Kahn, Active Portfolio Management (information ratio and t-statistic of alpha: t ≈ IR x sqrt(years)).

## Multiple testing
1,000 no-skill managers, two-sided 5% test: expected 50 false positives, about 25 significantly positive and 25 negative ("roughly half of them brilliant and half of them terrible"). Data mining / data snooping: Lo and MacKinlay (1990) "Data-snooping biases in tests of financial asset pricing models", RFS; Bailey, Borwein, López de Prado, Zhu (2014) "Pseudo-mathematics and financial charlatanism", Notices of the AMS. CFA L1 Quant (data-mining bias).

## Lesson claims and sources
- Hypothesis test steps: null vs alternative, test statistic, significance level chosen in advance, decision rule; "fail to reject" is not "accept/prove". CFA L1 Quantitative Methods "Hypothesis Testing"; BKM (Investments) appendix on statistics.
- Null for a manager: true mean active return (alpha) = 0. CFA L1 Quant / Portfolio Management; fund-manager day 107.
- t statistic = estimate / standard error; standard error shrinks with sqrt(n) (ep 015). Term "standard error" not used in script ("noise").
- P value: probability, assuming the null is true, of a test statistic at least as extreme as observed. CFA L1 Quant; ASA Statement on p-values (Wasserstein and Lazar, 2016, The American Statistician 70(2)).
- Significance level 5% common; P below it = "statistically significant". CFA L1 Quant.
- Type I error = rejecting a true null (false alarm); Type II = failing to reject a false null (miss); for a fixed sample, lowering one raises the other; more data lowers both. CFA L1 Quant.
- ASA 2016 principles 2 and 3: "P-values do not measure the probability that the studied hypothesis is true..."; "Scientific conclusions ... should not be based only on whether a p-value passes a specific threshold." Script paraphrases both.
- Harvey, Liu and Zhu (2016), "...and the Cross-Section of Expected Returns", Review of Financial Studies 29(1): newly proposed factors should clear t > 3.0 given multiple testing. Script: "a t statistic of about three instead of two".
- Bayesian approach (prior + update): LIGHT ep015; mentioned again here as counter-view only.

## Fixing gaps (Part two)
- Peer group: funds ranked within a group of similar funds (CFA L1 Portfolio Management; Morningstar categories). Survivorship bias: closed/merged funds drop out of databases, so surviving averages overstate results. Elton, Gruber and Blake (1996), "Survivorship Bias and Mutual Fund Performance", RFS 9(4); S&P SPIVA scorecards report survivorship rates. 100 funds, 20 closed = illustration (round numbers).
- Tracking error: standard deviation of active returns (fund minus benchmark). CFA L1/L3 Portfolio Management; Grinold and Kahn. "About a tenth of a percent" for a close index fund and "about five" for a bold active fund are illustrative orders of magnitude (large index ETFs report realised TE of a few basis points to ~0.1-0.2%; concentrated active funds commonly 4-8%: Cremers and Petajisto (2009), "How Active Is Your Fund Manager?", RFS 22(9), tracking error ranges).
- Asset allocation: Brinson, Hood and Beebower (1986), "Determinants of Portfolio Performance", FAJ: policy allocation explains about 90% of the variation of a fund's returns over time. Illustration: ~90% stocks falls about a third in a very bad year; ~30% stocks about a tenth. Check: 2008 S&P 500 total return -37%; US aggregate bonds +5.2% (Bloomberg US Agg); 90/10 ≈ -32.8% ("about a third"); 30/70 ≈ -7.4% ("less than a tenth"). Script says "might", illustration.
- Extra risk is not skill: high-beta fund beats in rising markets, lags in falling ones (CFA L1 Portfolio Management: alpha vs beta; ep 014). Beta 1.5 x 10% = about 15% on average (ep 014 Q).

## Counter-view (critic check 4)
ASA 2016 and Harvey et al. 2016 (above); Bayesian view. Also: absence of significance ≠ absence of skill (script says so explicitly).

## Question map (only FULL concepts; TAUGHT.md grades)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Interview: how to test a manager's skill | null hypothesis, test statistic signal vs noise, significance (FULL ep017 lesson); benchmark (FULL ep010; reviewed ep012, ep016 interview); net of fees / gross vs net (FULL ep013, cue "net of fees"); extra risk not skill + beta (FULL ep017 Part two; beta FULL ep014); tracking error (FULL ep017 Part two); short records prove little (confidence interval FULL ep015, reviewed ep016); survivorship bias (FULL ep017 Part two); multiple testing (FULL ep017 lesson) | ep017, ep015, ep014 |
| Q1 null hypothesis for a manager | null hypothesis (FULL ep017) | ep017 Part three |
| Q2 P value 0.6 does not prove no skill | P value, not rejecting ≠ proving (FULL ep017) | ep017 |
| Q3 1,000 managers, about 50 significant | multiple testing (FULL ep017: def, mechanism, example) | ep017 |
| Q4 (older idea, taught today) survivorship | survivorship bias (FULL ep017 Part two: def, mechanism, 100/20 example; first LIGHT ep010) | ep017 |

## TAUGHT.md updates
New FULL: null and alternative hypothesis; test statistic (t statistic) as signal over noise; P value; significance level / statistically significant; type I and type II errors; multiple testing / data mining. Upgraded to FULL in Part two: survivorship bias, peer group (as ranking set; weakness = survivorship), tracking error, asset allocation (why it matters), taking more risk is not skill.
