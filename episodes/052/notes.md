# Ep 052 notes (Thu 10 Dec 2026, slot E, spaced review; no Atlas card)

Rules: WRITER.md s2 (slot E); CURRICULUM.md s2 "Slot E" and "Slot E before anything is 30 days old" (early-E order). REVIEW_LOG.md is empty (nothing first). No markets news (opens with a one-line link to ep 048, today's A), no new teaching. Only FULL concepts quizzed.
Atlas: no card. Next card gate is W7, not taught yet (STATUS.md "Atlas progress"; atlas/ATLAS_SCHEDULE.csv estimate: no card 7 to 16 Dec).

## Where E stopped
- Ep 029: eps 001-003. Ep 034: eps 004-010 (005 review skipped). Ep 047: eps 011, 013, 014, 015, 017, 018, 019, 023 + second concepts of eps 002, 003; eps 021 and 022 were skipped there (D overlap), its notes say "Next E: eps 021 and 022, 025, 026, 027, ...".
- No E ran on Tue 8 / Wed 9 Dec (no episodes published those days).
- Lesson episodes after 023 in order: 025, 026, 027 (028, 029, 030, 031 reviews/report), 032 (OD-01), (033, 034 reviews), 035, 036, 037 (FI-01), (038 review), 039, 040, 041 ...
- 14-day rule: "never review a lesson from the last 14 days in E" cannot be met (only ep 001 is older than 14 days); same conflict as eps 029 and 047, already flagged in STATUS.md Open items for Ehsan. Following the run brief: continue the early-E order.

## D overlap check (skip what D quizzed in the last 4 days, 6 to 9 Dec = D 042 and D 046; no D on 8 and 9 Dec)
- D 042 asked: Sharpe ratio (classic mix; calm spell; short record), APT/feared factor, sequence risk (DD-1), Vanguard model / bootstrap weakness (bootstrap limit, row 173), multiple testing, factor model specific part shrinking in a wide portfolio (close to row 191), Treynor/beta as estimates.
- D 046 asked: efficiency, VaR from a calm year, dilution in a share deal, volume (row 202, ep 032), optimiser vs equal weights (rows 216/218, ep 035), SML when the safe rate rises (row 225, ep 036), gross margin (row 235, ep 037), Sortino, alpha vs value factor, private equity commitments, lognormal, correlations in crises, survivorship error vs bias.
- Today's D (ep 051) quizzes eps 048-050 and the key concepts of ep 025 (statistics on one page), ep 026 (risk premium), ep 027 (diversification math).

## Items
| # | Source ep | Concept | TAUGHT.md row / grade | Why chosen | Question type |
|---|---|---|---|---|---|
| 1 | 021 | Garbage in, garbage out: the assumed average return drives a simulation; more paths cannot fix a wrong input (Monte Carlo row 170 FULL re-explained in one sentence) | row 172 FULL (ep 021) | next in early-E order; bootstrap limit (row 173) avoided because D 042 asked it | mechanism |
| 2 | 022 | Look-ahead bias; point-in-time data (revised economic data example) | row 178 FULL (ep 022); backtest row 174 FULL | next in order; overfitting/multiple testing (D 042) and survivorship (D 046) avoided | quick |
| 3 | 026 | Credit spread (def; expected-default part + reward for risk; widens with fear → yield up → price down) | row 52 FULL (ep 026); see-saw row 32 FULL (ep 003, reviewed in ep 047 on 7 Dec and re-cued here) | ep 026's main concept (risk premium works through the price, rows 71/187) is today's D topic, so a different key concept from ep 026 | mechanism |
| 4 | 027 | Only market risk earns a premium; specific risk diversified away almost for free | row 192 FULL (ep 027); specific vs market risk row 191 FULL re-explained, not asked; beta row FULL ep 014 (named only) | ep 027's main concept (diversification math, row 190) is today's D topic; row 191 (floor) is close to D 042's factor-model question, so row 192 | mechanism |
| 5 | 032 | Last price vs bid and ask; bid-ask spread = price of trading immediately; spreads widen in stress | row 199 FULL (ep 032 OD-01); row 200 FULL (wild markets are expensive) | next lesson in order after the 028-031 reviews; volume (row 202) avoided (D 046). Last D quiz on the spread: D 038 (5 Dec), outside the 4-day window | quick |
| 6 | 035 | Efficient frontier; inefficient portfolio | rows 214, 213 FULL (ep 035); mixing cuts risk row 211 FULL re-explained | next in order; optimiser/equal weights avoided (D 046) | quick |
| 7 | 036 | Separation (Tobin 1958): same estimates → same risky mix; caution only sets cash vs mix; bold investor borrows | row 222 FULL (ep 036); straight line with safe asset row 220 FULL | next in order; SML (D 046) and CAPM formula avoided. Treasury bill (row 221 LIGHT) not named; said "a short loan to a government". Market portfolio (row 223 LIGHT) not used | mechanism |
| 8 | 037 | Advertising model: the user is not the customer; ad revenue moves with the economy | row 232 FULL (ep 037 FI-01) | next in order; gross margin avoided (D 046) | quick |

Mechanism questions: 4 of 8 (items 1, 3, 4, 7) = at most half. Quick: items 2, 5, 6, 8.
Ep 025 skipped: its FULL concepts are the statistics chain (row 186, today's D topic) and the t-distribution (row 185, asked in D 042 per ep 047 notes). Its key concept will be reviewed in a later E.
Next E (Fri 11 Dec): continue with eps 039, 040, 041 (DD-1), 043, 044, 045 (concepts not asked in D in the 4 days before), then second concepts from ep 001 on; ep 025 t-distribution when outside the D window.

## Facts and numbers (all from the original lessons and their notes)
- Simulations, garbage in garbage out; more paths reduce noise but cannot fix an input; average return is the input history pins down least: ep 021 script and notes (zero-mean input: loss chance about one in three → about half). No numbers spoken today.
- Look-ahead bias, point-in-time data, "the size of the economy is often revised months later": ep 022 script (line on revised economic data) and notes.
- Credit spread: ICE BofA US Corporate Index option-adjusted spread (FRED series BAMLC0A0CM): about 0.9 to 1.0 percentage point in early 2007; peaked around 6 percentage points in December 2008; narrowed through 2009 (ep 026 notes). Spoken "about one percentage point" (early 2007) and "around six" (end of 2008). Split of the spread into expected default loss + risk premium (+ liquidity): Elton, Gruber, Agrawal and Mann (2001), Journal of Finance 56(1) (ep 026 notes). "Most of those companies did not default" as in ep 026.
- Only market risk earns a premium: ep 027 script/notes (CFA L1 Portfolio Risk and Return; BKM). Index fund with five hundred companies picture from ep 027.
- Bid-ask spread, airport exchange booth, spreads widen in stress: ep 032 script/notes.
- Efficient frontier, inefficient mix: Markowitz (1952), Journal of Finance 7(1), 77-91; CFA L1 PRR I (ep 035 notes).
- Separation: Tobin, J. (1958), "Liquidity Preference as Behavior Towards Risk", Review of Economic Studies 25(2), 65-86 (ep 036 notes). Tobin's own version was cash vs a bundle of risky assets; the line/tangency form is the textbook (CFA L1 PRR II, BKM ch. 7) version, as taught in ep 036. "In real life ... mixes differ" is the model's standard limitation (BKM ch. 7). "A simple plan: one broad risky mix, and more or less cash" is a description of the model's implication, not advice.
- Advertising model; companies often cut marketing budgets in slowdowns: ep 037 script/notes (Spotify 20-F lists the economic environment's effect on advertisers as a factor for ad revenue). No Spotify numbers repeated.

## As-of facts
- None new. The 2007/2008 spread values are historical (FRED, unchanged). No changeable facts are spoken.

## Questions: concepts needed (all FULL)
| Q | Concepts | Grade / ep | Recent explanation |
|---|---|---|---|
| 1 more paths | Monte Carlo (170), GIGO (172) | FULL 021 | re-explained in item 1 |
| 2 revised GDP figure | look-ahead bias (178), backtest (174) | FULL 022 | re-explained in item 2 |
| 3 fear rises | credit spread (52), see-saw (32) | FULL 026, FULL 003 | re-explained in item 3; see-saw reviewed ep 047 (7 Dec) and cued |
| 4 paid risk | specific vs market risk (191), only market risk paid (192), diversification (35) | FULL 027, FULL 014 | re-explained in item 4 |
| 5 bid or ask | bid, ask, spread (199) | FULL 032 | re-explained in item 5 |
| 6 below the edge | efficient frontier (214), inefficient (213), risk-return map (210) | FULL 035 | re-explained in item 6 |
| 7 same risky mix | capital allocation line (220), separation (222) | FULL 036 | re-explained in item 7 |
| 8 who is the customer | business model (230), advertising model (232) | FULL 037 | re-explained in item 8 |
- No interview corner in slot E (as eps 029, 034, 047). Teaser: Fri 11 Dec = week in review, Myth vs Math report, mock interview (run brief; WRITER.md Friday slots).
- Privacy: no personal data.

Length: 1,341 spoken words (excluding pause markers), about 8 minutes at +12%, within the 1,300-1,700 range for E without a card (as ep 047, 1,386 words).
