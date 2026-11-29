# Ep 016 notes: Review (Mon 30 Nov 2026, slot D)

Curriculum v4 slot D: review of today's lessons (013 distributions, 014 correlation/beta, 015 samples/CLT) + one week ago (no episode on Mon 23 Nov; first-week episodes 002 to 004 are covered by the STATUS.md gap queue items for today's slot D) + one month ago (none: the show started 21 Nov). Gap queue items for Mon 30 Nov slot D re-explained in Part two at FULL standard before quizzing: credit risk, mutual fund vs ETF, lenders paid before shareholders, underlying assets.

## Numbers (all from earlier episodes today; same data and scripts)
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 30 Nov 2026 ~00:20 Berlin (commit f098c9d); window daily closes 28 Nov 2025 to 27 Nov 2026.
| Spoken | Value | Where computed |
|---|---|---|
| Three November S&P days about four times the typical move | 5 Nov -4.36% (4.6 sd), 20 Nov -3.70% (3.9 sd), 23 Nov +4.73% (5.0 sd); daily sd 0.947% | ep 013 notes |
| Bell curve: "every half a century or so" | P(|z|>3.9) -> 41 years; P(|z|>4) -> 62.6 years (252 days a year) | ep 013 notes |
| 20 Nov: US stocks fell almost four percent, gold fell even more | SPX -3.70%, GOLD -4.62% | ep 014 notes |
| S&P 500 vs Nasdaq 100 correlation about 0.94 | 0.937 | ep 014 notes |
| Nasdaq 100 beta about one and a half | 1.455 | ep 014 notes |
| Four times the data halves the uncertainty | sqrt(4) = 2 | ep 015 |

## Gap segment (Part two): claims and sources
- Credit risk: risk of loss because a borrower fails to pay interest or principal in full or on time (CFA L1 Fixed Income "Credit analysis"). Higher yield/spread compensates for default risk. Round illustration "strong government about three percent, young company about seven": illustrative numbers, not data. Rising credit risk -> higher required yield -> lower price of existing bonds (CFA L1 Fixed Income; ep 003 see-saw).
- Claim priority: in liquidation, creditors (secured, then unsecured) are paid before equity holders (CFA L1 Fixed Income "Seniority ranking"; Corporate Issuers). Bakery: 100k assets, 80k loan -> bank 80k, owners 20k; 60k assets -> bank 60k, owners 0. Ignores costs of bankruptcy (simplification). Shares riskier -> higher expected return (equity risk premium; CFA L1 Equity / BKM).
- Underlying assets: the securities a fund holds; fund NAV = value of holdings minus liabilities/expenses (CFA L1 Portfolio Management / Alternative Investments; SEC Investor.gov "Net asset value"). S&P 500 has about 500 constituents (503 lines as of 2026 due to dual share classes; S&P DJI factsheet), "about five hundred". An index fund tracks its index before fees; fees cause small lag.
- Mutual fund vs ETF: US/EU open-end mutual funds price once a day at NAV after the close (forward pricing, SEC Rule 22c-1 for US funds; most UCITS funds daily dealing at a cut-off); ETFs trade intraday on exchanges at market prices (SEC Investor.gov "Mutual funds and ETFs"). Ep 004 taught this.

## Question map (only FULL concepts, re-explained here or within the last 4 episodes)
| Question | Concepts needed | Grade / where |
|---|---|---|
| Q1 bell-curve model vs fat tails | fat tails (FULL ep011, ep013; reviewed Part one) | ep013, ep016 Part one |
| Q2 lognormal for prices | lognormal (FULL ep013) | ep013 (same day) |
| Q3 correlation 0.94, risk reduction | correlation, diversification (FULL ep014; reviewed Part one) | ep014 |
| Q4 beta 0.5, market +10% | beta (FULL ep014: def incl. "a beta of a half means it tends to move about half as much"; reviewed Part one) | ep014 |
| Q5 halve uncertainty -> 4x data | square-root rule (FULL ep015; reviewed Part one) | ep015 |
| Q6 weaker borrower pays more | credit risk (FULL ep003; re-explained Part two) | ep003, ep016 |
| Q7 who is paid first, which riskier | claim priority (FULL ep002; re-explained Part two) | ep002, ep016 |
| Q8 sell at once after 11 am news | mutual fund vs ETF (FULL ep004; re-explained Part two) | ep004, ep016 |
| Interview: S&P 500 + Nasdaq 100 funds "diversified"? | underlying assets (FULL ep016 Part two), correlation, diversification, beta, correlations rise in sell-offs (FULL ep014) | ep014, ep016 |
| Teaser ep017 hypothesis tests and p-values, plus markets | STATUS.md Next episodes: Tue 1 Dec A = 017 W3 #2 | |

## TAUGHT.md updates (writer)
Underlying assets: new row FULL ep016 (def, mechanism NAV, S&P 500 fund example). Credit risk #31, claim priority #18, mutual fund #39 / ETF #40: reviewed ep016 (re-explained with example). No personal data used.

## Round 1 critic fixes (30 Nov)
5 FIX applied with the critic's text: November days 'about four times, or more' with the bell-curve frequency for the smallest; 'work against you together' (co-occurrence, not causation); bakery 'everything fetches'; mutual fund daily cut-off (many EU funds cut off around midday, later orders get the next price); interview correlation dated 'year to 27 Nov'.
