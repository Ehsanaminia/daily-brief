# CRITIC REPORT: Ep 017 "Hypothesis tests and P values: skill or luck?" (Tue 1 Dec 2026, slot A)

Critic: independent Force 2 agent (did not write the script). Inputs: `script.txt`, `notes.md`, market data snapshot (copy of market-news-lab `data/prices.csv`, latest rows 28 Nov 2026), TAUGHT.md, eps 009 to 018 scripts for cross-checks. All numbers recomputed with the critic's own script (numpy + scipy), not the writer's `stats.py`.

## Main table (checks 1 to 5, 7 to 9)

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Last week, the S and P 500 rose about five and a half percent." | SPX 20 Nov 6910.39 -> 27 Nov 7297.49 = +5.60%. | PASS | |
| 2 | "over November so far, it is down almost four percent" | SPX 30 Oct 7580.07 -> 27 Nov 7297.49 = -3.73%. | PASS | |
| 3 | "The Nasdaq 100 is down almost six percent for the month." | NDX 28384.85 -> 26726.39 = -5.84%. | PASS | |
| 4 | "Gold is down about six percent too." | GOLD 3898.90 -> 3668.50 = -5.91%. | PASS | |
| 5 | Brent "fallen more than a fifth ... to about ninety-one dollars" | BRENT 117.64 -> 90.84 = -22.78%. | PASS | |
| 6 | Bitcoin "more than a fifth, to about sixty thousand dollars on Saturday" | BTC 31 Oct 77434.75 -> Sat 28 Nov 60004.56 = -22.51%. | PASS | |
| 7 | Euro "slipped a little ... to about one dollar ten" | EURUSD 1.1183 -> 1.0972 = -1.88%. | PASS | |
| 8 | Data note: no update since early Saturday; latest closes Fri 27 Nov ("as of" stated) | Snapshot ends 28 Nov (BTC/ETH only); stocks, gold, oil, FX end 27 Nov. Dates said. | PASS | |
| 9 | Market segment causes | No reason given for any move; "this price data tells us what happened, not why". Check 3. | PASS | |
| 10 | Survivorship bias definition and 100/20 example | Elton, Gruber and Blake (1996) RFS; CFA L1. Correct. | PASS | |
| 11 | Tracking error = SD of gaps between fund and benchmark return; ~0.1% index fund, ~5% bold active | CFA L1/L3 PM; Grinold and Kahn; orders of magnitude fair (Cremers and Petajisto 2009). | PASS | |
| 12 | Asset allocation: 90% stocks "about a third", 30% stocks "less than a tenth" in a very bad year | 2008: S&P 500 TR -37%, US Agg +5.2% -> 90/10 about -33%, 30/70 about -7%. Brinson, Hood and Beebower (1986). Stated with "might". | PASS | |
| 13 | Beta 1.5: market +10%, fund "about fifteen" | CFA L1 PM (alpha vs beta); ep014. Round illustration, fine. | PASS | |
| 14 | Null / alternative hypothesis, P value, significance level, "not rejecting is not proving" | CFA L1 Quant Hypothesis Testing; ASA 2016 (Wasserstein and Lazar). Correct. | PASS | |
| 15 | "Divide the signal by the noise and you get the test statistic, often called the t statistic." | Check 7: this is a spoken formula (a ratio stated as an operation). Ehsan's rule: mechanisms, not math; formulas only in notes.md. The mechanism can be kept without the operation. | FIX | Old: "Divide the signal by the noise and you get the test statistic, often called the t statistic." New: "Comparing the signal with the noise gives the test statistic, often called the t statistic: the bigger the signal is compared with the noise, the bigger the t statistic." |
| 16 | "Roughly, a value of about two or more means the result stands out from the noise." | Two-sided 5% critical value 1.96 (t, large df). | PASS | |
| 17 | S&P 500 "rose about six and a half percent, not counting dividends" | SPX 28 Nov 2025 6849.09 -> 27 Nov 2026 7297.49 = +6.55% (price index). | PASS | |
| 18 | "average day ... about three hundredths of a percent", "typical day moved about one percent" | 250 simple daily returns: mean 0.0298%, SD 0.947%. | PASS | |
| 19 | "The P value comes out at about six in ten" + two-sided interpretation | Own calc: t = 0.498, two-sided p (t, 249 df) = 0.619. Interpretation ("up or down") matches two-sided test. | PASS | |
| 20 | 2% a year with TE 5% -> "about twenty-five years"; TE 2% -> "about four years" | t = IR x sqrt(years) (Grinold and Kahn): t = 2 gives 25 and 4 years (1.96 gives 24.0 and 3.8). | PASS | |
| 21 | Type I / type II errors and trade-off "unless you collect more data" | CFA L1 Quant. Correct. | PASS | |
| 22 | 1,000 no-skill managers at 5% -> about 50 significant, half good half bad | Two-sided 5%: expected 50, about 25 each tail. | PASS | |
| 23 | ASA 2016 paraphrase; Harvey, Liu and Zhu (2016) t of about 3 | ASA principles 2 and 3; HLZ RFS 29(1) recommend t > 3.0. Correct. | PASS | |
| 24 | Counter-view (check 4) | ASA misuse warning, HLZ higher bar, Bayesian view, and "absence of significance is not absence of skill" all present and fair. | PASS | |
| 25 | Teaser for ep 018 | Ep 018 script really covers regression and the Nasdaq 100 beta in four quarters. | PASS | |
| 26 | Numbers per sentence (check 7) | Every sentence has two numbers or fewer (index names and episode labels ignored). | PASS | |
| 27 | Rules (check 9) | No buy advice, no personal data, ends with "Educational, not financial advice." | PASS | |
| 28 | Proposed TAUGHT.md row: "peer group (as ranking set; weakness = survivorship)" FULL | Check 6: FULL needs a definition, a mechanism and an example. Script gives a definition and the weakness, but no concrete peer group (the 100-fund race is an example of survivorship, not of a peer group). TAUGHT row 108 is LIGHT and is not raised by this script as written. | FIX | Either add an example after "...where it ranks inside it.": new sentence "For example, a fund that buys large European companies is ranked against other funds that buy large European companies." Or, if no script change, grade peer group LIGHT (not FULL) in the TAUGHT.md update. |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: how to test a manager's skill (and model answer) | null hypothesis; signal vs noise / t statistic about two; benchmark ("right benchmark"); net of fees; extra risk / high beta; tracking error; short records prove little; survivorship bias; multiple testing | null, t statistic, multiple testing: FULL ep017 Part three. Benchmark: FULL ep010 (row 99), reviewed ep016 interview. Gross vs net: FULL ep013 (row 92), within last 4 eps. Beta: FULL ep014 (row 137), reviewed ep016, cued "like a high beta". Extra risk not skill, tracking error, survivorship: FULL ep017 Part two. Short records: confidence interval FULL ep015 (row 145). | PASS |
| Q1 What does the null hypothesis usually say? | null hypothesis; active return | null FULL ep017 Part three; active return FULL ep010 (row 100), used in today's lesson | PASS |
| Q2 P value about six in ten: proves no skill? | P value; not rejecting is not proving | FULL ep017 Part three ("not rejecting is not the same as proving no skill") | PASS |
| Q3 1,000 no-skill managers at 5% | significance level; multiple testing | FULL ep017 Part three (def, mechanism, 1,000-manager example) | PASS |
| Q4 100 funds, 20 worst closed | survivorship bias | FULL ep017 Part two (def, mechanism, same example) | PASS |
| Proposed TAUGHT rows: null/alternative, t statistic, P value, significance level, type I/II, multiple testing/data mining, survivorship bias, tracking error, asset allocation (why), more risk is not skill | as listed | Script has definition + mechanism + example for each | PASS |
| Proposed TAUGHT row: peer group FULL | peer group | No example in script (see main table #28) | FIX (see #28) |

## "Not proven" objections (listed; they change nothing)
- Model answer: "results that hold up in later years" leans on out-of-sample persistence, which is only fully taught in ep 019. It is plain English and follows from today's multiple-testing mechanism, so not flagged.
- Asset allocation: Ibbotson and Kaplan (2000) point out that the "90%" from Brinson et al. explains variation over time, not differences between funds. The script speaks only of "the ride" (variation over time), so it is fair as written.
- "smaller or more volatile companies" as higher-risk holdings: small caps usually, not always, carry a beta above one; "tend to" covers it.
- "t statistic": edge-tts should read "t" as the letter; check by ear after rendering.

VERDICT: 2 FIX, 0 FAIL

## Round 2 (re-check of the changed lines only)

| # | Changed line | Check | Result |
|---|---|---|---|
| 15 | "Comparing the signal with the noise gives the test statistic, often called the t statistic: the bigger the signal is compared with the noise, the bigger the t statistic." | Matches the fix word for word. The old "Divide the signal by the noise" is gone. The sentence states the mechanism, not a formula, and has no numbers. It leads into "Roughly, a value of about two or more..." without a break (check 7, check 8). | PASS |
| 28 | "For example, a fund that buys large European companies is ranked against other funds that buy large European companies." (after "...where it ranks inside it.") | Matches the fix word for word, in the right place. Peer group now has a definition, a mechanism (ranking, and survivorship as the weakness) and an example, so the proposed TAUGHT.md row may say FULL (check 6). | PASS |

VERDICT: PASS
