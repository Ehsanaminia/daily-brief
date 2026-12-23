# Critic report, ep 112 (Thursday review), round 1: FIX (2 FAIL, 4 FIX)

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L61 "...depends mostly on its own test results, and hardly on the market." Answer: Treynor | Hardly any market link = beta near zero, exactly the case where ep 039 (L57, Q3) and TAUGHT row 244 say Treynor explodes and "gives nonsense" | FAIL | "Its price moves with the market about as much as other shares do. But on top of that, it jumps with every test result." |
| 2 | L87, L91 why a sponsor in quiet but not busy shares | Same question and same answer as ep 084 Q3 (L29, L33) | FAIL | New question and answer, see final list: sponsor quoting 5 / 15 euros (max spread, ep 076) |
| 3 | L111, L115 three free apps, what did he forget | Same as ep 078 Q2 (two zero-commission apps, answer: the price you get) | FIX | New question and answer: "one cent better than the public quote" |
| 4 | L91 "there's always someone to trade with" | Ep 076: at least 90% of continuous trading; ep 084: a contract makes it "more likely". Contradicts L83 "most of the trading day" | FIX | Solved by fix 2 |
| 5 | L71 runners, minutes per kilometre | A per-unit ratio is the picture of Sharpe. M-squared stretches both to one distance and compares the results | FIX | "You ask: at the same pace, what would the first one's time be over ten kilometres? Then you compare two times." |
| 6 | L127 "you give up the higher interest that you're being paid now" | A bond already held keeps its old coupon; what rose is its yield at today's lower price | FIX | "you sell at the low price, and you give up the higher yield that bonds offer from here." |
| 7 | 26 losing share years, bond up in 21; 2022 -18.04 / -17.83; 2008 bond +20.1 | Recomputed from the arrays in ../035/frontier_calc.py: 21/26 = 81% | PASS | |
| 8 | 2022 one of the worst years for the mix | 60/40: 1931 -27.33, 1937 -20.65, 2022 -17.96: third worst of 98 | PASS | |
| 9 | Sharpe: five points to two | 6-1, 6-4. Falls with unchanged swing | PASS | |
| 10 | 2%, speed limit, cushion re-explanations and pictures | Match ep 109 | PASS | |
| 11 | Sharpe and Sortino/Treynor definitions, taxi and drummer pictures | Match ep 111 | PASS | |
| 12 | Stop-loss, stop-limit, theatre picture | Match ep 077 | PASS | |
| 13 | Price improvement, simultaneous-order study | Match ep 078 and its notes | PASS | |
| 14 | Max two numbers per sentence, no spoken formula, no product advice, ending, teaser vs ep 113 | Read | PASS | |

| Question | Concepts needed | TAUGHT.md grade and episode | Result |
|---|---|---|---|
| 1 Rate near zero | 494 | FULL ep 109 (upgrade in ../109/LEDGER.md) | PASS |
| 2 Good news, bonds fall | 485 | FULL ep 109 (same) | PASS |
| 3 Two headlines | 193 | FULL ep 109 (same) | PASS |
| 4 Safe rate rises | 125 | FULL ep 039, replay 111 | PASS |
| 5 Sharpe or Treynor | 125, 244 | FULL ep 039, replay 111 | FAIL (row 1) |
| 6 M-squared | 245 | FULL ep 039, replay 111 | PASS |
| 7 Designated sponsor | 390 | FULL ep 076 | FAIL: repeat (row 2) |
| 8 Gap below both orders | 400 | FULL ep 077 | PASS |
| 9 Three free apps | 408 | FULL ep 078 | FIX: repeat (row 3) |
| Interview | 193 | FULL ep 109 | PASS after row 6 |

Not proven objections (change nothing):
- Question 3 overlaps with ep 109 Q3 on the inflation half, but the comparison of two days is new.
- TAUGHT.md itself still shows rows 193, 485 and 494 as LIGHT; the ep 109 ledger must be merged.
- Counter-view: the strong cushion belongs mostly to the years after 2000. Ep 109 says so; the model answer's "not against every storm" is fair.
- No web calls were made; definitions were checked against the lessons and their notes.

## Round 2 (23 Dec 2026, changed lines only): 1 FIX
- Rows 1, 3, 4, 5, 6 applied, correct, read well. PASS.
- Row 2: new question applied and correct (ep 076 lines 87, 99: minimum size, maximum spread).
- **FIX, sponsor cue (check 6, caused by the new question).** The reminder names only "most of the trading day", so a listener going by it would answer "yes, promise kept". Ep 076 is more than 4 episodes back, so a cue is needed. Old: "They promise to show a buying and a selling price for most of the trading day." New: "They promise to show a buying and a selling price for most of the trading day, and there are rules for how good those prices must be."
- Rows 193, 485, 494 must read FULL in TAUGHT.md (parent is upgrading them).
