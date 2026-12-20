# CRITIC_REPORT ep 086 (fresh critic, Sat 19 Dec 2026)

Data: market-news-lab main 92e827f (2026-12-18 01:38 UTC; `git fetch` shows no newer commit). All market numbers recomputed with own Python from prices.csv.

**Overall: 2 FIX, 0 FAIL. Blocks the build until fixed.**

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | File saved early Fri Berlin; newest full closes US Thu 17 Dec; no Thu Europe, no Fri closes | commit 01:38 UTC = 02:38 Berlin; 17 Dec rows: no DAX/SX5E/EEM; 18 Dec rows only BTC, ETH, EURUSD, USDJPY | PASS | |
| 2 | S&P 500 "about three percent, to about seven thousand two hundred" | 6974.08 → 7196.60 = +3.19%; AP (BNN) "jumped 3.2 per cent" | PASS | |
| 3 | Nasdaq 100 "more than four percent" | +4.39% | PASS | |
| 4 | Cause: AP quote "rocketed higher Thursday as Nvidia and other stocks tied to the artificial intelligence boom kept rallying"; Nvidia "almost twelve percent" | BNN/AP: quote verbatim; "Nvidia's rally of 11.9 per cent" | PASS | |
| 5 | ECB raised rates Thursday, per AP; size left out | AP: central banks "including the European Central Bank on Thursday, have been raising rates"; an economic calendar shows 2.65% → 2.90% (tier 3, not used). Attribution and leaving out the size are fair | PASS | |
| 6 | 10-year "about eight basis points, to just under five percent" | 4.895 → 4.971 = +7.6 bp (AP says 4.90 → 4.99; script follows the file, as the rules require) | PASS | |
| 7 | Gold "more than two percent, to about 3,725" | +2.37%, 3725.10 | PASS | |
| 8 | Oil left out: AP +4% to 89.66 vs file 87.23 (+1.22%) | confirmed both | PASS | |
| 9 | Week Fri 11 → Thu 17: S&P "about two", NDX "about four", gold "almost where it started" | +1.85%, +4.16%, −0.50% | PASS | |
| 10 | Correction: ep 081 said gold −1% to ~3,700; revised "nearly three percent, to about 3,640"; Brent "nearly two percent, not one"; Wed "about three and a half" | old 9e67f53: 3699.70 (−1.18% from Fri); new: 3638.80 → −2.80%; Brent 84.77 → 86.18 = +1.66%; Wed +3.62%. Ep 081 line 23 matches what is quoted | PASS | |
| 11 | "TheStreet credited chip stocks, after Apple announced a memory-chip deal with Micron" | TheStreet, 16 Dec 2026 (Neil Sethi): gives **two** reasons for the chip rally: the 8.5 bn dollar Apple-Micron deal **and** China's foreign ministry saying the US was willing to export more chips to China. The script gives only one, so it reads as a single cause (checks 3 and 9) | **FIX** | Replace "Since then I found one: the financial site TheStreet credited chip stocks, after Apple announced a memory-chip deal with Micron." with: "Since then I found one. The financial site TheStreet credited chip stocks, and pointed to two pieces of news. Apple announced a memory-chip deal with Micron. And China's foreign ministry said America was willing to sell China more chips." |
| 12 | "Last Thursday the S&P 500 fell about three percent" | 10 Dec −2.91% | PASS | |
| 13 | "market makers tend to widen spreads" in big swings; file can't show spreads | TAUGHT row 389 (076); framed as tendency, not as this week's cause | PASS | |
| 14 | Kyle (1985): tightness, depth, resiliency | Kyle 1985 Econometrica defines exactly these three; CFA L1 Market Organization (low spread, depth, resiliency) | PASS | |
| 15 | Big German share vs thin small share examples | labelled "can have"; round, plausible; mechanism right | PASS | |
| 16 | Impact driven by size vs daily volume; 4x size ≈ 2x cost per share, "rough rule" | square-root law (Almgren et al. 2005 exponent ~0.6; Tóth et al. 2011; Frazzini-Israel-Moskowitz 2018) | PASS | |
| 17 | Splitting orders: impact vs drift and others guessing | Almgren-Chriss 2000; Perold 1988 | PASS | |
| 18 | 1 m shares, 100,000/day, a quarter → about 40 days | 1,000,000 / 25,000 = 40; result stated, no arithmetic spoken; max 2 numbers per sentence | PASS | |
| 19 | March 2020: NY Fed liquidity "deteriorated significantly"; Treasury spreads worsened more than German, British, Japanese; foreign investors and US funds selling | Liberty Street, July 2022: "sovereign bond liquidity deteriorated significantly in March 2020"; spread deterioration "more pronounced for U.S. Treasuries than for German, U.K., and Japan"; foreign investors and US domestic mutual funds "large net sellers" | PASS | |
| 20 | Fed 15 Mar at least 500 bn Treasuries; 23 Mar as much as needed | Fed press releases 15 and 23 Mar 2020 | PASS | |
| 21 | Woodford: daily dealing, small and unlisted holdings, about 3.6 bn pounds, Kent asked for whole holding, suspended 3 June 2019, never reopened; FCA 2025 said liquidity badly managed; at tribunal as of that notice | FCA decision notice 2025: "around £3.6 billion" (2.4); KCC instructed full redemption 31 May 2019 (4.25-4.26); suspended 3 Jun 2019; 15 Oct 2019 wind-up (4.27); referred to Upper Tribunal (p. 2); Principle 2 breach, liquidity profile, stress tests, ignored warnings. FCA statement 2019 confirms 3 June | PASS | |
| 22 | "American mutual funds must sort their holdings by how many days they would take to sell, and may keep at most fifteen percent in assets that can't be sold within a week" | SEC Rule 22e-4 (2016 release; final rule page): four buckets, yes. But the 15% rule is a limit on **buying**: a fund may not *acquire* an illiquid investment if more than 15% of net assets would then be illiquid; if it goes over (e.g. prices move), it must report to the board and the SEC, not sell at once. "Illiquid" also means can't be sold in 7 days *without significantly changing the market value*. No repeal or change found as of Dec 2026 (2026 SEC proposals cover interval funds, Rule 23c-3, not 22e-4) | **FIX** | Replace "and may keep at most fifteen percent in assets that can't be sold within a week." with: "and may not buy more of the assets that can't be sold within a week without moving the price a lot, once those make up fifteen percent of the fund." |
| 23 | Liquidity premium link | Amihud-Mendelson 1986; TAUGHT row 369 (071) | PASS | |
| 24 | Strongest counter-view (check 4) | Square-root rule not universal (labelled "rough rule"); March 2020 structural vs shock debate (Duffie 2020) not spoken but not contradicted; industry view that daily dealing plus tools (swing pricing, gates) is workable, script says only "rules push against it", which is fair | PASS | |
| 25 | Teaching order (check 5) | spread recapped before use; "market impact" taught 072 and re-explained; "unlisted" taught row 97 (020); "basis point" FULL 023; "mutual fund" FULL 004 | PASS | |
| 26 | Mechanisms, not math (check 7) | no formula spoken; no sentence with more than two numbers (dates and index names aside) | PASS | |
| 27 | Language (check 8) | Clean. "F C A" spelled for TTS; numbers in words. Optional: "Next, in episode eighty-seven, today:" could read "Next, later today in episode eighty-seven:" (not a FIX) | PASS | |
| 28 | Statistical precision (check 9) | no named statistic, no confidence range | PASS | |
| 29 | Teaser: ep 087 short selling, margin, leverage | episodes/087/meta.json, same day slot B: matches | PASS | |
| 30 | Rules (check 10) | no buy advice, ends "Educational, not financial advice.", no personal data | PASS | |

## Check 6: questions vs teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint 1 (three sides) | cost/tightness, depth, resilience | NEW this ep, definition + mechanism + two examples (car picture; German vs small share) → FULL justified | PASS |
| Checkpoint 2 (why split, risk of slow) | market impact; size vs daily trading; fast/slow trade-off | row 379 FULL (072) + re-taught today with mechanism and two examples | PASS |
| Checkpoint 3 (liquidity mismatch) | liquidity mismatch | NEW FULL (definition, mechanism, Woodford) | PASS |
| Q1 (narrow spread, thin book) | spread, depth, eating through the book | spread row 200 (032) recapped at lesson start; depth today; eating through the book row 398 (077, last lesson) and recapped today | PASS |
| Q2 (half a day's trading) | market impact, splitting, drift | as checkpoint 2 | PASS |
| Q3 (Woodford) | unlisted/small shares slow to sell; suspension; mismatch | today FULL; unlisted row 97 FULL (020) | PASS |
| Q4 older (spread in big swings) | market maker earns spread, inventory risk; uncertainty → wider spreads / smaller sizes | rows 388, 389 FULL (076), more than 4 eps ago, but one-sentence cue given in the question | PASS |
| Interview + model answer | liquidity risk (three sides), days to sell, matching promise to assets, stress test | today FULL; stress test row 139 FULL (044), old, but model answer explains it in the same sentence ("what if many investors leave at once while trading dries up") | PASS |
| LEDGER.md proposals | four new FULL rows | each has definition, mechanism, example in the lesson; Rule 22e-4 wording in the row should follow FIX 22 | PASS (update row text after FIX 22) |

## Not proven (change nothing)
- AP puts the 10-year at 4.99 (9 bp); the file says 4.971 (7.6 bp). Script follows the file; both are "just under five percent".
- ECB rise size (2.65% → 2.90%) seen only on a tier-3 calendar site; leaving it out is right.
- Kent's holding: FCA says 237 m pounds (6.5% of NAV); notes.md cites CNBC "about 250 m". Not spoken; writer may correct notes.md.

## Round 2 (fresh critic, 18 Dec 2026; changed lines only)
| Round-1 FIX | Where now | Result |
|---|---|---|
| 11 TheStreet two reasons | script line 27, exact critic wording; one number-free sentence each, flows from "I found no published reason" | PASS |
| 22 Rule 22e-4 | script line 105, exact wording; one number (fifteen percent); "As of this month" kept; LEDGER.md row 7 updated (buy limit, report not forced sale) | PASS |
| Bookkeeping | notes.md line 44 still says "max 15% of net assets in illiquid investments" (contradicts the fix; line 67 records the change) | FIX (notes only) |

Exact fix, notes.md line 44: replace "max 15% of net assets in illiquid investments (cannot be sold in 7 calendar days or less without significantly changing market value)" with "may not acquire more illiquid investments (cannot be sold in 7 calendar days or less without significantly changing market value) once they exceed 15% of net assets; if over, report to the board and the SEC, no forced sale".

**Round 2 verdict: script PASS; one notes.md FIX (bookkeeping, no re-check needed).**
