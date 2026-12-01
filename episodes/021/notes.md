# Ep 021 notes: Monte Carlo and bootstrapping (Wed 2 Dec 2026, slot A)

Curriculum v4 W3 #5 "Monte Carlo and bootstrapping" (STATUS.md Next episodes; ep 020 teaser promised it plus the markets). Supporting source (tier 4): fund-manager `docs/curriculum.md` has no dedicated simulation lesson; day 4 ("What does 20% volatility mean in practice?") and day 107 (quant review) used for links; `docs/plan.md` scenario labs (game shows the range of outcomes) fit the "show the range" message.

## Data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 2 Dec 2026 ~00:20 Berlin (commit 42b2f05, committed 2026-12-01 11:05 UTC). Rows dated 2026-12-01 were saved at about 12:05 Berlin, before the European and US closes: treated as a midday snapshot, NOT a close. Latest full close used: Mon 30 Nov 2026 for every market (Bitcoin: 30 Nov daily value).

| Spoken | Data |
|---|---|
| S&P 500 +about six tenths of a percent to about 7,345 | SPX 30 Nov 7344.73, +0.65% vs 27 Nov 7297.49 |
| Nasdaq 100 +about one and a quarter percent | NDX 27065.43, +1.27% |
| DAX −about a quarter of a percent | DAX 25373.68, −0.27% |
| Euro Stoxx 50 almost flat | SX5E 6092.09, +0.05% |
| 10-year yield about 4.92%, almost unchanged | US10Y 4.923 vs 4.936 (−1.3 basis points) |
| Gold +about seven tenths to about 3,666 | GOLD 3665.80, +0.72% |
| Brent about 95.70 | BRENT 95.66 (+0.23%) |
| November: S&P −about 3% | 30 Oct 7580.07 → 30 Nov 7344.73 = −3.10% |
| Nasdaq 100 −almost 5% | 28384.85 → 27065.43 = −4.65% |
| DAX −almost 2% | 25818.21 → 25373.68 = −1.72% |
| Gold −about 6% | 3898.90 → 3665.80 = −5.98% |
| Brent −almost a fifth | 117.64 → 95.66 = −18.68% |
| Bitcoin −more than a fifth, near 60,000 | BTC 31 Oct 77434.75 → 30 Nov 59535.66 = −23.12% |
| Euro −about 2% to about 1.09 | EURUSD 1.1183 → 1.0933 = −2.23% |
| Tuesday midday snapshot Brent near 89, about 6.5% below Monday's close | BRENT row 2026-12-01 89.44, change_pct −6.5 (saved ~12:05 Berlin; not a close; no reason claimed) |
Not spoken: EEM +2.86% on 30 Nov; US10Y November about flat (4.929 → 4.923).

## Lesson numbers (script: scratch mc.py, numpy default_rng seed 42, 10,000 paths)
Window: SPX closes 28 Nov 2025 → 30 Nov 2026, 251 daily simple returns.
- Year return +7.24% ("about seven percent"); daily mean 0.0323%, daily SD 0.946%, annualised ×√252 = 15.0% ("about fifteen percent").
- Bootstrap (i.i.d. resampling with replacement, 251 days per path, compounded): median +7.2%; 5th percentile −16.4%; 95th percentile +36.9%; P(loss) 32.1% ("about one year in three").
- Normal Monte Carlo, same mean and SD: median +7.3%, p5 −16.2%, p95 +37.7%, P(loss) 31.7% ("almost the same").
- Worst day per simulated year (average over paths): bootstrap −3.94% ("about four percent"); normal −2.63% ("about two and a half"). Real worst day in window −4.36% (5 Nov 2026); real days beyond 3 SD: 4 vs about 0.7 expected under normal.
- Zero-mean input, same SD: P(loss) 52.8% ("about half"); p5 −23.2% ("about twenty-three percent or more").
- Ten-year client: 100,000, annual returns drawn normal(6%, 15%), 10 years: median 163,354 ("about one hundred and sixty thousand"); steady 6% = 179,085 ("hundred and eighty thousand"); P(end < 100,000) 14.9% ("about one in seven"). At 4%: P 27.0% ("about one in four"). The gap median vs steady = volatility drag (ep 011, TAUGHT row 122) plus right skew.
- More paths: Monte Carlo sampling error of an estimate shrinks with the square root of the number of paths (ep 015 square-root rule, TAUGHT row 144). Formula (notes only): SE ≈ σ/√N.
Not spoken: block bootstrap (20-day blocks) gave p5 −11.9%, median +8.1%; one small sample, so no claim made about its numbers.

## Lesson claims and sources
- Monte Carlo simulation: draw random inputs from assumed distributions, repeat many times, read the distribution of outcomes. CFA Institute, CFA Program Level I Quantitative Methods, "Simulation Methods" (Monte Carlo simulation, historical simulation, bootstrapping). Glasserman, P. (2003), Monte Carlo Methods in Financial Engineering, Springer (tier 2).
- Name: Metropolis, N. (1987), "The Beginning of the Monte Carlo Method", Los Alamos Science 15: name suggested at Los Alamos in the 1940s (Ulam, von Neumann, Metropolis), referring to the Monte Carlo casino. Script: "Scientists working on the atomic bomb project in the nineteen forties gave it that name."
- Bootstrap: Efron, B. (1979), "Bootstrap Methods: Another Look at the Jackknife", Annals of Statistics 7(1). Resampling with replacement. CFA L1 Quant (bootstrapping).
- Uses: pension funding/ALM, bank risk, path-dependent option pricing (Boyle 1977, JFE "Options: A Monte Carlo approach"; Hull, Options, Futures and Other Derivatives, Monte Carlo chapter), insurers' catastrophe models. Options and path dependence are only mentioned (not taught, not quizzed).
- CLT link: ep 015 (TAUGHT row 143). Fat tails: ep 011/013 (row 120). Volatility clustering: ep 013 (row 132).
- Counter-view: Taleb, N. N. (2007), The Black Swan (models built on past data miss unprecedented events). Plain bootstrap cannot exceed the sample's worst day (by construction). Pre-1987 worst one-day US index fall: Dow Jones −12.8% on 28 Oct 1929 (S&P DJI / Dow Jones history); 19 Oct 1987 S&P 500 −20.47% (282.70 → 224.84). Block bootstrap: Künsch, H. (1989), Annals of Statistics 17(3); stationary bootstrap Politis and Romano (1994), JASA.
- "Eighty-five percent chance of success" is an illustration of planner output, not data.
- Interview: question style from financial-planning practice (Monte Carlo "probability of success"); model answer consistent with lesson.

## Questions: concepts needed (TAUGHT.md grades)
- Q1 Monte Carlo vs bootstrap: Monte Carlo (new FULL ep021: def, mechanism, S&P example), Bootstrap (new FULL ep021).
- Q2 more paths vs wrong input: garbage in/garbage out (FULL ep021: zero-mean example), square-root rule (FULL ep015, re-cued in this lesson).
- Q3 bootstrap cannot exceed worst day: limit of bootstrap (FULL ep021: def + mechanism + 1987 example).
- Q4 volatility drag (FULL ep011; re-explained in this lesson's ten-year example).
- Interview: simulation output as a range driven by assumptions (FULL ep021), mean input least known (ep017 P value FULL, re-cued in lesson), fat tails (FULL), clustering (FULL ep013, cued in lesson).
- Teaser: ep 022 Why most backtests lie (overfitting, survivorship, look-ahead) with a real test on this year's S&P 500: matches ep 022.

## Critic round 1 (fixes applied)
- 'alpha' in recap → 'the leftover return of a regression' (check 9). 'bad years that come in clusters' → 'stormy periods, when big moves come in clusters' (ep 013: size clusters, not direction). 'one dollar nine' → 'one dollar and nine cents'. Not-proven items also tidied: success-rate example now 85 throughout; Q2 says 'double' only. Monte Carlo name: coined at Los Alamos about 1947 (post-war continuation of the bomb laboratory); script wording kept.
