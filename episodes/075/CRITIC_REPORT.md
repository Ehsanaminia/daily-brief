# CRITIC REPORT: ep 075 (Wed 16 Dec 2026, slot E spaced review), round 1

Critic: fresh agent, did not write the script. Inputs: `script.txt`, `notes.md`, `LEDGER.md`, `meta.json`; CRITIC.md; WRITER.md s2 (slot E); TAUGHT.md rows 67, 68, 137, 141, 142, 151, 152, 156, 157, 159, 162, 167, 169, 174, 175, 176, 179, 181, 192; source scripts of eps 015, 017, 018, 019, 020, 022, 023; overlap check against D 074 (same day), D 069, E 070 (14 Dec), D 051.

**Overall: 2 FIX, 0 FAIL.** No Atlas card: correct (next card's gate is W7; W7 #1 and #2 taught today in eps 071/072, block not finished; intro wording "until the block on how markets really work is finished" is accurate).

## Recomputed numbers (own script, /tmp/crit075.py, on market-news-lab/data/prices.csv)
- S&P 500, 20 Nov 2026: 7,175.83 to 6,910.39 = −265.44 points, −3.70%. Spoken "about two hundred and sixty-five points", "under four percent": PASS.
- Black Monday 19 Oct 1987: 282.70 to 224.84 = −57.86 points, −20.47%. Spoken "about fifty-eight points", "about twenty percent": PASS.
- Bitcoin vs S&P 500, 250 daily raw returns, year to 27 Nov 2026: beta 1.40, R squared 0.23. Nasdaq 100: beta 1.46, R squared 0.88. Spoken "close to the Nasdaq's", "about a quarter": PASS (but see FIX 1 for the date).
- 100 / 1.05^10 = 61.4; 100 / 1.07^10 = 50.8. Spoken "about sixty", "about fifty": PASS.
- Shleifer (1986, JF 41(3)): about +2.8% announcement-day abnormal return, S&P 500 additions 1976-83. Spoken "almost three percent": PASS.
- Ep 022 champion: +13% vs index +11% (first half), about −10% vs −3.5% (second half). Spoken without numbers ("beat ... did worse"): PASS.
- Spoken words (pauses removed): 1,170, about 7 min at +12%: consistent with notes.

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 intro: ep 075 on Wed 16 Dec; markets in ep 071; no Atlas card | 16 Dec 2026 is a Wednesday; ep 071 meta: slot A, 16 Dec, carries markets; STATUS Atlas line: gate W7 | PASS | — |
| 2 | Item One (L5-11): soup, sampling error = bad luck, bias = wrong place; more data shrinks error, not bias | Ep 015 L11 verbatim match; TAUGHT row 142 FULL. Standard (CFA L1 Quant, sampling and estimation; Newbold et al.) | PASS | — |
| 3 | Item Two (L15-21): type I = false alarm (lucky called skilled), type II = miss; stricter bar = fewer false alarms, more misses; more data helps both | Ep 017 L43 match; row 152 FULL. CFA L1 Quant (hypothesis testing): only a larger sample reduces both for a given test | PASS | — |
| 4 | Item Three L25-29: beta, R squared definitions; same beta, different total risk | Ep 018 L13, L17, L27 match; rows 137, 156, 159 FULL. Mechanism correct: same beta gives same market risk; lower R squared means more own-risk | PASS | — |
| 5 | Item Three L31: "In episode eighteen, Bitcoin's beta over the past year was close to the Nasdaq's. But its R squared was only about a quarter, so most of its swings came from its own story." | (a) Check 2: "the past year" heard on 16 Dec is not the window (year to 27 Nov, ep 018 notes); dates must say "as of". (b) Overlap: E 070 (Mon 14 Dec, two days ago) item Six quizzed the same Bitcoin case and answer ("much of Bitcoin's risk has nothing to do with the market at all", ep 070 L61). Rows differ (137 vs 159), but the listener hears the same example and conclusion twice in three days. Fix: make it the ep 018 contrast with the Nasdaq (new for this listener this week) and date it. Nasdaq 100 R squared 0.879 recomputed, ep 018 L17 "almost ninety percent" | FIX | Replace the two sentences with: "In episode eighteen, over the year to the twenty-seventh of November, Bitcoin's beta was close to the Nasdaq's. But the Nasdaq's R squared was almost ninety percent, and Bitcoin's only about a quarter. So the Nasdaq's swings were mostly the market's, while most of Bitcoin's came from its own story." Keep the following sentence "Beta only sees the part of risk that moves with the market." In notes.md item 3 add: "Nasdaq 100 R squared about 0.88 ('almost ninety percent', ep 018 L17), same window; E 070 item Six used Bitcoin's loose link on 14 Dec, so today's item uses the Nasdaq contrast instead." |
| 6 | Item Four (L35-41): natural experiment; S&P 500 inclusion; Shleifer 1986 almost 3%; jump much smaller now | Ep 019 L31 match; row 167 FULL, row 162 FULL (cued: "Correlation alone can't prove a cause"); index fund FULL (ep 004). Shleifer (1986) JF; Greenwood and Sammon (JF 2025) "The Disappearing Index Effect" | PASS | — |
| 7 | Item Five (L45-51): two direct channels; far-off profits shrink most; young vs mature; 100 euros in ten years, about sixty vs fifty | Ep 020 L21-25 match; row 169 FULL (slower demand channel LIGHT, correctly not used); PV/discount rate rows 67, 68 FULL, re-explained in L45. Mechanism standard (equity duration; Damodaran; CFA L1 Equity valuation) | PASS | — |
| 8 | Item Six L61: "In episode twenty-two, we tried ninety-six versions of one moving-average rule." | Check 5 / check 6: "moving average" is TAUGHT row 179 LIGHT. It is not needed to answer the question, but it is a term used in today's reminder that was never FULL-taught and is not explained here. The plain label from ep 022 ("one simple rule") loses nothing | FIX | Replace with: "In episode twenty-two, we tried ninety-six versions of one simple trend rule." |
| 9 | Item Six (L55-61) rest: backtest, overfitting, exam analogy, out of sample | Ep 022 L7, L13-19 match; rows 174, 175, 176 FULL; out of sample re-explained ("on data it never saw"). Bailey, Borwein, López de Prado and Zhu (2014, Notices of the AMS) on backtest overfitting | PASS | — |
| 10 | Item Seven (L65-71): points depend on level, compare in percent | Ep 023 L25 match; row 181 FULL; numbers recomputed above | PASS | — |
| 11 | Closing summary L75 and teaser L77 | Summary matches the seven items. Teaser "keeps going through the older lessons, in order" matches STATUS/LEDGER next E (eps 025 onward; Fri 18 Dec 045/048) | PASS | — |
| 12 | Check 3 causes | No market-move explanations. Shleifer cause (forced buying) is the paper's own conclusion | PASS | — |
| 13 | Check 7 mechanisms not math | No formula or worked arithmetic spoken. Max two numbers per sentence (L49 "five percent ... sixty", L67 "nineteen eighty-seven ... fifty-eight"). FIX 1 text keeps one number per clause, two per sentence max | PASS | — |
| 14 | Check 8 language | Grammar clean; "S and P 500", "R squared", "Shleifer" as in eps 018/019 (already voiced). British spelling "memorises" consistent with earlier episodes | PASS | — |
| 15 | Check 9 statistical precision | Beta and R squared: notes.md item 3 says raw daily returns (as ep 014/018 notes). No alpha, no small-sample ranges. Shleifer summarised with a single cause: the paper's conclusion is downward-sloping demand (price pressure); the "smaller now" update is stated | PASS | — |
| 16 | Check 10 rules | No buy/sell advice; ends "Educational, not financial advice."; no personal data | PASS | — |
| 17 | Overlap D 074 (same day) and D 069 | D 074 rows 371, 072-a/d, 073 new-a, 309, 310, 325, 308, 333, 344, 352, 364, 365; D 069 rows 341, 349, 362, 366, 292, 295, 296, 300, 272, 303, 309, 310, 324, 334, 335, 258, 263, 268, 270. None of 142, 152, 156, 159, 167, 169, 175, 181 | PASS | — |
| 18 | LEDGER.md proposals | Only "Later" column additions, no grade changes; matches the script. After FIX 1, row 156 note "075 re-explained" stays correct | PASS | — |

## Table 2: check 6, questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 ten times more data: which error fixed | sample/population; sampling error vs sampling bias | row 141 FULL ep 015 L9; row 142 FULL ep 015 L11; re-explained today L7 (soup) | PASS |
| Q2 stricter bar for "skilled" | type I/II errors; significance cut-off as a bar | row 152 FULL ep 017 L43; row 151 FULL ep 017 L37; re-explained L15 ("bar" is a plain-language cue) | PASS |
| Q3 same beta, different R squared: same risk? | beta; R squared; market vs own (total) risk | row 137 FULL ep 014; row 156 FULL ep 018 L17; row 159 FULL ep 018 L27; row 192 FULL ep 027 (market risk); all re-explained L25 | PASS |
| Q4 why S&P 500 inclusion tests buying pressure | natural experiment; correlation vs causation; index fund must buy | row 167 FULL ep 019 L31; row 162 FULL ep 019 (cued L35); index fund FULL ep 004; re-explained L35 | PASS |
| Q5 young vs mature firm when rates rise | discount rate / present value; two channels | rows 67, 68 FULL ep 007 (re-explained L45); row 169 FULL ep 020 L21-25 | PASS |
| Q6 best of many versions on new data | backtest; overfitting; out of sample | rows 174, 175, 176 FULL ep 022 L7, L17, L19; re-explained L55-61. "Moving average" (row 179 LIGHT) appears in the answer but is not needed: see FIX 2 | PASS (term fixed by FIX 2) |
| Q7 −265 points vs −58 points: which worse | points depend on the level; percent change | row 181 FULL ep 023 L25; answer re-explains | PASS |

Recall rule: every older concept is re-explained in its reminder before the question. Teaser: matches the next E plan.

## Not proven objections (they change nothing)
- Item Four, "nothing about the business changes": Denis, McConnell, Ovtchinnikov and Yu (2003, JF) find S&P 500 inclusion is followed by higher analyst forecasts and realised earnings (possible certification or monitoring effect), so inclusion is not a perfectly clean experiment. The script's "the buying itself is the most likely cause" is hedged enough; ep 019 taught the same framing.
- Item Four and D 074 Q9 (same day) both use "index funds have to buy" (forced buying). Different concepts and questions (natural experiment vs free float weighting); repetition reinforces rather than duplicates.
- Row 142 was also re-explained in D 051 (10 Dec, six days ago). Outside the 4-day D window in WRITER.md s2; notes.md's overlap section could mention it.
- Item Two "More data helps both": at a fixed significance level, more data lowers only type II; it lets you lower both by also tightening the bar. Matches ep 017 and the CFA wording; acceptable simplification.

OVERALL: FIX/FAIL (2 items)

## Round 2

Critic: fresh agent (wrote neither the script nor round 1). Re-checked only the lines changed per FIXES.md: script L31 and L61; notes.md item 3, item 6 and word count. Verified against ep 018 script.txt (L17, L27) and notes.md (data table lines 6, 13, 17).

| # | Changed line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| R1 | L31 "In episode eighteen, over the year to the twenty-seventh of November, Bitcoin's beta was close to the Nasdaq's." | Ep 018 notes L6: window 28 Nov 2025 to 27 Nov 2026; L17 Bitcoin beta 1.414; L11 Nasdaq 100 beta 1.455; ep 018 L27 "about one point four, close to the Nasdaq's". Date now stated ("as of" rule met). Numbers: two (episode, date) | PASS | — |
| R2 | L31 "But the Nasdaq's R squared was almost ninety percent, and Bitcoin's only about a quarter." | Ep 018 notes L13: Nasdaq 100 R squared 0.879 ("almost ninety percent", ep 018 L17, vs S&P 500); L17: Bitcoin 0.236 ("about a quarter", ep 018 L27). Same window, raw daily returns (ep 018 notes L23: no risk-free rate subtracted), stated in notes.md item 3 (check 9). Two numbers; no formula | PASS | — |
| R3 | L31 "So the Nasdaq's swings were mostly the market's, while most of Bitcoin's came from its own story." | Correct reading of R squared (share of variation explained; ep 018 L17, notes L26). Mechanism, no numbers. Next sentence kept as asked. Overlap with E 070 resolved: ep 070 uses the Nasdaq only as a benchmark (L27-31), not R squared | PASS | — |
| R4 | L61 "In episode twenty-two, we tried ninety-six versions of one simple trend rule." | "Moving average" (row 179 LIGHT) removed. "Trend rule" is plain English, not quizzed or needed for Q6; ep 022 L13 itself says "the trend looks up" and "one simple rule". Two numbers | PASS | — |
| R5 | notes.md item 3 and item 6 | Item 3: Nasdaq R squared about 0.88, same window, E 070 overlap note: matches ep 018 notes. Item 6: spoken wording recorded, row 179 LIGHT noted. Word count "about 1,190": recounted 1,188 spoken words (pauses removed) | PASS | — |
| R6 | Check 6, 7, 8 on changed lines | Concepts used (beta row 137, R squared row 156, own vs market risk row 159, backtest/overfitting rows 174-175) all FULL and re-explained in the same items. No sentence with more than two numbers; no spoken formula or calculation. Grammar clean ("and Bitcoin's only about a quarter" is a correct ellipsis); no new hard-to-voice words | PASS | — |

No new problems found.

ROUND 2: PASS
