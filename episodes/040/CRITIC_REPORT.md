# CRITIC REPORT, episode 040 (factor models and APT), round 1, 5 Dec 2026

Critic: force 2, fresh agent. Inputs: script.txt, notes.md, meta.json, TAUGHT.md, CRITIC.md, scripts of eps 017, 026, 027, 032, 036, 039, DEEP_DIVES.md. Web: FAJ abstract (rpc.cfainstitute.org, faj-v74-n4-3), FAJ full text (gwern.net/doc/economics/2018-frazzini.pdf, Tables 1 and 4), NBER w19681, Harvey-Liu-Zhu (nber.org/papers/w20592), Fama-French 2021 "The Value Premium" (RAPS 11(1)), Chen-Roll-Ross 1986 (J. Business 59(3)).

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Intro: "episode forty, on Sunday, the sixth of December ... for Friday's closes, go back to episode thirty-nine" | 6 Dec 2026 is a Sunday; ep 039 line 1 says it has the markets with Friday's closes | PASS | - |
| 2 | Recap of ep 039 (Sharpe, Sortino, Treynor, M-squared) | Matches ep 039 lines 37, 55-63 (borrowing does not change Sharpe; Treynor for one piece of a diversified whole; M-squared in percent) | PASS | - |
| 3 | "When oil jumps, airline shares tend to fall, even on a day when the market is calm." | Check 7/5: no mechanism in the lesson. Q1 asks "and why?" and the answer gives "its costs rise", which the lesson never says | FIX | "When oil jumps, airline shares tend to fall, even on a day when the market is calm, because fuel is one of an airline's biggest costs." |
| 4 | "A refiner might have a positive one." | Check 1: wrong-sign risk. Crude oil is a refiner's main input; its profit comes from the gap between crude and fuel prices, so its exposure to the oil price is unclear. The clean positive case is a producer | FIX | "An oil producer has a positive one: oil up, it earns more on every barrel." |
| 5 | Factor model in three parts (expected, factor surprises times exposure, specific leftover); specific risk washes out | BKM ch. 10 (eq. 10.1); CFA L2. Back-ref ep 027 line 25 (specific risk shrinks as you add shares): correct | PASS | - |
| 6 | Chen, Roll and Ross 1986: industrial production, inflation, risky-minus-safe bond gap, long-minus-short gap "helped explain average returns" | J. Business 59(3) 383-403: these are the priced factors (inflation "more weakly"). The default spread is a return gap, not a yield gap, but in plain words it is a fair simplification | PASS | - |
| 7 | Fama-French 1993 size and value; "cheap means a low price compared with ... its assets minus its debts, called book value" | Check 1: book value is assets minus all liabilities (payables, pensions, deferred tax, too). In finance "debts" means borrowings, so a learner would subtract only loans | FIX | "Here, cheap means a low price compared with the company's accounting value, its assets minus everything it owes, called book value." |
| 8 | Carhart 1997 momentum; Fama-French 2015 profitability and investment; statistical factors | JF 52(1); JFE 116(1); CFA L2. "Later work added momentum ... from Mark Carhart" is correct (he added it as a factor; the effect came from Jegadeesh-Titman 1993) | PASS | - |
| 9 | Arbitrage definition; same share on several exchanges, 10 vs 12 euros | BKM 10.1 (law of one price). Back-ref ep 032 line 15 ("the same share trades in many places ... each place has its own price"): correct. Two numbers, result stated | PASS | - |
| 10 | APT mechanism: two well-spread portfolios, same exposures, 8 vs 6 percent; buy/sell until both promise the same; link to ep 026 | Ross 1976 (JET 13(3)); BKM 10.2-10.3. Direction of price moves correct. Back-ref ep 026 line 15 ("Price down today, expected return up tomorrow"): correct | PASS | - |
| 11 | "expected return is the safe rate plus a reward for each factor exposure"; CAPM a one-factor special case; fewer assumptions, no market portfolio (Roll); does not say which factors | BKM 10.4; CFA L2. Same wording style the ep 036 critic accepted (no "times"). Back-ref ep 036 line 53 (Roll: market portfolio can never be observed): correct | PASS | - |
| 12 | Uses: hidden bets (forty shares, one value bet); Jensen's alpha "grows up" after all known factors | CFA L2 "Using Multifactor Models". Back-ref ep 036 line 35 (Jensen's alpha): correct | PASS | - |
| 13 | "They found that Berkshire Hathaway's shares had a Sharpe ratio of about eight tenths." | FAJ: 0.79 over 1976-2017 (text, p. 2). Check 2: no period given. Check 9: notes say excess returns, script does not; adding it costs three words | FIX | "They studied Berkshire Hathaway's shares from nineteen seventy-six to twenty seventeen. Over that time, its Sharpe ratio was about eight tenths, measured on returns above the safe rate." |
| 14 | "That was higher than any share or mutual fund with a history of more than thirty years." | Check 1/2: WRONG for the FAJ version. FAJ Table 1: with a 30-year history Berkshire ranks 2nd of 2,021 stocks and 3rd of 432 funds; it ranks 1st only among stocks (1,111) and funds (186) with a 40-year history. The "30 years" claim is from the 2013 NBER version (Sharpe 0.76, shorter sample). The notes mix the two versions | FIX | "Among American shares and mutual funds with a history of at least forty years, that was the highest." Notes: replace the "higher than any ... 30 years" line with "FAJ Table 1 (1976-2017): rank 1 among US stocks (1,111) and mutual funds (186) with at least 40 years; rank 2 of 2,021 stocks and 3 of 432 funds with at least 30 years." |
| 15 | "With those factors added, the alpha was no longer clearly different from zero." | FAJ Table 4 (Berkshire stock, 10/1976-3/2017, excess returns over T-bills): four-factor alpha 8.5% a year (t 2.55); with BAB and QMJ 5.4% (t 1.55). Paper: the point estimate "drops only by about half". Check 9: "no longer clearly different from zero" is true, but alone it suggests the alpha vanished. Notes do not say the alphas are on excess returns | FIX | Script: "With those factors added, the alpha shrank by about half, and was no longer clearly different from zero." Notes: add "Alphas: FAJ Table 4, regressions of Berkshire's excess returns over the T-bill rate; four-factor 8.5% (t 2.55), with BAB and QMJ 5.4% (t 1.55, insignificant)." |
| 16 | BAB "holds safe, low-beta shares"; QMJ "profitable, stable, well-run"; leverage about 1.7 | Frazzini-Pedersen 2014; Asness-Frazzini-Pedersen 2019; FAJ abstract "about 1.7 to 1". Back-ref flat SML ep 036 line 53: correct | PASS | - |
| 17 | "He found those factors and stuck with them for decades, long before they were written up, and he found cheap ways to borrow." | Paper: "recognizing early on that these investment themes work", leverage via insurance float at about 3 points below T-bills. But buying cheap shares was written up by Graham, Buffett's own teacher, in 1934, before Buffett started; only the academic factors came later | FIX | "He found those factors and stuck with them for decades, long before researchers wrote most of them up, and he found cheap ways to borrow." |
| 18 | "Funds that hold a rules-based tilt ... smart beta. They sell factor exposure at low cost." | Check 1: smart beta funds usually charge less than active funds but more than a plain market index fund; "at low cost" overstates | FIX | "They sell factor exposure, usually for lower fees than active funds, but higher fees than a plain index fund." |
| 19 | Counter-view: risk vs mistake; Harvey, Liu and Zhu 2016 "more than three hundred", "many are probably false discoveries"; value's dry spell after the financial crisis | Check 4: HLZ RFS 29(1): 316 factors, "most claimed research findings ... are likely false" ("many" is cautious, fine). Fama-French 2021 RAPS: value premium much lower in 1991-2019, HML weak after 2007. Fair to both sides. Back-ref ep 017 line 45 (multiple testing) and line 47 (Harvey, t of about 3): correct | PASS | - |
| 20 | What a professional checks (four checks) | Consistent with CFA L2 and HLZ | PASS | - |
| 21 | Interview model answer: "Expected return is the safe rate plus beta times the market premium." | Check 7: spoken formula. Same sentence type the ep 036 critic failed (ep 036 report #7 and #8) | FAIL | "Expected return starts at the safe rate, and on top comes a reward for market risk that grows in step with beta." |
| 22 | Interview model answer: "It needs fewer assumptions than C A P M, and no market portfolio." | Check 6: market portfolio is TAUGHT row 223 LIGHT (ep 036); today it is only mentioned. A model answer may not rely on a LIGHT concept | FAIL | "It needs fewer assumptions than C A P M." |
| 23 | Numbers per sentence; formulas; calculations | Own scan, with episode numbers and dates counted as labels (ep 036-038 precedent): no sentence has more than two numbers (including all fixes above). The only formula is #21 | PASS | - |
| 24 | Causes (check 3) | No market moves explained; no markets segment | PASS | - |
| 25 | Language (check 8) | Grammar fine. Names "Heqing Zhu", "Kabiller", "Nai-Fu" may sound odd in edge-tts; listen once after the render, no change needed | PASS | - |
| 26 | Teaser: ep 041 Monte Carlo at work, pension fund | DEEP_DIVES.md DD-1 (Sun 6 Dec, made-up pension fund thread): matches | PASS | - |
| 27 | Rules (check 10) | No buy advice, no personal data, ends "Educational, not financial advice." | PASS | - |

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Interview: CAPM vs APT | CAPM | row 224 FULL ep 036, used in eps 038-039 (within 4 episodes) | PASS |
| | factor, exposure, several factors with premiums | new today, FULL (def, mechanism, airline/oil example, script paras 3-5, 13) | PASS |
| | APT no-arbitrage | new today, FULL (def, mechanism, 8 vs 6 example) | PASS |
| | market portfolio ("no market portfolio") | row 223 LIGHT ep 036; mentioned only today | FAIL, see #22 |
| | false factors / multiple testing | row 153 FULL ep 017; reviewed today with HLZ | PASS |
| | spoken formula in the answer | check 7 | FAIL, see #21 |
| Q1 airline and oil | factor exposure (negative), why | new today FULL, but "why" (fuel cost) only in the answer | PASS after fix #3 |
| Q2 same exposures, different expected return | APT mechanism; price vs expected return | today FULL; row 187 FULL ep 026, re-explained today | PASS |
| Q3 alpha gone after value, low-beta, quality | alpha after factors; value; low-beta (BAB); quality (QMJ); Jensen's alpha | today FULL (Buffett example); value FULL today (def + book value); BAB/QMJ one-sentence definitions in the lesson, with the Buffett example and the flat SML (row 228 FULL); row 226 FULL ep 036 | PASS |
| Q4 CAPM as one-factor model (cued) | CAPM, beta | rows 224, 137 FULL; cue given; ep 036 within 4 episodes | PASS |

TAUGHT.md: no rows for ep 039 or ep 040 exist yet. When adding ep 040 rows, the writer may grade FULL only: factor and factor exposure; factor model (three parts); arbitrage; APT (no-arbitrage, CAPM as a special case); alpha after factors (Buffett example); value factor and book value (after fix #7). Grade LIGHT: macro / fundamental / statistical families (statistical has no example), size, momentum, BAB, QMJ, factor zoo (HLZ). MENTIONED: smart beta, profitability and investment factors. Market portfolio row 223 stays LIGHT.

## Not proven (listed, they change nothing)
- Chen, Roll and Ross found that oil price risk was not separately priced. The airline/oil example is about how returns move together, not about a premium, so it is correct, but a listener could think every factor that moves prices earns a premium. Optional clarity: "A factor can move prices without earning a premium; which ones do is a question for the data."
- APT holds exactly only for well-diversified portfolios; for single shares it is approximate. "A share with a large exposure to a factor that investors fear must offer more" is the standard textbook phrasing, acceptable.
- Counter-view: "Others see behaviour" could name Lakonishok, Shleifer and Vishny (1994), as notes.md does. Fama (1991) also called multifactor models a "fishing license", a sharper wording of the "which factors?" gap. Optional.
- BAB is long low-beta and short high-beta (leveraged); "holds safe, low-beta shares" leaves out the short side. Acceptable at level 1.
- Critics of "Buffett's Alpha" note that BAB and QMJ were built decades later, partly from traits like Buffett's; the script's "long before they were written up" already gives that view.

OVERALL: FIX/FAIL (10 items: FIX #3, #4, #7, #13, #14, #15, #17, #18; FAIL #21, #22)

## Round 2 (5 Dec 2026)

Scope: changed script lines only, the 10 round-1 items, TAUGHT.md rows 246-251. Style: at most two numbers per sentence (years and episode numbers as labels), no spoken formulas.

| # | Round-1 item | Script now | Result | Exact fix |
|---|---|---|---|---|
| 3 | Airline fuel | Line 7: "... because fuel is one of an airline's biggest costs." Q1 answer "its costs rise" is now taught | PASS | - |
| 4 | Oil producer | Line 9: "An oil producer has a positive one: oil up, it earns more on every barrel." | PASS | - |
| 7 | Book value | Line 19: "... its assets minus everything it owes, called book value." | PASS | - |
| 13 | Period, Sharpe, excess returns | Line 43: 1976 to 2017 (two year labels), "about eight tenths, measured on returns above the safe rate" (one number) | PASS | - |
| 14 | 40-year histories | Line 43: "at least forty years, that was the highest" (matches FAJ Table 1) | PASS | - |
| 15 | Alpha about half, insignificant | Line 43: "shrank by about half, and was no longer clearly different from zero" (8.5% to 5.4%, t 1.55) | PASS | - |
| 17 | Written up | Line 45: "long before researchers wrote most of them up" | PASS | - |
| 18 | Smart beta fees | Line 47: "usually for lower fees than active funds, but higher fees than a plain index fund" | PASS | - |
| 21 | Spoken formula in interview | Line 61: "starts at the safe rate, and on top comes a reward for market risk that grows in step with beta" (no formula) | PASS | - |
| 22 | "market portfolio" in interview | Line 61: "It needs fewer assumptions than C A P M." (term removed) | PASS | - |
| S | Numbers per sentence, formulas, new lines | No changed sentence has more than two numbers; no spoken formula; still ends "Educational, not financial advice." | PASS | - |
| N | notes.md | Line 40 has the corrected FAJ Table 1/4 facts; line 21 still quotes the old NBER "more than 30 years" wording (marked as NBER there, not spoken) | PASS (optional tidy) | - |
| T246 | Factor, exposure, factor model | FULL, matches lines 7-11 and Q1 | PASS | - |
| T247 | Three families | Grades macro and fundamental families FULL and value LIGHT. Round 1 allowed FULL for the value factor and book value (definition + book value + finding, used in Q3), and LIGHT for the families (macro is one sentence list, no mechanism). Book value is missing from the row | FIX | Replace the grade cell with: "FULL for value factor and book value (def: cheap vs book value = assets minus everything owed; small and cheap earned more than CAPM predicted); macro, fundamental and statistical families LIGHT; size and momentum LIGHT; profitability and investment MENTIONED". Add "; book value" after "value" in the concept cell. |
| T248 | Arbitrage | FULL, matches line 27 | PASS | - |
| T249 | APT | FULL, matches lines 29-33 and interview | PASS | - |
| T250 | Alpha after factors, Buffett | FULL; figures match line 43 and notes | PASS | - |
| T251 | Hidden bets, smart beta, debate, factor zoo | Grades factor zoo FULL; script gives one sentence (count + "many probably false") with a back-link to row 153; round 1 graded it LIGHT | FIX | Replace the grade cell with: "FULL for hidden bets (forty shares, one value bet); factor zoo, smart beta, risk vs mistake, value's dry spell LIGHT" |

OVERALL ROUND 2: FIX (T247, T251: TAUGHT.md grade cells only, script PASS, no re-voice needed)
