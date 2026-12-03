# CRITIC REPORT: episode 027, Diversification math (Thu 3 Dec 2026, slot C), round 1

Critic: fresh agent, did not write the episode. Read: CRITIC.md, episodes/027/script.txt, episodes/027/notes.md, TAUGHT.md, market-news-lab/data/prices.csv (local copy, last row 2 Dec 2026; no web access, so no re-fetch was possible), plus eps 014, 025, 026, 028 for references and the teaser.

Own recomputation (scratchpad script c27.py): prices.csv pivoted, window 1 Dec 2025 to 1 Dec 2026, resample W-FRI last, weekly log returns (52 returns, 12 Dec 2025 to the partial week ending Tue 1 Dec 2026), vol = sd x sqrt(52), 50/50 and 1/6 portfolio vol from the annualized covariance matrix. Same result with or without forward-filling.

| Item | Own result |
|---|---|
| Vols (%) | SPX 15.81, NDX 23.06, DAX 17.40, EEM 26.86, GOLD 26.76, BRENT 54.95, BTC 44.87 |
| Corr with SPX | NDX 0.942, GOLD 0.483, BRENT -0.194, DAX 0.685, EEM 0.807, BTC 0.351 |
| 50/50 SPX+NDX | 19.16 vs average 19.43 (0.27 less) |
| 50/50 SPX+GOLD | 18.54 vs 21.28 (2.75 less) |
| 50/50 SPX+BRENT | 27.07 vs 35.38 (8.31 less) |
| 1/6 SPX, DAX, EEM, GOLD, BRENT, BTC | 16.69 vs average 31.11 (ratio 0.54) |
| Two assets 20%, 50/50, rho 0 | 14.14 |
| N shares, 30%, rho 0.3 | N=1 30.0; N=10 18.2; N=30 17.1; N=1000 16.45; limit 16.4 |

All match notes.md.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Recap of ep 026: risk premium is expected extra return, not a promise, comes through the price | Matches ep 026; CFA L1, BKM ch. 5 | PASS | |
| 2 | "Volatility, from episode eleven ... stated per year"; "correlation, from episode fourteen ... minus one to plus one" | TAUGHT rows 116 and 134, both FULL; re-defined here | PASS | |
| 3 | "When you mix two assets, the average return of the mix is simply the average of the two." | Check 1/5. True only for equal weights; for any other split it is the weighted average. The half-and-half setup comes only in the next paragraph, so as spoken the general statement is wrong (a 90/10 mix does not earn the plain average) | FIX | "When you mix two assets half and half, the average return of the mix is simply the average of the two." |
| 4 | "the volatility of the mix is usually less than the average of their volatilities" | Portfolio variance formula (CFA L1 PM, BKM ch. 7): at most the weighted average, equal only at correlation plus one. "Usually" is fair | PASS | |
| 5 | Markowitz 1952, later Nobel prize | Markowitz (1952) J. Finance 7(1); Nobel Memorial Prize in Economic Sciences 1990 (with Miller, Sharpe) | PASS | |
| 6 | 20% / 20% half and half: plus one 20, zero "about fourteen", minus one no swing | Own calc 14.14. Same example as ep 014 (consistent) | PASS | |
| 7 | "weekly returns for the year to Tuesday's close", weekly avoids the ep 18 problem | Window ends Tue 1 Dec 2026 = "as of" date given. Row 135 FULL ep 018 | PASS | |
| 8 | SPX-NDX correlation "about nine tenths"; "share many of the same big companies"; mix swings "almost exactly as much as the average" | 0.942; 19.16 vs 19.43. Overlap is structural (NDX members are mostly also S&P 500 members), not a market-move cause | PASS | |
| 9 | SPX-gold "about one half"; mix "about eighteen and a half"; "about three points less" | 0.483; 18.54; 2.75 | PASS | |
| 10 | SPX-Brent "slightly negative"; oil vol "above fifty"; "about eight points less" | -0.194; 54.95; 8.31 | PASS | |
| 11 | Six assets: average vol "about thirty-one"; mix "about seventeen"; "about half"; "close to the S and P 500 on its own" | 31.11; 16.69; 0.54; SPX 15.81 | PASS | |
| 12 | Specific (unsystematic) vs market (systematic) risk: definitions, mechanism, examples | CFA L1 Portfolio Risk and Return I; BKM ch. 7. Correct | PASS | |
| 13 | 30% / 0.3 picture: one 30, ten about 18, thirty about 17, thousand about 16; "first ten or twenty shares" give most of the benefit | Own calc 30 / 18.2 / 17.1 / 16.45. Results stated, no arithmetic spoken; one number pair per sentence | PASS | |
| 14 | "In nineteen eighty-seven, Meir Statman found that you need at least thirty to forty shares to get most of the benefit." | Check 1 and check 7. (a) Statman (1987), JFQA 22(3): at least 30 stocks for a borrowing investor and 40 for a lending investor, using the rule "add stocks while the extra risk reduction is worth more than the extra cost". It is not a "most of the benefit" threshold. As spoken it also contradicts the script's own line two paragraphs up ("Most of the benefit comes from the first ten or twenty shares"), which confuses a beginner. (b) Three numbers in one sentence (1987, thirty, forty). | FIX | "In nineteen eighty-seven, Meir Statman asked a sharper question: when does one more share stop being worth its extra cost? His answer was at least thirty to forty shares." |
| 15 | Campbell et al. 2001: single American shares more volatile on their own over the decades, so more shares needed | Campbell, Lettau, Malkiel, Xu (2001) J. Finance 56(1): firm-level (idiosyncratic) volatility rose 1962-1997 while market volatility did not trend; more stocks needed for the same diversification. Fair, past tense | PASS | |
| 16 | Only market risk earns a premium; beta sees only market risk | CFA L1 (CAPM preview), BKM ch. 9; row 137 FULL ep 014, row 159 FULL ep 018. Correct as the standard textbook view (counter-view: see "not proven") | PASS | |
| 17 | "When shares fall together in a recession, government bonds have often risen, because investors move money into safety and rates fall." | General mechanism, hedged with "often", sourced to CFA/BKM in notes; not a specific market move | PASS | |
| 18 | "That low or negative correlation is why the classic mix of shares and bonds swings far less than shares alone." | Check 1. Single-cause simplification that is wrong. The main reason a shares-and-bonds mix swings far less is that bonds themselves swing much less than shares. Even with a positive correlation (for example 2022, or most of 1970-2000) the mix swings far less than shares alone. Low correlation adds to the cushion but is not "why" | FIX | "Bonds usually swing much less than shares, and that low or negative correlation adds a cushion on top. That is why the classic mix of shares and bonds swings far less than shares alone." |
| 19 | 2022: US shares and US government bonds both lost money "because rising interest rates hurt both" | S&P 500 total return about -18%, US Treasury index about -12.5% (Agg about -13%). The Fed raised its rate from near zero to over 4% (FOMC 2022). Rate channels already taught (row 32 see-saw ep 003; row 169 ep 020). Published mechanism, widely documented | PASS | |
| 20 | Correlations rise in crises (ep 14) | Row 136 FULL ep 014 (Longin and Solnik 2001); re-explained here | PASS | |
| 21 | Buffett: diversification is protection against ignorance; not needed by someone who knows a few businesses well | Berkshire annual meeting 1996, widely reported ("Diversification is protection against ignorance. It makes little sense if you know what you are doing."). Paraphrase is fair. Script then gives the fair answer for most investors (consistent with Buffett's own index-fund advice, 1993 letter) | PASS | |
| 22 | Check 4, strongest counter-view | Crisis correlations (Longin-Solnik) and Buffett's concentration view are both named and treated fairly | PASS | |
| 23 | Check 3, causes of market moves | No cause is given for any 2026 move ("this year" patterns stated without reasons). The only "because" for a market move is the 2022 rates claim (row 19), which is sourced | PASS | |
| 24 | Interview model answer: "Diversification works because assets do not fall at the same time" | Check 1. Literally false: assets often fall at the same time, and that is the whole point of the question. Ep 014's wording was correct | FIX | "Diversification works because assets do not all fall at the same time, so their swings partly cancel." |
| 25 | Check 7, mechanism vs math | No spoken formula, no step-by-step arithmetic; mechanism explained (bad days don't coincide, correlation sets how much cancels, floor = shared risk); links to bonds and the risk premium. Only Statman line over the limit (row 14). Intro and outro sentences with episode numbers are the standard format used in all earlier passed episodes | PASS (except row 14) | |
| 26 | Check 9, statistical precision | No alpha, Sharpe or confidence range spoken. Correlations from 52 weekly points are "this year" patterns, and notes flag them as estimates | PASS | |
| 27 | Check 8, language and TTS | Numbers written as words; "S and P 500", "E T Fs" as in earlier episodes; no typos found. "cancelling" (UK spelling) reads fine | PASS | |
| 28 | Check 10, rules | No buy advice; ends with "Educational, not financial advice."; no personal data | PASS | |
| 29 | Teaser: ep 028 reviews today's three lessons plus funds and ETFs from a week ago | Ep 028 script: review of eps 025-027 plus one lesson from a week ago; ep 004 Funds and ETFs, Thu 26 Nov. Matches | PASS | |
| 30 | notes.md, Statman line: "at least 30 to 40 stocks (for a borrowing investor; 30 for a lending investor)" | Garbled. The paper says 30 for a borrowing investor and 40 for a lending investor | FIX (notes only, not audio) | "Statman, M. (1987), JFQA 22(3): at least 30 stocks for a borrowing investor and 40 for a lending investor; criterion = add stocks while the marginal risk reduction is worth more than the marginal cost (compared with a low-cost index fund). Script: 'at least thirty to forty', framed as 'worth its extra cost'." |
| 31 | TAUGHT.md updates (check 6) | Ledger ends at row 184 (ep 024). No rows exist for ep 027's new concepts (and none for eps 025-026), so the notes' "NEW FULL" claims are not yet recorded. I verified the script: both concepts do meet FULL (rows below) | FIX (ledger only, not audio) | Add rows: "\| 185 \| Diversification math: mix keeps the average return but swings less than the average swing; size of the cut set by correlation; real 50/50 and six-asset data \| 027 \| FULL (20%/14% example; SPX+NDX barely helps, SPX+gold about 3 points, SPX+Brent about 8 points, six assets about half) \| 027 Q1, Q3 \| "the volatility of the mix is usually less than the average of their volatilities" \|" and "\| 186 \| Specific (unsystematic) vs market (systematic) risk; diversification floor \| 027 \| FULL (factory fire vs recession; 30%/0.3 picture 30 → 18 → 17 → 16; Statman, Campbell) \| 027 Q2 + interview \| "Adding more shares cannot remove it, because all the shares share it." \|" and "\| 187 \| Only market risk earns a premium (diversifiable risk is not paid) \| 027 \| LIGHT (definition + reasoning, no example; do not quiz yet) \| — \| "the risk premium is a reward for market risk, not for every kind of risk" \|". Also add row 35 Later: "027 lesson (real-data extension)". |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Q1: 20% each, half and half, rho +1 vs 0 | volatility; correlation; diversification (two-asset mix) | Row 116 FULL ep 011; row 134 FULL ep 014; row 35 FULL ep 014; all re-explained in this lesson, and the same 20/14 example is in this lesson | PASS |
| Q2: risk that more shares cannot remove, and why | specific vs market (systematic) risk | New, FULL in this lesson (definition, mechanism "all the shares share it", examples recession/rates, 30%/0.3 picture). Needs ledger row 186 | PASS |
| Q3: why SPX + Nasdaq 100 barely reduced risk | correlation; shared companies; mix vs average swing | Row 134 FULL; the 0.94 figure and the "same eggs" mechanism are in this lesson | PASS |
| Q4 ("an older idea"): correlations in a sell-off, effect on diversification | correlations rise in crises | Row 136 FULL ep 014; last reviewed ep 016 (more than 4 episodes ago), but re-explained in this episode's lesson (counter-view paragraph: panic selling, 2022), so not a memory risk | PASS |
| Interview: why diversification fails in a crisis (and model answer) | correlation; diversification; crisis correlations; specific vs market risk; checking a portfolio under crisis correlations | Rows 134, 35, 136 FULL; specific vs market FULL here. "Stress test" (row 139 LIGHT) is not named; the action is described in plain words, so no LIGHT term is needed | PASS (wording fix in main table row 24) |
| Teaser | ep 028 content | Matches ep 028 script | PASS |
| Writer's ledger claims ("diversification math" and "specific vs market risk" NEW FULL) | definition + mechanism + example in the lesson | Verified FULL in script; rows not yet in TAUGHT.md (main table row 31) | PASS on substance; ledger FIX |

## "Not proven" objections (listed, they change nothing)
- prices.csv could not be re-fetched (no web access); the local file (last row 2 Dec 2026) was used. All numbers match it.
- Last weekly return is a partial week (Fri 27 Nov to Tue 1 Dec) but is annualized as a full week; effect on the spoken roundings is negligible.
- Portfolio vols are built from log-return covariances (an approximation for a rebalanced mix); differences are far below the spoken rounding.
- 52 weekly points give wide ranges: the SPX-gold correlation of 0.48 has a rough 95% range of about 0.24 to 0.66. Script presents it as "this year", which is fair.
- Counter-view not raised: some research says specific risk is priced for investors who cannot diversify (Merton 1987), plus the idiosyncratic-volatility puzzle (Ang, Hodrick, Xing, Zhang 2006). It is not the mainstream textbook view; omission is acceptable at this level.
- Campbell et al. trend: later work (Brandt, Brav, Graham, Kumar 2010) found idiosyncratic volatility fell back in the 2000s. The script's past tense ("had become") stays accurate.
- BIS Quarterly Review Dec 2022 citation in notes (stock-bond correlation): not verifiable offline; the claim itself is well documented elsewhere.
- Exact Buffett 1996 wording: widely reported but transcripts vary; the paraphrase is safe.
- "it rarely makes things worse" (closing judgement): reasonable, no source given.

## Round 2

I re-checked only the changed lines in script.txt, notes.md and TAUGHT.md rows 190 to 192.

| # | Changed line | Check | Result | Exact fix |
|---|---|---|---|---|
| R1 | Intro split: "...the third of December. It is the third of today's five episodes." | Check 7: two numbers per sentence at most | PASS | |
| R2 | L9 "When you mix two assets half and half, the average return of the mix is simply the average of the two." | Round 1 fix applied exactly | PASS | |
| R3 | L31 Statman: "...when does one more share stop being worth its extra cost? His answer was at least thirty to forty shares." | Statman (1987) marginal-cost rule, so it no longer contradicts "first ten or twenty"; at most two numbers per sentence | PASS | |
| R4 | L35 "Bonds usually swing much less than shares, and that low or negative correlation adds a cushion on top. That is why..." | Round 1 fix applied exactly | PASS | |
| R5 | L47 "assets do not all fall at the same time" | Round 1 fix applied | PASS | |
| R6 | L33 new example: "Picture an index fund with five hundred companies. One company's fraud barely touches it, so nobody needs to be paid for that risk. But in a recession, all five hundred fall together. That is the risk investors want to be paid for." | Mechanism is correct (CFA L1, BKM ch. 7 and 9): diversifiable risk is not priced. The example meets the "example" part of FULL. Minor imprecision: "all five hundred fall together" is literally untrue (some shares rise in a recession), and L25 says "nearly all". Not blocking; optional wording "almost all five hundred fall together" | PASS (optional wording) | |
| R7 | notes.md Statman line | Now states 30 for a borrowing investor, 40 for a lending investor, and the marginal-cost criterion | PASS | |
| R8 | TAUGHT rows 190, 191, 192 | 190 and 191: definition, mechanism and example are in the lesson (FULL is correct). 192: definition (L33), mechanism ("can be diversified away almost for free... stays however many shares"), and now the index-fund example. FULL is justified | PASS | |

No new problems from the changes. Check 6 is unchanged; Q2 and the interview rest on row 191 (FULL).

Round 2 verdict: PASS
