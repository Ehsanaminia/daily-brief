# CRITIC REPORT: ep 030 (Fri 4 Dec 2026, slot A: week review + vocabulary sprint), round 1

Critic: fresh agent, did not write the script. Inputs: script.txt, notes.md, News Lab `data/prices.csv`, TAUGHT.md, earlier episode scripts (013 to 029).

Data check: local market-news-lab HEAD = 91616c6 (2026-12-03 21:42:17 UTC = 22:42 Berlin). `git ls-remote origin main` = 91616c6, so the file used is the newest; no later revision. Own script recomputed every number (27 Nov close vs 3 Dec close; 3 Dec vs 2 Dec for "Thursday alone"; early-save values from commit 4d75ca6).

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "episode thirty, on Friday, the fourth of December" | STATUS.md next run Fri 4 Dec, A = 030 | PASS | |
| 2 | "five episodes ... Myth versus Math report, then a new series about market screens, then a mock interview, and finally a review" | STATUS.md: B 031 MvM report, C 032 OD-01 On the Desk, D 033 mock interview, E 034 spaced review + Atlas D2 | PASS | |
| 3 | Recap: risk premium, diversification floor, Atlas five questions | eps 026, 027, 029 (029 line 49: "Five questions") | PASS | |
| 4 | "updated on Thursday at about eleven at night, Berlin time, after the American close" | commit 91616c6 at 21:42 UTC = 22:42 Berlin; NYSE close 22:00 Berlin | PASS | |
| 5 | "On Wednesday evening, the file saved some rows before New York had closed ... Brent ... about ninety-two ... final close about ninety-five" | commit 4d75ca6 17:43 UTC (18:43 Berlin): Brent 2 Dec 92.24; 91616c6: 95.33 | PASS | |
| 6 | "The S and P 500 rose about one and a half percent over the week, to about seven thousand four hundred and six." | SPX 7297.49 → 7405.98 = +1.49%; 7406 correct. But three spoken numbers in one sentence ("five hundred", "one and a half", "seven thousand four hundred and six"); the first is part of a name, so FIX rather than FAIL (check 7) | FIX | "The S and P 500 rose about one and a half percent over the week. It ended at about seven thousand four hundred and six." |
| 7 | Nasdaq 100 "up about three and a third percent" | NDX 26726.39 → 27610.99 = +3.31% | PASS | |
| 8 | Euro Stoxx 50 "rose about two percent" | 6089.20 → 6221.01 = +2.16% | PASS | |
| 9 | DAX "about one and a half percent, to about twenty-five thousand eight hundred" | 25441.24 → 25812.68 = +1.46%; 25813 | PASS | |
| 10 | Emerging markets fund "about four percent" | EEM 58.10 → 60.55 = +4.22% | PASS | |
| 11 | "So shares rose almost everywhere." | all five share series up | PASS | |
| 12 | 10-year "from about four point nine four to about five point oh eight percent ... about fourteen basis points ... above five percent" | US10Y 4.936 → 5.076 = +0.140 pt = 14 bp | PASS | |
| 13 | "Our file shows the ten-year rate exactly unchanged on Thursday" | 2 Dec 5.076, 3 Dec 5.076, change_pct 0.0 | PASS (honest flag, good) | |
| 14 | "Remember the see-saw" | TAUGHT row 32 FULL ep 003, reviewed 020 | PASS | |
| 15 | "dollar index rose about one percent" | DXY 104.01 → 105.04 = +0.99% | PASS | |
| 16 | EUR/USD "about one point oh eight dollars, down from about one point one oh ... almost one and a half percent" | 1.0972 → 1.0821 = −1.37% | PASS | |
| 17 | "Gold rose about three and a half percent over the week" | GOLD 3639.60 → 3763.20 = +3.40%. 3.40 is nearer a third (3.33) than a half (3.5), and the same script calls NDX +3.31% "three and a third". Inconsistent rounding; 3.40 is below a half | FIX | "Gold rose almost three and a half percent over the week, to about three thousand seven hundred and sixty-three dollars an ounce." |
| 18 | Gold "about three thousand seven hundred and sixty-three dollars" | 3763.20 | PASS | |
| 19 | Brent "about five and a half percent, to about ninety dollars ... almost all of that came on Thursday alone" | 95.44 → 90.10 = −5.60%; 3 Dec alone −5.49% (95.33 → 90.10), 98% of the week's fall | PASS | |
| 20 | Bitcoin "about ten percent ... about fifty-three thousand six hundred ... almost nine percent in one day" | 59866.37 → 53624.98 = −10.43%; 3 Dec −8.91%; 84% of the fall on Thursday ("most") | PASS | |
| 21 | "Crypto trades all day and all night, so this is its value when our file was saved" | 3 Dec BTC row from the 21:42 UTC commit, not a daily close | PASS | |
| 22 | "Why did oil and Bitcoin fall so much on Thursday? I have no published source ... I will not guess." | Check 3 | PASS | |
| 23 | "In episode twenty, you learned that higher rates push share prices down, all else being equal ... rates rose and shares rose too" | ep 020 line 27 ("Other things equal ... other things are not always equal"); no cause given for this week | PASS | |
| 24 | "In episode nineteen you learned that two things moving together, or apart, in a few days proves nothing about cause." | Contradicts what ep 019 actually taught in its fair counter-view (line 35): "the honest rule is not 'a correlation proves nothing'. It is: a correlation is a clue, and a cause needs more evidence." The sentence rebuilds the misuse ep 019 warned about | FIX | "In episode nineteen you learned that two things moving together, or apart, is at most a clue about cause, not proof. And a few days is far too short to test anything." |
| 25 | "gold and the dollar, which both rose this week, even though people often say they move in opposite directions" | DXY +0.99%, GOLD +3.40%; no cause claimed | PASS | |
| 26 | "Twenty words from this week, from episode thirteen to episode twenty-nine." | Three numbers in one sentence (check 7) | FAIL | "Twenty words from this week's episodes." |
| 27 | Word 1 lognormal answer | TAUGHT 129 ("hard floor at zero and a long tail to the right") | PASS | |
| 28 | Word 2 fat tails answer | TAUGHT 120; ep 013 | PASS | |
| 29 | Word 3 correlation: "how closely two things move together" | Incomplete for the range just named: minus one means moving in opposite directions, not "together" (ep 014 dog-lead, TAUGHT 134). Simplification that misleads on the negative half | FIX | "A number from minus one to plus one that says how closely two things move together, or in opposite directions." |
| 30 | Word 4 beta answer | TAUGHT 137; definition correct. Check 9: beta named without notes.md saying raw or excess returns (see row 41) | PASS (script) | |
| 31 | Word 5 CLT answer | TAUGHT 143 | PASS | |
| 32 | Word 6 confidence interval: "A range that likely contains the true value." | This is the standard misreading of a confidence interval (the range either contains it or not; the method catches it most of the time). Ep 015 taught it correctly: "built so that ... the range would catch the true value most of the time" (TAUGHT 145; CFA L1 Quantitative Methods) | FIX | "A range built so that, most of the time, it catches the true value. It is wider with more noise and fewer observations." |
| 33 | Word 7 null hypothesis | TAUGHT 148 | PASS | |
| 34 | Word 8 P value | TAUGHT 150, matches definition | PASS | |
| 35 | Word 9: "Out of a thousand managers with no skill, about fifty pass a five percent test." | Three numbers in one sentence, and a spoken calculation (1,000 x 5% = 50) (check 7) | FAIL | "Test a thousand managers with no skill, and about fifty still pass the usual test." |
| 36 | Word 10 R squared: "High for the Nasdaq against the S and P, low for gold." | TAUGHT 156 (Nasdaq almost 90%, gold about 13%) | PASS | |
| 37 | Word 11 common cause | TAUGHT 163 | PASS | |
| 38 | Word 12: "Money flows into funds because they did well, not the other way round." | Overstated. Ep 019 line 13 said "the research mainly shows the other direction" (Sirri and Tufano 1998). Flow-driven price pressure is also documented (Coval and Stafford 2007; Lou 2012), so "not the other way round" as an absolute is wrong | FIX | "The arrow runs the other way. Research mainly finds that money flows into funds because they did well, not that new money made them do well." |
| 39 | Words 13 to 16, 18 | TAUGHT 170, 171/173, 175, 178, 185; all match the taught lines (bootstrap worst-day limit, 96 rules, results published weeks later, close to normal from about 30) | PASS | |
| 40 | Word 17: "Four to five percent is one percentage point, but a twenty-five percent rise." | Four numbers in one sentence, a worked comparison (check 7). Content correct (TAUGHT 180) | FAIL | "The simple difference between two percentages. The move in the cue is one percentage point. Measured against the starting rate, the same move is a rise of twenty-five percent." (replaces the whole answer) |
| 41 | notes.md, beta and R squared | Check 9: named risk statistics spoken; neither script nor notes.md says raw or excess returns. Ep 018 notes: price returns, no risk-free rate subtracted; ep 014 notes say nothing | FIX (notes.md only, no audio change) | Add to notes.md under "Sprint concept check": "- Beta and R squared (words 4 and 10) are spoken as definitions only, no computed value. Where the course computed them (eps 014, 018) they were on raw daily price returns, no risk-free rate subtracted (descriptive regression, not a CAPM test; ep 018 notes). Writer: confirm ep 014 used the same." |
| 42 | Word 19 risk premium answer | TAUGHT 71, 187 | PASS | |
| 43 | Word 20: "Only market risk earns a premium." | Matches ep 027 (CAPM view), but stated as plain fact. Strongest counter-view (check 4): multifactor models (Fama and French 1993; Ross's APT 1976) find other systematic risks also priced; Merton 1987 argues under-diversified markets can pay for specific risk. The weekend teaches CAPM as a model, so label it | FIX | "Specific risk hits one company and diversification removes most of it. Market risk hits nearly everything and no mix removes it. In the standard theory, only market risk earns a premium." |
| 44 | "Well done ... fifteen or more" | one number | PASS | |
| 45 | Part three chain: Monday shapes + correlation/beta; Tuesday skill or luck + causation; Wednesday simulations, backtests, charts; Thursday risk premium, diversification | meta.json dates: 013-016 Mon 30 Nov, 017-020 Tue 1 Dec, 021-024 Wed 2 Dec, 025-029 Thu 3 Dec | PASS | |
| 46 | "diversification is the one free lunch" | ep 027 title; common attribution to Markowitz | PASS | |
| 47 | Teaser: "efficient frontier and the capital asset pricing model" this weekend | STATUS.md: Sat 5 A W5 #3 Efficient frontier, B W5 #4 CAPM and beta | PASS | |
| 48 | Next episode: Myth vs Math report, growth ideas | STATUS.md B = 031; PROJECT.md Friday rule | PASS | |
| 49 | Ends "Educational, not financial advice." No buy advice, no personal data | Check 10 | PASS | |
| 50 | Spoken formulas elsewhere | none found besides rows 35 and 40 | PASS | |
| 51 | Language and voicing | "Thirty-second recap" used in eps 007 to 009; "t-distribution" voiced in ep 025; "S and P" spelled for the voice | PASS | |

## Table 2: check 6, questions match teaching

All sprint words carry a one-sentence cue, so recall of FULL concepts older than 4 episodes is allowed.

| Question (sprint word) | Concepts needed | TAUGHT.md grade and episode/row | Result |
|---|---|---|---|
| 1 Lognormal | lognormal; compounding | FULL 013 (row 129); compound interest FULL 006 (row 55) | PASS |
| 2 Fat tails | fat tails; bell curve | FULL 011 (row 120); normal FULL 013 (row 119) | PASS |
| 3 Correlation | correlation | FULL 014 (row 134) | PASS |
| 4 Beta | beta | FULL 014 (row 137) | PASS |
| 5 Central limit theorem | CLT; bell curve | FULL 015 (row 143); row 119 FULL 013 | PASS |
| 6 Confidence interval | CI; volatility/noise | FULL 015 (row 145); volatility FULL 011 (rows 37, 116) | PASS |
| 7 Null hypothesis | null hypothesis | FULL 017 (row 148) | PASS |
| 8 P value | P value; null | FULL 017 (rows 150, 148) | PASS |
| 9 Multiple testing | multiple testing; significance level | FULL 017 (rows 153, 151) | PASS |
| 10 R squared | R squared; regression line | FULL 018 (rows 156, 154) | PASS |
| 11 Common cause | confounder | FULL 019 (row 163) | PASS |
| 12 Reverse causation | reverse causation; fund flows | FULL 019 (row 164) | PASS |
| 13 Monte Carlo | Monte Carlo | FULL 021 (row 170) | PASS |
| 14 Bootstrapping | bootstrap; its worst-day limit | FULL 021 (rows 171, 173) | PASS |
| 15 Overfitting | overfitting | FULL 022 (row 175) | PASS |
| 16 Look-ahead bias | look-ahead bias | FULL 022 (row 178) | PASS |
| 17 Percentage point | pp vs percent change | FULL 023 (row 180) | PASS |
| 18 t-distribution | t-distribution; volatility estimated | FULL 025 (row 185); row 116 | PASS |
| 19 Risk premium | risk premium; works through price | FULL 026 (rows 71, 187) | PASS |
| 20 Specific vs market risk | specific vs systematic; only market risk paid; diversification | FULL 027 (rows 191, 192); diversification FULL 014/027 (rows 35, 190) | PASS |

TAUGHT.md updates: none needed for this review episode (no new lesson); none made. Teaser (row 47) matches STATUS.md.

## Not proven (listed, they change nothing)

- The early-saved 2 Dec Brent value (92.239998) is identical to the 26 Nov close, so it may have been a stale value rather than an intraday price. The script only says the row was saved before New York closed, which is true.
- The 3 Dec US10Y (5.076) equals the revised 2 Dec value; if it was not refreshed, the week's rise is really to Wednesday. The script already flags this.
- 27 Nov US closes come from the shortened post-Thanksgiving session (notes.md says so); a short session start point is fine but not mentioned on air.
- Word 19 says "extra return" where ep 026 stressed "expected, not promised". The same answer then says "expected returns rise", and "demand" implies expectation, so I leave it.
- Word 5: the CLT needs finite variance; very fat-tailed draws can break it. Ep 015 gave the conditions, so the short answer is fair.

## Verdict

**Round 1: 8 FIX, 3 FAIL. Build blocked until fixed.**

## Round 2 (re-check of changed lines only)

| # (round 1 row) | Changed line (now in script.txt / notes.md) | Check | Result |
|---|---|---|---|
| 6 | line 9: "The S and P 500 rose about one and a half percent over the week. It ended at about seven thousand four hundred and six." | exact fix text; at most two numbers per sentence; 1.49%, 7405.98 | PASS |
| 17 | line 15: "Gold rose almost three and a half percent ..." | exact fix text; +3.40% is below 3.5 | PASS |
| 24 | line 21: "... is at most a clue about cause, not proof. And a few days is far too short to test anything." | exact fix text; matches ep 019 line 35; no cause claimed | PASS |
| 26 | line 25: "Twenty words from this week's episodes." | exact fix text; one number | PASS |
| 29 | line 43: correlation "... move together, or in opposite directions." | exact fix text; matches TAUGHT 134 | PASS |
| 32 | line 61: "A range built so that, most of the time, it catches the true value. ..." | exact fix text; matches ep 015 / TAUGHT 145 | PASS |
| 35 | line 79: "Test a thousand managers with no skill, and about fifty still pass the usual test." | exact fix text; two numbers; no spoken calculation | PASS |
| 38 | line 97: "Research mainly finds ... not that new money made them do well." | exact fix text; matches ep 019 line 13 | PASS |
| 40 | line 127: percentage point answer, three sentences | exact fix text; one number per sentence; refers to the cue | PASS |
| 43 | line 145: "In the standard theory, only market risk earns a premium." | exact fix text | PASS |
| 41 | notes.md line 54: beta and R squared on raw daily price returns, no risk-free rate subtracted | verified: ep 014 notes lines 7 and 32 (simple returns from closes, beta = cov/var, no risk-free rate) and ep 018 notes line 23. My "Writer: confirm ep 014" request is settled, so dropping it is fine | PASS |

Surrounding text in lines 9, 15, 21 and 25 is otherwise unchanged and still correct.

**Round 2 verdict: PASS. 0 FIX, 0 FAIL. Build may proceed.**
