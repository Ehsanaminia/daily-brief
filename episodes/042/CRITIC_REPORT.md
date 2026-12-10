# CRITIC_REPORT ep 042 (review of the week, slot D), round 1

Critic: fresh agent (force 2). Inputs: script.txt, notes.md, TAUGHT.md (rows to ep 038), scripts of eps 013, 017, 018, 021, 025, 027, 038, 039, 040, 041, STATUS.md, CURRICULUM_v4.md W5. Numbers recomputed by running `../039/ratios_calc.py` and `../041/fan_chart.py`.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Over almost a century of American data, shares scored a little over four tenths, and the classic mix of shares and bonds close to one half." | Numbers: ratios_calc.py gives shares 0.43, 60/40 0.46 on excess returns, 1928-2025 (98 years). Values correct. Check 7: three quantities in one sentence (a century, four tenths, one half). | FAIL (check 7) | "Over almost a century of American data, shares scored a little over four tenths. The classic mix of shares and bonds scored close to one half." |
| 2 | Q1 answer: "...an investor who wants more return could borrow and hold more of the mix." | Ep 039 taught leverage invariance only for borrowing **at the safe rate**. Real investors borrow above it, which lowers the ratio (check 1: simplification that becomes wrong). | FIX | "And because borrowing at the safe rate does not change the ratio, in theory an investor who wants more return could borrow and hold more of the mix." |
| 3 | APT question and answer (feared factor, higher return via lower price) | Matches ep 040 ("A share with a large exposure to a factor that investors fear must offer more"; price link ep 026, row 187 FULL). | PASS | none |
| 4 | Ep 041 numbers: 50 m a year, about 700 m (crash first), about 1.5 bn (crash last) | fan_chart.py: 705 m and 1,483 m, payout 50 m/yr. Correct. | PASS | none |
| 5 | Q3: "If the fund paid nothing out ... would the order of the returns still matter?" / "No. Without payouts, the same returns multiply to the same end value in any order." | Check 6: the fact "without cash flows, order does not change the end value" is not taught anywhere (no TAUGHT.md row; ep 041 never says it; grep of all scripts finds it only here). New teaching in a review episode. Worse, ep 021 line 29 told the listener "the same days, in a different order, could have told a very different story" (bootstrap), so the listener may answer "yes" from memory. | FAIL (check 6) | Replace question and answer with: "Here is your question. The yearly returns were exactly the same on both paths. So what made the order matter so much for this fund?" [pause 6] "The payouts. The fund must sell assets every year to pay pensions. After an early crash, it sells at low prices, so fewer assets are left to enjoy the good years. With the crash at the end, the good years grow the full pot first." Also update meta.json description ("why the order of returns matters only when money is paid out" → "why the order of returns matters for a fund that pays out"). |
| 6 | Ep 013 re-explanation: clustering, calm spells and storms, fat tails | Matches ep 013 lines 43-47; rows 132, 120 FULL. Calm-spell Sharpe link consistent with ep 039 ("a ratio from a calm decade cannot be compared with one from a crash"). | PASS | none |
| 7 | Ep 021 re-explanation: cannot draw a day worse than its worst; single-day draws break up storms | Matches ep 021 line 39; row 173 FULL. Vanguard caveat matches ep 041 wording ("may underestimate extreme losses that never happened in the history it learned from"). | PASS | none |
| 8 | Ep 025 re-explanation; 3-year Sharpe of one | Matches ep 025 line 27 and row 185 ("close to normal from about 30"). Check 9: small-sample range said to be "wider than the normal curve suggests", no normal-multiplier range given. Sharpe on excess returns stated in part one. Sanity: SR 1 over 3 years gives a t statistic about 1.7 with 2 degrees of freedom, far from significant, so "ordinary fund by luck" is right. | PASS | none |
| 9 | Ep 017: "Among a thousand managers with no skill at all, about fifty will look significant by luck alone." | Matches ep 017 line 45 and row 153. | PASS | none |
| 10 | Factor-zoo answer: "Because thousands of ideas have been tested on the same data." | "Thousands" has no source in notes.md (only HLZ's "more than three hundred" published factors). Unsourced number (check 2). | FIX | "Because far more ideas have been tested on the same data than were ever published." |
| 11 | Ep 027 re-explanation and factor-model answer | Matches ep 027 lines 25-27 (fire vs recession, "floor under diversification"), row 191 FULL; ep 040 ("leftover ... washes out; factors do not"). | PASS | none |
| 12 | Ep 018: Nasdaq 100 narrow range, gold about one half to almost one; Treynor near-zero beta | Matches ep 018 line 21 (Nasdaq 1.4 to 1.5; gold one half to almost one), row 157 FULL; ep 039 Treynor about 80 for bonds (ratios_calc: 82.77, beta 0.02); drift: ep 018 point two, ep 040 checklist. | PASS | none |
| 13 | Part three chain (Mon-Wed statistics, Wed simulation, Thu risk premium and diversification, Fri OD-01, Sat frontier and CAPM, Sun Sharpe, factors, Monte Carlo) | Dates checked against the openings of eps 014, 021, 026, 027, 032, 035, 036, 039-041. "Optimiser" taught in ep 035 (row 216). | PASS | none |
| 14 | Interview model answer: "Alpha against the market alone is not enough." and "If alpha survives all of that" | Check 9: alpha spoken without script or notes saying excess returns (notes only say "factor alpha (040)"). | FIX | "Alpha against the market alone, on excess returns, is not enough." (and in notes.md, interview row: "Jensen's alpha on excess returns, row 226 FULL ep 036; factor alpha ep 040") |
| 15 | Interview: "in case the calm hides a rare disaster or smoothed prices." | Check 8: garbled; "the calm hides ... smoothed prices" says the opposite of the mechanism (smoothed prices create the calm). | FIX | "and the worst losses, in case a calm record hides rare disasters, or comes from smoothed prices." |
| 16 | Teaser: Mon ep 043, markets then market efficiency; "five episodes" | STATUS.md "Next episodes": Mon 7 A = W5 #7; CURRICULUM_v4 W5 #7 "Market efficiency: EMH and anomalies"; weekdays have 5 episodes (PROJECT.md). | PASS | none |
| 17 | Causes (check 3) | No market moves explained; markets closed. | PASS | none |
| 18 | Rules (check 10): no buy advice; ends "Educational, not financial advice."; no personal data | Present as last words. | PASS | none |
| 19 | Opening scope: six ideas "yesterday's review did not cover" | Ep 038 questions: frontier, SML, churn, levels vs returns, ERP, spread, type I/II, start date. None of the six repeated. | PASS | none |

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Mix beats shares on Sharpe | Sharpe on excess returns; diversification cuts swing; leverage invariance | ep 039 lesson (FULL, today); row 190 FULL ep 027; ep 039 "Borrowing does not change the Sharpe ratio" | PASS (with fix 2) |
| Feared factor, higher or lower return | APT, factor exposure, price/expected-return link | ep 040 (FULL, today); row 187 FULL ep 026 | PASS |
| Payouts and order of returns | order invariance without cash flows | not taught anywhere (missing); ep 041 line 15 only covers the payout case | FAIL (fix 5) |
| Calm-spell Sharpe | volatility clustering; Sharpe | row 132 FULL ep 013, re-explained; ep 039 | PASS |
| Vanguard vs bootstrap | bootstrap limits; VCMM caveat | row 173 FULL ep 021, re-explained; ep 041 job two | PASS |
| 3-year Sharpe of one | t-distribution; Sharpe range for short record | row 185 FULL ep 025, re-explained; ep 039 "a Sharpe ratio from three years is an estimate with a very wide range" | PASS |
| Factor zoo | multiple testing; HLZ count; economic story | row 153 FULL ep 017, re-explained; ep 040 counter-view and checklist | PASS (with fix 10) |
| Specific part cancels in factor model | specific vs market risk; factor model leftover | row 191 FULL ep 027, re-explained; ep 040 | PASS |
| Beta estimate, Treynor, exposures | beta range; Treynor near-zero beta; exposure drift | row 157 FULL ep 018, re-explained; ep 039 Treynor trap; ep 040 "do they drift?" | PASS |
| Interview: five strong years, skill? | Sharpe on excess; rare-disaster selling and smoothed prices; Jensen's/factor alpha; factors bought cheaply; short record; multiple testing; chosen period | ep 039; row 226 FULL ep 036 + ep 040; ep 040 smart beta; row 185; row 153; row 182 FULL ep 023, reviewed ep 038 | PASS (with fixes 14, 15) |
| Teaser | market efficiency | CURRICULUM_v4 W5 #7, STATUS.md | PASS |

## "Not proven" objections (listed, they change nothing)
- The Vanguard model is not a bootstrap and, per ep 041, already uses fatter tails than the bell curve; "the same weakness" is a fair family resemblance (both learn from history), not an identical mechanism.
- "Each company's leftover surprises are independent" is the textbook factor-model assumption; in practice residuals are only roughly uncorrelated (industry effects).
- "Those are the ones that get published" is publication bias, not named before; it is close to ep 017's "the lucky stars get the advertising" and is part of Harvey, Liu and Zhu's argument, so acceptable as mechanism.
- APT strictly prices well-spread portfolios, not a single share; ep 040 used the same single-share wording.
- Ep 021 line 29 ("the same days, in a different order") is itself loose for a with-replacement bootstrap; outside this episode's scope.
- "by luck alone" appears in two consecutive sentences (ep 017 paragraph); style only.

OVERALL: FIX/FAIL (6 items)

## Round 2

Critic: fresh agent. Scope: changed lines only (script.txt lines 7, 13, 25, 29, 65, 97; meta.json description), against round-1 fixes, ep 041 script lines 13-15 and 73-77, TAUGHT.md rows 240-257.

| # | Round-1 item | Check | Result | Exact fix |
|---|---|---|---|---|
| 1 | Sharpe sentence split (line 7) | Now two sentences: "a century" + "four tenths" (2 numbers); "one half" (1 number). No formula spoken. | PASS | none |
| 2 | "borrowing at the safe rate ... in theory" (line 13) | Text exactly as fix 2. Matches row 240 FULL (ep 039 "Borrowing does not change the Sharpe ratio"). | PASS | none |
| 5 | New ep 041 question and answer (lines 25, 29) | Question needs only row 253 FULL (order matters for a fund that pays out). Answer matches ep 041 path two ("sells assets at low prices to pay them ... grow a much smaller pot") and path three ("For nineteen years, the good returns grow the full pot") and ep 041 Q1 answer. No new teaching; no numbers. meta.json description updated to "why the order of returns matters for a fund that pays out". | PASS | none |
| 10 | Factor-zoo answer (line 65) | "far more ideas have been tested on the same data than were ever published": no unsourced number; consistent with row 251 (HLZ 300+) and row 153. | PASS | none |
| 14 | Interview "on excess returns" (line 97) | "Alpha against the market alone, on excess returns, is not enough." Matches row 226 FULL (Jensen's alpha on excess returns) and row 250 (alpha after factors). | PASS | none |
| 15 | Smoothed-prices wording (line 97) | "the worst losses, in case a calm record hides rare disasters, or comes from smoothed prices." Mechanism now correct: rows 241 (rare disasters) and 242 (smoothed prices create the calm), both FULL. | PASS | none |

Style on changed lines: at most two numbers per sentence, no spoken formulas. Quiz questions touched (Sharpe/borrowing, order of returns, factor zoo, interview) use only FULL rows (240, 241, 242, 226, 250, 251, 253). No new issues found.

OVERALL ROUND 2: PASS
