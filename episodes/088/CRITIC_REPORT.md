# CRITIC REPORT, ep 088 (DC-03 AOL and Time Warner), round 1, Sat 19 Dec 2026
Critic: fresh agent; it did not write the script. Inputs: script.txt, notes.md, meta.json, LEDGER.md, TAUGHT.md, CURRICULUM.md s7 and line 69.

**Overall: 2 FIX, 0 FAIL. The build is blocked until the writer fixes both.**

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "On the tenth of January, two thousand ... all in shares ... valued at about three hundred and fifty billion dollars on the day ... about fifty-five percent ... about forty-five percent" | AOL/TW joint press release, Form 425 (SEC EDGAR, tier 1), quoted in notes: "all-stock combination valued at $350 billion", 55/45 split | PASS | — |
| 2 | "completed a year later, in January two thousand and one" | AOL Time Warner 10-KT405 FY2000 (tier 1): consummated 11 Jan 2001 | PASS | — |
| 3 | "A O L was worth more than one hundred and sixty billion ... Time Warner ... about eighty-three billion" | CNN Money 10 Jan 2000: AOL "market value of more than $163 billion"; TW "$83 billion market capitalization". Consistent with the S-4 prices (AOL 73.75 dollars, TW 64.75 dollars at the 7 Jan 2000 close) | PASS | — |
| 4 | "The offer valued Time Warner at about one hundred and sixty-five billion dollars, about double its market value." | **The premium is wrong.** AOL Time Warner Form S-4 (SEC EDGAR, tier 1, https://www.sec.gov/Archives/edgar/data/0001105705/000095013000000607/0000950130-00-000607.txt), Market Price Information: on 7 Jan 2000 AOL closed at 73.75 dollars and TW at 64.75 dollars. The S-4 gives an equivalent per-share value of about 110.63 dollars for a TW share (1.5 × 73.75). That is about 71% above 64.75 (my recomputation: 1.709x), not "about double". CNN's 164.75 bn total appears to use a fully diluted share count, while the 83 bn is the basic market cap, so the two figures don't compare like for like. The ratio of 2 is an artifact of that mismatch, and it is backed only by tier 2 press. | **FIX** | Replace with: "On the last trading day before the deal, the offer was worth about seventy percent more than Time Warner's own share price." Also in meta.json, replace "offered about 165 billion in stock for Time Warner, about double its market value (takeover premium)" with "offered Time Warner's owners shares worth about 70% more than their market price (takeover premium)". In notes.md and LEDGER.md (takeover premium row and glossary), replace "about 165 bn vs about 83 bn, about double" with "about 71% premium per share: 1.5 × 73.75 = 110.63 vs 64.75 dollars at the 7 Jan 2000 close, Form S-4". |
| 5 | "A O L's stock price made it worth twice as much as Time Warner, with less than half the cash flow" (NYT 2010) | Attributed to the NYT. It agrees with 163 bn vs 83 bn (about 2x) | PASS | — |
| 6 | "Remember from the lesson on new shares: when managers choose to pay with shares, it can hint that they think their shares are expensive." | TAUGHT row 371 (ep 071) taught that **selling new shares** for money signals overvaluation (Myers-Majluf). Paying for a deal in shares was not taught there. It is a fair extension (Travlos 1987, in notes), but the line credits the earlier lesson with something it never covered. Check 5 (teaching accuracy). | **FIX** | Replace with: "Remember from the lesson on new shares: when managers choose to sell new shares, it can hint that they think their shares are expensive. Paying for a company with shares can send the same signal." |
| 7 | Stock-as-currency example (priced 200, worth 100; pay 150 m face = 75 m real for a 100 m firm; honest prices: 50 m overpaid) | Recomputed: 150 × 100/200 = 75; 100 − 75 = 25 m gain to the buyer's owners; 150 − 100 = 50 m. Mechanism correct (Shleifer-Vishny 2003; CFA L1 Corporate Issuers) | PASS | — |
| 8 | Synergy definition and examples (10 + 10, promise 30, delivers 22 → 8 never came) | Row 268 FULL ep 045; arithmetic correct | PASS | — |
| 9 | "Within weeks of the announcement, the Nasdaq ... peaked, in March two thousand"; recession in 2001 | Nasdaq Composite record close 10 Mar 2000 (FRED NASDAQCOM, tier 1), about 8.5 weeks after 10 Jan; NBER: recession Mar to Nov 2001 (tier 1) | PASS | — |
| 10 | "only three percent of Americans had broadband" (Fortune) | Fortune 10 Jan 2015: "half the country had Internet access, yes, but only 3% had broadband". Attributed to Fortune on air; "Americans" is a fair reading of "the country" | PASS | — |
| 11 | Culture clash (Fortune) | Fortune: "problematic from the get go"; AOL people "horrified" the "more staid and corporate Time Warner side". Attributed as a judgment | PASS | — |
| 12 | Goodwill definition (named assets minus debts at what they are worth; the rest is goodwill) | ASC 805 / IFRS 3; CFA L1 FSA. "Debts" stands in for liabilities, an acceptable simplification at beginner level | PASS | — |
| 13 | "Under the American accounting rule that took effect in two thousand and two, goodwill is not slowly used up ... every year ... test ... loss ... no cash" | SFAS 142 (FASB), effective for fiscal years beginning after 15 Dec 2001: no amortisation, tested at least annually, non-cash charge to earnings | PASS | — |
| 14 | Goodwill example (100 paid, 40 net assets → 60; later worth 70 → 30 written off) | Correct with net assets unchanged (assumption in notes); also correct under the one-step test of ASU 2017-04 | PASS | — |
| 15 | "loss of about ninety-nine billion dollars, the biggest annual loss of any American company until then ... about fifty-four billion early in the year, when the new rule started ... about forty-five billion at the end of the year" | CNN Money 30 Jan 2003: net loss "a corporate record $98.7 billion", Q4 write-off 45.5 bn, 54.2 bn charge earlier in the year; 10-K 2002 (tier 1): 54.2 bn = cumulative effect of adopting FAS 142. Fortune: "nearly $99 billion". Rounding correct | PASS | — |
| 16 | 2009 spin-off, "one A O L share for every eleven Time Warner shares" | Time Warner 8-K Ex. 99.1, 10 Dec 2009 (tier 1): effective 9 Dec 2009, 1 for 11 | PASS | — |
| 17 | "about one-seventh of what they were worth on the day of the merger" (NYT 2010) | Arango, NYT 10 Jan 2010; attributed and dated | PASS | — |
| 18 | Counter-view: Shleifer and Vishny 2003 | JFE 70(3) 2003; DASH PDF s5.2: "A classic merger of this period"; "the attempt by the management of overvalued AOL to buy the hard assets of Time Warner"; acquirer returns "poor" but "not as negative as they would have been had the acquisitions not taken place"; fn 3: "a disaster for the shareholders of Time Warner who kept the AOL stock". Summary is fair, hedged ("in their view", "probably"), and not reduced to a single cause (check 9) | PASS | — |
| 19 | Check 4, strongest counter-view | Shleifer-Vishny is the best-known academic view and the script states it fairly. Other views (execution failure, Time Warner Cable's later value) are not needed for a level 1 lesson | PASS | — |
| 20 | Check 3, causes | Every reason for the failure is attributed to a source (Fortune, NYT, Nasdaq/NBER data); no unsourced market-move claims | PASS | — |
| 21 | Check 7, mechanisms, not math | No spoken formula; at most two numbers per sentence (checked every sentence); examples use round numbers with the result stated | PASS | — |
| 22 | Check 8, language | No typos found; "A O L", "C N N" spelled out for TTS; numbers in words | PASS | — |
| 23 | Check 9, statistical precision | No named performance statistics or confidence ranges | PASS | — |
| 24 | Primer (CURRICULUM line 69) | Share (row 14 FULL ep 002); paying in shares shares the risk (row 269 FULL ep 045); about 75 words, about 30 s; back-reference only | PASS | — |
| 25 | Forward links / teaser | Teaser names only ep 089, review of the week (STATUS.md line 112). The spin-off is described without pointing to DC-08 | PASS | — |
| 26 | Check 10, rules | No buy advice; no current prices; ends with "Educational, not financial advice."; no personal data | PASS | — |

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint 1 / Q1 (overpriced shares, who wins) | Stock as currency; takeover premium | New, FULL in 088 Idea one (definition, mechanism, two examples). LEDGER row valid once fix #4 is made | PASS |
| Checkpoint 2 / Q2 (two of three reasons) | Synergy; crash, broadband, culture | Row 268 FULL ep 045, re-explained today; reasons FULL in 088 Idea two | PASS |
| Checkpoint 3 / Q3 (100 vs 40 → goodwill; write-down, no cash) | Goodwill; impairment, non-cash | New, FULL in 088 Idea three (guitar picture, definition, mechanism, two examples) | PASS |
| Q4 (why TW owners shared the collapse) | Paying in shares shares the risk | Row 269 FULL ep 045 (outside the 4-episode window), but the question gives a one-sentence cue and the primer repeats it today | PASS |
| Interview (goodwill write-down: tells / doesn't tell) | Goodwill, impairment non-cash, synergy, payment in shares shifts the loss | New FULL 088; rows 268 and 269 FULL ep 045, re-explained or primed today | PASS |
| LEDGER grades | Spin-off LIGHT; cash flow MENTIONED; goodwill, impairment, stock-as-currency, takeover premium FULL | Match the script. Only the takeover premium row's example needs the number fix (#4) | PASS (after #4) |

## "Not proven" objections (they change nothing)
- "Broadband came from cable and phone companies, which competed directly with A O L": after the deal, AOL Time Warner itself owned Time Warner Cable, which adds nuance. The line is still supported by the 2002 10-K competition text.
- "Within weeks" for an 8.5-week gap is loose, but acceptable.
- CNN's 164.75 bn offer value isn't wrong as a total, but once fix #4 is made it should not sit next to the 83 bn basic market cap.

## Round 2 (fresh critic, 18 Dec 2026; changed lines only)
| Round-1 FIX | Where now | Result |
|---|---|---|
| 4 Premium | script line 23, exact wording, one number; "about seventy percent" agrees with notes.md line 20 (1.5 x 73.75 = 110.63 vs 64.75 = 71%, Form S-4), meta.json ("about 70% more than their market price"), LEDGER row 4 and glossary line 14. 165 bn no longer spoken; notes line 10 annotates why. Flows into "That extra amount ... takeover premium" | PASS |
| 6 Share-issue signal | script line 29, exact wording; now matches row 371 (ep 071) and notes line 20 | PASS |

No other "double"/165 bn premium claim remains (Q1 "double" is the hypothetical overpricing, fine).

**Round 2 verdict: PASS.**
