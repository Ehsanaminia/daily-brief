# CRITIC_REPORT: Ep 048 (Thu 10 Dec 2026, slot A, MM W6-1 Behavioural biases I)

Critic: fresh agent, did not write the script. Data: `market-news-lab/data/prices.csv`, `git fetch` 10 Dec, origin/main = df9bc48 (2026-12-09 06:57:48 UTC), local main up to date. Own recomputation: `/tmp/crit48/c.py` (reads `git show <rev>:data/prices.csv` for df9bc48 and 4110294; the writer's markets_calc.py was not used).
Spoken word count (own count, `[pause]` removed): 1,897 (limit 1,700-1,900: PASS, at the edge). Names spoken: Daniel Kahneman, Amos Tversky (2: PASS).

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Thirty-second recap of the last two lessons. Episode forty-three ... Episode forty-four ..." | Ep 045 (Disney-Pixar, DC-01, 7 Dec) is a lesson that came after 044, so "the last two lessons" is factually wrong. Ep 043 used the wording "the last main-course lesson"; ep 044 calls itself "the second main-course lesson of the day". | FIX | Replace "Thirty-second recap of the last two lessons." with "Thirty-second recap of the last two main-course lessons." |
| 2 | Newest closes Tue 8 Dec; Wed rows only an early snapshot | df9bc48 at 06:57 UTC 9 Dec; 9 Dec rows only BRENT, BTC, ETH, GOLD, DXY, EURUSD, USDJPY; no SPX/NDX/DAX/SX5E/US10Y | PASS | |
| 3 | S&P Mon "about one percent", "about seven thousand two hundred and twenty" | 7222.54, -1.02% | PASS | |
| 4 | Nasdaq 100 Mon "about one and a half percent" | -1.64% | PASS | |
| 5 | Tue "both won back part of that" | SPX +0.48, NDX +0.90 (less than Mon losses) | PASS | |
| 6 | S&P Tue "about seven thousand two hundred and sixty, about half a percent below Friday" | 7257.08; vs 7297.07 = -0.55% | PASS | |
| 7 | Europe "slipped a little on both days"; DAX and SX5E "each about half a percent below Friday" | DAX -0.45, -0.16; Tue vs Fri -0.61%. SX5E -0.21, -0.23; -0.45% | PASS | |
| 8 | Gold "edged up on both days", "about three thousand eight hundred" | +0.04, +0.32; 3797.10 (revised in df9bc48 from 3804.5) | PASS | |
| 9 | Brent Mon "almost two percent" to "about ninety"; Tue "about one percent" up | 89.89, -1.90; 90.75, +0.96 | PASS | |
| 10 | 10-year "about five percent" Mon, "no change on Tuesday" | 5.004 both days, change 0.0; said as "our file shows", not interpreted | PASS | |
| 11 | Bitcoin Tue "about forty-seven thousand six hundred", "about five percent above Friday" | 47,584.10; vs revised Fri 45,358.29 = +4.91% | PASS | |
| 12 | "Why did any of this move? I have no published source." | No cause given | PASS (check 3) | |
| 13 | "On Tuesday our file changed some of last Friday's numbers" | `git diff 4110294 0272a58`: 0272a58 at 07:49 UTC Tue 8 Dec revised 4 Dec GOLD, BTC, BRENT, ETH, DXY, NDX and 5 Dec BTC, ETH | PASS | |
| 14 | "On Sunday and Monday, in episodes thirty-nine and forty-three, I gave gold's Friday close ... about three thousand eight hundred and twenty dollars, up about five percent on the week" | Ep 039 line 17 and ep 043 line 9 say exactly this; old value 3820.10, old weekly +4.96% vs 27 Nov 3639.60 | PASS | |
| 15 | "The data now says about three thousand seven hundred and eighty, up about four percent" | 3783.30; +3.95% | PASS | |
| 16 | "For Bitcoin, I said it fell about three percent on Friday, then about fourteen percent more by early Saturday" | Ep 039 line 19: "-3%, to about fifty-one thousand", Sat "about fourteen percent below Friday"; old data -3.00%, -14.10% | PASS | |
| 17 | "down about fourteen percent, to about forty-five thousand"; Sat snapshot "about forty-three thousand, about five percent lower" | Fri 45,358.29, -14.03% vs Thu 52,760.89; Sat 43,018.34, -5.16% | PASS | |
| 18 | "Over the week to that snapshot, Bitcoin lost a little more than a quarter" | Sat 5 Dec vs Fri 27 Nov 59,866.37 = -28.14% (old -26.57%, ep 039 said "about a quarter") | PASS | |
| 19 | Unspoken revisions | Brent weekly old -4.19% / new -3.99% (ep 039 "about four percent" still right); ETH not spoken in 039/043; ep 043's "forty-four thousand" Saturday snapshot is covered by the new "forty-three thousand" line; no other ep 040-047 script repeats the old values (grep) | PASS | |
| 20 | Bias = non-random thinking error | CFA L1 "Behavioral Biases of Individuals" (systematic deviation) | PASS | |
| 21 | Loss aversion, prospect theory 1979, reference point, losses steeper | Kahneman and Tversky (1979) Econometrica 47(2): value of gains/losses vs reference point, steeper for losses | PASS | |
| 22 | Coin toss 150/100, "most people refuse", "many want a win of about twice the loss" | Tversky and Kahneman (1992) JRU 5: median lambda 2.25; mixed even-chance bets acceptable only if gain about twice the loss. 150/100 is a made-up round example | PASS | |
| 23 | "A large review of studies, published in twenty twenty-four, put the typical ratio at about two, though it varies a lot" | Brown, Imai, Vieider, Camerer (2024) JEL 62(2): 607 estimates, mean 1.955 (CI 1.82-2.10), large heterogeneity. Dated by year, so "as of" is covered | PASS | |
| 24 | Disposition effect definition, purchase price as reference point | Shefrin and Statman (1985); Odean (1998); CFA L3 | PASS | |
| 25 | Odean: "ten thousand accounts", "ended in nineteen ninety-three", "more than fifty percent more likely" sold, winners sold beat losers kept by "about three and a half percentage points" next year, December exception | Odean (1998) JF 53(5): 10,000 accounts, 1987-1993; PGR 0.148 vs PLR 0.098 (ratio 1.51); +3.41% excess return over next year; December PGR/PLR 0.85 (tax selling). 3.41 -> "about three and a half" is upward rounding to the nearest half, acceptable | PASS | |
| 26 | Check 9: Odean summarised with one cause? | Script does not claim one cause for the disposition effect beyond loss aversion as the mechanism; paper itself names prospect theory/mental accounting and rejects rebalancing and trading-cost explanations; notes record this | PASS | |
| 27 | Drivers: 1981 study, "since repeated", "most say yes"; "at most half of a room can be above the middle" | Svenson (1981) Acta Psychologica 47; majority above average in both samples; replication in Meta-Psychology. Logic correct | PASS | |
| 28 | Overconfidence definition, two forms, self-attribution, 90% ranges missed far more than 1 in 10 | CFA L1/L3 (illusion of knowledge, self-attribution, prediction overconfidence = too-narrow intervals); Lichtenstein, Fischhoff, Phillips (1982) | PASS | |
| 29 | Barber-Odean 2000: "more than sixty-six thousand", 1990s, turnover "about three quarters", "market about eighteen percent", "fifth that traded most about eleven", picks "nothing special" before costs, title | Barber and Odean (2000) JF 55(2) abstract: 66,465 households 1991-96; turnover about 75%; market 17.9%, most active quintile 11.4% net; gross returns unremarkable; cost and frequency of trading explain the poor performance | PASS | |
| 30 | "Two finance professors studied more than sixty-six thousand American households at a discount broker, in the nineteen nineties." | Check 7: three numbers in one sentence (two, sixty-six thousand, nineteen nineties) | FIX | Replace with: "Two finance professors studied more than sixty-six thousand American households at a discount broker. The data came from the nineteen nineties." (adds 1 word net: total 1,898, still within limit) |
| 31 | Men traded "about forty-five percent more, and lost more of their return to it" | Barber and Odean (2001) QJE 116(1): men trade 45% more; trading cuts net returns 2.65 vs 1.72 points a year | PASS | |
| 32 | Counter-view: Finland, thrill seekers "measured partly by speeding tickets", trade more; "some trading has good reasons, like raising cash" | Grinblatt and Keloharju (2009) JF 64(2): sensation seeking proxied by speeding convictions; overconfidence also predicts trading (script fair: "not all trading is overconfidence", "the cost evidence stands") | PASS (check 4) | |
| 33 | "These two come from feelings, and feelings are hard to correct" -> guard rails | CFA L1 lists loss aversion and overconfidence among emotional biases; emotional biases are adapted to rather than corrected | PASS | |
| 34 | Spoken formulas / worked arithmetic | None; examples round with results stated | PASS (check 7) | |
| 35 | Other sentences with numbers | Counted every sentence: all others have at most two numbers ("ninety percent ... one time in ten" = 2; "Two shares, both bought at one hundred" = 2) | PASS | |
| 36 | Language / voice | "S and P 500" read as name; "bid-ask"; "behavioural" British spelling consistent; no typos found | PASS | |
| 37 | notes.md line "Spoken only 'Kahneman later received the Nobel prize in economics'" | That sentence is not in script.txt (Nobel never spoken). Notes must match the script | FIX | In notes.md section 3, replace "Spoken only \"Kahneman later received the Nobel prize in economics\" (year not spoken)." with "Not spoken (cut in edit); kept as background only." |
| 38 | Teaser: ep 049 herding, anchoring, mental accounting | ep 049 meta/script: "Biases II: herding, anchoring and mental accounting" | PASS | |
| 39 | Rules | Ends "Educational, not financial advice."; no buy advice ("The answer can point to either one"); no personal data (interview reworded away from personal mistakes) | PASS (check 10) | |
| 40 | Check 9 statistics | No alpha/Sharpe/confidence interval spoken | PASS | |

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview: which biases do you watch for, what do you do | loss aversion; disposition effect; fresh-money question; overconfidence (two forms); decision journal; turnover; trading costs | Proposed rows 272, 274, 275, 276, 277, 278 FULL in ep 048 lesson (ideas 1-3, script verified: definition + mechanism + example each); bid-ask spread row 199 FULL ep 032, re-explained in today's idea two | PASS |
| Q1 coin toss 150/100 | loss aversion; "bet pays on average" (expected value intuition) | Row 272 FULL ep 048 (same example in idea one, "On average that bet pays you") | PASS |
| Q2 two shares at 100 -> 120 / 80 | disposition effect; reference point; fresh-money question | Rows 273, 274 FULL ep 048 (identical example in idea one) | PASS |
| Q3 why overconfident investors earn less | overconfidence; trading costs (fees, spread); Barber-Odean evidence | Rows 275, 276 FULL ep 048; row 199 FULL ep 032 + re-explained today | PASS |
| Q4 twenty round trips, spread cue | bid-ask spread; round trip | Row 199 FULL ep 032 (older than 4 eps) but one-sentence cue in the question, and re-explained in today's lesson | PASS |
| Ledger grades | Row 271 LIGHT (honest); rows 272-278 FULL: each has definition, mechanism and example in script | Verified against script lines | PASS |

## Not proven (listed, change nothing)
- "Portfolio turnover" (row 277) re-uses the word "turnover" already taught in row 202 (ep 032) as trading volume. Same word, different meaning; the script defines the new sense clearly, but a beginner could mix them. Consider a half-sentence in a later review.
- "Discount broker" is used twice without a gloss; not needed to answer any question.
- "Only in December did people sell more losers": Odean measures the share of losses realised vs gains realised (PGR/PLR 0.85), not the count of losers sold. Acceptable simplification.
- "measured partly by speeding tickets": Grinblatt-Keloharju use speeding convictions as the sensation-seeking proxy (not one part of a composite). Harmless.
- "about three and a half percentage points" for 3.41: rounding to the nearest half rounds up; "about three and a half" is within normal speech rounding.
- Row 271 (behavioural bias) could arguably be FULL; LIGHT is the safe grade and no question depends on the category label alone.
- US10Y 5.004 on both Mon and Tue (change 0.0) may be a stale value in the source feed; the script only says "our file shows no change", which is accurate.

VERDICT: FIX/FAIL (3 items)
