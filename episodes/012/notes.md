# Ep 012 notes: Review of eps 9 to 11 (Sun 29 Nov 2026, slot D)

Slot D format (CURRICULUM.md): quiz on today + 1 week ago + 1 month ago, one interview question, the day's links. The course started 21 Nov 2026, so "1 month ago" does not exist yet; the oldest material (ep 1) is used instead. "Last week" = eps 2 to 4 (Tue 24 to Thu 26 Nov).
Supporting source (tier 4): fund-manager `docs/curriculum.md` days 4, 72, 73 (return, volatility, performance measurement); interview question here is the writer's own synthesis.

## Market data (same source and window as ep 10 and ep 11)
`Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 29 Nov 2026 ~01:50 Berlin (commit f098c9d). Past year = Fri 28 Nov 2025 to Fri 27 Nov 2026.

| Spoken | Data | Calc |
|---|---|---|
| S&P 500 price rose about six and a half percent in dollars | SPX 6849.09 -> 7297.49 | +6.55% |
| Benchmark in euros about twelve and a half percent | EURUSD 1.159985 -> 1.097213 | (7297.49/6849.09)(1.159985/1.097213)-1 = +12.64% |
| S&P 500 volatility about fifteen percent | daily SD 0.947% x sqrt(252) | 15.0% (ep 11 notes) |
| Brent fifty-seven vs S&P fifteen (Q3) | Brent daily SD 3.587% x sqrt(252) | 56.9% (ep 11 notes) |
| S&P rose much more in euros than in dollars | as above | 12.6% vs 6.5% |

## Claims
- Chain "what did it earn, compared to what, how much risk": synthesis of CFA L1 Rates and Returns, CFA L3 Performance Evaluation (benchmark, risk adjustment), BKM ch. 24.
- Total vs price return, gross vs net, annualizing, TWR vs MWR: ep 9 notes.
- Benchmark same basis (total return, currency, dates), active return, currency mechanism, tracking error, taking more risk than the benchmark: ep 10 and ep 11 notes.
- Volatility drag: ep 9 and ep 11 notes.
- Rising rates -> existing bond prices fall (ep 3 see-saw); a bond fund can have a negative return in a year of rising rates with no defaults: e.g. Bloomberg US Aggregate Bond Index total return -13.0% in 2022 (not spoken; mechanism only). Source: Bloomberg index data as widely reported; mechanism from CFA L1 Fixed Income (price-yield relation).
- Index fund lands just below its benchmark by about its fee; active return ≈ minus the fee: CFA L1 Portfolio Management (passive management, tracking difference); BKM ch. 4 (index funds). "very close" and "roughly" used; also tracking difference can include other costs.
- Euro investor in an unhedged US fund carries currency risk; it helped this year, can hurt another year: CFA L1 Economics / L3 currency management.
- Past numbers don't tell the future: general principle; EU UCITS KIID/KID required warning that past performance is not a reliable guide to future performance (UCITS Commission Regulation 583/2010, Art. 15/18; ESMA). Script says it as a teaching point only.

## Question map
| Question | Taught where |
|---|---|
| Q1 price-only 6% plus income: total higher or lower | Ep 9: total return = price change plus income; "total return is always at least as high as the price return" |
| Q2 tech fund vs S&P 500 in a tech-led week: better or worse | Ep 10: Nasdaq 100 example, "A wrong benchmark turns market moves into fake skill" |
| Q3 15% vs 57% volatility: which has the wider range of normal outcomes | Ep 11: volatility = typical distance from average; "about two-thirds of years land within twenty points"; Brent ~57, S&P ~15 |
| Q4 rates up: existing bond prices, why | Ep 3 line 33 and 47: see-saw; new bonds pay more so the old bond is worth less (ep 3 example "new bonds pay only forty dollars... your bond, which pays fifty, is now a nicer deal" and the reverse) |
| Q5 strong government vs weaker company: who pays a higher rate, why | Ep 3 line 27: "A weaker company pays a higher rate... A higher rate is the price of higher risk"; credit risk defined ep 3 |
| Q6 mutual fund vs ETF trading | Ep 4 line 27: mutual fund "calculated once a day, after the markets close"; ETF "trades on the stock exchange all day" |
| Q7 company closes: lenders or shareholders first | Ep 2 line 31 and 67: "Shareholders are paid last, and that is why stocks are riskier" |
| Q8 asset allocation (ep 1) | Ep 1 line 23: "That decision is called asset allocation" |
| Interview: client's fund returned 12%, good? | Ep 9 (measure, TWR vs MWR), ep 10 (benchmark, currency, same basis), ep 11 (volatility, risk) |
| Teaser: ep 13 distributions (normal, lognormal, binomial, fat tails) | CURRICULUM.md W2 #7; STATUS.md "Then W2 #7 distributions" |
