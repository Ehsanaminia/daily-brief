# Ep 009 notes: Return types, money- vs time-weighted return (Sun 29 Nov 2026, slot A)

Curriculum v4 W2 #4. Supporting source (tier 4): fund-manager `docs/curriculum.md` day 72 "Measuring performance: time- and money-weighted returns", interview question "When do time- and money-weighted returns differ?" (used, extended).

## Market data
Source: `Ehsanaminia/market-news-lab` main, `data/prices.csv`, re-fetched 29 Nov 2026 ~01:50 Berlin (last commit f098c9d "Update prices for 2026-11-28"). Rows for 20 to 27 Nov checked: no revisions vs earlier episodes (SPX 25 Nov 7182.78, US10Y 25 Nov 4.848, GOLD 26 Nov 3658.10 unchanged).
Weekend: markets closed except crypto. Last close used: Fri 27 Nov 2026 (crypto: Sat 28 Nov). No US row on Thu 26 Nov (Thanksgiving); SPX Fri change_pct 1.6 is versus Wed 25 Nov. Fri 27 Nov was a shortened US session (US exchange holiday schedule; the data row exists).

| Spoken | Data | Calc |
|---|---|---|
| S&P 500 about 7,297 | SPX 2026-11-27 7297.49 | |
| up about five and a half percent on the week | SPX 2026-11-20 6910.39 | 7297.49/6910.39-1 = +5.60% |
| Nasdaq 100 almost seven percent on the week | NDX 25028.98 -> 26726.39 | +6.78% |
| DAX about two and a half percent, about 25,440 | DAX 24802.78 -> 25441.24 | +2.57% |
| Euro Stoxx 50 about two and a half percent | SX5E 5941.95 -> 6089.20 | +2.48% |
| US 10Y about 4.94%, almost where it started | US10Y 4.912 (20 Nov) -> 4.936 (27 Nov) | +0.024 points |
| Gold about four percent, about 3,669 | GOLD 3515.40 -> 3668.50 | +4.36% |
| Brent about two percent down, about 91 | BRENT 92.57 -> 90.84 | -1.87% |
| One euro about 1.1 dollars | EURUSD 1.097213 | |
| Bitcoin Sat about 60,000, down about two percent | BTC 2026-11-28 60004.56, change_pct -2.29 | |
| Fri 20 Nov S&P fell almost four percent | SPX 2026-11-20 change_pct -3.7 | |
| Monday rose almost five percent | SPX 2026-11-23 change_pct 4.73 | |
| Bitcoin down about a third from a year ago | BTC 2025-11-28 90919.27 -> 2026-11-28 60004.56 | -34.0% |
| would have to rise about half to get back | 90919.27/60004.56-1 | +51.5% |
| This week's 5.6% repeated every week for a year: 100 -> about 1,700 | (7297.49/6910.39)^52 | 17.0x |

No reason given for any move (no published source checked); script says so.

## Lesson claims and sources
- Return = price change plus income as a share of what you put in; holding period return. CFA Program Level I, Quantitative Methods, "Rates and Returns" (holding period return = (P1 - P0 + D1)/P0). Bodie, Kane, Marcus, Investments, ch. 5.
  - Example: 100 -> 105 plus 2 dividend = (105-100+2)/100 = 7%.
- Price index vs total return index: S&P 500 headline index is a price return index; S&P Dow Jones Indices also publishes a total return version with dividends reinvested (S&P DJI index methodology, "Index Mathematics Methodology"). Total return >= price return because dividends are >= 0.
- Losses vs gains: 0.5 x 1.5 = 0.75, down 25%. To recover from -50% need +100%.
- Arithmetic vs geometric mean: arithmetic of +50% and -50% = 0%; geometric = (1.5 x 0.5)^(1/2) - 1 = -13.4% a year. Geometric <= arithmetic, gap grows with variability (CFA L1 Quant "Rates and Returns"; BKM ch. 5). Geometric mean is the appropriate measure of past compound performance (CFA L1).
- Annualizing: 1.5^(1/5) - 1 = 8.45% a year ("about eight"). Annualizing short-period returns is unreliable (CFA L1 Rates and Returns notes annualizing assumes the return repeats).
- Gross vs net: net = after fees and expenses (CFA L1 Rates and Returns, "Other major return measures": gross vs net). 8% gross - 1% fee ≈ 7% net (approximation; fees in practice deducted from assets). Real ≈ nominal - inflation: 7% - 3% ≈ 4% (approximation, Fisher relation; exact (1.07/1.03)-1 = 3.9%). Ep 6 taught real return.
- Time-weighted return (TWR): geometric linking of sub-period returns, removes effect of external cash flows. Money-weighted return (MWR) = internal rate of return of the investor's cash flows. CFA L1 Quant "Rates and Returns" (MWR vs TWR); BKM ch. 5.
  - Example: t0 invest 1,000; year 1 +20% -> 1,200; t1 add 10,000 -> 11,200; year 2 -10% -> 10,080.
  - TWR: 1.20 x 0.90 = 1.08 -> +8% total, (1.08)^(1/2)-1 = +3.92% a year ("about four").
  - MWR: solve -1000 - 10000/(1+r) + 10080/(1+r)^2 = 0 -> r = -7.72% a year ("about minus eight"). Recomputed by bisection in Python.
  - Total put in 11,000; ending 10,080.
- Manager judged on TWR because she/he does not control client flows: CFA L1 Rates and Returns ("time-weighted rate of return is preferred ... manager does not control timing of cash flows").
- GIPS (Global Investment Performance Standards, CFA Institute, 2020 edition): firms must use time-weighted returns for composites and pooled funds, and may use money-weighted returns only when the firm controls external cash flows and the portfolio has certain characteristics (e.g. closed-end, fixed life, private equity style). Source: GIPS Standards for Firms 2020 (cfainstitute.org), sections on composite and pooled fund returns. Script says "for most funds", consistent.
- Private equity judged on IRR (money-weighted): GIPS 2020 allows MWR where firm controls flows; CFA L1 Alternative Investments (IRR and multiples for private equity). Private markets weeks = curriculum W37-38.
- Link: IRR = discount rate where PV in = PV out (ep 7 taught present value and NPV; IRR is "the rate at which NPV is zero", CFA L1 Corporate Issuers / Quant).
- Ep 4 taught expense ratio; ep 6 taught real return; ep 7 present value.

## Counter-view (critic check 4)
- Some practitioners argue investors should look at their own money-weighted ("investor") returns because that is what they actually earned, and that time-weighted returns can flatter funds that attract money at peaks. Script presents both as valid for different questions ("Neither is wrong") and says MWR is the investor's real experience.

## Question map (WRITER rule: only ask what was taught)
| Question | Taught where |
|---|---|
| Interview: when do TWR and MWR differ, which to judge a manager | Ep 9 lesson paragraphs "Time-weighted return asks..." through "When is money-weighted right?..." |
| Q1 price +5% plus dividend: total return higher or lower | Ep 9: "It has two parts: the change in price, plus any income..."; "the total return is always at least as high as the price return" |
| Q2 -50% then +50%: back to start? | Ep 9: "Lose half, then gain half of what is left, and you end down a quarter." |
| Q3 money pours in before a fall: which is lower | Ep 9 example (10,000 added before the -10% year; MWR negative, TWR positive) and "if clients add a lot of money just before a fall" |
| Q4 return after inflation (older term) | Ep 6 glossary "Real return"; ep 9 also repeats "real return is roughly four" |
| Teaser: ep 10 benchmarks | STATUS.md Next episodes: B = 010 Benchmarks |

## Corrections queue
STATUS.md Open items lists corrections for "the next slot A episode (Mon-Thu)". Today is Sunday, so they stay queued for Monday's slot A (ep 013). Item 2 ("return" defined) is now taught in this episode, so it is removed from the queue.

## Round 1 critic fixes (29 Nov)
- "What to notice" reframed as start-date effect: SPX Thu 19 Nov 2026 close 7175.83 -> Fri 27 Nov 7297.49 = +1.70% ("under two percent"), vs +5.60% from Fri 20 Nov close.
- DAX (^GDAXI) is a performance (total return) index: dividends reinvested (Deutsche Börse / STOXX DAX methodology; the price version is the DAX Kursindex). S&P 500 and Euro Stoxx 50 in the data are price indexes.
- Gross/net/real example now stated as direction only (no spoken subtraction).
- MWR definition now includes the ending value (CFA L1: IRR uses ending value as a final inflow).
- Bitcoin "as of Saturday 28 Nov 2026, a year earlier" = 28 Nov 2025.
