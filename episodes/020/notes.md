# Ep 020 notes: Review: luck, measurement and cause, plus rates and IRR (Tue 1 Dec 2026, slot D)

Curriculum v4 slot D review (WRITER.md section 2, v4 box): review of today's lessons (eps 017 to 019) + Gap queue items for Tue 1 Dec slot D (STATUS.md). Supporting source (tier 4): fund-manager `docs/curriculum.md` day 107 (testing skill), day 63 ("Your fund beat the market. Was it skill?"), day 72 (TWR vs MWR, used in ep 009) and day 22 (cost of capital, for the rates-to-valuation link).

## Market data
None spoken beyond "The markets were in episode seventeen". Data status as ep 017 notes (prices.csv commit f098c9d, no rows after 28 Nov).

## Part one (review links)
All concepts from eps 017 (null hypothesis, signal vs noise, multiple testing, tracking error, survivorship, extra risk is not skill), 018 (regression, alpha as leftover return, beta, R squared, range, window), 019 (levels vs changes, common cause, reverse causation, data mining). No new facts. "A lead of a few percent a year over three years can easily come from luck" with "a typical tracking error for an active fund": ep 017 example (2% a year, TE 5% needs about 25 years for t ≈ 2; over 3 years t = 2/5 x sqrt(3) = 0.69, two-sided p ≈ 0.49).

## Part two, gap item 1: rates -> company profits and share prices
- Interest bill: 100 million debt, rate 4% -> 6%: interest 4 m -> 6 m, +2 m a year, lower pre-tax profit by the same amount (illustration; ignores tax shield). Floating-rate / short-term debt resets sooner. CFA L1 Corporate Issuers (cost of debt, leverage); CFA L1 Economics (monetary policy transmission: higher rates raise firms' borrowing costs). ECB "Transmission mechanism of monetary policy" (ecb.europa.eu): higher rates raise firms' financing costs and reduce asset prices.
- Discount-rate channel: share value = present value of expected future cash flows (ep 007, ep 008 Gordon growth; CFA L1 Equity valuation). 100 in 10 years: at 5% = 61.39 ("about sixty"); at 7% = 50.83 ("about fifty"). Formula 100/(1+r)^10 in notes only.
- Long-duration (far-future profit) equities more rate-sensitive: CFA L2 Equity (growth vs value sensitivity); Dechow, Sloan and Soliman (2004), "Implied Equity Duration", Review of Accounting Studies 9; Damodaran. Script: "usually hit hardest" (with "Other things equal").
- Stocks and bonds can fall together when rates rise: 2022 example not spoken; mechanism stated (bond see-saw ep 003 + two channels). Caveat sentence: rates often rise with a strong economy; strong sales can outweigh costs (CFA L1 Economics business cycle). No market move explained by it.

## Part two, gap item 2: IRR vs time-weighted and GIPS
- Ep 009 example reused: 1,000; +20%; add 10,000; -10%. TWR: (1.2 x 0.9)^(1/2) - 1 = +3.92% a year ("about plus four"). MWR/IRR: solve 1000(1+r)^2 + 10000(1+r) = 10080 -> r = -7.7% ("about minus eight"). Ep 009 notes.
- IRR definition: the discount rate that makes the present value of all contributions equal to the present value of withdrawals plus ending value; equivalently the single constant rate that, applied to each flow from its date, compounds to the ending value. CFA L1 Quant "Rates and Returns" (money-weighted return = IRR); script wording "the one steady yearly rate that, applied to every euro you put in and took out, at the moments you did, would leave you exactly where you ended".
- GIPS (CFA Institute, GIPS 2020 standards): firms must use time-weighted returns for composites/pooled funds in general; money-weighted returns (IRR) are permitted/required when the firm controls external cash flows and the portfolio has closed-end, fixed-life characteristics, typical of private equity. Source: CFA Institute, GIPS Standards for Firms (2020), section 2 (calculation methodology): time-weighted returns required, except that money-weighted returns may be used when the firm controls external cash flows and the portfolio has closed-end, fixed-life or fixed-commitment characteristics, or is illiquid; CFA L1 Quant 'Rates and Returns' (MWR appropriate when the manager controls timing). Script: "For normal funds, like mutual funds, GIPS uses the time-weighted return"; "private equity funds are judged on the I R R".

- Private equity defined in script: funds buying whole unlisted companies, typically ~10-year fund life (CFA L1 Alternative Investments). GIPS 2020 permits (does not require) MWR for such portfolios.
- Interest is tax-deductible: script says "a euro less profit before tax". Demand channel: ECB transmission mechanism page.

## Part two, plan update (corrects earlier promises)
From SCHEDULE.csv (estimate) and CURRICULUM: diversification math W5 #2 = Thu 3 Dec ("on Thursday"); duration W17 #4 = Wed 3 Feb 2027 ("early February"); inflation-linked bonds W20 #8 = Sat 20 Feb 2027 ("late February"); active vs passive / equity portfolios W26 = 17 to 22 Mar 2027 ("in March"); ep 004 had said "week nine" (STATUS Open items). Script: "planned dates, and they may shift a little".

## Question map (only FULL concepts; TAUGHT.md grades)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Q1 small P value | P value (FULL ep017, same day) | ep017 |
| Q2 three years weak evidence | signal vs noise, small sample (FULL ep017, ep015), multiple testing (FULL ep017) | ep017, reviewed ep020 Part one |
| Q3 slope and leftover return | beta as slope, intercept/alpha (FULL ep018) | ep018 |
| Q4 R squared 10% | R squared, range of beta (FULL ep018) | ep018 |
| Q5 two trends | spurious correlation of levels (FULL ep019) | ep019 |
| Q6 young vs mature company when rates rise | discount-rate channel (FULL ep020 Part two: def, mechanism, 100 in 10 years example); present value (FULL ep007, NPV reviewed ep013) | ep020 |
| Q7 two channels | interest bill + discount rate (FULL ep020: both channels with examples) | ep020 |
| Q8 PE on IRR | IRR (FULL ep020: def, mechanism, ep 009 example), time-weighted (FULL ep009, re-explained ep020), GIPS (FULL ep020: def, why TWR, why IRR for PE) | ep020 |
| Interview: backtest 9 of 10 years + indicator | multiple testing / data mining (FULL ep017, ep019), out of sample (FULL ep019), regression/beta/alpha/range (FULL ep018), benchmark (FULL ep010, reviewed ep017), levels vs changes, common cause, mechanism (FULL ep019) | eps 017 to 019 |

## TAUGHT.md updates
Upgraded to FULL: IRR (LIGHT ep009 -> FULL ep020); GIPS and why TWR for normal funds / IRR for private equity (LIGHT ep009 -> FULL ep020); private equity manager controls timing (LIGHT -> FULL ep020 as part of GIPS reasoning). New FULL: rates hit share prices through two direct channels (plus the slower demand channel, LIGHT) (interest bill; discount rate, far-future profits hit hardest). LIGHT: duration (gloss only, still to be taught W17).
