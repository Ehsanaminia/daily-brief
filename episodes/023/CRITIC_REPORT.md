# CRITIC REPORT: ep 023 (percent, percentage points, basis points; honest charts)

Critic: fresh agent, did not write the script. Inputs: script.txt, notes.md, TAUGHT.md, eps 003/009/019/020/021/022/024 for references, News Lab `data/prices.csv` (HEAD 42b2f05, committed 1 Dec 11:05 UTC; 1 Dec rows are a midday snapshot, Mon 30 Nov is the latest full close). All numbers recomputed with my own script (scratchpad `c23.py`, pandas).

**Overall: FIX (2 items). Everything else PASS.**

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "A year ago, the ten-year Treasury yield was about four point zero two percent. On Monday it closed at about four point nine two." | US10Y 28 Nov 2025 = 4.017 (last close on or before 30 Nov 2025); 30 Nov 2026 = 4.923. "On Monday" / "a year ago" are dated. | PASS | none |
| 2 | "rose about ninety basis points, almost one full percentage point" / "more than a fifth higher" | 4.923 − 4.017 = 90.6 bp; 4.923/4.017 − 1 = +22.6%. | PASS | none |
| 3 | "high in early October, at about five point three one percent ... a fall of almost forty basis points from the peak" | Max US10Y in file 5.311 on 5 Oct 2026; 5.311 − 4.923 = 38.8 bp. | PASS | none |
| 4 | File shows "minus zero point two six percent" on Monday; "the yield fell about one basis point" | change_pct US10Y 30 Nov = −0.26 (4.936 → 4.923); −1.3 bp. The point that change_pct of a yield is a relative change is correct. | PASS | none |
| 5 | "Bond traders talk about a yield moving three or four basis points in a day." | In the file, median absolute daily US10Y move 2.8 bp, mean 3.4 bp. Fair. | PASS | none |
| 6 | Definitions: percent change; percentage point (4% → 5% = +1 pp = +25%); basis point = 1/100 of a pp; 100 bp = 1 pp; quarter point = 25 bp | CFA L1 Fixed Income usage; Fed/ECB statements quote bp. Arithmetic correct. | PASS | none |
| 7 | "Central banks often move their rates in steps of twenty-five basis points." | FOMC target-range changes usually 25 bp (50/75 bp in 2022); ECB typically 25 bp. "often" is accurate. | PASS | none |
| 8 | Fee 1% → 0.75% = 25 bp; on 100,000 euros saves about 250 a year; "fees down a quarter" | 0.25% × 100,000 = 250; relative cut 25% = "a quarter". Both true as stated. | PASS | none |
| 9 | 20 Nov 2026: S&P 500 fell about 265 points, about 3.7% | 7175.83 → 6910.39 = −265.4 pts, −3.70%. | PASS | none |
| 10 | Black Monday 1987: about 58 points, about 20% | S&P 500 282.70 (16 Oct 1987) → 224.84 (19 Oct 1987) = −57.86 pts, −20.47% (S&P Dow Jones Indices; standard references). | PASS | none |
| 11 | "Brent oil lost almost a fifth in November. To get back to where it started, it now needs to rise almost a quarter. Bitcoin lost more than a fifth, so it needs about thirty percent." | Numbers correct to 30 Nov close: Brent 117.64 → 95.66 = −18.7%, needs +23.0%; BTC 77434.75 → 59535.66 = −23.1%, needs +30.1%. **But "now" is not true as of broadcast and is not dated (check 2: dates must say "as of").** Ep 021, same day, told the listener Brent was near 89 dollars at Tuesday midday; from there it would need about +32%, not "almost a quarter". BTC midday was also different (61,302). | **FIX** | Old: "To get back to where it started, it now needs to rise almost a quarter. Bitcoin lost more than a fifth, so it needs about thirty percent." New: "From Monday's close, it needs to rise almost a quarter to get back to where it started. Bitcoin lost more than a fifth, so from Monday's close it needs about thirty percent." |
| 12 | Trick one: axis 6,900 to 7,700; "a fall of about a tenth from the November high" | Nov closes max 7688.62 (4 Nov), min 6910.39 (20 Nov); −10.1%. Axis bounds fit. | PASS | none |
| 13 | Trick two: year to Monday about +7%; November about −3%; from 20 Nov low about +6% in five trading days | 6849.09 → 7344.73 = +7.24%; 7580.07 → 7344.73 = −3.10%; 6910.39 → 7344.73 = +6.29%; trading days 23, 24, 25, 27, 30 Nov = five. Numbers PASS. | PASS (numbers) | see #14 |
| 14 | "From the low on the twentieth of November, it rose about six percent in just five trading days." | Check 7: three numbers in one sentence (date, six percent, five days). Clear, easy to fix. | **FIX** | Old: "From the low on the twentieth of November, it rose about six percent in just five trading days." New: "From the low on the twentieth of November, it rose about six percent in just one week of trading." (five trading days, 23 to 30 Nov, with the Thanksgiving holiday, is one trading week) |
| 15 | Trick three: index at 200, fall of 100 halves it; at 2,000 same fall is 5%; 1987 crash looks tiny on a long linear chart; log scale gives equal heights to equal percent moves | Arithmetic correct, results stated, no worked steps. Log-scale property correct (equal vertical distance = equal ratio; CFA L1 technical analysis, arithmetic vs log charts). | PASS | none |
| 16 | Trick four: dual axes can fake lockstep; ask for correlation of changes, not levels (ep 19) | Correct; ep 019 TAUGHT row 165 FULL. | PASS | none |
| 17 | Counter-view: Alberto Cairo, bar charts from zero, line charts may zoom in | Cairo, *How Charts Lie* (Norton, 2019): bar length encodes value so bars need a zero baseline; for line charts the baseline need not be zero, choose what represents the data fairly. Fairly represented. Tufte/Huff in notes cover the opposing "gee-whiz" side. | PASS | none |
| 18 | "fifty basis points ... can move billions" | US marketable Treasury debt is tens of trillions of dollars; a 50 bp yield move changes market value by far more than billions. Safe illustrative claim; notes flag it as illustrative. | PASS | none |
| 19 | Episode references: see-saw "episode three", losses need bigger gains "episode nine", start date "episode nine", spurious levels "episode nineteen", two channels "episode twenty" | TAUGHT rows 32 (ep003), 89 (ep009), 47 (→ FULL ep009), 165 (ep019), 169 (ep020). All correct. | PASS | none |
| 20 | Recap of ep 22 ("seven-day rule beat the index in one half-year and lost almost ten percent in the next") | Ep 022 lines 15 to 17: seven-day champion gained about 13% vs 11%, then "lost almost ten percent". Matches. | PASS | none |
| 21 | Check 3 causes | No reason is given for any market move (yield peak, 20 Nov fall, Brent and Bitcoin falls are described, not explained). "The index was simply much lower in 1987" explains points vs percent, not a market move. | PASS | none |
| 22 | Interview model answer: bonds fall, shares usually hurt via two channels, young companies hardest, cash earns more | Consistent with ep 003 and ep 020 teaching; no duration size given (duration is LIGHT). "usually" hedges the case where rates rise with strong growth. | PASS | none |
| 23 | Check 7 elsewhere | No spoken formulas or worked arithmetic. Other sentences have at most two numbers (dates of the form "twentieth of November" plus one figure; index names like "S and P 500" are names). Mechanisms given (what goes up/down and why, links to bonds and shares). | PASS | none |
| 24 | Check 8 language | Grammar clean. "bips", "S and P 500", "log scale" read fine in edge-tts. Numbers written as words. | PASS | none |
| 25 | Check 9 statistical precision | No named performance/risk statistic, no confidence range, no named study summarised. | PASS (n/a) | none |
| 26 | Check 10 rules | No buy/sell advice; ends "Educational, not financial advice."; no personal data. | PASS | none |
| 27 | Teaser: ep 024 review of Monte Carlo, backtests and honest numbers; eight-question quiz; interview question | Ep 024 opening: "how to simulate the future with Monte Carlo and bootstrapping, why most backtests lie, and how to say and show numbers honestly ... an eight-question quiz and one interview question". Matches. | PASS | none |
| 28 | Episode date "Wednesday, the second of December" | 2 Dec 2026 is a Wednesday; same date as eps 021, 022, 024 (same-day set). | PASS | none |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Interview: rates rose 100 bp, what happens to stocks, bonds, cash | Basis point = 1/100 pp; bond see-saw; two rate channels on shares (young companies hardest); interest on cash | bp: row 49 LIGHT ep006 → FULL in this lesson (definition, why small moves carry big money, examples 90 bp yield, 25 bp fee, central-bank steps). See-saw: row 32 FULL ep003, re-explained in this lesson ("Remember the see-saw ... because new bonds pay more"). Two channels: row 169 FULL ep020 (within last 4 eps) and re-explained here. Interest: row 50 FULL ep006; cash earning more when rates rise follows directly from it and is stated in the answer. | PASS |
| Q1: 2% → 2.5%, how many bp | Basis point; percentage point; percent change | All three taught FULL in this lesson (definition, mechanism/why, example each: 100 → 110; 4% → 5% = 1 pp = +25%; bp examples). | PASS |
| Q2: index fell 400 points, big day? | Points depend on index level; compare in percent | FULL in this lesson (definition, mechanism "points depend on the level", example 265 pts/3.7% vs 58 pts/20%). | PASS |
| Q3: two chart checks | Cut-off axis, start date, linear vs log scale, unit, source | FULL in this lesson (four tricks each with mechanism and example; five-second check lists unit and source). Start date also row 47 FULL ep009. | PASS |
| Q4: oil fell almost a fifth; does a fifth back recover it? | Losses need bigger gains | Row 89 FULL ep009; not reviewed in eps 019 to 022, but re-explained in this lesson with mechanism ("the gain starts from a smaller number") and Brent/Bitcoin examples; the question also flags "an older idea". | PASS |
| Writer's proposed TAUGHT updates (notes.md): bp → FULL ep023; percentage point FULL; points vs percent FULL; chart tricks FULL | Script has definition + mechanism + example for each. | Justified. | PASS |

## "Not proven" objections (listed; they change nothing)

- "Professionals lose credibility in one sentence when they mix these words up, and headlines use the confusion every day": rhetorical, not sourced. Acceptable as framing.
- "For long periods, professionals use log charts": a generalisation; many professional long-run charts are log, but not all. Acceptable.
- Interview: "Cash is the one winner" ignores that inflation-driven rate rises can leave real cash returns unchanged; beyond the level of this lesson and not wrong as a first answer.
- The "a year ago" yield uses 28 Nov 2025 (the last close before 30 Nov 2025) rather than 30 Nov 2025 (a Sunday). Reasonable convention; notes document it.

## Round 2 (re-check of changed lines only)

| # | Changed line | Check | Result |
|---|---|---|---|
| R2-1 | Line 27: "From Monday's close, it needs to rise almost a quarter to get back to where it started. Bitcoin lost more than a fifth, so from Monday's close it needs about thirty percent." | Dated as of Monday's close (30 Nov). Brent 95.66 → 117.64 needs +23.0% ("almost a quarter"); BTC 59535.66 → 77434.75 needs +30.1%. At most two numbers per sentence. | PASS |
| R2-2 | Line 35: "From the low on the twentieth of November, it rose about six percent in just one week of trading." | 6910.39 → 7344.73 = +6.29% over five trading days (23, 24, 25, 27, 30 Nov), which is one trading week with the holiday. Two numbers. | PASS |
| R2-3 | Line 75 (quiz Q4 answer): "From Monday's close, it needs to rise almost a quarter." | Matches line 27 and the data (+23.0%); "it" clearly refers to oil from the question. Dated. | PASS |

**Round 2 verdict: PASS.** No remaining FIX or FAIL.
