# Ep 011 notes: Mean, standard deviation, volatility (Sun 29 Nov 2026, slot C)

Curriculum v4 W2 #6. Supporting source (tier 4): fund-manager `docs/curriculum.md` day 4 "Return, volatility and compounding", interview question "What does 20% volatility mean in practice?" (used).

## Market data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 29 Nov 2026 ~01:50 Berlin (commit f098c9d).
Window: daily closes Fri 28 Nov 2025 to Fri 27 Nov 2026 inclusive ("past year, Friday to Friday"). Daily simple returns from consecutive available closes (holiday gaps included as one return). Sample standard deviation (n-1). Annualized: x sqrt(252) for exchange-traded assets; x sqrt(365) for BTC (trades every day). Script: computed with Python `statistics.stdev`; script in the writer's scratchpad (calc2.py), re-run by the critic.

| Asset | Returns (n) | Mean daily | SD daily | Annualized | Spoken |
|---|---|---|---|---|---|
| SPX | 250 | +0.030% | 0.947% | 15.0% | "about fifteen percent", "about three hundredths of a percent", "about one percent" typical day |
| NDX | 250 | +0.031% | 1.470% | 23.3% | "about twenty-three" |
| DAX | 252 | +0.031% | 1.054% | 16.7% | "sixteen to seventeen" |
| SX5E | 249 | +0.034% | 1.034% | 16.4% | "sixteen to seventeen" |
| GOLD | 251 | -0.042% | 1.830% | 29.1% | "about twenty-nine"; daily "a bit under two percent" |
| BRENT | 251 | +0.210% | 3.587% | 56.9% | "about fifty-seven" |
| BTC | 364 | -0.081% | 2.326% | 44.4% (sqrt 365) | "about forty-four, counting every day" |
| EURUSD | 258 | -0.021% | 0.349% | 5.5% | "about five and a half" |

- "Swings about thirty times bigger than the daily average": 0.947 / 0.030 = 31.6.
- "Brent swings almost four times as much as the S&P 500": 56.9 / 15.0 = 3.8.
- Gold worst day: 30 Jan 2026, -10.78% (prices.csv change_pct; recomputed from closes). (-10.78 - (-0.04)) / 1.83 = -5.9 SD, "about six typical moves".
- "This week S&P 500 rose five and a half percent": Fri 20 -> Fri 27 Nov, 6910.39 -> 7297.49 = +5.60% (ep 9).
- Share of S&P days within 1 SD of mean: 77% (normal: 68%), beyond 2 SD: 4.4% (normal 4.6%); largest moves -4.6 SD and +5.0 SD. Not spoken; supports "fat tails" (gold example used instead).
- "Two hundred and fifty percent a year, one for each trading day": illustrative wrong answer (250 trading days in the window x 1%).

## Lesson claims and sources
- Mean (arithmetic average), standard deviation (square root of the average squared deviation from the mean; sample version divides by n-1), variance. CFA Program Level I Quantitative Methods, "Organizing, Visualizing and Describing Data"; BKM Investments ch. 5.
  - Formula (notes only): s = sqrt( sum (r_i - mean)^2 / (n-1) ).
- Volatility = standard deviation of returns, usually annualized. Hull, Options, Futures and Other Derivatives (volatility chapter); CFA L1.
- Square-root-of-time scaling: annual vol ≈ daily vol x sqrt(252) ≈ x 15.9 ("roughly sixteen"), assumes independent returns with constant variance (Hull, Risk Management and Financial Institutions, ch. on volatility; FRM Part I). Quadruple time -> sqrt(4) = 2x vol. Formula in notes only.
- Bell curve (normal distribution): about 68% within 1 SD, about 95% within 2 SD (95.4%). CFA L1 Quant (normal distribution). Example: mean 7%, vol 20% -> 1 SD range -13% to +27%; 2 SD range -33% to +47%; -30% lies inside 2 SD. Assumption of normal yearly returns stated in script ("If returns follow the familiar bell-shaped curve").
- Fat tails (leptokurtosis): real return distributions have more extreme observations than the normal. CFA L1 Quant (kurtosis); Hull RMFI; Mandelbrot (1963). Next lesson W2 #7 distributions.
- Volatility treats upside and downside equally; downside measures (semi-deviation, Sortino ratio) come later (W5 #5). CFA L1 Quant (target semideviation).
- Counter-view: Warren Buffett, Berkshire Hathaway 2014 shareholder letter: "volatility is far from synonymous with risk"; risk for a long-term holder is loss of purchasing power / permanent loss. Howard Marks (Oaktree memos) makes a similar argument (risk = permanent loss). Script paraphrases Buffett ("far from the same thing as risk").
- Volatility drag: geometric mean ≈ arithmetic mean - variance/2 (approximation; CFA L1 Quant "Rates and Returns"; BKM ch. 5). Same average, higher volatility -> lower compound return. Ep 9 taught the -50%/+50% example and arithmetic vs geometric.
- Tracking error = standard deviation of active returns (portfolio minus benchmark). CFA L1 Portfolio Management / L3; Grinold and Kahn. Ep 10 introduced the term in words.
- Position sizing by volatility / risk parity idea ("hold less of the more volatile asset to balance risk"): described as what "many managers" do; Ang, Asset Management (risk parity chapter); full lesson W52.
- Sharpe ratio = excess return per unit of volatility (W5 #5); value at risk (W5 #8): mentioned as coming later, not taught or quizzed.
- Ep 4 taught "volatility" in words; ep 6 taught basis point.

## Question map
| Question | Taught where |
|---|---|
| Interview: what does 20% volatility mean in practice | Ep 11 paragraphs "So what does a volatility number mean in practice?" and the warnings (fat tails, Buffett) |
| Q1 gold vs S&P 500: which swung more | Ep 11 data paragraph: S&P "about fifteen", gold "about twenty-nine" |
| Q2 does volatility grow in a straight line with time | Ep 11: "Up days and down days partly cancel... grows with the square root of time" |
| Q3 same average return, more volatile fund: which ends with more | Ep 11 volatility drag paragraph; ep 9 arithmetic vs geometric |
| Q4 a fund's yearly fee as a percentage (older term): expense ratio | Ep 4 (glossary "Expense ratio"; ep 4 lesson) and ep 9 gross vs net paragraph |
| Teaser: ep 12 review | STATUS.md Next episodes: D = 012 Review |

## Round 1 critic fixes (29 Nov)
Spoken rule of thumb instead of formula ("about one percent a day adds up to about sixteen percent a year"); "average return" instead of undefined "expected return"; "fair value" replaced; volatility drag stated as "usually" (geometric ≈ arithmetic - variance/2 is an approximation); Sharpe ratio described as excess return over a safe rate per unit of volatility (Sharpe 1966; CFA L1). Quiz Q4 changed from basis point to expense ratio (basis point was only used inside a calculation in ep 6).
