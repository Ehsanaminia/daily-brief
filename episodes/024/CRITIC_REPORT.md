# CRITIC REPORT: ep 024 (slot D review, Wed 2 Dec 2026)

Critic: fresh agent, did not write the episode. Read: CRITIC.md, WRITER.md (slot D rules), TAUGHT.md, STATUS.md "Next episodes", CURRICULUM_v4.md W3/W5, scripts of eps 015, 021, 022, 023, and ep 024 script.txt, notes.md, meta.json. No market prices are spoken in 024 (all numbers are repeats of ep 021-023 results or round illustrations), so prices.csv was not needed.

**Overall: FIX (3 items).** No FAIL. Facts, causes, rules and the teaser are clean.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "A yield rising from four to five percent rose one percentage point." | Check 7: three numbers in one sentence (four, five, one). Ep 023 split the same example into two sentences. | FIX | Replace with: "Say a yield rises from four percent to five. That is a rise of one percentage point." (the next two sentences stay as they are) |
| 2 | Quiz Q1 tests fat tails (older concept, FULL ep 011/013), but Part one and Part two never re-explain fat tails before the quiz. | WRITER.md: "Slot D review re-explains each older concept it quizzes in one or two sentences first." Check 6 itself passes (ep 021 used fat tails in today's lesson), but the slot D rule is not met. | FIX | In Part one, question one paragraph, after "Either way, the output can only be as good as the input." insert: "The choice of model matters too. Real daily returns have fat tails, more very big days than a bell curve predicts, so a bell-curve simulation makes the worst single days look milder than a bootstrap of real days." |
| 3 | Quiz Q3 answer needs "out of sample" (older concept, FULL ep 019, row 166), not re-explained in 024 (Part one question two lists versions, survivors and look-ahead only). | Same WRITER.md slot D rule. The seven-day example already is an out-of-sample test, so one sentence links it. | FIX | In Part one, question two paragraph, after "best in one half-year, much worse than the index in the next." insert: "That second half-year was an out-of-sample test: data the rule was never fitted on. Always ask for one." |
| 4 | Part one: "With last year's average, about one simulated year in three lost money. With an assumed average of zero, about half did." | Ep 021 notes: bootstrap P(loss) 32.1%, normal 31.7%; zero mean 52.8%. Correct. But "last year's" will be heard as calendar 2025; ep 021 used "the year to Monday's close". | FIX (wording, same item group as 1; small) | Replace "With last year's average," with "With the past year's average," |
| 5 | "our seven-day rule showed it: best in one half-year, much worse than the index in the next" | Ep 022: +12.9% vs +11.1%, then −9.7% vs −3.5%. Qualitative wording correct. | PASS | - |
| 6 | Sales-pitch claims (12% backtest, 90% chance) | Labelled as a claim "you could meet"; notes say illustrative. Two numbers per sentence max. | PASS | - |
| 7 | Monte Carlo / bootstrap definitions; "Thousands of neat paths do not add any new information" | Matches ep 021 (CFA L1 Quant, Simulation; Efron 1979). Correct: paths only propagate the inputs. | PASS | - |
| 8 | Look-ahead includes revised data; fix = point-in-time data | Ep 022; CFA backtesting pitfalls treat restated/revised data as look-ahead. | PASS | - |
| 9 | 4% → 5% = 1 pp = 100 bp = "twenty-five percent rise"; Headline 1: 5% → 5.5% = 50 bp = 10% relative; Q5: 3.5% → 3.75% = 25 bp | Recomputed: all correct. | PASS | - |
| 10 | "near a record high, even an ordinary bad day can be a big number of points" | Mechanism of points vs level (ep 023). Correct; no specific market claim. | PASS | - |
| 11 | Headline 3 (since-launch chart, sister funds closed) | Survivorship/incubation; start-date trick; benchmark. Correct. | PASS | - |
| 12 | Confidence interval definition; "narrower with more data and wider with more volatility" | Ep 015 wording (TAUGHT row 145). Omits the confidence level driver, but nothing said is wrong. | PASS | - |
| 13 | CI vs simulation range; "the honest simulation range is wider than one run with one fixed average suggests" | Standard parameter vs predictive uncertainty (CFA L1 Quant). Correct and fair; ep 021's zero-average re-run fits. No multiplier spoken, so check 9 (t vs normal for 3 observations) not triggered. | PASS | - |
| 14 | Credit risk re-explained; govt ~3% vs company ~7%; "about four hundred basis points"; spread widening → existing bonds fall | Ep 003/016 illustration; 400 bp correct. Price fall is correct holding the safe rate fixed. Credit spread (LIGHT) is not named or quizzed. | PASS | - |
| 15 | Causes (check 3) | No market move is explained. | PASS | - |
| 16 | Counter-view (check 4) | Review slot; the counter-views of eps 021-023 (Taleb on models; backtests not useless, AQR/JKP; Cairo on zero axes) are not contradicted. The headline section fairly says each headline was accurate. | PASS | - |
| 17 | Check 9 statistics | No alpha, Sharpe, beta or significance test spoken. | PASS | - |
| 18 | Teaser: ep 025 "whole statistics block on one page ... plus the markets. Later that day ... risk and return, with the risk premium." | STATUS.md: Thu 3 Dec W3 #8 Review on one page, then W5 #1 Risk premium; CURRICULUM_v4 W5 is "Risk and return", W3 starts with samples. Matches. | PASS | - |
| 19 | Date "Wednesday, the second of December", episode number, slot D | 2 Dec 2026 is a Wednesday; meta.json slot D, date 2026-12-02, publish false. | PASS | - |
| 20 | Language and TTS | No typos; numbers written as words; "S and P 500" as in other eps. Length 1,686 words, just under the 1,700 floor; fixes 2 and 3 bring it above. | PASS | - |
| 21 | Rules (check 10) | No buy advice; ends "Educational, not financial advice."; no personal data. | PASS | - |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Q1 bell-curve simulation hides what vs bootstrap | Monte Carlo, bootstrap; fat tails; bell curve | MC/bootstrap FULL ep 021 (new, today); fat tails FULL ep 011 row 120, used in ep 021 lesson today (within 4 eps); bell curve FULL row 118 | PASS (but slot D re-explain missing: fix 2) |
| Q2 calm-year bootstrap | bootstrap limit, garbage in | FULL ep 021 (counter-view and Q3); reviewed in 024 Part one | PASS |
| Q3 200 versions | overfitting; out of sample | Overfitting FULL ep 022; out of sample FULL ep 019 row 166, reviewed ep 020 and ep 022 lesson | PASS (slot D re-explain missing: fix 3) |
| Q4 revised economic data | look-ahead bias; point-in-time data | FULL ep 022 (revised gold close example); reviewed 024 Part one | PASS |
| Q5 3.5% → 3.75% in bp | basis point, percentage point | FULL ep 023 (row 49 LIGHT upgraded by ep 023 lesson: def, why, Treasury and fee examples); reviewed 024 Part one | PASS |
| Q6 forty-year chart | log scale | FULL ep 023 (def, mechanism, 1987 example) | PASS |
| Q7 weaker company pays more | credit risk; risk/reward | FULL ep 003 row 31, re-explained ep 016 and 024 Part two | PASS |
| Q8 CI vs simulation range | confidence interval; simulation range | CI FULL ep 015 row 145, re-explained 024 Part two; simulation range FULL ep 021; the distinction itself is taught in 024 Part two with an example | PASS |
| Interview + model answer | overfitting, out of sample, survivorship (FULL ep 017 row 109, ep 022), look-ahead, trading costs, simulation inputs and range, percent vs bp, axis, log scale | All FULL in eps 017-023, all within the last 4 episodes or today | PASS |
| Teaser | ep 025 content | STATUS.md Next episodes | PASS |

## Not proven (listed, change nothing)
- Part two: "how sure are we about a number we measured, like a fund's true average return?" Strictly the CI is about the true value behind the measured number, not the measured number itself; the clause "true average" saves it. Optional: "how sure are we about the true value behind a number we measured, like a fund's true average return?"
- Q8 tests a distinction first taught in a review slot. Both parts are FULL concepts and Part two gives definition, mechanism and example, so I accept it; the writer may want to log it in TAUGHT.md as a LIGHT/FULL row honestly.
- Credit spread widening can reflect liquidity as well as default fear; "investors are demanding more for the danger" is a fair beginner simplification.
- Ep 015's three-year example (cited in 024 only qualitatively as "very wide") used a normal-style range for 3 observations; that is an ep 015 issue under check 9, not a 024 one.

## Round 2 (re-check of changed lines only)

| # | Changed line | Result |
|---|---|---|
| 1 | "Say a yield rises from four percent to five. That is a rise of one percentage point." (line 13): at most two numbers per sentence, reads naturally before "Professionals call that one hundred basis points." | PASS |
| 2 | Fat-tails re-explanation inserted after "...as good as the input." (line 9): matches ep 021 and TAUGHT row 120; the sentence has no numbers. | PASS |
| 3 | "That second half-year was an out-of-sample test: data the rule was never fitted on. Always ask for one." (line 11): correct (ep 022: the champion had never seen the second half). | PASS |
| 4 | "With the past year's average," (line 9): applied. | PASS |

The old wording is gone. The length is now 1,748 spoken words, inside the 1,700 to 1,900 range. **Round 2 verdict: PASS.**
