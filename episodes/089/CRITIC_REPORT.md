# CRITIC_REPORT ep 089 (Sat 19 Dec 2026, D week review), round 1

Critic: fresh agent; read script.txt, notes.md, meta.json, LEDGER.md, TAUGHT.md rows 339-418, proposed ledgers 086/087/088, the source lesson scripts (066, 067, 068, 071, 072, 076, 078, 083, 086, 087, 088), and grepped D 069, 074, 079, 084 and E 080, 085.

**Overall: 7 FIX, 0 FAIL. Blocks the build until fixed.**

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Opening: "for Thursday's closes and the weekend markets, go back to episode eighty-six" | 086 line 9: newest full closes are US Thursday 17 Dec | PASS | — |
| 2 | T1 resilience reminder + Q + answer | 086 lines 49, 53, 63, 77 (definition, small-share "hours to refill", splitting). Answer mechanism correct. Not asked before (086 Q1 = depth, Q2 = splitting) | PASS | — |
| 3 | T2 margin call → forced buy-back → squeeze, Volkswagen 2008 | 087 lines 29, 53, 59. "Broker may close the position" = short-side version of "broker sells without asking" (line 53). Joined angle is new (087 Q2 asked squeeze only) | PASS | — |
| 4 | T3 question "Who carried the risk that A O L's shares were worth less than they looked, and why?" | Repeats ep 088 (today, two episodes ago) almost word for word: checkpoint line 33 ("The sellers take the risk that the shares are worth less than they look") and Q4 line 111 (why Time Warner's owners shared in the collapse). Notes claim the sellers' side "is new"; it is not. Also "took A O L shares as payment" is imprecise: Time Warner owners got shares of the new A O L Time Warner (about 45%, 088 line 13). | FIX | Replace the T3 question and answer with: Question: "Here is your question. Imagine A O L's shares had been fairly priced, not inflated, and it had still paid the same price in shares. Which side would now carry the overpayment, and why?" Answer: "A O L's own owners. With honest prices, the shares they handed over were worth what they looked, so paying far more than Time Warner was worth was a real overpayment, and it came out of their pockets. That's why the question to ask is always: is the buyer's currency fairly priced? With inflated shares, as really happened, the risk shifted to Time Warner's owners, who took shares in the new company as payment." (Source: 088 line 27, example two with honest prices; ledger row "with fair prices the buyer's owners carry an overpayment".) |
| 5 | W1 misconduct on a private blog | 066 lines 81-89 (handbook example, parking-permit contrast). Row 345 FULL, not quizzed; D/E grep "blog", "misconduct": 0 hits | PASS | — |
| 6 | W2 two kinds of manipulation | 067 lines 75-77; row 351 FULL; pump and dump / wash trade LIGHT (row 353) but the question describes both itself, answer only classifies. "Fakes the price" / "fakes the volume" matches row 351 ("distorting prices or inflating volume"). D/E grep "wash", "pump": 0 hits | PASS | — |
| 7 | W3 answer: "Pricing at the top of the range says demand was strong at the highest price offered. … Buyers decide the price, not the seller's hopes." | 068 lines 37-41. (a) "the seller's hopes" refers to the 2 trillion dollar hope, which this episode never mentions, so the line dangles. (b) "demand was strong" is one-sided: 068 says most demand came from home and the region, helped by cheap loans and bonus shares, so the top-of-range price is weaker evidence of global demand. | FIX | Replace the last three sentences of the W3 answer ("Pricing at the top of the range … not the seller's hopes.") with: "Pricing at the top of the range says the orders in the book were strong enough at the highest price offered. But look at who placed them. Many international funds balked at the price, so less than a quarter of the shares for big investors went to buyers outside Saudi Arabia. Most demand came from home and the region, helped by cheap loans and bonus shares for Saudi buyers. So the book showed strong demand at home, not strong demand from the world." |
| 8 | W4 weak Bund auction | 071 line 85, word for word mechanism; row 373 FULL; D/E "Bund": 0 hits | PASS | — |
| 9 | W5 selling a bond OTC, ask several dealers, about one percent | 072 lines 37-41, 55 (101 / 100.5 / 100, "about one percent less"). 074 interview model answer mentions asking several dealers for a block, but as one option in a different question (which venue); not a repeat | PASS | — |
| 10 | W6 question: "and it still charges one euro now"; answer: "the broker says it searches for the best price across several exchanges" | 078 lines 75-79 correct, but the source dates the new model "as of July twenty twenty-six"; a broker's fee and routing is a changeable fact and check 2 requires "as of". | FIX | In the W6 question replace "and it still charges one euro now." with "and, as of July twenty twenty-six, it still charges one euro." Leave the answer as is. |
| 11 | W7 answer: "the fund can keep working through the other one" | Question says "two or more prime brokers"; "the other one" fits only two. Facts match 083 line 87. | FIX | Replace "and the fund can keep working through the other one." with "and the fund can keep working through the others." |
| 12 | Chain: "A share is born in the primary market: an I P O priced through a book, or a bond sold at a government auction." | A bond is not a share; the sentence is logically wrong (check 1 simplification). | FIX | Replace with: "Shares and bonds are born in the primary market: a share in an I P O priced through a book, a government bond at an auction." (Next sentence "Then it trades…" → "Then they trade in the secondary market: on a lit exchange, over the counter with a dealer, or in a dark pool.") |
| 13 | Chain: "Ethics rules keep the game fair: no secrets, no fake prices, no dishonesty." | "No secrets" misstates Standard II A (row 349): secrets are allowed; acting on material nonpublic information is not. Wrong simplification (check 1). | FIX | Replace with: "Ethics rules keep the game fair: no trading on inside information, no fake prices, no dishonesty." |
| 14 | Interview model answer, "Third, I'd tell compliance and follow the firm's rules on gifts." | Gifts row 340 (066 lines 33-37: ski weekend from a broker → "Say no") and best execution row 387 (076 line 35). The model answer never says to decline the trip, which is weaker than what 066 taught. | FIX | Replace with: "Third, I'd decline the trip and the tickets, tell compliance, and follow the firm's rules on gifts." |
| 15 | Interview reminders "From Monday … From Thursday" | 066 = Mon 14 Dec, 076 = Thu 17 Dec (meta.json) | PASS | — |
| 16 | Recap | Matches items; no new claims | PASS | — |
| 17 | Teaser: Sun 20 Dec, W7 #7 life of a trade (clearing, settlement, custody, corporate actions), W7 #8 trading costs and taxes | CURRICULUM_v4.md line 34; STATUS.md line 112 | PASS | — |
| 18 | Check 3 causes | No market-move reasons in this episode | PASS | — |
| 19 | Check 7 | No formula, no calculation, at most two numbers per sentence | PASS | — |
| 20 | Check 8 language | "A O L", "I P O", "O T C"-free; years spoken; "two thousand eight" (W7) vs "two thousand and eight" (T2) inconsistent but both read correctly | PASS | — |
| 21 | Check 9 | No named statistic, no confidence range | PASS | — |
| 22 | Check 10 | No advice, no personal data, ends "Educational, not financial advice." | PASS | — |

FIX count: #4, #7, #10, #11, #12, #13, #14 = **7 FIX**, 0 FAIL.

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| T1 resilience | Three sides of liquidity, resilience; splitting orders; eating through the book | 086 proposed row 1 FULL (script 49, 53, 63; supported); 086 row 2 FULL (77, 87); rows 398/379 FULL (077, 072) | PASS (today) |
| T2 short squeeze via margin | Short selling; short sellers' margin, margin call; squeeze | 087 proposed rows 1-3 FULL (script 23-33, 49-59; supported) | PASS (today) |
| T3 (as fixed) fair-price overpayment | Paying with an expensive currency incl. fair-price case; takeover premium | 088 proposed rows 1-2 FULL (script 17-33, example two line 27; supported) | PASS after fix #4 (current version: repeat, FIX) |
| W1 blog misconduct | Standard I D, "professional" | Row 345 FULL, 066 lines 81-89; reminder in 089 = cue | PASS |
| W2 manipulation kinds | Manipulation two kinds, intent | Row 351 FULL, 067 75-77; pump and dump / wash trade LIGHT (row 353) but described in the question | PASS |
| W3 bookbuilding, Aramco | Bookbuilding; Aramco top of range, foreign funds balked | Row 361 FULL, 068 37-41; reminder = cue | PASS |
| W4 weak Bund auction | Government bond auctions; yield/price opposite | Row 373 FULL, 071 85; row 286 Bund | PASS |
| W5 OTC bond | OTC, dealer, compare quotes | Rows 376, 380 FULL, 072 37-41, 55 | PASS |
| W6 PFOF ban | PFOF, rules, Trade Republic model | Rows 406, 410 FULL, 078 19, 75-79 | PASS |
| W7 prime brokers | Prime broker; Lehman freeze; after-Lehman changes | Rows 413, 417, 418 FULL, 083 85-87 (yesterday) | PASS |
| Chain | Primary/secondary, lit, OTC, dark pool, broker/dealer/market maker, MNPI, manipulation, leverage | Rows 368, 375, 376, 378, 386, 388, 349, 351 FULL; 087 leverage FULL | PASS (after fixes #12, #13) |
| Interview + model answer | Gifts under I B; best execution | Row 340 FULL (066 33-37, older than 4 episodes, but the two-sentence reminder is a cue); row 387 FULL (076 35; 084 Q5) | PASS |

Ledger proposals (089 LEDGER.md): "quizzed in" additions only, consistent with the script. 086/087/088 proposed FULL rows used here are supported by their scripts (definition, mechanism, example).

D/E repeat grep (blog, misconduct, wash, pump, bookbuild, Bund, Trade Republic, prime broker, custodian, resilien, squeeze, Time Warner, gift, trip): no D/E question repeated. "top of its range" hits only 084 Q2 model answer (IPO process), different angle.

## Not proven (change nothing)
- Interview scenario is close to 066 checkpoint and Q1 (ski weekend from a broker); it adds best execution, so it is a review, not a new angle. Acceptable for a Saturday review.
- W2 answer "the false story fakes the price": 067 frames info-based manipulation as false stories that move the price; fine, though strictly a pump and dump can also inflate volume.
- Counter-view (check 4): none needed for a review; T3 fix keeps the Shleifer-Vishny point implicit (AOL owners still did badly). Not a defect.

## Round 2 (fresh critic, 18 Dec 2026; changed lines only)
| Round-1 FIX | Where now | Result |
|---|---|---|
| 4 T3 Q and A | script lines 25 and 29, exact wording. Answerable from 088 line 27 (example two, honest prices: own owners carry the overpayment), 088 line 29 ("is the buyer's currency fairly priced?") and 088 LEDGER row 5 ("with fair prices the buyer's owners carry an overpayment"); "shares in the new company" matches 088 line 13. No repeat of 088 checkpoint/Q4 | PASS |
| 7 W3 answer | line 57, exact wording; no dangling "seller's hopes"; at most one number per sentence | PASS |
| 10 W6 "as of" | line 77, exact wording | PASS |
| 11 "the others" | line 89 | PASS |
| 12 Chain primary market | line 93, both sentences replaced; plural "they trade" agrees | PASS |
| 13 Inside information | line 93 | PASS |
| 14 Decline the trip | line 103, exact wording; matches 066 "Say no" | PASS |

**Round 2 verdict: PASS.**
