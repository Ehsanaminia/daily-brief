# CRITIC REPORT: ep 087 (MM W7-6 Short selling, margin, leverage), Sat 19 Dec 2026

Critic: fresh agent, did not write the script. Round 1.
**Overall: 2 FIX, 0 FAIL. Blocks the build until both are fixed.**

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Opening: "The weekend markets update is in the first episode of the day, episode eighty-six." | 086 script line 1 (weekend markets look) and line 163 ("Next, in episode eighty-seven, today: short selling, margin and leverage") | PASS | — |
| 2 | Recap: "the spread is the price of trading right now, liquidity is how much you can trade without moving the price much, and market impact is the move that your own big order causes." | 086 teaches liquidity as three sides (cost/tightness, depth, resilience; Kyle 1985; 086 lines 39-59) and warns "a narrow spread alone can fool you" (line 119). The recap's definition is depth only, so it narrows what 086 just taught. | FIX | Replace the recap sentence with: "A quick recap. In episode eighty-six: liquidity has three sides, cost, depth and resilience, and it disappears in a storm. Market impact is the move that your own big order causes." |
| 3 | Short sale mechanism, fee, dividend to lender, long/short | BKM Investments ch. 3 (short sales); CFA L1 Market Organization and Structure | PASS | — |
| 4 | Gain capped at sale price, loss unlimited; examples 100→50 gain 50, 100→300 loss 200 | BKM ch. 3; arithmetic recomputed | PASS | — |
| 5 | Squeeze definition (rise forces buy-backs, buying pushes price up) | BKM; SEC GameStop staff report (Oct 2021) | PASS | — |
| 6 | Porsche 26 Oct 2008 (Sunday): about three quarters incl. options; about 43% shares | Porsche SE press release 26 Oct 2008: 42.6% + 31.5% cash-settled options = 74.1%. 26 Oct 2008 was a Sunday. | PASS | — |
| 7 | Lower Saxony about a fifth; about one share in twenty left; shorts "more than twice that many" | Allen, Haas, Nowak, Tengulov, JFE 142(1) 2021, pp. 166-194 (RePEc): ~20%, free float ≤5.6%, short ~13% → 13/5.6 ≈ 2.3 | PASS | — |
| 8 | Fri close about 210, passed 1,000 by Tuesday, briefly most valuable listed company; short sellers lost more than 20 bn euros (JFE study) | Harvard Law School Forum summary of the JFE paper (15 Sep 2021): "close the previous Friday of EUR 211", "surged past EUR 1,005 ... Tuesday, October 28, 2008", "briefly made VW the most valuable listed company globally", "losses of more than EUR 20 billion". JFE publication confirmed (econpapers RePEc jfinec v142 i1 p166-194). | PASS | — |
| 9 | Reg T: borrow up to half the purchase price; brokers may ask more; "as of December 2026" | SEC/FINRA Investor Bulletin "Understanding Margin Accounts"; 12 CFR 220.12 | PASS | — |
| 10 | FINRA maintenance minimum a quarter; many brokers more; broker can sell without asking | Same bulletin; FINRA Rule 4210 | PASS | — |
| 11 | Margin example: 10k own + 10k loan, −25% → own money halves; call after a fall of about a third at 25% maintenance | Recomputed: 15k−10k = 5k; (V−10k)/V = 0.25 → V = 13,333, fall 33.3% | PASS | — |
| 12 | Short sellers post margin and get calls when price rises | Reg T 150% short margin (12 CFR 220.12(c)); FINRA 4210 | PASS | — |
| 13 | Leverage definition; link to ep 083 (100 m + 50 m → 150 m, gains and losses grow by half) | CFA L1 (leverage ratio = assets/equity); TAUGHT row 413 | PASS | — |
| 14 | 5x: −10% costs half, −20% wipes out own money | Recomputed: 500×0.1 = 50 of 100; 500×0.2 = 100 | PASS | — |
| 15 | Archegos: family office of Bill Hwang; several banks, partly swaps, each saw only its part; ~1.5 bn (Mar 2020) → >36 bn, ~160 bn positions at peak, "more than four times its own money" | SEC press release 2022-70 (27 Apr 2022): "approximately $1.5 billion ... in March 2020 to more than $36 billion with $160 billion in exposure at its peak in March 2021"; 160/36 ≈ 4.4 | PASS | — |
| 16 | Late Mar 2021 falls, unmet margin calls, block sales; Credit Suisse lost about 5.5 bn dollars "by its own report" | SEC 2022-70; Credit Suisse Special Committee report (Paul, Weiss), 29 Jul 2021, published by Credit Suisse: about $5.5 bn | PASS | — |
| 17 | 2024 New York jury convicted Hwang of fraud | SDNY jury verdict 10 Jul 2024 (securities fraud, wire fraud, market manipulation; 10 of 11 counts) | PASS | — |
| 18 | Cause: "Leverage did not cause those shares to fall. It turned a fall into a forced sale ..." | Consistent with SEC 2022-70 and CS report (the fall itself is attributed to price declines, trigger not stated). No unsourced market-move cause. | PASS (check 3) | — |
| 19 | Boehmer and Wu (2013): more short selling → prices more accurate | Review of Financial Studies 26(2) 2013, "Short Selling and the Price Discovery Process": shorting makes prices more informationally efficient. Single finding, no single-cause issue. | PASS | — |
| 20 | Wirecard: Feb 2019 FT reports, BaFin banned new short positions for two months; June 2020 1.9 bn euros probably did not exist, insolvency within days | BaFin general decree 18 Feb 2019 (Art. 20 EU SSR, to 18 Apr 2019; ESMA positive opinion); Wirecard ad hoc 22 Jun 2020; insolvency application 25 Jun 2020 | PASS | — |
| 21 | Beber and Pagano (JF 2013): bans hurt liquidity, slowed price discovery, mostly failed to hold up prices | Journal of Finance 68(1) 2013, conclusion: detrimental for liquidity, slowed price discovery, failed to support prices except possibly US financials. All three findings given (check 9 PASS). | PASS | — |
| 22 | EU rules as of Dec 2026: large shorts reported, temporary bans | EU SSR 236/2012 (Art. 5-6 reporting/disclosure, Art. 20 temporary restrictions); Delegated Reg. 2022/27 | PASS | — |
| 23 | Counter-view (check 4): strongest opposing view of short selling (rumours, piling on in panics; regulators' 2008 rationale) and its strongest defence both given fairly | — | PASS | — |
| 24 | Teaching (check 5): terms before taught. Prime broker (row 413 FULL), collateral (row 208 FULL), liquidity (row 369 + ep 086), market impact (row 379 FULL), price discovery (ep 072, row 375). Swaps/options mentioned only, flagged as later. | TAUGHT.md | PASS | — |
| 25 | Check 7: no spoken formula; no sentence with more than two numbers (dates aside); results stated | Line-by-line scan | PASS | — |
| 26 | Quiz Q2 answer: "Porsche and Lower Saxony together covered almost all the ordinary shares, so very few were left to buy back." | Language/logic: short sellers had to buy shares in the market; "left to buy back" is muddled (nothing is "left to buy back"; few shares were left for them to buy). | FIX | Replace with: "A rising price forces short sellers to buy back, and their buying pushes it higher still. At Volkswagen, Porsche and Lower Saxony together held almost all the ordinary shares, so very few were left for short sellers to buy." |
| 27 | Teaser: Sunday lesson seven, life of a trade: clearing, settlement, custody, corporate actions | CURRICULUM_v4.md W7 #7; STATUS.md next run Sun 20 Dec A/B = W7 #7, #8 | PASS | — |
| 28 | Language (check 8): voice list covers Archegos, Hwang, Boehmer, BaFin, FINRA; numbers written as words; date Sat 19 Dec 2026 correct | — | PASS (except row 26) | — |
| 29 | Check 9: no named performance statistic, no confidence range | — | PASS | — |
| 30 | Check 10: no buy advice; ends "Educational, not financial advice."; no personal data | — | PASS | — |

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint 1 (why can a short lose more than the sale price) | short selling, capped gain, unlimited loss | New row FULL, 087 idea 1 (def, mechanism, two examples) — verified in script | PASS |
| Checkpoint 2 (what is a margin call) | maintenance margin, margin call | New row FULL, 087 idea 2 (flat picture, def, two examples) | PASS |
| Checkpoint 3 (5x leverage, −10%) | leverage | New row FULL, 087 idea 3 example 1 | PASS |
| Quiz Q1 (max gain and loss of a short at 100) | short selling, capped gain, unlimited loss | FULL 087 idea 1 | PASS |
| Quiz Q2 (squeeze, why VW went so high) | short squeeze; VW 2008 share structure | FULL 087 idea 1 (def, mechanism, real case) | PASS (wording FIX row 26) |
| Quiz Q3 (half borrowed, −25%) | buying on margin, leverage | FULL 087 idea 2 example 1 (same numbers) | PASS |
| Quiz Q4 (prime broker service that makes shorting possible) | prime broker, lending securities, short selling | Row 413 FULL (ep 083, 18 Dec; within last 4 episodes) + one-sentence cue; short selling FULL today. "Hedge fund" (row 414 LIGHT) only in cue, not needed to answer | PASS |
| Interview (what leverage does to risk) + model answer | leverage, margin call, collateral, forced sale, market impact, concentration, Archegos | leverage/margin call/Archegos FULL 087; collateral row 208 FULL (ep 034, re-used in idea 2 "shares as collateral"); market impact row 379 FULL (ep 072, re-explained in recap and idea 3 ex. 2); concentration plain word, explained in Archegos | PASS |
| LEDGER proposals | 6 FULL rows, family office LIGHT, swaps/options MENTIONED | Each FULL row has definition, mechanism and example in the script; grades honest | PASS |
| Teaser | Life of a trade | Matches CURRICULUM W7 #7 | PASS |

## Not proven objections (change nothing)
- "Credit Suisse ... by its own report": the report was by outside counsel (Paul, Weiss) for CS's board special committee; CS published it, so "its own report" is defensible.
- "Wirecard ... after the Financial Times questioned Wirecard's accounts, BaFin ... banned": BaFin's stated ground was a threat to market confidence (Art. 20 SSR), not the FT reports as such; the sentence gives sequence, not cause, so acceptable.
- Free float "about one share in twenty" uses the paper's upper bound 5.6% (100 − 74.1 − 20.3 ≈ 5.6); other press used 5.8%. Both round to one in twenty.
- Margin example uses euros under US rules; fine as a made-up round example.

Sources: Porsche SE press release 26 Oct 2008; Allen, Haas, Nowak, Tengulov, JFE 142(1) 2021 (econpapers.repec.org/RePEc:eee:jfinec:v:142:y:2021:i:1:p:166-194) and Harvard Law School Forum summary 15 Sep 2021; SEC/FINRA Investor Bulletin "Understanding Margin Accounts"; 12 CFR 220.12; FINRA Rule 4210; SEC press release 2022-70; Credit Suisse Special Committee report 29 Jul 2021; BaFin general decree 18 Feb 2019 and ESMA opinion; Boehmer and Wu, RFS 2013; Beber and Pagano, JF 2013; EU SSR 236/2012.

## Round 2 (fresh critic, 18 Dec 2026; changed lines only)
| Round-1 FIX | Where now | Result |
|---|---|---|
| 2 Recap | script line 5, exact wording; matches 086 lines 39, 49, 63, 95, 119 (three sides cost, depth, resilience; disappears in a storm); market impact definition kept | PASS |
| 26 Quiz Q2 answer | script line 135, exact wording; logic now right (few shares left for short sellers to buy) | PASS |

Optional (not a FIX): notes.md line 8 still describes the recap as "spread, liquidity, market impact"; could read "liquidity's three sides (cost, depth, resilience), storm, market impact".

**Round 2 verdict: PASS.**
