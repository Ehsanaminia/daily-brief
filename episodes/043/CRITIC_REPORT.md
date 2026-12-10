# CRITIC REPORT, ep 043 (Market efficiency), checked Mon 7 Dec 2026

Critic: fresh agent, did not write the script. Inputs: script.txt, notes.md, meta.json, News Lab prices.csv (git fetch: no commits after 4110294, Sat 5 Dec 03:44 UTC; local main = origin/main), TAUGHT.md, SOURCES.md, eps 039, 040, 042, 044.

**Overall verdict: FIX (build blocked).** 1 FAIL for numbers per sentence (check 7), 1 FAIL for check 6 (out of sample and backtest recalled without a cue), and 6 FIX items. Market numbers all PASS.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "S and P 500 fell about one and a half percent, to about seven thousand three hundred" | Own script: 2026-12-04 SPX 7297.07, change vs 12-03 −1.47% (row replaced with final close in commit 4110294, after the US close) | PASS | — |
| 2 | "Over the week, it ended almost where it started" | 7297.49 (27 Nov) → 7297.07 = −0.006% | PASS | — |
| 3 | "Gold … about three thousand eight hundred and twenty dollars, up about five percent on the week" | 3639.60 → 3820.10 = +4.96% | PASS | — |
| 4 | "ten-year … about five point oh two percent" | US10Y 5.022 | PASS | — |
| 5 | "Bitcoin … snapshot from early Saturday: about forty-four thousand dollars" | 2026-12-05 BTC 43,962.12, saved 03:44 UTC; labelled snapshot and dated | PASS | — |
| 6 | "no new rows since early Saturday morning"; "you heard them in full yesterday" | git log/fetch; ep 039 (Sun 6 Dec) gave these closes | PASS | — |
| 7 | Causes: "I have no published source"; "I cannot name a reason" | Check 3: no cause given | PASS | — |
| 8 | Efficient market definition; weak/semi-strong/strong forms, Fama 1970 | Fama (1970) J. Finance 25(2); CFA L1 Market Efficiency | PASS | — |
| 9 | "Shares that rose most over the last year tended to keep rising for a few more months, and the biggest losers tended to keep falling." | Jegadeesh and Titman (1993) Table I: the loser (Sell) portfolio's raw returns are **positive** (e.g. J=6/K=6 about 0.79% a month; J=12/K=3 about 0.60%). Momentum is *relative*: losers keep doing worse than winners, not keep falling. This is a simplification that becomes wrong (check 1). | FIX | Replace with: "Shares that rose most over the last year tended to keep doing better than other shares for a few more months, and the biggest losers tended to keep doing worse than other shares." |
| 10 | "First, after the end of the period each study looked at, the patterns earned about a quarter less. That points to some luck in the original studies, the danger of testing many ideas." | McLean and Pontiff (2016): 26% lower out of sample (CFA digest, June 2016). Number PASS. Uses the out-of-sample idea, which is what the later line "has it survived out of sample" and the interview answer rely on, but never links the term (see check 6 row I). | FIX | Replace with: "First, after the end of the period each study looked at, the patterns earned about a quarter less. That later period is new data the study never used, what episode twenty-two called out of sample. A drop there points to some luck in the original studies, the danger of testing many ideas." |
| 11 | "Second, after the study was published, the patterns earned more than half less than before. That points to mistakes: once investors read about a bargain, they trade it away." | McLean and Pontiff (2016): 58% lower **than in-sample**. The paper puts only the **extra** fall beyond the out-of-sample drop (about 32 points) down to publication-informed trading on mispricing; part of the 58% is the same statistical bias as the 26%. "than before" is ambiguous, and giving the whole drop one cause breaks check 9 (single cause when the paper gives several). | FIX | Replace with: "Second, after the study was published, the patterns earned more than half less than in the original studies. Luck explains only part of that drop. The researchers read the extra fall after publication as mistakes being corrected: once investors read about a bargain, they trade it away." |
| 12 | "But the patterns did not vanish completely. So the honest answer is: some of each." | Paper: predictability not fully gone (0.264% a month after publication vs 0.582% in sample) | PASS | — |
| 13 | Nobel 2013 shared by Fama, Shiller "together with a third economist" | nobelprize.org: Fama, Hansen, Shiller, 2013 | PASS | — |
| 14 | Hidden-risk vs behavioural explanation (Fama-French distress; Shiller) | Fama-French 1993/1996; Shiller 2000; fair to both sides (check 4) | PASS | — |
| 15 | "Third, after fees and trading costs, the average active fund must fall behind a cheap index fund." | Sharpe (1991) is about the **average actively managed dollar** across *all* active investors, not the average fund. Funds can beat other active investors (e.g. retail), and Pedersen (2018, FAJ 74(1), "Sharpening the Arithmetic of Active Management") shows passive investors must trade too, so "must" is too strong. That is the strongest counter-view to this point (check 4), and "must" is unfair to it. | FIX | Replace with: "Third, after fees and trading costs, active investors as a group should fall behind a cheap index fund, and so the typical active fund usually does." |
| 16 | "As of the thirtieth of June, twenty twenty-six, about nine in ten actively managed large American share funds fell behind the S and P 500 over the last fifteen years." | SPIVA U.S. Mid-Year 2026 Report 1a: 15y 90.49% (number PASS). But the sentence has a date, a ratio and a period: more than two numbers in one sentence (check 7). | FAIL | Replace with: "The newest one is as of the thirtieth of June, twenty twenty-six. Over the last fifteen years, about nine in ten actively managed large American share funds fell behind the S and P 500." |
| 17 | "Over twenty years, the share was a little higher." "about one fund in three that existed twenty years ago still exists" | SPIVA Mid-Year 2026: 20y 92.61%; Report 2: 36.52% of 690 large-cap funds survived | PASS | — |
| 18 | "S and P Dow Jones Indices publishes a scorecard twice a year"; "counts the funds that closed" | SPIVA methodology (year-end and mid-year; survivorship-bias-free) | PASS | — |
| 19 | Grossman-Stiglitz puzzle (1980) | AER 70(3) 393-408: costly information means prices cannot be fully efficient | PASS | — |
| 20 | Quiz Q1 answer: "It moves almost at once, when the news comes out." | The question puts the news **before the market opens**. The main price cannot move in regular trading until the open (only thin pre-market trading). The answer slightly contradicts the question it answers. | FIX | Replace with: "It moves almost at once: in early trading, or at the latest when the market opens. By noon, the good news is already in the price, so buying then gives you no easy gain." |
| 21 | Quiz Q2: "A pattern earned extra returns in a study. After the study was published, the extra return shrank by about half. Does that point more to a reward for risk, or to a mistake, and why?" | As set, the lesson itself (McLean-Pontiff) says part of a drop can be luck, so "luck" is a defensible third answer and "mistake" is not cleanly implied. The question must rule out luck. | FIX | Question: "Question two. A pattern earned extra returns in a study, and kept earning them in the years after the study period. Then the study was published, and the extra return shrank by about half. Does that point more to a reward for risk, or to a mistake, and why?" Answer: "More to a mistake. It held up in new data, so luck is a weak explanation. Publishing doesn't remove a risk, so a reward for risk should survive. A mistake shrinks once investors read about it and trade it away." |
| 22 | Quiz Q3: "Why must the average active fund fall behind a cheap index fund after costs…" + answer | Same issue as row 15 (Sharpe 1991 is about active dollars, not funds; Pedersen 2018) | FIX | Question: "Question three. Why should active investors as a group fall behind a cheap index fund after costs, even if the market isn't perfectly efficient?" Answer: "Because, before costs, active investors together hold what is left of the market after the index funds, so on average they earn about the market's return. Then they pay higher fees and trading costs, so after costs the group falls behind, and the typical active fund usually does too." |
| 23 | Interview model answer: "…where the edge has held up out of sample, not just in a backtest." | See check 6 row I | FAIL (check 6) | Replace with: "…and where the edge has held up out of sample, in new data, not just in the past data where it was found." (together with row 10's fix) |
| 24 | Ending "Educational, not financial advice."; no buy advice; no personal data | Check 10 | PASS | — |
| 25 | Teaser ep 044 "value at risk and expected shortfall. How big is a bad day, and what happens beyond it?" | ep 044 script opens with exactly this lesson | PASS | — |
| 26 | Spoken formulas/calculations (check 7) | Sharpe arithmetic told in words, no numbers; examples are round numbers | PASS | — |
| 27 | Language / TTS (check 8) | "S and P 500", "twenty twenty-six", "five point oh two" read correctly; no typos found | PASS | — |
| 28 | Statistical precision (check 9): alpha, Sharpe ratio etc. | None spoken ("after allowing for beta" only) | PASS | — |
| 29 | TAUGHT.md updates | notes.md §3 claims new FULL rows (efficient market, risk vs mistake test, Sharpe arithmetic), but TAUGHT.md has no ep 043 rows yet (last row 257, ep 041) | FIX (ledger, not script) | Add rows: Efficient market + three forms (FULL: definition, surprise mechanism, earnings and 10% examples); Anomaly (FULL: definition, value and momentum examples); Risk vs mistake test via publication (upgrade row 251 to FULL ep043, McLean-Pontiff); Arithmetic of active management (FULL, with the "should, not must" wording); SPIVA evidence (FULL); Grossman-Stiglitz "nearly efficient" (FULL: puzzle, mechanism, big vs neglected share example). Momentum (row 247) stays **LIGHT**: definition and a hypothetical "slow crowd" picture, but no real example or data, so it must not be quizzed yet. Out of sample (row 176): add "043 reviewed". |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| A. Checkpoint 1 (buying after good news) | efficient market; price reacts to surprises | New today, FULL (idea one: definition, mechanism, earnings example) | PASS |
| B. Checkpoint 2 (should a risk reward survive publication) | risk vs mistake | Row 251 LIGHT ep040 → FULL today (idea two: two explanations, publication mechanism, McLean-Pontiff) | PASS |
| C. Q1 earnings before open | efficient market, surprises | FULL today | PASS (wording FIX row 20) |
| D. Q2 publication shrink | risk vs mistake; luck / out-of-sample drop | FULL today; luck reading taught today (row 10) | PASS after row 21 fix (as written, luck is not ruled out) |
| E. Q3 average active after costs | arithmetic of active management; index fund (row 41 FULL ep004); fees (row 43 FULL ep013, re-used in today's lesson) | FULL | PASS after row 22 fix |
| F. Q4 survivorship bias | survivorship bias | Row 109 FULL ep017; one-sentence cue in the question; also re-used in today's SPIVA lines | PASS |
| G. Interview: efficient market, SPIVA, nearly efficient (Grossman-Stiglitz), fees, active vs passive | FULL today; rows 41, 42 (FULL ep010), 43 | PASS |
| H. Interview: "clear, explainable edge", "less crowded or harder to trade" | taught today (idea three, supermarket-line examples) | FULL today | PASS |
| I. Interview model answer + lesson checklist: "out of sample", "backtest" | Out of sample row 176 FULL ep022, last re-explained ep035. Backtest row 174 FULL ep022, last reviewed ep024. Neither appears in eps 039-042 (grep) and there is no cue → memory risk | — | **FAIL** → fixed by rows 10 and 23 (names out of sample with a cue in today's lesson; drops "backtest") |
| J. Teaser ep 044 | VaR / ES | Matches ep 044 script | PASS |

## "Not proven" objections (listed; they change nothing)
- "People who trade on inside information can make money, which is exactly why it is illegal": the legal reason is fairness and market integrity (MAR Art. 14; Rule 10b-5). The profit is part of that, but "exactly why" is a loose causal claim. Acceptable for beginners.
- Weak form said as "past prices can't help you predict future prices". The CFA wording is "cannot earn abnormal returns (after costs) from past price data". The script's own momentum section shows prediction is possible, so a listener may notice the tension. Optional: "can't help you beat the market".
- Shiller's excess-volatility work (1981) argues prices move more than news justifies, a counter-view to "prices only move a lot when something new arrives". The market segment's "moves without a reason" partly covers it.
- "S and P 500" in the same sentence as two other numbers (market segment): I counted it as a name, not a number.
- "What to notice: American shares fell one and a half percent": drops "about" (−1.47%) and stands the S&P 500 in for all American shares. Fine for the ear.
- The interview answer cites "long-run scorecards" for "big, well-researched markets". SPIVA also shows small-cap funds mostly lag, so the "neglected markets" point rests on Grossman-Stiglitz logic, not on scorecard proof.

Sources: News Lab prices.csv (commit 4110294); [SPIVA U.S. Mid-Year 2026](https://www.spglobal.com/spdji/en/documents/spiva/spiva-us-mid-year-2026.pdf); [CFA Digest on McLean-Pontiff 2016](https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary); [Jegadeesh-Titman 1993](https://floridapsc.com/library/filings/2013/07457-2013/Support/Gulf's%20response%20to%20OPC's%201st%20POD,%20No.%2057/Jegadeesh%20and%20Titman%201993%20(140-167).pdf); [Pedersen 2018 summary](https://alphaarchitect.com/2018/05/31/sharpening-the-arithmetic-of-active-management/); [Pedersen 2018 FAJ](https://rpc.cfainstitute.org/research/financial-analysts-journal/2018/faj-v74-n1-4); nobelprize.org 2013 press release.

---

# Round 2 (re-check of flagged and changed lines), Sun 6 Dec 2026

Critic: same fresh agent as round 1. Scope: round-1 FIX/FAIL rows 9, 10, 11, 15, 16, 20, 21, 22, 23, 29, check-6 row I, and every changed script line (lines 43, 55, 65, 67, 87, 97, 99, 103, 105, 109). TAUGHT.md rows 258-262 read against the script.

**Round 2 verdict: FIX (script one sentence; notes.md and TAUGHT.md bookkeeping).** All round-1 script fixes landed correctly, word for word. One new check-7 issue found in the changed line 55 (it was already there in round 1 and I missed it).

| Item | Resolved? | Result | Exact fix |
|---|---|---|---|
| R1 row 9, momentum wording (line 43) | Yes, as proposed | PASS | — |
| R1 row 10, out of sample named with cue (line 55) | Yes, as proposed; "episode twenty-two" matches TAUGHT row 176 | PASS | — |
| R1 row 11, post-publication drop, several causes (line 55) | Yes, as proposed; luck vs mistakes now matches McLean-Pontiff's conclusion | PASS | — |
| R1 row 15, "should … usually does" (line 65) | Yes, as proposed; fair to Pedersen 2018 | PASS | — |
| R1 row 16, split SPIVA sentence (line 67) | Yes. Sentence 1: one date. Sentence 2: "fifteen years" + "nine in ten" (a ratio, counted as one) = two numbers. "one fund in three … twenty years" also two. Figures still match SPIVA Mid-Year 2026 (90.49%, 92.61%, 36.52%) | PASS | — |
| R1 row 20, Q1 answer (line 97) | Yes, as proposed | PASS | — |
| R1 row 21, Q2 rules out luck (lines 99, 103) | Yes, as proposed. Concepts: out of sample/luck (taught today, line 55), risk vs mistake (row 260 FULL ep043). One number in the question | PASS | — |
| R1 row 22, Q3 question and answer (lines 105, 109) | Yes, as proposed; matches lesson line 65 word for word in substance | PASS | — |
| R1 row 23 + check-6 row I, interview answer (line 87) | Yes. "backtest" dropped; "out of sample, in new data" has today's cue (line 55) | PASS | — |
| NEW: line 55, "In twenty sixteen, two researchers took ninety-seven patterns that published studies had found." | Not flagged in round 1 (my miss). Three numbers in one sentence (2016, two, 97): check 7 | FAIL | Replace with: "In twenty sixteen, the researchers David McLean and Jeffrey Pontiff took ninety-seven patterns that published studies had found." (two numbers; names match notes.md line 21; TTS reads both names fine) |
| Changed lines: TTS, grammar, spoken formulas, causes | No formulas, no worked arithmetic, no new causes, no buy advice; "more than half less than in the original studies" is clumsy but clear and correct (58% vs in-sample) | PASS | — |
| R1 row 29, TAUGHT.md rows 258-262 | Added. 258 FULL ok (def, surprise mechanism, earnings + 10% examples). 259 anomaly FULL / momentum LIGHT ok. 260 FULL ok (def via two explanations, publication mechanism, McLean-Pontiff); upgrade of row 251's risk-vs-mistake part is recorded only in row 260, acceptable. 261, 262 FULL ok. | PASS | — |
| R1 row 29 (part), row 176 "043 reviewed" | Not done. Row 176 still ends "035 re-explained", so a later critic would wrongly see out of sample as last reviewed in ep 035 | FIX (ledger only) | TAUGHT.md row 176, column 5: change "022 interview; 024 Q3; 035 re-explained" to "022 interview; 024 Q3; 035 re-explained; 043 re-explained (McLean-Pontiff, lesson line 55) + 043 Q2 + interview" |
| notes.md stale after fixes (every spoken claim must have its source in notes.md) | Not updated: line 18 still quotes the old spoken words "kept rising"; line 22 still says "must earn less" with no Pedersen caveat; line 31 still lists "backtest" | FIX (notes only) | Line 18: replace `Spoken: "rose most over the last year ... kept rising for a few more months".` with `Momentum is relative: in Jegadeesh-Titman Table I the loser portfolio's raw returns are still positive, so losers keep doing worse than winners, not keep falling. Spoken: "kept doing better than other shares for a few more months", "kept doing worse than other shares".` Line 22: append `Caveat: Sharpe's result is about the average active dollar, not the average fund; Pedersen (2018), "Sharpening the Arithmetic of Active Management", FAJ 74(1), shows passive investors also trade, so the result is "should", not "must". Spoken: "active investors as a group should fall behind … the typical active fund usually does".` Line 21: append `The extra fall beyond the out-of-sample drop (about 32 points) is what the authors attribute to publication-informed trading; the rest is the same statistical bias as the 26%. Spoken: "Luck explains only part of that drop."` Line 31: replace `backtest/out of sample (row 177 / 022 FULL)` with `out of sample (row 176 FULL ep022, re-explained today line 55)` |

## Check 6 re-check (changed questions only)

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 (line 93/97) | efficient market, surprises | Row 258 FULL ep043 | PASS |
| Q2 (line 99/103) | risk vs mistake; luck / out of sample | Row 260 FULL ep043; row 176 FULL ep022, cued today line 55 | PASS |
| Q3 (line 105/109) | arithmetic of active management; index fund; fees | Row 261 FULL ep043; row 41 FULL ep004; row 43 FULL ep013 | PASS |
| Interview model answer (line 87) | efficient market, SPIVA, nearly efficient, out of sample | Rows 258, 261, 262 FULL ep043; row 176 cued today | PASS |

Rounds: this is round 2 of 2. The line-55 FAIL is a one-sentence swap with the exact text above; if the writer uses it verbatim, no round 3 is needed. If the writer disagrees, Ehsan decides (CRITIC.md rules).
