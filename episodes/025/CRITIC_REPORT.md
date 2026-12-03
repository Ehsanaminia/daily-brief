# CRITIC report: episode 025 (Statistics on one page, Thu 3 Dec 2026), round 1

Critic: fresh agent, did not write the script. Inputs: `script.txt`, `notes.md`, `market-news-lab/data/prices.csv` (git fetch on 3 Dec: main is still at 4d75ca6, 2026-12-02 17:43 UTC, so no newer revision), `TAUGHT.md`, earlier scripts 013 to 024 and 026 (teaser check only).

Result: **4 FIX, 4 FAIL. Build blocked until fixed.**

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Recap: "And moves in percentages need care: a rise from four percent to five percent is one percentage point, or one hundred basis points." | Check 7: four numbers in one sentence (four, five, one, one hundred). Content is correct (ep 023, row 180, row 49). | **FAIL** | Replace with: "And moves in percentages need care. When a rate rises from four percent to five percent, the gap is called a percentage point. One percentage point is one hundred basis points." |
| 2 | "From today there are five episodes on weekdays. This is the first one." | STATUS.md: v5 from Thu 3 Dec, 5 episodes Mon to Fri. Correct. | PASS | (Optional, not required: "five episodes each weekday".) |
| 3 | "Yesterday I promised to check the real close for Tuesday." / "On Wednesday I told you about a midday reading near eighty-nine dollars, about six and a half percent down." | Ep 021 (Wed 2 Dec) line 13 made the promise. Old row in commit 42b2f05: BRENT 89.44, −6.5% vs 30 Nov 95.66 (recomputed −6.50%). | PASS | — |
| 4 | SPX "about eight tenths of a percent, to about seven thousand four hundred" | prices.csv 1 Dec 7404.20, recomputed +0.81%. | PASS | — |
| 5 | NDX "about one and seven tenths of a percent" | 27523.77, +1.69%. | PASS | — |
| 6 | DAX and Euro Stoxx 50 "both rose about seven tenths of a percent" | DAX +0.73%, SX5E +0.74%. | PASS | — |
| 7 | Gold "fell about one percent, to about three thousand six hundred and thirty dollars" | 3627.70, −1.04%. | PASS | — |
| 8 | Euro "fell about half a percent, to about one dollar and nine cents" | 1.088293, −0.46%. | PASS | — |
| 9 | Bitcoin "almost unchanged, near sixty thousand dollars" | 59621.58, +0.14%. | PASS | — |
| 10 | 10-year yield "rose to about five point zero five percent"; "back above five percent for the first time since the nineteenth of November" | 1 Dec 5.054; 19 Nov 5.052; 20 to 30 Nov all below 5.0 (min 4.848 on 25 Nov). | PASS | — |
| 11 | "Our file says the yield rose about two point seven percent... In basis points, the move was about thirteen." | change_pct 2.66 = 5.054/4.923 − 1; difference 13.1 bp. Correct and well explained (no formula spoken). | PASS | — |
| 12 | Brent "real close was about ninety-four dollars and eighty cents, down less than one percent" | 94.79, −0.91%. | PASS | — |
| 13 | 2 Dec rows "saved in the early evening, Berlin time... DAX rose about one percent, and the Euro Stoxx 50 about one and a fifth percent"; US not used | Commit 17:43 UTC = 18:43 CET, after Xetra (17:30) and STOXX close; before US close (21:00 UTC). DAX +0.95%, SX5E +1.19%. US, gold, oil, FX 2 Dec rows correctly not used. | PASS | — |
| 14 | Check 3: causes of any move | No reason given for any move; oil paragraph explicitly warns against explaining a non-close. | PASS | — |
| 15 | "In the last eight days you learned the tools that professionals use to judge any number." | The statistics block ran from ep 013 (Mon 30 Nov) to ep 024 (Wed 2 Dec): three days, not eight. Wrong fact. | **FIX** | Replace with: "In the last three days you learned the tools that professionals use to judge any number." |
| 16 | "Picture a fund that tells you: our strategy returned twelve percent a year, beat the market, and has a ninety percent chance of beating cash over ten years." | Check 7: three numbers in one sentence (twelve, ninety, ten). | **FAIL** | Replace with: "Picture a fund that tells you: our strategy returned twelve percent a year and beat the market. And it has a ninety percent chance of beating cash over the next decade." |
| 17 | Question one (samples, noise vs bias) | CFA L1 Quant (sampling error vs sampling bias). Correct; matches ep 015. | PASS | — |
| 18 | "There I built a range for a fund with only three years of data, using the usual rule of about two volatilities on each side." | Check 1/5: wrong description of ep 015. Ep 015 line 27 (10% average, 20% volatility, 3 years, range −13% to +33%) used about two times the noise of the average (20% / √3 ≈ 11.5, ×2 ≈ 23), not two volatilities (that would be ±40). A listener who remembers "volatility = 20%" gets the wrong picture, and the same wording is repeated in quiz Q1. (The "more than twice as wide" result is correct: 95% t multiplier with 2 df = 4.30 vs 1.96 or "about 2", about 2.2 times.) | **FIX** | Replace with: "There I built a range for a fund with only three years of data, using the usual rule of about two times the noise of the average on each side." |
| 19 | t-distribution paragraph: "fatter sides"; "With thirty or more observations it is almost the same as the bell curve"; "more than twice as wide" | CFA L1 Quant (t-distribution, df, converges to normal); Student (1908). t(29) 95% = 2.05 vs 1.96. 4.30 / 1.96 ≈ 2.2. Mechanism given (volatility estimated, estimate shaky). Simplification "with very few observations, we also have to estimate the volatility" is acceptable (it is always estimated; it only matters when n is small). | PASS | — |
| 20 | "Signal over noise is the test statistic. A value of about two or more stands out." | Check 9: the episode's running example is a three-year fund, and the paragraph just before corrects ep 015 for using about 2 with few observations. Saying "about two or more stands out" without the small-sample caveat repeats the same error for tests (CFA L1 Quant: t critical value with 2 df is 4.30). | **FIX** | Replace with: "Signal over noise is the test statistic. With a long record, a value of about two or more stands out. With a short record the bar is higher, for the same t-distribution reason." |
| 21 | "And if a thousand managers with no skill are tested, about fifty will pass the usual five percent test by luck alone." | Check 7: three numbers in one sentence (thousand, fifty, five percent). Content correct (expected value, independent tests; ep 017). | **FAIL** | Replace with: "And the usual test lets about one in twenty through by luck. So if a thousand managers with no skill are tested, about fifty will pass anyway." |
| 22 | Question four: slope = beta; "leftover return, the intercept"; R squared | Check 9: called "leftover return", not alpha; notes.md says raw-return regression. Definitions match CFA L1 Quant (simple linear regression). | PASS | — |
| 23 | Question five: common cause (ice cream, drownings), reverse direction, correlate changes not levels | Granger and Newbold (1974) spurious regression; CFA L1 Quant. Correct. | PASS | — |
| 24 | Question six: backtest, overfitting, out of sample, survivorship, point-in-time; Brent snapshot link | Bailey, Borwein, López de Prado and Zhu (2014); CFA L2/L3 backtesting pitfalls. Correct; the close vs midday example is real (commit 42b2f05 vs 4d75ca6). | PASS | — |
| 25 | Question seven: Monte Carlo and bootstrap; garbage in | CFA L1 Quant (simulation). Correct. | PASS | — |
| 26 | Question eight: percent vs points, axis, start date, log scale "equal percent moves have equal heights" | Correct. | PASS | — |
| 27 | Counter-view: short records and judgment; Bayesian updating | Check 4: fair and named. Bayesian view (row 146 LIGHT) is defined in one sentence and not quizzed. | PASS | — |
| 28 | Interview model answer: "a fund that simply took more market risk will beat the market in a rising year" | True for beta above 1 in a rising market (ep 017 "extra risk is not skill"). | PASS | — |
| 29 | Quiz Q1: "Why is the honest confidence range wider than the usual rule of about two volatilities on each side?" | Same error as row 18. | **FIX** | Replace with: "A fund has only three years of returns. Why is the honest confidence range wider than the usual rule of about two times the noise of the average on each side?" |
| 30 | Quiz Q3 answer "About thirteen basis points" | 13.1 bp. | PASS | — |
| 31 | Teaser: "episode twenty-six... risk premium. Why do risky assets have to promise more, and what happens to prices when investors demand more?" | Ep 026 script covers both (lines 15 to 19, 45). STATUS.md row 026. | PASS | — |
| 32 | Check 8: language and pronunciation | "S and P 500", "Nasdaq 100", "Euro Stoxx 50", "P value", "R squared", "t-distribution" all read safely. No typos found. | PASS | — |
| 33 | Check 10: rules | No buy advice, no personal data; ends with "Educational, not financial advice." | PASS | — |
| 34 | Interview question: "...and beat its benchmark, so the manager is skilled." Model answer: "I would check the benchmark and the beta" | Check 6: benchmark (row 99, FULL ep 010) is not explained or reviewed in eps 021 to 024 and not defined in ep 025, and the question gives no cue. See the check 6 table. | **FAIL** | After the candidate's quote, insert: "A benchmark, remember, is the yardstick a fund is measured against." (so the paragraph reads: "...so the manager is skilled." A benchmark, remember, is the yardstick a fund is measured against. How do you respond?") |

Count: FIX rows 15, 18, 20, 29 (18 and 29 are the same error in two lines); FAIL rows 1, 16, 21, 34.

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Quiz Q1: three-year range wider | Confidence interval; t-distribution; "noise of the average" | Row 145 FULL ep 015, reviewed ep 024 (row 184), re-explained here (page Q2). Row 185 t-distribution NEW: definition, mechanism (volatility estimated), example (3 years, more than twice as wide) are all in the lesson: FULL justified. Noise: row 149 FULL ep 017, re-explained here (page Q3). Wording "two volatilities" is wrong (main table row 29). | PASS (once row 29 is fixed) |
| Quiz Q2: 1,000 no-skill managers | Multiple testing; significance level | Row 153 FULL ep 017, reviewed ep 020, re-explained here (page Q3). | PASS |
| Quiz Q3: yield 2.7% vs basis points | Basis point; percent change vs percentage point | Rows 49 and 180 FULL ep 023 (within 4 episodes), worked through in today's markets segment. | PASS |
| Quiz Q4: trending price lines | Spurious correlation of levels | Row 165 FULL ep 019, re-explained here (page Q5). | PASS |
| Interview question and model answer | Confidence interval; t-distribution; null hypothesis; test statistic; beta; multiple testing; extra risk is not skill; **benchmark** | Rows 145, 185, 148, 149, 137, 153 all FULL and re-explained in this episode. Extra risk: explained inside the model answer itself. **Benchmark: row 99 FULL ep 010, last explained ep 017 (8 episodes ago), no explanation in eps 021 to 024 or 025, no cue in the question.** | **FAIL** (fix: main table row 34) |
| TAUGHT.md update: row 185 t-distribution FULL | — | Script has definition, mechanism and example. | PASS |
| Teaser ep 026 | Risk premium | Matches ep 026 content. | PASS |

## "Not proven" objections (listed only, they change nothing)
- The t-distribution correction assumes roughly normal, independent yearly returns. With fat tails and clustered volatility (ep 013/017), even the t range may understate the uncertainty for three years. A one-line note in notes.md would be enough.
- "A professional runs this chain in about a minute, almost by habit": not sourced; harmless framing.
- Whether the Yahoo 2 Dec DAX and Euro Stoxx 50 values at 18:43 CET are the official final closes (late auction or STOXX end-of-day values can differ slightly): cannot verify without web access. The rounding ("about one percent", "about one and a fifth") is safe either way.
- "The first two questions are about the data. The next three are about what the data can prove": one could argue question two (how sure) is about what the data can prove. Stylistic.

## Round 2 (re-check of changed lines only)

| # | Changed line | Result | Exact fix |
|---|---|---|---|
| 1 | Recap: "When a rate rises from four percent to five percent, the gap is called a percentage point. One percentage point is one hundred basis points." | PASS (two numbers per sentence, correct) | — |
| 15 | "In the last three days you learned..." | PASS (ep 013 to 024, 30 Nov to 2 Dec) | — |
| 16 | "Picture a fund... twelve percent a year and beat the market. And it has a ninety percent chance of beating cash over the next decade." | PASS | — |
| 18 | "...the usual rule of about two times the noise of the average on each side." | PASS (matches ep 015: 2 × 20%/√3 ≈ 23) | — |
| 20 | "With a long record, a value of about two or more stands out. With a short record the bar is higher, for the same t-distribution reason." | PASS | — |
| 21 | "And the usual test lets about one in twenty through by luck. So if a thousand managers with no skill are tested, about fifty will pass anyway." | PASS on check 7, but it creates a new check 6 gap (next row). | — |
| 21b | Quiz Q2 still says "a five percent significance test". The lesson no longer says "five percent". Linking five percent to one in twenty needs the significance level (row 151, FULL ep 017 only, not reviewed in eps 021 to 024). This came from my round 1 fix text. | **FIX** | Replace "Question two. Out of one thousand managers with no skill, about how many pass a five percent significance test by luck?" with "Question two. Out of one thousand managers with no skill, about how many pass the usual significance test by luck?" and replace the answer "About fifty. That is multiple testing." with "About fifty. The usual test lets about one in twenty through by luck. That is multiple testing." |
| 29 | Quiz Q1: "...wider than the usual rule of about two times the noise of the average on each side?" | PASS (noise: row 149 FULL ep 017, re-explained in today's page Q3 before the quiz) | — |
| 34 | "A benchmark, remember, is the yardstick a fund is measured against." | PASS (one-sentence cue, row 99 wording) | — |
| — | Ending "Educational, not financial advice." still present; no other new numbers over two per sentence in changed lines. | PASS | — |

Round 2 verdict: 1 FIX remaining (row 21b, quiz Q2 wording). Everything else PASS. After this change the episode passes without another critic round, because it uses the lesson's own wording and adds no new numbers.
