# Ep 026 notes: The risk premium (Thu 3 Dec 2026, slot B)

Curriculum v5 MM W5 #1 Risk premium (STATUS.md Next episodes: "re-teach risk premium FULL; still LIGHT"). Also re-teaches credit spread (TAUGHT row 52, LIGHT) to FULL. Sources: CFA L1 Portfolio Management "Portfolio risk and return I" and Equity/Fixed Income (risk premium, credit spread) (tier 1); BKM Investments ch. 5 and 6 (tier 2); Damodaran, Investment Valuation, ch. on risk premiums (tier 2: historical, implied, survey approaches); fund-manager docs/curriculum.md W14 Risk (tier 4).

## Numbers and claims
- Illustration: safe 4%, risky expected 9% -> premium about 5 points (arithmetic; invented example; "in this example").
- S&P 500 calendar-year price returns: 2008 -38.5% ("more than a third"); 2022 -19.4% ("about a fifth"). Source: S&P Dow Jones Indices annual returns (tier 1 index provider data).
- Discount rate layers (waiting, inflation, risk): ep 007 (TAUGHT row 51; risk premium was LIGHT there). Price = PV of expected cash (row 72/22 FULL).
- Mechanism higher required premium -> higher discount rate -> lower price today -> higher expected return from new price: CFA L1 Equity valuation; BKM ch. 5; Campbell and Shiller (1988) return/price relation (tier 2).
- US10Y: 1 Dec 2025 4.096% ("about four point one percent a year ago"); 1 Dec 2026 5.054% ("about five point zero five") — News Lab prices.csv. No reason given for the rise ("We do not know why yields rose this year").
- "Higher safe rates push share prices down, all else equal": ep 020 discount-rate channel (row 169 FULL); said with "if the premium stays the same, and nothing else changes".
- Credit spread definition: yield on a corporate bond minus yield on a government bond of the same maturity (CFA L1 Fixed Income, "Yield and yield spread measures"). Illustration 4% vs 5.5% = 1.5 points = 150 bp.
- Real example: ICE BofA US Corporate Index option-adjusted spread (FRED series BAMLC0A0CM): roughly 0.9 to 1.0 percentage point in early 2007; peaked around 6 percentage points in December 2008; narrowed through 2009. Script: "about one percentage point" and "around six percentage points". Spread compensates mainly for default risk (also liquidity; not spoken).
- Mehra, R. and Prescott, E. (1985), "The Equity Premium: A Puzzle", Journal of Monetary Economics 15(2): US 1889-1978, average real return on S&P composite about 6.98%, on short-term relatively riskless security about 0.80%, premium about 6.18%. Script: "about seven percent ... less than one percent ... about six percentage points". Puzzle = too large for standard consumption-based models with plausible risk aversion.
- Fama, E. and French, K. (2002), "The Equity Premium", Journal of Finance 57(2): estimates from dividend and earnings growth for 1951-2000 far below the realized premium; high realized return largely an unexpected capital gain from a fall in discount rates -> "partly a windfall: prices rose faster than profits".
- Surveys: e.g., Graham and Harvey CFO surveys; Fernandez et al. surveys of professors and analysts (tier 2 academic). Said generically.
- Premium over bills usually larger than over long bonds (term premium): Dimson, Marsh and Staunton, Triumph of the Optimists (2002) and UBS/Global Investment Returns Yearbook (tier 2). 
- Dimson, Marsh, Staunton: world data from 1900 including markets with total losses (Russia 1917; also China 1949); world premium positive but below the US. Script makes no number claim.
- Expected premium is measured on excess returns over a safe rate (CRITIC check 9: stated as "over a safe asset"; which safe rate is a "what a pro checks" point).

## Questions: concepts needed (TAUGHT.md grades)
| Question | Concepts | Grade / where | Result |
|---|---|---|---|
| Q1 define risk premium | risk premium (row 71 LIGHT -> FULL here: def, mechanism through price, example 4% vs 9% and Mehra-Prescott) | PASS |
| Q2 bigger ERP demanded | risk premium mechanism (FULL here), discount rate (row 68 FULL ep007, re-explained here) | PASS |
| Q3 credit spread widens | credit spread (row 52 LIGHT -> FULL here: def, mechanism, 150 bp example, 2007-2008 real example), see-saw (row 32 FULL; re-explained here) | PASS |
| Q4 safe rate rises | safe rate as yardstick (row 63 FULL ep006; one-sentence cue in the question), risk premium (FULL here) | PASS |
| Interview | ERP def, mechanism, three estimation methods, which safe rate — all taught here | PASS |
- Teaser: ep 027 W5 #2 Diversification math (STATUS.md). Matches.

## Critic round 1 (6 FIX + 5 FAIL, verified and applied with the critic's text)
Numbers per sentence (intro, 9 vs 4, spread example, Mehra-Prescott, pension line); 'prices risen faster than profits'; ten-year yield named as the safe rate for long-lived assets (check 9); credit spread = expected default part + true risk premium + liquidity (Elton, Gruber, Agrawal and Mann 2001, JF 56(1)); 'investment grade' explained as the safest group; Fama-French 2002 'mostly a windfall', cause: smaller premium demanded (lower discount rates); Q3 answer holds government rates steady. 'Investment grade' stays MENTIONED (credit ratings not yet taught).
