# CRITIC REPORT: ep 028 (slot D review, Thu 3 Dec 2026)

Critic: fresh agent, did not write the episode. Read: CRITIC.md, WRITER.md (slot D and question rules), CURRICULUM.md s2, TAUGHT.md (rows up to 197), STATUS.md, atlas/ATLAS_SCHEDULE.csv, scripts of eps 004, 025, 026, 027 and the first lines of 029, and ep 028 script.txt, notes.md, meta.json. Recomputed from market-news-lab/data/prices.csv (as it stands today): US10Y close 1 Dec 2026 = 5.054 (first close above 5 since 19 Nov, 5.052); S&P 500 vs Nasdaq 100 weekly-return correlation, year to 1 Dec 2026 (52 weeks) = 0.94.

**Overall: FIX (4 items).** No FAIL. Numbers, causes, rules, teaser and the TAUGHT ledger are clean.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Q on the company bond: "Investors want more reward for the risk of default, so the credit spread widens. The bond's yield rises." | Check 1/4 (simplification that becomes wrong). A company bond's yield is the government yield plus the spread. When fear rises, government yields often fall (flight to safety, which ep 027 itself says: "government bonds have often risen ... rates fall"). For high-grade bonds the net yield can fall and the price can rise (e.g. US investment grade in Aug 2011). The answer is right only with the government yield held steady; ep 026's Q3 was safe because it only moved the spread. | FIX | Replace the question "Here is your question. Fear rises in markets. Trace what happens to a company bond you already own, step by step." with: "Here is your question. Fear of company defaults rises, and government bond yields stay about the same. Trace what happens to a company bond you already own, step by step." (answer unchanged) |
| 2 | Q one share + nine: "With ten shares you get most of the benefit." | Check 4 (fairness to the disputed view). This is true only in ep 027's round-number example (30% vol, 0.3 correlation). Ep 027 itself cites Statman (1987): at least thirty to forty shares, and Campbell et al. (2001): more than before. Said flatly, it overstates one side of a debate ep 027 presented fairly. | FIX | Replace "With ten shares you get most of the benefit." with: "In our round-number example from episode twenty-seven, ten shares already gave most of the benefit. Some researchers say you need thirty or more." |
| 3 | Part two Q and answer: "One of them collapses." / "When one company collapses, the fund barely moves. That company is a small slice, and its specific risk is diluted among the five hundred." | Check 1. An S&P 500 fund holds companies "in the same proportions" as the index (ep 004), i.e. by market value. The largest single companies are each several percent of the index (roughly 6 to 8% in 2025-26, S&P DJI factsheets; not in prices.csv, so the size is not proven here, but the direction is certain). If one of those collapsed, the fund would fall noticeably. The answer is right for a typical member, not for any member. Market-cap weighting is LIGHT (row 105), so do not teach it here; narrow the question instead. | FIX | Question: replace "One of them collapses." with "One typical company in it collapses." Answer: replace "When one company collapses, the fund barely moves. That company is a small slice, and its specific risk is diluted among the five hundred." with "When a typical company collapses, the fund barely moves. That company is a small slice, and its specific risk is diluted among the five hundred." |
| 4 | Q 3 vs 30 years: "...why is the gap between them bigger than the square root rule alone would suggest?" | Check 6 + WRITER.md ("Slot D review re-explains each older concept it quizzes in one or two sentences first"; "older concepts only if explained or reviewed in the last 4 episodes, or with a one-sentence cue"). The square root rule (row 144, FULL ep 015) is named in the question but not re-explained in 028 before it; eps 024-027 do not name it (last named ep 021; ep 025 only says "noise shrinks as the record gets longer"). | FIX | After "With three, it is much wider." insert: "And remember the square root rule from episode fifteen: four times as much data halves the noise around an average." |
| 5 | t-distribution: fatter sides; near normal from about 30; "with three, it is much wider" | Check 1/9. CFA L1 Quant: t(2) 97.5% = 4.30, t(29) = 2.05 vs 1.96. 3 vs 30 years: square root rule alone about 3 times narrower, with t about 6 to 7 times. Answer correct; matches ep 025. | PASS | - |
| 6 | Risk premium: extra expected return, not promised, works through the price; discount rate top layer; credit spread definition | Check 1. Matches ep 026 (Bodie-Kane-Marcus; CFA L1). Correct. | PASS | - |
| 7 | Diversification: mix keeps the average return, usually swings less; lower correlation, bigger cut; specific vs market risk floor | Check 1. Markowitz 1952; CFA L1 Portfolio Risk and Return I. Correct ("weighted average" implicit; fine). | PASS | - |
| 8 | Joint Q: premium rewards market risk only; beta measures market risk | CAPM logic as in ep 027 (row 192). Correct at this level; see "not proven" for multi-factor nuance. | PASS | - |
| 9 | "the ten-year Treasury yield went back above five percent" (ep 025) | prices.csv: 1 Dec close 5.054, previous above-5 close 19 Nov (5.052). Correct; it is a repeat of ep 025 and labelled as such. | PASS | - |
| 10 | Safe rate rises → shares must offer more → lower price today; "explains a mechanism, not why any single day moved" | Check 3: no cause claimed for a market move. Mechanism matches ep 026 and row 169. | PASS | - |
| 11 | S&P 500 / Nasdaq 100 correlation "about nine tenths" | Recomputed weekly returns, 52 weeks to 1 Dec 2026: 0.94. Rounds to 0.9. Matches ep 027. | PASS | - |
| 12 | "Market drops five percent, fund drops about five percent" | Illustration; index fund tracks its index (row 41, row 112 small tracking error). Correct. | PASS | - |
| 13 | Ep 004 facts: basket, mutual fund priced once a day after close, ETF trades all day, passive copies index; "a fund is not magic" | Ep 004 lines 25-33. Quoted correctly. Thu 26 Nov 2026 is a Thursday. | PASS | - |
| 14 | Two ETFs answer: "Diversification depends on correlation, not on the number of funds." | Ep 027 "what a professional checks". Correct. | PASS | - |
| 15 | Interview model answer (one excellent company) | Correct under CAPM; advice is to a fictional client in a role play, not to the listener. See "not proven" for Buffett. | PASS | - |
| 16 | Sprint: five FULL terms; "One and a half percentage points is one hundred and fifty basis points." | Basis point FULL ep 023 (row 49), 150 bp correct. Two numbers in the sentence. | PASS | - |
| 17 | Check 7: numbers per sentence, no spoken formulas | No formula or worked arithmetic. Every data sentence has at most two numbers (intro date/episode labels follow the format of eps 024-027 and were not counted by earlier critics). | PASS | - |
| 18 | Check 9 | Beta named conceptually only, no value; no alpha, Sharpe or test. t-distribution correctly used for few observations. | PASS | - |
| 19 | Teaser: ep 029 "spaced review of the very first lessons ... first card of the Instrument Atlas ... how to decode any financial product" | STATUS.md row 029 and ATLAS_SCHEDULE.csv (3 Dec: D1 How to decode any product); ep 029 script opening matches. | PASS | - |
| 20 | Date, slot, meta.json | Thu 3 Dec 2026, fourth of five; meta slot D, publish false. Correct. | PASS | - |
| 21 | Language and TTS | No typos; "E T F", "S and P 500" as in other eps. Length 1,556 words, under WRITER.md's 1,700 floor, but slot D has about 2 minutes of answer pauses, so it still runs about 10 to 11 minutes; fixes 1 to 4 add about 50 words. | PASS | - |
| 22 | Rules (check 10) | No buy advice; ends "Educational, not financial advice."; no personal data. | PASS | - |
| 23 | TAUGHT.md updates | Rows 52 and 71 upgraded to FULL ep 026, rows 185-192 added; each checked against eps 025-027: definition, mechanism and example present. 028 is logged only as a review (no grade raised). Correct. | PASS | - |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Q 3 vs 30 years | confidence interval; square root rule; t-distribution; volatility | CI row 145 FULL ep 015, reviewed ep 025 line 28; square root rule row 144 FULL ep 015, not reviewed in eps 024-027 (fix 4 adds a cue); t-distribution row 185 FULL ep 025 line 28; volatility row 116 FULL ep 011, re-explained ep 027 line 158 | PASS after fix 4 (slot D re-explain missing) |
| Q fear rises, company bond | credit spread; credit/default risk; see-saw; yield | credit spread row 52 FULL ep 026 line 100-102; credit risk row 31 FULL, re-explained ep 026 line 100; see-saw row 32 FULL, reviewed ep 026 lines 94, 142 | PASS (fact fix 1) |
| Q one share + nine more | specific vs market risk; diversification | row 191 FULL ep 027 lines 176-180; row 190 FULL ep 027; re-explained in 028 | PASS |
| Q why premium for market risk only | risk premium; specific vs market risk; beta (in answer) | row 71/187 FULL ep 026; row 191/192 FULL ep 027 line 184; beta row 137 FULL ep 014, reviewed ep 027 line 184, one-line cue in 028 | PASS |
| Sprint (t-distribution, risk premium, credit spread, specific risk, market risk) + basis points | as listed | rows 185, 71, 52, 191 FULL eps 025-027; basis point row 49 FULL ep 023, reviewed ep 025 line 12 | PASS |
| Q safe rate rises | safe rate; risk premium; discount-rate channel | row 63 FULL ep 006, re-explained ep 026 line 88 and Q4; row 187 FULL ep 026; row 169 FULL ep 020, reviewed ep 026 line 98 | PASS |
| Q index fund: one company vs whole market | fund; passive/index fund; specific vs market risk | rows 38, 41 FULL ep 004, re-explained in 028 Part two; row 191 FULL ep 027. (Answer for a mega-cap member would need market-cap weighting, row 105 LIGHT: fix 3 avoids it) | PASS (fact fix 3) |
| Q two ETFs (S&P + Nasdaq) | ETF; correlation; diversification depends on correlation | row 40 FULL ep 004, re-explained in 028; row 134 FULL ep 014, re-explained ep 027 line 158; row 190 FULL ep 027 line 168 | PASS |
| Interview: one excellent company | market vs specific risk; risk premium; index fund | rows 191, 192, 71, 41 FULL; all re-explained in 028 | PASS |
| Teaser (ep 029) | n/a | matches STATUS.md and ep 029 | PASS |

## "Not proven" objections (listed, they change nothing)

- Multi-factor view (Fama-French, APT; Merton 1987 on under-diversified investors; the idiosyncratic-volatility puzzle, Ang et al. 2006): some argue premiums reward several non-diversifiable risks, not only "the market". Ep 028's "market risk" is defined broadly (recession, rates), so it is fair at this level; W5 #4 (CAPM) can add the nuance.
- Interview model answer ignores the Buffett counter-view that ep 027 gave (concentration for someone who truly knows a few businesses), which is exactly the client's claim. Optional addition: "Some famous investors, like Warren Buffett, hold few companies, but they study them full time, and even he tells most people to own an index fund."
- "Market risk, which every share carries": some shares have very low beta; "nearly every share" would be more precise. Optional.
- The safe-rate link uses the ten-year yield as "that safe rate", while ep 026 said the yardstick is "usually a short-term government rate" (and that the choice matters). Ep 026 made the same link; consistent, but a careful listener may notice.
- Check 9 wording: beta is named without saying raw vs excess returns. No value is spoken, so it does not matter here; optionally add to notes.md "beta named conceptually, no value spoken" plus whether the eps 014/018 betas used raw or excess returns (not checked here).
- Slot D says "one key concept per lesson"; 028 asks two to three questions on eps 026/027. Within the spirit (all mechanism questions), not a rule break.
- Length 1,556 words vs WRITER.md 1,700 floor (see row 21).

## Round 2

Re-checked only the changed lines of script.txt.

| # | Changed line | Result |
|---|---|---|
| 1 | Line 17: "Fear of company defaults rises, and government bond yields stay about the same." Answer (spread widens, yield rises, price falls) is now correct under the stated condition. | PASS |
| 2 | Line 29: "In our round-number example from episode twenty-seven, ten shares already gave most of the benefit. Some researchers say you need thirty or more." Fair to Statman; at most two numbers per sentence. | PASS |
| 3 | Lines 83 and 87: "One typical company in it collapses." / "When a typical company collapses, the fund barely moves." Correct without needing market-cap weighting. | PASS |
| 4 | Line 7: "And remember the square root rule from episode fifteen: four times as much data halves the noise around an average." Cue matches row 144 ("Four times as much data halves the uncertainty"); two numerals. | PASS |
| 5 | Intro split: "...on Thursday, the third of December. It is the fourth of today's five episodes." At most two numbers per sentence. | PASS |

Round 2 verdict: PASS
