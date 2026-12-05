# CRITIC REPORT, ep 039 (force 2, round 1, 5 Dec 2026)

Inputs: script.txt, notes.md, ratios_calc.py, tbill_1928_2025.txt; /tmp/w/prices.csv (main 4110294); ../035/frontier_calc.py (S, B). My own independent script: /tmp/crit039/calc.py. It parses the lists itself, uses its own mean, SD, covariance and downside code, and does not call ratios_calc.py.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Our file was updated early on Saturday morning, after every market had closed" | The commit was at 03:44 UTC on Saturday. Bitcoin and ETH never close, and the script itself says so two paragraphs later ("Bitcoin trades all weekend"). The claim is self-contradicting. (check 1/8) | FIX | "Our file was updated early on Saturday morning, after the week's trading had ended for everything except crypto, and it replaced the Friday rows that were saved at noon." |
| 2 | S&P 500 Friday about -1.5%, to about 7,297 | 2026-12-04 SPX 7297.07, -1.47 | PASS | |
| 3 | S&P Friday to Friday "almost exactly where it started"; "to Thursday ... up about one and a half percent" | 7297.07 / 7297.49 = -0.01%. 7405.98 / 7297.49 = +1.49%. Ep 035 (5 Dec, slot A) said "rose about one and a half percent" and "Friday's closes are not in our data yet", so "yesterday" is correct. | PASS | |
| 4 | Nasdaq 100 about -2.5% | -2.59 (rounds to 2.6; "about two and a half" is acceptable at half-point rounding) | PASS | |
| 5 | DAX up a little Friday, almost +2% on the week; Euro Stoxx 50 almost +2% | DAX +0.40; 25917.05 / 25441.24 = +1.87%. SX5E 6201.54 / 6089.20 = +1.84% | PASS | |
| 6 | 10-year about 5.02; first change since Wednesday, about 5.08; week about +9 bp | 5.022; 12-02 and 12-03 both 5.076; 5.022 - 4.936 = 8.6 bp | PASS | |
| 7 | Gold about 3,820, about +5% on the week; Brent about 91, about -4%; EUR about 1.08 | 3820.10, +4.96%; 91.44, -4.19%; 1.0813 | PASS | |
| 8 | Bitcoin Friday about -3% to about 51,000; Saturday snapshot about 44,000, about -14%; "since the Friday before, about a quarter" | 51177.60, -3.0; 43962.12, -14.10%; vs 59866.37 = -26.6%. "A quarter" is slightly generous, see not-proven list | PASS | |
| 9 | "I have no published source" for causes | No causes given (check 3) | PASS | |
| 10 | Damodaran T-bill series | WebFetch of histretSP.html, 15 years spot-checked (1928 3.08, 1933 0.96, 1941 0.13, 1950 1.20, 1965 3.95, 1981 14.04, 1990 7.75, 2000 6.00, 2008 1.40, 2009 0.15, 2020 0.36, 2022 2.09, 2023 5.28, 2024 5.18, 2025 4.21). All 15 match the file. S&P 2008 -36.55 and 2025 17.78 match ep 035. | PASS | |
| 11 | Shares: excess about 8.5, swing about 20, Sharpe a little over 0.4; 98 years | Own calc: 8.44, 19.70, 0.428, n = 98 | PASS | |
| 12 | Bonds: excess < 1.5, swing almost 8, Sharpe < 0.2 | 1.41, 7.63, 0.184 | PASS | |
| 13 | 60/40: Sharpe a bit higher than shares, close to one half; "mixing cut the swing more than it cut the reward" | 0.456. Reward falls by 33% (8.44 to 5.63) and swing falls by 37% (19.70 to 12.34), so the statement is true | PASS | |
| 14 | 2x 60/40 financed at the bill rate keeps the same Sharpe | 0.456 = 0.456 | PASS | |
| 15 | Sortino about 0.8 shares, a bit higher for the mix, about 0.3 bonds | 0.804, 0.872, 0.315. Target downside deviation is divided by all 98 years, which is the standard Sortino and Price convention | PASS | |
| 16 | "The catch: losing years are rare, so it rests on fewer data points" | False for this data. Shares lost to bills in 32 of 98 years, the mix in 28 and bonds in 42. That is about one year in three, not rare. (check 1/2) | FIX | "The catch: only the years below the target feed its measure of risk, about one year in three for shares, so it rests on fewer data points, and it is noisier." |
| 17 | Bond beta almost zero; Treynor about 80 | Beta 0.017, Treynor 82.77 | PASS | |
| 18 | M-squared: the 60/40 scaled to the swing of shares earns about half a point a year more | 12.40 vs 11.86, a gap of 0.54 | PASS (number) | See #19 |
| 19 | "In Damodaran's data, the sixty-forty mix, scaled up to swing like shares, would have earned about half a point a year more than shares." | Counting "sixty-forty" as two numbers puts three in one sentence (check 7). It is borderline, but the fix costs nothing, because the script already calls it "the classic mix". | FIX | "In Damodaran's data, the classic mix, scaled up to swing like shares, would have earned about half a point a year more than shares." |
| 20 | Goetzmann "showed that a manager can raise a Sharpe ratio this way, by trading away the rare disasters for steady small gains, without any skill" | The paper is real: Goetzmann, Ingersoll, Spiegel, Welch, RFS 2007, four authors. Its NBER version w9116 says high Sharpe ratios come from "regular modest profits punctuated by occasional crashes". The script's wording says the opposite. "Trading away the rare disasters" means getting rid of them, but the manager actually takes the disaster risk on. (check 1/8) | FIX | "In two thousand and seven, William Goetzmann and three co-authors showed that a manager can raise a Sharpe ratio this way, by taking on the risk of rare disasters in return for steady small gains, without any skill." |
| 21 | Sharpe 1966; Treynor 1965; Sortino; Modigliani and Modigliani 1997, granddaughter Leah, Franco a Nobel winner | Sharpe, J. Business 39(1) 1966. Treynor, HBR 43(1) 1965. Sortino and Price, J. Investing 1994. Modigliani and Modigliani, JPM Winter 1997, 45-54. Wikipedia "Modigliani risk-adjusted performance" confirms the granddaughter claim. Nobel 1985. | PASS | |
| 22 | Andrew Lo and colleagues, hedge funds, 2004, smoothing lowers measured swing | Getmansky, Lo, Makarov, JFE 74(3) 2004. The paper names illiquidity and performance smoothing. The script states the mechanism (slow-moving reported values), not a single cause, so check 9 passes. | PASS | |
| 23 | Sharpe = slope of the line from the safe rate; best risky mix has the highest Sharpe; borrowing at the safe rate leaves it unchanged | BKM ch. 6-7, 24; CFA L1 PM II | PASS | |
| 24 | Treynor uses beta because specific risk washes out in a diversified whole; Treynor for one piece, Sharpe for the whole | BKM ch. 24 | PASS | |
| 25 | M-squared: scale with borrowing or cash to the market's swing, compare returns, same order as Sharpe | Modigliani and Modigliani 1997; BKM ch. 24 | PASS | |
| 26 | Check 9: raw vs excess | The script says "computed on excess returns" and notes.md says the same for all four ratios. Jensen's alpha in the recap is on excess returns (row 226). | PASS | |
| 27 | Check 9: small samples | "A Sharpe ratio from three years is an estimate with a very wide range". No range is given, and wider for small samples is the right direction. For scale, the SE is about 0.6 with 3 annual points (Lo 2002), so "very wide" is fair. | PASS | |
| 28 | Check 4: counter-view | Limitations are covered fairly: symmetry, rare disasters, smoothing, Treynor's trap, short samples. US-only history and survivorship (Dimson, Marsh, Staunton) are only in notes; "American history, an estimate, not a promise" is adequate. | PASS | |
| 29 | Check 7: formulas and arithmetic | No spoken formula. The 6 / 12 = one half example gives inputs and result, not steps. Other sentences have at most two numbers, apart from #19. | PASS (after #19) | |
| 30 | Recap and teaser | Ep 036 is the last main course, and row 220 promised "Sunday's name". Ep 040 meta covers factor models and APT, with size and value. | PASS | |
| 31 | Check 10 | No buy advice, no personal data, ends with "Educational, not financial advice." | PASS | |
| 32 | TAUGHT.md updates (check 6, third bullet) | The writer added no ep 039 rows. Row 125 (Sharpe) still reads MENTIONED, and the "weak spots" line still lists the Sharpe ratio. | FIX (ledger, not script) | Raise row 125 to "→ FULL ep039 (def, slope/leverage mechanism, 6/12 example, Damodaran 0.43/0.46/0.18)". Add rows marked FULL ep039 for: Sortino ratio; Treynor ratio (with the beta-near-zero trap); M-squared; Sharpe manipulation by selling rare disasters (Goetzmann et al. 2007); smoothed prices understate risk (Getmansky-Lo-Makarov 2004); leverage at the safe rate leaves Sharpe unchanged. Remove the Sharpe ratio from the "weak spots" line. All of these are justified by the script: each has a definition, a mechanism and an example. |

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Interview: Sharpe 0.5 meaning, when not to trust | Sharpe ratio on excess returns | New FULL today (definition, slope and leverage mechanism, 6/12 and Damodaran examples). Row 125 must be upgraded. | PASS |
| | Short record = uncertain estimate | Row 185 FULL ep025; reviewed ep038 ("every number is an estimate, with a range, a sample") and in today's lesson | PASS |
| | Smoothed prices; selling rare disasters; Sortino | New FULL today (each has definition, mechanism, example) | PASS |
| Q1 leverage leaves Sharpe unchanged | Sharpe; borrowing at the safe rate moves along the line | Today FULL; rows 220 and 222 FULL ep036 (within 4 eps) | PASS |
| Q2 insurance-like strategy looks excellent | Selling rare disasters | Today FULL. The wording must follow fix #20, so the lesson matches the model answer "hidden risk". | PASS (after #20) |
| Q3 Treynor with beta near zero | Treynor; beta | Treynor today FULL (bond example); beta row 137 FULL ep014, reviewed ep036 | PASS |
| Q4 Sharpe vs Treynor for one share (older, cued) | Specific vs market risk; Sharpe uses total swing; Treynor uses beta | Row 191 FULL ep027, recapped ep035, cue given in the question; Sharpe and Treynor today | PASS |
| Teaser ep 040 | Factor models, size, value, APT | Ep 040 meta matches | PASS |

## Not proven (listed, they change nothing)
- Bitcoin "lost about a quarter" is really 26.6%. "More than a quarter" would be closer, but "about" is within normal rounding.
- 60/40 Sharpe 0.456 is called "close to one half". "A bit under one half" would be more exact, but it is not wrong.
- "Excess return" means return over a benchmark in TAUGHT row 100 (ep 010), and over the safe rate here. The script defines it on the spot, so this is not an error, but the ledger row for today should note the two meanings.
- Sharpe (1966) originally divided by the SD of raw returns, and the excess-return SD comes from Sharpe (1994). With a constant safe rate the two are the same, so the script's "professionals compute it on excess returns" holds.
- Real borrowing costs more than the T-bill rate, so leverage in practice lowers the Sharpe ratio slightly. The script says "borrow at the safe rate", so it is correct as stated.
- edge-tts may mispronounce "Goetzmann" (it should sound like "Getsman"). Check by ear.

OVERALL: FIX/FAIL (5 items)

## Round 2 (5 Dec 2026): changed lines and round-1 fixes only

| # | Item | Check | Result |
|---|---|---|---|
| 1 | Data timing (script line 9) | Fix #1 text applied word for word. It no longer contradicts "Bitcoin trades all weekend". No numbers. | PASS |
| 2 | Sortino catch (line 53) | Fix #16 applied word for word. ratios_calc.py: shares losing-vs-bills years 32 of 98 (32.7%), so "about one year in three" is true. The sentence has two numbers (one, three) and no formula. | PASS |
| 3 | M-squared (line 59) | Fix #19 applied: "the classic mix" replaces "sixty-forty". One number in the sentence. 12.40 vs 11.86 = +0.54, so "about half a point" still holds. | PASS |
| 4 | Goetzmann (line 47) | Fix #20 applied word for word: "taking on the risk of rare disasters in return for steady small gains". This matches GISW 2007 and the Q2 answer "hidden risk". One number (year). | PASS |
| 5 | TAUGHT.md row 125 and rows 240-245 | Row 125 is now MENTIONED → FULL ep039, with 0.43/0.46/0.18 = calc 0.428/0.456/0.184. Rows 240 (leverage, 0.46 at 2x = calc), 241 (Goetzmann, four authors), 242 (Getmansky-Lo-Makarov), 243 (Sortino 0.8/higher/0.3 = 0.804/0.872/0.315), 244 (Treynor, beta 0.02 → about 80 = 0.017 → 82.77) and 245 (M-squared, about half a point) each match a definition, mechanism and example in the script. The weak-spots line (TAUGHT line 276) now records Sharpe as FULL in ep 039. The quote columns match the script text. | PASS |

Style: the changed sentences have at most two numbers each and no spoken formula.

OVERALL ROUND 2: PASS
