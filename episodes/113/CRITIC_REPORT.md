# Critic report, ep 113 (round 1, fresh agent)
Overall: **FAIL** (1 FAIL, 3 FIX in script.txt). Rest PASS.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Item 1: price = expected profits; record profit, falling share | Ep 002 line 35; ep 069 (only surprises move prices). Ep 029 asked about a warning for next year, ep 069 about profit exactly as expected; a missed hope is a different angle | PASS | |
| 2 | Item 2: definitions | Ep 024 line 31, same meaning | PASS | |
| 3 | Item 2 question: "fifty more years of data ... gets much narrower" | True only if you start with little data. With a century already in hand, fifty more years narrow the interval by only about a fifth, and ep 026 says even a century leaves a wide range | FIX | "You have ten years of data about shares. Now you collect fifty more. Which of the two ranges gets much narrower, and which one hardly changes?" |
| 4 | Item 3: history vs today's prices after a boom | Ep 026 lines 27 to 29 (Fama and French 2002): direction correct. But the premium is the return minus the safe rate. If safe rates fell while prices doubled, the premium from today's prices need not be lower | FIX | Add "and safe rates are where they were" to the question (text below) |
| 5 | Item 4: candle, long lower wick | Ep 032 line 47; new angle (the lesson had the upper wick) | PASS | |
| 6 | Item 5: daily vs yearly looking | Benartzi and Thaler 1995: loss aversion plus frequent evaluation. Question gives the needed fact; answer follows. 72 of 98 positive years agrees with a count of 26 negative S&P 500 years from memory (source not reopened) | PASS | |
| 7 | Item 6: red position | Ep 049 line 61; counter-case included. The answer needs diversification (ep 027), and the question gives no cue for it | FIX | Add a one-sentence cue; also "An insurance" -> "Fire insurance" (text below) |
| 8 | Item 7: two years of figures, whole cycle, annual reports | Same question and same answer as the review in ep 065 (lines 69 to 73): "A free site shows only two years of a company's accounts ... whole economic cycle." | FAIL | New question on the free official source (text below) |
| 9 | Numbers per sentence, formulas, language | No sentence above two numbers, no formula | PASS | |
| 10 | Rules, teaser, meta.json, LEDGER.md | Disclaimer last, no advice, no personal data, no unsourced market cause; Replay 2 is planned for Fri 25 Dec (STATUS.md) | PASS | |

## Exact replacement texts
**Row 3.** Old: "You collect fifty more years of data about shares. Which"
New: "You have ten years of data about shares. Now you collect fifty more. Which"

**Row 4.** Old: "Share prices have doubled in a few years, but profits have hardly grown."
New: "Share prices have doubled in a few years, but profits have hardly grown, and safe rates are where they were."

**Row 7a.** Old: "In a portfolio, the most expensive jar is the single position, judged alone."
New: "In a portfolio, the most expensive jar is the single position, judged alone. Remember: positions that don't move together make the whole portfolio calmer."

**Row 7b.** Old: "An insurance also looks like a loss in every year without a fire."
New: "Fire insurance also looks like a loss in every year without a fire."

**Row 8, question.** Old: "A free website shows you two years of figures for a company that builds trucks. Sales have risen strongly in both years. Why is that not enough to judge the company?"
New: "You need a long chart of German government bond yields. An expensive screen offers one. The Bundesbank, Germany's central bank, offers one for free. Why can the free one be the better choice?"

**Row 8, answer.** Old: the whole paragraph "Because trucks depend on the business cycle. ... and they are free too."
New: "Because the Bundesbank calculates those numbers itself. The screen only passes them on. At the source, you get a long history, and you can read exactly how the number is made. So what's missing in the free version? Mostly live prices and comfort. For a long chart, you don't need them. For a trader who acts within minutes, it would be the other way round."

**Row 8, recap.** Old: "And two good years are not a cycle."
New: "And free can be the better choice, if you know what's missing."

**notes.md, table row 7.** New: "| 7 | 050 | Free tier limits; primary source | 285 FULL; 283 FULL | free official data vs a paid screen |"

## Check 6: questions
| Question | Concepts needed | Grade and episode | Result |
|---|---|---|---|
| 1 | price = expected profits | row 22 FULL, 002; cue | PASS |
| 2 | confidence interval vs simulation range | row 184 FULL, 024; cue | PASS after row 3 |
| 3 | equity risk premium, two estimates | rows 187, 188 FULL, 026; cue | PASS after row 4 |
| 4 | candlestick | row 203 FULL, 032; cue | PASS |
| 5 | loss aversion | row 272 FULL, 048; cue | PASS |
| 6 | mental accounting; diversification | row 281 FULL, 049; ep 027, reviewed in 080 and 103; no cue | FIX, row 7 |
| 7 | free tier limits, business cycle | rows 285, 468 FULL; repeats ep 065 | FAIL, row 8 |

## Not proven (change nothing)
- Item 5: "for most people ... about twice": ep 048 said the ratio is typically about two and varies a lot from person to person. Same simplification as in eps 057 and 069.
- Item 4: a tiny body means the close is near that day's open, not always near yesterday's close, so the closing prices could still show a move after an overnight gap.
- Item 6 is close to ep 049's own quiz question 4. That was the lesson quiz, not a review episode.
- Item 3 is close to ep 080 (calm investors, high prices), but the comparison of the two methods is new.

## Round 2 (23 Dec 2026, changed lines only): PASS
- Rows 3, 4, 7a, 7b, 8 applied (question, answer, recap, notes row 7). Item 7 agrees with ep 050 (primary source, daily series calculated by the Bundesbank); the recap matches.
