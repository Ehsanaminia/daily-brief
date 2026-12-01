# Ep 024 notes: Review (Wed 2 Dec 2026, slot D)

Curriculum v4 slot D review (STATUS.md Next episodes: "D = 024 Review"). Reviews eps 021-023 plus spaced refreshers: confidence interval (ep 015, Mon 30 Nov) and credit risk (ep 003, Wed 25 Nov = lesson of one week ago; re-explained in ep 016). Gap queue is empty (STATUS.md). Supporting source (tier 4): fund-manager `docs/curriculum.md` day 75 ("What makes a backtest misleading?") and day 107 (quant review); used for the interview framing.

## Numbers (all repeated from eps 021-023; see their notes.md)
- S&P 500 test: with last year's average about one year in three lost money (bootstrap P(loss) 32.1%, normal 31.7%); with zero average about half (52.8%). Ep 021 notes.
- Seven-day rule: best in first half-year (+12.9% vs +11.1%), worse than the index in the second (−9.7% vs −3.5%). Ep 022 notes.
- 4% → 5% = one percentage point = 100 bp = 25% relative rise (arithmetic; ep 023).
- Headline 1: 5% → 5.5% = 50 bp = 10% relative (arithmetic; illustrative headline, not a real one).
- Q5: 3.5% → 3.75% = 25 bp (arithmetic).
- Credit risk example: government about 3%, weaker company about 7% (same illustration as ep 016 Fixing gaps); gap about 400 bp (arithmetic). The gap is a credit spread (TAUGHT row: credit spread LIGHT); spoken only as "the gap", not named or quizzed.
- Sales-pitch claims (12% a year backtest, 90% chance of beating cash) are invented illustrations, said as "a claim you could meet".

## Claims and sources
- Monte Carlo, bootstrap, garbage in: ep 021 (CFA L1 Quant, Simulation Methods; Efron 1979).
- Overfitting, survivorship, look-ahead, point-in-time: ep 022 (CFA backtesting pitfalls; Bailey et al. 2014).
- Percent vs pp vs bp, points depend on level, log scale, chart checks: ep 023 (Huff 1954; Cairo 2019).
- Confidence interval vs simulation (predictive) range: a confidence interval quantifies uncertainty about a parameter (e.g., the true mean); a simulation shows the distribution of outcomes given assumed parameters; parameter uncertainty widens the honest outcome range (CFA L1 Quant: confidence intervals, simulation; standard statistics, e.g., parameter vs predictive uncertainty). Definition wording as ep 015 (TAUGHT row 145).
- Credit risk: ep 003 / ep 016 (TAUGHT row 31 FULL). Spread widening lowers existing bond prices: see-saw (row 32 FULL, re-explained ep 023).
- Fat tails smoothed by a bell curve over single days, similar yearly ranges (CLT): ep 021.

## Questions: concepts needed (TAUGHT.md grades)
| Question | Concepts | Grade / where |
|---|---|---|
| Q1 bell curve hides bad days | Monte Carlo, bootstrap (FULL ep021), fat tails (FULL ep011/013; in ep021 lesson) | PASS |
| Q2 calm-year bootstrap | bootstrap limit, garbage in (FULL ep021; reviewed here) | PASS |
| Q3 200 versions | overfitting (FULL ep022), out of sample (FULL ep019 row 166; ep022) | PASS |
| Q4 revised data | look-ahead bias, point-in-time data (FULL ep022; reviewed here) | PASS |
| Q5 3.5 → 3.75 | basis point (FULL ep023) | PASS |
| Q6 forty-year chart | log scale (FULL ep023: def, mechanism, 1987 example) | PASS |
| Q7 weaker company pays more | credit risk (FULL ep003/016; re-explained in Part two) | PASS |
| Q8 CI vs simulation range | confidence interval (FULL ep015; re-explained in Part two), simulation range (FULL ep021); the distinction is taught in Part two | PASS |
| Interview | overfitting, out of sample, survivorship, look-ahead, costs (ep022), simulation inputs and range (ep021), percent vs bp, axis, log scale (ep023) | PASS |
- Teaser: ep 025 Thu 3 Dec slot A = W3 #8 "Review on one page" plus markets; later that day W5 #1 Risk premium (STATUS.md Next episodes). Matches.

## Critic round 1 (4 FIX, applied)
Numbers per sentence (4% → 5%); fat tails re-explained before Q1; out of sample re-explained before Q3 (slot D rule); 'the past year's average'. Critic noted ep 015's three-year confidence range used the normal multiplier with 3 observations (check 9): queued in STATUS.md Gap queue as a correction.
