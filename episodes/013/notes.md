# Ep 013 notes: Distributions (Mon 30 Nov 2026, slot A)

Curriculum v4 W2 #7 "Distributions: normal, lognormal, binomial, fat tails". Gap queue items for Mon 30 Nov slot A (STATUS.md) taught in Part two. Supporting source (tier 4): fund-manager `docs/curriculum.md` has no distributions lesson; day 4 ("What does 20% volatility mean in practice?") and day 67 (VaR, "what doesn't it tell you?") were used for the interview angle (risk model limits). Day 107 (probability review) checked: no specific content to reuse.

## Market data
Source: `Ehsanaminia/market-news-lab` main, `data/prices.csv`, re-fetched 30 Nov 2026 ~00:20 Berlin (last commit f098c9d "Update prices for 2026-11-28", 28 Nov 04:05 UTC). No new rows since ep 009; rows 20 to 28 Nov unchanged vs ep 009 notes (SPX 27 Nov 7297.49, GOLD 3668.50, BTC 28 Nov 60004.56).
Monday 30 Nov, run at 00:17 Berlin: no market open yet this week. Last close used: Fri 27 Nov 2026 (crypto: Sat 28 Nov; no Sun 29 Nov crypto row in the data yet).

| Spoken | Data | Calc |
|---|---|---|
| S&P 500 about 7,297, up about five and a half percent on the week | SPX 27 Nov 7297.49; 20 Nov 6910.39 | +5.60% |
| 10Y about 4.94% | US10Y 27 Nov 4.936 | |
| Gold about 3,669 | GOLD 27 Nov 3668.50 | |
| Brent about 91 | BRENT 27 Nov 90.84 | |
| Euro about 1.1 dollars | EURUSD 27 Nov 1.097213 | |
| Bitcoin Sat about 60,000 | BTC 28 Nov 60004.56 | |
| Typical daily S&P move about one percent | SPX daily simple returns 28 Nov 2025 to 27 Nov 2026 (250 returns, first close 28 Nov 2025 because 27 Nov 2025 was Thanksgiving): stdev 0.947% | same window as ep 011 |
| 5 Nov fell more than four percent | SPX 2026-11-05 return -4.36% (4.6 standard deviations from the daily mean 0.030%) | |
| 20 Nov fell almost four percent | -3.70% (3.9 sd) | |
| 23 Nov rose almost five percent | +4.73% (5.0 sd) | |
| "three days about four times that size or more, all in November" | 4.6, 3.9, 5.0 sd. No other day in the year beyond 3.0 sd (31 Mar 2026 +2.91% = 3.0 sd) | |
| Bell curve: a day about four times that size "every half a century or so" (round-1 fix; was "40 to 60 years") | Normal two-sided P(|z|>4) = 6.33e-5 per day -> 1/(6.33e-5 x 252) = 62.6 years; P(|z|>3.9) = 9.6e-5 -> 41 years | |
| Days more than twice typical: eleven; bell predicts about eleven | count |r - mean| > 2 sd = 11; expected 250 x 0.0455 = 11.4 | |
| Up on 126 of 250 days | count r > 0 = 126 | |
| Coin: about 125 heads give or take about eight | binomial n=250, p=0.5: mean 125, sd = sqrt(250 x 0.25) = 7.9 | |
| Excess kurtosis (not spoken) | SPX kurtosis 7.4 (normal = 3) | fat tails |

Scripts: daily-brief run scratch `stats.py` (recomputed by critic). No reason given for any move (no published source checked).

## Fixing gaps (Part two)
- Inflation: general rise in the price level, reducing purchasing power (ECB "What is inflation?"; Federal Reserve education pages; CFA L1 Economics). Basket 100 -> 103 = 3%.
- Expense ratio: annual fund operating expenses as a percentage of average net assets, deducted from fund assets (SEC Investor.gov "Expense ratio"; CFA L1 Alternative/Portfolio Mgmt). Cheap index fund "a few euros" on 10,000: e.g. 0.03% to 0.07% TER = 3 to 7 euros (typical broad index ETF TERs, issuer factsheets; ep 004). Expensive active fund about 1% = 100 euros (ep 004; ESMA "Costs and past performance of EU retail investment products" annual statistical reports show equity UCITS ongoing costs around 1 to 1.5% for actively managed retail share classes).
  - "Over thirty years, a one percent yearly fee can leave you about a quarter less": assume 7% gross, 6% net: (1.06/1.07)^30 = 0.755 -> 24.5% less. Illustration, round numbers.
- Gross vs net: CFA L1 Quant "Rates and Returns" (gross return before fees, net after). 8% - 1% ≈ 7% (approximation; fee charged on assets).
- NPV choice: CFA L1 Corporate Issuers (capital investment: accept projects with highest NPV; NPV ranks mutually exclusive projects). Example at 8%: 130/1.08^2 = 111.45 ("about one hundred and eleven"), NPV +11.5; 150/1.08^10 = 69.48 ("about seventy"), NPV -30.5. Higher rates shrink distant cash flows more (discount factor 1/(1+r)^t falls faster with t at higher r; ep 007).

## Lesson claims and sources
- Distribution: set of possible outcomes with their probabilities/frequencies; histogram. CFA L1 Quant "Probability Distributions" / "Common Probability Distributions".
- Normal: symmetric, fully described by mean and variance; ~68% within 1 sd, ~95% within 2, ~99.7% within 3. CFA L1 Quant; BKM ch. 5. Script says "about two-thirds", "about ninety-five", "more than ninety-nine percent".
- Normal arises from sums of many small independent effects (central limit theorem idea; CFA L1 Quant "Sampling and Estimation"; Hull RMFI ch. on volatility). Script states it as the reason the normal is a "first guess", not as proof.
- Normal allows negative prices; lognormal bounded at zero, right-skewed; if continuously compounded returns are normal, prices are lognormal. CFA L1 Quant ("lognormal distribution ... bounded below by 0 ... used to model asset prices"); Hull OFOD ch. 15 (BSM assumes lognormal prices).
- Lognormal: mean > median (right skew), so typical outcome below average. CFA L1 Quant (lognormal skewed to the right).
- Bessembinder, H. (2018), "Do stocks outperform Treasury bills?", Journal of Financial Economics 129(3), 440-457: "four out of every seven common stocks that have appeared in the CRSP database since 1926 have lifetime buy-and-hold returns less than one-month Treasuries"; "the best-performing 4% of listed companies explain the net wealth creation for the entire U.S. stock market since 1926". Peer-reviewed (treated as tier 2 academic). Script: "about four out of every seven", "about four percent of companies explain all of the stock market's net gain". Bessembinder links the result to positive skewness of long-horizon returns (compounding), which is the lognormal point.
- Binomial: number of successes in n independent trials, each with the same probability p (Bernoulli trials). CFA L1 Quant. Used for counting defaults (credit portfolio) and binomial option trees (CFA L1 Derivatives; Hull OFOD ch. 13). Binomial approaches normal for large n (de Moivre-Laplace; CFA L1 Quant).
- Up-day share close to a coin flip: descriptive only (126/250 in the data). Script does not claim daily direction is truly random; says "close to a coin toss".
- Fat tails / leptokurtosis: compared with a normal of the same mean and sd, more mass in the center and tails, less in the shoulders (CFA L1 Quant "kurtosis"; Hull RMFI ch. "Volatility": daily returns show fat tails). Data: kurtosis 7.4.
- 19 Oct 1987: S&P 500 fell 20.5% in one day (Federal Reserve History, "Stock Market Crash of 1987"; S&P DJI). Script "about twenty percent".
- Volatility clustering (volatility not constant, big moves cluster) as a well-documented source of fat tails: Hull RMFI (EWMA/GARCH chapter: volatility varies over time; mixture of distributions gives fat tails); Mandelbrot (1963) also noted large changes followed by large changes. Script: "One well-documented reason", not the only reason.
- Mandelbrot, B. (1963), "The Variation of Certain Speculative Prices", Journal of Business 36(4): cotton prices, heavy tails. Taleb, N. N., The Black Swan (2007): critique of Gaussian risk models; Taleb was an options trader. Script: "writer and former trader".

## Counter-view (critic check 4)
Defenders of the normal: it is tractable and fits moderate moves; data agrees for 2-sd days (11 vs 11.4). Script includes it ("The fair defence").

## Question map (only FULL concepts; TAUGHT.md grades)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Interview: why a normal-based risk model understates risk | normal distribution (FULL ep013 lesson: def, why it appears, 2/3 and 95% rule, examples), standard deviation (FULL ep011), fat tails (FULL ep011 + ep013), volatility clustering (FULL ep013: def "calm spells and storms", mechanism "size of moves clusters; mixture of calm and stormy periods gives fat tails", example November) | ep013 Part three |
| Q1 share within one sd | normal distribution, standard deviation (FULL ep011, ep013) | ep011 lesson; ep013 Part three |
| Q2 why lognormal for prices | lognormal (FULL ep013: def, mechanism compounding, Bessembinder example), losses need bigger gains (FULL ep009, cue in lesson) | ep013 |
| Q3 bell-curve model vs fat tails | fat tails (FULL ep011, ep013) | ep013 |
| Q4 net return 8% gross, 1% fee (older term: gross/net, ep009 LIGHT, re-taught FULL today) | gross vs net (FULL ep013 Part two: def, why, example), expense ratio (FULL ep013) | ep013 Part two |
| Teaser ep014 correlation, covariance, beta, diversification | STATUS.md Next episodes: B = 014 | |

## TAUGHT.md updates (writer)
Upgrade to FULL ep013: #43 expense ratio, #60 inflation, #92 gross vs net, #74 NPV decision rule (cumulative), #119 normal distribution. New FULL: lognormal distribution, binomial distribution, volatility clustering (as cause of fat tails). #120 fat tails reviewed. New LIGHT: median below mean under right skew (via lognormal; inside lognormal row).

## Round 1 critic fixes (30 Nov)
10 FAIL (more than two numbers per sentence) split into shorter sentences with the critic's exact text; FIX: "no market has opened yet" replaced (FX, futures, crypto trade); "typical" now means only the standard deviation, "middle outcome" used for the median; volatility clustering explained as clustering in the size of moves (direction can still look like a coin toss), so the mixture of calm and stormy periods gives fat tails; "five-typical-move" reworded. Bell-curve frequency now "every half a century or so" (41 to 63 years).
