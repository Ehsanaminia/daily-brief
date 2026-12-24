# Critic report, ep 116 (Replay 2: factor models/APT and Monte Carlo), fresh agent

Definitions were checked from textbook knowledge (CFA L2 multifactor models; Bodie, Kane, Marcus ch. 10; Ross 1976), not re-opened online. Numbers were recomputed with my own script.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Factor, exposure, specific risk, factor model | Standard; same as ep 040 | PASS | |
| 2 | APT: well-spread, same exposures, same expected return; no list of factors; CAPM has one | Standard | PASS | |
| 3 | Arbitrage price mechanism (buy, price up, promised return down) | Correct direction | PASS | |
| 4 | Fan: middle about 155,000; 1 in 20 under 95,000; 1 in 20 over 250,000 | 400,000 own paths: 156,253 / 93,563 / 254,656; 3% mean gives 128,705 | PASS | |
| 5 | Anna under 5,000, Maria about 150,000, equal without withdrawals | Exact: 4,921 / 149,559 / 365,355 both | PASS | |
| 6 | "And both get exactly the same twenty yearly returns: ... twenty percent each." | Check 7: five numbers in one sentence, the key set-up of the example | FIX | Old: "And both get exactly the same twenty yearly returns: eighteen good years with six percent, and two bad ones, with a loss of twenty percent each." New: "And both get exactly the same yearly returns. Eighteen years are good, with six percent each. Two years are bad, with a loss of twenty percent each." |
| 7 | "The average told you one story." | Check 9: 155,000 is the middle path (median). The average end value is higher, about 163,000 | FIX | Old: "The average told you one story." New: "The middle told you one story." |
| 8 | "you have more than two hundred and fifty." | Check 8: unit missing; heard as 250 euros or percent | FIX | Old: "you have more than two hundred and fifty." New: "you have more than two hundred and fifty thousand." |
| 9 | Fund 9 vs 8.5 | Notes state the return basis; "alpha" not spoken | PASS | |
| 10 | Causes, advice, disclaimer, personal data | No real market move, no advice, disclaimer present | PASS | |
| 11 | Examples new vs 040/041 | Town, exporter, roaster, baskets, airport, Anna and Maria: none in 040/041 | PASS | |
| 12 | Hard-lesson load | 3 ideas; each has picture, definition, mechanism, two examples (one breaks), why it matters, "in short"; checkpoint and recap present; no researcher named | PASS | |
| 13 | Teaser | Ep 117 is a five-question mock interview; Q5 uses factors | PASS | |

| Question | Concepts needed | TAUGHT.md grade and episode | Result |
|---|---|---|---|
| Checkpoint | hidden factor bet | row 251 FULL ep 040, re-explained | PASS |
| Interview | factor, hidden bet, specific risk | 246, 251 FULL ep 040; 191 FULL ep 027; all re-explained | PASS |
| Q1 | negative exposure (input cost up, profit and share down) | 246 FULL; chain walked in ep 040 (airline and oil) | PASS |
| Q2 | APT price mechanism | 249 FULL; chain walked in ep 040 | PASS |
| Q3 | fan chart widening | 252 FULL ep 041, reason given here | PASS |
| Q4 | order of returns | 253 FULL ep 041 | PASS |

Not proven / no change required:
- About 2,280 spoken words against the 1,700 to 1,900 guide (replay 1: about 2,100). Defensible for a slow replay.
- CAPM vs APT "the whole difference that you need to remember" is a simplification: they also rest on different assumptions (ep 040 said so).

Verdict: 3 FIX, 0 FAIL.

## Round 2 (24 Dec 2026): PASS
All 3 changed lines rechecked: returns split into short sentences (18 + 2 = 20 years), "The middle" fits the median path, unit "thousand" added. Flow and number rule fine.
