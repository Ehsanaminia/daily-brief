# CRITIC REPORT: ep 061 (Sat 12 Dec 2026, slot E spaced review moved from Fri 11 Dec), round 1

Critic: fresh agent (Force 2), did not write the script. Inputs: script.txt, notes.md, ledger.md, meta.json, TAUGHT.md, CRITIC.md, WRITER.md s2, CURRICULUM.md s2, STATUS.md, atlas/ATLAS_PLAN.md, atlas/ATLAS_SCHEDULE.csv, scripts/notes of eps 004, 006, 007, 016, 025, 034, 039, 040, 041, 043, 044, 051, 053, 059, 060.

**Verdict: FIX (blocks the build).** 1 FAIL (check 7: three numbers in one sentence) and 5 FIX. The facts behind items 1, 3, 4, 7 and 8 match the original lessons. Item 6 repeats what D 059 and D 060 taught and asked earlier today. Items 2 and 5 add or drop claims compared with the source lessons. The intro and the second-round wording are wrong now that ep 045 was dropped.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 "They come from episodes twenty-five to forty-five, picking up where Thursday's review stopped. The last one goes back to episode four." | After the orchestrator's change (notes L62) no item comes from ep 045. The first round ends at ep 044, and the last two items go back to eps 006 and 004 (three after fix 2). | FIX | Replace with: "They come from episodes twenty-five to forty-four, picking up where Thursday's review stopped. The last three go back to the oldest lessons." |
| 2 | Item 6 (L55-61), calm-data VaR line (row 264) | Rule (WRITER.md L22, CURRICULUM.md L44): skip anything D quizzed in the last 4 days. Today's D 059 L43-49 quizzed VaR, and its answer gives the same two reasons word for word: "Maybe the model was built on calm data, or a bell curve that misses fat tails. Either way, the line is too low". D 060 L23 model answer: "If they come from a calm year, they are too low, because calm spells and storms come in clusters." Notes L15 moved rows 265 and 267 out for this reason. Row 264's content was in both of today's D answers, so it is the same overlap. | FIX | Delete item 6 (L55-61 plus its [pause 1]). Then run the second round in episode order, 004, 006, 007, with the replacement block below (fix 2a). Ep 007 present value (rows 67, 68, 76 FULL) was not quizzed in D 051, 053, 059 or 060. Ep 034 reviewed ep 007's opportunity cost, so this is a true second idea. |
| 3 | L65 "Episodes one, two and three already had their second idea." | Check 7: three numbers in one sentence. The sentence also skips ep 004 and then comes back to it in item 8, so the order is out of episode order and confusing. | FAIL | Replaced by fix 2a ("The first three lessons already had theirs, so we go on with episode four"). |
| 4 | L21 "The risk is still there; it just shows up late, often all at once." | Ep 039 L49 says only that the swing looks smaller and the Sharpe ratio too high. Getmansky, Lo, Makarov (2004): smoothing spreads a true loss over several later reports (serial correlation). It shows up late and gradually, not "all at once". "All at once" is the rare-disaster mechanism (row 241), a different idea. This is new and partly wrong teaching. | FIX | Replace with: "The risk is still there; it just shows up later, spread over several reports." |
| 5 | Item 2 question "a high Sharpe ratio" (L17) | Check 6 recall rule: Sharpe (row 125 FULL ep 039) was last reviewed in ep 042 (6 Dec), not in the last 4 episodes, and the item gives no cue. Check 9: notes.md does not say raw or excess returns for the Sharpe ratio spoken here. | FIX | At the end of L15 add: "The Sharpe ratio, remember, is the extra return above a safe rate for each unit of swing." In notes.md item 2 add: "Sharpe ratio on excess returns (ep 039 definition, row 125)." |
| 6 | L51 "After publication, they earned more than half less on average, but they didn't disappear. So the answer was some of each." | Check 9: the study is summed up too simply. Ep 043 L55: "Part luck, part mistakes that got corrected, and part may be a lasting reward for risk." McLean and Pontiff (2016) put about a quarter of the drop down to luck (out of sample) and the extra fall after publication down to mispricing being traded away. They do not show that the remainder is risk ("may be"). The script drops luck and states "some of each" as the study's result. | FIX | Replace the last two sentences with: "After publication, they earned more than half less on average: partly luck in the original studies, and partly mistakes being traded away. But they didn't disappear, so part may be a lasting reward for risk." |
| 7 | L85 recap "calm data under a loss line" and the order of the list | Follows from fix 2. | FIX (with 2) | Replace the recap list with: "Eight ideas: the wider range for short records; smoothed prices; hidden factor bets; the order of returns; risk or mistake; the two kinds of fund; how often interest is added; and present value." |
| 8 | notes.md, ledger.md, meta.json out of date | Notes L9 ("next E continues ... from ep 006"), L29 (Quick list includes item 6), L37-38 (backtest and Disney-Pixar facts no longer used), items table rows 6-8. Ledger STATUS lines say ep 045 was covered and "next E: second round from ep 006". The ledger row list includes 264. meta.json title and description name "calm data" and the old order. | FIX | Writer: update the notes items table to 6 = ep 004 rows 39/40, 7 = ep 006 row 58, 8 = ep 007 rows 67, 68, 76 (quick). Delete notes L37-38 and correct L9 and L29. Ledger: rows 39, 40, 58, 67, 68, 76, 185, 242, 251, 253, 260 get "061 E review" (not 264). STATUS line: "first round done through ep 044 (ep 045 waits: D 059 quizzed it); second round: eps 004, 006, 007 done; next E: ep 045, then the second round from ep 008, plus eps 048-050, 055 once outside the D window." meta.json: title "Spaced review: short records, smoothed prices, hidden bets, order of returns, risk or mistake, two kinds of fund, compounding often, present value". In the description, replace "why a value at risk line built on calm data is too low" with "why a payment far in the future loses more value when rates rise", and put the fund and loan items in the new order. |

### Fix 2a: replacement block for L55-81 (items 6 to 8)

```
Six. Now the review starts its second round, back at the oldest lessons, with a second idea from each. The first three lessons already had theirs, so we go on with episode four: two kinds of fund. Both are baskets of many investments. A mutual fund is bought and sold at one price, calculated once a day, after the market closes. An exchange-traded fund, an E T F, trades on the stock exchange all day, just like a single share.

Quick question. Big news comes out in the late morning. You want out at once. Which kind of fund lets you sell at a price from right after the news, and which makes you wait?

[pause 6]

The E T F can be sold within minutes, at the market price right after the news. With the mutual fund, you only get the one price calculated after the close, whatever happened during the day.

[pause 1]

Seven. From episode six, how often interest is added. The same quoted rate costs more when interest is added more often, because you then pay interest on interest sooner. So you compare loans on the effective yearly rate, not the quoted one.

Quick question. Two loans both say ten percent a year. One adds interest once a year, the other every month. Which one really costs more?

[pause 6]

The one that adds interest every month. The interest starts earning interest within the year, so the effective rate is a little above ten percent. Always compare effective rates.

[pause 1]

Eight. From episode seven, present value. Money later is worth less than money today, because today's money could earn a return in the meantime. So a future payment is discounted back to today, at a rate that matches its risk. Two rules follow. The higher the rate, the lower the value today. And the further away the money, the more the rate matters.

Quick question. Two promises each pay one thousand dollars. One pays in two years, the other in thirty. Then the discount rate rises. Which promise loses more of its value today?

[pause 6]

The one in thirty years. The higher rate works against it for many more years, so its value today falls much further. The further away the money, the more the rate matters.
```
Source for item 8: ep 007 L11 ("This is called discounting, and the rate you use is called the discount rate"), L17 (rate matches the risk: opportunity cost), L19 ("One: the higher the discount rate, the lower the present value. Two: the further away the money, the more the rate matters."). No sentence has more than two numbers, and there are no formulas. After the fix, 3 of 8 items are mechanism questions (2, 4, 5).

## Checks that PASS

| # | Claim or line | Check and source | Result |
|---|---|---|---|
| P1 | Item 1: t-distribution, wider range, close to normal from about 30; three-year range "more than twice as wide" | Ep 025 L27 and L61 ("With three years, the range is more than twice as wide"). t(2 df, 95%) 4.30 / 1.96 = about 2.2. CFA L1 Quant. Check 9 met (says wider for small samples). D 051 L37 asked row 186 (statistics chain), not row 185. | PASS |
| P2 | Item 2 core: appraisals, property and private companies, swing understated, Sharpe too high, Lo and colleagues, hedge funds, "is this calm real" | Ep 039 L49, word for word. | PASS (except fixes 4 and 5) |
| P3 | Item 3: factor def, value = cheap vs book value, forty shares = one value bet | Ep 040 L9, L19, L39 ("That is one big bet on the value factor, not forty small ones"). Book value is named but not needed for the answer. | PASS |
| P4 | Item 4: same returns in a different order, about 700 m vs about 1.5 bn, forced sales at low prices | Ep 041 L13-15. One number per sentence. | PASS |
| P5 | Item 5 mechanism: risk survives publication, mistake shrinks; 2016, 97 patterns, "more than half less" (58%) | Ep 043 L55-59; notes L21 (McLean and Pontiff 2016, JF 71(1)). | PASS (except fix 6) |
| P6 | Item 7: compounding frequency, ten percent monthly vs yearly, effective rate "a little above ten" (about 10.5%) | Ep 006 L29-33. Row 58 FULL. Ep 034 reviewed ep 006's real return, so this is a true second idea. | PASS |
| P7 | Item 8: mutual fund one price after the close vs ETF all day | Ep 004 L27; ep 016 L31 and L65 (11 am news example). | PASS |
| P8 | Mechanism count | 3 of 8 (items 2, 4, 5); at most half. | PASS |
| P9 | No news, no new teaching (except fix 4), no market numbers | L1 one-line link to ep 056 only. Buffett's Alpha numbers not spoken. Nothing to recompute against prices.csv. | PASS |
| P10 | Atlas: no card | ATLAS_PLAN L13 and ATLAS_SCHEDULE.csv: no card 7 to 16 Dec. The next cards (Common shares etc.) are gated W7. STATUS: MM at W6 #3 and #4 today (eps 056, 057), so W7 is not taught and no card is due. "The block on how markets really work" = W7 title (CURRICULUM_v4 L34). | PASS |
| P11 | Teaser "Episode sixty-two ... ethics, and why trust is the product" | STATUS (MM next after W6 #4 = W6 #5), CURRICULUM_v4 L32 W6 #5 "Ethics: why trust is the product". SCHEDULE.csv 13 Dec says W7 #1, but it is an estimate and the course has drifted; STATUS rules. | PASS |
| P12 | Ending and rules | Ends "Educational, not financial advice." No buy advice, no personal data. | PASS |
| P13 | Language | No formulas. "E T F" is spelled out for the voice. "twenty sixteen" reads fine. Number count per sentence OK except L65 (fix 3). | PASS (except fix 3) |

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 three-year range, rule of two? | confidence interval; t-distribution; volatility | CI FULL ep 015 (re-taught ep 025 L27); row 185 FULL ep 025; volatility FULL ep 004/011. All cued in L5. | PASS |
| Q2 property fund calm, high Sharpe | smoothed prices; Sharpe ratio | row 242 FULL ep 039 (cued L15); row 125 FULL ep 039, **not cued, last review ep 042** | FAIL until fix 5 is applied (cue added) |
| Q3 forty shares, one bet | factor; value factor; hidden bets | row 246 FULL ep 040; row 247 FULL for value; row 251 FULL for hidden bets. All cued L25. | PASS |
| Q4 crash first | order of returns | row 253 FULL ep 041 (DD-1), cued L35 | PASS |
| Q5 published pattern, risk or mistake | anomaly; risk-vs-mistake test | row 259 FULL for anomaly (momentum LIGHT, only named, not needed); row 260 FULL ep 043. Cued L45. | PASS |
| Q6 calm-year loss line (current) | VaR; calm data, clustering; fat tails | row 264 FULL ep 044; fat tails FULL ep 013 | Concepts PASS, but **dropped by fix 2** (D overlap) |
| Q6 new: news in the late morning | mutual fund; ETF | rows 39, 40 FULL ep 004 (+016), cued in item | PASS |
| Q7 ten percent monthly vs yearly | compounding frequency / effective rate | row 58 FULL ep 006, cued L65 | PASS |
| Q8 new: one thousand in two vs thirty years, rate rises | present value; discount rate; distance makes the rate matter more | rows 67, 68 FULL ep 007; row 76 FULL ep 007 (rate sensitivity); ep 007 L19. Cued in the item. | PASS |
| Teaser ep 062 | ethics: why trust is the product | next lesson W6 #5 | PASS |
| TAUGHT.md updates (ledger) | review only, no grade changes | correct in principle; row list must change (fix 8) | FIX (8) |

## Not proven (listed, they change nothing)
- 14-day rule: eps 039-044 are under 14 days old. This is the known conflict flagged in STATUS Open items (L93), and STATUS L82 tells this E to review them, so the early-E order is kept.
- The teaser says ethics "starts a new part of the course". In v4, ethics is a strand inside W6, not a new block. "Starts the ethics part of the course" would be more exact, but the current wording is not wrong.
- Item 3 names "book value" without re-defining it. It is not needed for the answer.
- Spelling "favour" (British). The voice reads it the same.

## Round 2

Critic: fresh agent, round 2 (did not write the script). Inputs: round-1 report, notes.md round-1 response and changed lines, script.txt (cat -n), meta.json, ledger.md, TAUGHT.md rows 39, 40, 58, 67, 68, 76, 125; scripts of eps 004, 006, 007, 039; scripts of 059 and 060 (overlap).

| # | Round-1 item | Round-2 check | Result |
|---|---|---|---|
| 1 | Intro range "twenty-five to forty-five" | L1 now "episodes twenty-five to forty-four ... The last three go back to the oldest lessons." Matches items 1-5 (025-043) and 6-8 (004, 006, 007). Two numbers in the sentence (max). | PASS |
| 2, 2a | Item 6 (calm-data VaR) overlapped D 059/060 | Deleted; L55-81 = Fix 2a block verbatim. Item 6 matches 004 L27 (one price after the close; ETF all day like a single share). Item 7 matches 006 L29-33 (more often = higher effective rate; compare effective rates). Item 8 matches 007 L11, L17, L19 (discounting; rate matches the risk; the two rules); the 007 numbers (231/131) are not spoken. Rows 39, 40, 58, 67, 68, 76 all FULL. | PASS |
| 3 | FAIL: three numbers in "Episodes one, two and three..." | Sentence gone. New lines checked: L67 "Two loans both say ten percent a year" (two), L77 "Two promises each pay one thousand dollars" (two), "One pays in two years, the other in thirty" ("One" is a pronoun, two numbers), L51 "twenty sixteen ... ninety-seven" (two). No formula spoken. | PASS |
| 4 | "all at once" for smoothed prices | L21 "it just shows up later, spread over several reports" (Getmansky, Lo, Makarov 2004). | PASS |
| 5 | Sharpe not cued; excess returns not in notes | L15 cue "the extra return above a safe rate for each unit of swing" = 039 L31. Notes item 2 now says excess returns, row 125. | PASS |
| 6 | McLean-Pontiff oversimplified | L51 now luck + mistakes traded away + "may be" risk, as 043 L55. | PASS |
| 7 | Recap list | L85 = fix-7 text, in item order. | PASS |
| 8 | notes, ledger, meta.json | Notes items table 6-8 and L9/"Where E stopped" updated; ledger rows 39, 40, 58, 67, 68, 76, 185, 242, 251, 253, 260 (264 gone); meta.json title and description updated as given. | PASS |
| Overlap | No 061 item repeats a concept quizzed in 059 or 060 | 059 quizzed IPS, ability/willingness, custody, nearly efficient/crowded (262), VaR backtest, build/rent/buy, disposition, mental accounting, Bund → mortgages, network effect; 060 asked efficiency/active, VaR vs ES, acquirers/synergy, bias mistake, terminals. 061 asks t-distribution, smoothed prices, factor bets, order of returns, risk vs mistake (260), mutual fund vs ETF, effective rate, present value: no repeat. | PASS |
| Teaser | 061 → Sun ep 062 ethics | L87 "Episode sixty-two ... ethics, and why trust is the product." | PASS |
| New | Other | Mechanism questions 3 of 8; 1,255 spoken words; ends "Educational, not financial advice."; no new teaching. | PASS |

ROUND 2: PASS
