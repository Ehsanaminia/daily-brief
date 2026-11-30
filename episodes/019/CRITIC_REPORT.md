# CRITIC REPORT: episode 019 "Correlation is not causation" (round 1, 1 Dec 2026)

Critic: fresh agent (Force 2). Inputs: `script.txt`, `notes.md`, `prices_snapshot.csv` (News Lab `data/prices.csv`, last rows 27/28 Nov 2026), TAUGHT.md, sibling episodes 014-018 and 020 for cross-references. My own script: `scratchpad/critic019/check.py` (numpy; window 28 Nov 2025 to 27 Nov 2026, common dates with SPX, simple returns; own random-walk simulation, 20,000 pairs, different seed).

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Gold level vs S and P 500 level "about minus a half" | Own calc: -0.508 (first 28 Nov 2025, last 27 Nov 2026) | PASS | - |
| 2 | Gold daily returns "about plus zero point three seven" | Own calc: +0.366, 250 returns | PASS | - |
| 3 | "stocks drifted up while gold drifted down" | Own calc: SPX +6.55%, GOLD -13.78% over the window. Description only, no cause given | PASS | - |
| 4 | Brent level "about plus zero point four"; daily moves "about minus zero point three seven" | Own calc: +0.380 and -0.368 (Brent +43.7% over the window, so both drifted up: consistent with "drift the same way, positive") | PASS | - |
| 5 | "About four pairs in ten ... level correlation stronger than a half" | Own simulation: 20,000 independent Gaussian random-walk pairs, 250 steps: 39.8% (252 steps: 39.5%; lognormal price paths 1% daily vol: 40.2%); returns themselves ~0% | PASS | - |
| 6 | "Any two series that drift in different directions will show a negative correlation of their levels, whether they are linked or not. And two series that drift the same way will show a positive one." | Check 1 (simplification that becomes wrong). Granger and Newbold 1974; Yule 1926 (in notes): trending/non-stationary levels *tend* to produce large spurious correlations, but it is not guaranteed; with weak drift and large noise the level correlation can be near zero or the other sign. My own simulation shows only ~40% exceed 0.5 in size, i.e. it is a tendency, not a law. "will" contradicts the script's own experiment two paragraphs later | FIX | Old: "Any two series that drift in different directions will show a negative correlation of their levels, whether they are linked or not. And two series that drift the same way will show a positive one." New: "Two series that drift in different directions tend to show a negative correlation of their levels, whether they are linked or not. And two series that drift the same way tend to show a positive one." |
| 7 | Reverse-causation example: "The more firefighters at a fire, the more damage it tends to do. Firefighters do not cause the damage. Bigger fires bring more firefighters." | Check 1 and 5 (example correct and clear). As worded, fire size drives both the number of firefighters and the damage, so this is the common-cause pattern of trap one, not reverse causation. The classic reverse-causation version pairs firefighters with the size of the fire itself (e.g. standard statistics texts; "B causes A" examples in correlation-vs-causation treatments). An attentive listener will hear two traps blurred in a lesson about separating them | FIX | Old: "The more firefighters at a fire, the more damage it tends to do. Firefighters do not cause the damage. Bigger fires bring more firefighters." New: "The more firefighters at a fire, the bigger the fire tends to be. Firefighters do not make fires bigger. Bigger fires bring more firefighters." |
| 8 | Sirri and Tufano 1998, performance chasing; "research mainly shows the other direction" | Sirri and Tufano (1998), JF 53(5): flows respond strongly to past performance; Chevalier and Ellison 1997. Tier 2 | PASS | - |
| 9 | Leinweber: Bangladesh butter "explained" most of the S and P 500 over about a decade; cheese and sheep made the fit almost perfect | Leinweber (2007), J. of Investing 16(1): about 75%, then about 99%, annual data roughly 1983-1993 | PASS | - |
| 10 | "When rates rise, existing bond prices fall, because new bonds pay more" | TAUGHT row 32 (ep 003 FULL); CFA L1 Fixed Income | PASS | - |
| 11 | "Stock prices often fall before a recession starts ... Investors may simply see the trouble coming" | Conference Board LEI includes S&P 500; Stock and Watson 2003. Explanation hedged with "may" | PASS | - |
| 12 | Shleifer 1986: "almost three percent on average when their inclusion was announced" | Shleifer (1986), JF 41(3): about +2.8% announcement-day abnormal return, 1976-1983 | PASS | - |
| 13 | "More recent studies find the jump has become much smaller, as markets learned to expect these changes." | Check 3 (cause of a market change). The cited study, Greenwood and Sammon, "The Disappearing Index Effect" (NBER WP 30748; JF 80(2), 2025), documents the fall (about 7% in the 1990s to under 1% in the last decade) and finds most support for improved market liquidity, which lets the market absorb index buying; it does not single out "markets learned to expect these changes". The spoken reason is not the source's main finding, and notes.md gives no source for it. In a lesson on not inventing causes, the reason must match the paper | FIX | Old: "More recent studies find the jump has become much smaller, as markets learned to expect these changes." New: "More recent studies find the jump has become much smaller. One study points mainly to markets becoming easier to trade, so the extra buying moves prices less." |
| 14 | "But sometimes events act as a natural experiment." | Check 5 (term used before it is taught) and check 6 (writer grades "natural experiment" FULL). The term is never defined; the listener must infer it from the example. One sentence fixes both | FIX | Old: "But sometimes events act as a natural experiment." New: "But sometimes events act as a natural experiment: something outside anyone's control changes one thing and leaves the rest the same, almost like a random test." |
| 15 | Fisher, smoking and lung cancer, "He was wrong"; Bradford Hill 1965; Pearl | Fisher 1957-58 (BMJ, Nature 182); Hill (1965) Proc. R. Soc. Med. 58(5); Pearl (2009) Causality. Check 4: counter-view fairly presented, the script names the misuse of the slogan and the formal causal-inference school | PASS | - |
| 16 | "In markets, you met one in episode sixteen" (S and P 500 / Nasdaq 100 overlap) | Ep 016 interview model answer: "many of the biggest technology companies sit in both", correlation 0.94. Reference correct | PASS | - |
| 17 | Recap of ep 018 | Matches ep 018 lesson and sum-up | PASS | - |
| 18 | Teaser for ep 020 (review joining three tools; rates and profits/share prices; IRR vs time-weighted) | Ep 020 script lines 13-33 cover exactly these | PASS | - |
| 19 | Check 7: formulas, calculations, numbers per sentence | No spoken formula or worked arithmetic. Max two numbers per sentence (index names and episode labels excepted) | PASS | - |
| 20 | Check 8: language | No grammar errors; numbers in words; "R squared" consistent with ep 018 | PASS | - |
| 21 | Check 9: rules | Interview answer says "Not on that chart alone", no buy advice; ends "Educational, not financial advice."; no personal data | PASS | - |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: 20-year co-movement chart, invest on it? | Levels vs changes / two trends | New FULL ep 019 trap three (def, mechanism, gold/Brent data, simulation) | PASS |
| | Lucky winner from many candidates (data mining) | FULL ep 017 lesson line 45 (today, same day) + ep 019 trap four | PASS |
| | Out-of-sample test | New FULL ep 019 check three (def, mechanism, Leinweber example) | PASS |
| | Common cause, reverse causation | New FULL ep 019 traps one and two (after fix #7) | PASS |
| | Mechanism | New FULL ep 019 check one (bond see-saw example) | PASS |
| | "sized carefully" | Plain-English hedge, no concept needed to answer | PASS |
| Q1 ice cream / swimming | Common cause | New FULL ep 019 trap one | PASS |
| Q2 levels -0.5 vs returns +1/3 | Correlation; two trends trap | Row 134 FULL ep 014 (reviewed ep 016, ep 018); new FULL ep 019 | PASS |
| Q3 fund flows direction | Reverse causation | New FULL ep 019 trap two (Sirri-Tufano example) | PASS |
| Q4 R squared | R squared | FULL ep 018 lines 17, 27, 35 (previous episode today) | PASS |
| Writer's TAUGHT.md rows | causation vs correlation, common cause, reverse causation, two-trends spurious correlation, data mining (cumulative), four checks: FULL justified. Natural experiment FULL: only after fix #14 (no definition otherwise). Predictive-not-causal LIGHT; Bradford Hill, Pearl: agreed not FULL | - | PASS after fix #14 |
| Teaser ep 020 | see main table #18 | - | PASS |

## "Not proven" objections (listed, they change nothing)
- Shleifer's identification ("nothing about the business has changed") is contested: Denis, McConnell, Ovtchinnikov and Yu (2003, JF) find analysts raise earnings forecasts after S&P inclusion, i.e. inclusion may carry information. The script hedges with "That is evidence", so acceptable; a stricter version would say "nothing about the business has changed, at least directly".
- Quiz Q2 says "about plus a third" while the lesson's gold number was "about plus zero point three seven". It is framed as a generic pair, so not wrong, but the listener may notice the mismatch.
- "About four pairs in ten ... stronger than a half, plus or minus" arguably carries three number words; read as one proportion plus one threshold it meets the two-number rule.
- "Here is a real interview question": plausible and typical, not verifiable.
- Strongest practitioner counter-view not voiced: many quant funds trade on stable predictive correlations without claiming causation. The model answer's "only if it survives all of that would I consider it" is compatible with this.
- Out of scope for ep 019 but noticed: ep 018's teaser promised "the three traps", ep 019 teaches four.

VERDICT: 4 FIX, 0 FAIL

## Round 2 (re-check of changed lines only, 1 Dec 2026)

| # | Changed line | Check | Result |
|---|---|---|---|
| 6 | script line 17: "Two series that drift in different directions tend to show ... tend to show a positive one." | Applied exactly; consistent with own simulation (~40%) | PASS |
| 7 | script line 13: "The more firefighters at a fire, the bigger the fire tends to be. Firefighters do not make fires bigger. Bigger fires bring more firefighters." | Applied exactly; now a clean reverse-causation example | PASS |
| 13 | script line 31: "More recent studies find the jump has become much smaller. One study points mainly to markets becoming easier to trade, so the extra buying moves prices less." | Applied exactly; matches Greenwood and Sammon (JF 2025, liquidity explanation); notes.md line 28 updated with source; one study, hedged with "points mainly" | PASS |
| 14 | script line 31: natural experiment definition | Applied exactly; definition + mechanism + index-inclusion example, so the FULL grade in the TAUGHT.md update is now justified | PASS |
| - | ep 018 script line 69 teaser: "the four traps" | Now matches ep 019 (four traps); no numbers or new claims | PASS |

No new issues in the changed lines (numbers per sentence, language and rules still OK). Not proven, changes nothing: if the ep 018 MP3 was already built, its audio still says "three traps" until it is re-rendered, and the project rule is not to re-render finished episodes unless Ehsan asks.

VERDICT: PASS
