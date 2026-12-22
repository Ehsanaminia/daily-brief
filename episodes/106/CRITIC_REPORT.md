# Critic report, ep 106 (round 1, fresh agent)
Overall: **FIX** (6 lines in script.txt, 1 in notes.md, 2 rows in LEDGER.md). No FAIL.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Big traders must report their positions, and the C F T C adds them up by group." | CFTC Explanatory Notes: the reports are filed by "clearing members, futures commission merchants, and foreign brokers" ("reporting firms"), not by the traders | FIX | "Brokers must report the positions of their big clients, and the C F T C adds them up by group." |
| 2 | "It classifies traders, not their trading activity" | TFF notes: "staff classifies traders, not their trading activity" | PASS | |
| 3 | Four financial groups | TFF notes: sell side and large banks; pension funds, insurers, mutual funds; typically hedge funds; corporate treasuries in other reportables | PASS | |
| 4 | S&P 500, Wed 16 Dec: +890,000, -896,000, -176,000, rest net long | CFTC page: +890,877, -895,813, -176,284, rest +181,220; sum 0. Matches cot.csv | PASS | |
| 5 | "Behind a swap dealer there's always someone you can't see" | Too strong. CFTC: classified by predominant activity, and some swap dealers also deal in the physical commodity | FIX | "So behind a swap dealer there's usually someone you can't see." |
| 6 | "swap dealers pass on the hedges of others" (in short) | CFTC: the counterparties "may be speculative traders, like hedge funds" or commercial clients. Also contradicts the script's own "Or the banks' clients were somebody else" | FIX | "So in short: producers hedge, swap dealers pass on the deals of their clients, and managed money mostly bets." Same change in the quote of LEDGER row 513 |
| 7 | Gold, 16 Dec: +107,000, about zero, -190,000, rest net long | CFTC page: +106,910, -152, -190,223, rest +83,465; sum 0 | PASS | |
| 8 | Miners "may well have hedged through a bank" | Offered as a possibility, with the alternative and "the report doesn't say" | PASS | |
| 9 | Gold 1 to 16 Dec: "'Funds buy gold' ... only partly true ... ten thousand new longs. The other four thousand came from closing shorts" | cot.csv: net +14,616, longs +10,407, shorts -4,209. Two errors: closing a short IS a purchase (same error as ep 101 row 15), so shorts versus longs does not make "buy" partly true; and "ten" plus "the other four" does not make "almost fifteen" by ear | FIX | "\"Funds make fifteen thousand new bets on a higher gold price\", you could say. That's only partly true. A bit more than ten thousand were new longs. The rest came from closing shorts: old bets on a fall that ended." |
| 10 | Managed money often follows the price | Kang, Rouwenhorst, Tang (Journal of Finance 2020): speculators "are in aggregate momentum traders". True, but notes.md has no source | FIX (notes.md) | Add: "- Managed money often follows the price: Kang, Rouwenhorst and Tang, A Tale of Two Premiums, Journal of Finance 75(1), 2020 (speculators are in aggregate momentum traders): https://conference.nber.org/conf_papers/f69870/f69870.pdf" |
| 11 | Crowding: no example | LEDGER row 514 says FULL, but its example (gold, new longs vs closed shorts) shows netting, not crowding. Q4, the interview and ep 107 rely on it | FIX | After "how many people could run for the same door." add: "Picture one hundred funds, and ninety of them are already long. Only ten are left to buy, but all the others can sell." In LEDGER row 514 replace "gold 1 to 16 Dec, new longs vs closed shorts" with "one hundred funds, ninety already long" |
| 12 | Teaser: "when a big net short is not a bet at all" | Too strong: the basis trade is a borrowed-money bet on a small gap, which is why March 2020 hurt | FIX | "On Saturday, part three: paired trades, when a big net short is not a bet on falling prices." |
| 13 | Teaser: short millions of contracts | cot.csv, 10-year note: -2,539,222 on 16 Dec; matches the FP-3 brief | PASS | |
| 14 | "Two days old when it comes out" | CFTC release 9316-26: latency falls to two days; 16 Dec is the newest report available | PASS | |
| 15 | Counter-view | Delay, rough groups, missing half, extremes that last: fair | PASS | |
| 16 | Hard-lesson load | 3 ideas, each with picture, mechanism, two examples, why it matters, short recap; checkpoint; final recap; no researchers. Eight group names, but the brief asks for them and each has a picture | PASS | |
| 17 | Two numbers a sentence, language, rules, meta.json, disclaimer | Checked | PASS | |

## Check 6: questions
| Question | Concepts needed | Grade and episode | Result |
|---|---|---|---|
| Checkpoint | groups; net sums to zero; hedge vs bet | FULL 106; rows 496 to 498 FULL ep 101 | PASS |
| Interview | asset managers, dealers, open interest, new longs vs closed shorts; crowded exit | FULL 106 and 101; crowding FULL after fix 11 | PASS after fix 11 |
| Q1 | dealers | FULL 106 | PASS |
| Q2 | managed money | FULL 106 | PASS |
| Q3 | label vs reason, paired short | FULL 106 | PASS |
| Q4 | herding; crowding | row 279 FULL ep 049, cue given; crowding FULL after fix 11 | PASS after fix 11 |

## Not proven (change nothing)
- "You'd be right most of the time" (miner hedges, fund bets) has no statistic behind it; fair as a rule of thumb.
- "Mostly banks" for commodity swap dealers is common knowledge, not in the CFTC notes.
- "The producers were almost exactly at zero" means their net: about 13,000 long and 13,000 short.
- Long and short figures leave out spread positions; the nets are unaffected.
- Length is about 2,090 words, inside the soft limit.


## Round 2
**PASS.** Rows 1, 5, 6, 9, 10, 11 and 12 are applied in script.txt, notes.md and LEDGER.md rows 513 and 514. The new crowding example agrees with Q4, the interview and ep 107. LEDGER.md quotes are in the script; meta.json matches it. No new issue.
