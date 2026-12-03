# Ep 030 notes (Fri 4 Dec 2026, slot A: week review + vocabulary sprint)

## Data
- Source: Ehsanaminia/market-news-lab main, data/prices.csv, commit 91616c6 (2026-12-03 21:42 UTC = 22:42 Berlin, after the US close at 22:00 Berlin). Re-fetched 4 Dec 00:20 Berlin.
- Week = Fri 27 Nov close vs Thu 3 Dec close. (US 27 Nov = shortened post-Thanksgiving session; it is the close in the file.)
- Revision: commit 91616c6 replaced the 2 Dec rows saved at 17:43 UTC (before the US close). Brent 2 Dec: 92.239998 (early save) -> 95.330002 (final). SPX 2 Dec 7418.89 -> 7401.26. DAX and SX5E 2 Dec unchanged (the only 2 Dec numbers used in ep 025), so no correction needed.

| Market | 27 Nov | 3 Dec | Change | Spoken |
|---|---|---|---|---|
| SPX | 7297.49 | 7405.98 | +1.49% | "about one and a half percent", "about seven thousand four hundred and six" |
| NDX | 26726.39 | 27610.99 | +3.31% | "about three and a third percent" |
| SX5E | 6089.20 | 6221.01 | +2.16% | "about two percent" |
| DAX | 25441.24 | 25812.68 | +1.46% | "about one and a half percent", "about twenty-five thousand eight hundred" |
| EEM | 58.10 | 60.55 | +4.22% | "about four percent" |
| US10Y | 4.936 | 5.076 | +0.140 pt = +14 bp | "about four point nine four to about five point oh eight", "about fourteen basis points". 3 Dec row = 5.076, change 0.0 (identical to 2 Dec): flagged as possibly not refreshed |
| DXY | 104.01 | 105.04 | +0.99% | "about one percent" |
| EURUSD | 1.0972 | 1.0821 | -1.37% | "about one point one oh" -> "about one point oh eight", "almost one and a half percent" |
| GOLD | 3639.60 | 3763.20 | +3.40% | "almost three and a half percent", "about three thousand seven hundred and sixty-three" |
| BRENT | 95.44 | 90.10 | -5.60% (3 Dec alone -5.49%) | "about five and a half percent", "about ninety dollars", "almost all of that came on Thursday" |
| BTC | 59866.37 | 53624.98 | -10.43% (3 Dec -8.91%) | "about ten percent", "about fifty-three thousand six hundred", "almost nine percent in one day" |

- No published source checked for the Thursday oil and Bitcoin falls: the script gives no reason (PROJECT.md rule).
- "What to notice" links: ep 020 (rates -> share prices, all else equal; TAUGHT row 169), ep 019 (correlation is not causation; row 162), ep 015 (small sample).

## Sprint concept check (TAUGHT.md, all FULL; each word gets a one-sentence cue because most were last reviewed more than 4 episodes ago)
| Word | Row | Taught |
|---|---|---|
| Lognormal | 129 | 013 |
| Fat tails | 120 | 011/013 |
| Correlation | 134 | 014 |
| Beta | 137 | 014 |
| Central limit theorem | 143 | 015 |
| Confidence interval | 145 | 015 |
| Null hypothesis | 148 | 017 |
| P value | 150 | 017 |
| Multiple testing | 153 | 017 |
| R squared | 156 | 018 |
| Common cause | 163 | 019 |
| Reverse causation | 164 | 019 |
| Monte Carlo | 170 | 021 |
| Bootstrapping (+ limit) | 171, 173 | 021 |
| Overfitting | 175 | 022 |
| Look-ahead bias | 178 | 022 |
| Percentage point | 180 | 023 |
| t-distribution | 185 | 025 |
| Risk premium (works through price) | 71, 187 | 026 |
| Specific vs market risk; only market risk paid | 191, 192 | 027 |

- Multiple testing: 1,000 x 5% = about 50 (ep 017).
- Percentage point: 4% -> 5% = 1 point = 25% higher (ep 023).
- Part three chain: recap of the eps 013-028 lessons; teaser for the weekend: W5 #3 Efficient frontier and W5 #4 CAPM (STATUS.md Next episodes, Sat 5 Dec A and B).
- Next episode (031): Myth vs Math weekly report.

- Beta and R squared (words 4 and 10) are spoken as definitions only, no computed value. Where the course computed them (eps 014, 018) they were on raw daily price returns, no risk-free rate subtracted (descriptive regression, not a CAPM test; ep 018 notes).
- Critic note: the early-saved 2 Dec Brent value (92.239998) equals the 26 Nov close, so it was probably a stale value rather than an afternoon price. The script only says the file "first showed about ninety-two", which is true.

## Critic round 1 (3 FAIL, 8 FIX): all applied with the critic's exact text.
