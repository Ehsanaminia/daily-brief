# Ep 080 notes (Thu 17 Dec 2026, slot E, spaced review; no Atlas card)

Rules: WRITER.md s2 (slot E; early-E order until 21 Dec, second round); CURRICULUM.md s2. REVIEW_LOG.md is empty (nothing first). No markets news (one-line link to ep 076, today's A), no new teaching, no interview corner (as eps 061, 070, 075). Only FULL concepts quizzed.
Atlas: no card. Next card in atlas/ATLAS_SCHEDULE.csv has gate W7; W7 #3 and #4 are taught today (eps 076, 077), so W7 is not fully taught (first card after W7 #8).

## Where E stopped and what is due
- Ep 075 (16 Dec): second round eps 015, 017, 018, 019, 020, 022, 023. STATUS "Next slot E (Thu 17 Dec)": second round continues from ep 025 (024 is a review), then 026, 027, 029 onward; ep 021 second item still deferred (deep dives 041/064 re-taught it).
- Eps 028-031, 033, 034 are review / E / Myth vs Math report episodes: no lesson concepts of their own (029 and 034 Atlas cards D1/D2 are cards, not lessons; left for the Atlas rotation).
- Today: second round eps 025, 026, 027, 032, 035, 036, 037. Each item uses a DIFFERENT concept from that episode's first-round E item (ep 061: 025 t-distribution row 185; ep 052: 026 credit spread row 52, 027 only market risk paid row 192, 032 bid/ask/spread rows 199/200, 035 frontier/inefficient rows 213/214, 036 separation row 222, 037 advertising model row 232).
- Eps 048-050 skipped (D 079 reviews their second ideas today); ep 045 not used (STATUS plans it for Fri 18 Dec).

## D / E overlap check
- Last 4 days of D: D 069 (14 Dec), D 074 (16 Dec), D 079 (today: eps 076-078 + eps 048-050). Rows used today: 186, 187, 191, 202, 212, 226, 237. TAUGHT "quizzed in" for these: 186 (025, 051), 187 (026, 028, 051), 191 (027, 028), 202 (032), 212 (none), 226 (036), 237 (037 interview). None in D 065/069/074. Grep of eps 065-075 scripts for churn / Jensen / minimum-variance / volume: only ep 067 mentions "volume" (wash trades, Standard II), not the volume concept quizzed here.
- E 075 overlap: 075 used rows 142, 152, 159, 167, 169, 175, 181. Item 1 here (statistics chain) mentions the soup/bias and luck only as cues inside the chain answer; the question is about the ORDER of the chain (data first), not sampling error vs bias. Item 2 (risk premium through price) is a different mechanism from 075 item 5 (rates and far-off profits). The parent/critic should confirm D 079 does not quiz rows 186, 187, 191, 202, 212, 226, 237.

## Items
| # | Source ep | Concept | TAUGHT row / grade | Facts (from the original lessons) | Type |
|---|---|---|---|---|---|
| 1 | 025 | Statistics chain: eight questions in order (data: where from, how sure; what it can prove: luck, what measured, cause; production/display: fair test, what next, shown honestly); data first | row 186 FULL | ep 025 lines 25-41 (question names; "The first two questions are about the data. The next three are about what the data can prove. The last three are about how the result was produced and shown.") | quick (order of reasoning) |
| 2 | 026 | Risk premium works through the price: smaller premium → lower discount rate → higher price today → lower expected return | row 187 FULL; see-saw row 32 FULL (ep 003, cued) | ep 026 lines 15-17 ("When investors feel calm and demand only a small premium, prices rise, and the return you can expect from today's higher prices is lower ... the price you pay shapes the return you get") | mechanism |
| 3 | 027 | Specific vs market risk; floor of diversification | row 191 FULL | ep 027 lines 25-31 (round 1 fix, critic): question now on Campbell et al. 2001 (ep 027 L31): single shares more volatile → need more shares for same benefit; floor (market risk) unchanged | mechanism |
| 4 | 032 | Volume: how much trading stands behind a move; activity, not agreement (every share bought was sold) | row 202 FULL | ep 032 line 41 ("A share that rises three percent while ten times its normal volume trades has been pushed up by many trades ... every share bought was also sold, so volume shows activity, not that everyone agrees") | quick |
| 5 | 035 | Minimum-variance mix: a little of the wilder asset can lower risk because swings partly cancel; fragile to period | row 212 FULL; row 211 FULL (curve bends, weak link); row 217 FULL (period sensitivity) re-told as a caution | ep 035 lines 27, 31, 41: US data 1928-2025 (Damodaran, as in ep 035 notes): calmest mix about a seventh in shares; 1928-1975 almost no shares; (1976 onward more than a quarter, not spoken today). US stock-bond correlation about zero over 1928-2025 (row 211); spoken only as "their link is weak". Stock-bond cushion and when it fails (row 193) is LIGHT: not used | mechanism |
| 6 | 036 | Jensen's alpha: return above what the SML predicts for that beta; low-beta fund falling less than the market is predicted by its beta, not proof of skill | row 226 FULL; beta row 137 FULL; CAPM row 224 FULL (cued); luck ep 017 row 152 area (cued) | ep 036 lines 35-37 and Q3 (high-beta fund beat the market, negative alpha). Today's question is the mirror case (falling market, low beta). Mechanism: CAPM predicted excess return = beta × market excess return; with beta below 1 and a negative market excess return, the predicted loss is smaller than the market's (notes only). "its alpha is about zero" if it fell as much as its beta implies (definition) | quick |
| 7 | 037 | Churn: customers leaving must be replaced before growth; price rise vs churn trade-off | row 237 FULL | ep 037 line 55: made-up round example, 2% a month → about a fifth a year (1 − 0.98^12 = 21.5%, notes only). Pricing power (row 238 LIGHT) NOT named; the trade-off is re-told in words only | mechanism |

Mechanism questions: 3 of 7 (2, 5, 7).

## Concepts each question needs (check 6)
| Question | Concepts needed | TAUGHT grade | Re-explained today? |
|---|---|---|---|
| 1 Data before story | statistics chain; sample/bias (row 142), luck (hypothesis test) as cues | rows 186, 142, 150 FULL | yes |
| 2 Calm investors, small premium | risk premium, discount rate, see-saw | rows 187, 51/188 FULL (risk premium ep 026), 32 FULL | yes |
| 3 Wilder single shares | specific vs market risk | row 191 FULL | yes |
| 4 Volume and agreement | volume | row 202 FULL | yes |
| 5 Add a little wilder asset | minimum-variance mix, partial cancelling (correlation) | rows 212, 211, 190 FULL | yes |
| 6 Low beta, fell less | beta, CAPM, Jensen's alpha | rows 137, 224, 226 FULL | yes |
| 7 High vs low churn | churn, subscription/recurring | rows 237, 231 FULL (subscription) | yes |

## Other
- Teaser: tomorrow's E continues the second round in order ("keeps going through the older lessons, in order").
- Words: about 1,300 spoken words, about 7 to 8 minutes at +12% (no Atlas card).
- No numbers beyond those already taught in the source lessons; no market data used.
- Voice check: "Jensen's".

## Round 1 critic fixes
- Opening sentence split; item 3 now asks the Campbell et al. 2001 mechanism (ep 027 L31); item 5 split and "in some years"; item 7 split.
