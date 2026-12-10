# Ep 042 notes: Review of the week (Sun 6 Dec 2026, slot D, REV, level 1)

Spoken words (excluding [pause] markers): about 1,665 (review episode; ep 028 was about 8.5 min). No markets segment (ep 039). No new teaching: every concept below is FULL in TAUGHT.md and is re-explained in one or two sentences before its question (WRITER.md section 3).

Scope: weekend D = review of the week, Mon 30 Nov to Sun 6 Dec (eps 013 to 041). Yesterday's D (ep 038) already reviewed: efficient frontier, SML steepening, churn, correlate returns not levels, equity risk premium, bid-ask spread, type I/II errors, chosen start date. Friday's mock interview (ep 033) covered skill, beta, backtests, risk premium, simulations. Today's six week ideas were chosen to avoid repeating ep 038's questions.

## Part one: today's lessons
| Item | Claim / number | Source |
|---|---|---|
| Sharpe ratio (ep 039) | shares "a little over four tenths" (0.43), mix "close to one half" (0.46); on excess returns | ep 039 notes, `../039/ratios_calc.py` (Damodaran 1928-2025) |
| Why the mix beats shares on Sharpe | bonds' swings partly cancel; swing cut more than extra return (60/40 SD excess 12.34 vs 19.70; excess 5.63 vs 8.44) ; borrowing leaves Sharpe unchanged | ep 039; rows 190, today 039 |
| APT, feared factor (ep 040) | higher expected return via lower price today | ep 040 (Ross 1976); row 187 |
| Order of returns (ep 041) | crash first about 700 m, last about 1.5 bn; payout 50 m/yr | `../041/fan_chart.py` (705 m, 1,483 m) |
| No payouts → order irrelevant | product of (1+r) is commutative; with payouts, sales after a crash lock in low prices | arithmetic; ep 041 |

## Part two: six week ideas
| Idea | Ep / TAUGHT row (grade) | Link to today |
|---|---|---|
| Volatility clustering, fat tails | 013 / rows 132, 120 (FULL) | Sharpe from a calm spell understates swing (ep 039 smoothed/hidden risk) |
| Bootstrap limits | 021 / row 173 (FULL) | Vanguard VCMM caveat "may be underestimating extreme negative scenarios unobserved in the historical period" (ep 041 notes) |
| t-distribution, close to normal from about 30 | 025 / row 185 (FULL) | 3-year Sharpe ratio range very wide (Lo 2002, FAJ 58(4)) ; CRITIC check 9: no numeric range given; "wider than the normal curve suggests" stated |
| Multiple testing: 1,000 no-skill managers, about 50 significant | 017 / row 153 (FULL) | Harvey, Liu and Zhu (2016) >300 factors (ep 040) ; "those are the ones that get published" = publication bias, part of HLZ's argument |
| Specific vs market risk, floor | 027 / row 191 (FULL) | factor model: specific part cancels, factor part adds up (ep 040) |
| Beta is an estimate; Nasdaq 100 narrow range, gold about one half to almost one | 018 / row 157 (FULL); ep 018 script line 21 | Treynor near-zero beta (ep 039), factor exposures (ep 040) |

## Part three: chain
Mon-Wed statistics (eps 013-024), Wed simulation (ep 021), Thu risk premium + diversification (eps 026-027), Fri OD-01 trading costs (ep 032), Sat frontier + CAPM (eps 035-036), Sun Sharpe, factors, Monte Carlo at work (eps 039-041). Ep 025's statistics chain and ep 037 FI-01 not named (kept short).

## Questions: concepts and TAUGHT grades (CRITIC check 6)
| Question | Concepts | Grade |
|---|---|---|
| Q mix vs shares Sharpe | Sharpe (039 FULL), diversification (row 190 FULL), leverage invariance (039 FULL) | FULL |
| Q feared factor | APT (040 FULL), price/expected return (row 187 FULL) | FULL |
| Q payouts and order | 041 paths two/three (FULL) | FULL |
| Q calm-spell Sharpe | row 132 FULL (re-explained), Sharpe (039) | FULL |
| Q VCMM vs bootstrap | row 173 FULL (re-explained), VCMM caveat (041) | FULL |
| Q 3-year Sharpe of one | row 185 FULL (re-explained), Sharpe (039) | FULL |
| Q factor zoo | row 153 FULL (re-explained), HLZ (040) | FULL |
| Q specific part cancels | row 191 FULL (re-explained), factor model (040) | FULL |
| Q beta estimate, Treynor, exposures | row 157 FULL (re-explained), Treynor (039), exposures (040) | FULL |
| Interview: five strong years, skill? | Sharpe on excess returns, hidden disaster risk, smoothed prices (039); factor alpha (040); short record/t (row 185); multiple testing (row 153); chosen start date (row 182 FULL ep023, reviewed in ep 038) | FULL |
Teaser: Mon 7 Dec ep 043 = slot A, markets + MM W5 #7 Market efficiency (EMH and anomalies), per STATUS.md / CURRICULUM_v4 W5 list.

## Round-1 critic fixes (applied)
Sharpe sentence split; "borrowing at the safe rate ... in theory"; ep 041 question changed to "what made the order matter" (payouts; ep 041 taught it with paths two and three); factor zoo answer "far more ideas tested than ever published"; interview: "Alpha against the market alone, on excess returns" (Jensen's alpha on excess returns, row 226 FULL ep 036; factor alpha ep 040); smoothed prices wording fixed.
