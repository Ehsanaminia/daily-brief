# CRITIC REPORT: ep 033 (Fri 4 Dec 2026, slot D, mock interview), round 1

Critic: fresh agent, did not write the script. Inputs: `script.txt`, `notes.md`, TAUGHT.md, eps 017, 018, 021, 022, 026, 027 (source numbers), eps 029 to 032 (recent reviews), ep 034 (teaser), ep 018/021 notes (raw computations).

**Verdict: BLOCKED. 2 FAIL, 6 FIX.** Most of the episode is sound; the blocking items are one wrong re-used number (Q5) and one untaught concept (taxes, Q3).

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Q5: "Change it to zero and the chance of loss can jump to about one in three." | Check 2. Ep 021 script line 33: zero average gives "about half of all simulated years end with a loss. Before, it was about one in three." Ep 021 notes: zero-mean P(loss) 52.8%; historical-mean P(loss) 32.1%. TAUGHT row 172 agrees ("one in three → about half"). The script gives the *before* number as the *after* number. | **FAIL** | Old: `Change it to zero and the chance of loss can jump to about one in three.` New: `Change it to zero and the chance of a loss jumps to about half.` Also notes.md, old: `garbage in 172 (zero-mean input -> loss chance about one in three)` new: `garbage in 172 (zero-mean input -> loss chance about half, up from about one in three)`; and old: `zero-mean simulation loss chance about one in three (ep 021)` new: `zero-mean simulation loss chance about half, up from about one in three with the real average (ep 021: 52.8% vs 32.1%)` |
| 2 | Q3: "And fourth, costs: does the two percent survive trading costs and taxes?" | Check 6. "Taxes" has no TAUGHT row: not taught. Trading costs: ep 022 names them (lines 17, 45) and bid-ask spread is FULL ep 032 (row 199, last 4 episodes). notes.md maps costs to row 43 (expense ratio), which is a fund fee, not a trading cost. | **FAIL** | Old: `And fourth, costs: does the two percent survive trading costs and taxes?` New: `And fourth, costs: does the two percent survive trading costs, like the bid-ask spread, paid every time the rule buys or sells?` notes.md, old: `costs (fees, row 43)` new: `trading costs (ep 022 check five; bid-ask spread row 199, FULL ep 032)` |
| 3 | Q5: "and it breaks up calm spells and storms." | Check 6. Volatility clustering (row 132, FULL ep 013) and "bootstrap breaks clustering" (row 173, ep 021) were not reviewed in eps 029 to 032 (030 sprint word 14 gives only the worst-day limit). The phrase alone does not explain why. | **FIX** | Old: `and it breaks up calm spells and storms.` New: `and because it shuffles single days, it breaks up the storms, when big days come in clusters.` |
| 4 | Q2: "And fourth, it depends on the data: daily or weekly returns, and which period." | Check 6. Measurement frequency (row 135, FULL ep 018 point three) not reviewed in eps 029 to 032 and not explained here: the listener hears a name, not the mechanism. | **FIX** | Old: `And fourth, it depends on the data: daily or weekly returns, and which period.` New: `And fourth, it depends on how you measure it. Europe closes while America is still trading, so the DAX's beta looks smaller with daily data than with weekly data. The period you pick changes it too.` |
| 5 | Q2: "The Nasdaq's quarterly beta has moved roughly between one point three and one point seven." and "Bitcoin had a beta of about one point four" | Check 2. Numbers verified against ep 018 notes: quarters 1.30, 1.27, 1.72, 1.47 (rounded 1.3 to 1.7 correct); Bitcoin 1.414, R squared 0.236 (about a quarter, correct). But no "as of": window is 28 Nov 2025 to 27 Nov 2026. | **FIX** | Old: `The Nasdaq's quarterly beta has moved roughly between one point three and one point seven.` New: `Over the year to late November, the Nasdaq's quarterly beta moved roughly between one point three and one point seven.` Old: `Bitcoin had a beta of about one point four,` New: `Over the same year, Bitcoin had a beta of about one point four,` |
| 6 | Beta named in Q1 and Q2 (and the Q2 numbers) | Check 9. notes.md does not say raw or excess returns. Ep 018 notes line 23: price returns, no risk-free rate subtracted. | **FIX** (notes only) | Add to notes.md under "Numbers re-used": `- All betas and R squared figures (ep 018) are from regressions of raw daily price returns (no dividends, no risk-free rate subtracted; descriptive, not a CAPM test). Window 28 Nov 2025 to 27 Nov 2026. No alpha is spoken in this episode.` |
| 7 | Q4: "That is why holding one company is more risk with no extra expected return." and Q4 has no limit | Check 1 and 5. As worded it says a single share has no extra expected return at all; in the theory taught (ep 027) a single share still earns a premium for its market risk; only the *added* specific risk is unpaid. Also, the episode's own tip says a strong answer ends with a limit; Q4 is the only model answer without one. "Expected, not promised" is FULL (row 71/187, ep 026; 030 sprint word 19). | **FIX** | Old: `That is why holding one company is more risk with no extra expected return.` New: `That is why holding just one company adds risk that earns no extra expected return. One limit: the premium is expected, not promised. In any one year, risky assets can do far worse than safe ones.` |
| 8 | Close: "In every model answer today, the first move was a question back: how many rules were tried, which benchmark, which inputs, which period." | Check 5 (accuracy of the coaching). False as stated: Q4 has no question back, and Q1 and Q2 open with a direct answer, as the opening tip itself demands ("Answer first"). | **FIX** | Old: `In every model answer today, the first move was a question back: how many rules were tried, which benchmark, which inputs, which period.` New: `In most model answers today, a key move was a question back: how many rules were tried, which benchmark, which inputs, which period.` |
| 9 | Q1: 1,000 no-skill managers, about 50 look significant | Ep 017 line 45 (5% level); row 153; 030 sprint word 9. | PASS | |
| 10 | Q1: t-distribution wording ("wider still because we have to estimate the volatility from so few numbers") | Check 9: correct (CFA L1 Quant; row 185). No normal multiplier used. | PASS | |
| 11 | Q2: Nasdaq range tight, gold very wide | Ep 018: NDX about 1.4 to 1.5; gold 0.48 to 0.94. | PASS | |
| 12 | Q3: results published weeks after quarter end; today's index members; out of sample; mechanism | Ep 022 lines 35, 29, 17, 45. | PASS | |
| 13 | Q4: risk premium through price; specific vs market risk; index fund; diversified away almost for free | Ep 026 lines 13 to 17; ep 027 lines 25 to 33; CFA L1 Portfolio Management (systematic vs nonsystematic risk). | PASS | |
| 14 | Q5: correlations rise in a crisis, "everyone sells at once" | Ep 014 (Longin-Solnik 2001), ep 027 line 39 same mechanism. | PASS | |
| 15 | Q5: bootstrap cannot produce a day worse than its worst day | Ep 021 line 39; 030 sprint word 14. | PASS | |
| 16 | Check 7: formulas, worked arithmetic, numbers per sentence | No formula or calculation spoken; no sentence has more than two numbers (after fixes too). | PASS | |
| 17 | Check 3: causes | Only general mechanisms from earlier sourced lessons; no market-move cause claimed. | PASS | |
| 18 | Check 8: language | "S and P 500", "Nasdaq 100", "R squared" read correctly (same as ep 030). No typos found. | PASS | |
| 19 | Check 10: rules | No buy advice (Q3 "small trial" is the role-played interviewee, not advice to the listener); ends with "Educational, not financial advice."; no personal data. | PASS | |
| 20 | Teaser: ep 034 review + Atlas card 2, the Lego kit | Ep 034 meta: six ideas from eps 4 to 10, Atlas card 2 the Lego kit. | PASS | |
| 21 | Cues: "this week" (Q1, Q3) and "yesterday" (Q4) | Eps 017, 022, 025 are Tue to Thu this week; eps 026/027 were Thu 3 Dec = yesterday. | PASS | |

## Table 2: check 6, questions and model answers

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Q1 question + answer | benchmark | row 99 FULL ep 010; defined in cue | PASS |
| | null hypothesis, luck/P value | rows 148, 150 FULL ep 017; 030 sprint words 7, 8 | PASS |
| | wide range, t-distribution | rows 145, 185 FULL eps 015, 025; 030 sprint words 6, 18; ep 031 line 31 | PASS |
| | beta; more risk is not skill | row 137 FULL ep 014 (030 sprint word 4); row 113 FULL ep 017, explained inline | PASS |
| | multiple testing / significance | rows 153, 151 FULL ep 017; 030 sprint word 9 | PASS |
| | survivorship bias | row 109 FULL ep 017; reviewed ep 031 line 31; explained inline | PASS |
| Q2 question + answer | beta, regression slope | rows 137, 154 FULL; cue + 030 sprint | PASS |
| | beta range | row 157 FULL ep 018; explained inline | PASS |
| | beta changes over time | row 158 FULL ep 018; explained inline with numbers | PASS (dates: Table 1 #5) |
| | R squared; beta sees only market risk | rows 156, 159 FULL ep 018; 030 sprint word 10; explained inline (Bitcoin) | PASS |
| | measurement frequency | row 135 FULL ep 018; not reviewed in 029 to 032; named only | **FIX** (Table 1 #4) |
| Q3 question + answer | overfitting, multiple testing | rows 175, 153 FULL; cue; 030 sprint words 9, 15 | PASS |
| | look-ahead bias | row 178 FULL ep 022; cue; 030 sprint word 16 | PASS |
| | survivorship in backtests | row 177 FULL ep 022; cue + inline | PASS |
| | out of sample | row 176 FULL ep 022; explained inline | PASS |
| | trading costs | ep 022 check five; bid-ask spread row 199 FULL ep 032 (last 4) | PASS after fix |
| | taxes | no row: not taught | **FAIL** (Table 1 #2) |
| Q4 question + answer | risk aversion / risk-return trade-off | row 19 FULL ep 003; ep 026 line 7 | PASS |
| | risk premium through price | rows 71, 187 FULL ep 026; cue; 030 sprint word 19 | PASS |
| | specific vs market risk; only market risk paid; index fund | rows 191, 192 FULL ep 027; row 40 ETF/index fund; 030 sprint word 20 | PASS |
| | expected, not promised (added limit) | row 71 FULL ep 026; 030 sprint word 19 | PASS (for the fix) |
| Q5 question + answer | Monte Carlo, bootstrapping | rows 170, 171 FULL ep 021; cue; 030 sprint words 13, 14 | PASS |
| | garbage in, garbage out; more paths | row 172 FULL ep 021; explained inline | PASS (number wrong: Table 1 #1) |
| | bell curve, fat tails | rows 119, 120 FULL; 030 sprint word 2 | PASS |
| | correlations rise in crises | row 136 FULL ep 014; explained inline | PASS |
| | bootstrap worst-day limit | row 173 FULL ep 021; 030 sprint word 14 | PASS |
| | bootstrap breaks clustering | rows 132, 173 FULL; not reviewed in 029 to 032; named only | **FIX** (Table 1 #3) |

TAUGHT.md: no new rows claimed for ep 033 (mock interview, no lesson). Correct.

## Not proven (listed, they change nothing)
- Check 4 counter-view for Q4: multi-factor research (Fama and French 1992, 1993; Ross's APT) argues that broad risks other than the market may also be paid, and that beta alone explained US returns poorly from the 1960s on (named in ep 018). The model answer follows the CAPM view taught in ep 027. Fair for this level, but a sharp interviewer may push on it once factor models are taught.
- Q3: picking the best of many rules is strictly "data snooping / multiple testing"; "overfitting" more narrowly means tuning a rule's settings. Ep 022 line 21 treats them as the same trap, so the episode is consistent with its lesson.
- "Interviewers listen for that last part most" and "the kind an asset management interviewer really asks": coaching claims without a source. Notes say writer's coaching; acceptable as opinion.
- Q1: with monthly data, three years give 36 observations, not three; the model answer's "three yearly results" is one valid framing.

## Round 2 (re-check of changed lines only)

| # | Changed line (script.txt / notes.md) | Check | Result |
|---|---|---|---|
| 1 | Q5: "Change it to zero and the chance of a loss jumps to about half." + notes lines 11, 13 | Matches ep 021 (52.8% zero mean vs 32.1%). | PASS |
| 2 | Q3: "...trading costs, like the bid-ask spread, paid every time the rule buys or sells?" + notes line 9 | "Taxes" removed; bid-ask spread row 199 FULL ep 032 (last 4). | PASS |
| 3 | Q5: "...and because it shuffles single days, it breaks up the storms, when big days come in clusters." | Mechanism cue now given (rows 132, 173); grammar fine. | PASS |
| 4 | Q2: "And fourth, it depends on how you measure it. Europe closes while America is still trading, so the DAX's beta looks smaller with daily data than with weekly data. The period you pick changes it too." | Matches ep 018 (DAX 0.63 daily vs 0.76 weekly); no numbers spoken; row 135 now explained inline. | PASS |
| 5 | Q2: "Over the year to late November, ..." / "Over the same year, Bitcoin ..." | "As of" window given (28 Nov 2025 to 27 Nov 2026); two numbers per sentence max. | PASS |
| 6 | notes.md line 18 (raw daily price returns, no risk-free rate, no alpha spoken) | Matches ep 018 notes line 23; satisfies check 9. | PASS |
| 7 | Q4: "That is why holding just one company adds risk that earns no extra expected return. One limit: the premium is expected, not promised. In any one year, risky assets can do far worse than safe ones." | Correct per ep 027; limit uses row 71/187 (FULL ep 026, 030 sprint word 19). | PASS |
| 8 | Close: "In most model answers today, a key move was a question back: ..." | Now accurate. | PASS |

Old texts ("one in three" as zero-mean result, "taxes", "In every model", "calm spells") no longer appear in script.txt.

**Round 2 verdict: PASS. No remaining FIX or FAIL. Cleared to build.**
