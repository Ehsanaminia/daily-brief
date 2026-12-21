# Critic report, ep 100 (round 1, 21 Dec 2026)

Verdict: **1 FAIL on facts, 1 FAIL on check 6, 3 FIX.** Everything else passes.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L83 "in Europe's H I C P, the cost of living in a home you own is left out completely. Rents are in it, but owners' costs are not yet." | False as worded. HICP does include electricity, gas and other fuels, water, minor repairs and dwelling insurance; it leaves out buying the home and the main ownership costs (ECB Economic Bulletin 1/2022, ebart202201_01; ECB HICP page). It also clashes with the energy story in idea two | FAIL | "And Europe's H I C P leaves out the biggest cost of owning a home: buying it. Rents, heating and small repairs are in it, but the price of the home itself is not, at least not yet." Same correction in LEDGER row 493 and a source line in notes.md |
| 2 | L107 interview question without a cue | See table 2 | FAIL | See table 2 |
| 3 | L47 "If energy is a tenth of the basket, headline inflation is close to four percent, but core is only two." | Check 7: three numbers in one sentence. Maths is right (3.8%) | FIX | "Say energy is a tenth of the basket. Then headline inflation is close to four percent, but core is only two." |
| 4 | L15 "If the same list costs more than it did a year ago, that is your own inflation rate." | Definition: the rate is how much more, not the fact that it costs more | FIX | "How much more the same list costs than a year ago: that is your own inflation rate." |
| 5 | L75 and L77, CPI and PCE defined back to back | Check 10 / WRITER.md section 3: `[pause 1]` after each definition; the densest passage has none | FIX | Add `[pause 1]` as its own paragraph after L75 and after L77 |
| 6 | US CPI Nov 3.7%, core 2.9% | BLS 10 Dec 2026 | PASS | |
| 7 | Euro area Nov 3.7%, core 2.4%, energy 17.9%, contribution 1.63 points | Eurostat 17 Dec 2026 | PASS | |
| 8 | Germany Nov CPI 2.6%, HICP 2.7% | Destatis; Eurostat agrees on HICP | PASS | |
| 9 | US PCE Oct 3.8%; next release 23 Dec | BEA 25 Nov 2026 | PASS | |
| 10 | Housing about a third of CPI, a sixth of PCE | BLS shelter 35.2% (Oct 2026); Schwab 35% vs 16% | PASS | |
| 11 | CPI vs PCE scope, substitution | BEA FAQ 555; Schwab | PASS | |
| 12 | Targets: Fed 2% PCE, ECB 2% HICP over the medium term | Fed FAQ 14400; ECB strategy page | PASS | |
| 13 | ECB 2021 recommendation on owner-occupied housing | ECB HICP page | PASS | |
| 14 | Made-up examples | Recomputed: rent +5, salt +1; 3.8%; 3.33%; 2.67% | PASS | |
| 15 | Causes, counter-view, statistics, rules, language | No market-move cause; counter-view fair; no risk statistic; ends with the disclaimer; no advice or personal data | PASS | |
| 16 | Hard-lesson load | Three ideas, each with picture and two examples; checkpoint and recap present; no researchers named | PASS apart from #5 | |
| 17 | Teaser | Matches central banks lesson W8 #5 (notes.md) and FP-1 (STATUS.md, ep 101) | PASS | |

## Check 6: questions

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint | Rate vs level; energy in headline | FULL here, L25, L47 | PASS |
| Q1 | Falling inflation is not falling prices | FULL here, L25 | PASS |
| Q2 | Headline vs core | FULL here, L41-51 | PASS |
| Q3 | Baskets, weights, housing | FULL here, L21, L83-87 | PASS |
| Q4 | Bond price vs rates; high core keeps rates high | Row 32 FULL ep 003, cue given; L55 here | PASS |
| Interview | Rates' two channels to shares | Row 169 FULL ep 020, last review 075 (last cue 095, five episodes back); no cue in the question | FAIL |
| Interview | Central banks raise rates against inflation | Row 290 LIGHT (ep 053); its lesson is tomorrow; no cue | FAIL |
| Interview | Pricing power; headline/core | Row 238 FULL ep 094, reviewed 097; here | PASS |

Fix for the interview, replace L107 with: "Interview corner. Cue: when inflation is too high, central banks usually raise interest rates, and higher rates make a company's interest bill bigger and shrink what its future profits are worth today. Now a classic question: "How does inflation affect stock prices?""

LEDGER.md grades 490-494 match the script (row 493 wording: see #1).

## Not proven (change nothing)
- L25 "That's why people still feel poor": one reason among several (wages matter too). "That's one reason people can still feel poor" would be safer.
- L47 next-year headline would be about 1.8%, just under two; "towards two" is acceptable.
- L83 "housing" means shelter (rent and owners' equivalent rent). The wider BLS housing group is larger.
- L99 "some economists say" has no source in notes.md. The ECB 2022 article supports it: adding owners' costs would have raised core by about 0.4 to 0.6 points in mid-2021.
- Length is about 1,940 words, slightly above the 1,700 to 1,900 guide.

## Round 2
**PASS** (21 Dec 2026, changed lines only, read in context). All five findings are resolved: HICP housing line, LEDGER row 493 and the notes.md source; interview cue; energy sentence split; own inflation rate defined as "how much more"; both pauses added. The counter-view now says "the cost of buying a home", which agrees with the HICP line. No new error.
