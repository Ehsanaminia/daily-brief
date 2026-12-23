# Critic report: ep 111 (Replay 1: Sharpe and friends, slowly), 23 Dec 2026, round 1

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Doubling fund A: "twice the extra return, ten points, and twice the swing, twenty..." | Numbers right (2x8 - 3 = 13%, swing 20). But four numbers in one sentence plus an addition chain (check 7), and the script never says here that the Sharpe ratio stays the same. Step three ("You've just seen...") and quiz Q2 both depend on that. | FIX | "Now you have twice the extra return, ten points, and twice the swing, twenty. Together with the safe rate, that's about thirteen percent. The same swing as fund B, and two points more." -> "Now the extra return doubles, and the swing doubles too. So the Sharpe ratio stays the same. You swing as much as fund B, but you earn about thirteen percent, two points more." |
| 2 | M-squared: "On paper, you add borrowed money... You've just seen that this doesn't change the Sharpe ratio." | The result only holds when borrowing at the safe rate; not stated at this point. "Just seen" refers to step one, a full step earlier, and mixing with cash was never shown. | FIX | "On paper, you add borrowed money. How do you calm down a wild fund? On paper, you mix it with a safe investment. You've just seen that this doesn't change the Sharpe ratio." -> "On paper, you borrow at the safe rate and buy more of it. How do you calm down a wild fund? On paper, you mix it with a safe investment. As in step one, the extra return and the swing change together, so the Sharpe ratio stays the same." |
| 3 | Real Sharpe ratios | Recomputed from S and T-bill lists, n = 10 each: 2010-2019 mean excess 13.45, SD 12.10, 1.11; 2000-2009 mean excess -1.61, SD 21.22, -0.08. "Almost no return": the decade lost about 9% in total. | PASS | |
| 4 | Job offers, funds A and B | 600/300 = 2; 800/800 = 1; 5/10 = 0.5; 8/20 = 0.4 | PASS | |
| 5 | M-squared examples | 3 + 0.5 x 16 = 11, market 9, gap 2; swing 2 to 16 = 8 times, 7 borrowed per 1 own; the script says the safe-rate loan is unrealistic | PASS | |
| 6 | Definitions | Compared with ep 039 and standard CFA L1 / Bodie, Kane, Marcus definitions (from knowledge, not re-fetched). All four agree; excess returns stated in script ("Extra") and notes. | PASS | |
| 7 | Misleading cases | Sharpe: period and short record. Sortino: no bad year yet, so almost no denominator. Treynor: low beta, 40% swing, sole holding. M-squared: 7 to 1 borrowing. All correct. | PASS | |
| 8 | Treynor example | Extra 6 with beta 1 vs 1.5: 6 vs 4, first is better | PASS | |
| 9 | Check 9 | Ten observations: no range or test spoken; "even ten years are a short time" is fair | PASS | |
| 10 | Check 10 and replay rule | Nothing new taught, examples differ from ep 039, picture for each idea, checkpoint, recap, no researcher named | PASS | |
| 11 | Rules | No buy advice, no personal data, closing line present, teaser matches WRITER.md (Replay 2 on 25 Dec) | PASS | |

| Question | Concepts needed | TAUGHT.md grade and episode | Result |
|---|---|---|---|
| Checkpoint | Sharpe 125, short record 185 | FULL 039, FULL 025; answer explained on the spot | PASS |
| Interview | 125, 137 beta, 244, 245, short record | FULL 039, 014, 039, 039, 025; re-explained here | PASS |
| Q1 | 125 | FULL 039, re-explained | PASS |
| Q2 | 240 | FULL 039; re-explained here once fix 1 is in | PASS after fix 1 |
| Q3 | 244, 137 | FULL 039, 014, re-explained | PASS |
| Q4 | 245 | FULL 039, re-explained | PASS |

## Not proven / no change required
- Sortino's two examples are in words, without round numbers. They are clear and correct.
- wc counts 2,090 words including pause tags, above the 1,700 to 1,900 guide. Accepted as the cost of a slow replay; the writer may trim.
- Counter-view: Sharpe can also mislead through hidden crash risk and smoothed prices (ep 039). Leaving them out keeps the load low.

OVERALL: FIX (2 items). No FAIL.

## Round 2 (23 Dec 2026, changed lines only): PASS
- Rows 1 and 2 applied. Two numbers at most per sentence, no spoken sum; "As in step one" now refers to something really said; Q2 matches.
