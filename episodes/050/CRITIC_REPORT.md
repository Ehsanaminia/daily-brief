# CRITIC_REPORT ep 050 (OD-02 Free tools that pros also use), round 1, Thu 10 Dec 2026

Critic: fresh agent, did not write the episode. Inputs: script.txt, notes.md, ledger.md, TAUGHT.md, CURRICULUM.md s4 and s10, WRITER.md, SCHEDULE.csv, official pages (fetched/stored copies 8 to 10 Dec 2026).
Data: no News Lab price is used in this episode (checked: no market close spoken), so prices.csv is not needed. Bundesbank SDMX API: critic's own call also refused by this environment's proxy (HTTP 403), so the writer's "no value spoken" is confirmed honest.
Spoken word count (own count, `[pause N]` removed): **1,892** (inside 1,700 to 1,900). People named: 0. Spoken formulas: none.

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | ECB Data Portal "its main data website since June two thousand twenty-three" | ECB blog "ECB Data Portal live now": main statistical data delivery service from 23 June 2023, replacing SDW (tier 1) | PASS | — |
| 2 | FRED "a free database run by the Federal Reserve Bank of Saint Louis", gathers series from many sources | fred.stlouisfed.org series page (tier 1) | PASS | — |
| 3 | FRED's German 10-year series "comes from the O E C D ... monthly"; "copy of a copy" | FRED IRLTLT01DEM156N: Frequency Monthly, Source OECD Main Economic Indicators (stored copy 8 Dec 2026) | PASS | — |
| 4 | "the O E C D, the club of rich countries' governments" | oecd.org: 38 members, several not rich (Mexico, Colombia, Costa Rica, Türkiye). "The club of rich countries" is a press nickname and, said as a definition, is wrong. Check 1 (simplification that becomes wrong) | **FIX** | Replace "the O E C D, the club of rich countries' governments," with "the O E C D, a club of mostly rich countries," |
| 5 | OpenBB open-source; "As of the tenth of December two thousand twenty-six, it uses the Apache licence" | docs.openbb.co licence FAQ: V5 "licensed under the Apache License, Version 2.0"; V4 and earlier AGPL (stored copy 9 Dec 2026); README "Distributed under the Apache License, Version 2.0". "As of" present | PASS | — |
| 6 | "which allows that freely" (use and change) | Apache 2.0 allows use, change and redistribution with notice conditions; "freely" is a fair beginner gloss | PASS | — |
| 7 | TradingView "some data is delayed because of exchange rules" | tradingview.com/data-coverage footnote: "Some data is delayed for public display due to specific exchange regulations." (stored copy 9 Dec 2026) | PASS | — |
| 8 | TradingView free Basic: one chart per tab, intraday only for some exchanges, "as of" 10 Dec 2026 | tradingview.com pricing table: Basic "$0 forever", Charts per tab 1, Intraday intervals "Some exchanges" | PASS | — |
| 9 | Koyfin free: two watchlists, two screens, two years of financials; cheapest paid plan 39 dollars a month, "as of" 10 Dec 2026 | koyfin.com/pricing: "2Y financials & 1Y estimates", "2 watchlists & 2 screens", Plus "$39/month" | PASS | — (see not-proven 1) |
| 10 | "Exchanges sell their live prices; that is part of how they earn money" | TradingView "you can always purchase the real-time equivalent"; exchange market-data licensing (notes 5). Well established | PASS | — |
| 11 | Bunds "the euro area's benchmark safe asset" (Bundesbank research paper, 2026) | Bundesbank Discussion Paper 36/2026, Kerssenfischer, Lucke, Scherrieble, abstract: "the euro area's benchmark safe asset" (tier 1). Authors not spoken (good: 0 names) | PASS | — |
| 12 | Series name "Yields, derived from the term structure of interest rates, on listed Federal securities with annual coupon payments", residual maturity ten years, daily | Bundesbank page "Daily term structure on listed Federal securities": BBSIS.D.I.ZAR.ZI.EUR.S1311.B.A604.R10XX.R.A.A._Z._Z.A, "... residual maturity of 10.0 years / daily data"; CSV and SDMX-ML downloads (free) | PASS | — |
| 13 | "fits a smooth curve through the yields of the listed federal bonds and reads off the ten-year point" | Bundesbank methodology note (zsbwp-data.pdf): estimates based on prices of Federal bonds, 5-year Federal notes and Federal Treasury notes with residual maturity of at least 3 months (Svensson method, monthly series title). Lesson line is a fair general description | PASS | — |
| 14 | Model answer: "which is estimated from a curve through **all** those bonds" | Same Bundesbank note: only securities with at least 3 months left are used, so "all" overstates. Check 1 | **FIX** | Replace "which is estimated from a curve through all those bonds." with "which is estimated from a curve through those bonds." |
| 15 | "The E C B estimates similar curves for the euro area every working day" | ECB yield curve page: "updated every TARGET business day at noon (12:00 CET)" (tier 1) | PASS | — |
| 16 | Bund yield → new fixed-rate mortgages "usually rise too, with a lag"; Bundesbank publishes those rates | Bundesbank housing-loan statistics page (over-10-year fixation category). Hedged ("usually", "with a lag", "not by exactly the same amount"). Counter-view under check 4 | PASS | — |
| 17 | Shares: higher safe yield raises required return; far-future profits hit hardest | TAUGHT row 169 FULL ep020, row 225 FULL ep036; standard (BKM, CFA L1) | PASS | — |
| 18 | Euro: higher German vs US yields can pull money in; "A tendency, not a rule" | Interest-rate differential channel (BKM); counter-view (uncovered interest parity) respected by the hedge | PASS | — |
| 19 | Italy quoted as spread over Bund | Market convention (BTP-Bund spread, Banca d'Italia FSR) | PASS | — |
| 20 | Gold revision "in our own data" (no number) | Handover note + TAUGHT row 178: gold Wed 25 Nov revised after ep 005 | PASS | — |
| 21 | Round-number examples (Bund +half point; −1 point in a crisis) | Hypothetical, said as such; results stated, no arithmetic; "the yield tells you what happened, not why" | PASS (check 3) | — |
| 22 | Check 2 numbers per sentence | Counted every sentence: max two (e.g. "This is episode fifty, on Thursday, the tenth of December."; "If the Bund yield rises by half a percentage point ..., new ten-year mortgage offers ..."; Q4 "from one point to two"). No market numbers. All changeable facts have "as of the tenth of December two thousand twenty-six" | PASS | — |
| 23 | Check 7 mechanisms, not math | No spoken formula or worked calculation; each link says what goes up/down and why | PASS | — |
| 24 | CURRICULUM s4/s10: 30-second primer | Primer (about 85 words, about 30 s at +12%) covers yield, see-saw, credit spread, delayed quotes/time stamp; freemium re-defined inline with back-reference | PASS | — (see not-proven 3) |
| 25 | CURRICULUM s4: no forward pointer in the lesson; dated part separate | Lesson body runs from "On the Desk, lesson two" to end of quiz; OD-03 not mentioned; date/teaser only in opening and closing paragraphs. Back-references (OD-01, Founder to Investor, ep 26) allowed | PASS | — |
| 26 | CURRICULUM s10: judge tools, never recommend one | "Not which to pick, but three ideas for judging any of them"; five checks apply to any tool; no tool called best. "free central bank and FRED data are often better than a paid screen" is about data source quality for long rate charts, not a product pick | PASS | — |
| 27 | Check 10 rules | Ends "Educational, not financial advice."; no buy advice; no personal data | PASS | — |
| 28 | Teaser "Tomorrow is Friday: the week in review, the Myth versus Math report, and a mock interview." | SCHEDULE.csv / CURRICULUM s2: Fri A week review, B Myth vs Math, D mock interview are real; same wording as eps 049 and 052 today | PASS | — (see not-proven 4) |
| 29 | Check 8 language | Acronyms spelled for the voice (E C B, O E C D, Open B B); "Saint Louis" written out; no typos found | PASS | — (see not-proven 5) |
| 30 | Check 9 statistical precision | No named performance statistic, no confidence range, no study summarised by cause | PASS (n/a) | — |

### Check 4: strongest counter-view
- Mortgages: German banks mostly price long fixed mortgages from their funding cost (Pfandbrief and swap rates), not from Bunds directly; the Bund is one input that moves with those. The script's "compares with the safe yield it could earn instead" is the opportunity-cost view and is hedged ("usually", "with a lag", "not by exactly the same amount"): fair.
- Benchmark: some market practitioners argue that euro swap rates (or, since 2025, a wider set of safe euro bonds) are the real benchmark, since Bunds have at times traded cheaper than swaps. The script says "is seen as" and quotes a Bundesbank paper: fair, but this view is not mentioned (acceptable at level 1).
- Euro: uncovered interest parity says a higher-yield currency should be expected to weaken later; "A tendency, not a rule" covers this.

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint 1 (two questions on a friend's yield chart) | primary source; frequency and date | New row FULL ep050 idea one (def "A primary source is the organisation that collects or calculates a number first", mechanism, FRED and annual-report examples) | PASS |
| Checkpoint 2 (why free sites delay) | delayed vs real-time; exchanges sell live data; freemium | Row 198 FULL ep032 + re-explained ep050 idea two; row 234 FULL ep037, re-defined inline today | PASS |
| Interview (German 10-year yield for a report) | primary source; Bundesbank daily derived series; residual maturity; frequency/definition; revisions | New rows FULL ep050 (idea one, idea three); row 48 upgraded FULL ep050 (def, mechanism, gold example) | PASS (after fix 14) |
| Q1 FRED vs Bundesbank differ | primary vs copy; monthly vs daily; revisions | FULL ep050 idea one (FRED example names OECD and monthly); row 48 FULL ep050 | PASS |
| Q2 delayed price, for whom | delayed price; trader vs weekly investor | Row 198 FULL ep032; ep050 idea two (both examples) | PASS |
| Q3 Bund +half point → mortgages | Bund yield as base rate; mortgage link | New row FULL ep050 (flour picture, opportunity-cost mechanism, half-point example) | PASS |
| Q4 older idea (Italy spread over Bund widens) | credit spread; see-saw; Italy quoted over Bund | Row 52 FULL ep026 + one-sentence cue in the question; row 32 FULL ep003, re-explained in today's primer; Italy-over-Bund LIGHT but fully stated inside the question | PASS |
| Teaser | matches next episodes | Friday slots per CURRICULUM s2 | PASS |

Ledger grades checked against the script: primary source FULL (yes), free tier limits FULL (yes: def via freemium, mechanism, two examples), Bund yield FULL (yes), Bund → mortgages FULL (yes), row 48 data revisions LIGHT → FULL (yes: definition, "source changes first, copies catch up later or never", gold example), tools list LIGHT, Bund → euro LIGHT, Italy spread LIGHT (honest). No over-grading found.

## Not proven (listed; change nothing)
1. Koyfin "$39/month": the pricing page also says "Save up to 30% with an annual plan" and shows only one figure, so it is unclear whether 39 dollars is the monthly-billing or annual-billing price. Script's "costs thirty-nine dollars a month" matches the page as shown. Optional: "is listed at thirty-nine dollars a month".
2. "It also nudges users to pay" (checkpoint 2 answer): plausible (TradingView sells real-time add-ons) but no source states it as a motive.
3. Standalone primer: the shares link ("Future profits are worth less today") relies on discounting (row 169), which is not in the primer. One line, not quizzed; a standalone listener may miss it.
4. Teaser skips today's slot D and E episodes and tomorrow's OD-03 lesson; it matches the wording of eps 049 and 052 and lists only real Friday episodes.
5. Pronunciation: en-US voice may say "Bund" as "bunned" rather than "boond"; worth a listen at build.
6. Primer's yield definition ("yearly return if you buy at today's price and hold to the end") leaves out the no-default and reinvestment assumptions of yield to maturity; acceptable at level 1.
7. No live Bund value is spoken (Bundesbank API blocked; critic confirmed the 403). The real example is the series itself, sourced and dated; acceptable under the data rule.

VERDICT: FIX/FAIL (2 items)
