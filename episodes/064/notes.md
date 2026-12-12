# Ep 064 notes: DD-2 Bootstrap at work (Sun 13 Dec 2026, slot C, MM DD-2, level 2)

Brief: DEEP_DIVES.md (Ehsan, 2 Dec 2026). Spoken words (excluding [pause] markers): about 1,840. No markets segment (opening points to ep 062 for Friday 11 Dec closes). Hard-lesson style (Ehsan, 6 Dec): three new ideas (skill or luck; block bootstrap; short-record ranges), an everyday picture and two examples each, checkpoint, recap. DEEP_DIVES point 3 (sequence risk) is covered as a one-paragraph link to ep 041 (already FULL, TAUGHT row 253), point 5 (limits) briefly.

Sources: CFA Level I Quantitative Methods, "Simulation Methods" (bootstrap: resampling with replacement, uses and limits) (tier 1); Efron and Tibshirani, An Introduction to the Bootstrap (1993) (tier 2); papers below (tier 2, peer-reviewed); fund-manager repo `docs/plan.md` line 23 ("A few months of paper trading is mostly luck in statistical terms") and `docs/game-spec.md` line 70 (returns over 20 weeks mostly luck) (tier 4; no separate bootstrap lesson in `docs/curriculum.md`).

## 1. Recap (ep 021)
Bootstrap = redraw real past returns with replacement, "slips from a hat" (TAUGHT row 171 FULL); never produces a day worse than its worst day (row 173 FULL).

## 2. Skill or luck: Fama and French (2010)
- Fama, E. F. and French, K. R. (2010), "Luck versus Skill in the Cross-Section of Mutual Fund Returns", Journal of Finance 65(5): 1915-1947, doi 10.1111/j.1540-6261.2010.01598.x. Full text read at https://mba.tuck.dartmouth.edu/bespeneckbo/default/AFA611-Eckbo%20web%20site/AFA611-S8C-FamaFrench-LuckvSkill-JF10.pdf ; abstract at https://ideas.repec.org/a/bla/jfinan/v65y2010i5p1915-1947.html
- Sample: funds investing primarily in US common stocks, January 1984 to September 2006; 3,156 funds in the 5 million dollar AUM group (spoken "about three thousand", "from nineteen eighty-four to two thousand six").
- Method: each fund's benchmark (three- and four-factor) alpha is subtracted from its returns, so true alpha is zero in the simulated population; each run draws 273 months with replacement, the SAME months for all funds (keeps the cross-correlation of fund and factor returns); 10,000 runs; compare the distribution of t(alpha) in simulations with the actual. Spoken: three steps, "same months for every fund at once", "ten thousand times".
- Alpha here = intercept of a factor regression of fund EXCESS returns (returns minus the one-month T-bill rate) on market, size, value (and momentum) factors: multi-factor alpha on excess returns (CRITIC check 9; TAUGHT row 250 FULL ep 040, row 226 FULL ep 036). Spoken: "measured on returns above the safe rate".
- Conclusions (paper's own words): net returns: "few funds have enough skill to cover costs" (quoted on air); gross returns (net plus 1/12 of the expense ratio): "stronger evidence of manager skill, negative as well as positive" (quoted). Abstract: few funds produce benchmark-adjusted expected returns sufficient to cover their costs; in gross returns evidence of inferior and superior performance in the extreme tails. Spoken summary "for the typical investor, after costs, the stars mostly look like the lucky coin flippers" is our plain-English reading of the net-return result (several causes: costs and luck; the paper also says the aggregate active portfolio is close to the market portfolio, so costs drag the group).
- Coin hall: 1,000 people x 10 flips: chance of 10 heads = 1/1,024, expected about 0.98 people ("on average about one").
- Ep 017 cue: 1,000 no-skill managers, about 50 significant at 5% (TAUGHT row 153 FULL).
- Made-up round example (20 stars per 1,000 in the no-skill world vs 20 or 60 in reality): illustrative, labelled "made up" on air.

## 3. Counter-view: Kosowski, Timmermann, Wermers and White (2006)
- "Can Mutual Fund 'Stars' Really Pick Stocks? New Evidence from a Bootstrap Analysis", Journal of Finance 61(6): 2551-2595 (https://ideas.repec.org/a/bla/jfinan/v61y2006i6p2551-2595.html). US open-end domestic equity funds 1975-2002; fund-by-fund bootstrap of alpha; abstract: "a sizable minority of managers pick stocks well enough to more than cover their costs", and their superior alphas persist. Spoken: "Robert Kosowski and his co-authors", 1975 to 2002, quote, "this skill persisted".
- Fama and French (2010) discuss the difference: their joint resampling of months across funds vs KTWW's fund-by-fund resampling (paper section on prior work). Not spoken.

## 4. Block bootstrap
- Künsch, H. R. (1989), "The Jackknife and the Bootstrap for General Stationary Observations", Annals of Statistics 17(3): 1217-1241 (moving-block bootstrap). Politis, D. N. and Romano, J. P. (1994), "The Stationary Bootstrap", Journal of the American Statistical Association 89(428): 1303-1313 (blocks of random, geometrically distributed length). Spoken: "developed it in nineteen eighty-nine", "added a version with blocks of random length".
- Mechanism: plain i.i.d. resampling destroys serial dependence (volatility clustering, TAUGHT row 132 FULL ep 013; row 173 says the bootstrap breaks clustering, block bootstrap only MENTIONED until today), so runs of bad months are rarer and simulated drawdowns smaller. Efron-Tibshirani ch. 8.6; Lahiri, Resampling Methods for Dependent Data (2003).
- Example one: `bootstrap.py` Part 2 (numpy, seed 64, made up): 240 months; calm months mean +1.2%, sd 2%; storm months mean -2%, sd 5%; regime switch probabilities 4% (calm→storm) and 12% (storm→calm) per month. Output: real worst fall from peak -37% ("about thirty-seven percent"); plain bootstrap median worst fall -17% ("about seventeen percent, less than half"); 12-month block bootstrap median -30% ("about thirty percent"). 5,000 runs each.
- Example two: S&P 500 March 2020: 16 Mar -12.0% (largest daily fall since 19 Oct 1987), 12 Mar -9.5%, 13 Mar +9.3%, 24 Mar +9.4% (S&P Dow Jones Indices daily closes; widely reported, e.g. Reuters 16 Mar 2020). Spoken: "several of its biggest daily moves since nineteen eighty-seven came within a few days" (no reason given for the moves).
- Sequence of returns for a fund that pays out: ep 041 (TAUGHT row 253 FULL); "shuffling real history in blocks" for retirement planning = standard use (e.g. Vanguard/Morningstar retirement income studies use block or historical-sequence resampling); spoken generally, no named firm.

## 5. Short track record
- `bootstrap.py` Part 1 (seed 64, made up): true monthly excess mean 0.5%, sd 4% (true yearly Sharpe 0.005/0.04 x sqrt12 = 0.43, "only about zero point four"); 36-month record re-centred to show 1.25% a month: measured yearly Sharpe 1.17 ("about one point two"); 10,000 resamples of 36 months: 5th-95th percentile 0.23 to 2.21 ("about zero point two to about two point two"); 2.0% of redraws below zero (not spoken). 12-year record (144 months, same mean and sd): 0.70 to 1.68, width 0.97 vs 1.98 ("about half as wide").
- Sharpe ratio on EXCESS returns (CRITIC check 9; TAUGHT row 125 FULL ep 039). Spoken: "measured on returns above the safe rate, as in episode thirty-nine".
- Rule "four times more data, about half as wide": ep 015 (TAUGHT row 145 FULL: width drivers; 1/25/100 years). Standard error of Sharpe ~ sqrt((1 + SR^2/2)/T) (Lo 2002, "The Statistics of Sharpe Ratios", Financial Analysts Journal 58(4)), so width falls with the square root of length.
- Small-sample warning: ep 025 (TAUGHT row 185 FULL, t-distribution: wider range for few observations). Percentile bootstrap intervals tend to undercover in small samples (Efron-Tibshirani ch. 13-14; Hall 1992). Spoken: "can still be too narrow ... treat a short-record range as the least uncertainty there is".

## 6. Limits
- Never worse than history: row 173 FULL. Regime change (high vs low interest rate era): general, no numbers. Fama-French scope: US stock funds 1984-2006, a statement about the cross-section.
- "Professionals add stress tests on top": stress test FULL ep 044 (TAUGHT weak-spots note: VaR and stress test FULL 7 Dec).

## 7. Questions: concepts and TAUGHT grades (CRITIC check 6)
| Question | Concepts needed | Grade |
|---|---|---|
| Checkpoint: why subtract each fund's alpha | no-skill world built by subtracting alpha (today, row 332 FULL) | FULL (today) |
| Interview: three-year record, skill or luck, limits | Sharpe on excess returns (row 125 FULL ep039); alpha after factors (row 250 FULL ep040); bootstrap (171 FULL); short-record range (today, row 336 FULL); multiple testing (153 FULL ep017, re-explained today); block bootstrap (today, 334 FULL); limits (173 FULL, re-explained today) | FULL |
| Q1 why same months for every fund | today (row 332: joint resampling keeps co-movement) | FULL (today) |
| Q2 plain bootstrap mild losing streak | volatility clustering (row 132 FULL ep013, re-explained today); block bootstrap (today, 334-335 FULL) | FULL |
| Q3 four times longer record | today (row 336) + ep 015 rule (row 145 FULL, cued in lesson) | FULL |
| Q4 older, cued: what a bootstrap can never show | row 173 FULL ep021 (cue in question; also re-explained in today's recap and limits) | FULL + cue |
Teaser: ep 065 = Sunday review of the week (slot D).

## 8. Free show-notes script
`bootstrap.py` (numpy only; all data made up and labelled). Run: `python3 bootstrap.py`. Output verified 13 Dec 2026 (numbers in sections 4 and 5).
