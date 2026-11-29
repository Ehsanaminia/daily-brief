# CRITIC REPORT: Episode 014, Correlation, covariance and beta (Mon 30 Nov 2026, slot B), round 1

Critic: fresh agent, did not write the script. Inputs: script.txt, notes.md, prices.csv, TAUGHT.md, ep 013 script (same day, slot A), eps 010 to 013 for recency.

Data: `market-news-lab` re-fetched 29/30 Nov (git fetch): origin/main = f098c9d "Update prices for 2026-11-28", same commit as the notes. No revisions.

Spoken length: 1,908 words without the [pause] lines, inside the 1,700 to 1,950 target. The fixes below change the length by under 40 words.

## Recomputed numbers (own script: scratchpad `critic014/c.py`, `c2.py`, run with python -I)
Method of the notes (common dates, simple returns between consecutive common dates, 28 Nov 2025 to 27 Nov 2026, Pearson, beta = cov/var) is sound. Bitcoin weekend moves fold into Monday, which is correct for a pairwise comparison with the S&P 500.

| Spoken | Recomputed | Match |
|---|---|---|
| S&P 500 vs Nasdaq 100 "about zero point nine four" | 0.937 (n 250) | yes |
| S&P 500 vs Euro Stoxx 50 "about zero point six" | 0.595 (n 243) | yes |
| Weekly S&P vs Euro Stoxx 50 "about zero point seven" | 0.726 Friday-to-Friday (46 intervals); 0.693 with last common trading day of each week (52 weeks) | yes, robust to method (see row 7) |
| Gold "about zero point three seven" | 0.366 | yes |
| Euro vs dollar "about zero" | -0.034 | yes |
| Brent "about minus zero point three seven" | -0.368 | yes |
| Gold "weak first half, much tighter second half" | 0.256 (to 29 May) vs 0.488 (from 29 May) | yes |
| 20 Nov: S&P "almost four percent", gold "more than four and a half", Nasdaq 100 "more than five and a half" | -3.70%, -4.62%, -5.61% (closes 19 Nov to 20 Nov; equal to change_pct) | yes |
| Nasdaq 100 beta "about one and a half" | 1.455 | yes |
| Bitcoin correlation "about zero point five", beta "about one point four" | 0.486, 1.414 | yes |
| 50/50, two 20% vols, correlation 0: "about fourteen percent" | 14.14% | yes |
| Quiz Q3: beta 1.5, market -10% -> "about fifteen percent" | 15% | yes |

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L31 "On the twentieth of November, the S and P 500 fell almost four percent and the Nasdaq 100 fell more than five and a half." | Check 7: three numbers in one sentence (the date, four, five and a half). Index names counted as names, dates counted as numbers, as in the ep 012 report. Numbers themselves are correct. | FAIL | "On the twentieth of November, the S and P 500 fell almost four percent. The Nasdaq 100 fell more than five and a half." |
| 2 | L29 "A beta of one and a half means that when the market moves one percent, the asset tends to move about one and a half percent the same way, on average." | Check 7: three numbers in one sentence (one and a half, one, one and a half). The definition itself is right (CFA L1 Portfolio Management Part II; BKM ch. 9). | FAIL | "A beta of one and a half means the asset tends to move about one and a half times as much as the market, in the same direction, on average." |
| 3 | L33 "Beta is high when two things are true: the asset is tightly linked to the market, and it swings a lot. Bitcoin shows why you need both." | Checks 1 and 5: the claim is contradicted by its own example. Beta = correlation x (asset vol / market vol) (BKM ch. 9; CFA L1). A high beta does not need both: Bitcoin has a loose link (0.49) and still a beta of 1.41, because its volatility (about 44% a year) is about three times the S&P 500's (15%). The listener is told "you need both", then shown a case with only one. | FIX | Replace those two sentences with: "Beta depends on two things together: how tightly the asset is linked to the market, and how much it swings compared with the market. A tight link with bigger swings gives a high beta, like the Nasdaq 100. But swings that are big enough can push beta up even with a loose link. Bitcoin shows this." (Keep the following sentences from "Its correlation with the S and P 500 this past year..." unchanged.) |
| 4 | L11 "Zero means no straight-line link at all: knowing what one did tells you nothing about the other." | Check 1: a simplification that becomes wrong. Zero correlation means no linear relation, not independence; two series can be strongly related in a non-straight-line way and still have zero correlation (CFA L1 Quant, "limitations of correlation analysis": correlation measures only linear association; BKM ch. 7). The first half of the sentence is right, the second half equates zero correlation with "tells you nothing". | FIX | "Zero means no straight-line link: on average, knowing which way one moved does not help you guess which way the other moved." |
| 5 | L17 "Europe's markets close in the middle of the American trading day." | Check 1: factual detail. Euro Stoxx 50 / DAX close at 17:30 CET = 11:30 New York time, two hours into a six-and-a-half-hour US session: early, not the middle. The mechanism that follows (US afternoon moves show up in Europe the next day; Burns, Engle and Mezrich 1998) is correct. | FIX | "Europe's markets close while America is still trading, hours before the American close." |
| 6 | TAUGHT.md update (writer, notes.md): "covariance FULL (def + mechanism + 'big number may mean volatile assets' example; graded FULL cumulatively with correlation)" | Check 6, ledger check. Covariance has (a) a definition and (b) a mechanism (sign, size depends on swings), but (c) no example of its own: "a big number may only mean two very volatile assets" is part of the mechanism, and every real example in the episode is a correlation. The TAUGHT.md cumulative rule joins a, b and c across episodes for the same concept, not across two different concepts. No question uses covariance, so the script is not blocked by this; the ledger is. | FIX | Either (preferred, no script change) grade the new TAUGHT.md row "Covariance: LIGHT (def + mechanism, no example of its own)"; or add after L9 "...not a tight link." the sentence "For example, two very wild assets with only a loose link can show a bigger covariance than two calm assets that move almost in perfect step." and keep FULL. |
| 7 | notes.md, data table: "Weekly (Fri to Fri) ... 0.726 (46 weeks with a Friday close in both)" | Check 2, method. Friday-only sampling skips weeks whose Friday is missing in either series, so 5 of the 46 intervals are two or three weeks long (19 Dec to 9 Jan, 27 Mar to 10 Apr, 24 Apr to 8 May, 12 Jun to 26 Jun, 26 Jun to 10 Jul). They are not 46 weeks. Using the last common trading day of each week gives 52 true weekly returns and 0.693. The spoken "about zero point seven" holds under both methods, so the script stays. | FIX (notes.md only) | Replace the row value with: "0.726 Friday-to-Friday (46 intervals, 5 of them span 2 to 3 weeks because a Friday close is missing); 0.693 using the last common trading day of each week (52 weeks). Both round to about 0.7." |
| 8 | Correlation numbers L15 (0.94, 0.6, 0.37, about zero, -0.37), weekly 0.7, gold halves, 20 Nov moves, Nasdaq beta 1.5, Bitcoin 0.5 / 1.4 | Check 2: all recomputed, all match with honest rounding (table above). The end date is spoken once ("over the past year to Friday, the twenty-seventh of November"), accepted as "as of" in the ep 012 round 2. | PASS | none |
| 9 | "Oil tended to fall on days when American stocks rose... I am telling you what the data shows, not why. That is a pattern of this year, not a law." Gold "often bought as a shelter... On that day, the shelter fell too." | Check 3: no cause given for any move or co-movement. "Often bought as a shelter" is a general description of the asset, not a reason for the 20 Nov move. | PASS | none |
| 10 | Covariance definition (L9) and correlation as rescaled covariance between -1 and +1 (L11) | Check 1: CFA L1 Quant (covariance, correlation); BKM ch. 7. "Usually above its average" is a frequency wording of a magnitude-weighted average; acceptable at this level (see "not proven"). | PASS | none |
| 11 | Diversification example: 20% vol each, 50/50; +1 -> 20%, 0 -> about 14%, -1 -> barely moves; "same expected return, less risk" | Checks 1 and 7: CFA L1 Portfolio Management, Portfolio Risk and Return Part I; BKM ch. 7. Portfolio expected return is the weighted average and does not depend on correlation. Results stated, no arithmetic spoken, one number per sentence. At -1 with equal vols the mix has exactly zero volatility; "barely move" is safe. | PASS | none |
| 12 | "the only free lunch in finance, a phrase linked to Harry Markowitz, who founded modern portfolio theory in nineteen fifty-two" | Check 1: Markowitz, "Portfolio Selection", Journal of Finance 7(1), 1952; Nobel 1990. The exact phrase has no verified primary source by Markowitz, but it is widely attributed to him; "linked to" is correctly hedged, not a quote. Tier 2 knowledge; no web check needed. | PASS | none |
| 13 | Longin and Solnik: "correlations between markets rise in big falls, much more than in big rises" | Checks 1 and 4: Longin and Solnik (2001), J. Finance 56(2), 649-676: correlation rises in bear markets, not in bull markets (extreme value theory, monthly data 1959 to 1996). Supported also by Ang and Chen (2002), JFE. Strongest counter-view: Boyer, Gibson and Loretan (1999) and Forbes and Rigobon (2002, "No contagion, only interdependence"): measured correlations rise mechanically when volatility rises, so part of the "crisis correlation" is a statistical artefact. Longin and Solnik's method was built to avoid exactly that bias and still found the asymmetry, so the script's claim stands. The script's chosen counter-view (practitioners distrust historical correlations, prefer stress tests; BCBS stress testing principles 2018) is fairly presented. | PASS | none (see "not proven") |
| 14 | Asynchronous trading: "Measured day by day, that makes the link look weaker than it is." | Check 1: Burns, Engle and Mezrich (1998), J. Derivatives; Hull RMFI. Data agrees (daily 0.60, weekly about 0.7). Only the close-time detail is wrong (row 5). | PASS | none beyond row 5 |
| 15 | Beta: market beta one; beta a half = half as much; aggressive vs defensive with "many technology companies" / "many utilities or food companies" | Check 1: BKM ch. 9; CFA L1 Equity (cyclical vs defensive). "Many", not all. | PASS | none (row 2 rewords one sentence) |
| 16 | "A high beta with a loose link means the asset carries a lot of risk that has nothing to do with the market." | Check 1: low correlation means most of the variance is non-market (idiosyncratic); with correlation 0.49 about three quarters of Bitcoin's variance is not explained by the S&P 500. Correct. | PASS | none |
| 17 | "A fund full of high-beta shares will usually beat the market in a rising year and lose more in a falling one... that is not skill, it is just more market risk." | Check 1: CFA L1 alpha vs beta. "Usually" covers the case of market returns below the risk-free rate. Back-reference to ep 010 (lesson use, not a question). | PASS | none |
| 18 | Correlation is not cause; estimates change with the period; CAPM previewed | Checks 1 and 5: correct and labelled as later lessons. | PASS | none |
| 19 | Teaching: terms before use | Check 5: covariance, correlation, diversification, beta each defined before use. "Stress tests" defined in-line where first used. "Volatility" and "standard deviation" FULL ep 011, reviewed ep 012 and 013. The dog-on-two-leads analogy is clear and matches the definitions. | PASS | none |
| 20 | Recap of ep 013 | Check 5: matches ep 013 (mean and SD describe the bell curve; lognormal floor at zero, right tail; fat tails; clusters). | PASS | none |
| 21 | Teaser: "episode fifteen: samples, the central limit theorem, and confidence intervals" | Check 6: matches STATUS.md (C = 015, W3 #1) and the existing ep 015 script opening. | PASS | none |
| 22 | All other sentences: number count | Check 7: checked sentence by sentence; apart from rows 1 and 2 none has more than two numbers (episode numbers treated as labels, as in ep 012). No spoken formula, no worked arithmetic. | PASS | none |
| 23 | Language and voice | Check 8: no grammar errors or typos found. Digits appear only in index names ("S and P 500", "Nasdaq 100", "Euro Stoxx 50") and pause tags, as in earlier episodes. "Thirty-second recap" is the series' standing phrase (eps 007 to 013). | PASS | none |
| 24 | Rules | Check 9: no buy advice ("hold some assets that truly behave differently" in the model answer is a generic risk practice, no product named); no personal data; ends with "Educational, not financial advice." | PASS | none |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: "Why does diversification often fail in a crisis?" | Diversification; correlation; correlations rise in falls | Diversification: TAUGHT #35 MENTIONED/LIGHT, raised to FULL in this lesson (L19 def "spreading money across assets that do not move in perfect step", L19 to L23 mechanism, 20%/14% example). Correlation: FULL ep 014 L11 to L15 (def, leads analogy, real data). Correlations rise in falls: FULL ep 014 L25 to L27 (def, Longin and Solnik, 20 Nov gold example, why it matters "one big bet in a crisis"). | PASS |
| Interview model answer | As above, plus "stress-test" | Stress test is only in the "what I would do" step, not needed to answer the question, and the model answer glosses it in place ("for everything falling together"). The lesson L37 gives its definition and why; grade LIGHT (writer wrote MENTIONED, an under-grade, harmless). Same pattern as ep 013's model answer. | PASS |
| Q1: correlation of minus one | Correlation | FULL ep 014 L11 ("Minus one means they always move in opposite directions, in perfect step") | PASS |
| Q2: 50/50 mix of two equal-vol assets, less risk at high or low correlation? | Diversification; correlation | FULL ep 014 L19 to L23 | PASS |
| Q3: beta 1.5, market -10% | Beta | FULL ep 014 L29 to L31 (def, mechanism, Nasdaq 100 example) | PASS |
| Q4: "a term from episode eleven", typical distance of returns from their average | Standard deviation | #115 FULL ep 011; reviewed ep 012 lesson and sprint, ep 013 lesson; question gives the cue | PASS |
| Teaser ep 015 | (not a question) | matches ep 015 script and STATUS.md | PASS |

TAUGHT.md updates proposed by the writer, checked against the script:
- Correlation FULL: yes (def, mechanism, analogy and real data).
- Diversification FULL ep 014: yes.
- Correlations rise in crises FULL: yes.
- Beta FULL: yes.
- Covariance FULL: no, see row 6 (LIGHT unless the example sentence is added).
- Aggressive vs defensive LIGHT: agree.
- Asynchronous trading / measurement frequency LIGHT: the script has definition, mechanism and the 0.6 vs 0.7 example, so FULL would be allowed; LIGHT is a safe under-grade.
- Stress testing MENTIONED: the script gives a definition and why, so LIGHT is the honest grade; no example.
- CAPM MENTIONED: agree.

## "Not proven" objections (listed, they change nothing)
- Forbes and Rigobon (2002) / Boyer, Gibson and Loretan (1999): part of any rise in measured correlation during high-volatility periods is a statistical artefact. Longin and Solnik control for this, so the lesson stands, but the script's own illustrations (gold first half vs second half, a single day on 20 Nov) do not control for it. A single day is not a correlation; the script presents it as one day ("On that day"), which is fair.
- Longin and Solnik studied five large developed markets (US, UK, France, Germany, Japan). "Stock markets around the world" / "world stock markets" is a slight stretch; "the big stock markets" would be tighter.
- The asynchronous effect is modest in this year's data: the lag correlation of S&P 500 today with Euro Stoxx 50 tomorrow is only 0.08. The weekly figure is still higher than the daily, as the script says.
- "If one is above its average, the other is usually above its average too": covariance weights by size, not by how often; a few big joint days can outweigh many small opposite ones. Fine for a first lesson.
- "The euro against the dollar: about zero." In a list headed "The S and P 500 and ...", a listener might wonder "correlated with what?". The context makes it the S&P 500; optional: "The S and P 500 and the euro against the dollar: about zero."
- "You do not give up expected return to get it": true against the weighted average of the parts (and in the equal-return example), not against holding only the highest-return asset.
- Q4 "typical distance of returns from their average": "volatility" (annualized SD) would also be a reasonable answer; the "episode eleven" cue points to standard deviation.
- Wider counter-view on diversification (concentrated investors such as Buffett: "diversification is protection against ignorance") is not mentioned; not required for this lesson.
- "Longin" may be read with an English g by edge-tts; harmless.

VERDICT: 17 PASS (main table) + all check-6 rows PASS; 5 FIX, 2 FAIL
- FAIL row 1: three numbers in the 20 Nov Nasdaq sentence -> split into two sentences.
- FAIL row 2: three numbers in the beta definition sentence -> "one and a half times as much as the market".
- FIX row 3: "Beta is high when two things are true ... you need both" is contradicted by the Bitcoin example.
- FIX row 4: zero correlation does not mean "tells you nothing about the other".
- FIX row 5: Europe closes early in the US session, not in the middle.
- FIX row 6: covariance cannot be FULL in TAUGHT.md without its own example (ledger change, or add one sentence).
- FIX row 7 (notes.md only): the Friday-to-Friday weekly series is not 46 true weeks; record both methods.

## Round 2 (re-check of changed lines only)

| R1 row | New line | Result | Exact fix |
|---|---|---|---|
| 1 (FAIL) | L31 "On the twentieth of November, the S and P 500 fell almost four percent. The Nasdaq 100 fell more than five and a half." | PASS: at most two numbers per sentence; -3.70% and -5.61% still match. | none |
| 2 (FAIL) | L29 "A beta of one and a half means the asset tends to move about one and a half times as much as the market, in the same direction, on average." | PASS: two numbers (the same value twice); definition correct (BKM ch. 9). Quiz Q3 still follows from it. | none |
| 3 (FIX) | L33 "Beta depends on two things together ... Bitcoin shows this." | PASS: consistent with beta = correlation x relative volatility, with the Nasdaq 100 (0.94, about 1.55x the S&P's swings) and Bitcoin (0.49, about 2.9x) data, and with the next sentences. | none |
| 4 (FIX) | L11 "Zero means no straight-line link: on average, knowing which way one moved does not help you guess which way the other moved." | PASS: no longer equates zero correlation with independence. | none |
| 5 (FIX) | L17 "Europe's markets close while America is still trading, hours before the American close." | PASS: 17:30 CET = 11:30 New York, four and a half hours before the 16:00 close. | none |
| 6 (FIX) | L9 new sentence "For example, two very wild assets with only a loose link can show a bigger covariance than two calm assets that move almost in perfect step." TAUGHT.md row 133 Covariance FULL; row 139 Stress test LIGHT | PASS: correct (covariance = correlation x both vols), two number words; covariance now has definition, mechanism and its own example, so FULL is allowed. Stress test LIGHT matches the script. | none |
| 7 (FIX) | notes.md weekly row: both methods recorded (0.726, 46 intervals with 5 longer gaps; 0.693, 52 weeks) | PASS: matches my recomputation. | none |

New issues from the changes: none blocking.
- Length is now 1,968 words without pauses, 18 over the "about 1,950" top of the range, caused mainly by the critic's own added example sentence and the beta rewrite. Not a FIX: the target says "about". If the writer wants to be under 1,950, an optional trim is to drop "Bitcoin shows this." (L33), since the next sentence already introduces Bitcoin; that saves 3 words only, so a further trim elsewhere would be needed. It changes nothing.

ROUND 2 VERDICT: PASS (7 of 7 changed items PASS, 0 FIX, 0 FAIL). Cleared for build.
