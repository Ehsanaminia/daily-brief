# CRITIC REPORT: ep 038 (slot D, REV, review of the week), Sat 5 Dec 2026
Critic: fresh agent (force 2). Inputs: script.txt, notes.md, meta.json, /tmp/prices.csv (News Lab @76ee8e8), TAUGHT.md rows 1-208, proposed rows in /tmp/run/ledger_035/036/037/038.md, scripts of eps 017, 019, 030, 032-037, CURRICULUM_v4.md W5, STATUS.md "Next episodes", DEEP_DIVES.md.
Spoken words recomputed: 1,777 (pause markers removed), matches notes; inside 1,700-1,900.

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Intro: "Then five ideas from this week that we have not practised yet" | False as stated. All five were practised in quizzes this week: row 165 (019 Q2; 020 Q5 + interview), row 182 (023 Q3; 024 Q6), row 188 (026 interview), rows 199/200 (032 Q1, Q2). Only row 152 had no quiz. What is true (notes.md) is that none was quizzed in eps 030, 033 or 034. | FIX | Replace with: "Then five ideas from this week that the Friday review and mock interview did not cover, each chosen because it feeds today's lessons." (or simply drop "that we have not practised yet") |
| 2 | P1 Q1 minimum-variance mix; "calmest mix ... held a small slice of shares" | ep 035 script ("about a seventh in shares", Damodaran 1928-2025); Markowitz 1952; BKM ch. 7. Mechanism (partial cancelling, lower correlation, stronger effect; too much and shares' swings dominate) correct. | PASS | - |
| 3 | P1 Q2 premium up, safe rate same: SML steeper, high-beta falls most | ep 036 ("line gets steeper ... high-beta shares fall most today"); CFA L1 Portfolio Risk and Return II. Not quizzed in 036 (036 Q2 was the safe-rate case). | PASS | - |
| 4 | P1 Q3 churn climbs: revenue less certain, bigger premium, lower PV | ep 037 link one, link four and counter-view ("churn can climb"); rows 233, 237, 67, 187. | PASS | - |
| 5 | Gold vs S and P 500: negative level correlation, positive daily-return correlation | Recomputed on /tmp/prices.csv, 28 Nov 2025-27 Nov 2026, 251 common dates: levels -0.507, daily returns +0.364 (ep 019 notes: -0.508 / +0.366; tiny revision, signs unchanged). Only signs spoken; framed as "in episode nineteen". | PASS | - |
| 6 | Mehra and Prescott 1985 "about six points a year in long American data" | Mehra & Prescott (1985), JME 15(2): US 1889-1978, premium about 6.18% over short-term relatively riskless asset ([paper copy](https://psc.ky.gov/pscecf/2012-00221/rateintervention@ag.ky.gov/10252012f/Mehra_-_The_Equity_Premium_-_A_Puzzle.pdf); [NBER w9525 review](https://www.nber.org/system/files/working_papers/w9525/w9525.pdf)). Two numbers in sentence. | PASS | - |
| 7 | ERP three ways (history, today's prices, surveys), often disagree; higher ERP -> steeper SML -> lower value, bigger for higher beta | Row 188 (ep 026); Damodaran (tier 2); row 225. Correct, safe rate held fixed implicitly in a comparison of two analysts. | PASS | - |
| 8 | Bid/ask definitions; spreads widen with fewer traders, before news, in stress; quoters fear being caught on the wrong side | ep 032 lines 33-35 (same wording, "usually widen"); BKM ch. 3; Glosten-Milgrom 1985. "the people quoting prices" taught in 032. | PASS | - |
| 9 | "The map in episode thirty-five ignores trading costs" | Markowitz mean-variance has no transaction costs; ep 035 map uses expected return and volatility only. | PASS | - |
| 10 | Type I = false alarm, type II = miss; same data trade-off; more data lowers both | ep 017 line 43 ("You can lower one only by raising the other, unless you collect more data. A stricter cut-off means fewer false alarms but more misses."); CFA L1 QM. | PASS | - |
| 11 | Strict three-year alpha rule -> more type II errors | Null = no skill; firing when alpha not clearly positive = failing to reject for skilled managers = type II; few type I. Correct. Check 9: alpha = Jensen's alpha on excess returns, stated in notes.md (ep 036 definition); no confidence range or multiplier spoken. | PASS | - |
| 12 | Start-date trick vs period-dependent calmest mix ("almost no shares" vs "more than a quarter") | ep 035 (1928-1975 vs 1976-2025); row 182 (ep 023); row 217. | PASS | - |
| 13 | Week chain (Mon-Wed statistics, Thu risk premium and diversification, Fri On the Desk) | meta.json dates: 013-024 Mon 30 Nov-Wed 2 Dec statistics; 026/027 Thu 3 Dec; 032 OD-01 Fri 4 Dec. | PASS | - |
| 14 | Interview model answer: three inputs each a choice; beta range, period, index, frequency, adjustment toward one; Vonovia inputs moved in one year | ep 036 "What a professional checks" + Vonovia paragraph; rows 157, 158, 135, 160, 227; fund-manager lesson 22 (tier 4). | PASS | - |
| 15 | Teaser: ep 39 Sharpe, Treynor, Sortino, M squared; ep 40 factor models; ep 41 Monte Carlo at work | STATUS.md "Sun 6: A W5 #5, B W5 #6, C = DD-1 Monte Carlo at work"; CURRICULUM W5 5 = Sharpe, Treynor, Sortino, M-squared, 6 = Factor models and APT; DEEP_DIVES.md DD-1 "how asset managers use it". Matches the brief. | PASS | - |
| 16 | Causes of market moves (check 3) | No market moves explained; markets referred to ep 035. | PASS | - |
| 17 | Counter-view (check 4) | Review only; the main counter-views (Michaud error maximiser, flat SML, label is not the value) were given in 035-037; part three and interview stress inputs as estimates. Fair. | PASS | - |
| 18 | Check 7: formulas, calculations, numbers per sentence | No formula, no calculation; maximum two numbers in any sentence (Mehra-Prescott sentence: 1985, six). | PASS | - |
| 19 | Check 8: language/TTS | Numbers in words; "C A P M", "S and P 500", "M squared" spelled for voice; no typos found. | PASS | - |
| 20 | Check 10: rules | No buy advice; no personal data; ends "Educational, not financial advice." | PASS | - |
| 21 | Ledger proposal ledger_038.md | No new rows, only "reviewed" notes; consistent with script (no new teaching). | PASS | - |

## Check 6 table (questions vs TAUGHT.md)
Also checked: none of the eight quizzed ideas was quizzed in ep 030 (20-word sprint), ep 033 (mock interview) or ep 034 (eps 004-010). Ep 033's backtest answer mentions the bid-ask spread as a cost but does not quiz it. Each older concept in part two is re-explained in one to three sentences before its question (WRITER.md section 3, slot D rule): rows 165, 188, 200 (+199), 152, 182 all re-explained; alpha (row 226) cued in the question; cost of equity defined in the interview question.
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| P1 Q1 little in shares makes all-bond calmer | min-variance mix (212), bend/correlation (211, 190), correlation (134), volatility (116) | 212, 211 FULL ep 035 (verified: def, mechanism, Damodaran example); 190 FULL ep027; 134, 116 FULL; re-explained here | PASS |
| P1 Q2 bigger premium, same safe rate | CAPM (224), SML and what moves it (225), beta (137), premium via price (187) | 224, 225 FULL ep 036 (verified: def, both mechanisms, round-number example); 137 FULL ep014; 187 FULL ep026, reviewed 033/037 | PASS |
| P1 Q3 churn climbs | recurring revenue worth more (233), churn (237), risk premium (71/187), present value (67) | 233, 237 FULL ep 037 (verified: def, mechanism, table maker / 2% a month example); 67, 187 FULL, primer in ep 037 | PASS |
| P2 Q1 level correlation in a frontier | returns not levels (165), frontier bend (211, 214), optimiser piling in (216) | 165 FULL ep019, re-explained; 211, 214, 216 FULL ep 035 (verified) | PASS |
| P2 Q2 higher ERP estimate | ERP three ways (188), SML slope (225), PV (67) | 188 FULL ep026, re-explained; 225 FULL ep036; 67 FULL ep007, reviewed ep 036/037 | PASS |
| P2 Q3 rebalancing after sell-off | bid-ask spread (199), why spreads widen (200), frontier map (214) | 199, 200 FULL ep032, re-explained; 214 FULL ep035; "rebalance back to its target mix" is plain English inside the question | PASS |
| P2 Q4 strict three-year alpha rule | type I/II (152), Jensen's alpha (226), short records wide ranges (145, 185) | 152 FULL ep017 (line 43), re-explained; 226 FULL ep036 (verified), cued; 145, 185 FULL, reviewed eps 028/030/033 | PASS |
| P2 Q5 period vs start date | chosen start date (182), period sensitivity (217), min-variance mix (212) | 182 FULL ep023, re-explained; 217, 212 FULL ep035 (verified) | PASS |
| Interview: two analysts, different CAPM cost of equity | CAPM (224), cost of equity (227), safe rate (63), ERP three ways (188), beta range (157), change over time (158), frequency (135), drift to one (160) | 224, 227 FULL ep036 (verified, Vonovia example); 63 FULL ep006 and used in ep 036; 188 re-explained in P2; 157, 158, 135 FULL ep018, reviewed ep 033 Q2 and ep 036; 160 FULL ep018, quizzed ep 036 Q4 | PASS |
| Teaser | must match next lessons | see main table row 15 | PASS |

## "Not proven" objections (change nothing)
- P1 Q3 is close to ep 037's own Q2 and Q4 (less predictable revenue -> bigger premium -> lower price), heard minutes earlier. Allowed (one idea from each of today's lessons), but a churn-specific angle (e.g. a price rise that lifts churn) would add more practice.
- Teaser calls Sharpe, Treynor, Sortino and M squared "ways to measure return per unit of risk". M squared is a risk-adjusted return in percent (at the market's risk), and Sortino uses downside risk only. Acceptable loose grouping for a teaser; "ways to measure return for the risk taken" would be more exact.
- Gold/S and P correlation recomputed on the revised file: -0.507 / +0.364 vs ep 019's -0.508 / +0.366. Only signs are spoken, so no change.

VERDICT: 1 FIX, 0 FAIL

## Round 2 (fresh critic, 4 Dec 2026): re-check of changed lines only

| # (round 1) | Changed line (script.txt) | Check | Result |
|---|---|---|---|
| 1 | Line 1: "Then five ideas from this week that the Friday review and mock interview did not cover, each chosen because it feeds today's lessons." | True per notes.md line 8 (none of the five quizzed in eps 030, 033, 034). Grammar fine; no numbers | PASS |
| Extra (aligned to ep 037 fix) | Line 23 recap: "...worth more per euro than one-off sales: more of it is likely to arrive, and it tends to hold up better when the economy slows." | Matches ep 037's fixed link one; no longer claims firm-specific uncertainty raises the premium (row 192) | PASS |
| Extra | Line 25 Q and line 28 answer: churn climbs -> "less of next month's revenue is now likely to arrive ... Fewer expected payments mean a lower present value." | Correct mechanism (expected cash flows, not the discount rate). Concepts: churn (237 FULL ep 037), recurring revenue (233 FULL ep 037), present value (67 FULL, primer in ep 037 the same day): all FULL and recent. No numbers, no formula; grammar fine. Also answers round 1's note that the question repeated 037 Q2/Q4: now a churn-specific angle | PASS |

VERDICT ROUND 2: PASS
