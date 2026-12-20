# Ep 077 notes: MM W7 #4 Order types and the order book (Thu 17 Dec 2026, slot B)

No market numbers in this episode (markets update is in ep 076, slot A). All prices in examples are made-up round numbers, labelled as examples.

## Style check (Ehsan 6 Dec, WRITER 3)
Three new ideas, each with everyday picture (taxi, fruit-stall shelf, smoke alarm), two round-number examples, checkpoint; recap at the end. No spoken formulas; at most two numbers per sentence (checked; dates excluded).

## Calculations (notes only, not spoken as arithmetic)
- Walking the book: 500 @ 100 + 500 @ 101 = 100,500 for 1,000 shares → average 100.50, i.e. about 0.50 euro above the 100 seen.
- Iceberg: 100,000 total / 5,000 peak = 20 → "twenty times bigger than it looks".

## Claims and sources
| Claim (spoken) | Source (tier) |
|---|---|
| Market order: trade immediately; guarantees execution, not price; last-traded price not necessarily the execution price (SEC warns) | SEC Investor.gov, "Types of Orders", https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders (tier 1: regulator) |
| Limit order: buy/sell at a specific price or better; buy limit executes at limit or lower, sell limit at limit or higher; no guarantee of execution | same Investor.gov page; FINRA (below) |
| Stop order: once stop price reached becomes a market order; execution price not guaranteed | Investor.gov "Types of Orders"; FINRA "Stop Orders: Factors to Consider During Volatile Markets", 26 Mar 2025, https://finra.org/investors/insights/stop-orders-factors-consider-during-volatile-markets ("A stop order becomes a market order once the stop price is reached"; in volatile markets "may be executed at a price that's significantly different from your stop price") (tier 1: regulator / SRO) |
| Stop-limit: once triggered becomes a limit order; may not execute | Deutsche Börse, T7 Release 14.1 Market Model Xetra (4 May 2026), s. 5.2.1 (stop limit placed in the book as a limit order); FINRA same article (tier 1: exchange rulebook) |
| Stop orders sit outside the book until triggered ("asleep") | Xetra Market Model s. 5.2.1: on trigger the stop order "is placed in the book" as market/limit order (i.e. not in the book before) |
| Price-time priority: higher buy limit first; equal limit → earlier order first | Xetra Market Model T7 14.1 s. 2, 7.2; also taught ep 073 (TAUGHT row 381) |
| Iceberg order on Xetra: mandatory limit, overall volume, peak volume; new peak enters the book with a new time stamp | Xetra Market Model T7 14.1 s. 5.2.4 (tier 1) |
| Makers / takers terminology (resting orders that add to the book vs orders that execute against them) | Standard market-structure usage, e.g. CFA Program Level I Equity, "Market Organization and Structure" (liquidity suppliers/demanders); exchange maker-taker fee schedules. Presented as "often called". |
| Flash crash 6 May 2010: broad markets fell a further 5-6% (2:41 to 2:45:28 p.m. ET) and rebounded almost as quickly | CFTC-SEC Joint Staff Report "Findings regarding the market events of May 6, 2010", 30 Sep 2010, https://www.sec.gov/files/marketevents-report.pdf (tier 1) |
| Many retail stop-loss orders triggered by price declines; buyers had pulled back (reduced buying interest, thin books) | same report ("many retail stop-loss orders, triggered by declines in prices of those securities" met reduced buying interest; market participants instructed to sell at the market found no immediately available buy interest) |
| Market (marketable) orders executed against stub quotes | same report, section on market makers ("marketable orders executed against stub quotes") |
| Over 20,000 trades across more than 300 securities executed 60% or more away from 2:40 p.m. prices; prices as low as one penny or as high as $100,000 | same report (executive summary) |
| Those trades were later cancelled (broken) | SEC press release 2010-216 (8 Nov 2010): executions against stub quotes "were later broken"; report: trades 60%+ away broken |
| Stub quote = quote far from the market, not intended to be executed (e.g. buy at a penny), used to meet two-sided quoting obligation | SEC press release 2010-216, https://www.sec.gov/news/press/2010/2010-216.htm (tier 1) |
| 8 Nov 2010 SEC approved rules effectively banning stub quotes; market makers must quote within a band of the best prices (8%, 20% near open/close, 30% for others; effective 6 Dec 2010) | SEC press release 2010-216 (tier 1). Spoken only as "within a band around the best prices". |
| Flash crash previously met in the ethics block | TAUGHT row 356 (ep 067, LIGHT) — re-explained here, not quizzed |

Counter-view (CRITIC check 4): stop-losses are defended as discipline / loss-control (FINRA article lists their use to limit losses); script says "The lesson is not that stop orders are bad; they can enforce discipline." Some research also links clustered stops to price cascades (the joint report says triggered stop-losses added to selling); balanced.

Cause claims: the episode does not say stop-loss orders *caused* the flash crash. The joint report's trigger narrative (large E-mini sell program) is not discussed; script only says stop-losses were triggered and found thin books, as the report says.

## Concepts needed by checkpoints, quiz and interview (TAUGHT grades)
| Item | Concepts needed | Grade |
|---|---|---|
| Checkpoint 1, Q1 | market order vs limit order | FULL this ep (new rows 396, 397; upgrades row 307 limit order LIGHT → FULL) |
| Checkpoint 2, interview | market impact | FULL row 379 (ep 072) + iceberg FULL this ep (row 399) |
| Q2 | eating through the book | FULL row 200 (ep 032) + this ep (row 398) |
| Checkpoint 3, Q3, interview | stop order becomes market order; gap | FULL this ep (row 400) |
| Interview | limit order, iceberg, dark pool (row 378 FULL ep 072), market impact (row 379), stop-loss (this ep) | all FULL |
| Q4 (older term, with cue) | bid, ask, spread as price of trading immediately | FULL row 199 (ep 032), cue given |

Recap line at the start assumes ep 076 taught broker / dealer / market maker (dealer FULL row 380, ep 072). Parent: check against ep 076's final wording.

Teaser: ep 078 = OD-06 Retail brokers and payment for order flow (STATUS Next episodes). Fri 18 Dec A/B are week review and Myth vs Math, so W7 #5 (bid-ask, liquidity, market impact) is not "tomorrow"; teaser points only to ep 078.

Possible pronunciation: "Xetra", "F I N R A", "C F T C", "S E C".

## Round 1 critic fixes
- Flash crash now linked to ep 076 (same morning), not the ethics block. Limit-order sentence split (two numbers max). "offers to buy at a penny" -> "buy prices of one penny" (stub bids). FINRA said as a word. Q4 answer: buying at the ask = the higher side of the spread.
