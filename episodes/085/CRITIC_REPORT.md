# CRITIC REPORT: ep 085 (Fri 18 Dec 2026, slot E spaced review), round 1

**Verdict: FIX** (2 FIX, 0 FAIL, 6 NOTE)

Scope: script.txt and notes.md only. Checked against CRITIC.md checks 1 to 10, TAUGHT.md, the original lessons (eps 039, 040, 041, 043, 044, 045, 055), D/E and review scripts (042, 046, 059, 060, 061, 069, 079, 080, 084), and the rules in WRITER.md / CURRICULUM.md. No market data is used, so prices.csv was not needed (no spoken market numbers).

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L61: "And there is a second cost for the buyer's old owners: new shares mean each old share owns a smaller slice. That's dilution, and it is only fine if what was bought is worth more than the slice given away." | Check 1 (simplification that becomes wrong). In this question's scenario the buyer **overpaid**, so what was bought is worth less than the slice given away by definition. Dilution is not a *second*, extra cost on top of the overpayment loss; it is the channel through which the old owners carry their part of that same loss in the share deal. "Second cost" invites double counting. Ep 045 L55 frames dilution as a cost whose harm depends on value bought vs slice given, not as an additional loss. | FIX | Replace with: "For the buyer's old owners, the loss in the share deal shows up as dilution: new shares mean each old share owns a smaller slice. That's only fine if what was bought is worth more than the slice given away, and after an overpayment it isn't." |
| 2 | L61: "That's why paying in shares shares the risk." | Check 8 (language/TTS). "shares shares" reads like a typo and the voice will stutter on it. Recap L75 already uses the clean form. | FIX | Replace with: "That's why paying in shares spreads the risk to the sellers." |
| 3 | L5 to L11, item 1 (Sharpe, rare disasters; Goetzmann and three co-authors, 2007) | Fact: Goetzmann, Ingersoll, Spiegel, Welch, "Portfolio Performance Manipulation and Manipulation-Proof Performance Measures", Review of Financial Studies 20(5), 2007: four authors, shows Sharpe can be raised by selling tail risk (e.g. out-of-the-money puts) without skill. Matches ep 039 L47. Sharpe described as return above the safe rate per unit of swing (check 9 satisfied: excess return stated). | PASS | — |
| 4 | L15 to L21, item 2 (factor, exposure, power company and rates) | Matches ep 040 L7 and L9 (definition, "a bit like a bond"). Rates up, price down = negative exposure: correct. | PASS (see NOTE B) | — |
| 5 | L25 to L31, item 3 (Vanguard model starts from today's conditions; expensive shares shift whole range down) | Matches ep 041 L33 verbatim in substance; "garbage in" idea from ep 041 L29 supports "inputs matter more than the number of simulations". Price-vs-return link cued (row 187, also reviewed in E 080). | PASS | — |
| 6 | L35 to L41, item 4 (arithmetic of active management, size-independent) | Matches ep 043 L65 (Sharpe 1991 arithmetic). The claim "does not care how big each group is" is correct under the standard arithmetic. | PASS (see NOTE C) | — |
| 7 | L45 to L51, item 5 (history VaR cannot show a day worse than its worst; stress tests, 2008 replay or rate jump) | Matches ep 044 L51 and L59; bootstrap link = row 173 (ep 021), cued in the line itself. Definition at L45 is copied from ep 044 L67 recap. | PASS (see NOTE D) | — |
| 8 | L55 to L57, item 6 set-up (Disney and Pixar; cash, shares or both) | Ep 045 L17, L19: Disney paid entirely in its own shares, announced 24 Jan 2006 (public record). Nothing numeric restated. | PASS | — |
| 9 | L65 to L71, item 7 (Bloomberg and LSEG Workspace among the biggest; same screen; edge is judgment) | Matches ep 055 L69 and recap L81. LSEG Workspace replaced Eikon (row 291). | PASS | — |
| 10 | L1: "Friday, the eighteenth of December", "episode eighty-one" is the first episode of the day; Atlas cards return "once the block on how markets really work is finished" | 18 Dec 2026 is a Friday; ep 081 L1 confirms Fri 18 Dec week review. CURRICULUM.md L78: W7 = "How markets really work"; STATUS: first card after W7 #8. | PASS | — |
| 11 | Numbers per sentence (check 7) | Max two numbers per sentence everywhere (L1 "eighty-five ... eighteenth"; L1 "thirty-nine to fifty-five"). No formulas, no worked arithmetic. | PASS | — |
| 12 | Ending and rules (check 10) | Ends "Educational, not financial advice." No buy/sell advice, no personal data. | PASS | — |

## Check 6: questions vs TAUGHT.md

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| 1 Crash-insurance Sharpe | Sharpe ratio; swing/volatility; rare-disaster flattering | row 125 FULL ep039; row 116 FULL ep011; row 241 FULL ep039 L47; re-explained L5 and L11 | PASS |
| 2 Power company, rate jump | factor, exposure (row 246 FULL ep040 L9); beta (row 137 FULL); rates vs steady payouts/bond see-saw (row 32 FULL) | re-explained L15, L21 | PASS |
| 3 Expensive shares, simulation range | Monte Carlo (row 170 FULL); start-from-today ranges (row 256 FULL ep041 L33); price vs expected return (row 187 FULL, reviewed E 080) | re-explained L25, cued L31 | PASS |
| 4 Index funds big, active must win? | arithmetic of active management, costs (row 261 FULL ep043 L65) | re-explained L35 | PASS |
| 5 VaR from history | VaR (row 126 FULL ep044); history method (row 264 FULL); bootstrap limit (row 173 FULL ep021, cued in line); stress test (row 139 FULL ep044 L59) | re-explained L45, L51 | PASS |
| 6 Cash vs shares overpay | acquisition, payment forms (row 266 FULL); paying in shares shares risk, dilution (row 269 FULL ep045 L51, L55) | re-explained L55, L61 | PASS (after FIX 1) |
| 7 Same terminal | terminal (row 291 FULL); edge is judgment (row 293 FULL ep055 L69); efficiency (row 258 FULL) | re-explained L65, L71 | PASS |

Full-concept rule: every item re-explains, then quizzes, a FULL row matching the notes (241, 246, 256, 261, 264, 269, 293). No item uses a first-round E concept again (E 061 used 242, 251, 253, 260).

Overlap checks:
- **D 084 (same day, mock interview)**: questions on misrepresentation/dissociation, IPO/Aramco, designated sponsors, dark pools, best execution/PFOF. No overlap with items 1 to 7. (084 Q1 model answer mentions a past return vs a promise; unrelated to any item.)
- **D 079**: trading costs on news days, iceberg orders, PFOF, investment note, herding, primary source. No overlap.
- **E 080**: eps 025, 026, 027, 032, 035, 036, 037 (data before story, risk premium via price, diversification floor, volume, adding a wilder asset, alpha vs beta, churn). Item 3 uses row 187 only as a cue: allowed.
- **D 069 (14 Dec)**: network effect and expected shortfall, both correctly excluded. 069 Q37 (rival screen half price) is a different question from item 7.
- Wording vs earlier D/E: no repeat found (grep of 042, 046, 059, 060, 061, 069, 079, 080). See NOTE A for a near-repeat of a lesson quiz.

## NOTEs (optional, do not block)

- **NOTE A (item 1 wording).** L7 is very close to the original lesson quiz, ep 039 L83 Q2: "A strategy collects a small fee every month and has tiny swings, but once in many years it loses a fortune. Why can its Sharpe ratio look excellent?" and to ep 044 Q4 (L99). Not a D/E repeat, so not a rule breach, but a listener may recall the answer rather than the mechanism. Optional replacement for L7: "Here is a mechanism question. Two funds show the same high Sharpe ratio over five calm years. One owns a wide spread of shares. The other collects a small fee every month for promising to pay out if markets crash. Why is the same number not telling the same story?" (The answer at L11 still fits; optionally start it "Because the ratio only sees the swings that have already happened.")
- **NOTE B (item 2 answer).** The question mentions "borrows a lot", but the answer uses only the steady-payout channel. Ep 040 also gave only "a bit like a bond", so not adding a debt-cost mechanism is consistent with teaching. Optional clarity: L21 "a steady payout looks less attractive" → "a steady payout looks less attractive next to bonds that now pay more". Also L17 has the same template as ep 040 Q1 ("Oil jumps by surprise ... and why?"); acceptable since the example differs.
- **NOTE C (item 4, strongest counter-view, check 4).** Lasse Heje Pedersen, "Sharpening the Arithmetic of Active Management" (Financial Analysts Journal, 2018) argues that index investors must also trade (index changes, new listings, share issues), so the arithmetic holds only approximately and active managers as a group can add some value. The script's claim is fine for a review, but L41 drops the "about" used at L35. Optional: L41 "also earns the market's return before costs" → "also earns about the market's return before costs". Also L41 "Some will beat it, but only if others lag by the same amount" is strictly a before-costs statement; optional: "Some will beat it, but only because others lag behind."
- **NOTE D (item 5 definition).** L45 "a loss line ... that says how often a loss should be crossed" is copied from ep 044's recap but slightly loose (the line itself is what should rarely be crossed). Optional, closer to ep 044 L15: "Value at risk is a loss line that should be crossed only rarely, over a set period, at a set confidence level."
- **NOTE E (teaser, L77).** "On Monday it continues with older lessons, in order." From Mon 21 Dec the 30 and 90 day rule starts (WRITER.md L24; ep 001 turns 30 days old), so Monday is not simply a continuation in order. Optional: "On Monday, a new rhythm starts: lessons from about a month ago come back first."
- **NOTE F (14-day rule).** Eps 039 to 055 (7 to 11 Dec) are all under 14 days old on 18 Dec. STATUS.md L108 explicitly schedules them, and STATUS.md L136 records an open question to Ehsan on the 14-day exception, so this is not flagged as a breach; it stays Ehsan's call.

## Not proven objections (change nothing)
- Historical-simulation VaR applied to a portfolio with options could, after full revaluation, show a loss on today's portfolio larger than any loss the old portfolio actually had; but it still cannot produce a market move worse than the worst one in its data, which is what L51 means.
- A surprise rate jump usually moves the whole market too, so "a day when the market as a whole is calm" is a stylised case; it follows the ep 040 lesson wording.

## Round 2 (fresh critic, 17 Dec 2026)

**Verdict: FIX** (1 FIX, 0 FAIL). Re-checked only the lines changed in "Round 1 fixes" (L7, L11, L21, L41, L45, L61, L77).

| # | Line | Check and evidence | Result | Exact fix |
|---|---|---|---|---|
| R2-1 | L11: "Its real risk is a rare crash, when it must pay out a huge loss. The first fund's swings are already in its number. Until that day arrives, the danger is not in the numbers." | Check 8 (language), new problem from the NOTE A rewrite. The inserted sentence about the first fund sits between "a rare crash" and "Until that day arrives", so "that day" now follows a sentence about the share fund and loses its antecedent; by ear it sounds as if the share fund's danger is hidden. | FIX | Replace those three sentences with: "Its real risk is a rare crash, when it must pay out a huge loss. Until that day arrives, the danger is not in the numbers. The first fund is different: its swings are already in its number." |
| R2-2 | FIX 1 (L61 dilution) | Dilution now framed as the channel of the same overpayment loss, not a second cost; "and after an overpayment it isn't" is correct by the question's set-up. Consistent with ep 045 L55. | PASS | — |
| R2-3 | FIX 2 (L61 "spreads the risk to the sellers") | "shares shares" gone; reads cleanly for TTS; matches recap L75. | PASS | — |
| R2-4 | L7 / L11 question rewrite (NOTE A) | Two funds, one number per sentence ("five calm years"); answer still matches ep 039 L47 and Goetzmann, Ingersoll, Spiegel, Welch (RFS 2007). Only issue is R2-1. | PASS | — |
| R2-5 | L21 "next to bonds that now pay more" | Matches ep 040 "a bit like a bond" and row 32 (rates vs bond prices, FULL). | PASS | — |
| R2-6 | L41 "about the market's return", "only because others lag behind" | Consistent with L35 and Pedersen (FAJ 2018); no numbers. | PASS | — |
| R2-7 | L45 VaR definition | Matches ep 044 L15 ("a loss that should be exceeded only rarely, over a set period, with a set level of confidence"). | PASS | — |
| R2-8 | L77 teaser | WRITER.md (slot E): from 21 Dec the 30 and 90 day rule applies (ep 001 first turns 30 days old). "Lessons from about a month ago come back first" is accurate. | PASS | — |
| R2-9 | Whole script: numbers per sentence, formulas, ending | Max two numbers per sentence; no spoken formulas; ends "Educational, not financial advice." No market numbers, so prices.csv not needed. | PASS | — |

No other new problems found.
