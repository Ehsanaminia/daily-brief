# CRITIC_REPORT: S017, Nokia: paper mill, phone king, network company (Tue 12 Jan 2027)
Critic: fresh agent, 26 Dec 2026, round 1. Checks: CRITIC.md 1-5 and 7-10 (check 6 not applicable), STORIES.md sections 2-5 and 7, stories/TOPICS.md rows S017/S027.

How sources were read: 12 page fetches (the full budget), all through a tool that returns extracts, not whole pages. "Title only" = seen as a search result, not opened. "Writer's reading" = the writer opened it; not re-fetched here.
- Opened: 2025 Form 20-F (first 100,000 characters); Q4/full-year 2025 release (company text as republished on stockopedia.com); 2002 and 2015 Forms 20-F (first part); Engadget memo page; Vuori and Huy PDF (two parts); Microsoft release of 3 Sep 2013; Aalto record for Lamberg et al.; Fierce Network, 18 Nov 2026.
- Opened but no figures in the extract: Nokia Q4 2025 factsheet, Nokia annual report 2023.

Mechanical: count.py = 1,828 words; `[pause 60]` once; correct last line; no digits; model retelling 103 words; meta.json valid JSON. 12 Jan 2027 is a Tuesday and 13 Jan a Wednesday. Sentence-by-sentence number pass: no sentence above two.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "For twenty twenty-five ... nearly twenty billion euros"; less than half of 2007 | **Settled.** Net sales EUR 19,889 m: 2025 Form 20-F https://www.sec.gov/Archives/edgar/data/924613/000162828026015034/nok-20251231.htm and the Q4 2025 release https://www.stockopedia.com/share-prices/nokia-oyj-NYQ:NOK/news/reg-nokia-corporation-financial-report-for-q4-2025-and-full-year-2025-urn:newsml:reuters.com:20260129:nGNEnGl3n . 19,889 / 51,058 = 39% | PASS (script) | |
| 2 | notes.md table: 2025 row | Reported operating profit EUR 885 m, comparable 2,024 m (Q4 2025 release, same URL; the 20-F extract was cut before the accounts) | FIX (notes) | Row: "2025 / 19,889 / 885 / 20-F 2025 (sales); Q4 2025 release (operating profit; comparable 2,024)". Replace source [FY25] and delete weak point 1 |
| 3 | "That gave it a stake of just under three percent", in a chapter dated "as of late December twenty twenty-six" | True in 2025 (writer's reading of [NVDA], 2.90%) but out of date. Nvidia sold 93.53 m of about 166 m shares in July-September 2026, leaving just under 73 m, about 1.25%: https://www.fierce-network.com/wireless/nvidia-sold-over-half-its-stake-nokia-analysts-arent-panicking (cites Nvidia's SEC filing; also title only at datacenterdynamics.com and inderes.dk) | FAIL | "That gave it a stake of just under three percent. But by the end of September twenty twenty-six, it had sold more than half of those shares, according to press reports on its filing." Add the source and correct weak point 8 in notes |
| 4 | "The crown did not come back." (after the memo and Lumia, 2011) | Wrong order. The script's crown is "the world's biggest maker of mobile phones", and Nokia still held it: 29% of all phones in 2010 against Samsung's 18% (Vuori and Huy, Table 1). Samsung passed it in Q1 2012 (title only: https://www.eweek.com/mobile/samsung-ends-nokia-s-14-year-reign-as-global-mobile-phone-leader/) | FIX | "The partnership did not turn things round." |
| 5 | "And the top did not see how far behind the software really was." | Too strong. The paper says top managers feared that admitting Symbian's inferiority would hurt sales, so they knew part of it; they believed the system could be fixed quickly. https://mycourses.aalto.fi/pluginfile.php/898294/mod_folder/content/0/VuoriHuy.pdf | FIX | "And the top stayed too hopeful about how quickly the software could be fixed." |
| 6 | Interviews done "when people already knew how the story ended" | Interviews ran Nov 2012 to Feb 2014 (paper); the Microsoft deal came only in Sept 2013, so the first ones were before the ending | FIX | "And the interviews were done from late two thousand twelve, when people already knew the phones were in deep trouble." |
| 7 | "Now the other side": only the authors' own caveat | Check 4. A peer-reviewed study disagrees directly: Lamberg, Lubinaitė, Ojala, Tikkanen, "The curse of agility", Business History 63(4), 2021, 574-605. Its abstract argues for studying choices about technology and organisation rather than attributes like fear or hubris: https://aaltodoc.aalto.fi/items/5b67a57a-8af3-4d66-b92f-3568ce10cd30 (abstract read, not the full text) | FIX | Replace "The study also quotes a plain technical problem:" with "Another team, led by Juha-Antti Lamberg, argued in the journal Business History that researchers should look at Nokia's choices about technology and organisation, rather than at fear. And the fear study itself quotes a plain technical problem:". Then: "So fear, choices, old software and strong rivals may all have played a part." |
| 8 | "The full table of numbers is in the show notes." | The table has gaps, so it is not full. STORIES.md section 4 asks for the full year-by-year table | FIX | "A table of the yearly numbers is in the show notes." Fill the rows under "Table rows" below; keep the rest marked as gaps |
| 9 | Closing source line | Must cover fix 7 and fix 3 | FIX | "Today's facts come from Nokia's annual reports and company releases; Microsoft's release of September two thousand thirteen; the studies by Vuori and Huy and by Lamberg and colleagues; the memo as published by Engadget; and press reports on Nvidia's stake." |
| 10 | Length after fixes 3-9 | 1,897 words, over the 1,850 limit | FIX | Cut five passages: "As the phones went out of one door, the networks came fully in through another." / "Pressure goes down, and false comfort comes back up." / "So here are views, with names on them." / "The numbers showed a champion." (next sentence stays "But two thousand seven was also...") / "Someone who watched only sales would have missed most of the story." Simulated total: 1848 words |
| 11 | 1865 mill, Nokia River; 1967 merger; businesses sold 1989-1996; telecoms as core | 2002 Form 20-F, Item 4.A: "a wood pulp mill founded in 1865 which took its name from the nearby Nokia River"; "formed in 1967 through the merger of three Finnish companies"; list of nine businesses matches. https://www.sec.gov/Archives/edgar/data/0000924613/000104746903004309/a2101704z20-f.htm | PASS | |
| 12 | First GSM call 1991, Nokia equipment and network | Same filing: "the first GSM call was made with a Nokia phone over the Nokia-built network of Radiolinja". Date 1 July 1991 in several search titles | PASS | |
| 13 | Dataquest: number one vendor for 1998 | Release title says exactly this: https://tech-insider.org/mobile/research/1999/0208.html (title only) | PASS | |
| 14 | Sales and operating profit 1998-2012 and 2016 | Rounding agrees with the notes table. The filings are the writer's reading, not re-fetched | PASS | |
| 15 | 38% of phones, about half then about a third of smartphones | Vuori and Huy, Table 1: 38% (49%) in 2007, 34% of smartphones in 2010 | PASS | |
| 16 | Memo: leak, authenticity, three quotes | Engadget: "He decided to jump."; "The first iPhone shipped in 2007, and we still don't have a product that is close to their experience."; "The battle of devices has now become a war of ecosystems" (the memo's sentence goes on). "can't vouch for the authenticity", then "multiple trusted sources". The fire is in the memo, so "The platform is burning" is fair. https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/ | PASS | |
| 17 | 76 interviews; who feared whom; the caveat quote | Paper: 76 interviews with top and middle managers, engineers, external experts; external against internal fear; "we do not claim that fear was the only factor contributing to Nokia's decline" | PASS | |
| 18 | Microsoft deal | Microsoft release: EUR 3.79 bn + 1.65 bn = 5.44 bn; "substantially all"; 10-year patent licence; about 32,000 people; "almost 50 percent" of 2012 net sales. https://news.microsoft.com/source/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/ | PASS | |
| 19 | Partnership Feb 2011; closing Apr 2014; Siemens stake Aug 2013; Alcatel-Lucent Jan 2016 | Not re-fetched. The company release titles in notes.md support each event and date | PASS | |
| 20 | Infinera Feb 2025; Hotard named Feb 2025 | 2025 Form 20-F: Infinera completed 28 Feb 2025; Hotard announced Feb 2025, in office 1 Apr 2025. Intel background: title only | PASS | |
| 21 | AI and cloud sales more than doubled, one eighth of the total | 631 / 279 = 2.26; 631 / 5,154 = 12.2%. The Q3 2026 filing is the writer's reading | PASS | |
| 22 | 2007 has the highest sales and profit "in our table" | True of every row, including the new ones, and correctly limited to the table | PASS | |
| 23 | Course links | Network effect: 055/script.txt line 45. Survivorship bias: 017/script.txt line 17. Both already played; no forward course link | PASS | |
| 24 | Tell it back, teaser | Model uses only facts told and each key word once. Teaser matches TOPICS.md row S027 | PASS | |
| 25 | Language, teaching, fairness, shares | Conglomerate, standard, operating profit, ecosystem and optical are explained. Elop and Hotard treated neutrally. Restaurant scene labelled as the writer's own. No view on the shares; nothing personal | PASS | |

## Table rows for notes.md
Sourced:
| Year | Net sales | Operating profit | Source |
|---|---|---|---|
| 2014 | 11,762 | 1,412 | 2015 Form 20-F, continuing operations: https://www.sec.gov/Archives/edgar/data/924613/000119312516526767/d18283d20f.htm |
| 2015 | 12,499 | 1,688 | same |
| 2024 | 19,220 | 1,970 | comparative column in the Q4 2025 release (URL in row 1); check against the 2024 report, https://nokia.com/system/files/2025-01/nokia_results_2024_q4.pdf (not opened) |
| 2025 | 19,889 | 885 | see rows 1 and 2 |

Still missing: 2013 and 2018-2023. No figure was read in a source, so none is given.

## Not proven (change nothing)
- "The world's first G S M call" rests on Nokia's own filing and history page. Adding "by Nokia's own account" would be safer but is optional.
- "Study covers two thousand five to two thousand ten" and the Symbian "antiquated architecture" quote: writer's reading, not re-checked.
- 2009 operating profit (1,197) was below 2010's. "By two thousand ten, it was about two billion" is still correct.
- Search titles also report planned job cuts and executive departures at Nokia in late 2026. Not opened, and the script says nothing that they contradict.

Round 1 verdict: BLOCKED. 1 FAIL (row 3) and 8 FIX (rows 2 and 4-10; row 2 is notes only). The 2025 figures are settled and the spoken sales line is correct.

## Round 2
Critic: fresh agent, 26 Dec 2026. Only the changed lines were re-checked. Three page fetches used, all on the new table rows (2018-2023); the other rows rest on the round-1 reading.

| Round-1 row | Check | Result |
|---|---|---|
| 2 Notes, 2025 row | 19,889 / 885, comparable 2,024: matches round 1; weak point 1 closed | PASS |
| 3 Nvidia stake | Applied; "it" clearly means Nvidia; 93.53 m of about 166 m is more than half; notes row and source added | PASS |
| 4 "The partnership did not turn things round." | Applied; follows the Lumia paragraph correctly | PASS |
| 5, 6 Software; interview dates | Applied; both agree with the paper as read in round 1 | PASS |
| 7 Lamberg team | Applied and attributed; the closing sentence covers all four factors; notes say "abstract only" | PASS |
| 8 Table wording and rows | 2014-2015 match round 1. 2018-2019, 2020-2021 and 2022-2023 match Nokia's Q4 2019, Q4 2021 and Q4 2023 releases (opened): 22,563 / (59); 23,315 / 485; 21,852 / 885; 22,202 / 2,158; 24,911 / 2,318; 22,258 / 1,688. Only 2013 is missing, and it is marked. 2007 is still the highest in both columns | PASS |
| 9 Closing sources | Applied | PASS |
| 10 Cuts | All five made; no broken link in the text around them | PASS |
| Numbers, retelling, length | At most two numbers in each changed sentence; retelling uses told facts only; 1,846 words | PASS |

Optional, not blocking: meta.json says "Two views on why the phones lost"; with Lamberg added, "Several views on why the phones lost" is closer. The [FY25] source line in notes.md has its links in a muddled order.

Round 2 verdict: PASS
