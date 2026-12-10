# Ep 038 notes: Review of the week (Sat 5 Dec 2026, slot D)

Curriculum v5, CURRICULUM.md section 2 "Weekend D: review of the week (Mon to Sun lessons)"; WRITER.md section 3 (slot D re-explains each older concept it quizzes in one or two sentences first; only FULL concepts). No new teaching, no markets numbers (markets: ep 035). Spoken words: 1,777 (excluding [pause] markers).

Format models: eps 028, 024 (reviews), 033 (Friday mock). Supporting source (tier 4): fund-manager `docs/curriculum.md` (origin/main) lesson 22 "Cost of capital: WACC, CAPM and beta", interview "Why would two analysts get different WACCs?" — the interview corner here is the cost-of-equity (CAPM) part of that question; lessons 62 (efficient frontier), 63 (CAPM), 66 (correlation and diversification).

## Selection of the week's five ideas (part two)
Week lessons Mon 30 Nov to Fri 4 Dec: eps 013-015, 017-019, 021-023, 025-027, 032. Excluded because quizzed in ep 030 (20-word sprint: lognormal, fat tails, correlation, beta, CLT, confidence interval, null hypothesis, P value, multiple testing, R squared, confounder, reverse causation, Monte Carlo, bootstrapping, overfitting, look-ahead bias, percentage point, t-distribution, risk premium, specific vs market risk), ep 033 (mock: skill/null/t/beta/survivorship/multiple testing; beta range, change over time, R squared, frequency; overfitting, look-ahead, survivorship, costs, out of sample; risk premium through price, specific vs market; Monte Carlo inputs, fat tails, crisis correlations, bootstrap limits, clustering) or ep 034 (eps 004-010 only). Also excluded: adjusted beta / drift toward one (row 160), quizzed today in ep 036 Q4.
Chosen (none quizzed in 030/033/034): row 165 (ep 019), row 188 (ep 026), row 200 (ep 032), row 152 (ep 017), row 182 (ep 023), each linked to today's lessons (frontier inputs, SML slope, rebalancing cost, judging CAPM alpha, period sensitivity of the frontier).

## Claims and sources (all repeated from earlier episodes; see their notes.md)
| Claim | Source |
|---|---|
| Calmest US stock/bond mix held a small slice of shares, not all bonds (long American history) | ep 035 notes (Damodaran, "Historical Returns on Stocks, Bonds and Bills", 1928-2025, pages.stern.nyu.edu/~adamodar; calmest mix about a seventh in shares). No number spoken here. |
| Calmest mix almost no shares in one long period, more than a quarter in a later one | ep 035 notes (1928-1975 vs 1976-2025). One number ("a quarter") spoken. |
| Minimum-variance mix; lower correlation, stronger cancelling | ep 035 (row 212); Markowitz (1952) "Portfolio Selection", Journal of Finance 7(1); BKM Investments ch. 7 |
| SML: safe rate sets the start, market risk premium the slope; premium up → steeper → high-beta shares need more → lower price today | ep 036 (rows 224, 225); CFA L1 Portfolio Risk and Return Part II; Sharpe (1964), Lintner (1965) |
| Recurring revenue worth more per euro; churn raises uncertainty → bigger premium → lower PV | ep 037 (rows 233, 237); present value (row 67), risk premium (rows 71, 187) |
| Gold vs S&P 500: negative level correlation, positive daily-return correlation (opposite signs) | ep 019 notes (News Lab prices.csv, window 28 Nov 2025 to 27 Nov 2026: levels −0.508, daily returns +0.366). No figure spoken, only the signs (historical statistic, not a current market number). |
| Mehra and Prescott (1985) about six points a year in long American data | Mehra, R. and Prescott, E. (1985), "The Equity Premium: A Puzzle", Journal of Monetary Economics 15(2), 145-161: US 1889-1978, real S&P composite about 6.98% vs short-term relatively riskless security about 0.80%, premium about 6.18%. Copy: https://psc.ky.gov/pscecf/2012-00221/rateintervention@ag.ky.gov/10252012f/Mehra_-_The_Equity_Premium_-_A_Puzzle.pdf ; record: https://ideas.repec.org/p/cla/levarc/1401.html (verified 5 Dec 2026). Premium over short-term safe assets (bills); measured on real returns of both legs. |
| ERP three ways (history, implied by today's prices, surveys); they often disagree | ep 026 (row 188); Damodaran, Investment Valuation, ch. on risk premiums (tier 2) |
| Higher premium → steeper SML → lower value, bigger effect for higher beta | ep 036 row 225 mechanism; present value row 67 |
| Spreads widen with fewer traders, before news, in stress (volatility up; quoters fear being caught on the wrong side) | ep 032 notes: BKM ch. 3; CFA L1 Market Organisation and Structure; Glosten and Milgrom (1985) adverse selection; BIS Quarterly Review on March 2020 (stated as mechanism, "usually"/"often") |
| Frontier map (ep 035) ignores trading costs | ep 035 script: the map uses expected return and volatility only (Markowitz mean-variance model has no transaction costs). |
| Type I = false alarm, type II = miss; with the same data lowering one raises the other; more data lowers both | ep 017 (row 152); CFA L1 Quantitative Methods, Hypothesis testing |
| Strict test on a three-year record → many misses (type II) | Mechanism from rows 152, 145 (wide range with few observations), 185 (t-distribution for few observations). Low power with short records: standard result (CFA L1 QM). |
| Chosen start date picks the story | ep 023 (row 182) |
| Vonovia's own CAPM inputs all moved in one year | ep 036 notes (Vonovia annual report 2025 vs 2024 goodwill impairment test inputs). No number spoken here. |
| Teaser: ep 039 (A) Sharpe, Treynor, Sortino, M squared; ep 040 (B) factor models; ep 041 (C) DD-1 Monte Carlo at work | BRIEF_D (lead), STATUS.md "Next episodes" (Sun 6: A W5 #5, B W5 #6, C = DD-1 Monte Carlo at work) |

Check 9 (statistical precision): "alpha" in Q4 (part two) is ep 036's CAPM alpha = Jensen's alpha, computed on excess returns (returns minus the safe rate), as ep 036 defines it (Jensen 1968). Beta in C A P M: on excess returns in the textbook model (ep 036); ep 018 betas were on raw daily returns (said there). The Sharpe, Treynor, Sortino and M squared ratios are named only in the teaser (taught Sunday). The three-year record point is made in words ("short, noisy record") with no confidence range or multiplier.

No markets numbers. No formulas spoken. No calculations. Numbers per sentence: max two.

## Questions: concepts needed (TAUGHT.md grades)
Rows 209-239 are the proposed rows in /tmp/run/ledger_035.md, ledger_036.md, ledger_037.md (today's lessons); each was checked against the script for definition + mechanism + example.
| Question | Concepts needed | Grade and where | Result |
|---|---|---|---|
| P1 Q1 Why can a little of shares make an all-bond portfolio calmer? | minimum-variance mix (row 212, this week ep 035, FULL: def, mechanism, Damodaran example); diversification math / lower correlation, bigger cut (row 190 FULL ep027); correlation (row 134 FULL ep014); volatility (row 116 FULL) — all re-explained here | FULL, today/re-explained | PASS |
| P1 Q2 Bigger premium, same safe rate: which shares fall most? | CAPM (row 224 FULL ep036); security market line and what moves it (row 225 FULL ep036, premium mechanism taught there); beta (row 137 FULL ep014); risk premium works through the price (row 187 FULL ep026; quizzed ep 033, so within last 4 eps) — re-explained here | FULL | PASS |
| P1 Q3 Churn climbs: why each euro worth less? | recurring revenue worth more per euro (row 233 FULL ep037); churn (row 237 FULL ep037); risk premium (rows 71/187 FULL ep026, cue in ep 037 primer and Q4); present value (row 67 FULL ep007, primer in ep 037) — re-explained here | FULL | PASS |
| P2 Q1 Level correlation in a frontier | correlate returns not levels (row 165 FULL ep019; re-explained here); efficient frontier and its bend (rows 211, 214 FULL ep035); optimiser piles into what looks best (row 216 FULL ep035) | FULL | PASS |
| P2 Q2 Higher ERP estimate → SML and value | equity risk premium and three estimation ways (row 188 FULL ep026; re-explained here); SML slope (row 225 FULL ep036); present value / discounting (row 67 FULL ep007; reviewed ep 036 "higher required return means lower present value", within last 4 eps) | FULL | PASS |
| P2 Q3 Rebalancing after a sell-off costs more | bid, ask, spread as the price of trading now (row 199 FULL ep032); why spreads widen, incl. stress (row 200 FULL ep032) — re-explained here; rebalancing back to target mix: plain-English action (ep 035 Damodaran mixes "rebalanced every year"); efficient frontier map (row 214 FULL ep035) | FULL | PASS |
| P2 Q4 Fire managers without clearly positive alpha after 3 years | type I and II errors (row 152 FULL ep017; re-explained here); Jensen's alpha (row 226 FULL ep036; cue in the question); short records give wide ranges (rows 145, 185 FULL; reviewed in eps 028/030/033) | FULL | PASS |
| P2 Q5 Calmest mix by period vs start-date trick | chosen start date (row 182 FULL ep023; re-explained here); sensitivity of the optimal mix to the period (row 217 FULL ep035); minimum-variance mix (row 212 FULL ep035) | FULL | PASS |
| Interview: two analysts, different CAPM cost of equity | CAPM (row 224 FULL ep036); cost of equity and its inputs (row 227 FULL ep036; defined again in the question); safe rate (row 63 FULL ep006); which safe rate (row 188 FULL ep026); ERP three ways (row 188, re-explained in part two); beta estimate with a range (row 157 FULL ep018), changes over time (row 158 FULL ep018), measurement frequency (row 135 FULL ep018), index/period choice (row 157/158 ep018; reviewed ep 033 Q2); drift toward one / adjusted beta (row 160 FULL ep018; quizzed ep 036 Q4 today) ; Vonovia inputs moved (row 227 example, ep036) | FULL; all within last 4 eps or re-explained | PASS |

Week chain (part three): no new teaching; uses fat tails (row 120), correlation (134), beta (137), estimates/ranges (145, 157), risk premium (71, 187), diversification and floor (190, 191), frontier (214), CAPM (224), bid-ask spread (199, 200). Not a question.

## Ledger
No new TAUGHT rows (rows 240 to 245 unused). Reviewed in ep 038 (no grade change): see /tmp/run/ledger_038.md.

## Critic round 1 fixes (applied by the lead)
- Intro wording: "not practised yet" replaced (several were quizzed earlier in the week; none in eps 030, 033, 034).
- Part one Q3 (churn): aligned with ep 037's fix; no longer claims firm-specific uncertainty raises the risk premium (TAUGHT 192). Now: churn means fewer expected payments, so lower present value (row 67 FULL; rows 233, 237).
