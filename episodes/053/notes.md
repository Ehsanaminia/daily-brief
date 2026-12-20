# Ep 053 notes (Fri 11 Dec 2026, slot A, Friday week in review; one-off 3-episode Friday, Ehsan 10 Dec)

Override (STATUS.md "Next episodes", Ehsan 10 Dec): only A, B, C today; D mock interview and E spaced review move to Sat 12 Dec. A = markets news + week in review, headlines each from a named published source actually read, "in plain English" up to 3 jargon words, short sprint if time allows.

## 1. Markets (News Lab `market-news-lab/data/prices.csv`, main)
Re-fetched with `git fetch` at 00:18 and again before push. origin/main = 91499d8 "Update prices for 2026-12-10", committed **2026-12-10 10:39:18 UTC**.
Data status:
- Commit 91499d8 (10 Dec 10:39 UTC) replaced the 9 Dec morning snapshot with full Wed 9 Dec closes (adds SPX, NDX, DAX, SX5E, EEM, US10Y; revises BRENT 88.10 -> 89.70, GOLD 3777.0 -> 3801.80, BTC 47,605 -> 50,420, EURUSD, DXY, USDJPY) and revised 8 Dec BTC/ETH slightly.
- Rows dated 10 Dec were saved at 10:39 UTC (11:39 Berlin), during the European trading day: a snapshot, not closes (no US rows). Not used ("saved in the middle of the European trading day ... I won't use them").
- Newest closes: Wed 9 Dec. The 22:30 UTC Thu 10 Dec price run had not committed by 00:18 Berlin.
- Calculations: `markets_calc.py` in this folder (`python3 -I markets_calc.py /home/user/market-news-lab/data/prices.csv`).

| Spoken | Data rows | Calc |
|---|---|---|
| S&P 500 "about half a percent" down, "about seven thousand two hundred and sixty" | 2026-12-04 SPX 7297.069824; 2026-12-09 SPX 7258.069824 | -0.53% |
| Nasdaq 100 "almost exactly where it started" | NDX 26895.390625 -> 26852.439453 | -0.16% |
| "Monday was the weak day, and Tuesday and Wednesday won some of it back" | SPX 12-07 -1.02, 12-08 +0.48, 12-09 +0.01; NDX -1.64, +0.90, +0.60 | |
| DAX and Euro Stoxx 50 "both a fraction higher by Wednesday" | DAX 25917.050781 -> 25975.259766 (+0.22%); SX5E 6201.540039 -> 6210.299805 (+0.14%) | |
| US 10-year "about five point zero two" -> "about four point nine four"; "between eight and nine basis points" | US10Y 5.022 -> 4.937 | -0.085 points = 8.5 bp |
| Gold "about half a percent", "about three thousand eight hundred dollars an ounce" | GOLD 3783.300049 -> 3801.800049 | +0.49% |
| Brent "about two percent" down, "about ninety dollars a barrel" | BRENT 91.629997 -> 89.699997 | -2.11% |
| Euro "about half a cent" up | EURUSD 1.081315 -> 1.086602 | +0.0053 |
| Bitcoin "about eleven percent", "about fifty thousand dollars" | BTC 45358.289062 -> 50420.128906 | +11.16% |
| Bitcoin "about fourteen percent on Friday alone" | 2026-12-04 BTC change_pct -14.03 | |
| Wed: "S and P 500 closed Wednesday almost unchanged" | 2026-12-09 SPX +0.01% | |
| Wed: ten-year yield fell on the Fed day | US10Y 12-08 5.004 -> 12-09 4.937 | |

Thursday 10 Dec (named source, not our file): Associated Press, "How major US stock indexes fared Thursday 12/10/2026", on Yahoo Finance (finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-214633896.html, Thu 10 Dec 2026 1:46 PM PST, read 11 Dec): "The S&P 500 fell 211.50 points, or 2.9%, to 7,046.57." Dow "fell 1,586.58 points, or 3.1%, to 49,148.59." Nasdaq composite "fell 729.04 points, or 3%, to 23,334.34." Week: "The S&P 500 is down 250.50 points, or 3.4%." Spoken: "about three percent ... to about seven thousand and fifty", Dow and Nasdaq composite "about three percent too", week "nearly three and a half percent". Cross-check: AP's Wed close implied 7046.57 + 211.50 = 7258.07 = our file's 12-09 SPX close (exact match). AP's week base 7046.57 + 250.50 = 7297.07 = our file's 12-04 close (match).

## 2. Headlines (each read at the source named on air)
1. **Jobs report (Fri 4 Dec):** Saxo Bank, "Market Quick Take: markets begin week on the defensive, 7 December 2026" (home.saxo/content/articles/macro/market-quick-take--markets-begin-week-on-the-defensive--7-december-2026-07122026): "US nonfarm payrolls fell by 6,000 in November"; markets had expected a gain; unemployment edged down to 4.0% as the labour force shrank; "US Treasury yields fell Friday on the jobs data". Same note: "Markets still fully price a 25bp Fed hike on Wednesday".
2. **Nvidia:** Saxo (same note): Nvidia filed notice that its 10-Q will be late, citing material weaknesses in internal controls. Reuters, republished by Kitco, 8 Dec 2026 10:07 ET ("S&P 500, Nasdaq edge higher as hyperscalers lead recovery ahead of Fed meeting", kitco.com/news/off-the-wire/2026-12-08/...): Nvidia "had fallen more than 16% over the previous four sessions"; filing due Wednesday. Yahoo Finance live blog Thu 10 Dec (https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-10-dow-sp-500-nasdaq-cpi-report-jensen-huang-135446470.html): "The chipmaker's delayed 10-Q listed the loss of Jensen Huang as CEO among its risk factors" -> spoken "the delayed report was now out". Internal controls = a company's own checks on how it records its numbers (plain gloss; US SOX definition: processes giving reasonable assurance on reliability of financial reporting).
3. **Fed (Wed 9 Dec):** J.P. Morgan Wealth Management, Sergei Klebnikov, 9 Dec 2026, "Fed Raises Rates 25 Basis Points at December Meeting, Projects Two or More Hikes in 2027" (chase.com/personal/investments/learning-and-insights/article/december-2026-federal-reserve-raises-rates-25-basis-points): range 4.00%-4.25%; vote 12-0; second hike of 2026 after September (October hold); statement "Inflation remains elevated"; 2027 median 4.6% up from 4.1% in September, implying two more quarter-point hikes; "Stocks in the S&P 500, Nasdaq and Dow each fell nearly 1% after the decision." September projections (CBS News, 17 Sep 2026, cbsnews.com/news/fed-rate-hike-warsh-trump-inflation/): one more hike in 2026, none in 2027 -> "more than they expected in September". Close almost unchanged: our file (SPX +0.01%).
4. **CPI (Thu 10 Dec):** CBS News MoneyWatch, Mary Cunningham, updated 10 Dec 2026 12:01 EST (cbsnews.com/news/cpi-report-inflation-november-2026/): headline CPI +3.7% y/y, in line with FactSet consensus; -0.1% m/m; gasoline fell almost 9% from October, biggest contributor; core +2.9% y/y. Yahoo Finance (same live blog): core +0.2% m/m -> "core inflation was still rising".
5. **Thursday's fall:** Yahoo Finance live blog (Grace O'Donnell, Ines Ferré, David Hollerith, updated 10 Dec 2026 1:03 PM PST): "US stocks tanked on Thursday as investors weighed sticky inflation and the latest jitters surrounding the artificial intelligence boom"; "worries about higher financing costs and a stalling AI trade sparked a broad sell-off"; data-centre projects paused over financing costs (Nscale, Rowan Digital). Spoken as "their published reading of the day", with "Price data tells us what moved, not why." (CRITIC check 3: cause attributed to a published source; check 9: several reasons given, not one.)
Not spoken (checked, left out): Tesla-SpaceX talks ended (Reuters/Kitco 8 Dec); Benzinga opinion piece (unedited contributor, not used as a source); Bitcoin below 42,000 on Fri (Saxo) — not needed.

## 3. What to notice / chain (concepts, TAUGHT.md)
- Nearly efficient market, surprises move prices: rows 258, 262 (ep 043 FULL).
- Security market line, safe rate up -> prices down, far-future profits hit hardest: row 225 (ep 036 FULL); ep 050 primer (shares link).
- See-saw: row 32 FULL. Basis point: row 49 FULL ep023.
- Currency effect for a euro investor: row 103 FULL (ep 010).
- "Higher American rates can also make the dollar more attractive to savers": tendency only (cf. row 288 LIGHT, Bund -> euro); not quizzed.
- Short vs long rates not always together: observation from our file (Fed hike day, 10-year fell); no cause given.

## 4. In plain English (jargon minute; LIGHT, not quizzed)
- Rate hike: central bank raises its key short-term rate, "the rate that pulls all the others along" (TAUGHT row 64 wording). Example: banks reprice credit cards, new loans and savings rates (monetary policy transmission: the policy rate passes through to other short-term rates; CFA L1 Economics, "Monetary and Fiscal Policy"). Spoken as a tendency ("soon").
- Dot plot: each FOMC participant's projection of the appropriate federal funds rate at the end of each of the next few years, shown as dots (Federal Reserve, Summary of Economic Projections). Family-budget picture: our analogy.
- Core inflation: CPI excluding food and energy (BLS; CBS above). November example from section 2.

## 5. Sprint (CRITIC check 6: concepts and grades)
| Word | TAUGHT.md | Grade |
|---|---|---|
| Loss aversion | row 272 (ep 048) | FULL |
| Disposition effect | row 274 (ep 048) | FULL |
| Overconfidence (+ trading costs) | rows 275, 276 (ep 048) | FULL |
| Herding | row 279 (ep 049) | FULL |
| Anchoring | row 280 (ep 049) | FULL |
| Mental accounting | row 281 (ep 049) | FULL |
| Primary source (+ revisions) | row 283 (ep 050); row 48 | FULL |
| Efficient market | row 258 (ep 043) | FULL |
| Expected shortfall (vs VaR) | rows 263, 126 (ep 044) | FULL |
| Synergy | row 268 (ep 045) | FULL |
| Dilution | row 269 (ep 045) | FULL |
All taught within the last week (eps 043 to 050); answers are given straight after each pause. Critic round 1: disposition effect, expected shortfall, synergy and dilution were not reviewed in eps 049-052, so each now has a one-sentence cue.
Recap: herding, anchoring (ep 049), primary source (ep 050). Teaser: ep 054 Myth vs Math report, ep 055 OD-03 Terminals (STATUS next episodes).

## 6. "As of"
Market data as of News Lab commit 91499d8 (10 Dec 2026 10:39 UTC), closes to Wed 9 Dec; Thursday from AP 10 Dec. Fed range as of 9 Dec 2026 decision. CPI for November 2026, published 10 Dec 2026.
