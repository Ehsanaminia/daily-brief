# Ep 043 notes (Mon 7 Dec 2026, slot A, MM W5 #7 Market efficiency: EMH and anomalies)

Style: Ehsan's 6 Dec feedback (hard lessons slower): three ideas only, everyday picture + two round-number examples each, two checkpoints, recap at the end. Names spoken: Fama, Shiller (others only in these notes).

## 1. Markets (News Lab `market-news-lab/data/prices.csv`, main, newest commit 4110294 "Update prices for 2026-12-05", 5 Dec 03:44 UTC; no run since, so no Sat-Sun closes and no Sunday crypto rows; re-fetched 7 Dec 00:20 Berlin)
| Spoken | Data row | Value |
|---|---|---|
| S&P 500 fell about one and a half percent Friday, to about seven thousand three hundred | 2026-12-04 SPX | 7297.07, -1.47% |
| Over the week ended almost where it started | SPX 2026-11-27 close vs 2026-12-04 (as told in ep 039: "ended almost exactly where it started") | see ep 039 notes |
| Gold about three thousand eight hundred and twenty, up about five percent on the week | 2026-12-04 GOLD 3820.10; week figure from ep 039 notes (27 Nov close) | |
| US 10-year about five point oh two percent | 2026-12-04 US10Y | 5.022 |
| Bitcoin newest value: Saturday snapshot about forty-four thousand | 2026-12-05 BTC (saved 03:44 UTC, a snapshot, not a close) | 43,962.12 |
No reason given for any move (no published source checked for causes).

## 2. Lesson sources
- Efficient market, three forms: Fama, E. (1970), "Efficient Capital Markets: A Review of Theory and Empirical Work", Journal of Finance 25(2), 383-417 (weak, semi-strong, strong form tests). CFA Level I, Equity Investments, "Market Efficiency" (tier 1 syllabus topic). Insider trading illegal: e.g. EU Market Abuse Regulation (EU) No 596/2014 Art. 14; US Securities Exchange Act Rule 10b-5.
- Prices react to earnings surprises within minutes: standard event-study finding (e.g. Patell and Wolfson 1984, J. Financial Economics 13: most of the price response to earnings announcements happens within minutes). The "ten percent next month" example is made up.
- Momentum: Jegadeesh, N. and Titman, S. (1993), "Returns to Buying Winners and Selling Losers", Journal of Finance 48(1): past 3-12 month winners keep outperforming losers over the next 3-12 months. Momentum is relative: in Jegadeesh-Titman Table I the loser portfolio's raw returns are still positive, so losers keep doing worse than winners, not keep falling. Spoken: "kept doing better than other shares for a few more months", "kept doing worse than other shares". Value: taught in ep 040 (TAUGHT row 247).
- Risk vs mistake: Fama and French (1993, 1996) read value as risk (distress); behavioural view: Shiller (e.g. "Irrational Exuberance", 2000), De Bondt and Thaler (1985) overreaction; Lakonishok, Shleifer and Vishny (1994). "Troubled companies that can suffer badly in a recession" = Fama-French distress interpretation.
- Nobel 2013: Eugene F. Fama, Lars Peter Hansen, Robert J. Shiller, "for their empirical analysis of asset prices" (nobelprize.org press release, 14 Oct 2013).
- McLean, R. D. and Pontiff, J. (2016), "Does Academic Research Destroy Stock Return Predictability?", Journal of Finance 71(1), 5-32: 97 predictors; portfolio returns 26% lower out-of-sample and 58% lower post-publication (relative to in-sample returns); difference attributed to investors learning about mispricing; predictability does not fully disappear. CFA Institute digest summary (June 2016) confirms. The extra fall beyond the out-of-sample drop (about 32 points) is what the authors attribute to publication-informed trading; the rest is the same statistical bias as the 26%. Spoken: "Luck explains only part of that drop." Round 2: "A study from twenty sixteen" (authors not spoken, keeps sentence to two numbers). Spoken: "about a quarter less", "more than half less", "did not vanish completely".
- Arithmetic of active management: Sharpe, W. F. (1991), "The Arithmetic of Active Management", Financial Analysts Journal 47(1): before costs the average actively managed dollar earns the market return; after costs it must earn less. (Name not spoken.) Caveat: about the average active dollar, not the average fund; Pedersen (2018), "Sharpening the Arithmetic of Active Management", FAJ 74(1): passive investors also trade, so spoken "should", "usually".
- SPIVA U.S. Mid-Year 2026 (S&P Dow Jones Indices, data as of 30 June 2026), Report 1a, All Large-Cap Funds vs S&P 500, % underperforming: 1y 78.69, 3y 76.63, 5y 89.32, 10y 83.33, 15y 90.49, 20y 92.61. Report 2 survivorship: 36.52% of 690 large-cap funds survived 20 years. Spoken: "about nine in ten over fifteen years", "over twenty years a little higher", "about one fund in three still exists". SPIVA methodology includes funds that merged or liquidated (survivorship-bias-free). Year-end 2025 report similar (15y 89.93, 20y 92.89, survival 34.61).
- Grossman, S. J. and Stiglitz, J. E. (1980), "On the Impossibility of Informationally Efficient Markets", American Economic Review 70(3), 393-408. (Names not spoken.) "Efficiently inefficient" idea also Pedersen (2015) book of that name.
- Small/neglected companies: less analyst coverage, higher trading costs (CFA L1 Market Efficiency: factors affecting efficiency: number of participants, information availability, trading costs).
- fund-manager repo (tier 4): docs/curriculum.md day 65 "Active vs passive, ETFs and fees", interview question "Why should a client pay for active management?" (used as today's interview question).

## 3. Concepts needed for questions (TAUGHT.md grades)
| Question | Concepts | Grade |
|---|---|---|
| Interview (active management) | efficient market (new today FULL), anomalies/publication decay (new FULL), SPIVA evidence + arithmetic (new FULL), active investing (row 42 FULL ep010), index fund/passive (row 41 FULL ep004), out of sample (row 176 FULL ep022, re-explained today) | FULL |
| Q1 earnings news | efficient market, price reacts to surprises (new FULL; example in lesson) | FULL |
| Q2 publication shrink | risk vs mistake test (new FULL today) | FULL |
| Q3 average active fund after costs | arithmetic of active management (new FULL today), fees (expense ratio row FULL ep013) | FULL |
| Q4 survivorship bias | row 109 FULL ep017; cue given in question | FULL with cue |
Teaser: ep 044 = W5 #8 VaR and expected shortfall (STATUS next episodes).
