# Ep 034 notes (Fri 4 Dec 2026, slot E: spaced review + Atlas card D2)

## Part one: early-E review (Ehsan 3 Dec: keep reviewing oldest lessons even if under 14 days old)
Ep 029 reviewed eps 001-003. Today: next oldest lessons, one key concept each, skipping anything D quizzed in the last 4 days (D 016, 020, 024, 028: 028 reviewed ep 004 funds/ETFs/passive; 020 Q6/Q7 discount-rate channel; so ep 004 -> expense ratio, ep 007 -> opportunity cost). Ep 005 is a review episode (skipped).
| # | Ep | Concept | TAUGHT row / grade | Source line |
|---|---|---|---|---|
| 1 | 004 (+013) | Expense ratio; fee drag = compounding in reverse; 1% over 30 years about a quarter less | row 43 FULL ep013 | ep 013: "Over thirty years, it can leave you with about a quarter less money" (1.01^-30 ≈ 0.74 on gross growth path; e.g. 7% vs 6% over 30y: 1.06^30/1.07^30 = 0.75) |
| 2 | 006 | Real return (5% with 3% inflation ≈ 2%); 3% vs 3% ≈ 0 | row 61 FULL; inflation row 60 FULL ep013 | ep 006 |
| 3 | 007 | Opportunity cost (best alternative given up; safe rate as starting point) | row 70 FULL | ep 007 |
| 4 | 008 | Mortgage amortization (interest on what you still owe; early payments mostly interest) | row 81 FULL | ep 008 |
| 5 | 009 | Losses need bigger gains (lose half, need to double; −20% needs +25%) | row 89 FULL | ep 009; 1/0.8 − 1 = 25% ("about a quarter") |
| 6 | 010 | Currency effect on a foreign investment, unhedged (dollar up = euro investor gains) | row 103 FULL | ep 010 |
At most half are full mechanism questions: items 1, 4, 6 mechanism; 2, 3, 5 quick. No REVIEW_LOG items (log empty).

## Part two: Atlas card D2 The Lego kit (atlas/ATLAS_PLAN.md layer 1; gate W2, fully taught)
- 25 blocks exactly as listed in ATLAS_PLAN.md: cash deposit, loan, zero-coupon bond, fixed coupon, floating coupon, amortisation, seniority and collateral, share, fund unit, forward, future, call, put, digital, barrier, averaging, look-back, swap, credit protection, volatility claim, embedded call or put, conversion right, tranching, securitisation, wrapper. Grouped by the writer into six families.
- Definitions: Hull, Options, Futures and Other Derivatives (forwards, futures with daily settlement, swaps fixed-for-floating, calls/puts, exotic options: binary/digital, barrier, Asian/average, lookback, credit default swaps, variance/volatility swaps); Fabozzi, Bond Markets (zero-coupon, floating-rate notes, callable/putable bonds, convertibles, amortising, seniority, secured debt, securitisation, tranching).
- Capital-protected note = zero-coupon bond + call option: Hull, ch. on "Exotic options and other nonstandard products" / principal-protected notes example. Made-up round numbers: 100 invested, 5 years; zero costs about 90 at about 2% a year (100/1.02^5 = 90.6); about 10 left for the call. Mechanism: lower rates -> zero costs more -> less left for the call -> smaller participation (Hull's principal-protected note discussion). Spoken with no rate number.
- Issuer credit risk on the note: the capital promise depends on the issuer (Lehman 2008 structured notes; BaFin/ESMA warnings on structured products). Not told as a story here.
- Seller's margin is part of the price (ATLAS_PLAN balanced framing; ESMA/BaFin on structured product costs).
- Real example: German fixed-rate home loan. § 489 Abs. 1 Nr. 2 BGB: borrower may terminate a loan with a fixed borrowing rate "in jedem Fall nach Ablauf von zehn Jahren nach dem vollständigen Empfang unter Einhaltung einer Kündigungsfrist von sechs Monaten"; no early-repayment compensation (Vorfälligkeitsentschädigung) is owed on a § 489 termination (it applies to § 490 terminations). Source: Bürgerliches Gesetzbuch § 489 (gesetze-im-internet.de), as of 4 Dec 2026. Collateral = Grundschuld registered in the land register (Grundbuch). Pricing of the option into long fixed periods: mechanism stated generally ("take it into account"), no number.
- Builds on: D1 (ep 029), ep 003 bonds, ep 004 funds, ep 008 mortgage amortization.

## TAUGHT check
- Interview (mortgage blocks + hidden option): loan, fixed coupon, amortisation (row 81, reviewed in item 4 today), collateral (defined in card), embedded call (FULL in this card: def + mechanism rates fall/rise + example § 489). Model answer uses only these.
- New TAUGHT rows: Lego kit idea (products = combinations of a few blocks) FULL (def, mechanism protected note + rate link, examples); embedded option / borrower's prepayment right FULL; zero-coupon bond (row 73) stays LIGHT→ upgrade to FULL? def + mechanism (bought below face, grows to face) + example (protected note): graded FULL in card; options (call, put) LIGHT; forward, future, swap LIGHT; exotic twists, credit protection, volatility claim, tranching, securitisation, wrapper LIGHT; seniority, collateral LIGHT.
- Teaser: Sat 5 Dec A = W5 #3 Efficient frontier (STATUS.md Next episodes).

## Critic round 1 (7 FAIL, 6 FIX): all applied with the critic's exact text. Collateral now FULL (new TAUGHT row 208). § 489 Abs. 4: right cannot be excluded by contract; early-repayment compensation comes from §§ 490, 502, not § 489. Note: if rate or term is renegotiated, the ten years run from the new agreement (§ 489 Abs. 1 Nr. 2 second sentence).
