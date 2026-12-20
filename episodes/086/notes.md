# Ep 086 notes: MM W7 #5 Bid-ask, liquidity, market impact + weekend markets (Sat 19 Dec 2026, slot A)

## Data
- News Lab `market-news-lab/data/prices.csv`, main commit 92e827f (committed 2026-12-18 01:38 UTC = 02:38 Berlin Fri). Re-fetched 19 Dec ~00:25 Berlin; no newer commit.
- Newest full US closes: Thu 17 Dec 2026 (rows saved after the US close). No 17 Dec rows for DAX, SX5E, EEM. 18 Dec rows: BTC, ETH, EURUSD, USDJPY only (early snapshot) → no Friday closes; not used.
- Not quoted: EUR/USD 17 Dec −0.82% vs DXY −0.62% (inconsistent directions; same pattern as earlier weeks). Brent 17 Dec file 87.23 (+1.22%) vs AP "rose 4% to settle at 89.66" → disagree, no oil price given.

| Spoken | Data | Calc |
|---|---|---|
| S&P 500 "jumped about three percent, to about seven thousand two hundred" | SPX 17 Dec 7196.600098, +3.19% (prev 6974.08) | 7196.60/6974.08−1 = +3.19% |
| Nasdaq 100 "more than four percent" | NDX 27406.29, +4.39% | |
| US 10-year "rose about eight basis points, to just under five percent" | US10Y 4.971 vs 4.895 | +7.6 bp |
| Gold "more than two percent, to about three thousand seven hundred and twenty-five" | GOLD 3725.10, +2.37% (vs revised 16 Dec 3638.80) | |
| Week Fri 11 → Thu 17: S&P "about two percent" | 7066.17 → 7196.60 | +1.85% |
| Week: Nasdaq 100 "about four percent" | 26312.85 → 27406.29 | +4.16% |
| Week: gold "almost where it started" | 3743.70 → 3725.10 | −0.50% |
| Last Thursday S&P "fell about three percent" | SPX 10 Dec −2.91% (matches AP, ep 053) | |

## Correction of ep 081 (Fri 18 Dec)
- 16 Dec rows revised between News Lab 9e67f53 and 92e827f: GOLD 3699.70 (−1.03%) → 3638.80 (−2.66%); BRENT 85.83 (+3.2%) → 86.18 (+3.62%).
- Ep 081 said gold Fri→Wed "about one percent" down "to about three thousand seven hundred" (3743.70 → 3699.70 = −1.18%). Revised: 3743.70 → 3638.80 = −2.80% → "nearly three percent, to about three thousand six hundred and forty".
- Ep 081 said Brent Fri→Wed "about one percent" up. Revised: 84.77 → 86.18 = +1.66% → "nearly two percent, not one". Ep 081 also said Wed "about three percent"; revised +3.62% → spoken "about three and a half percent".
- Wednesday 16 Dec tech rebound reason (ep 081: none found): TheStreet, 16 Dec 2026, 6:00 PM EST, "This Time the Rally Holds, as Tech Leads the S&P 500 to Its Best Day in Nearly Three Weeks", https://pro.thestreet.com/market-commentary/this-time-the-rally-holds-as-tech-leads-the-sp-500-to-its-best-day-in-nearly-three-weeks : semiconductors led after Apple announced an 8.5 bn dollar deal with Micron to make memory chips in the US (also cites China's foreign ministry on chip exports; not spoken). Same piece: S&P +1.2% to 6,974, matches the file.

## Thursday reason and ECB (published sources)
- AP, Stan Choe (with Chan Ho-him, Matt Ott), 17 Dec 2026, republished by BNN Bloomberg: https://www.bnnbloomberg.ca/markets/2026/12/17/us-futures-poised-to-extend-rally-after-wall-street-posts-its-best-day-in-weeks/ — "Wall Street rocketed higher Thursday as Nvidia and other stocks tied to the artificial intelligence boom kept rallying." Nvidia +11.9% ("almost twelve percent"). Brent +4% to 89.66. ECB raised rates on Thursday (size not given in that story).
- AP closes: https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-thursday-12172026-139020454 — S&P 500 7,196.60 (+222.52, 3.2%), matches the file.
- ECB size: not verified (web search 19 Dec ~00:45 Berlin found no ECB press release for 17 Dec 2026), so spoken: "I'll leave the number out".
- Why "market makers tend to widen spreads" in big swings: taught ep 076 (TAUGHT row 389); stated as a tendency, not as measured this week ("can't show spreads").

## Lesson claims and sources
| Claim | Source (tier) |
|---|---|
| Three dimensions of liquidity: tightness (cost of turning a position round, the spread), depth (size of order flow needed to move prices a given amount), resiliency (speed at which prices recover from an uninformative shock) | Kyle, A. S. (1985), "Continuous Auctions and Insider Trading", Econometrica 53(6), 1315-1335 (tier 2, academic); also CFA Program L1 "Market Organization and Structure" (liquid market: low bid-ask spread, depth, resiliency) (tier 1 syllabus) |
| Big German share: spread "a few hundredths of a percent"; small share thin book | Made-up round examples labelled "can have"; consistent with Deutsche Börse Xetra Liquidity Measure publications (DAX names typically a few basis points) and ep 032 (SAP). Not spoken as data. |
| Impact depends mainly on order size relative to daily volume; concave ("square-root") rule: cost per share ∝ σ·√(Q/V) → 4x size ≈ 2x cost per share | Almgren, Thum, Hauptmann, Li (2005), "Direct Estimation of Equity Market Impact", Risk (Citigroup US trades, exponent ≈ 0.6); Tóth et al. (2011), "Anomalous price impact and the critical nature of liquidity", Physical Review X 1, 021006; Frazzini, Israel, Moskowitz (2018), "Trading Costs", AQR working paper (real fund trades, concave in size) (tier 2). Formula in notes only. |
| Split orders: trade-off between impact (fast) and price drift/timing risk and information leakage (slow) | Almgren & Chriss (2000), "Optimal execution of portfolio transactions", Journal of Risk 3(2); Perold (1988) "The implementation shortfall", JPM (tier 2); CFA L3 Trade Strategy and Execution (tier 1) |
| Example: 1 m shares, 100,000/day, max 25% participation → 25,000/day → 40 days | Made-up round numbers; calc 1,000,000/25,000 = 40 |
| March 2020: sovereign bond liquidity "deteriorated significantly"; US Treasuries saw the largest impact; normalized bid-ask spreads worsened more than German, UK, Japanese; selling by foreign investors and US domestic mutual funds | Liberty Street Economics (NY Fed), "The Global Dash for Cash in March 2020", July 2022, https://libertystreeteconomics.newyorkfed.org/2022/07/the-global-dash-for-cash-in-march-2020 (tier 1, central bank research) |
| Fed 15 Mar 2020: increase Treasury holdings by at least 500 bn dollars (and MBS at least 200 bn); 23 Mar 2020: purchases "in the amounts needed to support smooth market functioning" | Federal Reserve press releases, 15 Mar 2020 (FOMC statement) and 23 Mar 2020 (tier 1) |
| Woodford Equity Income Fund: daily-dealing UK fund; held unquoted/less liquid shares; NAV peaked just over 10.1 bn pounds May 2017, about 3.6 bn at suspension; Kent County Council asked to redeem its entire holding 31 May 2019; Link suspended dealing 3 Jun 2019; decided 15 Oct 2019 not to reopen, wound up | FCA decision notice to Woodford Investment Management Ltd, 1 Jul 2025, https://www.fca.org.uk/publication/decision-notices/woodford-investment-management-ltd-2025.pdf ; FCA statement https://www.fca.org.uk/news/statements/update-lf-woodford-equity-income-fund (tier 1) |
| FCA: liquidity managed badly (unreasonable liquidity profile, sold more liquid than bought, weak stress testing, ignored Link's warnings); penalty 40 m pounds; referred to the Upper Tribunal, so not final ("was challenging the findings at a tribunal", "as of that notice") | Same decision notice (tier 1). Penalty amount not spoken. |
| Kent's holding: about 237 m pounds (FCA decision notice 2025; CNBC 4 Jun 2019 said about 250 m) | Not spoken. |
| US liquidity rule: open-end funds classify each holding into four buckets by days to convert to cash without significantly changing market value; may not acquire more illiquid investments (cannot be sold in 7 calendar days or less without significantly changing market value) once they exceed 15% of net assets; if over, report to the board and the SEC, no forced sale | SEC Rule 22e-4, adopted Oct 2016 (Release IC-32315), compliance from 2018-2019 (tier 1). "As of this month": no repeal known as of Dec 2026 (2022 swing-pricing proposal not adopted). |
| Hard-to-sell assets demand higher expected return (liquidity premium) | Amihud & Mendelson (1986), taught ep 071 (TAUGHT row 369) |

## Strongest counter-views
- Square-root rule: not universal; impact depends on urgency, market conditions and whether others trade the same way (crowding); some find exponents nearer 0.4-0.7 (Almgren et al. 0.6). Spoken as "a rough rule".
- March 2020: economists disagree whether it was a shock too big for any structure, or a structural limit (dealer balance-sheet constraints after post-2008 rules; Duffie 2020, "Still the World's Safe Haven?", Brookings Hutchins WP 62). Not spoken (length); flagged here.
- Liquidity mismatch: industry argues daily dealing with liquidity tools (swing pricing, notice periods, gates) is workable; regulators (FSB 2017, 2023 recommendations) push for matching. Spoken only as "rules push against it".

## Check 6: concepts needed for questions
| Question | Concepts | TAUGHT grade |
|---|---|---|
| Checkpoint 1, Q1 (narrow spread, thin book) | three sides of liquidity, depth; eating through the book | NEW FULL (this ep); eating through the book FULL row 200 (032), 077 walking the book |
| Checkpoint 2, Q2 (split orders) | market impact; size vs daily volume; fast vs slow trade-off | market impact FULL row 379 (072); trade-off NEW FULL |
| Checkpoint 3, Q3 (Woodford) | liquidity mismatch | NEW FULL |
| Q4 older (spread in big swings) | market maker earns spread, inventory risk; uncertainty → wider spreads | FULL rows 388, 389 (076); one-sentence cue given |
| Interview | liquidity risk (three sides), days to sell, mismatch, stress test | today FULL; stress test FULL row 139 (044) |

## Style checks
Three ideas, everyday pictures (car sale, bathtub and sink, theatre exit), two examples each (round-number examples for 1 and 2; two real cases for 3), checkpoints, recap. No spoken formulas; at most two numbers per sentence (dates and index names excluded). Words: about 1,970 (slightly above 1,900; ~11 min).


## Critic round 1 fixes
- Wednesday reason now gives both causes TheStreet named (Apple-Micron deal; China's foreign ministry on US chip exports).
- SEC Rule 22e-4 15% limit reworded: a limit on buying more illiquid assets once at 15%, report if over (not a forced sale).
