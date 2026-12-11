# Ep 056 notes (Sat 12 Dec 2026, slot A, MM W6 #3 The investment policy statement (IPS), level 1)

Spoken words (excluding [pause] markers): 1,898 (after critic round 1). Names spoken: none of people (institutions only: Associated Press, Yahoo Finance, CFA Institute, Norway's Ministry of Finance). Style: Ehsan's 6 Dec hard-lesson rule: three ideas, everyday picture + two examples each, three checkpoints, recap.

## 1. Markets (News Lab `market-news-lab/data/prices.csv`, main, newest commit 78d2ae9 "Update prices for 2026-12-11", 2026-12-11 11:41:45 UTC; `git fetch` at about 00:25 Berlin 12 Dec: origin/main still 78d2ae9)
Data status:
- Commit 78d2ae9 replaced the 10 Dec midday snapshot (from 91499d8) with full Thu 10 Dec closes (adds SPX, NDX, EEM, US10Y; revises DAX 25827.47 -> 25605.05, gold 3791.30 -> 3745.80, BTC 47816.74 -> 46876.63, Brent 90.37 -> 90.18 etc.) and added 11 Dec rows for BRENT, BTC, DAX, DXY, ETH, EURUSD, GOLD, SX5E, USDJPY only. Saved 11:41 UTC = European midday, before the US open: a snapshot, not closes. Spoken: "saved around midday, so they are a snapshot, not closes, and I won't use them." No 11 Dec value spoken (incl. Brent -7.2% midday).
- The 10 Dec snapshot values were never used on air (ep 053 used the AP for Thursday US only and no Thursday Europe numbers), so no correction.
- Calculations: `markets_calc.py` in this folder (`python3 -I markets_calc.py /home/user/market-news-lab/data/prices.csv`).

| Spoken | Data row(s) | Calc |
|---|---|---|
| S&P 500 Thu "about three percent", "about seven thousand and fifty"; matches AP | 2026-12-10,SPX,7046.569824,-2.91 | AP (ep 053 notes): "fell 211.50 points, or 2.9%, to 7,046.57": exact match |
| Nasdaq 100 Thu "also fell about three percent" | 2026-12-10,NDX,25980.119141,-3.25 | |
| DAX and Euro Stoxx 50 Thu "each about one and a half percent" | DAX -1.43; SX5E -1.44 | |
| Gold Thu "about one and a half percent", "about three thousand seven hundred and fifty" | 2026-12-10,GOLD,3745.800049,-1.47 | |
| Bitcoin Thu "about seven percent", "about forty-seven thousand" | 2026-12-10,BTC,46876.628906,-7.03 | |
| US 10-year "barely moved, at about four point nine three percent" | 2026-12-10,US10Y,4.929,-0.16 (from 4.937) | -0.8 bp |
| Week Fri 4 -> Thu 10: S&P "about three and a half percent" lower | 7297.07 -> 7046.57 | -3.43% (AP: "down 250.50 points, or 3.4%") |
| Nasdaq 100 week "about the same" | 26895.39 -> 25980.12 | -3.40% |
| DAX week "about one percent" | 25917.05 -> 25605.05 | -1.20% |
| Gold week "about one percent too" | 3783.30 -> 3745.80 | -0.99% |
| Bitcoin "still a few percent higher than last Friday" | 45358.29 -> 46876.63 | +3.35% |
| "its biggest daily fall in about three weeks" (S&P) | daily falls below -2.5% in file: 2026-11-05 -4.36, 2026-11-20 -3.70, 2026-12-10 -2.91; none between 20 Nov and 10 Dec | |
- Not spoken: currencies. Thu 10 Dec DXY +0.97% while EUR/USD +0.24% (euro up vs dollar) and USD/JPY +0.22%: the euro is the largest DXY weight (about 58%), so a near 1% DXY rise with a rising euro looks inconsistent (DXY row may be from a different time). Flagged, not used.
- Causes: none given. Spoken: yesterday's episode (053) gave Yahoo Finance's published reading (see ep 053 notes, Yahoo Finance live blog 10 Dec 2026); "Price data tells us what moved, not why."

## 2. Lesson sources
- **CFA Institute, "Elements of an Investment Policy Statement for Individual Investors"**, May 2010 (tier 1), https://rpc.cfainstitute.org/-/media/documents/article/position-paper/investment-policy-statement-individual-investors.pdf. IPS "serves as a strategic guide to the planning and implementation of an investment program"; elements: scope and purpose, governance, investment/return/risk objectives, risk management; constraints incl. horizon, liquidity, taxes, legal; the IPS "can offer an objective course of action to be followed during periods of market disruption" when emotional or instinctive responses might prompt less prudent actions (spoken as a paraphrase: "an objective course of action in periods of market disruption, when emotions might push people to act less prudently"); review with the investor "no less frequently than annually" (spoken "at least once a year", "suggests").
- **CFA Program curriculum, Portfolio Management, "Basics of Portfolio Planning and Construction"** (refresher reading 2025/2026, tier 1), https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/basics-of-portfolio-planning-and-construction : IPS objectives = return and risk; constraints = liquidity, time horizon, tax, legal and regulatory, unique circumstances (the five spoken).
- **Norway, Ministry of Finance: Management mandate for the Government Pension Fund Global** (unofficial translation, "as of 4 September 2026"; Lovdata Norwegian text authoritative), https://www.regjeringen.no/contentassets/9d68c55c272c41e99f0bf45d24397d8c/gpfg_mandate_updated_translation.pdf : s.1-5 equity benchmark 70%, fixed income 30%; s.2-6 / 2-4(6) expected tracking error "does not exceed 1.25 percentage points"; s.1-6(4) "Rebalancing is triggered when the equity share of the actual benchmark index deviates by more than two percentage points" (checked on the last trading day of each month); equity portfolio 60-80%, fixed income 20-40%, unlisted real estate up to 7%, renewable infrastructure up to 2% (not spoken). Spoken "Its latest version is from September twenty twenty-six. As of then, ...".
- **NBIM, "Management of the GPFG in the light of the coronavirus pandemic"** (submission to the Ministry, 2021), https://www.nbim.no/en/news-and-insights/submissions-to-ministry/2021/management-of-the-government-pension-fund-global-in-the-light-of-the-coronavirus-pandemic/ : equity share fell to 65.8% at end of March 2020; "This triggered a rebalancing, and the equity share was subsequently adjusted gradually back to 70 percent"; "back at 70 percent as early as the end of the second quarter". Spoken: "dropped below sixty-six percent ... by the end of June it was back at seventy. That meant buying shares after the fall."
- "One of the largest funds in the world": NBIM describes the GPFG as one of the world's largest funds (nbim.no "About the fund"); spending rule ("only a small slice each year"): Norway's fiscal rule lets the government spend on average about the expected real return, estimated at 3% of the fund (Meld. St. 7 2025-2026 / regjeringen.no). "Built for future generations": NBIM mission wording ("safeguard and build financial wealth for future generations").
- "Shares swing more but have earned more over long periods": ep 039/035 Damodaran 1928-2025 data (US stocks vs bonds and bills).
- Made-up examples (round numbers, no calculation): couple aged 40, 25-year horizon, can live with a year losing a fifth, no weapons makers; 60/40 falls to 50% shares, rebalance back to 60; two savers with 100,000 euros, 30 years vs one year (flat); client needing half in 18 months.
- Counter-view (not spoken at length, noted for the critic): an IPS can be too rigid, or written generically and ignored (Russell Investments, "Non-profits: 13 elements to writing a great IPS", 2024, stresses it must be specific and reviewed); rebalancing into falling markets can hurt in long trends (momentum). The script frames the IPS as a plan agreed in advance and reviewed at least yearly, not as unchangeable.

## 3. Concepts needed for questions (TAUGHT.md grades)
| Item | Concepts | Grade |
|---|---|---|
| Interview: What goes into an IPS? | IPS objectives and constraints, benchmark, rebalancing, review; decided in advance | new FULL ep 056 (ideas 1-2); benchmark FULL ep 010 (row 101) |
| Q1 two halves | IPS objectives (return, risk) and five constraints | new FULL ep 056 idea 1 |
| Q2 rebalancing 50% vs planned 60% | rebalancing (new FULL ep 056 idea 2: def + mechanism + 60/40 and Norway 2020 examples); fear after a fall = loss aversion / herding (FULL ep 048/049, recapped today) | FULL |
| Q3 two savers 30 years vs 1 year | time horizon and liquidity constraints shape the mix | new FULL ep 056 idea 3 |
| Q4 tracking error (older, with cue) | tracking error FULL ep 017 (row 112); cue in question; Norway 1.25 limit taught today | FULL + cue |
Checkpoints answered in script. Teaser: ep 057 MM W6 #4 Risk tolerance: ability vs willingness (STATUS Next episodes).

As of: mandate values as of 4 Sep 2026 version; market data as of News Lab commit 78d2ae9 (closes to Thu 10 Dec 2026).


## Critic round 1 response (12 Dec)
All 3 FIX accepted and applied (critic's exact text).
- Source added: Perold, A. and Sharpe, W. (1988), Dynamic Strategies for Asset Allocation, Financial Analysts Journal (CFA Institute, tier 1): constant-mix does best in trendless but volatile markets; less downside protection and less upside than buy-and-hold in trending markets. Spoken as "works best in choppy markets, and lags plain holding in long one-way moves".
- Tier 4: Ehsan's fund-manager repo, docs/curriculum.md lesson 76 "The investment policy statement" (Portfolio Management; scenario "Your first client mandate arrives"; interview question "What goes into an investment policy statement?", used word for word in the interview corner).

## Changed lines for round 2
- L1: Welcome back to your Daily Brief. This is episode fifty-six, on Saturday, the twelfth of December. Today is a long Saturday with six episodes. This one has the markets, then the investment policy statement.
- L9: It's the weekend, so markets are closed. Our data comes from the News Lab file, checked just after midnight, Berlin time. Its newest full closes are from Thursday, the tenth of December. The rows dated Friday were saved around midday, so they are a snapshot, not closes, and I won't use them.
- L41: Second example, a real one. Norway's government pension fund, one of the largest funds in the world, gets its plan from Norway's Ministry of Finance, in a public document called the management mandate. Its latest version is from September twenty twenty-six. As of then, the fund's benchmark is seventy percent shares and thirty percent bonds. And it limits how far the fund may wander from that benchmark, a measure called tracking error, to one and a quarter percentage points a year. The plan is public, so anyone can check whether the manager keeps to it.
- L51: The picture: a ship's captain plots the course in harbour, in calm water. In a storm, the crew follows the plotted course.
- L59: Second example, the real one. Norway's mandate has exactly such a rule. If the share of stocks in the benchmark drifts more than two percentage points from seventy, it is brought back. In March twenty twenty, after sharp falls, that share dropped below sixty-six percent. The rule kicked in, and by the end of June it was back at seventy. That meant buying shares after the fall, because the plan said so. Rebalancing is not a sure win. Research in the Financial Analysts Journal found it works best in choppy markets, and lags plain holding in long one-way moves. Its job is keeping the risk the client chose.
