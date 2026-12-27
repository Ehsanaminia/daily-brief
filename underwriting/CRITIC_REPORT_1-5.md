# Critic report: UW-1 to UW-5 (27 Dec 2026)
Result: **blocked**. 6 FAIL, 16 FIX. Line numbers are those of `script.txt`. Pages were read through a page-reading tool (partly stored copies), not as original files.

## UW-1: 0 FAIL, 2 FIX
| Line quote | Why, with source | Result | Exact replacement text |
|---|---|---|---|
| L17 "The pot pays for the one house that burns." | The pot holds exactly the average loss. With 1,000 separate houses and one fire a year on average, two or more burn in about one year in four (Poisson: 1 - 2/e = 26%), and the pot is empty. The next paragraph says the total is close to the average | FIX | "The pot pays for the one house that burns. In some years two will burn, so a real insurer keeps a reserve as well. But a disaster for one family becomes a small bill for everyone." (replaces the paragraph's last two sentences) |
| L7 "Insurers are among the biggest investors in the world." | No source in notes.md (CRITIC.md: every claim needs one). I didn't find a page I could read that states it | FIX | Add a source with a figure to notes.md (start with the [IAIS Global Insurance Market Report 2025](https://www.iais.org/uploads/2025/12/Global-Insurance-Market-Report-2025.pdf), which I have not opened), or say: "Insurers invest huge amounts of their customers' money." |

## UW-2: 1 FAIL, 3 FIX
| Line quote | Why, with source | Result | Exact replacement text |
|---|---|---|---|
| L31 "its worst moments came from outside its core business, or from weak control" | Contradicts L19. Insuring SS factories in concentration camps **was** core business: fire and marine policies ([Allianz history](https://www.allianz.com/en/about-us/company/history/allianz-in-the-nazi-era/world-war-ii.html)). The line plays down the darkest chapter | FAIL | "So in short: the company grew by following the risks of its time. Its darkest chapter was its business with the Nazi regime. And its two expensive modern lessons came from a bank and from a fund unit, not from insurance." |
| L53 "about five percent of the group's business volume" | "Business volume" is never explained, but L55, quiz question 1, the model answer and the FULL row "Volume is not profit" all need it | FIX | Insert before "In twenty twenty-five, asset management": "Business volume is, roughly, all the money that customers pay in: premiums, savings and fees." |
| L19 "If you ever speak about the history of this company, don't skip this part." | Speaks to the listener instead of telling the history | FIX | "It belongs in any honest history of this company." |
| L93 "In an interview, say "they describe themselves as", and you're on safe ground." | Same: make it a general rule | FIX | "When a company praises itself, say "they describe themselves as", and you're on safe ground." |

## UW-3: 2 FAIL, 4 FIX
| Line quote | Why, with source | Result | Exact replacement text |
|---|---|---|---|
| L91 "the company raised its goal for the whole year to about eighteen and a half billion" | The figure is 18.6, and notes.md says so. It is also only the **upper end** of the range (originally 17.4 plus or minus 1) that was raised ([Allianz, 12 Nov 2026](https://www.allianz.com/en/mediacenter/news/media-releases/financials/261112-3q-2026-earnings-release.html)) | FAIL | "In November, the company raised the upper end of its target for the whole year to about eighteen point six billion." |
| L47 "So is one of them three times as clever?" | 100 - 73.5 = 26.5 and 100 - 88.9 = 11.1. That is 2.4 times ([Munich Re](https://www.munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2026/media-release-2026-02-26.en.html)) | FAIL | "So is one of them more than twice as clever?" |
| L47 "Twenty twenty-five was quiet." | Not for the world: insured catastrophe losses were about 108 bn dollars, in line with the ten-year average and well above the thirty-year one ([Munich Re](https://www.munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2026/natural-disaster-figures-2025.en.html)). Munich Re's own major losses were low: 9.4% against an expected 17% | FIX | "In twenty twenty-five, Munich Re had far fewer large losses than it expects." |
| L45 "The change came from the sky." | Too absolute. Allianz says "mainly", partly offset by a higher run-off result. The underlying (undiscounted attritional) loss ratio also got worse, 71.6 against 70.5, partly from British subsidence claims ([analyst presentation](https://www.allianz.com/content/dam/onemarketing/azcom/Allianz_com/investor-relations/en/results/2026-3q/3q-2026-analyst-presentation-allianz.pdf)) | FIX | "The company itself says the change came mainly from the sky." |
| L25 "Of every hundred euros, about sixty-eight went on claims, and about twenty-four on costs." | Three numbers in one sentence (check 7) | FIX | "Of every hundred euros, about sixty-eight went on claims. Costs took about twenty-four more." |
| L75 "We'll meet this again in two days." | Two days later is UW-5, which doesn't price capital. UW-6 does, on Monday (L19 there) | FIX | "We'll meet this again on Monday." |

## UW-4: 2 FAIL, 4 FIX
| Line quote | Why, with source | Result | Exact replacement text |
|---|---|---|---|
| L75 "In the third quarter, that unit even shrank, by about five percent. That can be a good sign. If you refuse to follow the price all the way down, you lose some customers." | Wrong cause implied. Allianz's own reason is different: "Lower top-line driven by ART (Alternative Risk Transfer) business due to high volumes in PY" ([analyst presentation](https://www.allianz.com/content/dam/onemarketing/azcom/Allianz_com/investor-relations/en/results/2026-3q/3q-2026-analyst-presentation-allianz.pdf), p. B13). Rate pressure is only an additional remark there | FAIL | "In the third quarter, that unit even shrank, by about five percent. The company says the main reason was a special line of business that had been unusually large the year before. In general, though, shrinking in a soft market can be a good sign. If you refuse to follow the price all the way down, you lose some customers." |
| L47 "A factory in Brazil has damage of ten million. The local policy covers six. The master policy can add the other four." | Brazil is a wrong choice for the case that **works**. Overseas insurers generally can't write insurance there without a local company and a licence ([Chambers, Brazil 2026](https://chambers.com/practice-guides/guides/insurance-reinsurance-2026/brazil/law-and-practice)). It belongs to the case that breaks | FAIL | "A factory in Spain has damage of ten million. The local policy covers six. The master policy can add the other four. Now the example where it breaks. In some countries, such as Brazil, a foreign insurer generally isn't allowed to insure a local company directly." (then go on with "Then the master policy may have to pay...") |
| L47, notes.md | The payment to the parent has no source. The cited CMS article doesn't cover it | FIX | Add to notes.md: "If local law forbids paying the subsidiary, the policyholder (parent) is paid instead, financial interest clause: https://howdengroup.com/uk-en/finc-clauses" and the Chambers link above. Change "Brazil loss" to "Spain loss" in the made-up list |
| L79 "you know the price today, and the cost only years later" | Not true for all lines: a fire claim is known quickly. UW-6 teaches exactly this difference | FIX | "you know the price today, and often the real cost only years later" |
| L95 "for example medium-sized firms, or special knowledge" | The lesson never says that prices for medium-sized firms still pay. Mid corp is only LIGHT, so the model answer uses something untaught (check 6) | FIX | "and look for areas where the price still pays for the risk, even if that means growing more slowly." |
| L85 "A X A" | The name is said as one word, not as letters | FIX | "Axa" |

## UW-5: 1 FAIL, 3 FIX
| Line quote | Why, with source | Result | Exact replacement text |
|---|---|---|---|
| L45 "It's the largest loss you'd reasonably expect, with the protection working." and L53 "With working sprinklers, you expect a bad fire to cost about ten million." | "Everything works" is the **normal** loss expectancy, NLE. For the probable maximum loss, one sprinkler system is out ([Risk & Insurance](https://riskandinsurance.com/6-fire-loss-scenarios-to-review-before-its-too-late/)), or the main fire protection fails ([WTW](https://wtwco.com/en-my/insights/2022/03/the-great-confusion-in-loss-estimation)). The cited CAS paper says nothing about protection. "Companies use these terms differently" doesn't cover this: neither source uses the script's version | FAIL | L45: "It's the largest loss you'd reasonably expect. One thing may go wrong, for example one sprinkler line is out of order, but the rest of the protection holds." L53: "If most of the protection holds, you expect a bad fire to cost about ten million." Add both links to notes.md |
| L49 "The normal case tells you about the price." | The first picture isn't the normal case; it's a rare, bad fire. UW-6 builds the price from average claims, not from this number | FIX | "The first picture helps you with the price, together with the small claims of an average year. The ugly one tells you how much of this risk you can afford to carry." |
| L63 "Oakline has two halls, with fifty metres of empty ground between them." | L3 says "It has one big building". A listener will think they misheard | FIX | "Imagine Oakline had two halls instead of one, with fifty metres of empty ground between them." |
| L77 "...the insurer may be able to step back from the contract." | Core is right, but a condition is missing: the insurer's rights exist only if it warned the customer separately, in text form ([section 19(5) VVG](https://dejure.org/gesetze/VVG/19.html.)). And the law asks for "Textform", not a signed letter | FIX | "...the insurer may be able to step back from the contract, as long as it warned the customer about this beforehand. And "in writing" can simply mean an email." |

## PASS
- **UW-1:** Lloyd's coffee house (first mentioned 1688, tables, ship owners and captains); Berkshire float about 176 bn and underwriting profit 7,258 m dollars after tax; ten houses, "a hundred times"; 95 and 110 examples; adverse selection; Monday 4 January; valley returns in UW-8.
- **UW-2:** founding date, founders, Berlin listing 1895; Munich 1949; Dresdner Bank price and sale; East German insurer, A G F, PIMCO; SS factory policies; 2022 guilty plea and over 5 bn dollars; segment, region and staff shares; about 2.2 trillion; Interbrand, eighth year; S&P AA (positive outlook, 23 Oct 2026).
- **UW-3:** 92.2 / 68.3 / 23.9; third quarter 93.8 against 91.9, catastrophes 5.1 against 0.3; Munich Re 73.5, 80.1 and ERGO 88.9; Solvency II 219%; 17.4 bn, 186.9 bn, nine months 14.1 bn (record); dividend 17.10 and 15.40; checkpoint 95 - 10 = 85.
- **UW-4:** July 2023, 17.3 bn premium in 2025; mix 29/24/12/35; four competitors; Marsh -5%, -10%, +6%, ninth quarter; renewal prices -5.7%; the cycle chain is walked through in the lesson.
- **UW-5:** COPE; duty limited to facts asked for, before the contract; withdrawal only for intent or gross negligence (section 19(1) to (3)); no question, no breach of section 19; 40 + 15 = 55.
- **All five:** apart from the rows above, quiz and interview questions use taught ideas, no untaught chains, no buying advice, correct weekdays, closing line present.

## Not proven (change nothing)
- UW-2 L55, "A big part of that volume is customers' savings": plausible, but no source in notes.md. I didn't confirm it.
- UW-2 L93, "leading property and casualty insurer in the world": notes.md cites the annual report without a link. I couldn't reopen it.
- UW-2 L19 leaves out the life insurance of Jewish customers, which was expropriated by the state with insurers having to report and pay over the money ([Allianz](https://www.allianz.com/en/about-us/company/history/allianz-in-the-nazi-era/insurance-expropriation.html)). What is said is correct; one more sentence would be fairer.
- UW-2: the fact sheet doesn't label which regional shares are volume and which are profit. The writer's reading fits the segment figures.
- UW-1 L45: the price of two hundred only fits if there are equally many careful and careless workshops.
- UW-5: Oakline is probably a "large risk" (section [210 VVG](https://www.gesetze-im-internet.de/vvg_2008/__210.html): two of 6.6 m balance sheet, 13.6 m sales, 250 staff). The contract may then change the section 19 rules.
- Length: about 1,360 to 1,470 words a script, below the 1,700 to 1,900 in WRITER.md section 3. PLAN.md doesn't mention an exception; the coordinator should confirm it is intended.

## Round 2 (27 Dec 2026, changed lines only)
| Episode | Result | Exact fix |
|---|---|---|
| UW-1 | PASS | |
| UW-2 | 1 FIX, wording only | L19, last sentence: after the new sentences, "It belongs in any honest history" seems to point to the archive. Replace with: "This chapter belongs in any honest history of the company." The added sentence on life insurance is correct ([Allianz](https://www.allianz.com/en/about-us/company/history/allianz-in-the-nazi-era/insurance-expropriation.html)) |
| UW-3 | PASS | |
| UW-4 | PASS | |
| UW-5 | PASS (script, notes, and checklist in meta.json) | |

All 6 FAIL and 16 FIX rows of round 1 are resolved. The shorter length is now a rule in PLAN.md, so that objection is closed. Once the UW-2 sentence is replaced as written, UW-2 is PASS too; no further check is needed.
