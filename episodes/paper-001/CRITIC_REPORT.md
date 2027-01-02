# Critic report: paper-001 (Markowitz 1952), for Fri 8 Jan 2027
Fresh critic, Sat 2 Jan 2027, round 1. **Verdict: 24 PASS, 2 FIX, 0 FAIL. Blocked until both fixes are in.**

What I could and couldn't open: 7 fetches, some of them stored copies. The 1952 paper was read only through the fetch tool (the same efalken scan the writer used, asked new questions). HKUST failed, Masaryk came back empty, and direct download is blocked. So the quotes are confirmed by a second query of the **same** scan, not by a second copy or by eye.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Journal of Finance, March 1952, fifteen pages | pp. 77-91 | PASS | |
| 2 | Two stages; the paper covers the second | p. 77: "may be divided into two stages"; second stage "starts with the relevant beliefs" | PASS | |
| 3 | Highest-value rule leads to one share; rejected twice | Writer's quotes, pp. 77-78; fits the paper as I know it, not re-queried | PASS | |
| 4 | Averaging-out idea rejected | p. 79: "This presumption, that the law of large numbers applies to a portfolio of securities, cannot be accepted"; "too intercorrelated" | PASS | |
| 5 | E V rule; triangle, lines, ovals; three shares, then four | p. 87 confirmed for four securities (connected line segments from minimum variance to maximum expected return); pp. 82-86 rest on the writer's reading and my knowledge | PASS | |
| 6 | Nearly always spread, not always | p. 89: "almost all of which are diversified" | PASS | |
| 7 | Sixty railway shares; right kind, right reason | p. 89: "sixty different railway securities"; "the 'right kind' of diversification for the 'right reason'" | PASS | |
| 8 | Suits investing, not speculating; taste for gambling | p. 90: "investment behavior as distinguished from speculative behavior"; "propensity to gamble" | PASS | |
| 9 | Past results, then judgment; "another story" | p. 91: "Judgment should then be used in increasing or decreasing some of these"; "another story" | PASS | |
| 10 | No holding below zero | p. 81: "we will exclude negative values of the Xi (i.e., short sales)"; also p. 78 | PASS | |
| 11 | Jagannathan and Ma 2003: a wrong limit can still lower risk | NBER w8922 abstract page (tool's paraphrase): a no-negative-weights rule works like shrinking the large elements of the estimated covariance matrix, and can reduce risk even when the true best weights include negatives | PASS | |
| 12 | Kritzman, Page, Turkington 2010: long-run estimates can beat equal amounts | RePEc abstract page: optimised portfolios "usually outperform equally weighted portfolios"; 1/N's apparent edge is blamed on short rolling samples; 13 datasets, over 50,000 portfolios. "Can beat" is cautious enough | PASS | |
| 13 | "Two answers you haven't heard" | Neither paper appears in an earlier script. (company-003 names Kritzman and Turkington, but for a different 2026 paper) | PASS | |
| 14 | "Professional analysts still study it for their exams" | CFA Level III, 2026 reading and 2027 portfolio management outline, Principles of Asset Allocation: "describe and evaluate the use of mean–variance optimization in asset allocation" | PASS | |
| 15 | Forty shares as one big bet | ep 040, ep 061 | PASS | |
| 16 | Pointers to story-012, eps 027 and 035 | Scripts opened: each taught what is claimed; life story not retold | PASS | |
| 17 | Gate rows | 133, 134, 190, 191, 211, 212, 214, 216, 218 FULL; 219 FULL for the cap, which is all the script uses (blending is LIGHT) | PASS | |
| 18 | About 19% against 28% cancelled; two across about equals three within; both halves | Own script: 19.1 / 28.1; 19.6 against 19.1; 20.6 / 31.0 and 16.6 / 23.7 | PASS | |
| 19 | Robust to picks and periods? | See below: the gap in cancelling never disappears | PASS | |
| 20 | **"And there's a twist. The file has four drug companies..."** | The disclosure is true but too narrow. The **finished** groups of three swung the same on average: **23.6% a year within, 23.5% across**. From mid-2006 the mixed groups swung **more** (23.1% against 21.6%). The listener hears only 19 against 28 under the claim "protect you better". The cause is the mix of the sample: 4 of the 8 one-industry groups are drug companies (average share swing 24.6%, against 32.8% in the mixed groups). Counting each industry once gives 25.5% within, 23.5% across | **FIX** | Replace "The file has four drug companies. ... and what you spread matters too." with: "On average, the one-industry groups and the mixed groups ended up swinging about the same. Why? Half of the one-industry groups were drug companies, and those shares were calmer to begin with. They had less swing to cancel. So spreading across industries helps, but what you spread matters too." Add the figures in this row to notes.md |
| 21 | Crash of 2008: moved together more, protection shrank | Daily: correlation across 0.64 against 0.27; cancelled 12.8% against 27.0% over the whole period. Same in Feb-Apr 2020: 10.8% | PASS | |
| 22 | Limits of the data | The package says "solely for testing and example purposes", not "authoritative". The script says teaching file, not an official record, all survivors | PASS | |
| 23 | **notes.md: JM03, KPT10, CFA-AA "Not opened"; "Kenneth French industry files ... could not be downloaded here"** | Out of date: all three pages opened (rows 11, 12, 14). French's 12 industry portfolios ship inside the free package linearmodels 7.1 | **FIX** (notes only) | Mark JM03 and KPT10 "abstract page read by the critic through the fetch tool, 2 Jan 2027; paper not read", and CFA-AA "learning outcomes read, 2026 and 2027". Replace the French sentence with: "Kenneth French's site could not be downloaded. His 12 industry portfolios are in linearmodels 7.1 (monthly, 1949 to March 2017), but they hold whole industries, not single shares, so they can't compare same-industry with different-industry shares." |
| 24 | No later lesson's method | Optimisation is only defined; the law of large numbers gets one sentence because the paper uses it (RI-01 comes later) | PASS | |
| 25 | Teaser and dates | 8 and 15 Jan 2027 are Fridays; R002 is Sharpe 1964, "Which risk does the market pay you for?" | PASS | |
| 26 | Mechanics | 1,822 spoken words; no sentence above two numbers; 8 x pause 1, 1 x pause 30; correct last line | PASS | |

## Data check in detail (own script)
Share of swing cancelled, groups of three, same industry against different industries:

| Version | Same | Different |
|---|---|---|
| Weekly, full period | 19.1% | 28.1% |
| Daily / monthly | 19.0 / 18.7% | 27.0 / 29.0% |
| 1990-97, 1998-2005, 2006-13, 2014-22 | 20.0, 20.9, 15.6, 17.4% | 30.9, 31.0, 22.0, 24.7% |
| Leaving out each industry in turn | 18.4 to 20.8% | 27.5 to 28.8% |
| Without AMD and RRC | 18.3% | 27.5% |
| Three drug companies only | 20.3% | 28.2% |
| GE and UNH added, each its own industry | 19.1% | 27.7% |
| Every share scaled to the same swing | 19.3% | 29.5% |

These test other choices inside the same 20 survivors, not other companies.

**Better source:** linearmodels holds 12 industry portfolios from Kenneth French, 819 months, Jan 1949 to Mar 2017, no gaps. Average correlation 0.65. An equal mix of three industries cancels 12.4% of the swing, all twelve 17.4%. Industry baskets have already lost most single-company risk, so these numbers can't be set beside 19 and 28, and they don't test the railway claim. Keep the skfolio check, with row 20 fixed.

## Questions
| Question | Concepts needed | Where | Result |
|---|---|---|---|
| What did this paper show, and what is its main limit? | expected return, variance, moving together, inputs as beliefs | All in this episode; rows 209, 133, 216 FULL | PASS |

## Not proven (change nothing)
- Page 89 says "securities", which can include bonds; the script says "shares" throughout.
- The model answer runs a little over the "about 60 words" in PAPERS.md.
- Three papers and six researchers are named. CRITIC.md check 10 caps that at two for hard lessons, but this is not a lesson and PAPERS.md asks for later research.
- The course uses "swing" for volatility; here it also explains variance. The order of mixes is the same, so nothing is wrong.

## Round 2
Same critic role, fresh agent, 2 Jan 2027. Only changed lines and their neighbours checked, against round 1 and the evidence the main session fetched and passed on. No web fetches by me. 1,822 words; no sentence above two numbers.

| Row | Changed line | Result |
|---|---|---|
| 20 | "On average, the one-industry groups and the mixed groups ended up swinging about the same." | PASS: 23.6% against 23.5% |
| 20 | "Half of the one-industry groups were drug companies, and those shares were calmer to begin with." | PASS: 4 of 8; 24.6% against 32.8%. 32.8% less 28.1% cancelled gives 23.6%, so the figures fit |
| 20 | "So spreading across industries helps, but what you spread matters too." | PASS, agrees with the verdict ("did cancel more") |
| 23 | Notes: JM03, KPT10, CFA-AA, French data, added figures | PASS |
| - | Interview answer, meta.json | PASS, consistent |

Optional, notes only: the bullet "The twist: four drug companies swing 19.8%..." describes the old wording.

**Round 2 verdict: PASS.**
