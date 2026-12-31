# Critic report, ep 130 (31 Dec 2026), round 1: FIX (blocked)

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | All 18 position figures and open interest, H1 to H3 | Recomputed from cot.csv with own script; net = long - short in all rows. S&P shorts +50,370, longs -149,529 (74.8% of the change), net x2.13; gold -1,259 (-1.2%); yen longs -71,148 (86.9% of the change), shorts +10,756 | PASS | |
| 2 | S&P 500 futures ended Fri 18 Dec 2026 | Third Friday of Dec 2026 is 18 Dec (calendar). Third-Friday rule: critic's own knowledge plus notes; the CME calendar page loaded without the date, so not confirmed on a CME page. Data fits: open interest also fell 2.45m to 1.89m from 15 to 22 Sep, around the September expiry | PASS | |
| 3 | "It's the week before the holidays." then "It's a guess." | Check 3: unsourced cause, even if hedged | FAIL | Replace with "why: the report doesn't say" (F1) |
| 4 | German fund hedges yen into euros with yen futures | CME yen futures are priced in dollars. Short yen futures alone leave a euro investor with a dollar position | FIX | American fund, dollars (F2) |
| 5 | "pumps ten million barrels a year ... For the other twenty, there's no oil behind them" | A producer can hedge several years of output (Barrick, ep 101). Thirty million could be a three-year hedge | FIX | Ten million in all (F3) |
| 6 | "If nearly everyone is long" | Contradicts tool one and the ep 101 checkpoint. Only one group can be nearly all long | FIX | "nearly all the funds" (F4) |
| 7 | "plus five to minus five ... fifty to forty" | Check 7: four numbers in one sentence | FAIL | Split (F5) |
| 8 | "There's nothing new to learn today" | Contract expiry is new here | FIX | F6 |
| 9 | Quiz 3: "a fund buys", "nothing on the other side" | The episode teaches that you can't know that from the label | FIX | Say it in the question (F7) |
| 10 | Quiz 2 | Same question as ep 102 (hedge funds net short: what do you know for certain about everybody else?) | FIX | New question (F8) |
| 11 | Oil at 80 and 100; H4 hedge logic; interview "futures only"; asset managers long | Logic correct; asset managers net long 899,685 on 21 Dec | PASS | |
| 12 | Counter-view, teaser (RM-3), closing line, no personal data | Checked against rates-series/PLAN.md and ep 131 | PASS | |

## Check 6
| Question | Concepts needed | Grade, episode | Result |
|---|---|---|---|
| H1, H2, H3 | 497, 496, 511, 514 | FULL 101, 106; tools repeated | PASS |
| H3 part 2, H4 | 498 | FULL 101; repeated | PASS |
| Interview | 497, 498, 511, 512, 514 FULL; "Did a contract end that week?" also needs 556 expiry | 556 graded LIGHT | FAIL: the script has definition, how it works and two examples, so grade row 556 FULL in LEDGER.md and add it to notes (F9) |
| Quiz 1 | 497 | FULL 101; close to ep 101 Q3 but asks for both reasons | PASS |
| Quiz 2 | 496, 497 | FULL, but a repeat of ep 102 | FIX (F8) |
| Quiz 3 | 498 | FULL 101 | PASS after F7 |

## Not proven (change nothing)
- The interview is close in idea to the ep 107 question on net short hedge funds; acceptable in a practice review.
- The 21 Dec S&P net short (-376,183) is back in the late September to early November range (about -371,000 to -415,000). It would support headline 1, but is not needed.

## Round 2 (31 Dec 2026)
Script fixes F1 to F4 and F6 to F8 are applied correctly. One FIX remains (F5): three numbers in one sentence.
- Old: "Going from plus five to minus five is a step of ten. Going from fifty to forty is the same step."
- New: "Going from plus five to minus five looks special. But going from fifty to forty is a step of exactly the same size."
- F9 (row 556 FULL, notes) is done.
