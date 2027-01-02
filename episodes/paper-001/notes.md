# R001 (The Paper, slot R): Markowitz 1952, "Portfolio Selection"
Date: Fri 8 Jan 2027. Written Sat 2 Jan 2027. Not a lesson: no TAUGHT.md rows, never quizzed.

## Copy read, and how
- [M52] Markowitz, H. (1952), "Portfolio Selection", *Journal of Finance* 7(1), March 1952, 77-91. Copy: http://www.efalken.com/LowVolClassics/markowitz_JF1952.pdf (scan of the journal version on a private finance site, not a university page).
- **How it was read: NOT a full read by eye.** The web-fetch tool read the PDF and answered two sets of questions, with page numbers and short quotes. The PDF could not be downloaded, so pdftotext was not possible. University copies tried: HKUST (fetch failed), Masaryk (empty text), USP (wrong page). The Temple University file of the same name is a different text (about the 1990 Nobel prize).
- Page numbers below are those the tool gave; not checked by eye.

## Gate: TAUGHT.md rows, all FULL (checked 2 Jan 2027)
133 covariance (ep 014); 134 correlation (ep 014); 190 mixing cuts swing (ep 027); 191 specific and market risk, the floor (ep 027); 211 mixes bend into a curve (ep 035); 212 minimum-variance mix (ep 035); 214 efficient frontier (ep 035). Also used: 216 optimiser and errors, 218 equal weights, 219 limits on holdings (ep 035), all FULL.

## Overlap
- story-012 told the life, the library, Friedman, Roy, semi-variance and the 50/50 savings: one pointer only.
- ep 027: the floor. ep 035: frontier, Michaud 1989, DeMiguel et al. 2009, Damodaran mixes: pointed back to in two sentences, names not repeated.
- The data check is new: no earlier episode compared shares within one industry with shares across industries.

## Other sources
- [JM03] Jagannathan, R. and Ma, T. (2003), "Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps", *Journal of Finance* 58(4). Abstract page read by the critic through the fetch tool, 2 Jan 2027; paper not read.
- [KPT10] Kritzman, M., Page, S. and Turkington, D. (2010), "In Defense of Optimization: The Fallacy of 1/N", *Financial Analysts Journal* 66(2), 31-39. https://rpc.cfainstitute.org/research/financial-analysts-journal/2010/in-defense-of-optimization-the-fallacy-of-1n . Abstract page read by the critic, 2 Jan 2027; paper not read. Before that: title and address seen in search results; the argument as summarised in the ep 035 critic report ("optimisation with sensible long-run inputs beats 1/N").
- [CFA-AA] CFA Institute refresher reading, "Principles of Asset Allocation" (2026). https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/principles-asset-allocation Learning outcomes read by the critic, 2026 and 2027.
- [DATA] `sp500_dataset.csv.gz` in the free Python package skfolio 1.18.13 (PyPI). Opened and computed with `data/check.py`.

## Claims
| Script | Source | Exact figure and rounding |
|---|---|---|
| Journal of Finance, March 1952, fifteen pages | M52 | pp. 77-91 |
| The rule: highest discounted value of expected returns; leads to one share; never prefers a spread mix | M52 pp. 77-78 | "the investor places all his funds in the security with the greatest discounted value" (p. 78). If several tie, any of them or any mix of them will do |
| The rule came from the theory of the time | M52 p. 77 fn 1 (Williams 1938) and fn 2 (Hicks 1939) | |
| Rejected as explanation and as guide | M52 p. 77 | the tool's quote reads "maximum", probably a scan error for "maxim" |
| The averaging-out idea (law of large numbers) rejected; returns too intercorrelated; spreading can't remove all variance | M52 p. 79 (fn 5 cites Williams pp. 68-69) | insurer and forest: our picture |
| Floor, market risk | ep 027 script | |
| No market data, no test | M52, whole paper, as reported by the tool | |
| Two stages; the paper covers only the second | M52 p. 77 | cooking: our picture |
| E V rule: expected return wanted, variance unwanted; variance is spread around the average | M52 pp. 77, 82, 89 | |
| Triangle; straight lines of equal expected return; ovals of equal variance; path of connected straight pieces to the highest-return share | M52 pp. 83-87 | isomean lines, isovariance ellipses. "Main example": centre inside the triangle. Table and walking map: our pictures |
| Three shares, then four | M52 pp. 79, 87-88 | the general case is not derived |
| Efficient mixes = efficient frontier | M52 p. 82; ep 035 script | |
| The investor picks the point on the path | M52 p. 82 | |
| Best mixes almost always spread; one share could win | M52 p. 89 | "almost all of which are diversified" |
| Sixty railway shares against a mix of railways, utilities, mining, manufacturing; same industry does badly together; avoid high covariances | M52 p. 89 | |
| Covariance wording | ep 014 script (row 133) | |
| "Right kind" for the "right reason" | M52 p. 89 | |
| Fits investing better than speculating; taste for gambling | M52 p. 90 | third moment (skewness), "a propensity to gamble"; lottery ticket: our example |
| Past results plus judgment; better methods can be found; "another story" | M52 p. 91 | |
| Small errors mislead the computer; equal amounts hard to beat | ep 035 script (Michaud 1989; DeMiguel et al. 2009) | |
| No holdings below zero | M52 pp. 78, 81 | short sales excluded |
| Jagannathan and Ma: such a limit can lower risk even when wrong | JM03 (abstract) | bed rail: our picture; "keeps the computer from acting fully on a wrong estimate" = ep 035's mechanism (row 219) |
| Kritzman, Page, Turkington: blame inputs, long-run estimates, can beat equal amounts | KPT10 (abstract) | |
| The debate is mostly about stage one | our reading | |
| Still a well-known starting method; studied for analyst exams | CFA-AA (learning outcomes) | |
| Risk report: what moves together; forty shares as one big bet | ep 040 script and notes (CFA Level II, multifactor models) | illustration |
| Committee question | our suggestion, built on M52 p. 77 | |
| Data check numbers | DATA | next section |
| Next: Sharpe 1964 | papers/SCHEDULE.csv R002 | |

## Data check
Run: `pip download skfolio==1.18.13 --no-deps`, unzip, then `python3 -I data/check.py <path>/sp500_dataset.csv.gz`.
Why this file: Kenneth French's site could not be downloaded. His 12 industry portfolios are in linearmodels 7.1 (monthly, 1949 to March 2017), but they hold whole industries, not single shares, so they can't compare same-industry with different-industry shares, and News Lab has no industries or single shares.
Method: weekly returns (Friday to Friday), 2 Jan 1990 to 28 Dec 2022, 1,721 weeks; equal parts. Swing = standard deviation. "Cancelled" = 1 minus (swing of the mix / average swing of its parts). All possible groups, averaged.
Industries (our grouping): drugs JNJ, LLY, MRK, PFE; energy CVX, XOM, RRC; technology AAPL, AMD, MSFT; household goods KO, PEP, PG; retail BBY, HD, WMT; banks BAC, JPM. GE and UNH left out because each stands alone in its industry.

| | Same industry | Different industries |
|---|---|---|
| Two shares, cancelled | 13.3% (19 pairs) | 19.6% (134 pairs) |
| Three shares, cancelled | **19.1%** (8 groups) | **28.1%** (528 groups) |
| Three shares, 1990 to mid-2006 | 20.6% | 31.0% |
| Three shares, mid-2006 to 2022 | 16.6% | 23.7% |
| Average correlation, weekly | 0.48 | 0.25 |
| Average correlation, daily, whole period | 0.48 | 0.27 |
| Average correlation, daily, Sep to Dec 2008 | 0.76 | 0.64 |

- Two across (19.6%) against three within (19.1%): "about as much".
- The best same-industry three (technology) cancelled 23.8%, still below the cross-industry average.
- The twist: four drug companies swing 19.8% a year, with 19.8% cancelled; the average four from four industries swing 22.0%, with 33.1% cancelled (1,161 groups).
Limits: the package says the data is only for testing and examples and is not authoritative; 18 chosen survivors; banks have no group of three; groups overlap, so they are not separate tests and no significance is claimed. This is not a new study.

## Weak points for the critic
1. Read M52 pp. 77-79 and 89-91 by eye if any copy opens. Page numbers rest on the fetch tool.
2. JM03 and KPT10: only the abstracts were read; they support the script.
3. CFA-AA: only the learning outcomes were read.
4. The data file has no independent check.


Critic round 1 addition (finished groups of three, average yearly swing): one industry 23.6%, different industries 23.5%; since mid-2006 21.6% against 23.1%. Four of the eight one-industry groups are drug companies (average single-share swing 24.6%, against 32.8% in the mixed groups).
