Overall: FIX/FAIL (2 FIX items, no FAIL; both are small one-line changes)

# CRITIC REPORT: ep 064, DD-2 "Bootstrap at work" (round 1, 13 Dec 2026)
Critic: a fresh agent that did not write the script. Inputs: script.txt, notes.md, ledger.md, bootstrap.py (run), TAUGHT.md, ep 062/063 ledgers, DEEP_DIVES.md DD-2, the papers.

Spoken words (without [pause] markers): 1,837 (target 1,700 to 1,900). With both fixes: about 1,865.

`python3 bootstrap.py` output (run by the critic, 12 Dec 2026): Part 1 Sharpe 1.17; 90% range 0.23 to 2.21; 2.0% below zero; 12 years 0.70 to 1.68 (width 0.97 vs 1.98). Part 2: real worst fall -37%, plain -17%, block -30%. Matches notes.md and the script exactly.

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 "Markets are closed today; for Friday's closes, go back to episode sixty-two" | ep 062 meta: slot A 13 Dec, weekend markets with Friday's closes | PASS | — |
| 2 | L3 recap: slips from a hat; never a day worse than history (ep 021) | TAUGHT rows 171, 173 FULL ep 021; ep 021 script L39 | PASS | — |
| 3 | L13 1,000 people x 10 flips, "on average about one" ten heads | 1,000/1,024 = 0.98 | PASS | — |
| 4 | L15 1,000 no-skill managers, about 50 significant (ep 017) | TAUGHT row 153 FULL; ep 017 L45 (at 5% level) | PASS | — |
| 5 | L17 Fama and French 2010, about 3,000 US stock funds, 1984 to 2006 | Paper (JF 65(5) 1915-1947): Jan 1984 to Sep 2006, 273 months; "There are 3,156 funds in the $5 million group" | PASS | — |
| 6 | L19 method: subtract each fund's alpha; same months for all funds; 10,000 runs; alpha on returns above the safe rate | Paper: regression of fund return minus 1-month T-bill rate on 3/4 factors; "the same random sample of months for all funds"; 10,000 simulation runs. Check 9: alpha basis stated (excess returns, after factors) | PASS | — |
| 7 | L19/L21 "counted how many funds looked like stars" | Paper compares percentiles of the cross-section of t(alpha), real vs simulated. "Count the stars" is a fair plain-English simplification of comparing the top tail; not wrong | PASS | — |
| 8 | L23 quote "few funds have enough skill to cover costs" (net); gross "negative as well as positive" | Both verbatim in the paper's Conclusions: "The tests on net returns say that few funds have enough skill to cover costs"; gross returns show "stronger evidence of manager skill, negative as well as positive". Abstract agrees. Net vs gross mechanism (fees) correct; gross = net plus expense ratio, so "before fees" is fair | PASS | — |
| 9 | L23 "for the typical investor, after costs, the stars mostly look like the lucky coin flippers" | Check 9 (several causes): the paper's cause is costs (aggregate active portfolio close to the market, costs show up as lower returns) plus luck. The script says both. The paper also says some top funds may cover costs; "mostly" leaves room | PASS | — |
| 10 | L25 made-up 20 vs 20 vs 60 stars | Labelled made up, round numbers, result stated | PASS | — |
| 11 | L27 Kosowski and co-authors 2006, 1975 to 2002, "a sizable minority of managers", skill persisted | KTWW, JF 61(6) 2551-2595, abstract: "1975 to 2002 period"; "a sizable minority of managers pick stocks well enough to more than cover their costs. Moreover, the superior alphas of these managers persist." Fund-by-fund bootstrap = "each fund's alpha against its own luck range" | PASS | — |
| 12 | L27 counter-view and "skill is rare after costs, but not proven absent" (check 4) | KTWW is the best-known bootstrap counter-view; fair to both sides | PASS | — |
| 13 | L39 calm and stormy spells (ep 013) | TAUGHT row 132 FULL; re-explained with weather picture | PASS | — |
| 14 | L41 Künsch 1989; Politis and Romano 1994 stationary bootstrap, random-length blocks | Annals of Statistics 17(3) 1217-1241; JASA 89(428) 1303-1313 (random, geometric block lengths). Correct | PASS | (see not-proven note 1) |
| 15 | L43 plain bootstrap shortens losing streaks, understates the worst fall | Standard (Lahiri 2003; Efron-Tibshirani ch. 8.6); mechanism, not math | PASS | — |
| 16 | L45 made-up history: about 37%, about 17% ("less than half"), about 30% | bootstrap.py output -37%, -17%, -30%; 17 < 18.5 | PASS | — |
| 17 | L47 March 2020: "Several of its biggest daily moves since nineteen eighty-seven came within a few days" | 12 Mar -9.5%, 13 Mar +9.3%, 16 Mar -12.0% (largest fall since 19 Oct 1987) on three trading days in a row; Bloomberg 16 Mar 2020 "S&P 500 posts three 9% swings for first time since 1929"; Axios/AP 16 Mar 2020. No cause given (check 3 PASS). Critic could not recompute from raw closes (stooq blocked by the proxy; News Lab prices.csv has no 2020 rows), so checked against two published sources instead | PASS | — |
| 18 | L49 order of returns for a fund that pays out (ep 041), blocks for retirees | TAUGHT row 253 FULL ep 041. BUT the DD-2 brief, point 3, asks for "a round-number example with stated result"; the paragraph has none (notes.md says it was cut down to a link) | FIX | After "...because an early crash forces sales at low prices." insert: "In that episode, the same yearly returns left the fund about twice as rich when the crash came last instead of first." (Source: ep 041 L15, "about one and a half billion, roughly twice as much as the early-crash path"; TAUGHT row 253.) |
| 19 | L57 resample 36 months with replacement, 10,000 times | bootstrap.py Part 1 | PASS | — |
| 20 | L59 Sharpe about 1.2, range about 0.2 to 2.2, true about 0.4, on returns above the safe rate | bootstrap.py: 1.17, 0.23 to 2.21; true 0.005/0.04 x sqrt 12 = 0.43. Check 9: Sharpe basis stated (excess). Sharpe defined in ep 039 and re-explained in ep 061 (within 4 episodes) | PASS | — |
| 21 | L61 12 years: "about half as wide"; ep 015 rule "four times more data, about half as wide" | 0.97 vs 1.98 = 49%; ep 015 L17 "Four times as much data halves the uncertainty"; TAUGHT row 145 FULL | PASS | — |
| 22 | L63 "So treat a short-record range as the least uncertainty there is, not the most." | Check 1/8: the direction is right (percentile bootstrap ranges tend to be too narrow in small samples, Efron-Tibshirani ch. 13-14, Hall 1992; links to t-distribution, row 185, check 9 PASS). But "the least uncertainty there is" is unclear for a beginner and reads as an absolute guarantee, which it is not | FIX | Replace with: "So treat the range from a short record as a floor: the real uncertainty is probably even wider." |
| 23 | L67 limits: never worse than history; regime change; Fama-French covers one group and period | Row 173 FULL; paper scope US equity funds 1984-2006, cross-section | PASS | — |
| 24 | L77 interview model answer | All concepts FULL (see table 2); no advice | PASS | — |
| 25 | L111 "professionals add stress tests on top" | Stress test FULL ep 044 (ep 044 L59; TAUGHT weak-spots note) | PASS | — |
| 26 | L115 teaser: ep 065 Sunday review of the week, one idea from each of today's lessons | STATUS.md: 065 = D review of the week; same format as ep 042 (opens with one idea from each of today's lessons) | PASS | — |
| 27 | Check 7: spoken formulas, worked arithmetic, more than two numbers in a sentence | Checked every sentence: max two numbers each (e.g. L13, L17, L27, L59, L61, L63). No spoken formula; "four times more data, about half as wide" is a rule with the result stated | PASS | — |
| 28 | Check 7: mechanisms | Each idea says what goes up/down and why (no-skill world; storms scattered → shorter streaks → smaller worst fall; short record → wide range) | PASS | — |
| 29 | Check 8: language | Grammar clean. Years written in words; "S and P 500" fine. See not-proven note 2 on "Künsch" | PASS | — |
| 30 | Check 2: "as of" for changeable facts | No changeable facts (all historical papers and dates) | PASS | — |
| 31 | Check 10: rules | No buy advice; no personal data; ends with "Educational, not financial advice." | PASS | — |
| 32 | Forward links to unplayed lessons | All links point back (eps 013, 015, 017, 021, 025, 039, 040, 041, 062, 065 teaser only). None forward | PASS | — |
| 33 | ledger.md rows 332-338 vs script | 332 (def, three-step mechanism, coin hall + 20 vs 60 example): FULL justified. 333 (quotes, net vs gross mechanism, counter-view): FULL acceptable. 334 (weather picture, mechanism, made-up history + March 2020): FULL justified. 335 (made-up 37/17/30): FULL justified. 336 (restaurant, method, made-up fund + 12-year version; small-sample caveat is one line but it is a sub-point of row 185 FULL): FULL justified. 337 and 338 LIGHT: correct. Row 173 note correct. If FIX 18 is applied, row 337 could add "ep 041 example recalled" but stays LIGHT (it is a recall, not new teaching) | PASS | — |

## Check 6 table: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Checkpoint (L29): why subtract each fund's alpha | No-skill world built by removing alpha; alpha after factors | Row 332 FULL (064 L19, L33); row 250 FULL ep 040, re-explained 064 L19 | PASS |
| Interview (L73): three-year record, skill or luck, limits | Excess returns / Sharpe; alpha after factors; bootstrap range of a short record; multiple testing; block bootstrap; bootstrap limit | Row 125 FULL ep 039, re-explained ep 061 L15 and 064 L59; row 250 FULL ep 040, re-explained 064 L19; row 336 FULL (064 L57-63); row 153 FULL ep 017, re-explained 064 L13-15; row 334 FULL (064 L39-47); row 173 FULL ep 021, re-explained 064 L3, L67 | PASS |
| Q1 (L83): why the same months for every fund | Joint resampling keeps co-movement | Row 332 FULL (064 L19) | PASS |
| Q2 (L91): why a plain bootstrap makes losing streaks too mild | Volatility clustering; block bootstrap; plain bootstrap understates streaks | Row 132 FULL ep 013, re-explained 064 L39; rows 334, 335 FULL (064 L41-45) | PASS |
| Q3 (L99): four times longer record, what happens to the range | Bootstrap range for Sharpe; square-root rule | Row 336 FULL (064 L57-61); row 145 FULL ep 015, re-explained 064 L61; Sharpe row 125 (label only, reviewed ep 061) | PASS |
| Q4 (L107, older, cued): what a bootstrap can never show | Bootstrap limit | Row 173 FULL ep 021; cue in the question; re-explained 064 L3, L67 | PASS |
| Model answers (L33, L87, L95, L103, L111) | As above plus stress test | Stress test FULL ep 044 | PASS |
| Teaser (L115) | ep 065 review of the week | STATUS.md "D = 065 review of the week" | PASS |

## Not proven objections (listed, they change nothing)
1. L41 "Hans Künsch developed it in nineteen eighty-nine": Carlstein (1986) had used non-overlapping blocks earlier, and Liu and Singh (1992) proposed the moving-block bootstrap independently. Künsch 1989 is the usual citation (Lahiri 2003), so the line is acceptable. Optional softer wording: "set out the version most used today in nineteen eighty-nine".
2. Voice: "Künsch" with an umlaut. The English voice will probably say something close to "Koonsh", which is acceptable. Add it to the STATUS.md voice-check list after rendering.
3. Check 4, a second counter-view: Berk and Green (2004) argue that skilled managers exist but money flows into their funds until their extra returns after costs are gone. On that view "few funds cover costs" does not mean "no skill". This is not required; the Kosowski counter-view already keeps the summary fair.
4. March 2020 numbers could not be recomputed from raw closes in this session (no 2020 data in News Lab; stooq blocked). Two published sources agree, and the spoken claim has no number beyond "since 1987".
5. TAUGHT numbering: ep 062 ends at 313, ep 063 uses 320-327 and ep 064 starts at 332. No row numbers collide, but there are gaps (314-319, 328-331). The writer should confirm that 328-331 are reserved for ep 065 and that no other ledger uses 332-338.
6. meta.json links to bootstrap.py on GitHub. That only works after the push; check the link once it is published.

## Round 2 (12 Dec 2026, fresh critic; re-checked changed lines only)

Spoken words (pauses removed): 1,863. In range (1,700-1,900).

| # | Round-1 item | Current line | Check and source | Result |
|---|---|---|---|---|
| 18 | L49 round-number example | "In that episode, the same yearly returns left the fund about twice as rich when the crash came last instead of first." | Ep 041 L15: "about one and a half billion, roughly twice as much as the early-crash path", same returns in a different order, a fund that pays money out. Result stated, no arithmetic. Check 7: one number ("twice"). Check 6: recall of row 253 FULL (ep 041), with the setting re-explained in the same paragraph | PASS |
| 22 | L63 small-sample wording | "So treat the range from a short record as a floor: the real uncertainty is probably even wider." | Direction right (percentile bootstrap ranges run too narrow in small samples; row 185). "Probably" avoids a guarantee. Clear for a beginner | PASS |
| — | Check 8 | Both sentences grammatical; no hard words | — | PASS |

Round 2 overall: PASS
