# Critic report: ep 141 = RM-5 (for Sat 2 Jan 2027)
Result: **blocked until the FIX rows are applied**. 0 FAIL, 5 FIX. No quiz, checkpoint or interview: by design, not flagged.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | S30, line 155. Old: "People see that inflation is falling, so they expect cuts. On average, the road falls from three to two and a half." | Missing step. The one-night rate is now 3.5; cuts back to 3 would leave the road at 3 or above. An average of 2.5 needs cuts to below 3, and the script never says so. | FIX | New: "People see that inflation is falling, and that the high rate is slowing the economy. So they expect cuts, and later on a rate well below three. On average, the road falls from three to two and a half." |
| 2 | S30, line 187. Old: "As long as the government pays, you get your hundred back." | Inflation is at four in this story; the purchasing-power warning is dropped. Same point as ep 136 critic fix 7; eps 131 and 136 both give the warning. | FIX | New: "As long as the government pays, you get your hundred back. How much it will buy by then is another question." |
| 3 | S28, line 101. Old: "They aren't sure about a cut. But they think it's very likely." | Unexplained jump: why does 2.8 mean "very likely"? The quarter-point step is only in notes.md. | FIX | New: "A cut of a quarter point would bring the rate to two point seven five. Two point eight is already close to that. So they aren't sure about a cut, but they think it's very likely." |
| 4 | S28, line 111. Old: "That's how you can read the road before the central bank acts." | The road is defined as the ten-year average. The example's futures cover the next months only. | FIX | New: "That's how you can read the next stretch of the road before the central bank acts." |
| 5 | S29, line 117. Old: "oil suddenly costs half as much again" | Means +50%, but heard once by a non-native listener it sounds like "half the price", the opposite. | FIX | New: "oil suddenly costs fifty percent more" |
| 6 | Bond prices | Recomputed (4% yearly coupon, 10 years): 3% 108.53; 3.5% 104.16; 3.7% 102.47; 4.5% 96.04; 5% 92.28; 5.5% 88.69. Match the script, and eps 121, 131, 136 where they overlap | PASS | |
| 7 | Sums | 2.5+1.2=3.7; 4.2+1.3=5.5; 100-3=97; 100-97.2=2.8; 100 m hedge: -7.7 / +8.5 m, "about eight" | PASS | |
| 8 | S25, 5 March 2025 | dpa-AFX fetched: future -1.23% in the afternoon, yield +0.29 to 2.77%. IFR fetched: about 30 bp. Consistent with ep 121 | PASS | |
| 9 | S28, 1 Aug 2025 | Reuters/Kitco fetched: 73,000 vs 110,000; -258,000 revisions; two-year 3.951 to 3.753%; odds 38% to 81%. September 2025 cut: ep 136 notes, not re-fetched | PASS | |
| 10 | S29, spring 2026 | macro.csv, 27 Feb to 27 Mar: two-year 3.38 to 3.88, ten-year 3.97 to 4.44. Fortune fetched: held 18 March, implications "uncertain", Brent 72 to above 109. Inflation worry as the cause: ep 125 notes; search results also show headlines (Bloomberg 20 March, Euronews 26 March; articles not opened). Fortune itself doesn't mention Treasury yields | PASS | |
| 11 | Mechanisms: bond future follows price, hedge, missed gain, daily cash, oil shock both ways | Sound; match PLAN 25 to 30 and ep 101 | PASS | |
| 12 | Recalls: scenarios 3, 21, Anna/Ben/Clara, 23 Dec client | Match eps 121, 136, 131, 107 | PASS | |
| 13 | Load, rules, voice, teaser | Three new ideas, each with a worked story; recap present; no spoken calculation beyond the series' own sums; FP-3 basis trade is on SCHEDULE for 3 Jan; closing line present | PASS | |

Check 6 table: no questions in this episode, so nothing to grade.

Not proven (change nothing):
- A hedged bond also gives up most of "the extra", so the missed gain isn't the whole price of a hedge.
- Futures prices can contain a small premium, so they aren't a pure forecast.
- S25: in March 2025 it was the parties forming a government that announced the plan (ep 121 says so); "Germany had announced" is loose.
- S28: "agree today on what the one-night rate will be" is loose; the contract fixes a price, not the actual rate.
- The "100 minus the rate" quotation has no URL in notes.md; standard CME convention, not re-fetched.

## Round 2 (changed lines only)
**PASS.** All five replacements are in the script. 2.8 against 2.75 fits the 80% in notes.md; the road to 2.5 now follows from a later rate well below three; no contradiction elsewhere. No remaining fix.
