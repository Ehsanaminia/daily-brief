# Ep 023 notes: Percent vs percentage points vs basis points; reading charts honestly (Wed 2 Dec 2026, slot C)

Curriculum v4 W3 #7 (STATUS.md Next episodes; ep 022 teaser). Supporting source (tier 4): fund-manager `docs/plan.md` "Example scenario: interest rates jump up or down" and its interview question "Rates just rose 100 basis points. Walk me through what happens to your portfolio." (used as today's interview question, answered only with concepts already FULL: bond see-saw, two rate channels; duration is still LIGHT, so no size of bond fall is given); `docs/curriculum.md` day 44 (Rate Shock Lab).

## Data
Source: market-news-lab main `data/prices.csv`, re-fetched 2 Dec 2026 ~00:20 Berlin (commit 42b2f05). Latest full close Mon 30 Nov 2026 (rows dated 1 Dec are a midday snapshot; not used).

| Spoken | Data |
|---|---|
| 10-year yield a year ago about 4.02% | US10Y 28 Nov 2025 4.017 (last close on or before 30 Nov 2025) |
| Monday about 4.92 | US10Y 30 Nov 2026 4.923 |
| up about ninety basis points, almost one full percentage point | 4.923 − 4.017 = 0.906 pp = 90.6 bp |
| in percent, more than a fifth higher | 4.923/4.017 − 1 = +22.6% |
| high in early October about 5.31 | US10Y max in file 5.311 on 5 Oct 2026 |
| almost forty basis points from the peak | 5.311 − 4.923 = 38.8 bp |
| file shows −0.26% on Monday | change_pct column, US10Y 30 Nov = −0.26 (4.936 → 4.923) |
| yield fell about one basis point | −1.3 bp |
| S&P 500 fell about 265 points on 20 Nov, about 3.7% | 19 Nov 7175.83 → 20 Nov 6910.39 = −265.4 points, −3.70% |
| Black Monday about 58 points, about 20% | S&P 500 16 Oct 1987 282.70 → 19 Oct 1987 224.84 = −57.86 points, −20.47% (S&P Dow Jones Indices; widely reported) |
| Brent lost almost a fifth in November; needs almost a quarter | 30 Oct 117.64 → 30 Nov 95.66 = −18.7%; recovery needed 1/(1−0.187) − 1 = +23.0% |
| Bitcoin lost more than a fifth; needs about 30% | 31 Oct 77434.75 → 30 Nov 59535.66 = −23.1%; needed +30.1% |
| November chart axis 6,900 to 7,700 | Nov closes: max 7688.62 (4 Nov), min 6910.39 (20 Nov) |
| fall of about a tenth from the November high | 7688.62 → 6910.39 = −10.1% |
| year to Monday about +7% | 28 Nov 2025 6849.09 → 30 Nov 2026 7344.73 = +7.24% |
| November about −3% | 30 Oct 7580.07 → 7344.73 = −3.10% |
| from the 20 Nov low about +6% in five trading days | 6910.39 → 7344.73 = +6.29%; trading days 23, 24, 25, 27, 30 Nov (26 Nov Thanksgiving, no row) |
| Fee 1% → 0.75% = 25 bp; on 100,000 saves about 250 a year | 100,000 × 0.0025 = 250 |
| Index at 200: fall of 100 halves it; at 2,000 same fall is 5% | arithmetic |

## Claims and sources
- Percent change, percentage point, basis point (1 bp = 0.01 percentage point; 100 bp = 1 pp): CFA Program Level I Fixed Income (yield changes quoted in basis points); standard usage (Fed, ECB press releases quote changes in basis points). "Bips" desk slang (common market usage).
- Central banks often move in 25 bp steps: Federal Reserve FOMC statements (target range changes of 25 bp, sometimes 50 or 75 bp in 2022); ECB key rate changes typically 25 bp. Script says "often".
- change_pct of a yield is a relative change of the yield (News Lab: change_pct = close/previous close − 1).
- Bond see-saw: ep 003 (TAUGHT row 32 FULL), re-explained in this lesson. Two channels (interest bill, discount rate; young companies hit hardest): ep 020 (row 169 FULL), re-explained here.
- Points depend on level: arithmetic + data above.
- Losses need bigger gains: ep 009 (row 89 FULL), re-explained here with the base mechanism.
- Chart tricks: truncated axis, start-date choice, linear vs log scale, dual axes. Huff, D. (1954), How to Lie with Statistics ("gee-whiz graph"); Tufte, E. (1983/2001), The Visual Display of Quantitative Information ("lie factor"); Cairo, A. (2019), How Charts Lie, W. W. Norton (bar charts need a zero baseline because length encodes value; line charts need not start at zero). Log scale: equal vertical distances = equal percentage changes (standard; e.g., CFA L1 technical analysis, log vs arithmetic scale charts).
- Time frame changes the story: ep 009 (row 47 FULL). Spurious correlation of levels: ep 019 (row 165 FULL).
- "Fifty basis points can move billions": illustrative; US Treasury market marketable debt about 28+ trillion dollars (US Treasury Monthly Statement of the Public Debt, 2025), so a 50 bp yield move changes market values by many billions. Not a precise figure.

## Questions: concepts needed (TAUGHT.md grades)
- Q1 2% → 2.5% = 50 bp, half a pp, quarter higher: basis point (row 49 LIGHT → FULL ep023: def, why (small moves big money), examples 90 bp, 25 bp fee), percentage point (new FULL ep023), percent change (FULL basic; ep023).
- Q2 400 points big?: points vs percent (new FULL ep023: def, mechanism level, 265 vs 58 example).
- Q3 two chart checks: chart tricks (new FULL ep023: four tricks, each with mechanism and example).
- Q4 Brent −a fifth, needs almost a quarter: losses need bigger gains (row 89 FULL ep009; re-explained in this lesson with Brent and Bitcoin).
- Interview (rates up 100 bp): bp = 1 pp (FULL ep023), bond see-saw (FULL ep003; re-explained here), two channels and young companies (FULL ep020, within 4 episodes, re-explained here), cash earns more interest (interest, FULL ep006). No duration, no stress test, no flight to safety.
- Teaser: ep 024 review of Monte Carlo, backtests and honest numbers, eight-question quiz and an interview question: matches ep 024.

## Critic round 1 (2 FIX, applied)
Brent/Bitcoin recovery now 'from Monday's close' (as-of; the Tuesday midday snapshot near 89 would need about 32%). 'five trading days' → 'one week of trading' (numbers per sentence). Quiz Q4 answer also says 'From Monday's close'.
