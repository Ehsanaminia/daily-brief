# CRITIC REPORT: ep 079 (Thu 17 Dec 2026, slot D review), round 2

Critic: fresh agent (round 2, wrote neither episode). Inputs: 079 script.txt, notes.md, LEDGER.md, meta.json, CRITIC_REPORT_round1.md; source scripts 048 (lines 71-73), 049 (lines 13-15, Q2), 050 (lines 19-27, Q1), 077 (lines 55-61); D scripts 051, 059, 060, 065, 069, 074 (grepped); TAUGHT.md rows 272-289; E 080 script.

## Round-1 items
| R1 # | Item | Fixed in script? | notes.md | LEDGER.md | Result |
|---|---|---|---|---|---|
| 3 | Iceberg answer: buyer, not seller | yes (L21 "a visible giant buyer pushes the price up against itself"; matches 077 L55, fund is a buyer; "twenty times bigger" = 077 L59) | yes (round-1 note) | n/a | PASS |
| 5 | Item 4 overconfidence/turnover (already D 065) | yes, replaced with guard rails (row 278), wording as suggested | yes (row 278) | yes (278; 065 gap noted) | replaced, but see new issue N1 |
| 6 | Item 5 career risk (already D 065) | yes, replaced with herding's information side (row 279, restaurant) | yes | yes | PASS |
| 7 | Item 6 free-tier two years (already D 065) | yes, replaced with primary source vs copy (row 283) | yes | yes | PASS |
| 8 | Interview "split a big order over time" (not taught) | yes (L69 "hide a big order's size, for example with an iceberg order, to limit market impact") | **no**: "Concepts the interview needs" still ends with "'Split a big order over time' = market impact handling from ep 072 (row 379) and 074 interview model answer." | yes (INTERVIEW_BANK entry says iceberg) | FIX (notes only, see N2) |
| 11 | Recap | yes (L73) | n/a | n/a | PASS (changes again with N1) |
| notes cleanup | Barber-Odean, Keynes, Nasdaq, Koyfin lines removed | n/a | yes | n/a | PASS |

## Re-check of the changed passages
| # | Passage | Check | Result | Exact fix |
|---|---|---|---|---|
| C1 | Item 5 (L43-49) herding, restaurant | Row 279 FULL (049 L13 restaurant: "two guesses, copied ninety-eight times"; "Often sensible: the crowd may know something"). Matches. D 051, 059, 065, 069, 074: no restaurant / copied-guesses question (grep); 059/069 mention herding only inside answers; 065 = career risk. 049 Q2 (lesson quiz, not D) asked the buying loop. Max two numbers per sentence ("a hundred ... a couple"). No overlap with 080. | PASS | — |
| C2 | Item 6 (L51-57) primary source | Row 283 FULL (050 L19-25: definition, three reasons, chart-site profit vs annual report "you quote the report"). Matches. D 065 L73 mentions the primary source only inside the two-years answer; 051 only inside an answer; 050 Q1 (lesson quiz) used the FRED case. No numbers. No overlap with 080. | PASS | — |
| C3 | Item 4 (L35-41) guard rails: "Why do professionals write their rules down before they trade, instead of simply promising themselves to stay calm?" | Row 278 FULL, facts match 048 L71-73. **But D 069 L45-49 (Mon 14 Dec, three days ago) asked the same mechanism**: "Why does it matter that the plan was written while everyone was calm?" Answer: "A rule agreed in advance ... gives an answer that emotions didn't write. It's a guard rail against our own biases." (D 059 L7-13 made the same point.) Different TAUGHT row (IPS, ep 056), same idea and almost the same answer; round 1 treated this kind of repeat as blocking (080 item 3). Notes' overlap rule also omits D 069 ("051, 059, 065, 074"). | FIX (N1) | See wording below |
| C4 | Interview model answer (L69) | Concepts: 389, 391 (076, flash crash 2010 at 076 L89), 200 thin book, 398 eating the book, 397 limit, 400 stop becomes market order, 399 iceberg (077), 379 market impact (072), 387 best execution (076). All FULL. Nothing else needed. One number per sentence. | PASS | — |
| C5 | Iceberg answer vs 077 | Fund is a buyer in 077 L55; script now says buyer. | PASS | — |
| C6 | Link paragraph L61 | "last week's lesson on guard rails adds the last link: a budget for turnover" = 048 L73 guard rail four; FULL row 278. Fine with the N1 fix too. | PASS | — |
| C7 | Overlap with E 080 | 080 rows 186, 187, 191, 202, 212, 226, 237; 079 uses 388, 389, 398, 399, 406, 278, 279, 283 + interview rows. None shared; 080 has no behavioural, order-book or data-source item. | PASS | — |
| C8 | Numbers per sentence (script count) | Max two everywhere (L1 "one idea ... three lessons", "three lessons, one week ago" counted with ordinals excluded). No spoken arithmetic. | PASS | — |
| C9 | Grammar / TTS in changed lines | Clean. | PASS | — |

## New issues
**N1 (FIX): item 4 repeats D 069's question.** Keep row 278 but ask its first rule (written reason; sell when the reason breaks, not because of the price), applied to today's wild-market lesson. Not asked as a question in D 051, 059, 065, 069 or 074 (it appears only inside the 060 mock-interview model answer, L43, not as a question). Concepts: 278 FULL (048 L73), 389 FULL (076, item 1 of this same episode). No numbers.

Replace L35-41 (from "From episode forty-eight, guard rails." through "...because every extra trade pays the spread again.") with:

> From episode forty-eight, guard rails. Knowing about a bias does not switch it off, because biases come from feelings, and feelings are hard to correct. So professionals make rules in advance, while calm. The first rule: before you buy, write down why, and what would make you sell. Then you sell when that reason breaks, not because of where the price is.
>
> Here is your question. A share you hold falls sharply on a wild day, and there is no news about the company itself. How does the note you wrote when you bought it help you decide what to do?
>
> [pause 6]
>
> It turns a feeling into a check. You read your reason and ask one thing: is it broken? If the business is the same as yesterday, the falling price alone is not what your note named, so the rule doesn't tell you to sell. If the reason has broken, you sell, whatever the price. And this morning's first lesson adds a cost: on a wild day spreads are wide, so a panicked sale is also an expensive one.

Recap L73: replace "Rules made while calm beat good intentions." with "Sell when your written reason breaks, not because the price moved."

meta.json description: replace "why professionals write their rules down before trading," with "how a written reason for buying helps on a wild day,". Title can stay ("last Thursday's guard rails").

notes.md: item 4 row → "Guard rails, rule one: written buy reason; sell when the reason breaks, not because of the price; applied to a wild-market fall (link to 389)"; overlap column → "D 069 asked why rules are written while calm (IPS); D 059 the purchase-price rule; this asks the written-reason rule, only in 060 model answer". Header rule line: add 069 to "051, 059, 065, 074".
LEDGER.md: 278 line → "079 D review + Q (written sell reason on a wild day)". Optional: add "069 D (IPS question, same idea)" to row 278's quizzed-in.

**N2 (FIX, notes only):** delete the sentence "'Split a big order over time' = market impact handling from ep 072 (row 379) and 074 interview model answer." from notes.md "Concepts the interview needs" (round-1 item 8 asked for it; the script no longer says it).

## Check 6 table (changed questions)
| Question | Concepts needed | TAUGHT grade, episode/line | Result |
|---|---|---|---|
| Q2 iceberg (fixed answer) | 398, 399, 379 | FULL, 077 L49-61 | PASS |
| Q4 guard rails (current) | 278 | FULL, 048 L71-73 | FAIL on repeat (D 069 L45-49), not on grade |
| Q4 guard rails (N1 wording) | 278 rule one; 389 | FULL, 048 L73; 076 (LEDGER) | PASS |
| Q5 restaurant | 279 | FULL, 049 L13 | PASS |
| Q6 primary source | 283 | FULL, 050 L19-25 | PASS |
| Interview model answer | 389, 391, 200, 398, 397, 400, 399, 379, 387 | all FULL | PASS |

## Not proven (change nothing)
- Item 1 and item 3 remain close to the 076/078 checkpoints (round-1 note; writer's choice).
- Every 048 idea has now been asked in some D review (051, 059, 065, 069); the N1 wording is the least-used angle left.

VERDICT: FIX


Parent note (17 Dec): N1 and N2 applied verbatim with the wording above (item 4 rule one on a wild day; notes line removed). No third critic round (WRITER max 2 rounds); published because the only change is this report's own checked wording.
