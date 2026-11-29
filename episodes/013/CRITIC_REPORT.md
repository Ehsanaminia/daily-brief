# CRITIC REPORT: episode 013 (Mon 30 Nov 2026, slot A), round 1

Critic: fresh agent, did not write the episode. Inputs: `script.txt`, `notes.md`, `TAUGHT.md`, `market-news-lab/data/prices.csv` (re-fetched 29/30 Nov: `git fetch` shows origin/main = f098c9d "Update prices for 2026-11-28", no newer rows, no revisions to 20 to 28 Nov). Own scripts: `/tmp/claude-0/-home-user/75e5e8a0-379f-5285-a83a-560201600c42/scratchpad/critic013/check.py`, `check2.py`, `nums.py` (run with `python3 -I`). Data integrity: SPX has no duplicate dates, no gaps over 4 calendar days, and `change_pct` matches close-to-close returns on every row.

Line numbers refer to `script.txt` (blank lines counted). External facts were checked against my knowledge of tier 1/2 sources (named per row); no web lookup was needed because none of them is disputed.

**Verdict: BLOCKED.** 10 FAIL (all check 7, more than two numbers in one sentence) and 4 FIX. Every market number, every external fact and every quiz/interview question passes.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 recap: "What did it earn? Compared to what? And how much risk…" | 5. Matches ep012 L7 word for word | PASS | |
| 2 | L1 "first of today's four episodes" | 9. STATUS.md L37: Mon 30 Nov runs A to D | PASS | |
| 3 | L5 "It is early Monday morning, so no market has opened yet this week." | 1/2. False. The FX market and CME US futures open on Sunday evening (Berlin time), New Zealand and Tokyo trade before the European morning, and Bitcoin, in the same paragraph, "trades every day". Ehsan hears this on his Monday commute, when Asian stock markets have already traded. The data point (no new closing rows after Fri 27 Nov, BTC after Sat 28 Nov) is correct; the wording is not. | FIX | Replace with: "It is early Monday morning, and my data has no new closing prices yet this week." |
| 4 | L5 "newest closing prices… Friday, the twenty-seventh of November, the same data as in episode nine" | 2. Latest SPX row 2026-11-27; ep009 (Sun 29 Nov) used the same file. Date stated, so it works as "as of". | PASS | |
| 5 | L7 S&P 500 "about seven thousand two hundred and ninety-seven, up about five and a half percent on the week" | 2. SPX 27 Nov 7297.49; 20 Nov 6910.39; +5.60% | PASS | |
| 6 | L7 ten year rate "about four point nine four percent" | 2. US10Y 27 Nov 4.936 | PASS | |
| 7 | L7 Gold "about three thousand six hundred and sixty-nine" | 2. GOLD 27 Nov 3668.50 (round half up = 3669) | PASS | |
| 8 | L7 Brent "about ninety-one" | 2. BRENT 27 Nov 90.84 | PASS | |
| 9 | L7 euro "about one point one dollars" | 2. EURUSD 27 Nov 1.097213 | PASS | |
| 10 | L7 Bitcoin "closed Saturday at about sixty thousand" | 2. BTC 28 Nov 60004.56; no 29 Nov row | PASS | |
| 11 | L9/L45 "typical daily move… about one percent" | 2. 250 daily returns from the close of 28 Nov 2025 to 27 Nov 2026: standard deviation 0.947%. Same wording ep011 L11 used for the standard deviation, so it is consistent with the course. (See #29 for the clash with "typical" meaning the middle outcome.) | PASS | |
| 12 | L9 "three days… about four times that size or more" | 2. 5 Nov −4.36% (4.6 sd), 20 Nov −3.70% (3.9 sd from the mean, 3.91× sd), 23 Nov +4.73% (5.0 sd). Next largest in the year: 31 Mar +2.91% (3.0 sd) | PASS | |
| 13 | L9 "fifth fell more than four", "twentieth fell almost four", "twenty-third rose almost five" | 2. −4.36, −3.70, +4.73 | PASS | |
| 14 | L9 "I have no published source for the reasons" | 3. No cause given anywhere in the episode. L47 "That is just what November looked like" describes the data pattern; it is not a cause. | PASS | |
| 15 | L15 inflation definition + basket | 1. ECB "What is inflation?" (general rise in the price level, less purchasing power) | PASS (fact) | |
| 16 | L15 "If a basket of shopping costs one hundred euros this year and one hundred and three next year, inflation is about three percent." | 7. Three numbers in one sentence (100, 103, 3) | FAIL | Replace with: "Say a basket of shopping costs one hundred euros this year and one hundred and three next year. That is inflation of about three percent." |
| 17 | L17 expense ratio: yearly fee as a percentage, taken from the fund's value whether it rose or fell; cheap index fund "a few euros" on 10,000; expensive active fund "about one hundred" | 1. SEC Investor.gov "Expense ratio" (fund operating expenses as a percentage of assets, deducted from fund assets). 0.03% to 0.07% TER gives 3 to 7 euros; 1% gives 100. Fees accrue daily rather than once a year, an acceptable simplification. | PASS | |
| 18 | L17 "over thirty years, a one percent yearly fee can leave you with about a quarter less money" (fact) | 2. (1.06/1.07)^30 = 0.755, so 24.5% less. Robust: at 5% gross 0.750; at 10% gross 0.760 | PASS (fact) | |
| 19 | L17 same sentence: "With round numbers: over thirty years, a one percent yearly fee can leave you with about a quarter less money at the end." | 7. Three numbers in one sentence (thirty, one, a quarter) | FAIL | Replace with: "Take a yearly fee of one percent. Over thirty years, it can leave you with about a quarter less money at the end." |
| 20 | L19 "A fund that earns eight percent with a one percent fee leaves you about seven." | 7. Three numbers in one sentence. (Fact: CFA L1 Quant, gross before fees and net after; correct) | FAIL | Replace with: "Say a fund earns eight percent before a one percent fee. You keep about seven." |
| 21 | L21 NPV decision rule; values 111.45 and 69.48 at 8% | 1/2. CFA L1 Corporate Issuers (rank mutually exclusive projects by NPV). My recompute: 130/1.08² = 111.45, 150/1.08¹⁰ = 69.48. "Late money shrinks the most… even more when rates are higher": correct (ep007) | PASS (fact) | |
| 22 | L21 "Project one costs one hundred and pays one hundred and thirty in two years. Project two costs one hundred and pays one hundred and fifty, but only in ten years. … But at an eight percent discount rate, its one hundred and fifty is worth only about seventy today, less than it costs." | 7. Three sentences with three numbers each (100/130/2; 100/150/10; 8/150/70), not counting the project labels | FAIL | Replace from "Project one costs" to "so it adds value." with: "Take a quick project and a slow one. The quick project costs one hundred today. Two years later, it pays one hundred and thirty. The slow project also costs one hundred. It pays one hundred and fifty, but only after ten years. The slow project pays more in total. But at an eight percent discount rate, money that far away shrinks a lot. Its one hundred and fifty is worth only about seventy today, less than it costs. The quick project's payment is worth about one hundred and eleven today, so it adds value." |
| 23 | L27 distribution definition | 1. CFA L1 Quant "Common Probability Distributions" | PASS | |
| 24 | L29 normal: symmetric, two parameters, about two-thirds / ninety-five / more than ninety-nine percent | 1. CFA L1 Quant; BKM ch. 5 (68.3 / 95.4 / 99.7%) | PASS | |
| 25 | L31 normal arises from a sum of many small independent pushes | 1. Central limit theorem (CFA L1 Quant). Hedged as a "first guess" | PASS | |
| 26 | L33/L35 normal allows negative prices; lognormal floor at zero, right tail; normal log returns give lognormal prices | 1. CFA L1 Quant (lognormal bounded below by 0, used for asset prices); Hull OFOD (Black-Scholes-Merton lognormal prices) | PASS | |
| 27 | L35 "Remember the asymmetry from episode nine: a fifty percent loss needs a one hundred percent gain to recover." | 7. Three numbers in one sentence (nine, fifty, one hundred). The episode number counts as a spoken number. | FAIL | Replace with: "Remember the asymmetry from episode nine. A fifty percent loss needs a one hundred percent gain to recover." |
| 28 | L37 Bessembinder: CRSP stocks since 1926; four in seven lose to one-month T-bills over their lifetime; about four percent of companies explain all net wealth creation | 1. Bessembinder (2018), JFE 129(3), 440 to 457; the abstract states both facts. "Net gain" is a fair plain-English version of "net wealth creation" (measured relative to T-bills). Bessembinder himself ties the result to skewness from compounding, so "lognormal shape at work" is fair. | PASS (fact) | |
| 29 | L37 "so the typical, middle outcome ends below the average"; "the typical single share did not"; L53 "a typical outcome below the average" | 5. Two meanings of "typical" in one lesson. In L9, L45, L51 and the interview answer, "typical move" means the standard deviation (about 0.95%). In L37 and L53, "typical" means the median. With these fat-tailed data the two are very different: the median daily move is about 0.50% and the mean absolute move 0.67%, against 0.95% for the standard deviation. A learner can carry the wrong meaning into ep014+. Keep "typical" for the standard-deviation sense, which ep011 established, and use "middle" for the median. | FIX | L37: replace "so the typical, middle outcome ends below the average." with "so the middle outcome, with half above it and half below, ends below the average." Replace "while the typical single share did not." with "while the middle single share did not." L53: replace "a typical outcome below the average" with "a middle outcome below the average". |
| 30 | L37 "About four out of every seven did worse over their whole lifetime than one-month Treasury bills, the safest short-term loans." | 7. Three numbers in one sentence (four, seven, one-month) | FAIL | Replace with: "About four out of every seven did worse over their whole lifetime than Treasury bills, the safest short-term government loans." |
| 31 | L39 binomial definition and conditions; coin mean 125, give or take about 8 | 1/2. CFA L1 Quant; sd = √(250×0.25) = 7.9 | PASS (fact) | |
| 32 | L39 "Toss a fair coin two hundred and fifty times, and you expect about one hundred and twenty-five heads, give or take about eight." | 7. Three numbers in one sentence (250, 125, 8) | FAIL | Replace with: "Toss a fair coin two hundred and fifty times. You expect about one hundred and twenty-five heads, give or take about eight." |
| 33 | L39 "S and P 500 rose on one hundred and twenty-six of its two hundred and fifty trading days" | 2. 126 up days of 250 returns, no zero days | PASS | |
| 34 | L41 binomial for defaults and option pricing; many up/down steps approach a bell | 1. CFA L1 Quant (de Moivre-Laplace); Hull OFOD binomial trees | PASS | |
| 35 | L43 fat tails: more very quiet days, more very wild days, fewer in between | 1. CFA L1 Quant (kurtosis); Hull RMFI. The data agree: within 0.5 sd 117 days vs 95.7 under a normal; 1 to 2 sd 47 vs 68.0; beyond 3 sd 4 vs 0.7; kurtosis 7.5 (normal 3) | PASS | |
| 36 | L45 "a day about four times that size… once in forty to sixty years" (fact) | 2. Two-sided normal: P(\|z\|>3.9) gives 41 years; P(\|z\|>4) gives 62.6 years (252 days a year) | PASS (fact) | |
| 37 | L45 "Under a bell curve, a day about four times that size should come only once in forty to sixty years." | 7. Three numbers in one sentence (four, forty, sixty) | FAIL | Replace with: "Under a bell curve, a day about four times that size should come only every half a century or so." |
| 38 | L45 "more than twice the typical size happened eleven times… bell predicts about eleven" | 2. \|r − mean\| > 2 sd: 11 days (also 11 using \|r\| > 2 sd); expected 250 × 0.0455 = 11.4 | PASS | |
| 39 | L45 "The extreme case is the nineteenth of October nineteen eighty-seven, when the S and P 500 fell about twenty percent in one day." | 1. Fact: −20.5% (Federal Reserve History, "Stock Market Crash of 1987"). 7. Three numbers in one sentence (nineteenth, 1987, twenty, plus "one day") | FAIL | Replace with: "The extreme case is the crash of October nineteen eighty-seven. On a single day, the S and P 500 fell about twenty percent." |
| 40 | L47 volatility not constant; clustering as a well-documented reason for fat tails | 1. Hull RMFI (EWMA/GARCH: time-varying volatility; mixtures of distributions give fat tails); Mandelbrot (1963). November data cluster (−4.36, +2.35, −1.92, −2.02, −3.70, +4.73) | PASS (fact) | |
| 41 | L47 "When days are not independent, the neat 'many small independent pushes' story breaks." | 5 and 6. Two problems. (a) It contradicts L39, where daily up/down was "close to a coin toss" under a binomial that requires independent tries. The learner gets "days are independent" and "days are not independent" eight lines apart. What clusters is the size of moves, not their direction. (b) The mechanism linking clustering to the "more quiet and more wild days" of L43 is not stated. The interview model answer relies on this concept. | FIX | Replace with: "So the size of today's move depends on recent days, and the neat "many small independent pushes" story breaks. The direction of each day can still look like a coin toss; it is the size of the moves that clusters. Mix a few stormy weeks into a calm year, and you get more quiet days and more wild days than a single bell curve would give." |
| 42 | L49 Mandelbrot, cotton, 1960s; Taleb, writer and former trader; "the fair defence" | 1 and 4. Mandelbrot (1963), J. Business 36(4); Taleb, The Black Swan (2007), former options trader. The counter-view (bell-curve defenders: tractable, fits moderate days) is stated, and the data support it (11 vs 11.4). Fair to both sides. | PASS | |
| 43 | L51 "if a five-typical-move day comes tomorrow?" | 8. A clumsy stacked compound that is hard to parse by ear | FIX | Replace with: "And what happens to the portfolio if tomorrow brings a day five times the typical move?" |
| 44 | L53 summary | 5. Consistent with the lesson (apart from "typical", see #29) | PASS | |
| 45 | L61 "For example, a day of about four standard deviations should come once in forty to sixty years, but the S and P 500 had three in November alone." | 7. Four numbers in one sentence (four, forty, sixty, three) | FAIL | Replace with: "For example, under a bell curve, a day of about four standard deviations should come only every half a century or so. The S and P 500 had three in November alone." |
| 46 | L61 model answer content | 1/5. Correct: the normal understates the frequency and size of extremes, plus clustering and stress tests | PASS | |
| 47 | L67 to L83 quiz answers | 1. Q1 two-thirds; Q2 floor at zero / multiplying returns; Q3 too rare; Q4 about seven. All correct. | PASS | |
| 48 | L87 teaser: ep014 correlation, covariance, beta, "why mixing them can lower risk" | 6. ep014 script L1/L19 to L23 covers exactly this, diversification included | PASS | |
| 49 | Formulas / step-by-step calculations anywhere | 7. No spoken formula. Examples give round results ("about seventy", "about seven") without working | PASS | |
| 50 | Mechanism present in lesson | 7. Each shape has a "why": the CLT for the normal, multiplying returns for the lognormal, independent two-outcome tries for the binomial, clustering for fat tails | PASS | |
| 51 | Numbers as words for TTS | 8. All spoken numbers are written as words except "S and P 500", which is house style in eps 010 to 012 | PASS | |
| 52 | L87 ends "Educational, not financial advice." | 9 | PASS | |
| 53 | Buy advice / personal data | 9. None. "Compare funds on net returns" and "professionals hold many shares" are teaching, not product advice. No names or personal data. | PASS | |
| 54 | Length | 2,082 words, inside the target with the gap segment | PASS | |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: why does a normal-based risk model understate risk? | normal distribution; standard deviation; fat tails | normal: FULL ep013 L27 to L31 (definition, why it appears, two-thirds/95% rule) + L45 data; SD: FULL ep011 L13, reviewed ep012 sprint L29 and ep013 L29 (within 4 episodes); fat tails: FULL ep011 L27, ep013 L43 to L45 | PASS |
| Interview model answer | volatility clustering ("switches between calm and stormy periods"); stress test | clustering: ep013 L47 has a definition and an example (November). The mechanism is thin; it reaches FULL once #41 is applied. Stress test: used as an action word inside a model answer, needs no recall. | PASS (conditional on FIX #41) |
| Q1 share within one sd | normal, standard deviation | FULL ep013 L29; ep011 | PASS |
| Q2 why lognormal for prices | lognormal; returns multiply / floor at zero | FULL ep013 L33 to L37 (definition, mechanism, Bessembinder example); asymmetry FULL ep009, cued in L35 | PASS |
| Q3 bell model vs fat tails | fat tails, normal | FULL ep011 + ep013 L43 to L45 | PASS |
| Q4 net return, 8% gross, 1% fee | gross vs net; expense ratio | gross vs net: ep013 L19 (definition, why: what you keep, compare on net, example) gives FULL in the gap segment; expense ratio: ep013 L17 FULL | PASS |
| Sprint words | none in this episode | n/a | PASS |
| Teaser ep014 | correlation, covariance, beta, diversification | matches ep014 script | PASS |

**Writer's proposed TAUGHT.md updates (notes.md "TAUGHT.md updates")**

| Proposal | Script evidence | Verdict |
|---|---|---|
| #43 expense ratio → FULL ep013 | L17: definition, mechanism (taken yearly, fee money never compounds), example (10,000 euros, few euros vs 100; 30 years about a quarter less) | Agree |
| #60 inflation → FULL ep013 | L15: definition, why (buy less), basket example | Agree |
| #92 gross vs net → FULL ep013 | L19: definition, why, 8/1/7 example | Agree |
| #74 NPV decision rule (cumulative) | L21: rule, mechanism (late money shrinks), two-project example | Agree |
| #119 normal distribution → FULL ep013 | L27 to L31, L45 | Agree |
| New FULL: lognormal | L33 to L37 | Agree |
| New FULL: binomial | L39 to L41 | Agree |
| New FULL: volatility clustering | L47: definition + example; mechanism only after FIX #41 | Agree only after #41 is applied; LIGHT as written |
| New LIGHT: median below mean | L37 | Agree (call it "middle outcome" after FIX #29) |

Note: TAUGHT.md does not yet contain these rows; the writer should add them after the fixes.

## "Not proven" objections (listed; they change nothing)
1. L29 "big gains and big losses are equally likely": strictly, gains and losses of equal distance *from the mean*. With a daily mean near zero, the simplification is harmless.
2. L39 "close to a coin toss": over long histories the S&P 500 rises on slightly more than half of days (positive drift). The one-year count (126/250) and the hedge "close to" make the line fair.
3. L35 "The fix is the lognormal distribution": real log returns are themselves fat-tailed, so the lognormal is also only an approximation. The summary's "closer to a lognormal" covers this.
4. L17 "a cheap index fund costs a few euros a year" on 10,000: true for the cheapest S&P 500 UCITS ETFs (0.03 to 0.07%). Many broad world ETFs cost 0.12 to 0.20% (12 to 20 euros). "A few" is at the low end but not wrong.
5. L33 "A share can lose everything, but no more. But it can rise many times over.": two sentences in a row start with "But". Style only.
6. Bessembinder's skewness is cross-sectional across stocks, while the lognormal is a model of one price over time. He links the two through compounding, so "the lognormal shape at work" is a reasonable teaching bridge, not a strict identity.

## Round 2 (re-check of changed lines only)

Re-read `script.txt` after the writer applied round 1. I scanned every sentence again for its numbers (`nums.py`; the tool counts multi-word numbers such as "one hundred and fifty" as several hits, so I checked each hit by hand). No sentence anywhere in the script now has more than two spoken numbers. Unchanged lines were not re-checked.

| # (round 1) | Changed line | Check | Result |
|---|---|---|---|
| 3 | L5 "It is early Monday morning, and my data has no new closing prices yet this week." | 1/2. True (last rows SPX 27 Nov, BTC 28 Nov) and no longer contradicts Bitcoin trading every day | PASS |
| 16 | L15 basket split into two sentences | 7. 100 and 103; then 3 | PASS |
| 19 | L17 "Take a yearly fee of one percent. Over thirty years, it can leave you with about a quarter less money at the end." | 7. 1; then 30 and a quarter. Fact unchanged (24.5% less) | PASS |
| 20 | L19 "Say a fund earns eight percent before a one percent fee. You keep about seven." | 7. 2 + 1. Q4 (L79/L83) still matches | PASS |
| 22 | L21 quick/slow project rewrite | 7. At most two numbers per sentence (100; 2 + 130; 100; 150 + 10; 8; 150 + 70; 111). Values 111.45 and 69.48 unchanged. "Quick" and "slow" read clearly for TTS. | PASS |
| 27 | L35 episode nine sentence split | 7. 1; then 50 and 100 | PASS |
| 29 | L37 "middle outcome, with half above it and half below"; "middle single share"; L53 "a middle outcome below the average" | 5. "Typical" now means only the standard-deviation move (L9, L45, L51, L61); "middle" means the median. No clash left. | PASS |
| 30 | L37 "…than Treasury bills, the safest short-term government loans." | 7. 4 and 7. Fact still matches Bessembinder (2018); the one-month detail stays in notes.md | PASS |
| 32 | L39 coin sentence split | 7. 250; then 125 and 8 | PASS |
| 37 | L45 "…should come only every half a century or so." | 2/7. The computed 41 to 63 years round honestly to half a century. 4 and a half. | PASS |
| 39 | L45 1987 split | 7. 1987; then 20. Fact −20.5% | PASS |
| 41 | L47 clustering paragraph | 1/5/6. Consistent with L39 now: direction is close to a coin toss, while the size of moves clusters. This matches the well-known stylized facts (little autocorrelation in daily returns, strong clustering in volatility; Hull RMFI on EWMA/GARCH). The mixture sentence gives the mechanism that L43 needed ("more quiet days and more wild days"). Definition (calm spells and storms) + mechanism (size depends on recent days; mixture gives fat tails) + example (November) = **FULL**. Volatility clustering may go into TAUGHT.md as FULL ep013, and the interview model answer's use of it passes check 6. | PASS |
| 43 | L51 "if tomorrow brings a day five times the typical move?" | 8. Clear by ear | PASS |
| 45 | L61 model answer split | 7. 4 and a half; then 3. Same fact as L45 | PASS |

New issues created by the changes: none. Length is now 2,174 words, slightly above the 2,100 target, which the brief allows for the extra gap segment; not flagged. One small note, not blocking: the notes.md question map still describes the clustering mechanism as "days not independent". The writer may update it to "size of moves clusters; mixture of calm and stormy periods".

**Round 2 verdict: all 14 changed items PASS. 0 FIX, 0 FAIL. The episode is cleared from the critic side; TAUGHT.md updates as proposed, volatility clustering included as FULL ep013.**
