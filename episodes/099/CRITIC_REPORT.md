# CRITIC REPORT, ep 099 (slot A, MM W8 #3 Long-run growth)

Critic: fresh agent, 21 Dec 2026, round 1. Read: script.txt, notes.md, LEDGER.md, meta.json, TAUGHT.md (relevant rows), ep 095 script, STATUS.md.

**Overall verdict: FIX. 1 FAIL, 4 script FIX, 1 notes-only FIX.** Everything else PASS.

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "You know the rule of seventy-two from episode six: divide seventy-two by the growth rate, and you get the years it takes to double." | Check 7: spoken formula (same type of line failed in ep 011). The results in the next sentences are enough. | FAIL | "You know the rule of seventy-two from episode six: it tells you roughly how long something takes to double." |
| 2 | "Potential growth means the speed an economy can keep up for a long time without overheating." | Checks 5 and 10: "overheating" is never explained in any earlier episode, TAUGHT.md or GLOSSARY.md, and it sits inside the definition of another new term. | FIX | "Potential growth means the speed an economy can keep up for a long time without prices starting to rise too fast." |
| 3 | "Ten years later it had doubled." | Check 2: 2,001.05 / 1,037.73 = 1.93, so +93%. notes.md itself says "about double". | FIX | "Ten years later it had almost doubled." |
| 4 | "So almost all of the growth came from getting more out of each hour." | Check 2: 2.3 / 2.7 = 85%; hours gave about 15%. "Almost all" overstates it. | FIX | "So most of the growth came from getting more out of each hour." |
| 5 | Ritter paragraph: "If anything, the link was slightly negative. ... not to the owners of today's shares." | Check 2: the correlation is -0.37 (p = 0.16). That is not "slight"; it is negative but not statistically reliable. Check 6: LEDGER row 489 claims FULL and the interview needs it, but the paragraph has a claim, a reason and a study, and no example that shows the mechanism. | FIX | See "Exact texts" below |
| 6 | "heavy investment was a big part of it" (South Korea) | Check 1: true, but notes.md cites only "standard growth theory". Source: Young, "The Tyranny of Numbers", NBER WP 4680: factor accumulation, including investment and education, explains most of the postwar growth of four economies including South Korea. https://www.nber.org/papers/w4680 | FIX (notes only) | Add this source to notes.md |
| 7 | Bundesbank: labour force about -0.3% a year; immigration no longer offsets; potential growth 0.4% | Press release of 18 Dec 2026 says all three; horizon 2026 to 2029, "next few years" fits | PASS | |
| 8 | Korea: about 1,000 dollars in 1960; above 37,000 in 2025; about +40% in 15 years | FRED: 1,037.73; 37,469.66; 37,469.66 / 26,623.05 = +40.7% | PASS | |
| 9 | US since end 2019: output 2.7%, hours 0.4%, productivity 2.3%; Q3 3.6% then 4.9% | BLS release of 8 Dec 2026 | PASS | |
| 10 | 1% about seventy years, 2% about thirty-six | Exact: 69.7 and 35.0 years | PASS | |
| 11 | Solow 1957: about seven eighths, forty years; share later shrank a lot | Crafts paper: 7/8, 1909 to 1949; Denison and Jorgenson-Griliches cut the residual | PASS | |
| 12 | Ritter: 16 countries, more than a hundred years; reasons (priced in, new firms, workers, customers) | Ritter 2005: 1900 to 2002; the paper gives these reasons, plus managers wasting profits | PASS | |
| 13 | Diminishing returns; labour productivity definition and its two sources | CFA Economic Growth refresher reading (capital deepening and technological progress); OpenStax ch. 20 | PASS | |
| 14 | Causes | Korea's slowdown is hedged as "one standard reason"; no market move is explained | PASS | |
| 15 | Load (hard lesson) | Three ideas, each with a picture, definition, mechanism, two examples and "so in short"; checkpoint and recap present; two researchers | PASS | |
| 16 | Numbers per sentence, language, rules | No sentence above two data numbers; about 1,870 words; no buying advice; closing line present | PASS | |
| 17 | Opening line and teaser | Match STATUS.md (The Flow from 22 Dec; ep 100 = CPI, PCE, HICP, core) | PASS | |

## Exact texts for row 5

Old: "If anything, the link was slightly negative. Why? Often the growth is already in the price you pay. And new growth often goes to new companies, to workers and to customers, not to the owners of today's shares."

New: "If anything, the link was negative, but too weak to be sure. Why? Often the growth is already in the price you pay. Picture two bakeries for sale. One grows fast, the other barely grows. Everyone can see it, so the fast one costs three times as much. You own the better bakery, but not always the better investment. And new growth often goes to new companies, to workers and to customers, not to the owners of today's shares."

LEDGER row 489: replace "link slightly negative" with "link negative but not statistically reliable" and add "two bakeries for sale" to the example.

## Table 2: questions (check 6)

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint | Diminishing returns | FULL, 099 idea two | PASS |
| Q1 | Labour growth, GDP | FULL, 099 idea one; row 462 (ep 095) | PASS |
| Q2 | Diminishing returns | FULL, 099 idea two | PASS |
| Q3 | Productivity and wages | FULL, 099 idea three | PASS |
| Q4 | Real vs money GDP | FULL, row 463 (ep 095), cue given | PASS |
| Interview, part 1 | Labour growth, diminishing returns, productivity | FULL, 099 | PASS |
| Interview, part 2 | Growth is not stock return; priced in | Row 489 is FULL only after fix 5; pricing in is row 258 (ep 043) and re-explained here | PASS after fix 5 |

Ledger rows 484, 486, 487 (FULL) and 485, 488 (LIGHT) match the script.

## Not proven (change nothing)
- A third baker sharing the same oven would also add less than the second. The script covers this by assuming "each worker makes the same as before".
- Education and skills also raise productivity. The script mentions education only in the counter-view.
- Strongest counter-view on Solow: Abramovitz and David argue that the usual method can understate technical change. "The exact share is disputed" is fair to both sides.

## Round 2
**PASS** (21 Dec 2026, changed lines only, read in context). All six findings are resolved: spoken formula gone, "overheating" replaced, "almost doubled", "most of the growth", Ritter wording plus the two-bakeries example, Young (NBER 4680) in notes.md. LEDGER rows 485 and 489 match the script. The interview's "no reliable link" agrees with the new wording. No new error.
