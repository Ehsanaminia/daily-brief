# CRITIC REPORT, ep 096 (DC-05 Who is in the room: Microsoft buys Activision Blizzard)
Critic: fresh agent, 21 Dec 2026 ~03:00 Berlin. Read: script.txt, notes.md, meta.json, LEDGER.md, TAUGHT.md, CRITIC.md, WRITER.md s.3.

**Overall verdict: FIX (blocks build).** 1 factual error (break fee), 1 check-6 fail (break fee in a model answer), 2 teaching fixes. Every other fact checked holds.

## Table 1: claims and lines
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "It started at two billion dollars and rose to three billion over time." | The 2/2.5/3 bn steps are right for the original deal, but on 19 Jul 2023 the parties extended the end date to 18 Oct 2023 and raised the fee to 3.5 bn, and to 4.5 bn if the deal had not closed by 15 Sep 2023. It closed 13 Oct, so the fee had reached 4.5 bn. https://fortune.com/2023/07/19/microsoft-extends-activision-deal-close-date-termination-fee/ ; https://www.axios.com/2023/07/19/microsoft-activision-extend-deal-deadline | **FIX (fact)** | See #2 for the full new paragraph. Also fix meta.json description ("the break fee rising from 2 to 3 billion dollars" → "the break fee rising from 2 to 4.5 billion dollars"), the LEDGER break-fee row ("2 bn rising to 3 bn" → "2 bn rising to 4.5 bn after the July 2023 extension") and the notes.md row (add the 19 Jul 2023 amendment: 3.5 bn, then 4.5 bn after 15 Sep 2023). |
| 2 | "One more person in the room protects the seller here. Microsoft agreed to pay Activision a break fee..." | Check 10, hard lesson: the break fee is a 4th new idea with no picture, and a fee is not a "person in the room". | **FIX (teaching)** | Replace the whole paragraph with: "One more protection for the seller sits in the contract: a break fee. Think of a deposit the buyer loses if the sale falls through. Microsoft agreed to pay Activision one if regulators killed the deal. It started at two billion dollars. After the deadline was pushed back in twenty twenty-three, it rose to four and a half billion. That made Microsoft pay for the regulatory risk it was asking Activision's owners to carry." (at most 2 numbers per sentence) |
| 3 | "so in America the proxy statement must say how the advisers are paid" (idea two, mechanism) | Check 5: "proxy statement" is used here but only defined in the next paragraph. | **FIX (teaching)** | "But this is a conflict of interest. So in America, the proxy statement, the document sent to the owners before their vote, must say how the advisers are paid, and the owners can judge." Then in example one: "The owners got the bank's fairness opinion in the proxy statement." (drop the repeated definition there) |
| 4 | "Ninety-five dollars a share, all in cash ... about sixty-nine billion" | Microsoft press release 18 Jan 2022 (68.7 bn incl. net cash). https://news.microsoft.com/source/2022/01/18/microsoft-to-acquire-activision-blizzard-to-bring-the-joy-and-community-of-gaming-to-everyone-across-every-device/ | PASS | — |
| 5 | "about forty-five percent above Activision's last share price" | DEFM14A: 45.3% premium to the 14 Jan 2022 close (about 65.39). | PASS | — |
| 6 | "closed around eighty-two dollars ... about thirteen percent below the ninety-five" | The 82.31 close was not found on a primary page in the time I had. It agrees with CNBC (shares up about 27% in the morning, https://www.cnbc.com/2022/01/18/microsoft-to-buy-activision.html) and with the DEFM14A base: 65.39 × 1.259 ≈ 82.3. 82.31 is 13.4% below 95. | PASS (cross-checked, not proven from a primary source) | — |
| 7 | "in April twenty twenty-two, more than ninety-eight percent of the votes cast were for the deal" | Activision 8-K ex.99.1, 28 Apr 2022: "more than 98% of the shares voted ... in favor". https://www.sec.gov/Archives/edgar/data/718877/000110465922052250/tm2213809d1_ex99-1.htm | PASS | — |
| 8 | "In December twenty twenty-two, America's Federal Trade Commission sued to stop it." | FTC administrative complaint, 8 Dec 2022 (FTC press release; FTC v. Microsoft docket, N.D. Cal. 23-cv-02880). | PASS | — |
| 9 | "In April twenty twenty-three, Britain's CMA blocked it, worried about cloud gaming, and Activision's share fell about a tenth when trading opened." | CMA final report, 26 Apr 2023 (cloud gaming). The shares were down about 10% premarket (https://www.xtb.com/en/market-analysis/activision-slumps-10-in-premarket-after-takeover-block) and fell about 11% that day (CNBC https://www.cnbc.com/amp/2023/04/26/britain-blocks-microsoft-acquisition-of-activision-blizzard.html). "About a tenth" holds. | PASS | — |
| 10 | "sold the cloud streaming rights ... outside Europe, to the French company Ubisoft. Britain's regulator approved the new deal, and it closed that same day." | CMA, 13 Oct 2023: Ubisoft got the cloud streaming rights outside the EEA, for 15 years. The deal closed 13 Oct 2023. https://www.gov.uk/government/news/microsoft-concession-a-gamechanger-that-will-promote-competition | PASS ("Europe" is fine shorthand for the EEA) | — |
| 11 | "Regulators then took almost two years. The deal closed in October twenty twenty-three." | Jan 2022 to 13 Oct 2023 is 21 months. | PASS | — |
| 12 | Swedish state pension fund's suit; Kotick under pressure, "steered the sale partly to protect his own job"; "In October twenty twenty-five, a judge in Delaware let much of that case go ahead ... Nothing has been proven." | Sjunde AP-Fonden v. Activision (Activision II), Del. Ch., 2 Oct 2025. The court found it reasonably conceivable that the deal was good for Kotick, whose job was at risk, but bad for the company. Claims against the directors survived; the aiding-and-abetting claim against Microsoft was dismissed. Pleading stage only. https://corpgov.law.harvard.edu/2025/11/12/activision-iis-new-lessons-and-important-reminders-for-boards-when-selling-the-company/ ; https://www.clearygottlieb.com/-/media/files/alert-memos-2025/activision-blizzard-ii-chancery-court-allows-revlon-claims-against-full-board-to-move-forward.pdf | PASS | — |
| 13 | Allen and Company as lead adviser; the suit says the proxy did not say enough about past ties to Kotick | Amended complaint (KTMC, 1 Feb 2023). The court also stressed the adviser's long ties to Kotick and that the board never considered an independent adviser (Harvard Forum summary above). | PASS | — |
| 14 | "directors owe the owners a duty of loyalty and care" | Delaware law: fiduciary duties of care and loyalty owed to the corporation and its stockholders. Fine as a simplification. | PASS | — |
| 15 | Fairness opinion definition; success fee; "the proxy statement must say how the advisers are paid" | Reg M-A Item 1015(b)(4) via Schedule 14A Item 14: compensation and material relationships must be disclosed. | PASS | — |
| 16 | 100 in a year at about 5% trades around 95 | 100/1.05 = 95.2. Result stated, no arithmetic spoken. | PASS | — |
| 17 | Check 7: numbers per sentence; spoken formulas | Every sentence has at most 2 numbers (dates counted). No formulas are spoken. | PASS | — |
| 18 | Check 10: hard lesson | Hard: yes. 3 ideas, each with picture, definition, mechanism, two examples and "so in short"; checkpoint; 3-part recap; no researchers spoken. Failing only on the break-fee aside (#2). | FIX via #2 | — |
| 19 | Check 4: strongest counter-view ("the vote settles it") | This is Delaware's Corwin doctrine: a fully informed, uncoerced vote cleanses the deal. The script's reply ("a vote is only as good as the information behind it") matches why the court held Corwin unavailable (proxy possibly not fully informed). Fair. | PASS | Optional, not required: "Delaware courts often agree, if the vote was fully informed." |
| 20 | Check 11: rules | No buy advice. Ends with "Educational, not financial advice." No personal data. | PASS | — |
| 21 | Check 8: language; date | Mon 21 Dec 2026 is a Monday. Names in the voice check. No typos found. | PASS | — |

## Table 2: check 6, questions against teaching
| Question | Concepts needed | TAUGHT.md grade, episode/line | Result |
|---|---|---|---|
| Checkpoint (why care how the seller's bank is paid) | success fee, conflict of interest | new FULL 096 (idea two); row 309 FULL 062, re-cued in the primer | PASS |
| Interview + model answer | premium; board process / manager conflict; adviser pay; deal gap | row 433 FULL 088 (re-explained in this episode's primer); new FULL rows 096 | PASS |
| Q1 who elects the board | shareholder, board duty | row 15 FULL 002 (primer); new FULL 096 | PASS |
| Q2 success fee conflict | success fee, conflict of interest | new FULL 096; row 309 | PASS |
| Q3 gap widens on new objections | deal gap / merger arbitrage | new FULL 096 idea three | PASS |
| Q4 question (where the share heads if blocked) | takeover premium (cue given), deal gap | 433 FULL + cue; new FULL 096 | PASS |
| Q4 model answer: "The break fee would soften the fall a little." | break fee | LEDGER grades it LIGHT (aside) | **FAIL** → delete that sentence. Answer becomes: "Back down, toward its price before the offer, because the premium would disappear with the deal. Well done." (Even if #2 is applied, the LEDGER still grades the break fee LIGHT.) |
| LEDGER FULL rows | board; fairness opinion + success fee; deal gap | Script has definition, mechanism and examples for each | PASS (break fee correctly LIGHT; fix its amount) |
| Teaser (FI-02 market sizing) | — | notes say it matches the STATUS rotation (not re-read) | PASS (not re-checked) |

## Not proven objections (change nothing)
- The 82.31 close is cross-checked, not seen in a primary price table. A Nasdaq or Yahoo historical check would settle it.
- The court also found the proxy left out a covenant (Activision to buy at least 0.7 bn of Microsoft cloud services) that "arguably offset" the 2 bn termination fee the proxy cited. This would be a good detail for a later episode; it is not needed here.
- "The owners had no doubt" is slightly strong (the vote shows the owners approved, not that they had no doubt about the process). It is acceptable.

## Round 2 (fresh critic, 21 Dec 2026)
**Verdict: PASS.**
- #1/#2 l.83: break fee now has a picture (deposit) and is not called a "person". "rose to four and a half billion" after the 2023 extension is true: 19 Jul 2023 amendment, 3.5 bn, then 4.5 bn after 15 Sep; the deal closed 13 Oct 2023. Each sentence has at most 2 numbers. meta.json description and LEDGER row are updated (4.5 bn). PASS.
- #3 l.47: proxy statement is now defined at first use. l.49 drops the repeated definition. PASS.
- Q4 answer l.131: break-fee sentence removed. The break fee now appears only at l.83 (LIGHT, not quizzed). Check 6 PASS.
- meta.json "publish": false.
