# Critic report, ep 110 (23 Dec 2026, round 1): 2 FAIL, 3 FIX. Build blocked.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Step 8: "American G D P fell in the first two quarters of that year." | Out of date. BEA's Sept 2024 revision moved Q2 2022 from -0.6% to +0.3% (Q1 about -1.0%). Notes cite the 2022 estimate only. https://www.axios.com/2024/09/26/2022-recession-gdp-revision | FIX | (a) old: "American G D P fell in the first two quarters of that year." new: "In the summer, the official figures said that American G D P had fallen two quarters in a row." (b) old: "Two weak quarters are a rule of thumb, and not the definition." new: "Two weak quarters are a rule of thumb, and not the definition. And the figures themselves changed. Two years later they were revised, and the second quarter turned into a small gain." Add the source to notes.md. |
| 2 | Step 5: "Energy companies gained more than half in one year, because they were selling exactly what was scarce." | +65.4% confirmed (Nasdaq). The "because" has no source in notes.md. | FAIL (cause) | new: "Energy companies gained more than half, in a year when oil and gas were scarce." |
| 3 | Step 6 question asks for a reason "that has nothing to do with" interest rates | The energy, war and safe-dollar reasons for a currency have no TAUGHT.md row, and the question has no cue. | FAIL (check 6) | old: "Give one reason that has to do with interest rates, and one that has nothing to do with them." new: "America raised its rate earlier and faster than Europe. What does that do to the euro, and why?" Then old: "Interest rates first. America raised its rate earlier and faster. So a dollar in the bank earned more than a euro, and money moved to where it earned more. And the other reasons:" new: "It pushes the euro down. A dollar in the bank earned more than a euro, and money moved to where it earned more. But there were other reasons too." and old: "Europe had to buy" new: "Europe had to buy" as a new sentence. |
| 4 | Step 2: "After the pandemic, many goods were scarce, while people had money to spend." | Given as a cause of EURO core. The only source in notes is the Fed statement, about the US ("supply and demand imbalances related to the pandemic"); the cited ECB release does not say it. | FIX | old: "And energy was not the only cause. After the pandemic, many goods were scarce, while people had money to spend." new: "And energy was not the only cause. In America, the Federal Reserve also pointed to supply and demand that were still out of balance after the pandemic." |
| 5 | Step 7: "announces large tax cuts, without saying how it will pay for them" | IFS, same day: the plan was to borrow, with no OBR forecast published. https://ifs.org.uk/articles/mini-budget-response | FIX | new: "announces large tax cuts, paid for with borrowed money, and without the usual independent forecast." |
| 6 | 2022: shares -18, bond -18, mix -18; 2008: mix -14, shares -37 | Recomputed from ep 035 data: -18.04, -17.83, -17.96; -13.89, -36.55 | PASS | |
| 7 | Loss smaller in euros | -18.04% at 1.137 to 1.07 = about -12.9% | PASS | |
| 8 | Three quarter-point rises expected; 4.25 points delivered; yield about 1.5 to 3.9 | Nasdaq: three 25 bp, 425 bp, up 237 bp to 3.88% | PASS | |
| 9 | Technology shares did worse, linked to rates | Nasdaq says so | PASS | |
| 10 | Euro 1.14 to 0.96, 20-year low, more than half of surveyed economists | CEPR: 1.137, 0.960 on 27 Sep, 56% | PASS | |
| 11 | Euro area 10.6, energy 4.44 points, core 5.0 | Eurostat | PASS | |
| 12 | Deposit rate 2% by year-end | ECB, 15 Dec 2022 | PASS | |
| 13 | UK spiral, Bank of England 28 Sep, limited time | BIS Quarterly Review, Dec 2022 | PASS | |
| 14 | Formulas, numbers per sentence, ending, advice | Read through | PASS | |

US CPI, unemployment and the Fed's December range were not re-fetched; they agree with the sources named in notes.md as far as I know.

| Question | Concepts | Grade | Result |
|---|---|---|---|
| Step 1 | Inelastic demand | 458 FULL ep 094 | PASS |
| Step 2 | Core, leak | 492 FULL ep 100 | PASS |
| Step 3a, 3b, Quiz 1 | Second round; surprise | 504, 503, 258 FULL | PASS |
| Step 4, Quiz 2 | See-saw | 32 FULL, cue given (row 33 LIGHT, but the answer explains it and the question does not need it) | PASS |
| Step 5 | Far-future profits | 169 FULL | PASS |
| Step 5 mix | Cushion | 193 is still LIGHT in TAUGHT.md; ep 109 teaches it in full. Upgrade the row when 109 is logged | PASS |
| Step 6 | Rate gap; non-rate currency reasons | 504 FULL; second part missing | FAIL (#3) |
| Step 7, Quiz 3 | Leverage, margin call | 426, 427 FULL ep 087 | PASS |
| Step 8 | NBER definition | 468 FULL ep 095 | PASS |
| Interview | All of the above | Safe-dollar reason is explained in step 6 | PASS |

## Not proven (change nothing)
- "Nobody doubted that the British government would pay" is absolute and unsourced; "Few people doubted" is safer.
- "Economists still argue" about supply versus demand has no source in notes.md; add one.
- BIS notes that pension funds' net worth improved overall as rates rose. The script's problem was cash, not solvency, so it is not wrong.

## Round 2 (23 Dec 2026, changed lines only): PASS
- Rows 1 to 5 applied, correct, read well; sources added to notes.md. "Few people doubted" and the supply/demand source also done. Recap, quiz and interview stay consistent.
- Row 193 must read FULL in TAUGHT.md (parent is upgrading it).
