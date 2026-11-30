# CRITIC REPORT: episode 018, "Regression in practice: what a beta estimate hides" (Tue 1 Dec 2026)

Critic: independent agent (Force 2). Inputs: `script.txt`, `notes.md`, `TAUGHT.md`, `SOURCES.md`, sibling eps 014-017 and 019 (teaser check), prices snapshot (market-news-lab `data/prices.csv`, last row 28 Nov 2026).
Own recomputation: `critic018.py` in the critic's scratchpad (pandas + scipy 1.18 `linregress`). Window 28 Nov 2025 to 27 Nov 2026, common dates with SPX, simple returns, OLS; 95% range = slope ± t(0.975, n-2) x SE; weekly = last common trading day of each ISO week.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "about two hundred and fifty dots" | Own script: n = 250 (NDX vs SPX) | PASS | - |
| 2 | Nasdaq 100 beta "about one and a half" | 1.455 | PASS | - |
| 3 | "Its usual range, the ninety-five percent kind, runs only from about one point four to about one point five." | Data: 1.387 to 1.522, correct. But three numbers in one sentence (95, 1.4, 1.5). CRITIC check 7 | FAIL | Old: "Its usual range, the ninety-five percent kind, runs only from about one point four to about one point five." New: "Its usual range runs only from about one point four to about one point five. That is the ninety-five percent range from episode fifteen." |
| 4 | Nasdaq R squared "almost ninety percent" | 0.879 | PASS | - |
| 5 | Nasdaq leftover return "about minus three percent a year", P value "about seven in ten" | Intercept x 252 = -3.23 %/yr; two-sided p = 0.693 | PASS | - |
| 6 | "Over the year, the Nasdaq 100's leftover return..." (no as-of date anywhere in the script) | Check 2: dates must say "as of". The script never names the data window (ends Fri 27 Nov 2026). Ep 014 and ep 019 both state it | FIX | Old: "Over the year, the Nasdaq 100's leftover return worked out at about minus three percent a year." New: "Over the year to Friday, the twenty-seventh of November, the Nasdaq 100's leftover return worked out at about minus three percent a year." |
| 7 | Gold R squared "about thirteen percent" | 0.134 | PASS | - |
| 8 | Gold beta "about zero point seven", range "about one half to almost one" | 0.710; 0.484 to 0.935 | PASS | - |
| 9 | "the less of the asset's movement the market explains, the less you can trust its beta" | True for precision relative to the beta itself (t-stat of slope rises with R squared at fixed n); CFA L1 Quant, standard error of slope. See not-proven note A | PASS | - |
| 10 | NDX quarters "about one point three" (first two), "about one point seven", "about one and a half" | 1.299, 1.265, 1.720, 1.470. 95% ranges of Q2 (1.17-1.36) and Q3 (1.53-1.92) do not overlap, so "beta changes" is a real change, not only noise | PASS | - |
| 11 | "For the next two quarters it was about one, and in the last quarter about one point three." | Data: BTC 3.112, 1.033, 1.035, 1.282: numbers correct (Q1 range 1.98-4.24 vs Q2 0.49-1.57, real change). But three numbers in one sentence (two, one, one point three). Check 7 | FAIL | Old: "For the next two quarters it was about one, and in the last quarter about one point three." New: "For the middle two quarters it was about one. In the last quarter it was about one point three." |
| 12 | "Remember from episode fourteen that European markets close in the middle of the American trading day." | Xetra closes 17:30 CET = 11:30 New York, two hours into a six-and-a-half-hour session (notes.md itself says "~11:30 New York time"). "Middle" understates how much of the US day Europe misses; this line is now being graded FULL, so it should be accurate | FIX | Old: "Remember from episode fourteen that European markets close in the middle of the American trading day." New: "Remember from episode fourteen that European markets close early in the American trading day, with most of it still to come." |
| 13 | DAX beta daily "about zero point six", weekly "about zero point seven five" | 0.633 (245 returns); 0.755 (52 weeks). Mechanism confirmed in data: adding the previous day's S&P move (Dimson 1979) adds about 0.18 to the DAX beta. Burns, Engle and Mezrich (1998) | PASS | - |
| 14 | "two years of weekly data or five years of monthly data" | Bloomberg BETA default 2y weekly; 5y monthly common (Yahoo, many textbooks). No provider named | PASS | - |
| 15 | Bitcoin beta "about one point four", R squared "about a quarter", "same beta, very different total risk" | 1.414; 0.236. Own check: annualised vol BTC 43.7 % vs NDX 23.3 % on the same dates, so the claim holds in the data. CFA L1 PM (systematic vs nonsystematic) | PASS | - |
| 16 | Blume, "nineteen seventies", betas drift toward one; noise plus real reasons | Blume (1971) JF 26(1); Blume (1975) JF 30(3) | PASS | - |
| 17 | Adjusted beta "about a third of the way toward one", 1.5 -> "about one and a third" | Bloomberg adjusted beta = 0.67 raw + 0.33 x 1 -> 1.335. Round numbers, result stated, no worked arithmetic | PASS | - |
| 18 | Regression definition, slope = beta, intercept, R squared as share explained | CFA L1 Quant "Simple Linear Regression"; BKM security characteristic line; market model (raw returns) intercept is called alpha in CFA L1 PM | PASS | - |
| 19 | Uses of beta (market exposure, skill vs risk "as you heard in episode seventeen", cost of capital later) | Ep 017 line 23 used a beta of one and a half to show extra risk is not skill. CFA L1 Corporate Issuers (CAPM cost of equity) | PASS | - |
| 20 | Counter-view: Damodaran bottom-up beta | Damodaran, Investment Valuation, bottom-up beta (unlever / relever); NYU Stern. Fair | PASS | - |
| 21 | "Eugene Fama and Kenneth French found that, from the nineteen sixties on, beta did little to explain why some American shares earned more than others." | Fama and French (1992), JF 47(2): sample 1963 to 1990. "from the nineteen sixties on" implies up to today, which the paper did not test | FIX | Old: "Eugene Fama and Kenneth French found that, from the nineteen sixties on, beta did little to explain why some American shares earned more than others." New: "Eugene Fama and Kenneth French found that, in American data from the nineteen sixties to nineteen ninety, beta did little to explain why some shares earned more than others." |
| 22 | Causes (check 3) | No market move is given a cause. "A company changes its business, its debt, its customers. A market changes its mood" is a general mechanism, not a claim about a dated move | PASS | - |
| 23 | Teaser: "and the three traps behind most false causes" | Ep 019 script teaches FOUR traps ("Today you learn the four most common ways..."; Trap one to Trap four). The "two prices... opposite story" part matches (Brent level +0.4, daily -0.37) | FIX | Old: "and the three traps behind most false causes." New: "and the four traps behind most false causes." |
| 24 | Ep 017 teaser promise ("same Nasdaq beta... measured in four different quarters") | Delivered in point two | PASS | - |
| 25 | Recap of ep 017 | Matches ep 017 (null = no skill, signal vs noise, p value, multiple testing) | PASS | - |
| 26 | "second of today's four episodes", episode/date | Eps 017-020 all dated Tue 1 Dec; 018 is second | PASS | - |
| 27 | Language / voice | No typos found; numbers written in words; "Blume", "Damodaran" acceptable for edge-tts | PASS | - |
| 28 | Rules (check 9) | Ends "Educational, not financial advice."; no buy advice; no personal data | PASS | - |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: trust a beta of 1.2? (question) | beta; estimate with a range; R squared; measurement choices | Beta FULL ep014 (row 137), reviewed ep016 and re-explained today; CI FULL ep015 (row 145, within 4 eps); R squared, range of beta, window/frequency FULL ep018 (points one and three, Nasdaq / gold / DAX examples) | PASS |
| Interview model answer | the above, plus beta changes over time (FULL ep018 point two), drift to one / adjusted beta (FULL ep018 point five), market risk vs own risk (ep018 point four, see ledger note), index (FULL ep010), **"compare it with the betas of similar companies" = bottom-up beta** | Bottom-up beta: only in the counter-view, no example; writer's own ledger update grades it LIGHT | **FAIL** (fix: Old: "And I know that extreme betas tend to drift toward one, so I might use an adjusted beta, or compare it with the betas of similar companies." New: "And I know that extreme betas tend to drift toward one, so I might use an adjusted beta instead.") |
| Q1 slope = beta | regression line, slope, beta | FULL ep018 (cloud picture, best line, Nasdaq example); beta FULL ep014 | PASS |
| Q2 R squared about 10 % | R squared; beta range; market vs own risk | R squared FULL ep018 (def, mechanism, NDX 90 % / gold 13 %); range FULL ep018 point one (gold example); own risk ep018 point four (Bitcoin) | PASS |
| Q3 four quarters, four betas | beta changes over time | FULL ep018 point two (def, mechanism business/debt/mood, NDX and Bitcoin quarters) | PASS |
| Q4 null hypothesis for alpha | null hypothesis; alpha as leftover return | Null FULL ep017 (line 31, previous episode, Q1 there); alpha as regression intercept FULL ep018 (def, mechanism "day the market did nothing", Nasdaq -3 % example); question cues "leftover return" | PASS |
| Teaser ep019 | must match ep019 | ep019 has four traps, teaser says three | FAIL in main table #23 (FIX) |

**Writer's proposed TAUGHT.md updates (notes.md end):** checked against the script.
- Regression line, intercept/alpha (as regression term), R squared, beta as estimate with range, beta changes over time, adjusted beta / drift to one: each has definition + mechanism + example in the lesson. FULL justified. PASS.
- Measurement frequency / asynchronous closes LIGHT ep014 -> FULL ep018: justified (DAX daily vs weekly example), once fix #12 is applied. PASS.
- Bottom-up beta LIGHT, cost of capital MENTIONED: correct. PASS.
- **Missing row (FIX, notes.md only):** "Market (systematic) risk vs the asset's own risk; same beta, different total risk" is taught FULL in point four (def, mechanism via R squared, Bitcoin vs Nasdaq example) and is needed for Q2 and the model answer, but has no row in TAUGHT.md and is not in the writer's list. Add to the notes.md "TAUGHT.md updates" line: "New FULL: market risk vs own risk (beta sees only market risk; same beta, different total risk; Bitcoin vs Nasdaq 100) ep018 point four."

## Not proven objections (listed, change nothing)
- A. "the beta is loose and has a wide range" (point one, Q2): in absolute terms the range also depends on the asset's own volatility; in this data Bitcoin (R squared 0.24) has a wider absolute range (1.10 to 1.73) than gold (R squared 0.13, 0.48 to 0.94). Relative to the size of the beta, the claim is correct, which is what "trust" means here.
- B. The intercept is from raw returns, not returns above the safe rate. With a safe rate of about 4 %, the Jensen-style alpha for the Nasdaq would be closer to minus one and a half percent a year. The market-model intercept is legitimately called alpha in CFA L1, and the script says CAPM alpha comes Thursday, so this is acceptable. Ep W5 should say so.
- C. Daily vs weekly DAX: the weekly 95 % range (0.53 to 0.98) includes the daily 0.63, so this one year alone does not prove the gap; the mechanism is backed by Dimson (1979) / Burns-Engle-Mezrich (1998) and by the lagged-S&P check (#13).
- D. "Most alphas you will ever see are like that" is a broad statement, consistent with the fund-skill literature (e.g. Fama and French 2010), not checked further.

VERDICT: 5 FIX, 3 FAIL

## Round 2 (re-check of changed lines only)

| # | Changed line (now in script / notes) | Re-check | Result |
|---|---|---|---|
| 3 | "Its usual range runs only from about one point four to about one point five. That is the ninety-five percent range from episode fifteen." | Two numbers per sentence (episode label aside); data 1.387 to 1.522; flows into "That is tight..." | PASS |
| 11 | "For the middle two quarters it was about one. In the last quarter it was about one point three." | At most two numbers per sentence; data 1.03, 1.04, 1.28 | PASS |
| Model answer | "...so I might use an adjusted beta instead." | Bottom-up beta removed from the model answer (it is now only in the counter-view); every remaining concept is FULL | PASS |
| 23 | "...and the four traps behind most false causes." | Matches ep 019 (Trap one to Trap four) | PASS |
| 6 | "Over the year to Friday, the twenty-seventh of November, the Nasdaq 100's leftover return..." | Date correct (last common close 27 Nov 2026); two numbers plus index label | PASS |
| 12 | "...European markets close early in the American trading day, with most of it still to come." | Accurate (11:30 New York time); mechanism sentence that follows still fits | PASS |
| 21 | "...in American data from the nineteen sixties to nineteen ninety, beta did little to explain why some shares earned more than others." | Matches Fama and French (1992), sample 1963 to 1990; two numbers | PASS |
| Ledger | notes.md: "New FULL: market risk vs own risk (...) ep018 point four" | Row present; point four has definition, mechanism and the Bitcoin vs Nasdaq 100 example | PASS |

No old wording remains ("three traps", "from the nineteen sixties on", "in the middle of the American" each have 0 matches).

VERDICT: PASS
