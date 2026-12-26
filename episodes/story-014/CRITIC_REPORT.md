# CRITIC_REPORT: S014, BioNTech: from start-up to vaccine, and back (Tue 5 Jan 2027)
Critic: fresh agent, 26 Dec 2026, round 1. Checks: CRITIC.md 1-5 and 7-10 (check 6 not applicable), STORIES.md sections 2-5 and 7.
How checked: 12 page fetches (the limit), read as tool extracts: [FB] Fierce Biotech 11 Dec 2026; [ARIFE] BioNTech statement 11 Dec 2026; [OEL] BioNTech release 3 Aug 2026 (BioSpace copy); [CVAC] BioNTech release 18 Dec 2025 (Nasdaq copy); [PFE]; [FY21]; [FY25]; [Q326]; [HIST]; [FP] Fierce Pharma 28 Sep 2026; Finviz on the closures; one redirect with no content. Everything marked "search" was seen only as a search-result title and address, not opened.
Not re-fetched: FY20, 20F20, FY23, the BMS release, MedlinePlus.
Mechanical: 1,833 spoken words; `[pause 60]` present; no digits; last line correct; 5 Jan 2027 is a Tuesday; meta.json is valid JSON.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "As of mid-December, the two founders were still due to leave in February." | Out of date. Both left the Management Board on 30 November 2026: search title "BioNTech completes new leadership team - Sahin and Türeci left the Executive Board on 30 November 2026" (https://www.bionity.com/en/news/1190485/biontech-completes-new-leadership-team.html); same in dpa/ARIVA 30 Nov, Investing.com and others. [FB] does say "due to leave the company in February", which conflicts or refers to something else (e.g. employment), so it cannot carry the line | FAIL | See the replacement under #2 |
| 2 | "The next chief executive is to be Guido Oelkers, who comes from the drug maker Sobi." | Right person, but the start date is now known and falls six days after the episode: 11 January 2027. Company Form 6-K, file name "form6-kgostrtdate17dec2026" (https://www.sec.gov/Archives/edgar/data/1776985/000177698526000091/form6-kgostrtdate17dec2026.htm, search, not opened); date in several headlines, e.g. https://www.tipranks.com/news/company-announcements/biontech-announces-guido-oelkers-to-assume-ceo-role-on-january-11-2027. The August release said "by February 1, 2027, at the latest" [OEL] | FIX | Replace from "In December, that plan changed." to the end of the paragraph with: "At the end of November, both left BioNTech's management board. In December, the plan changed. The two companies said they had "mutually agreed" not to go ahead with their deal. As of mid-December, the next chief executive, Guido Oelkers from the drug maker Sobi, was due to start on the eleventh of January." |
| 3 | meta.json: "the founders' planned departure (as of mid-December 2026)" | Same error as #1 | FIX | "and the founders' departure from the management board (as of mid-December 2026)". Also correct the two leadership rows and weak point 3 in notes.md, and add the 6-Ks |
| 4 | "Notice who is on which side now. In twenty twenty, the big partner paid first. Now BioNTech had billions of its own..." | Implies the roles had swapped. They had not: in 2025 the big partner again paid at the start (1.5 billion dollars, said two sentences earlier) | FIX | "This time, BioNTech already had billions of its own. It still chose to share the risk." |
| 5 | "it bought CureVac ... for about one and a quarter billion dollars" | Amount right, but it was an all-share deal valued at about that when announced on 12 June 2025 (search: https://www.fiercebiotech.com/biotech/biontech-buys-german-mrna-vaccine-peer-curevac-12b-all-stock-deal; https://www.globenewswire.com/news-release/2025/06/12/3098162/0/en/BioNTech-Announces-Strategic-Transaction-to-Acquire-CureVac-in-Public-Exchange-Offer.html). In an episode about spending a cash pile, "bought for" sounds like cash | FIX | "The same year, it bought CureVac, another German mRNA company, in a share deal valued at about one and a quarter billion dollars." |
| 6 | CureVac bought in 2025 | [CVAC]: closing announced 18 Dec 2025, about 86.75% tendered; the rest expected January 2026 | PASS | |
| 7 | "mutually agreed" | [ARIFE]: "mutually agreed that they will not proceed with the previously reported potential transaction" | PASS | Cite the company statement in notes.md: https://www.biontech.com/int/en/home/mediaroom/news/statements/2026/12/Update-on-Discussions-with-Arife-SE.html |
| 8 | March 2026 announcement of a new mRNA company; licensed technology | [FY25] (10 March 2026); [FB] calls it a licensing deal | PASS | |
| 9 | Founded 2008, three founders; mRNA since the mid 1990s, overlooked; 180 million dollars, Strüngmanns; 2012 trial | [HIST] | PASS | |
| 10 | Nasdaq listing 2019 | [HIST]; BioNTech pricing release Oct 2019 (search) | PASS | |
| 11 | 2019 revenue, loss, R&D; losses in every year but one; Marburg bought autumn 2020; first mRNA vaccine approved or authorised; quote "Prior to this, we had not sold..." | Match notes.md; rounding right. Not re-fetched | PASS (not re-fetched) | |
| 12 | 9 April 2020 terms: 185 million, equal split, Pfizer funds first, repayment later, "at risk" | [PFE]: 72 cash + 113 equity; "share development costs equally"; "fund 100 percent"; "at risk" used for manufacturing, as in the script | PASS | |
| 13 | Project Lightspeed; within ten months | [HIST] | PASS | |
| 14 | 2021: 2.6 billion doses; about 19 billion revenue; profit over 10 billion | [FY21]: 18,976.7; 10,292.5 | PASS | |
| 15 | Share of profit booked net; cash under 2 billion; over 12 billion owed because of the delay | [FY21]: 1,692.7; 12,381.7; "temporal offset of more than one calendar quarter" | PASS | |
| 16 | 2022 and 2023 figures; write-downs about 900 million, "one reason" | Match notes.md; hedge kept. Not re-fetched | PASS (not re-fetched) | |
| 17 | 2024 loss; 2025 revenue, loss, adjusted loss; legal proceedings a large part; R&D about nine times 2019 | [FY25]: -665.3; 2,869.9; -1,136.1; -117.1; 789.5 legal; 2,104.9 / 226.5 = 9.3 | PASS | |
| 18 | BMS: 1.5 billion at the start, 2 billion fixed, about half and half | Matches notes.md; partnership and upfront confirmed by search titles. Not re-fetched | PASS (not re-fetched) | |
| 19 | Closures: three German sites without buyers, Marburg start of 2028, demand | [FP]: Tübingen end 2027, Marburg start 2028, Idar-Oberstein end 2028; sharp drop in demand | PASS | |
| 20 | Q3 2026 profit, nine-month loss, about 16 billion | [Q326]: +184.5; -1,168.2; 16,163.8 | PASS | |
| 21 | Special dividend proposed; buybacks | [FY21]; [Q326] | PASS | |
| 22 | mRNA in plain words | Correct: instructions for a protein, then broken down. No medical advice, no claim on safety or effect | PASS | |
| 23 | Course links ep 037 and 022 | 037 line 59 "A great year does not carry into the next one"; 022 line 29. Both played; no forward course links | PASS | |
| 24 | Causes, counter-view, living people | Causes sourced; "give the money back" and survivorship bias are fair; no gossip | PASS (after #1) | |
| 25 | At most two numbers per sentence; no formulas | Pass sentence by sentence: maximum two | PASS | |
| 26 | Tell it back; teaser; sources line; no view on shares | Uses only told facts; Swensen S021, Wed 6 Jan matches TOPICS.md | PASS | |
| 27 | Terms, language, TTS | mRNA, revenue, "at risk", write-down, adjusted figure explained. Listen to "Özlem Türeci" and "Oelkers" on the render | PASS | |

## Not proven (listed; they change nothing)
- The two 6-Ks on the leadership change were not opened (fetch limit). Before the build, the writer should open the 17 Dec one above and the 30 Nov one (accession 0001776985-26-000085, per a search result). Headlines also speak of an interim chief until 11 January; no name was confirmed, so the fix does not mention one.
- [FB]'s "February" may refer to the end of the founders' employment. Not resolved.
- "The trade press reported" the failed sale: a BioNTech spokesperson confirmed it [FP], so "BioNTech confirmed" would also be fair.
- Oelkers starts on 11 January only if nothing changes; "as of mid-December" covers the 5 January air date.

Word count with all script fixes applied: 1825.

Round 1 verdict: BLOCKED. 1 FAIL (#1), 4 FIX (#2, #3, #4, #5), 22 PASS.

## Round 2
Critic: second fresh agent, 26 Dec 2026. Changed lines only. 1,825 words.

| Round 1 item | Check | Result |
|---|---|---|
| #1 Founders off the board, end of November | Applied; matches the source recorded in notes.md (bionity, not re-opened); the "February" line is gone | PASS |
| #2 Oelkers, 11 January | Applied; company Form 6-K of 17 Dec 2026 opened: takes the role "on January 11, 2027" | PASS |
| #3 meta.json | Applied; valid JSON, accurate | PASS |
| #4 Sharing the risk | Applied; no swapped roles implied | PASS |
| #5 CureVac share deal | Applied; row matches | PASS |
| Paragraph flow, two-number rule, retelling | Order is clear (March, November, December); clean | PASS |
| notes.md | Leadership, CureVac rows and weak point 3 match the script | PASS |

Optional tidying in notes.md: [6K-17] and [LT] are marked "opened" but sit under "Found in search, not opened"; the company's own statement on the "mutually agreed" quote (URL in round 1, #7) is not yet listed.

Round 2 verdict: PASS
