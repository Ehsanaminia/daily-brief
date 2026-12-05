# Ep 039 notes: Sharpe, Sortino, Treynor and M-squared (Sun 6 Dec 2026, slot A, MM W5-5, level 1)

Spoken words (excluding [pause] markers): about 2,005.

Sources for the lesson: CFA Level I Portfolio Management, "Portfolio Risk and Return: Part II" (Sharpe ratio, Treynor ratio, M-squared, Jensen's alpha; all on excess returns) (tier 1); Bodie, Kane, Marcus, Investments, ch. 24 "Portfolio Performance Evaluation" (Sharpe, Treynor, M2, which measure when) (tier 2); fund-manager repo `docs/curriculum.md` lesson 62 "The efficient frontier and the Sharpe ratio", interview question "What does a Sharpe ratio of 0.5 mean?" (used, with "when would you not trust it" added) (tier 4); `docs/plan.md` (game scores risk-adjusted return by Sharpe ratio; context only).

## 1. Markets (News Lab prices.csv, main at commit 4110294, committed 2026-12-05 03:44 UTC = 04:44 Berlin Saturday)
Data status: commit 4110294 replaced the 4 Dec midday snapshot rows (commit 76ee8e8, 11:10 UTC) with full Friday closes for all markets incl. SPX/NDX/EEM/US10Y (saved after the US close). BTC/ETH rows dated 2026-12-05 = Saturday 03:44 UTC snapshot (crypto trades 24/7; spoken as "a snapshot, not a close"). Bitcoin's 4 Dec value unchanged between the two commits (51,177.60).

| Spoken | Data (row) | Calc |
|---|---|---|
| S&P 500 Friday "about one and a half percent" down, "about seven thousand two hundred and ninety-seven" | 2026-12-04,SPX,7297.069824,-1.47 | |
| S&P "ended almost exactly where it started" (Fri to Fri) | 2026-11-27,SPX,7297.490234 | -0.01% |
| "Yesterday ... up about one and a half percent for the week, to Thursday" | ep 035; 2026-12-03,SPX,7405.98 | +1.49% |
| Nasdaq 100 Friday "about two and a half percent" down | 2026-12-04,NDX,26895.386719,-2.59 | |
| DAX "rose a little on Friday", week "almost two percent" | 2026-12-04,DAX,25917.050781,0.40; 2026-11-27,DAX,25441.240234 | +1.87% |
| Euro Stoxx 50 week "almost two percent" | 2026-12-04,SX5E,6201.540039; 2026-11-27,SX5E,6089.200195 | +1.84% |
| US 10-year "about five point oh two", "first change since Wednesday, about five point oh eight" | 2026-12-04,US10Y,5.022; 12-03 5.076; 12-02 5.076 | |
| 10-year week "about nine basis points" | 2026-11-27,US10Y,4.936 | 5.022-4.936 = 0.086 pp = 8.6 bp |
| Gold "about three thousand eight hundred and twenty", week "about five percent" | 2026-12-04,GOLD,3820.100098; 2026-11-27,GOLD,3639.600098 | +4.96% |
| Brent "about ninety-one", week "about four percent" down | 2026-12-04,BRENT,91.440002; 2026-11-27,BRENT,95.440002 | -4.19% |
| Euro "about one point oh eight dollars" | 2026-12-04,EURUSD,1.081315 | |
| Bitcoin Friday "about three percent" down, "about fifty-one thousand" | 2026-12-04,BTC,51177.601562,-3.0 | |
| Bitcoin Saturday early snapshot "about forty-four thousand", "about fourteen percent below Friday" | 2026-12-05,BTC,43962.121094,-14.1 | 43962.12/51177.60-1 = -14.10% |
| Bitcoin "since the Friday before, lost about a quarter" | 2026-11-27,BTC,59866.371094 | 43962.12/59866.37-1 = -26.6% |
| "gold about five percent, American shares about nothing" | above | |

Causes: none given ("I have no published source").

## 2. Real example: Damodaran US annual returns 1928-2025
Source: Damodaran Online, "Historical Returns on Stocks, Bonds and Bills: 1928-2025", https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html (tier 1 data per SOURCES.md). Stocks = "S&P 500 (includes dividends)", bonds = "US T. Bond (10-year)" (same 98 values as ep 035, `../035/frontier_calc.py`), safe rate = "3-month T.Bill" column, saved in `tbill_1928_2025.txt` (read from the HTML table; the direct download is blocked by the network proxy). Critic: spot-check a few T-bill years (e.g. 1981 14.04, 2008 1.40, 2023 5.28? check against the page).

Script: `ratios_calc.py` in this folder. **All ratios are on EXCESS returns (yearly return minus that year's 3-month T-bill return)** (CRITIC check 9). Sharpe = mean excess / sample SD of excess. Sortino = mean excess / downside deviation (root mean square of excess returns below zero, i.e. below the T-bill target, divided by all 98 years). Treynor = mean excess / beta of excess returns on stock excess returns. M2 = Sharpe x SD of stock excess + mean T-bill (return of the portfolio scaled with T-bills/borrowing to the stock market's swing).

| Portfolio (yearly rebalanced) | Mean excess % | SD excess % | Sharpe | Sortino | Beta | Treynor | M2 % (stocks 11.86) |
|---|---|---|---|---|---|---|---|
| 100% stocks | 8.44 | 19.70 | 0.43 | 0.80 | 1.00 | 8.44 | 11.86 |
| 60/40 | 5.63 | 12.34 | 0.46 | 0.87 | 0.61 | 9.27 | 12.40 |
| 0% stocks (all 10-year bonds) | 1.41 | 7.63 | 0.18 | 0.31 | 0.02 | 82.77 | 7.05 |
| 60/40 levered 2x, financed at the T-bill rate | 11.25 | 24.68 | 0.46 | | | | |

Spoken: shares "about eight and a half points a year above bills", swing "about twenty", Sharpe "a little over four tenths"; bonds "less than one and a half points above bills", swing "almost eight", Sharpe "below two tenths"; 60/40 Sharpe "a bit higher than shares alone, close to one half" (0.46); levered mix "kept that same Sharpe ratio" (0.46); Sortino "about eight tenths" shares, "a bit higher" mix (0.87), "about three tenths" bonds; bond beta "almost zero" (0.02), Treynor "about eighty" (82.8); M2: 60/40 "about half a point a year more than shares" (12.40 vs 11.86). Caveat spoken: American history, an estimate, not a promise. Not spoken: US survivorship (one of the best markets of the century; Dimson-Marsh-Staunton); 98 annual observations, so no small-sample issue for the full period.

## 3. Lesson claims and sources
- Sharpe ratio: Sharpe, W. F. (1966), "Mutual Fund Performance", Journal of Business 39(1): 119-138 ("reward-to-variability"); Sharpe (1994), "The Sharpe Ratio", Journal of Portfolio Management 21(1): 49-58 (defined on differential/excess returns). CFA L1: Sharpe = (Rp - Rf)/sigma_p. Script: "computed on excess returns".
- Sharpe ratio = slope of the capital allocation line; best risky portfolio (tangency) maximises it: BKM ch. 6-7; CFA L1 PM Part II. Link to ep 036 (TAUGHT row 220).
- Leverage at the risk-free rate leaves Sharpe unchanged (both excess return and SD scale by the leverage factor): BKM ch. 6 (CAL); our check 2x 60/40: 0.46 = 0.46 (in reality borrowing costs more than the T-bill rate; not spoken).
- Made-up example: 6 points excess / 12 swing = 0.5.
- Weakness 1 (symmetric treatment of gains and losses) and Sortino: Sortino, F. A. and Price, L. N. (1994), "Performance Measurement in a Downside Risk Framework", Journal of Investing 3(3): 59-64; CFA L1/L3 (Sortino ratio = excess over minimum acceptable return / downside deviation). Here target = T-bill. Sortino values on a different scale from Sharpe (denominator uses only below-target returns): stated.
- Weakness 2a, selling rare disasters: Goetzmann, W., Ingersoll, J., Spiegel, M. and Welch, I. (2007), "Portfolio Performance Manipulation and Manipulation-proof Performance Measures", Review of Financial Studies 20(5): 1503-1546 (managers can raise Sharpe ratios without skill by changing the return distribution, e.g. selling out-of-the-money options). "William Goetzmann and three co-authors" = 4 authors.
- Weakness 2b, smoothed prices: Getmansky, M., Lo, A. W. and Makarov, I. (2004), "An Econometric Model of Serial Correlation and Illiquidity in Hedge Fund Returns", Journal of Financial Economics 74(3): 529-609 (smoothing lowers measured volatility and raises Sharpe ratios). Spoken "Andrew Lo and colleagues ... in two thousand and four". Appraisal-based property values: same mechanism (BKM; Geltner on appraisal smoothing, not spoken).
- Treynor ratio: Treynor, J. L. (1965), "How to Rate Management of Investment Funds", Harvard Business Review 43(1): 63-75. Use when the portfolio is part of a well-diversified whole (BKM ch. 24; CFA L1). Near-zero beta makes it meaningless: our data, bond beta 0.02, Treynor 82.8.
- M-squared: Modigliani, F. and Modigliani, L. (1997), "Risk-Adjusted Performance", Journal of Portfolio Management 23(2): 45-54. Leah Modigliani is Franco Modigliani's granddaughter (widely documented; Franco Modigliani Nobel prize in economics 1985, nobelprize.org). Same ranking as Sharpe: BKM ch. 24; CFA L1.
- Which measure when: BKM ch. 24 (Sharpe for the whole portfolio; Treynor/alpha for one of many sub-portfolios); Sortino for asymmetric returns/loss aversion (Sortino and Price 1994).
- "A Sharpe ratio from three years is an estimate with a very wide range": Lo, A. W. (2002), "The Statistics of Sharpe Ratios", Financial Analysts Journal 58(4): 36-52; link to ep 025 t-distribution (row 185). No numeric range given, so check 9 small-sample rule not triggered.
- Older links: specific vs market risk ep 027 (row 191, FULL), CAPM/beta ep 036 (rows 224-226).

## 4. Questions: concepts and TAUGHT grades (CRITIC check 6)
| Question | Concepts needed | Grade |
|---|---|---|
| Interview: Sharpe 0.5 meaning; when not to trust | Sharpe ratio, excess returns (today FULL), short-record uncertainty (row 185 FULL ep025; today), smoothed prices (today FULL), selling rare disasters (today FULL), Sortino (today FULL) | FULL |
| Q1 leverage leaves Sharpe unchanged | Sharpe (today), borrowing at safe rate moves along the line (row 220/222 FULL ep036; today) | FULL |
| Q2 insurance-like strategy high Sharpe | today FULL (mechanism + Goetzmann et al.) | FULL |
| Q3 Treynor with beta near zero | Treynor (today FULL, with bond example), beta (row 157/224 FULL) | FULL |
| Q4 Sharpe vs Treynor on a one-share portfolio (older, cued) | specific risk (row 191 FULL ep027; cue in question), Sharpe total swing (today), Treynor beta only (today) | FULL + cue |
Teaser: ep 040 = W5 #6 Factor models and APT (size, value, APT pricing each force).

## Round-1 critic fixes (applied)
Data-timing wording (crypto still trading); Sortino catch now "about one year in three for shares" (shares trailed bills in 32 of 98 years, mix 28, bonds 42); M2 sentence "the classic mix"; Goetzmann et al. wording "taking on the risk of rare disasters" (NBER w9116 "Sharpening Sharpe Ratios": regular modest profits punctuated by occasional crashes). TAUGHT rows added.
