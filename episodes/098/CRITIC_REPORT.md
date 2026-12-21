# CRITIC REPORT, ep 098 (slot E: spaced review + Atlas card 3 "Common shares: what you really own")

Critic: fresh agent, 21 Dec 2026, about 02:50 Berlin. Read: script.txt, notes.md, LEDGER.md, meta.json, TAUGHT.md, ATLAS_PLAN.md, ATLAS_SCHEDULE.csv, and the original scripts 057, 058, 063, 064 for the review items. Time-boxed, so factual errors came first.

**Overall verdict: FIX. 0 FAIL, 2 script FIXes, 1 notes-only FIX.** Everything else PASS. The build stays blocked until the two script lines below are changed (CRITIC.md: any FIX blocks).

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L93 "England, for example, made it widely available by law in eighteen fifty-five." | The Limited Liability Act 1855 covered only companies with more than 25 members, excluded insurance companies, and did not cover Scotland. Limited liability became generally available with the Joint Stock Companies Act 1856, which applied UK-wide. The academic literature dates it to "1855/6". Sources: https://en.wikipedia.org/wiki/Limited_Liability_Act_1855 ; UEA thesis "The origins of the 1855/6 introduction of general limited liability in England" https://ueaeprints.uea.ac.uk/64258 ; Hansard 2 Aug 1855 https://api.parliament.uk/historic-hansard/commons/1855/aug/02/limited-liability-bill | **FIX** | Replace with: "Britain, for example, made it widely available by law in the mid eighteen-fifties." In notes.md, change the claim to "1855 Act (more than 25 members) and 1856 Joint Stock Companies Act (general, UK-wide)". |
| 2 | L99 "Owners elect the board, decide on dividends and approve big changes." | German companies have two boards. Shareholders at the annual meeting elect only the shareholder members of the supervisory board, and under co-determination employees elect the others. The supervisory board then appoints the management board (AktG § 119 (1) Nr. 1, § 101, § 84). The card frames this paragraph around Germany (L97, L101), so "elect the board" is wrong for the German case it describes. https://www.gesetze-im-internet.de/aktg/__119.html | **FIX** | Replace with: "Owners elect the board, in Germany the supervisory board that oversees the managers, decide on dividends and approve big changes." |
| 3 | L113 "Then many small investors started buying, and within about two weeks the price was above six dollars." | This reads as a cause of a market move (check 3). The fact is true and published, but notes.md gives no source for it. BNN Bloomberg, 8 Jun 2020, "Retail traders flout legal logic by buying up bankrupt stocks" https://www.bnnbloomberg.ca/retail-traders-flout-legal-logic-by-buying-up-bankrupt-stocks-1.1447480 ; Business Insider "Hertz skyrockets 825% since filing for bankruptcy as Robinhood traders pile in" https://www.businessinsider.in/stock-market/news/hertz-skyrockets-825-since-filing-for-bankruptcy-as-robinhood-traders-pile-in/articleshow/76222561.cms | **FIX (notes only; the script stays as it is)** | Add to notes.md under Hertz: "Retail buying as the driver of the June 2020 rise: BNN Bloomberg 8 Jun 2020 (URL above); Business Insider Jun 2020 (URL above)." |
| 4 | L93 "The Dutch East India Company, in sixteen-oh-two, is often called the first company to sell shares to the public." | The hedge "often called" is right. The VOC's 1602 public subscription is widely cited as the first. https://www.euronews.com/business/2025/04/13/how-a-dutch-trading-company-started-the-worlds-first-stock-exchange ; https://worldhistory.org/Dutch_East_India_Company ; Petram 2014 (notes) | PASS | — |
| 5 | L97 "In Germany, the annual meeting of shareholders then votes on that proposal." | AktG § 174 (1): the annual meeting decides on the use of the balance-sheet profit, bound by the adopted accounts. § 119 (1) Nr. 2. https://www.gesetze-im-internet.de/aktg/__174.html . "Not proven" note: under § 58 (2) management and supervisory board can already put up to half of the year's net profit into reserves before the meeting votes. That fits "the board might propose", so the line stays as it is. | PASS | — |
| 6 | L97 "A dividend is a choice, not a promise. A bond's coupon is a promise." | Standard (CFA L1 Equity: common shares carry no contractual dividend). | PASS | — |
| 7 | L99 "Usually, one share means one vote" | AktG § 12 (1), § 134 (1). "Usually" covers the § 135a exception. | PASS | — |
| 8 | L101 collective pool at the CSD, "you own your part of that pool" | Depotgesetz §§ 5, 6 (Girosammelverwahrung, co-ownership of the collective holding). https://www.gesetze-im-internet.de/depotg/__6.html | PASS | — |
| 9 | L89 / L119 "a loss that can never be bigger than what you paid" | True for fully paid shares, which is the normal case for listed shares. | PASS | — |
| 10 | L113 Hertz filed 22 May 2020; 40 cents during trading a few days later; above 6 dollars within about two weeks; sale of up to 500 m dollars; warning it could be worthless; SEC review; suspended 17 Jun | CNBC 17 Jun 2020: 40 cents intraday on 26 May; "more than $6 per share last Monday" (8 Jun); up to $500 m of common stock; "almost certain that the equity will become worthless"; SEC said it would review; sale "promptly suspended" in a Wednesday (17 Jun) filing. https://www.cnbc.com/amp/2020/06/17/hertz-halts-plan-to-sell-500-million-in-shares-after-sec-review.html . "Could well end up worthless" is fair to "almost certain". | PASS | — |
| 11 | L115 "In June twenty twenty-one, the court approved a plan that paid every creditor in full, in cash. Old shareholders got more than one billion dollars of value, by the company's count." | Hertz release 10 Jun 2021: "payment in cash in full to all creditors", existing shareholders "more than $1 billion of value". https://newsroom.hertz.com/press-releases/press-release-details/hertz-s-plan-of-reorganization-confirmed-by-bankruptcy-court-creditors-to-be-paid-in-full/ | PASS | — |
| 12 | L115 "Travel came back and used-car prices rose. The value of the business climbed above what it owed." | Sourced to the Hertz 10-K FY2021 in notes. "Not proven" note: competing equity bids (Knighthead/Certares/Apollo vs Centerbridge/Warburg/Dundon) also lifted what shareholders got. That changes nothing here. | PASS | — |
| 13 | L115 "In most bankruptcies, like Lehman Brothers in two thousand and eight, shareholders get nothing." | Lehman plan (effective 6 Mar 2012): LBHI stock cancelled; former equity gets no distribution unless all allowed claims in Classes 1 to 11 are paid in full, which did not happen. FINRA UPC notice https://www.finra.org/sites/default/files/UPCNotice/p125764.pdf ; Lehman 8-K https://www.sec.gov/Archives/edgar/containers/fix030/806085/000090951812000100/mm03-1212_8k.htm | PASS | — |
| 14 | L115 "Hertz shows the rule, not an exception to it" | Absolute priority rule: equity is paid only after creditors are paid in full. Fair. | PASS | — |
| 15 | L105 costs, "no seller's margin built in" | True for a directly held share. Not a risky retail product, so no balanced-framing block is needed (ATLAS_PLAN). | PASS | — |
| 16 | Review 1, L9-L15: 10 bn at 0.5% gives 50 m; 8 bn gives 40 m | Arithmetic is right. Matches TAUGHT row 13 (ep 001). | PASS | — |
| 17 | Review 2, L19-L25: horizon and liquidity | Matches row 297 (ep 056). A new example with the same mechanism. | PASS | — |
| 18 | Review 3, L29-L35: human capital, civil servant vs stockbroker | Matches row 299 and the ep 057 script ("ability to take risk"). | PASS | — |
| 19 | Review 4, L39-L45: 100,000 euros per person per bank; EdW 90% up to 20,000 euros; "as of this month" | Matches row 305 and the ep 058 script ("ninety percent of your claim, up to twenty thousand euros"). | PASS | — |
| 20 | Review 5, L49-L55: trust but verify, Madoff self-custody | Matches row 311 (ep 062). | PASS | — |
| 21 | Review 6, L59-L65: priority of transactions | Matches row 323 and the ep 063 script. | PASS | — |
| 22 | Review 7, L69-L75: Sharpe about 1.2 on excess returns; range about 0.2 to 2.2; four times longer record gives about half the width | Matches row 336 and the ep 064 script word for word. Excess returns are stated, as check 9 requires. | PASS | — |
| 23 | Check 7: at most two numbers per sentence, no spoken formulas | Densest sentences: L9 (10 bn, half a percent), L45 (90%, 20,000), L71 (three-year, 1.2), L75 (0.2, 2.2), L113 (22 May, 2020). Each has two or fewer. No formulas spoken. Results are stated, not worked. | PASS | — |
| 24 | Teaser L131 "dual-class shares" | ATLAS_SCHEDULE.csv row 13 is the next card. | PASS | — |
| 25 | Rules: ends "Educational, not financial advice."; no buy advice; no personal data | Yes. | PASS | — |
| 26 | Language and voice | "sixteen-oh-two", "S E C", "C F A" are spelled for the voice. No typos found. | PASS | — |

## Table 2: questions vs teaching (check 6)

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Review 1 Q (L11) | management fee as a % of assets | row 13 FULL, ep 001; re-explained L9 | PASS |
| Review 2 Q (L21) | time horizon, liquidity need | row 297 FULL, ep 056; cue L19 | PASS |
| Review 3 Q (L31) | human capital, ability to take risk | row 299 FULL, ep 057; cue L29 | PASS |
| Review 4 Q (L41) | deposit guarantee, investor compensation, cash as a claim | row 305 FULL, ep 058; cue L39 | PASS |
| Review 5 Q (L51) | independent custody, audit, too-smooth returns | row 311 FULL, ep 062; cue L49 | PASS |
| Review 6 Q (L61) | priority of transactions | row 323 FULL, ep 063; cue L59 | PASS |
| Review 7 Q (L71) | bootstrap range, Sharpe on excess returns | row 336 FULL, ep 064; cue L69 | PASS |
| Interview (L123) and model (L127) | residual claim, vote, limited liability, dividend not promised, chain of records, last in line | New rows in LEDGER: FULL in this card (L89, L93, L97, L113-L115); chain of records row 442 FULL (ep 090); claim priority FULL (ep 002/016) | PASS |
| Ledger grades | collective custody LIGHT, fund voting MENTIONED, risk list LIGHT | Grades are honest. None is needed for any question. | PASS |

## "Not proven" objections (change nothing)
- § 58 (2) AktG: reserves can be set aside before the annual meeting votes on the dividend (see #5).
- Hertz shareholders' recovery also reflected competing equity sponsor bids, not only travel and used-car prices (see #12).
- "Most bankruptcies" wipe out shareholders: true for Chapter 11 as a rule. No single statistic was checked.
- Counter-view (check 4): stakeholder-governance scholars (for example Lynn Stout, *The Shareholder Value Myth*, 2012) argue that shareholders are not the sole "residual claimants" or "owners" of the company in law. The card says "slice of ownership", which is the standard CFA framing and fine at level 1.

## Round 2 (fresh critic, 21 Dec 2026)
**Verdict: PASS.**
- #1 l.93 "Britain ... in the mid eighteen-fifties": covers the 1855 Act and the 1856 Act (UK-wide). notes.md updated. PASS.
- #2 l.99 "in Germany the supervisory board that oversees the managers": consistent with AktG § 119/101/84. notes.md states the shareholder-members nuance. The supervisory board is not quizzed. PASS.
- #3 notes.md Hertz retail-buying sources added (BNN Bloomberg, Business Insider). PASS.
- New lines: each sentence has at most 2 numbers, no formulas. meta.json "publish": false.
