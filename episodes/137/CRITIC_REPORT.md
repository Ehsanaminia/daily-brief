# Critic report, ep 137 (Friday mock interview), round 1: FAIL (2 FAIL, 5 FIX)

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Q5 "a position of two percent is one million euros" / "the same two percent are one hundred million" | Three numbers in each sentence, and worked arithmetic (check 7). The amounts are right | FAIL | F1 |
| 2 | Q5 "A manager who says 'we're full now' gives up fees" | Needs row 13 (fee is a share of the money managed), last reviewed ep 098; no cue (check 6, memory risk) | FAIL | F2 |
| 3 | Q4 "This spring, a war broke out" | Broadcast 1 Jan 2027; the war began 28 Feb 2026 (ep 125), so "this spring" is wrong | FIX | F3 |
| 4 | Q4 "In other crises, it did much better" | True, but no source in notes.md or in the six source episodes. World Gold Council: gold +21% in dollars, Dec 2007 to Feb 2009, while equities fell; WisdomTree: 2008 S&P 500 -37%, gold +5.8% | FIX | F4 |
| 5 | Q3 "the pile is about three point seven trillion euros" | Number right (3,661 bn, ep 124 notes), but it is for end 2025 and has no date (check 2) | FIX | F5 |
| 6 | Q2 "bigger than the normal error of this survey ... more than one hundred thousand" | About 120,000 is the 90% range (BLS, ep 120), not the normal (typical) error, which is smaller | FIX | F6 |
| 7 | meta.json "Is a trade surplus always good?" | The question is about the current account, which also includes income from abroad (ep 124) | FIX | F7 |
| 8 | Q1 deficit, stabilisers, debt, interest against growth | Ep 119 | PASS | |
| 9 | Q2 surprise, wide spreads, revisions, leaving the labour force | Ep 120 | PASS | |
| 10 | Q3 mirror, large German surpluses, ports against consumption | Ep 124 and notes (Bundesbank, IMF) | PASS | |
| 11 | Q4 gold -17% at lowest close | Recomputed: 5,247.90 to 4,376.30 = -16.6% (prices.csv) | PASS | |
| 12 | Q4 gold pays nothing, small pieces, allocated | Ep 128 | PASS | |
| 13 | Causes, language, no advice, ending, no interest-rate chain | Read in full | PASS | |
| 14 | Teaser | Ep 138 is a review of seven ideas (its meta.json) | PASS | |
| 15 | Near-duplicates | INTERVIEW_BANK eps 119 to 132: no same question. Closest are Q4 (ep 128) and Q5 (ep 129), different angles | PASS | |

| Question | Concepts needed | TAUGHT.md grade and episode | Result |
|---|---|---|---|
| 1 | 518, 519, 520, 521 | FULL ep 119; recession, less tax and more benefits, bigger deficit, more debt walked there | PASS |
| 2 | 523, 524; 465 (labour force); spreads at a release | FULL ep 120; 465 FULL ep 095, explained again in ep 120; spreads in the ep 120 counter-view and explained in the answer | PASS |
| 3 | 536, 537 | FULL ep 124; no chain over two links | PASS |
| 4 | 543, 549, 550 | FULL eps 125, 128 | PASS |
| 5 | 420, 444; luck and short record; 13 | 420 FULL ep 086, and size, price impact or many days, idea worth less was walked in ep 129; luck reviewed ep 133; 13 FULL ep 001 but last reviewed ep 098 | FAIL (13 only, F2) |

## Exact fixes
**F1.** Old: "With fifty million, a position of two percent is one million euros."
New: "With fifty million, a normal position is perhaps one million euros."
Old: "With five billion, the same two percent are one hundred million."
New: "Now the fund is a hundred times bigger, so the same position is one hundred million."

**F2.** Old: "A manager who says 'we're full now' gives up fees. That's a good sign."
New: "The company is paid a percentage of the money it manages. So if it says 'we're full now', it gives up fees. That's a good sign."

**F3.** Old: "This spring, a war broke out, oil got scarce, and shares fell."
New: "In the spring of twenty twenty-six, a war broke out, oil got scarce, and shares fell."

**F4.** Old: "In other crises, it did much better."
New: "In the financial crisis of two thousand and eight, it did much better."
Add to notes.md, Q4 facts: "Gold +21% in dollars Dec 2007 to Feb 2009 while equities fell: https://www.gold.org/goldhub/research/relevance-of-gold-as-a-strategic-asset/key-attributes-diversification ; 2008 S&P 500 -37%, gold +5.8%: https://www.wisdomtree.com/investments/blog/2025/07/17/golds-enduring-value-in-market-downturns"

**F5.** Old: "In Germany's case, the pile is about three point seven trillion euros, after subtracting what foreigners own in Germany."
New: "In Germany's case, the pile was about three point seven trillion euros at the end of twenty twenty-five, after subtracting what foreigners own in Germany."

**F6.** Old: "Second, the noise: is the surprise bigger than the normal error of this survey? For the American jobs number, that's more than one hundred thousand, up or down."
New: "Second, the noise: is the surprise bigger than the error range of this survey? For the American jobs number, that's about one hundred and twenty thousand, up or down."

**F7.** meta.json. Old: "Is a trade surplus always good?" New: "Is a surplus with the rest of the world always good?"

## Not proven (changes nothing)
- Q1: a deficit that wouldn't close by itself can also be a one-off (a disaster) or planned investment, not only "a leaking roof".
- Q3 leaves out the second question of ep 124: is the deficit paid for with short-term money in a foreign currency?
- Q5: buying slowly over months lowers the price impact, so "months" and "push the price up all the time" are partly alternatives.
- The gold sources sell or promote gold products; the 2008 direction is not in dispute.

## Round 2 (1 Jan 2027)
**Result: FIX (2 lines).** F1 to F7 are applied, and notes.md has the gold sources. F3 to F7 read well. Two of my own round 1 texts don't sit well in their place:

| # | Line | Problem | Exact fix |
|---|---|---|---|
| R2-1 | Q5, position size (F1) | "The same position is one hundred million" contradicts itself: the same position would still be one million. | OLD: "Now the fund is a hundred times bigger, so the same position is one hundred million." NEW: "Now the fund is a hundred times bigger, so a normal position is one hundred million." |
| R2-2 | Q5, fees (F2) | "The company" comes right after "the companies in the fund", so it sounds like one of the shares. | OLD: "The company is paid a percentage of the money it manages." NEW: "The fund company is paid a percentage of the money it manages." |
