# Critic report, ep 105 (round 1, fresh agent)
Overall: **FAIL** (1 FAIL, 7 FIX in script.txt; matching lines in LEDGER.md and notes.md).

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Line 83: government 4% to 3%, company bond 6% to 5%, offered as the example of a shrinking credit spread | Recomputed: the spread is 2 points before (6 − 4) and 2 points after (5 − 3). It does not shrink, so the example contradicts line 81, Q4 and LEDGER row 509 | **FAIL** | "Now the company bond at six looks generous, so people buy it, until it pays perhaps four and a half. The extra yield was two points, and now it's one and a half." |
| 2 | Line 27: "Prices in shops only rise if people and companies also borrow and spend more." | Too strong: ep 104 teaches that energy shocks lift prices, and line 29 names idle factories | FIX | "For QE to lift prices in the shops, people and companies also have to borrow or spend more." |
| 3 | Line 125 (Q2 answer): "It stayed in the banks' accounts ... Shop prices only rise if people and companies borrow and spend more." | Same "only". Also hides the deposit that line 25 says the seller receives (Bank of England QB 2014 Q1: QE creates new deposits and new reserves) | FIX | "The banks got reserves, and nobody can shop with those. The sellers got cash, but mostly moved it into other investments. For shop prices to rise, people and companies also have to borrow or spend more." |
| 4 | Line 51: "had been shrinking its holdings for almost two years" in September 2019 | FEDS Notes, 27 Feb 2020: runoff from October 2017, concluded August 2019. It had already stopped | FIX | "By September twenty nineteen, America's central bank had shrunk its holdings for almost two years, and had just stopped. One Monday that month, companies had to pay their taxes, and new government bonds had to be paid for." |
| 5 | Line 49: "Reserves drop by about the same amount." | Not what happened in the last US QT: Powell, 14 Oct 2025, footnote 20: reverse repo balances absorbed the runoff at first and reserves changed little | FIX | "In this simple picture, reserves drop by the same amount." |
| 6 | Line 95: "it lowered the ten-year yield by ..." | Gagnon et al. 2011: 30 to 100 bp is the ten-year **term premium**, not the yield. Ep 104 taught it as the extra for tying up money | FIX | "They looked at ten-year bonds, and at the extra that investors want for tying up money for so long. They found that it fell by somewhere between three tenths of a point and one full point." |
| 7 | Line 95: "They said that this overstates it: the effects were modest" | NBER w24687 attacks the consensus of about 100 bp, not this study's range; its wording is "more modest and uncertain" | FIX | "They said that the common view overstates it: the effects were more modest, and tended not to last." |
| 8 | Line 77: "Professionals call this portfolio rebalancing." | Term is correct, but TAUGHT row 296 (ep 056, FULL) taught rebalancing as bringing the mix back to target. Two meanings, no warning | FIX | "Professionals call this portfolio rebalancing. Careful: here it doesn't mean bringing a mix back to its target. It means moving on to other assets." |
| 9 | QE rounds; 4.5 trn by 2014, "several times" pre-crisis; peak almost 9 trn; 6.5 trn at end of QT | CRS IF12147 (rounds, dates, 10 times at peak); sizes agree with notes.md; 4.5 trn is about 5 times | PASS | |
| 10 | 6.75 trn last week, bills | H.4.1, 17 Dec 2026: 6,749.7 bn; bills 598.9 bn | PASS | |
| 11 | Sept 2019: Monday tax and settlement, Tuesday above 5%, over twice the policy rate, same-morning operation, several causes | FEDS Notes: 16 and 17 Sep, SOFR above 5%, operation 9:30 AM | PASS | |
| 12 | ECB "measured and predictable pace" | ECB, 17 Dec 2026 | PASS | |
| 13 | S and P 500 up about two thirds during QT | 6,812.63 (prices.csv) / 4,101 = +66%, price only | PASS | |
| 14 | QE, reserves, QT definitions; bill purchases are not QE | CRS; St. Louis Fed, Feb 2026 | PASS | |
| 15 | Causes | 2010s inflation, pandemic, 2019 are sourced and hedged, apart from rows 2 and 3 | PASS | |
| 16 | Counter-view | Fair after rows 6 and 7 | PASS | |
| 17 | Max two numbers a sentence, no formula; hard-lesson structure, checkpoint, recap, no names | Checked | PASS | |
| 18 | Ending, advice, personal data; teaser for ep 106 | Matches the opening of ep 106 | PASS | |
| 19 | LEDGER.md row 509 "4/6% to 3/5%"; row 510 "on the ten-year yield"; notes.md "4%/6% to 3%/5%" | Follow rows 1 and 6 | FIX | "4/6% to 3/4.5%"; "on the ten-year term premium"; "4%/6% to 3%/4.5%" |

## Check 6: questions
| Question | Concepts needed | Grade and episode | Result |
|---|---|---|---|
| Checkpoint | QT | FULL, 105 line 43 | PASS |
| Interview | QT, reserves, ripple, Sept 2019 | FULL, 105 | PASS |
| Q1 | QE; see-saw | FULL, 105; row 32 FULL ep 003, re-explained line 21 | PASS |
| Q2 | bank reserves | FULL, 105 lines 23 to 27 | PASS (answer: row 3) |
| Q3 | scarce reserves | FULL, 105 line 51 | PASS |
| Q4 | credit spread; ripple | row 52 FULL ep 026, cue given; 105 | PASS once row 1 is fixed |

## Not proven (change nothing)
- Four new terms (QE, reserves, QT, portfolio rebalancing) sit inside three ideas; reserves has its own paragraph, so the load is acceptable.
- "Holdings" is used for total assets; stated in notes.md.
- The St. Louis Fed page as fetched gives 18 December 2025 for the end of the decline; CRS and the Fed's announcement support 1 December. The script's date stands.
- The 2022 S and P 500 close comes from notes.md (Kiplinger); News Lab data starts in October 2025.
- The teaser for the lesson after the holidays (budgets, deficits, debt) matches notes.md; CURRICULUM.md has no lesson-by-lesson list for W8 to confirm it.
- Length is about 2,120 words, inside the soft limit.


## Round 2
**FIX** (1 small line in LEDGER.md; script.txt, notes.md and meta.json PASS).

- Rows 1 to 8 are applied in script.txt and row 19 in LEDGER.md and notes.md. The credit spread example now shrinks (2 points to 1.5) and agrees with Q4.
- LEDGER.md row 510: the quote is not in the script word for word (the script says "So the direction is widely accepted."). Old: "The direction is widely accepted. The size is not." New: "the direction is widely accepted. The size is not."
