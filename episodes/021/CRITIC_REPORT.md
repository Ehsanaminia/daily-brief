# CRITIC REPORT: Episode 021, Monte Carlo and bootstrapping (critic run 1 Dec 2026)

Critic: a fresh agent that did not write the script. Inputs: script.txt, notes.md, TAUGHT.md, earlier scripts (011, 013, 015, 017-020, 022), `market-news-lab/data/prices.csv` (local clone at commit 42b2f05, up to date with origin/main; same commit as notes.md). All numbers below were recomputed with the critic's own script (pandas/numpy, own seed 7, 10,000 paths).

**Overall: FIX (3 items).** All market and simulation numbers hold. No invented causes. Teaser matches ep 022.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Recap: "A beta or an alpha is an estimate from one window, with a range around it." | Check 9. Ep 018 taught the raw-return regression intercept ("leftover return", TAUGHT row 155: "CAPM alpha comes in W5"). CRITIC 9: a raw-return intercept must be called "leftover return", not alpha; script and notes do not say raw or excess. | FIX | Old: "A beta or an alpha is an estimate from one window, with a range around it." New: "A beta, or the leftover return of a regression, is an estimate from one window, with a range around it." |
| 2 | Model answer: "like crashes worse than anything in its data, or bad years that come in clusters." | Checks 1 and 5. Ep 013 (TAUGHT row 132) taught that the size of moves clusters, not the direction; the lesson here also says "big days come in clusters". Saying bad (losing) years cluster contradicts that and is not supported: yearly index returns show little positive autocorrelation (Fama and French 1988 and Poterba and Summers 1988 find, if anything, slight mean reversion over long horizons). | FIX | Old: "or bad years that come in clusters." New: "or stormy periods, when big moves come in clusters." |
| 3 | "to about one dollar nine." | Check 8. EURUSD 1.0933 is right, but "one dollar nine" heard once at commute speed can sound like 1.9 or 1.90. | FIX | Old: "to about one dollar nine." New: "to about one dollar and nine cents." |
| 4 | Monday 30 Nov: S&P +0.6% to about 7,345; Nasdaq 100 +1.25%; DAX −0.25%; Euro Stoxx 50 almost flat; 10-year about 4.92%, almost unchanged; gold +0.7% to about 3,666; Brent about 95.70 | Recomputed: SPX 7344.73 +0.65%; NDX +1.27%; DAX −0.27%; SX5E +0.05%; US10Y 4.923 (4.936 before); GOLD 3665.80 +0.72%; BRENT 95.66. Dated "Monday's close, the thirtieth of November". | PASS | — |
| 5 | November (end Oct to 30 Nov): S&P −about 3%, Nasdaq 100 −almost 5%, DAX −almost 2%, gold −about 6%, Brent −almost a fifth, Bitcoin −more than a fifth near 60,000, euro −about 2% to about 1.09 | Recomputed: −3.10, −4.65, −1.72, −5.98, −18.68; BTC 31 Oct→30 Nov −23.12% to 59,536; EURUSD −2.23% to 1.0933. | PASS | — |
| 6 | Tuesday snapshot: Brent near 89, about six and a half percent below Monday's close; "not closes" | 89.44 vs 95.66 = −6.50%. Flagged as midday snapshot, no reason given. | PASS | — |
| 7 | S&P year to Monday: about +7%, volatility about 15% | 28 Nov 2025 → 30 Nov 2026: +7.24%, 251 returns, annualised SD 15.02%. | PASS | — |
| 8 | Bootstrap: middle about +7%, worst 5% lose about 16% or more, best 5% gain about 37% or more, about one year in three a loss | Own run: median +7.5%, p5 −16.0%, p95 +37.2%, P(loss) 32.0%. | PASS | — |
| 9 | Bell-curve Monte Carlo: yearly range almost the same | Own run: p5 −16.1%, median +7.1%, p95 +37.0%, P(loss) 32.2%. | PASS | — |
| 10 | Worst day in a typical simulated year: about 4% (bootstrap) vs about 2.5% (bell curve) | Own run: bootstrap mean −3.94% (median −4.36%, the real worst day); normal mean −2.64%, median −2.59%. | PASS | — |
| 11 | Zero mean: about half of years a loss; worst 5% lose about 23% or more | Own run: P(loss) 53.2%, p5 −22.9% (demeaned bootstrap: 52.6%, −22.8%). | PASS | — |
| 12 | Client 100,000, 10 years, 6% / 15%: middle about 160,000; steady 6% gives 180,000; about one in seven below start; at 4% about one in four | Own run: median 163,294; 1.06^10 = 179,085; P 14.0%; at 4% P 27.1%. Median below steady path = volatility drag (median tracks the geometric return): correct. | PASS | — |
| 13 | Monte Carlo and bootstrapping definitions; resampling with replacement | CFA L1 Quantitative Methods, "Simulation Methods"; Efron (1979); Glasserman (2003). Correct. | PASS | — |
| 14 | Name from the Monte Carlo casino, given by atomic bomb scientists in the 1940s | Metropolis (1987), Los Alamos Science 15. Name coined about 1947 at Los Alamos. Acceptable (see not proven). | PASS | — |
| 15 | CLT makes the yearly range near bell-shaped; fat tails show in single days | Ep 015 CLT; ep 013 fat tails. Own data: 4 days beyond 3 SD vs about 0.7 expected. | PASS | — |
| 16 | More paths reduce noise by the square-root rule but cannot fix a wrong input; mean is the input moved most and known least | Monte Carlo error falls with the square root of N (Glasserman ch. 1). Mean is estimated much less precisely than volatility (Merton 1980, JFE). | PASS | — |
| 17 | Uses: pensions, banks, path-dependent options, insurers | Boyle (1977); Hull, Monte Carlo chapter. Options only mentioned, not quizzed. | PASS | — |
| 18 | Counter-view: Taleb; bootstrap cannot exceed its worst day; 1987 one-day fall of 20%; block bootstrap keeps storms | Taleb (2007); by construction; S&P 500 19 Oct 1987 −20.47%; Künsch (1989). Fair to the counter-view. | PASS | — |
| 19 | Causes (check 3) | No reason given for any move; snapshot explicitly "not to explain". | PASS | — |
| 20 | Check 7: formulas, arithmetic, numbers per sentence | No spoken formula or worked sums; results stated in round numbers; no sentence clearly over two numbers. | PASS | — |
| 21 | Date and slot: "Wednesday, the second of December", "first of today's four", "recap of yesterday", "On Monday, in episode thirteen" | 2 Dec 2026 is a Wednesday; ep 020 was Tue 1 Dec; ep 013 was Mon 30 Nov. | PASS | — |
| 22 | Teaser: ep 022 backtests, overfitting, survivorship, look-ahead, real S&P 500 test | Ep 022 script covers all of them, with S&P 500 data. | PASS | — |
| 23 | Rules (check 10) | No buy advice; ends "Educational, not financial advice."; no personal data. | PASS | — |

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Quiz Q1: Monte Carlo vs bootstrapping | Monte Carlo simulation; bootstrapping (resampling with replacement) | New this lesson. Both are FULL in the script: definition (Part two, paragraphs 2-3), how it works (model draws; slips in a hat put back), example (S&P year run). FULL rows are justified. | PASS |
| Quiz Q2: double the paths, same assumed return | Garbage in, garbage out; square-root rule (more paths, less noise) | GIGO: new, FULL here (definition, mechanism, zero-mean example). Square-root rule: row 144 FULL ep 015, used again ep 017 (row 149) and re-cued in this lesson. | PASS |
| Quiz Q3: why a plain bootstrap cannot show a worse crash | Bootstrap reuses only real days | New, FULL here (mechanism, 1987 example). | PASS |
| Quiz Q4: name of the gap below steady 6% | Volatility drag | Row 122 FULL ep 011; explained again in this lesson ("ups and downs eat into compounding", ten-year example). | PASS |
| Interview: how far to trust "85% chance of success" | Simulated futures and their range; sensitivity to the mean input; mean poorly known from history; fat tails / bootstrap worst-day limit; clustering; "chance of success" as the share of good futures | Range and input sensitivity: new, FULL here. Mean known least: row 150 FULL ep 017, re-cued here. Fat tails: row 120 FULL, recalled ep 017 and in this lesson. Clustering: row 132 FULL ep 013, re-cued here ("big days come in clusters"), but the model answer misstates it (main table #2). Share of futures: shown here ("one future in seven"). | PASS (after fix #2) |
| Model answer | Same as interview | Same | PASS (after fix #2) |

New TAUGHT.md rows the writer may mark FULL: Monte Carlo simulation, bootstrapping, garbage in garbage out (simulation inputs), plain-bootstrap worst-day limit. Block bootstrap is only MENTIONED (one sentence, no example) and must not be marked FULL or quizzed.

## Not proven (listed, they change nothing)
- Monte Carlo naming: the name was coined about 1947 at Los Alamos, after the wartime Manhattan Project formally ended. "Scientists working on the atomic bomb project" is fair for Ulam, von Neumann and Metropolis. Optional, more exact wording: "Scientists at Los Alamos, the laboratory that built the atomic bomb, gave it that name in the late nineteen forties."
- "No history contained a one-day fall of twenty percent": true for the S&P 500 and its predecessors (worst before 1987 about −12 to −13% in Oct 1929). The Dow's 12 Dec 1914 reopening is sometimes listed at −24%, but that figure comes from an index rebuild. Optional: "no S and P 500 history".
- Quiz Q2: "double ... from ten thousand to twenty thousand" says the same thing twice. Not a clear breach of the two-number rule.
- Counter-view says "eighty-six percent", the interview says "eighty-five". Both are just examples, but using one number would be tidier.

## Round 2 (re-check of changed lines only)

| # | Changed line (now) | Check | Result |
|---|---|---|---|
| R1 | "A beta, or the leftover return of a regression, is an estimate from one window, with a range around it." | Matches fix 1. No unqualified "alpha" left in the script (check 9). | PASS |
| R2 | "or stormy periods, when big moves come in clusters." | Matches fix 2. Consistent with ep 013 row 132 and this lesson's wording. | PASS |
| R3 | "to about one dollar and nine cents." | Matches fix 3. EURUSD 1.0933. | PASS |
| R4 | "Scientists at the Los Alamos laboratory, where the atomic bomb was built, gave it that name in the nineteen forties." | Metropolis (1987): name coined at Los Alamos about 1947. Correct. | PASS |
| R5 | "eighty-five percent chance of success" (counter-view) and "eighty-five" (interview, model answer) | Consistent example; flagged as an illustration in notes.md. | PASS |
| R6 | Q2: "You double the number of simulated paths, but keep the same assumed return." | Still fits the answer ("Only a little... cannot fix a wrong assumption"); fewer numbers. | PASS |

**Round 2 verdict: PASS.** No remaining FIX or FAIL items.
