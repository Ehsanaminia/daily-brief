# Ep 027 notes: Diversification math (Thu 3 Dec 2026, slot C)

Curriculum v5 switch-day exception: C = MM W5 #2 Diversification math (ep 020 promised it for Thursday; WRITER.md s2). Sources: CFA L1 Portfolio Management "Portfolio risk and return I" (portfolio variance, correlation, systematic vs unsystematic risk) (tier 1); BKM Investments ch. 7 (tier 2); Markowitz, H. (1952), "Portfolio Selection", Journal of Finance 7(1); Nobel prize 1990 (Markowitz, Miller, Sharpe); fund-manager docs/curriculum.md lesson 66 "Correlation and diversification", interview question "Why does diversification fail in a crisis?" (tier 4, used as interview question).

## Mechanism (notes only, not spoken)
Two-asset portfolio variance: w1²σ1² + w2²σ2² + 2w1w2ρσ1σ2. Equal weights, σ=20%: ρ=1 -> 20%; ρ=0 -> 20/√2 = 14.1% ("about fourteen"); ρ=-1 -> 0.
Equal-weight N assets, same σ, same pairwise ρ: σp² = σ²(ρ + (1-ρ)/N). σ=30%, ρ=0.3: N=1 30%; N=10 18.2% ("about eighteen"); N=30 17.1% ("about seventeen"); N=1000 16.45% ("still about sixteen"); limit √0.3·30 = 16.4%.

## Real data (News Lab prices.csv, re-fetched 3 Dec; window 1 Dec 2025 to 1 Dec 2026, Friday weekly closes, weekly log returns, vol = sd·√52)
Script: pandas pivot of prices.csv; resample('W-FRI').last(); log diff; corr; portfolio vol with annualized covariance, 50/50 weights. Weekly data chosen because of asynchronous closes (ep 018 row 135).
- Correlations: SPX-NDX 0.94 ("about nine tenths"); SPX-GOLD 0.48 ("about one half"); SPX-BRENT -0.19 ("slightly negative"); SPX-DAX 0.68 (not spoken).
- Weekly vols: SPX 15.8, NDX 23.1, DAX 17.4, GOLD 26.8, BRENT 55.0 ("above fifty"), BTC 44.9, EEM 26.9.
- 50/50 SPX+NDX: 19.2 vs average 19.4 ("almost exactly as much"). SPX+GOLD: 18.5 ("about eighteen and a half") vs 21.3 -> 2.8 less ("about three points less"). SPX+BRENT: 27.1 vs 35.4 -> 8.3 less ("about eight points less").
- Equal 1/6 SPX, DAX, EEM, GOLD, BRENT, BTC: average vol 31.1 ("about thirty-one"); mix 16.7 ("about seventeen"; "about half"); SPX alone 15.8 ("close to the S and P 500 on its own").
- One year of weekly data (~52 observations) — estimates, with wide ranges (ep 018). Not claimed as stable.

## Claims and sources
- Specific (unsystematic, diversifiable) vs market (systematic) risk; only systematic risk priced: CFA L1 PM; BKM ch. 7 and 9 (CAPM preview, not named).
- Statman, M. (1987), "How Many Stocks Make a Diversified Portfolio?", JFQA 22(3): at least 30 stocks for a borrowing investor and 40 for a lending investor; criterion = add stocks while the marginal risk reduction is worth more than the marginal cost (compared with a low-cost index fund). Script: 'at least thirty to forty', framed as 'worth its extra cost'.
- Campbell, J., Lettau, M., Malkiel, B. and Xu, Y. (2001), "Have Individual Stocks Become More Volatile?", Journal of Finance 56(1): idiosyncratic volatility rose 1962-1997; more stocks needed (about 50) for the same diversification. Script: "needed more shares than before".
- Shares down / government bonds up in recessions (flight to safety, rates fall): often but not always; CFA L1; BKM. 
- 2022: S&P 500 total return about -18%; Bloomberg US Aggregate bond index about -13%; Federal Reserve raised rates from near zero to over 4% during 2022 (Federal Reserve, FOMC statements 2022). Script: "both American shares and American government bonds lost money in the same year, because rising interest rates hurt both" — rising rates as a common cause is documented (e.g., BIS Quarterly Review Dec 2022 on stock-bond correlation; Fed). No numbers spoken.
- Correlations rise in crises: ep 014 (Longin and Solnik 2001), row 136.
- Buffett: "Diversification is protection against ignorance. It makes little sense if you know what you are doing." (Berkshire Hathaway annual meeting 1996, widely reported; also similar in 1993 Chairman's letter on concentration). Script paraphrases.
- Beta sees only market risk: ep 018 row 159 FULL.

## Questions: concepts needed (TAUGHT.md grades)
| Question | Concepts | Grade / where | Result |
|---|---|---|---|
| Q1 20% vol, ρ=+1 vs 0 | volatility (row 116 FULL; re-explained here), correlation (row 134 FULL; re-explained here), diversification math (NEW FULL here) | PASS |
| Q2 risk that stays | market/systematic vs specific risk (NEW FULL here: def, mechanism, 30%/0.3 example, Statman) | PASS |
| Q3 S&P + Nasdaq | correlation 0.94 (taught here with data) | PASS |
| Q4 correlations in sell-off | correlations rise in crises (row 136 FULL ep014; re-explained here in counter-view) | PASS |
| Interview | correlation, diversification, specific vs market risk, crisis correlations (row 136 FULL) — the term "stress test" (row 139 LIGHT) is avoided | PASS |
- Teaser: ep 028 = D review of today's lessons + ep 004 funds and ETFs (one week ago, Thu 26 Nov). Matches.

## Critic round 1 (6 FIX, verified and applied)
Half-and-half for the average return; Statman reframed (marginal cost rule, split numbers); shares-bonds mix: bonds swing less plus low correlation; 'do not all fall'; Statman note corrected; TAUGHT rows 190-192 added (critic had read the ledger before they were written). Writer also added an example (index fund: one fraud vs recession) so row 192 'only market risk earns a premium' has definition, mechanism and example in the lesson.
