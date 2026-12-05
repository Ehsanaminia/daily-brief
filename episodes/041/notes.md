# Ep 041 notes: DD-1 Monte Carlo at work (Sun 6 Dec 2026, slot C, MM DD-1, level 2)

Brief: DEEP_DIVES.md (Ehsan, 2 Dec 2026). Spoken words (excluding [pause] markers): about 1,950. No markets segment (ep 039).

Sources: CFA Level I Quantitative Methods "Simulation Methods" (Monte Carlo, bootstrap, uses and limits) (tier 1); Hull, Options, Futures and Other Derivatives, ch. "Numerical procedures" (Monte Carlo for path-dependent payoffs) (tier 2); Bodie, Kane, Marcus ch. 24/28 (pension planning) (tier 2); organisations' own documents below; fund-manager repo `docs/plan.md` (simulation as a risk tool; no separate Monte Carlo lesson found in `docs/curriculum.md`) (tier 4).

## 1. The made-up fund (own simulation, `fan_chart.py` in this folder; numpy only, seed 1)
Inputs (made up, stated as such in the script): start 1,000 m euros, payout 50 m at each year end, 20 years, yearly return normal with mean 6% and volatility 11% ("about sixty percent in shares, the rest in bonds" is the story; the numbers are teaching inputs, not estimates of a real 60/40), 10,000 paths, value floored at zero.

| Spoken | Output |
|---|---|
| middle path "about one point one billion" | median 1,135 m |
| "worst five percent of paths, less than a hundred million" | 5th percentile 90 m |
| "about three percent of paths run out" | 3.1% |
| boom "ends above three billion" | 95th percentile 3,430 m (path five = a top-5% path) |
| calm "about one point four billion, more than it started with" | deterministic 6% every year: 1,000 x 1.06^20 - 50 x 36.79 (annuity FV factor) = 3,207 - 1,839 = 1,368 m |
| early crash "about seven hundred million" | -30% in year 1, +7.9% in years 2-20 (average of the 20 returns = 6.0%): 705 m |
| late crash "about one and a half billion", "roughly twice as much" | same returns, -30% in year 20: 1,483 m (2.1x) |
| average 4% instead of 6%: middle "about half a billion", run out "about thirteen percent" | median 542 m, 12.6% |
| swing 16% instead of 11%: middle "below a billion" | median 890 m |
| "three point one percent" false precision | 3.1% |

Mechanisms: payouts force sales at low prices (path two vs three: same returns, different order); inflation-linked payouts rise while rate rises cut bond prices (see-saw, ep 003, TAUGHT row 32 FULL); volatility drag (ep 011, row 122 FULL). Normal draws = simplification (fat tails, row 120): said in job five.

## 2. Job one: DNB uniform scenario set (Netherlands)
- DNB, "DNB publiceert definitieve scenariosets bij Wet toekomst pensioenen", https://www.dnb.nl/voor-de-sector/open-boek-toezicht/sectoren/pensioenfondsen/dnb-publiceert-definitieve-scenariosets-bij-wet-toekomst-pensioenen/ : since 1 July 2023 DNB publishes official P and Q scenario sets every quarter, based on the advice of the Commissie Parameters 2022 ("expert committee"); legal minimums: 20,000 risk-neutral scenarios for the vba method, 10,000 for net-benefit calculations and for scenario analysis under the uniform calculation method, 2,000 for communication purposes. Current sets 2026Q4 dated 15 Oct 2026 (as of). Spoken: "every quarter", "at least ten thousand" for some legal calculations, "at least two thousand" for showing members their range.
- DNB, "Model en modelparameters onderliggend aan scenarioset", https://www.dnb.nl/voor-de-sector/open-boek-toezicht/sectoren/pensioenfondsen/haalbaarheidstoets/uitvoering-en-normen/model-en-modelparameters-onderliggend-aan-scenarioset/ : model KNW (Koijen, Nijman and Werker 2010) simulating interest rates, inflation and equity returns; Commissie Parameters 2019 advised 10,000 instead of 2,000 scenarios; "Vanaf 1 januari 2020 moeten pensioenuitvoerders dus met die set rekenen" (for the haalbaarheidstoets). Spoken: "Since twenty twenty, funds have had to run ten thousand of these scenarios in a yearly feasibility test."
- Feasibility test (haalbaarheidstoets), yearly: DNB factsheet "onder voorwaarden mogen afzien van de jaarlijkse haalbaarheidstoets" (title confirms it is yearly). What it checks: Pensioenwet art. 143 and Besluit FTK art. 22: the expected pension result (median) and the pension result in a bad-weather scenario, against lower limits ("both on average and in bad scenarios"; spoken "on average" for the expected/median result is a simplification — critic: check wording). DNB page "Keuze ondergrenzen en toezicht DNB daarop": the fund and the social partners set the quantitative norms themselves ("The fund sets its own lower limits"); the fund accounts for the results to the verantwoordingsorgaan or belanghebbendenorgaan ("must explain the results to its members' representatives"); DNB checks the procedure, not the level.
- "Why uniform? Because then no fund can choose its own, rosier inputs": logical consequence of a uniform set (spoken as the mechanism, not as a quote of DNB's stated motive).
- P vs Q sets: P = real-world scenarios (planning, projections), Q = risk-neutral scenarios (market-consistent valuation, e.g. vba method) (same DNB page; standard definitions). Spoken in plain words: "how the world might really go" vs "built only for pricing".

## 3. Job two: Vanguard Capital Markets Model
Vanguard, "Vanguard Capital Markets Model" (methodology paper dated September 2026, data as of 31 Dec 2025), https://corporate.vanguard.com/content/dam/corp/research/pdf/vanguard_capital_markets_model.pdf : 10,000 simulations for each modelled asset class; every simulation starts from current economic and financial conditions ("initial conditions"), equity valuations via a dynamic fair-value CAPE framework ("how expensive shares are"; "when shares are expensive, the whole range shifts down" = the mechanism of the valuation starting point; hedged as a consequence of starting from today's valuations); outputs percentiles of 10-year annualised returns; non-normal distributions with heavier tails; caveat: "may be underestimating extreme negative scenarios unobserved in the historical period". Adviser fan chart example: made-up wording. Fat tails: ep 011 (row 120 FULL).

## 4. Job three: private equity cash planning
- Private equity defined ep 020 (row 97 FULL). Capital calls (drawdowns of committed capital over the investment period) and distributions (cash returned when holdings are sold): CFA L1 Alternative Investments (private capital: commitments, capital calls, distributions); BKM ch. 26. Defined in plain words in the script.
- Crash mechanism (calls continue, exits and distributions slow, public portfolio shrinks): CFA L3 private markets liquidity planning; ILPA/industry pacing literature. Spoken as mechanism, no dated event, no numbers.
- Takahashi, D. and Alexander, S. (2002), "Illiquid Alternative Asset Fund Modeling", Journal of Portfolio Management 28(2): 90-100 (Yale Investments Office; deterministic model of contributions, distributions and NAV) — "gives one expected path"; stochastic extensions add randomness (e.g. Buchner, Kaserer and Wagner 2010, not spoken).
- Made-up commitment 100 m.

## 5. Job four: path-dependent pricing
- Boyle, P. P. (1977), "Options: A Monte Carlo Approach", Journal of Financial Economics 4(3): 323-338 (first use of Monte Carlo for option pricing). Average-price ("Asian") payoff often has no closed-form formula (arithmetic average): Hull, ch. on exotic options / numerical procedures. Procedure: simulate paths under risk-neutral ("pricing world") dynamics, payoff per path, average, discount at the safe rate: Hull. Spoken "takes the present value of that average" (present value FULL, row 67). The word "option" is not used (TAUGHT row 207 LIGHT).

## 6. Job five: what goes wrong
- Assumed average dominates: own simulation (6% → 4%); ep 021 row 172 FULL.
- Correlations rise in crashes: ep 014, row 136 FULL (Longin and Solnik 2001). Fat tails: row 120.
- False precision: own illustration; "could easily be half or double" = illustrative (with mean 4-8% the run-out share ranges from about 13% to under 1% in our model: run `simulate(mean=0.08)` — critic may check).
- Volatility drag: row 122 FULL; own simulation 11% → 16% swing: median 1,135 → 890 m.

## 7. Questions: concepts and TAUGHT grades (CRITIC check 6)
| Question | Concepts needed | Grade |
|---|---|---|
| Interview: simulate pension fund 20 years, warnings | Monte Carlo (row 170 FULL), fan chart and percentiles bands (today FULL), garbage in (row 172 FULL; today), fat tails (row 120), crisis correlations (row 136), order of returns with payouts (today FULL, paths two and three) | FULL |
| Q1 crash first vs last | today (paths two and three) | FULL |
| Q2 why a uniform scenario set | today (DNB job), garbage in (row 172) | FULL |
| Q3 private equity cash squeeze | capital calls, distributions (defined today with mechanism and made-up example), private equity (row 97 FULL) | FULL |
| Q4 average 6 → 4 (older, cued) | garbage in (row 172 FULL ep021; cue given), today's numbers | FULL + cue |
Teaser: ep 042 = review of the week (Sun D).

## Round-1 critic fixes (applied)
Feasibility test: old-system funds; funds about to move to the new system may skip it (DNB factsheet "onder voorwaarden mogen afzien van de jaarlijkse haalbaarheidstoets"); "expected case and a bad scenario" (avoids median vs mean); lower limits set by the fund together with employers and unions (DNB "Keuze ondergrenzen"); counter-view added (shared set wrong → all funds wrong together); pricing world "like DNB's second kind of set" (banks do not use DNB's pension set).
