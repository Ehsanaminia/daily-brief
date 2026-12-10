# CRITIC REPORT: ep 041, DD-1 Monte Carlo at work (force 2, round 1, 5 Dec 2026)

Inputs: script.txt, notes.md, fan_chart.py (run by the critic: `python3 fan_chart.py`, plus extra runs for seeds 1-5 and means 4-8%), TAUGHT.md, back-referenced scripts 003, 011, 014, 020, 021, 042 (teaser), DNB pages, Vanguard VCMM paper.

Simulation output (seed 1): median 1,135 m; 5th pct 90 m; 95th pct 3,430 m; run out 3.1%. Mean 4%: median 542 m, run out 12.6%. Swing 16%: median 890 m. Crash year 1: 705 m; crash year 20: 1,483 m (2.1x). Calm 6% every year: 1,368 m (own check). Seeds 2-5: median 1,116-1,139 m, run out 2.8-3.1%, so the rounded spoken numbers are robust to the seed. Run-out share for mean 5% / 7%: 6.7% / 1.3% (supports "half or double").

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Calm path "about one point four billion" | 1,000 x 1.06^20 minus payouts = 1,368 m | PASS | — |
| 2 | Early crash "about seven hundred million"; late crash "about one and a half billion, roughly twice" | fan_chart.py: 705 m, 1,483 m, ratio 2.1; average of the 20 returns = 6.0% | PASS | — |
| 3 | Boom "above three billion" | 95th pct 3,430 m | PASS | — |
| 4 | Middle "about one point one billion"; worst 5% "less than a hundred million"; "about three percent run out" | 1,135 m; 90 m; 3.1% (2.8-3.1% across seeds) | PASS | — |
| 5 | Mean 4%: "about half a billion", "about thirteen percent" | 542 m; 12.6% | PASS | — |
| 6 | Swing 16%: "below a billion", called volatility drag | 890 m; mechanism matches ep 011 line 33 | PASS | — |
| 7 | "three point one percent ... could easily be half or double" | Mean 5% gives 6.7%, mean 7% gives 1.3%: one point of mean moves it by about half/double | PASS | — |
| 8 | "Since twenty twenty, funds have had to run ten thousand of these scenarios in a yearly feasibility test." | 10,000 from 1 Jan 2020 is correct (DNB "Model en modelparameters...": "Vanaf 1 januari 2020 moeten pensioenuitvoerders dus met die set rekenen"). But the present perfect says it still applies to all funds in Dec 2026: DNB factsheet "onder voorwaarden mogen afzien van de jaarlijkse haalbaarheidstoets" lets funds that expect to move fully to the new system skip the yearly test, and the test belongs to the old system. Simplification becomes wrong (check 1). | FIX | "Since twenty twenty, funds in the old system have run ten thousand of these scenarios in a yearly feasibility test. Funds about to move to the new system may now skip it." |
| 9 | "both on average and in bad scenarios" | The test compares the expected pension result and a bad-weather result with lower limits (notes: Pensioenwet art. 143, Besluit FTK art. 22). The expected result is a central scenario; "on average" is a wording the notes themselves flag as unsure. Use a neutral word. | FIX | "It asks whether the pension a fund aims for is still realistic, both in the expected case and in a bad scenario." |
| 10 | "The fund sets its own lower limits, and must explain the results to its members' representatives." | DNB "Keuze ondergrenzen en toezicht DNB daarop": the norms are set "door het pensioenfonds en de betrokken partijen bij het arbeidsvoorwaardenoverleg zelf" (fund plus employers and unions); fund accounts to verantwoordingsorgaan or belanghebbendenorgaan; DNB checks the procedure, not the level. "The fund sets" leaves out half the deciders. | FIX | "The fund, together with the employers and unions, sets its own lower limits, and must explain the results to its members' representatives." |
| 11 | Quarterly P and Q sets under the new law, expert committee; at least ten thousand for some legal calculations, at least two thousand for communication | DNB "DNB publiceert definitieve scenariosets bij Wtp": quarterly from 1 July 2023, Commissie Parameters 2022; vba min 20,000, net benefit min 10,000, URM scenario analysis 10,000, communication min 2,000. "At least ten thousand" is true for all legal uses named. | PASS | — |
| 12 | KNW set "simulates interest rates, inflation and share returns together"; P = real-world planning, Q = pricing | DNB model page (KNW, calibrated on rates, inflation, equity returns); standard P/Q definitions | PASS | — |
| 13 | "Why uniform? ... the regulator fixes the inputs for everyone." and Q2 answer "Fixing the inputs protects against garbage in, garbage out." | Check 4 counter-view: a uniform set stops cherry-picking, but it does not make inputs right; a wrong shared set makes every fund wrong at once (model monoculture; the Commissie Parameters recalibrates the set precisely because inputs are disputed). Q2 answer overstates: it says the set protects against garbage in itself. | FIX | Job one, after "so the regulator fixes the inputs for everyone.": add "The flip side: if the shared set is wrong, every fund is wrong in the same way." Q2 answer: replace "Fixing the inputs protects against garbage in, garbage out." with "That stops cherry-picking, but if the shared set is wrong, every fund is wrong together." |
| 14 | Vanguard VCMM: paper September 2026, 10,000 simulations per asset class, starts from today's conditions incl. valuations, ranges of ten-year returns, heavier tails, may underestimate unseen extreme losses | VCMM paper (footer ISGVCMM 092026, data as of 31 Dec 2025): all quoted ("10,000 simulations for each modeled asset class"; "Every model simulation starts from current economic and financial market conditions"; fair-value CAPE; "may be underestimating extreme negative scenarios unobserved in the historical period") | PASS | — |
| 15 | "when shares are expensive, the whole range ... shifts down" | Consequence of valuation starting point (CAPE fair-value framework); hedged as mechanism | PASS | — |
| 16 | Private equity: commitments called in pieces (capital calls), money back when companies sold (distributions); crash: calls continue, distributions dry up, rest of portfolio shrinks, forced sales | CFA L1 Alternative Investments (commitments, capital calls, distributions); 2008-09 pattern; "can keep coming" is hedged correctly (calls also slow, but distributions slow more) | PASS | — |
| 17 | Takahashi and Alexander 2002, Yale, "one expected path" | JPM 28(2): 90-100, Yale Investments Office; deterministic model, widely cited as such (e.g. Stanford/arXiv 2207.07767 on illiquid alternatives) | PASS | — |
| 18 | "So the bank simulates thousands of price paths in the pricing world from job one" | Mechanism correct (Hull: simulate under risk-neutral dynamics, payoff per path, average, discount). But "the pricing world from job one" can be heard as "the bank uses D N B's pension set", which is wrong; a bank uses its own pricing-world model of that share. | FIX | "So the bank simulates thousands of price paths in a pricing world, like D N B's second kind of set, works out the payout on each path, averages them, and takes the present value of that average." |
| 19 | Average-price product: "often no neat formula"; Boyle 1977 "showed this method for pricing" | Arithmetic-average (Asian) payoff has no closed form (Hull); Boyle, JFE 4(3): 323-338 (1977). Script does not claim Boyle priced path-dependent products. | PASS | — |
| 20 | Path four: inflation-linked payouts rise, rates rise, bond prices fall (ep 003 see-saw) | ep 003 line 33/47 see-saw; cash-flow view is correct | PASS | — (see not proven) |
| 21 | Back-references: ep 021 MC/bootstrap (slips from a hat), ep 003 see-saw, ep 011 fat tails and volatility drag, ep 014 crisis correlations (Longin and Solnik), ep 020 private equity | All found: 021 lines 23-25, 003 line 33, 011 lines 27 and 33, 014 line 27, 020 line 33 | PASS | — |
| 22 | Opening: Sunday 6 Dec 2026; Friday's closes in ep 039 | 6 Dec 2026 is a Sunday; ep 039 meta has Friday's closes | PASS | — |
| 23 | Teaser ep 042 "review of the week ... one idea from each of today's lessons" | ep 042 script: review, one idea from each of eps 039-041 (incl. order of returns) | PASS | — |
| 24 | Check 3 causes | No market move explained; no markets segment | PASS | — |
| 25 | Check 7: formulas, steps, numbers per sentence | No spoken formula; every sentence has at most two numbers (scan of all sentences); results rounded ("about", "roughly twice") | PASS | — |
| 26 | Check 8 language | Grammar fine; "D N B" spelled for the voice; years written as words | PASS | — (see not proven: "Phelim") |
| 27 | Check 9 | No named performance statistic; no small-sample range | PASS | — |
| 28 | Check 10 | No buy advice; no personal data; ends "Educational, not financial advice." | PASS | — |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: pension fund 20 years, how to use Monte Carlo, warnings | Monte Carlo; garbage in (assumed average); fan chart and bands; start from today's conditions; fat tails; crisis correlations; order of returns with payouts | row 170 FULL ep 021; row 172 FULL ep 021 + today job five; fan chart today (definition, widening-band mechanism, made-up fund example) FULL; today's conditions today (Vanguard, mechanism + valuation example) FULL; row 120 FULL ep 011 + reviewed today; row 136 FULL ep 014 + reviewed today; order of returns today (paths two and three: definition, forced-sale mechanism, 705 vs 1,483 m example) FULL | PASS |
| Q1 crash first vs last | Order of returns with payouts | Today, Part one paths two and three, FULL | PASS |
| Q2 why a uniform scenario set | Uniform set; garbage in | Today job one (definition, why, P/Q) FULL; row 172 FULL ep 021, re-taught today | PASS (answer wording: see main #13) |
| Q3 private-equity cash squeeze | Private equity; capital calls; distributions; forced sales at low prices | row 97 FULL ep 020 + one-line cue today; calls and distributions defined today with mechanism and 100 m example FULL; forced sales = path two today | PASS |
| Q4 average 6% to 4% (older idea, cued) | Garbage in; today's simulation numbers | row 172 FULL ep 021 (within reach via ep 024 review), cue given in the question, numbers taught today | PASS |
| Model answer (interview) | Same as interview | Same | PASS |
| Teaser | ep 042 content | Matches ep 042 script | PASS |
| New TAUGHT rows (writer to add) | Fan chart, order of returns with payouts, capital calls/distributions, uniform scenario set, P vs Q sets, path-dependent pricing | FULL justified for the first four; P vs Q and path-dependent pricing are LIGHT (one definition each, no worked mechanism of risk-neutral pricing): grade them LIGHT | note |

## Not proven objections (listed, change nothing)
- Path four: a pension expert would add that rising rates also shrink the present value of the promises, which is why Dutch funds hedge rates; the script's cash-flow view ("both sides hit") is not wrong, just one view.
- "Now let the computer draw ten thousand paths like these": the model has one return and fixed payouts, so a path-four inflation story cannot occur in it. The script states the inputs are made up; acceptable.
- The calm path (1.37 bn) ends above the middle path (1.14 bn) with the same 6% average. That gap is volatility drag plus the order effect with payouts; the script explains drag later, but a listener may wonder. Optional one-line link.
- Part of the 16% swing drop (1,135 to 890 m) is the order-of-returns effect with payouts, not drag alone. Calling it volatility drag is the main mechanism and fair at this level.
- "Phelim": edge-tts may say "FEE-lim"; correct is "FAY-lim". Listen in the render check; respell only if wrong.
- Whether the haalbaarheidstoets "expected" result is a median or a mean could not be confirmed from DNB's public pages; fix #9 uses neutral wording so it does not matter.

OVERALL: FIX/FAIL (5 items)

## Round 2 (5 Dec 2026): changed lines and TAUGHT rows only

| # | Round-1 item | Script now (line) | Result | Note |
|---|---|---|---|---|
| R2-1 | #8 feasibility test, old system / may skip | L27: "Since twenty twenty, funds in the old system have run ten thousand of these scenarios in a yearly feasibility test. Funds about to move to the new system may now skip it." | PASS | Exact fix text; two numbers in the sentence. Optional only: the next sentence's "It asks" could read as "The test asks" for clarity; not required. |
| R2-2 | #9 neutral wording | L27: "both in the expected case and in a bad scenario" | PASS | Matches fix |
| R2-3 | #10 lower limits with employers and unions | L27: "The fund, together with the employers and unions, sets its own lower limits, ..." | PASS | Matches DNB wording |
| R2-4 | #13 flip side, job one | L31: "The flip side: if the shared set is wrong, every fund is wrong in the same way." | PASS | Placed right after "fixes the inputs for everyone." |
| R2-5 | #13 flip side, Q2 answer | L81: "That stops cherry-picking, but if the shared set is wrong, every fund is wrong together." | PASS | Overclaim removed |
| R2-6 | #18 pricing world | L45: "in a pricing world, like D N B's second kind of set, ..." | PASS | No longer implies the bank uses DNB's set; L31 cue "Keep that second kind in mind for job four" still links correctly |
| R2-7 | Style on changed lines | L27, L31, L45, L81 | PASS | At most two numbers per sentence; no spoken formula |
| R2-8 | TAUGHT rows 252-257 | Quotes all found verbatim in script.txt; episode 041 (DD-1); "used in" refs checked (041 interview, Q1, Q2, Q3; ep 042 L23-25 order of returns, L45 Vanguard caveat) | PASS | Grades follow round-1 note: P vs Q LIGHT (254), path-dependent pricing LIGHT (257); flip side recorded in 254; example figures match script (1.1 bn, under 100 m, about 3%, 700 m vs 1.5 bn, 100 m commitment) |

OVERALL ROUND 2: PASS
