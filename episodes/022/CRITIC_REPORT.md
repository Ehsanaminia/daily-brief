# CRITIC REPORT: ep 022 "Why most backtests lie" (round 1, 1/2 Dec 2026)

Critic: fresh agent; did not write the script. Inputs: script.txt, notes.md, TAUGHT.md, eps 005/006/017-021/023 scripts, STATUS.md, News Lab `prices.csv` (re-fetched: `git fetch` shows main = 42b2f05, committed 2026-12-01 11:05:18 UTC; no newer data).

**Verdict: FIX (6 items, all small). No FAIL.** All spoken market numbers reproduce exactly.

## Independent recompute (own script, rule exactly as in notes.md)
SPX, base close 28 Nov 2025, split 2 Jun 2026, end 30 Nov 2026; hold on t+1 if close(t) > SMA_N incl. t; cash 0%; N = 5..100.

| Item | Mine | Spoken |
|---|---|---|
| Returns in/out of sample | 126 / 125 | (notes 126/125) |
| Buy-and-hold first half | +11.11% | "about eleven percent" |
| Best in-sample rule | N=7, +12.90% | "seven-day average, about thirteen percent" |
| Rules beating buy-and-hold in-sample | 5 of 96 (NaN = cash), 6 (warm-up = hold), 4 (expanding mean) | "Most versions did worse" (true under every handling) |
| Median rule in-sample | +7.05% | not spoken (notes 7.0%) |
| Buy-and-hold second half | −3.48% | "about three and a half percent" |
| N=7 out of sample | −9.72% | "almost ten percent" |
| Median / N=100 / best rule out of sample | −7.90% / −4.73% / −3.29% (N=68) | not spoken |
| N=7 position switches over the year | 52 | "would pay [costs] often": PASS |

Warm-up problem (see row 1): the SPX file starts 10 Oct 2025, only 34 trading days before 28 Nov 2025. Rules with N > 35 (65 of the 96) have no full moving average for up to ~65 days of the first half. The writer's figures (5 of 96, median 7.0%) match treating those days as cash. Spoken conclusions do not change under any handling (best is N=7 in all three), so the fix goes in notes only.

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | notes.md: "SPX closes 10 Oct 2025 → 30 Nov 2026 (earlier rows used only to warm up the moving averages)" | Check 2. Recomputed: only 34 warm-up rows exist, so N = 36…100 cannot have a full average at the start of the first half. The writer's own numbers (5 of 96, median 7.0%) match "cash until the average exists". | **FIX (notes only)** | Replace with: "SPX closes 10 Oct 2025 → 30 Nov 2026. Only 34 warm-up rows exist before 28 Nov 2025, so for N > 35 the moving average is undefined for the first up to ~65 days of the first half; those days are treated as cash (pandas NaN comparison). Robustness: with warm-up days held instead, 6 of 96 beat buy-and-hold; with an expanding mean, 4 of 96; best rule is N=7 (+12.9%) in every case. Out-of-sample figures are unaffected." |
| 2 | "How good the backtest looked explained less than three percent of the later results." and Quiz Q4 answer: "so the backtests told almost nothing about the future." | Check 1 and 9 (single-cause summary). Wiecki, Campbell, Lent, Stauth (2016), abstract and conclusion: the R² < 0.025 is for the backtest **Sharpe ratio**, i.e. for how good it looked. The same paper finds that backtest **volatility, maximum drawdown and hedging did have significant predictive value**, and a machine-learning model on backtest features predicted out-of-sample performance much better (AUC 0.76). "The backtests told almost nothing" contradicts the paper's conclusion. | **FIX** | Lesson: after "...less than three percent of the later results." add: "Other clues in the backtests, like how much an algorithm swung up and down, did help a little. But the headline result, how good it looked, told almost nothing." Quiz Q4 question, old: "the backtest results explained less than three percent of the later results." New: "how good the backtests looked explained less than three percent of the later results." Q4 answer, old: "so the backtests told almost nothing about the future." New: "so how good a backtest looked told almost nothing about its future." |
| 3 | "And the authors who had run the most backtests tended to see the biggest gap between backtest and reality." | Check 8. After "researchers ... took ... algorithms", "the authors" reads as the researchers. Paper: "the more backtesting a quant has done". | **FIX** | Old: "And the authors who had run the most backtests" New: "And the users who had run the most backtests on an algorithm" |
| 4 | "Our own News Lab data showed this. When episode five was made, gold's close ... about three thousand six hundred and five dollars. Today the same file says about three thousand five hundred and thirty-six. A backtest run on today's file uses a number nobody saw on that day." | Check 1 and 5. Git history confirms 3605.20 in commit 7f2fac4 (26 Nov) and 3535.80 from 298b2d7 (27 Nov) on. But for a market price, a revision normally corrects a data error: if 3,536 is the true close, traders did see it on that day, so "a number nobody saw" is unproven and probably wrong. What is true is that the file showed a different number back then. The classic look-ahead case is economic data, where the first figure is what everyone really traded on. | **FIX** | Old: "A backtest run on today's file uses a number nobody saw on that day." New: "A backtest run on today's file uses a number our file did not show back then. For prices, a revision usually fixes an error. But economic data is different: the first figure is what everyone traded on, and the revised one came later." Then replace the next sentence, old: "Economic data, like the size of the economy, is revised the same way, sometimes a lot." New: "The size of the economy, for example, is often revised months later, sometimes a lot." |
| 5 | "A company's first quarter ends on the thirty-first of March" | Check 1. True only for calendar-year companies (Microsoft's fiscal Q1 ends 30 Sep; Apple's in late December). SEC 10-Q: 40 days (large accelerated/accelerated), 45 days others: "weeks later, sometimes more than a month" PASS. | **FIX** | Old: "A company's first quarter ends on the thirty-first of March, but its results" New: "For most companies, the first quarter of the year ends on the thirty-first of March, but the results" |
| 6 | "Almost every systematic fund, every factor product and every trading idea is sold with a backtest." / "It had never seen that data." / model answer "whether it works out of sample" | Check 5 (term before taught). "Factor product" is not in TAUGHT.md and never explained. "Out of sample" is never spoken in eps 001-021 (ep 019 says "new data that nobody used"); here it first appears only as a gloss in the five questions, yet the model answer relies on it. | **FIX** | (a) Old: "Almost every systematic fund, every factor product and every trading idea is sold with a backtest." New: "Almost every rules-based fund and every trading idea is sold with a backtest." (b) Old: "It had never seen that data." New: "It had never seen that data. Testing on data like that is called testing out of sample." |
| 7 | Experiment numbers: +11%, 7-day +13%, −3.5%, −10%, ninety-six versions, five to one hundred | Check 2, own recompute (table above). | PASS | — |
| 8 | "Most versions of the rule did worse." | 91/96 (90 or 92 under other warm-up handling). | PASS | — |
| 9 | "ten settings, each tried ten ways ... ten billion versions" | 10^10 = ten billion; result stated, no arithmetic spoken. | PASS | — |
| 10 | Quantopian: 2016, about nine hundred algorithms (888), R² below three percent (< 0.025), more backtests → bigger gap | Wiecki et al. 2016, J. of Investing 25(3), SSRN 2745220. | PASS (apart from #2, #3) | — |
| 11 | Overfitting definition, survivorship in backtests, look-ahead definition, point-in-time data | CFA L1/L2 Quantitative Methods / backtesting pitfalls (survivorship, look-ahead, data snooping); Bailey et al. 2014. | PASS | — |
| 12 | Midday Tuesday rows | Commit 42b2f05 at 11:05 UTC (12:05 Berlin), before European and US closes; matches ep 021. | PASS | — |
| 13 | Counter-view: AQR trend "more than a century ... positive average returns across many markets and in every decade"; JKP 2023 "most ... still showed up, though often weaker" | Hurst, Ooi, Pedersen (2017) JPM 44(1): 1880-2016, 67 markets, positive in every decade. Jensen, Kelly, Pedersen (2023) JF 78(5): most factors replicate, out-of-sample evidence weaker but present. Check 4: fair to the pro-backtest view; the sceptical side (Harvey, Liu, Zhu 2016) is consistent with the lesson's main line. | PASS | — |
| 14 | Recap of ep 021 | Matches ep 021 script. | PASS | — |
| 15 | Causes (check 3) | No market move is explained. | PASS | — |
| 16 | Teaser ep 023 | Ep 023 covers percent, percentage points, basis points, honest charts, real data. | PASS | — |
| 17 | Rules (check 10) | No buy advice; ends "Educational, not financial advice."; no personal data. | PASS | — |
| 18 | Style (check 7) | No spoken formulas or worked arithmetic; round numbers with stated results. | PASS | — |
| 19 | Statistics (check 9, first two bullets) | No alpha/Sharpe spoken; no confidence range. | PASS | — |

## Check 6: questions vs teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 What is overfitting? | Overfitting, noise | New, FULL in ep 022 (definition "a rule tuned so closely..."; mechanism: noise does not repeat, more knobs means more fits; example: MA experiment and exam). Noise: row 149 FULL ep 017, reviewed 020 | PASS |
| Q2 31 March buy on Q1 profits | Look-ahead bias, reporting lag | New, FULL in ep 022 (definition, mechanism, results-lag and revision examples) | PASS |
| Q3 Today's S&P 500 over twenty years | Survivorship bias | Row 109 FULL ep 017; re-taught in full here for backtests (definition, mechanism, index example) | PASS |
| Q4 Which measure... how much one thing explains another | R squared | Row 156 FULL ep 018; reviewed ep 020 Q4; cued in the question ("from episode eighteen") | PASS (wording fix in #2) |
| Interview: what makes a backtest misleading (model answer) | Overfitting, out of sample, survivorship, look-ahead, point-in-time, trading costs, mechanism | Overfitting, look-ahead, point-in-time: FULL ep 022. Out of sample: the concept is row 166 FULL ep 019 ("new data"), reviewed ep 020 interview; the term is named in ep 022 only once fix #6b is applied. Survivorship: row 109 + ep 022. Mechanism: row 166, reviewed ep 020. Trading costs: plain language | PASS after fix #6b |
| Writer's planned TAUGHT rows (notes "Questions" section) | Overfitting FULL, look-ahead FULL, survivorship re-explained FULL | Script has definition + mechanism + example for each | PASS |

## Not proven (listed; they change nothing)
- "You heard in episode nineteen that published effects usually shrink after they become known": ep 019 actually said "Real effects tend to survive [new data], though often smaller", which is close but not specifically about publication. The claim itself is right (McLean and Pontiff 2016).
- "Overfitting is the same trap as multiple testing": they are closely related rather than identical (one rule with many parameters can overfit without many separate tests). Bailey et al. 2014 frame backtest overfitting as selection under multiple testing, so it is acceptable.
- Gold sentence ("When episode five was made... twenty-fifth of November... three thousand six hundred and five dollars") carries an episode number, a date and a price. It is borderline on the two-numbers rule but not a clear violation. If touched for fix #4, consider splitting it: "Take gold on the twenty-fifth of November. When episode five was made, our file showed about three thousand six hundred and five dollars."
- "Theis" (Jensen) may be mispronounced by edge-tts; harmless.
- Teaser "twenty percent ... one point" (5% to 6%) differs from ep 023's own example (4% to 5% = twenty-five percent). Both are correct, so there is no mismatch.

## Round 2 (changed lines only)
| # | Changed line | Result |
|---|---|---|
| 1 | notes.md line 6 warm-up disclosure (34 rows, N > 35 cash, robustness 6/96 and 4/96, N=7 best, out of sample unaffected) | PASS. Matches my recompute. |
| 2 | script line 25 "Other clues in the backtests... did help a little. But the headline result, how good it looked, told almost nothing." Q4 question (line 75) and answer (line 79) reworded | PASS. Now consistent with Wiecki et al. 2016. |
| 3 | line 25 "the users who had run the most backtests on an algorithm" | PASS |
| 4 | line 37 gold and economic-data revision wording | PASS. The claim is now accurate, and every sentence has at most two numbers. |
| 5 | line 35 "For most companies, the first quarter of the year ends on the thirty-first of March" | PASS. The notes' "Microsoft FY ends 30 Jun" is correct. |
| 6 | line 7 "rules-based fund"; line 17 "Testing on data like that is called testing out of sample." | PASS. The term is now named before the model answer uses it. |

The ending "Educational, not financial advice." is intact. **Round 2 verdict: PASS.**
