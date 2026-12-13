# CRITIC REPORT: ep 070 (Mon 14 Dec 2026, slot E spaced review), round 1

Critic: fresh agent, did not write the script. Inputs: `script.txt`, `notes.md`, `LEDGER.md`, `meta.json`; CRITIC.md; WRITER.md s2 (slot E); TAUGHT.md rows 79, 89, 93, 94, 96, 102, 117, 129, 130, 137, 266-278; source scripts and notes of eps 008, 009, 010, 011, 013, 014, 045, 048; D scripts 059, 060, 065 (and 051 for context); STATUS.md "Next episodes" and Atlas progress; REVIEW_LOG.md (empty table: nothing first, nothing named as the listener's).

**Overall verdict: NOT PASS** (2 FAIL, 6 FIX, 5 NOTE).

## Recomputed numbers (own script)
- Growing perpetuity, ep 008: 4 / (8% - 3%) = 80; 4 / (8% - 7%) = 400. Spoken "eighty ... four hundred": PASS.
- TWR, ep 009: sqrt(1.2 x 0.9) - 1 = 3.92% a year ("about four percent"): PASS. MWR: IRR of -1,000, -10,000, +10,080 = -7.7% a year ("about eight percent"): PASS. End value 10,080: PASS.
- Square root of time: 1% x sqrt(252) = 15.9% ("about sixteen percent"): PASS. sqrt(2) = 1.41 ("a bit less than one and a half"): correct, but see FIX 4.
- Bessembinder: 4/7 = 57.1% vs paper's 57.4% ("about four out of every seven", the paper's own wording): PASS.
- Bitcoin beta 1.414, correlation 0.486 (ep 014 notes): spoken "above one" and "loose": PASS.

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Item One, lines 5-11 (ep 045: who carries an overpayment, cash vs shares) | D-window rule (WRITER.md s2: skip anything D quizzed in the last 4 days). D 060 (12 Dec) interview Q3 model answer, ep 060 line 33: "How the deal is paid also matters. Paying in shares makes the sellers owners of the buyer, so they share the risk if the price was too high." TAUGHT.md row 269 itself lists "060 interview Q3" in its Later column. notes.md counts the same 060 Q3 as quizzing rows 268 and 270, but not 269: inconsistent. Asking the cash mirror of the same mechanism two days later is the same concept (row 269 is the only row that holds it). | **FAIL** | Remove item One; ep 045 waits for the E on Fri 18 Dec, like eps 049, 050, 055. See "Consolidated replacement" below. |
| 2 | Item Two, lines 15-21 (ep 048: loss aversion, "about twice") | Same rule. D 060 (12 Dec) interview Q4 model answer, ep 060 line 43: "...a loss hurts about twice as much as a gain of the same size feels good." D 059 (12 Dec) line 59 review cue: "Because losses hurt more, people tend to sell their winners too early...". notes.md says loss aversion "was last a quiz in ep 048 Q1": not true; it was in a D model answer 2 days ago with the same "about twice" content that today's answer (line 21) gives. CRITIC.md check 6 counts model answers. | **FAIL** | Remove item Two; ep 048 waits for Fri 18 Dec. (Overconfidence, row 275, is not a safe swap: D 051 on 10 Dec asked too-precise forecasts, and notes.md itself treats 051 as inside the window.) See "Consolidated replacement". |
| 3 | Line 61: "Twice as long does not mean twice as risky; it means a bit less than one and a half times as risky." | Check 7: three number words in one sentence (twice, twice, one and a half). Also a new worked result (sqrt 2) not in ep 011; ep 011 line 21 used "quadruple the time, and volatility only doubles". Review should match the original lesson. | FIX | Replace with: "As episode eleven put it: four times as long only doubles the swings." |
| 4 | Line 65: "So prices follow a lognormal curve, with a hard floor at zero and a long tail to the right." | Check 1 (simplification that becomes wrong). Ep 013 line 35 is conditional ("If the compounded growth rate follows a bell curve, then the price itself follows a lognormal curve") and line 53 says "Prices are closer to a lognormal"; the same lesson says real returns have fat tails (line 43). "Prices follow" states it as fact. CFA L1 Quant (lognormal as a model of prices). | FIX | Replace with: "So prices are closer to a lognormal curve, with a hard floor at zero and a long tail to the right." |
| 5 | Line 81: "Even a loose link, times very big swings, gives a high beta." | Check 7: "link times swings" is the formula beta = correlation x relative volatility spoken aloud (ep 014 notes line 32: "notes only"). Ep 014 line 33 said it as a mechanism without "times". | FIX | Replace with: "Even with a loose link, swings that big can push beta above one." |
| 6 | Line 41: "Most of the investor's money was in the fund in the bad year, so the investor lost money, even though the fund itself was up over the two years." | Check 5 (answer must follow from the question). The question (line 37) gives no sizes, so "the investor lost money" and "the fund was up over the two years" do not follow from it; they are facts of ep 009's example only (ep 009 lines 33-37). | FIX | Replace line 41's first two sentences with: "The money-weighted return. Most of the investor's money was in the fund in the bad year, so the bad year counts most for the investor. In the example from episode nine, the fund itself was up, about four percent a year. But the investor lost about eight percent a year." (Rest of line 41 unchanged from "Same fund, different timing.") |
| 7 | Line 47: "In a week when technology shares jump, the manager looks like a star." | Check 5 (mechanism). Fake skill appears only when the Nasdaq 100 beats the S&P 500, not when tech "jumps" (the S&P 500 is itself tech-heavy and can jump as much). Ep 010 line 27: the Nasdaq 100 "rose almost seven percent", S&P "about five and a half": the point was the gap. Line 51 correctly says "lags" for the opposite case. | FIX | Replace with: "In a week when technology shares beat the wider market, the manager looks like a star." |
| 8 | notes.md item 8 / line 75-81 (beta) | Check 9: beta is a named risk statistic; notes.md for ep 070 does not say raw or excess returns. Ep 014 notes line 7: simple daily price returns, beta = cov/var, i.e. raw returns. | FIX | Add to notes.md "Facts and numbers", Beta bullet: "Computed in ep 014 on raw simple daily returns (not excess returns), common S&P 500 trading dates, past year to 27 Nov 2026; with a near-zero daily risk-free rate the difference is negligible." |
| 9 | LEDGER.md and meta.json | Must follow FAIL 1-2. | (follows FAIL) | LEDGER: delete the row 266/269 and row 272 lines; add "Eps 045 (rows 266, 269) and 048 (272) wait for Fri 18 Dec E (D 060 Q3/Q4 model answers, 12 Dec)". Correct notes.md "D overlap check" for 045 and 048 accordingly. meta.json title and description: remove "who carries a deal's risk" and "loss aversion" / the coin-toss and cash sentences; "eight ideas" -> "six ideas". |
| 10 | Line 15: "Many studies put it at about twice as much." | Ep 048 line 35 and notes line 49: Brown et al. 2024 meta-analysis, mean about 2, "varies a lot from person to person". Moot if item Two is removed; if kept after a ruling by Ehsan, add the spread. | NOTE | If kept: "A large review of studies puts it at about twice as much, though it varies a lot from person to person." |
| 11 | Line 71: "One consequence from that lesson: a few huge winners pull the average up." followed directly by Bessembinder | Logic gap: "average pulled up" does not by itself explain why most shares lose to T-bills; the bridge (middle outcome below average, row 130) is LIGHT and correctly not asked. Acceptable as stated; the Gap-queue proposal for row 130 is right. | NOTE | none required |
| 12 | Line 67-71 (lognormal question) | The reminder at line 65 already gives the answer almost word for word ("can't fall below zero ... rise many times over ... multiply"), so retrieval value is low. | NOTE | Optional: shorten line 65 to "From episode thirteen, the lognormal shape of prices." |
| 13 | Line 61 / ep 011 (square root of time) | Check 4 counter-view: the rule assumes independent days; Lo and MacKinlay (1988) variance-ratio tests and volatility clustering (taught in ep 013) show it is only an approximation. The review keeps ep 011's "partly cancel" framing; fair for a review. | NOTE | none required |
| 14 | Line 1, Atlas | "No Instrument Atlas card today": WRITER.md s2 says Mon to Thu always a card, but only one whose gate is fully taught; STATUS.md Atlas progress and ATLAS_SCHEDULE.csv confirm next gate W7, main course at W6. PASS. If items One and Two are removed, line 1 must change (see below). | NOTE | see replacement |

Checks with no issue: check 3 (no market moves, no causes); check 10 (no buy advice, ends with "Educational, not financial advice.", no personal data, REVIEW_LOG not named); teaser line 87 ("another spaced review") matches STATUS ("Next slot E Tue 15 Dec"); every original-lesson re-explanation in items Three to Eight matches eps 008 line 15-17, 009 lines 31-41, 010 lines 27-29, 011 line 21, 013 lines 35-37, 014 lines 29-33.

## Table 2: check 6, questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| One (line 7): who carries the loss if a buyer overpays in cash | acquisition, paying in cash/shares (266); who carries overpayment (269); overpaying (268) | 266 FULL ep 045 l.15-17; 269 FULL ep 045 l.51; 268 FULL ep 045 l.39. Grades fine, but 269 in D 060 Q3 model answer (12 Dec) | **FAIL** (D window) |
| Two (line 17): why refuse a 150/100 coin toss | loss aversion (272) | 272 FULL ep 048 l.31-35. In D 060 Q4 model answer (12 Dec) | **FAIL** (D window) |
| Three (line 27): growth guess near required rate | growing perpetuity, rate-growth gap (79) | 79 FULL ep 008 l.15-17; cue in line 25 | PASS |
| Four (line 37): which return looks worse for the investor | TWR (93), MWR (94); manager judged on TWR because clients control flows (96) | 93, 94 FULL ep 009 l.31-41; 96 FULL ep 020; cue in line 35 | PASS (answer wording: FIX 6) |
| Five (line 47): wrong benchmark, fake skill | benchmark (102), Nasdaq 100 / S&P 500 (3, LIGHT, names only, used as labels) | 102 FULL ep 010 l.27-29; cue in line 45 | PASS (wording: FIX 7) |
| Six (line 57): why risk grows slower than time | square root of time (117); volatility | 117 FULL ep 011 l.21; cue in line 55 | PASS |
| Seven (line 67): why price curve is lopsided | lognormal (129); losses need bigger gains (89) | 129 FULL ep 013 l.35-37; 89 FULL ep 009 l.21; median<mean (130) LIGHT, only stated, not asked | PASS |
| Eight (line 77): loose link, beta above one | beta (137), correlation | 137 FULL ep 014 l.29-33; cue in line 75 | PASS |

TAUGHT.md updates in LEDGER.md: no new rows, no grade changes: PASS (after removing 266/269/272 entries).

## Consolidated replacement (applies FAIL 1-2)
- **Line 1** -> "Good morning, and welcome back to your Daily Brief. This is episode seventy, on Monday, the fourteenth of December. It is the spaced review for your way to work. The markets update is in the first episode of the day, episode sixty-six. This one: six ideas from the oldest lessons, from episode eight to episode fourteen, each with a short reminder and a question. No new teaching. And no Instrument Atlas card today: the next cards wait for the block on how markets really work. Let's go."
- **Lines 5-23**: delete (items One and Two and their pauses), keeping one "[pause 1.2]" after line 1.
- **Line 25** -> "One. From episode eight, a payment that goes on forever, and grows. Its value today depends on the gap between two numbers: the rate investors want, and the growth rate of the payment. The smaller that gap, the higher the value."
- Renumber: line 35 "Four." -> "Two."; line 45 "Five." -> "Three."; line 55 "Six." -> "Four."; line 65 "Seven." -> "Five."; line 75 "Eight." -> "Six."
- **Line 85** -> "Well done. Six ideas: the value of a payment that grows forever; two kinds of return; the wrong benchmark; risk and time; the lopsided shape of prices; and beta. The thread through them: always ask where a number comes from. A great-looking result can come from the yardstick, the timing, or a guess about forever, not from skill. And a single number, like an average or a beta, can hide what lies underneath."
- Optional: to keep about 7 items, the writer may add the next second-round items (ep 015, ep 017) as new items; those new lines need a critic re-check.

## "Not proven" objections (change nothing)
- Line 11, "Only the buyer's own shareholders": in a debt-financed cash deal, lenders can also bear part of an overpayment. Ep 045 taught the simple version; moot if item One is removed.
- Line 51, "not from any choice by the manager": choosing a tech universe is a mandate choice; ep 010 frames it the same way, acceptable.
- Loss aversion's generality is disputed (Gal and Rucker 2018); ep 048 notes cover it.

## Round 2 (13 Dec 2026, fresh critic; re-check of changed lines only)

Slot E rule re-checked: the six concepts (rows 79, 93/94/96, 102, 117, 129/89, 137) do not appear as questions, sprint words or model answers in D 059, 060 or 065 (059 L99 mentions "the benchmark" only as part of an investment policy statement, not wrong-benchmark fake skill). All six rows FULL in TAUGHT.md. Items 045 and 048 removed. Ends "Educational, not financial advice." No spoken formula ("times" gone from L61). No sentence has more than two numbers (L11, L21, L35, L41, L51 checked). L41 "four times as long only doubles the swings" matches ep 011 L21. L21 figures match ep 009 L35-37. meta.json title and description match the six items.

| # | Round-1 item | Round-2 check | Result | Exact fix |
|---|---|---|---|---|
| 1-2 | FAIL #1, #2 | Items removed; line 1 and recap say six ideas; renumbered One to Six. | PASS | none |
| 3 | FIX #3 | L41 applied. | PASS | none |
| 4 | FIX #4 | L45 "closer to a lognormal curve". | PASS | none |
| 5 | FIX #5 | L61 applied. | PASS | none |
| 6 | FIX #6 | L21 applied; the answer now follows from the question. | PASS | none |
| 7 | FIX #7 | L27 "beat the wider market". | PASS | none |
| 8 | FIX #8 | Beta raw-returns sentence in notes. | PASS | none |
| 9 | #9 LEDGER/meta | Applied. | PASS | none |
| 10 | (new) notes.md out of date | The notes no longer match the script: items numbered 3 to 8, mechanism count from the old 8-item version, the old square-root wording, and facts for dropped items with nothing to say they were dropped. | **FIX** (notes only) | (a) Items table: renumber the # column 3, 4, 5, 6, 7, 8 as 1, 2, 3, 4, 5, 6. (b) Replace "Mechanism questions: 4 of 8 (1, 3, 5, 7)." with "Mechanism questions: 3 of 6 (1, 3, 5)." (c) Square-root bullet: replace "Twice as long → sqrt(2) ≈ 1.41 times, spoken \"a bit less than one and a half times\"." with "Spoken (round-1 fix): \"four times as long only doubles the swings\" (ep 011 line 21)." (d) Put "(Dropped after critic round 1; not spoken.) " at the start of the Disney-Pixar bullet and the Loss aversion bullet. |

NOTE (does not block): the 14-day-rule line about ep 048 being 4 days old no longer applies, because 048 was dropped.

**Round 2 verdict: NOT PASS** (notes-only FIX; script.txt PASS as it stands). Once these exact notes edits are applied, the episode is PASS without a round 3.

## Round 2 fixes applied
The writer applied the round-2 exact texts above (the critic said no round 3 is needed once applied). Final: PASS.
