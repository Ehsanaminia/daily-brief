# Ep 035 notes: The efficient frontier (Sat 5 Dec 2026, slot A, MM W5-3, level 1)

Spoken words (excluding [pause] markers): 1,892.

Sources for the lesson: CFA Level I Portfolio Management, "Portfolio Risk and Return: Part I" (efficient frontier, minimum-variance portfolio, two-asset portfolio risk) (tier 1); Bodie, Kane, Marcus, Investments, ch. 7 "Optimal Risky Portfolios" (tier 2); Markowitz, H. (1952), "Portfolio Selection", Journal of Finance 7(1), 77-91; Nobel prize 1990 press release https://www.nobelprize.org/prizes/economic-sciences/1990/press-release/ (Markowitz, Miller, Sharpe; Markowitz "for having developed the theory of portfolio choice"); fund-manager repo `docs/curriculum.md` (origin/main) lesson 61 "Modern portfolio theory" (interview q. "Why does adding a risky asset sometimes lower portfolio risk?", used as the idea behind Q1 and the minimum-variance point) and lesson 62 "The efficient frontier and the Sharpe ratio" (Sharpe ratio deliberately left for later episodes) (tier 4); `docs/plan.md` Portfolio Builder (shows the efficient frontier) (tier 4, context only).

## 1. Markets (News Lab prices.csv at commit 76ee8e8, copy /tmp/prices.csv; 4,053 lines)
Data status: newest full closes = Thu 2026-12-03 (rows committed 3 Dec 21:42 UTC after the US close, revised 4 Dec). Rows dated 2026-12-04 were saved 11:10 UTC (about noon Berlin), before European and US closes; no SPX/NDX/EEM/US10Y rows for 4 Dec. Script: "Friday's closes are not in our data yet"; Friday numbers not used.

| Spoken | Data (row) | Calc |
|---|---|---|
| Brent Thu close "about ninety-three", not "about ninety" | 2026-12-03,BRENT,92.940002,-2.51 | ep 030 said about 90 / -5.49% (pre-revision row) |
| Brent week "about two and a half percent, not five and a half" | 2026-11-27,BRENT,95.440002 | 92.94/95.44-1 = -2.62% |
| "Most of that still came on Thursday" | Thu change -2.51% | implied Wed close 95.33, Fri->Wed -0.11% |
| Bitcoin Thu "about fifty-two thousand eight hundred" | 2026-12-03,BTC,52760.890625,-10.37 | ep 030: about 53,600 |
| Bitcoin week "about twelve percent", Thu "about ten" | 2026-11-27,BTC,59866.371094 | -11.87%; Thu -10.37% |
| Gold Thu "about three thousand seven hundred and seventy", week "about three and a half" | 2026-12-03,GOLD,3770.899902; 2026-11-27,GOLD,3639.600098 | +3.61% (ep 030: about 3,763, "almost three and a half") |
| Euro "about one point oh eight", week "about one percent", vs ep 030 "almost one and a half" | 2026-12-03,EURUSD,1.08441; 2026-11-27,EURUSD,1.097213 | -1.17% |
| S&P 500 week "about one and a half", "about seven thousand four hundred and six" | 2026-12-03,SPX,7405.97998; 2026-11-27,SPX,7297.490234 | +1.49% (unchanged) |
| US 10-year "still exactly unchanged on Thursday" | 2026-12-03,US10Y,5.076,0.0; 2026-12-02,US10Y,5.076 | flagged in ep 030, still so |
| "shares, gold and the dollar all rose together" this week | SPX +1.49%, GOLD +3.61%, DXY 104.01 -> 105.04 = +0.99% | |

Causes: none given ("I have no published source"). Correction is required by PROJECT.md (corrections go into the next episode). Link to look-ahead bias / point-in-time data: TAUGHT row 178 (ep 022).

## 2. Real example: US stocks and bonds, 1928 to 2025 (Damodaran)
Source: Damodaran Online, "Historical Returns on Stocks, Bonds and Bills: 1928-2025", https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html (page updated 5 Jan 2026; tier 1 data per SOURCES.md). Columns used: "S&P 500 (includes dividends)" and "US T. Bond (10-year)" annual returns, 98 years. Cross-check: 1928-2018 values identical on the older page https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSPX.html. (The .xls download was blocked by the network proxy; values were read from the HTML table. The critic should re-check a few years, e.g. 2022: stocks -18.04%, bonds -17.83%; 2008: -36.55%, +20.10%.)

Method (own script, `frontier_calc.py` in this folder): yearly portfolio return = w x stock + (1-w) x bond, i.e. rebalanced to fixed weights every year; arithmetic mean and sample standard deviation (n-1) of the yearly portfolio returns. All returns are **raw nominal total returns** (not excess over a safe rate, not inflation-adjusted). No named performance statistic (alpha, Sharpe, beta) is used, so CRITIC check 9 is satisfied; "expected return" in the script = estimated arithmetic average.

| Stock weight | Average % | SD % | Geometric % | Worst year % |
|---|---|---|---|---|
| 100 | 11.86 | 19.40 | 10.02 | -43.84 (1931) |
| 80 | 10.45 | 15.63 | 9.27 | -35.58 |
| 60 | 9.04 | 12.12 | 8.34 | -27.33 |
| 40 | 7.64 | 9.17 | 7.24 | -19.07 |
| 20 | 6.23 | 7.48 | 5.97 | -17.87 |
| 10 | 5.53 | 7.41 | 5.27 | -17.85 |
| 0 | 4.82 | 7.90 | 4.53 | -17.83 (2022) |
Correlation stocks/bonds 1928-2025: 0.018 ("close to zero"). Minimum-variance weight (1% grid): 14% stocks, SD 7.36% ("about a seventh in shares").

Spoken: shares "about twelve" avg, "about nineteen" swing; bonds "about five", "about eight"; 20/80 "about six", "about seven and a half", "more than all bonds", "a little less than all bonds" (7.48 vs 7.90); 60/40 "about nine", "about twelve". "Next to the all-bond dot sits a mix with a little in shares, with less risk and more return": 10/90 and 20/80 both have lower SD and higher mean than 0/100.

Sub-periods (sensitivity, spoken): 1928-1975 (48 yrs): minimum-variance weight 4% stocks ("almost no shares"); 1976-2025 (50 yrs): 28% ("more than a quarter"). Also (not spoken) 2000-2025: correlation -0.37, min-var 26%.

Caveats (spoken): US data, history, an estimate of the future, not a promise. Not spoken: survivorship of the US market (one of the best performing markets of the century; Dimson-Marsh-Staunton), 10-year bond return in Damodaran's file is computed from yields (his method note), not an investable fund; the result does not survive every period (1928-1975 shows almost all bonds as calmest).

Note on the stats for small samples: no confidence range is given in the script; sub-period estimates (48-50 observations) are shown only to make the point that the answer moves.

## 3. Lesson claims and sources
- Risk-return map, two-asset curve, bend from correlation below one, straight line at correlation +1, minimum-variance portfolio, inefficient portfolios below the frontier, efficient frontier = upper part from the minimum-variance point; with many assets a region bounded by the frontier ("umbrella"/bullet shape): CFA L1 PM Portfolio Risk and Return I; BKM ch. 7. Diversification mechanism: ep 027 (TAUGHT row 190).
- Markowitz 1952 "Portfolio Selection", Journal of Finance 7(1): 77-91. Nobel 1990 shared with Merton Miller and William Sharpe (nobelprize.org press release above).
- "Which point suits whom depends on the client" was cut for length; not spoken.
- Correlations rise in sell-offs: ep 014 (Longin and Solnik 2001), TAUGHT row 136. Higher correlation = less bend: follows from the two-asset variance formula (below).
- Rates up: bond prices fall today, higher yield = higher expected return from here (see-saw, row 32; risk premium through price, row 187). Frontier's bond end moves up: BKM ch. 7 (inputs drive the frontier). Mechanism only, no numbers.
- Currency: euro investor in US shares also carries the dollar's swings (row 103, ep 010 FULL). One sentence.
- Michaud, R. O. (1989), "The Markowitz Optimization Enigma: Is 'Optimized' Optimal?", Financial Analysts Journal 45(1): 31-42, DOI 10.2469/faj.v45.n1.31. Summary page: https://rpc.cfainstitute.org/research/financial-analysts-journal/1989/the-markowitz-optimization-enigma-is-optimized-optimal . Quote used: "The major problem with MV optimization is its tendency to maximize the effects of errors in the input assumptions." Also: unconstrained MV optimisation "can yield results that are inferior to those of simple equal weighting schemes"; and the counter-view (spoken): MV optimisation "is superior to many ad hoc techniques in terms of integration of portfolio objectives" with client constraints, enhanced by input adjustment and constraints. The phrase "error maximisers" is the widely used summary of Michaud's argument (spoken as "often summed up as"), not presented as a direct quote of the summary page.
- Mechanism "optimiser favours assets whose estimates came out too good by luck": Michaud 1989 (same paper; overweights assets with large estimated returns, small variances, negative correlations, which are often the ones with the largest estimation errors).
- DeMiguel, V., Garlappi, L. and Uppal, R. (2009), "Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?", Review of Financial Studies 22(5): 1915-1953. Abstract: https://ideas.repec.org/a/oup/rfinst/v22y2009i5p1915-1953.html . 14 models, seven empirical datasets; "none is consistently better than the 1/N rule in terms of Sharpe ratio, certainty-equivalent return, or turnover"; gains from optimal diversification offset by estimation error; estimated window needed to beat 1/N "around 3000 months for a portfolio with 25 assets" (= 250 years; about 6,000 months for 50 assets). Script: "on return for the risk taken, or on how much trading they needed" = Sharpe ratio / certainty-equivalent and turnover. **Check 9:** the paper's Sharpe ratio is computed on **excess returns** (over the T-bill rate); the script does not name the Sharpe ratio. Check 9 (single cause): the paper's conclusion is that estimation error offsets the gains, plus the long window needed; both reflected.
- Overfitting link: ep 022, row 175. Betas are estimates: ep 018, row 157. Sample error: ep 015, rows 141-142.
- Constraints (cap on one asset) stop concentration in assets with over-estimated returns: Michaud 1989 (constraints as practical fix); also Jagannathan and Ma (2003), "Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps", Journal of Finance 58(4) (not spoken).
- Counter-view named (check 4): Michaud himself defends careful use; later fixes (Black-Litterman, resampling) are taught in W52 (not named here).

## 4. Formulas (notes only, not spoken)
Two assets: E[Rp] = w E[R1] + (1-w) E[R2]; σp² = w²σ1² + (1-w)²σ2² + 2w(1-w)ρσ1σ2. ρ = +1: σp = wσ1 + (1-w)σ2 (straight line). ρ < 1: σp below the line (bend). Minimum-variance weight in asset 1: w* = (σ2² - ρσ1σ2)/(σ1² + σ2² - 2ρσ1σ2). With the 1928-2025 inputs (σs 19.40, σb 7.90, ρ 0.018): w* = (62.41 - 2.76)/(376.4 + 62.41 - 5.52) = 59.65/433.3 = 13.8% stocks, consistent with the grid result 14%.

## 5. Questions: concepts needed (TAUGHT.md grades)
Last 4 episodes = 031-034 (review window).

| Question | Concepts needed | Grade and row | Result |
|---|---|---|---|
| Q1 Why does the line of mixes bend, what deepens it? | diversification math (row 190, FULL ep 027; re-explained in recap and lesson today); correlation (row 134, FULL ep 014; re-explained: "If the two assets moved in perfect step, a correlation of plus one"); mix curve bends (this episode, FULL, row 211 proposed) | PASS |
| Q2 Why is a portfolio below the top edge inefficient? | inefficient portfolio, efficient frontier, expected return, risk-return map (this episode, FULL, rows 209, 210, 213, 214 proposed); volatility (row 116 FULL, re-explained in lesson) | PASS |
| Q3 Correlations rise in a sell-off: effect on the frontier? | correlation (row 134 FULL; cue in the question "how closely two assets move together"); correlations rise in crises (row 136 FULL ep 014; stated in the question itself and re-explained in lesson); what moves the frontier: correlation effect (this episode, FULL, row 215) | PASS |
| Q4 (older term) Optimiser vs overfitted rule | overfitting (row 175 FULL ep 022; one-sentence cue in the question); out of sample (row 176 FULL ep 022; used in ep 033 mock interview model answer "test out of sample", within last 4 eps; also used in lesson); optimiser as error maximiser (this episode, FULL, row 216) | PASS |
| Interview: efficient frontier, why not hold the optimiser's answer | expected return, volatility (116), correlation (134), diversification (190), efficient frontier (this ep FULL), estimates carry error (rows 141/142 FULL ep 015; 157 FULL ep 018; re-explained in lesson), optimiser error maximiser (this ep FULL), sensitivity check (this ep FULL, row 217), limits on each asset (this ep FULL, row 219), out of sample (row 176, reviewed ep 033) | PASS |
- Not used in any question: Sharpe ratio (row 125 MENTIONED), CAPM (row 140 MENTIONED), capital market line, tangency portfolio, stress test (row 139 LIGHT).
- Teaser: ep 036 (slot B, MM W5 #4) per BRIEF and STATUS.md: "the capital asset pricing model: add a safe asset, everyone's best risky mix becomes the market, and only market risk, measured by beta, earns a reward." Spoken nearly word for word. Lesson ends with the required line "Today we used only risky assets. Add a safe asset and the picture changes: that is the next episode."

## 6. Rules
No advice on what to buy (the 20/80 result is framed as history and an estimate, "nobody should want all bonds, if these estimates were true"). No personal data. Ends "Educational, not financial advice." Numbers spoken in words; at most two numbers per sentence (episode numbers and the index name "S and P 500" not counted, as in earlier episodes).

## Ledger
Proposed rows 209-219, glossary lines and interview-bank entry: /tmp/run/ledger_035.md. Reviewed today (no upgrade): rows 116, 134, 136, 175, 176, 178, 190, 32, 103.

## Critic round 1 fixes (applied by the lead)
- Data timing: the 3 Dec rows were committed 21:42 UTC, after the US share close (21:00 UTC) but while Brent, COMEX gold, EUR/USD and Bitcoin were still trading; only those rows (plus ETH, USDJPY, DXY rounding, NDX rounding) changed in commit 76ee8e8; the SPX row did not.
- Section 5 correction: "out of sample" (TAUGHT row 176, ep 022) was NOT reviewed in eps 031-034; it is now re-explained in the lesson ("data the methods had not seen when they were built, as in episode twenty-two") before Q4 and the interview use it.
- Rebalancing now defined in the script (reset to the same split each year). Cap example added ("no single asset more than a quarter"), so row 219 has definition, mechanism and example. Sell-off correlation claim narrowed to risky assets (2008 in Damodaran's data: shares -36.55%, 10-year bonds +20.10%).
