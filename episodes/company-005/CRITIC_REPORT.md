# CRITIC REPORT: P005 "Apple part 2: the business today" (round 1, 27 Dec 2026)

Critic: a fresh agent that did not write the script. 15 page fetches tried (14 opened, Law360 refused), plus web searches.

## Verdict: BLOCKED until fixed (2 FAIL, 8 FIX). The five numbers all hold.
Length: 1,832 spoken words now; 1,841 with every replacement below applied (tested on a copy, each old sentence matches once).

## Must change
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Recap vs P004 and history | Contradicts P004, which says that in 2020 Apple moved its Macs from Intel to its own chips. Apple's first own-design phone/tablet chip, the A4, came in early 2010 under Jobs (MIT Technology Review and CNBC, both 2 Feb 2010, search headlines and dates). So Apple did not start under Cook. | FAIL | OLD: "Tim Cook takes over from Jobs, and Apple starts designing its own chips." NEW: "Tim Cook takes over from Jobs, and Apple moves its Macs to chips of its own design." |
| 2 | No named competitor (COMPANY_FILE section 4, item 4) | Omdia, 15 Oct 2026, Q3 2026: Samsung 23%, Apple 22%, Xiaomi 12%. IDC agrees on the order (9to5Mac, iThinkDifferent headlines: Apple trails Samsung by 500,000 phones). The old last sentence is what to cut. | FIX | OLD: "So most of the devices sold in the world are not Apple's. Its buyers can choose something else." NEW: "So most of the devices sold in the world are not Apple's. In phones, the main rival is Samsung. The research firm Omdia ranked it just ahead of Apple, by phones shipped, in the third quarter of last year." |
| 3 | Micron: 'a long agreement' | Apple newsroom, 16 Dec 2026: expanded partnership; the page states no agreement term, only that production should begin in 2028 and last beyond 2030. | FIX | OLD: "In December, the two companies announced a long agreement. Micron" NEW: "In December, the two companies announced a bigger partnership. Micron" |
| 4 | Ripple map: 'the region around it' (K3) | No source in notes.md for an effect on the region, right after 'we only draw lines that a source confirms'. | FIX | OLD: "So here the ripple reaches a factory, and the region around it." NEW: "So here the ripple reaches a factory." |
| 5 | Lender's view: debt and cash in the present tense (K1) | 80,111m debt and 136,935m cash and investments are 26 Sep 2026 figures. Apple then sold 7.5bn of notes, priced 5 Nov (Mac Observer, 8 Nov 2026). Conclusion still holds, but it needs a date. | FIX | OLD: "Apple is in that position. Its debt is smaller than one year's profit. And it holds more in cash and investments than it owes to lenders." NEW: "Apple was in that position in late September. Its debt was smaller than one year's profit. And it held more in cash and investments than it owed to lenders." |
| 6 | 'when Apple was preparing to borrow more' | The sale was priced on 5 Nov, the date of the S&P report, and settled on 9 Nov. | FIX | OLD: "That was reported in early November, when Apple was preparing to borrow more." NEW: "That was reported in early November, when Apple borrowed more." |
| 7 | Epic at the Supreme Court | 9to5Mac, 2 Nov 2026: the Court reviews only the contempt ruling, not the commission question. The Ninth Circuit overturned the blanket commission ban; the amount goes back to the district court. As written, listeners will think the Court decides the commission. | FAIL | OLD: "An appeals court agreed that Apple had disobeyed, but reversed parts of the order. Apple disagrees, and the Supreme Court has taken the case. The hearing is planned for this Monday, the eleventh of January." NEW: "An appeals court agreed that Apple had disobeyed, but overturned the total ban on a commission. Now the Supreme Court will review only whether Apple disobeyed, not the commission itself. The hearing is planned for this Monday, the eleventh of January." |
| 8 | EU: 'Apple is appealing' (as of) | Latest status found is sec-api.io on the 10-K, 4 Nov 2026: 'appealed'. In August Apple also said its new terms resolve its disagreements with the Commission over business terms (Irish Examiner, 19 Aug 2026). No page found that says the fine appeal was withdrawn, or that it is still running today. | FIX | OLD: "regulators fined Apple over App Store rules, and Apple is appealing." NEW: "regulators fined Apple over App Store rules, and Apple has appealed." |
| 9 | 'that's where services earn their money' | Too broad: the script itself counts Google's payments in services, and they don't come from App Store rules. | FIX | OLD: "And that's where services earn their money." NEW: "And that's where services earn part of their money." |
| 10 | Supplier 'hurt long before that' | Unsourced prediction, and it contradicts the sentence before it ('the owners would be hurt first'). Cutting it also keeps the length in range. | FIX | OLD: "And, as the ripple map shows, a supplier that lives from one customer could be hurt long before that." NEW: (delete) |

If words run short, delete "Notice the pattern." (3 words).

## Verified
| # | Claim or line | Check and source | Result |
|---|---|---|---|
| 11 | Sales about 480bn; growth about 15% | Apple Q4 FY2026 statements: 478,834m vs 416,161m = +15.06%. 27 Sep 2025 to 26 Sep 2026 is 52 weeks, and the year before also had 52, so no extra week flatters growth | PASS |
| 12 | Margin about 28 | 132,175 / 478,834 = 27.6% | PASS |
| 13 | Operating cash about 145bn | 145,097m | PASS |
| 14 | Debt about 80bn, below one year's profit, below cash and investments | 1,997 + 9,906 + 68,208 = 80,111m; profit 132,175m; cash and investments 136,935m, all at 26 Sep 2026 | PASS (wording: items 5, 6) |
| 15 | iPhone over half; services about a quarter; most extra sales from iPhone | 53.1%; 25.8%; 44,512 of 62,673 = 71% | PASS |
| 16 | Services keep about twice as much per dollar | From the statements directly: services 76.2%, products 39.3% | PASS |
| 17 | Greater China about a sixth, fastest growing | 17.2%; +28.0%, next is Rest of Asia Pacific +18.3% | PASS |
| 18 | About 60% through other sellers; own shops, website, sales teams | FY2026 10-K: indirect "accounted for approximately 60% of total net sales"; direct = retail and online stores and direct sales force | PASS |
| 19 | Google's payments are inside services | 10-K, Advertising (a services line): "include third-party licensing arrangements". This closes the open point in notes.md | PASS |
| 20 | Minority market share; memory pressure to intensify | 10-K, same wording | PASS |
| 21 | Tariff refunds | Results release, 2 Nov 2026: gross margin 47.9% "including a favorable impact of approximately 1 percentage point from tariff refunds" | PASS |
| 22 | S&P AA+ | Second report found: Mac Observer, 8 Nov 2026: "Moody's rates the deal Aaa and S&P rates it AA+, both with a stable outlook." Agrees with Foreks. S&P's own page not opened | PASS, keep it |
| 23 | Cirrus Logic, about nine of ten dollars | Annual report, year ended 28 Mar 2026: Apple "approximately 91 percent, 89 percent and 87 percent" of net sales in 2026, 2025, 2024 | PASS |
| 24 | Micron: Apple's modems, Virginia, from 2028 | Apple newsroom, 16 Dec 2026 | PASS (wording: item 3) |
| 25 | Supreme Court hearing Monday 11 January | Court's own January 2027 calendar lists 25-1311 under Monday, January 11 | PASS |
| 26 | DOJ case | Mac Observer, 12 Sep 2026: dismissal denied 30 Jun 2025, "no trial date has been set", talks reported in July and unconfirmed. Search on 27 Dec found nothing newer | PASS |
| 27 | Google appeal hearing in January | PYMNTS, 4 Nov 2026, and a Law360 headline ("DC Circ. Tees Up Google, Meta Cases For January Arguments"). Exact day not found | PASS |
| 28 | EU fees since October | Irish Examiner, 19 Aug 2026: effective 1 October | PASS |
| 29 | Next results date | No Apple announcement found. For the January 2026 report, press covered the date on 6 January, so re-check just before air | PASS |
| 30 | "the very first week of the course" | ep 002 (24 Nov): "Shareholders are paid last". ep 003 (25 Nov): "lenders are paid before shareholders". Add ep 003 to notes.md | PASS |
| 31 | P004 consistency | Ternus since September, Cook executive chairman, about 8% of the index, services: all agree. Only item 1 differs | PASS except item 1 |
| 32 | K2, K5, K6, K7, K8 | Five numbers; no view on the shares; no forward lesson links; IVV 7.92%; no Stories retelling; teaser matches SCHEDULE.csv | PASS |
| 33 | Tell it back | Asks what, how, one risk; the answer gives the same three, from this episode | PASS |

## Check 6
Not applicable: Company File episodes are not quizzed.

## Notes (change nothing in the script)
- notes.md: record items 16, 19, 22 and 25 with their better sources, and the Omdia page for item 2.
- Cirrus: notes.md quotes "could significantly reduce our sales and our profitability". The fetch returned only a paraphrase of that risk factor, so the exact quote is not re-verified. The script's wording is a fair paraphrase.

## Not proven
- "Cirrus Logic feels it at once": the filing supports the dependence, not the speed.
- "The strongest published case" is the writer's judgement.
- Current state of Apple's appeal against the EUR 500m fine, after November.
- S&P's own page, the 10-K's Legal Proceedings and MD&A: not read in the original.

## Round 2 (27 Dec 2026)
Verdict: **FIX (1 script line, 6 notes lines)**. Fresh critic; changed lines checked, whole script read once.

Round-1 items 1 to 6 and 8 to 10 are resolved. Item 7 is only partly resolved: SCOTUSblog (re-opened) gives the granted question as whether contempt can rest on an injunction's "spirit", limited to Question 1. The Court is reviewing that legal test, not simply "whether Apple disobeyed". Several older notes.md lines still contradict the new script. P004 and P005 agree on the Mac chips, Ternus, Cook, the index weight and sales (479, said as about 480).

Length 1839 spoken words, 1849 with the script fix; final line exact; meta.json valid.

Exact replacements:
- script.txt
  - Old: Now the Supreme Court will review only whether Apple disobeyed, not the commission itself.
  - New: Now the Supreme Court will decide one question: can breaking the spirit of an order count as disobeying it? It won't set the commission.
- notes.md
  - Old: No rival is named: no market-share page was fetched
  - New: Main rival Samsung: Omdia, see the changes section below
- notes.md
  - Old: S&P AA+; preparing to borrow more
  - New: S&P AA+; Apple borrowed more in early November
- notes.md
  - Old: | EU fine, under appeal |
  - New: | EU fine, Apple has appealed |
- notes.md
  - Old: Agreement for modem memory, production from 2028
  - New: Bigger partnership: modem memory, production from 2028
- notes.md
  - Old: Skyworks, Qorvo, phone rivals.
  - New: Skyworks, Qorvo.
- notes.md
  - Old: Pages not fetched (15-fetch limit), so not spoken.
  - New: The Omdia page was opened after round 1 and is now spoken; the IDC page was not.

Writer, 27 Dec 2026: the round-2 fixes above were applied word for word (critic's exact text). No third round.
