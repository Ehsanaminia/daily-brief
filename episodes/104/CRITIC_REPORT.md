# Critic report, ep 104 (round 1, fresh agent)
Overall: **FIX** (2 lines in script.txt). No FAIL.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | ECB pays 2.75% from 23 Dec, 2.5% before; raised last week | ECB release 17 Dec 2026: +25 bp, deposit facility 2.75%, "with effect from 23 December 2026" | PASS | |
| 2 | Fed raised its range on 9 Dec to 4 to 4.25% | Fed release (IORB 4.15%, unanimous) and press headlines on the statement | PASS | |
| 3 | Policy rate works like a floor (town hall, 3% vs 2.5%) | St. Louis Fed, Page One Economics Feb 2026 | PASS | |
| 4 | "that becomes the floor for all short rates" | Too strong. ECB Economic Bulletin box 1/2026: money market rates "can settle moderately lower than the central bank deposit rate, as has been the case in the euro area over recent years". ECB euro money market study: most €STR volume comes from parties without access to the deposit facility | FIX | "So in short: a central bank pays a rate on parked money, and other short rates stay close to it." |
| 5 | Long rate = roughly the expected average short rate plus an extra | San Francisco Fed: expectations plus a risk premium | PASS | |
| 6 | US 30-year mortgage 7.23%, then 7.15% a week later | Freddie Mac release, 17 Dec 2026 | PASS | |
| 7 | Reasons for the fall: hike expected and mostly priced in; money moved to safer assets | MPA article (Yun, NAR). prices.csv US10Y: 5.004 on 8 Dec, 4.937 on 9 Dec, 4.839 on 15 Dec, so "slipped" holds | PASS | |
| 8 | "The same trade report said" | No trade report was mentioned before, so "the same" points to nothing for a listener | FIX | "And a mortgage trade magazine reported that ten-year yields had slipped, as investors moved from shares to safer investments." |
| 9 | Checkpoint: quarter point when half was expected, yields probably fall | Logic correct, hedged | PASS | |
| 10 | Transmission chain | ECB transmission page: bank rates, asset prices, exchange rate, demand | PASS | |
| 11 | Loan of 300,000: 9,000 vs 15,000, gap 6,000 | Recomputed; interest only, stated in notes | PASS | |
| 12 | Lags: economy up to two years, inflation one to three years or more | San Francisco Fed, same wording | PASS | |
| 13 | ECB aim: limit spread of energy prices | Release: "contain the pass-through from higher energy prices to broader inflation" | PASS | |
| 14 | Counter-view: Friedman, long and variable lags, steady rule; ECB "long, variable and uncertain" | St. Louis Fed 2023; ECB page. Fair | PASS | |
| 15 | Hard-lesson load, max two numbers a sentence, no formula | 3 ideas, each with picture, definition, mechanism, two examples, why it matters, short recap; checkpoint; final recap; one researcher named | PASS | |
| 16 | Recap, teaser, ending, advice, personal data | Recap matches ep 100; teaser matches ep 105; disclaimer present | PASS | |
| 17 | meta.json and LEDGER.md rows 502 to 505 | Match the script; FULL grades earned, Friedman LIGHT is honest | PASS | |

## Check 6: questions
| Question | Concepts needed | Grade and episode | Result |
|---|---|---|---|
| Checkpoint | surprise; long rates look ahead | row 258 FULL, ep 043; 104 idea 2 | PASS |
| Interview | short vs long rates, priced in | FULL, 104 ideas 1 and 2 | PASS |
| Q1 | policy rate as a floor | FULL, 104 | PASS |
| Q2 | long rate as average of expected short rates | FULL, 104 | PASS |
| Q3 | transmission lag | FULL, 104 | PASS |
| Q4 | only surprises move prices | row 258 FULL, ep 043, cue given | PASS |

## Not proven (change nothing)
- In America the floor rate (IORB, 4.15%) sits inside the target range; the script speaks only of the range.
- The "something extra" for long bonds can be negative at times, so Q2 is "probably", as the script says.
- The shower picture is often credited to Friedman himself ("fool in the shower"); the script does not credit it.
- About 1,960 spoken words, inside the soft limit.


## Round 2
**PASS.** Rows 4 and 8 are applied word for word and read correctly in context. LEDGER.md quotes are in the script; meta.json matches it. No new issue.
