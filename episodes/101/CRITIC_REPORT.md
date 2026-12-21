# Critic report, ep 101 (round 1, fresh agent)
Overall: **FIX** (3 lines in script.txt, 1 in meta.json). No FAIL.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Futures recap; open interest = contracts open and not yet closed; longs = shorts | CFTC explanatory notes: "entered into and not yet offset"; "aggregate of all long open interest is equal to the aggregate of all short open interest" | PASS | |
| 2 | Open interest up / down / unchanged; Anna, Ben, Carl | Traced trade by trade: 1, 1, 0 | PASS | |
| 3 | "The balance shows up in the price, not in the count." | The count is what is balanced; the eagerness moves the price. The word contradicts the lesson. | FIX | "That eagerness shows up in the price, not in the count." |
| 4 | Netting: 10,000 and 4,000 = 6,000; close 3,000 shorts = 9,000; 40 and 30 = 10; Q2 = 3,000 | Recomputed | PASS | |
| 5 | Gold, 16 Dec: about 131,000 long, 24,000 short, net 107,000 | cot.csv 131,231 / 24,321 / 106,910; same values in the CFTC API. Wednesday date is right: twice-weekly reports (flow-001 notes, CFTC release 9336-26) | PASS | |
| 6 | Everyone else net short by the same number | Follows from row 1; spread positions (34,253) add equally to both sides | PASS | |
| 7 | Farmer: 200, falls to 150 or rises by 50, always 200; fund gains or loses 50 | Recomputed; logic matches the CFTC wheat farmer example. Basis risk ignored, stated in notes | PASS | |
| 8 | Barrick: almost 2 bn under water, Sep 2009; December quotes | F-10: 1.9 bn at 7 Sep 2009. Release of 1 Dec 2009: "completely unhedged" and "fully benefit" are both in the CEO's quotation | PASS | |
| 9 | "Barrick raised money from its shareholders and bought its way out." | It was a share offering to investors (3.9 bn) plus debt (1.25 bn), per the 1 Dec release | FIX | "Barrick raised money, mostly by selling new shares, and bought its way out." |
| 10 | "A miner that closes its hedge buys. In the statistics that looks like optimism from outside, and in this case the company said openly that it was." | The script says these were private contracts, so they are not in the futures statistics. Sentence is also hard to follow by ear. Optimism itself is sourced (F-10; CEO: "positive view on the gold price") | FIX | "A miner that closes a hedge like this has to buy gold, or deliver its own. From outside, that can look like optimism. And in this case it was: the company said openly that it had a positive view on the gold price." |
| 11 | Counter-view: one group per trader, an approximation | CFTC classification rules; fair to the hedger-as-speculator view (Working) | PASS | |
| 12 | Causes | Only cause given (Barrick's optimism) is sourced | PASS | |
| 13 | Max two numbers a sentence; no formula | Checked every sentence (the dance sentence repeats one number, fifty) | PASS | |
| 14 | Hard-lesson load (check 10) | 3 ideas; each has picture, definition, mechanism, two examples, why it matters, short recap; checkpoint; final recap; no researchers named | PASS | |
| 15 | meta.json: "why a net number can rise without a single new purchase" | Wrong: closing a short IS a purchase | FIX | "why a net number can rise without a single new long" |
| 16 | Teaser, rules, ending | Matches FP-2 and FP-3 in WRITER.md; disclaimer present; no advice, no personal data | PASS | |
| 17 | LEDGER.md rows 495 to 498 | Definition, mechanism and example are all in the script; numbers follow ep 100's rows | PASS | |

## Check 6: questions
| Question | Concepts needed | Grade and episode | Result |
|---|---|---|---|
| Checkpoint | market nets to zero, net long | FULL, 101 | PASS |
| Interview | hedge vs bet, short futures | FULL, 101 | PASS |
| Q1 | open interest | FULL, 101 | PASS |
| Q2 | net position | FULL, 101 | PASS |
| Q3 | net rises when shorts close | FULL, 101 | PASS |
| Q4 | short-sale loss without limit; hedge | row 424 FULL, ep 087, cue given; 101 | PASS |

## Not proven (change nothing)
- The gold long and short figures are the CFTC's outright columns; the group also holds 34,253 spread positions on each side. The net is unaffected.
- "So that nobody can walk away" is a simplification: margin covers a default, it does not prevent one.
- Length is about 2,090 words against the 1,700 to 1,900 target. Not a critic check.

## Round 2
**PASS** (21 Dec 2026, changed lines only, read in context). All four findings are resolved (three script lines, meta.json). The Barrick wording agrees with the figures in notes.md: 3.9 bn of new shares against 1.25 bn of debt. No new error.
