# CRITIC REPORT: P002 "How an analyst reads a company, part 2" (round 1, 27 Dec 2026)

Critic: a fresh agent that did not write the script. Checked against CRITIC.md 1-5 and 7-10, COMPANY_FILE.md sections 2, 4, 5 and K1-K8 (primer: no company template). 15 of 15 fetches used, plus searches. WebFetch reports pages through a small model; short phrases in quotes are its quotes.

## Verdict: FIX (3 FIX, 0 FAIL). The three fixes are one sentence each, plus one trim to stay under 1,850 words.

## Table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | KPMG "had missed signs that Carillion's main business was losing money, and that the company relied on short-term measures" | FRC, Oct 2023: KPMG and its partner "failed to respond to numerous indicators that Carillion's core operations were lossmaking" and that "it was reliant on short term and unsustainable measures to support its cash flows". "Missed" says they did not see the signs; the FRC says they did not respond to them. "Unsustainable" is the FRC's point and was dropped. | FIX | F1 |
| 2 | S&P default record, "on average", no period | Rates hold: S&P page (2026) BBB 0.65%, BB 3.04%, three-year average cumulative. No period is spoken. S&P's 2024 study (copy at maalot.co.il) titles the table "Global corporate average cumulative default rates, 1981-2024": BBB 0.67%, BB 3.12%. Same spoken rounding. | FIX | F2 |
| 3 | "In most bankruptcies, shareholders get nothing." | Matches ep 098 word for word, but the tier 1 source is softer. SEC bulletin on public-company bankruptcy: "little or nothing of value for holders of the 'old' common stock". | FIX | F3 |
| 4 | March 2017 accounts profitable | NAO: 2016 accounts "published in March 2017 and showed the company as profitable and solvent" | PASS | |
| 5 | July 2017, 845 million, "cut the value of its contracts" | MPs' report: "a reduction [of] £845 million in the value of its contracts", 10 July. NAO and FCA call it a "provision". Four months: correct | PASS | |
| 6 | January 2018, nearly 7 billion owed, 29 million cash | MPs' report: "liabilities of nearly £7 billion and just £29 million in cash"; NAO: 15 January 2018. "Owed", not "debt", is right | PASS | |
| 7 | Clean opinion; regulator fined KPMG | MPs' report: "did not once qualify its audit opinion". FRC fines after discount £18.55m and £2.45m. The 2016 audit, behind the March 2017 accounts, is covered | PASS | |
| 8 | Refinancing paragraph | Hedged ("often", "may"). OECD Global Debt Report 2026, executive summary: "growing refinancing risks as the maturity of issuance shortens", "rising interest costs" (debt markets in general, not only companies) | PASS | Add this source to notes.md |
| 9 | High level of confidence, not a guarantee | PCAOB AS 1000.14: "Reasonable assurance is not absolute assurance, but a high level of assurance." | PASS | Add this source to notes.md |
| 10 | "Serious doubt the company can keep going" | Plain version of "substantial doubt about the company's ability to continue as a going concern" (quoted in notes.md, not re-fetched) | PASS | |
| 11 | "The sale normally counts now, because the bread has been delivered" | Accrual accounting; revenue is recorded when earned, here on delivery. "Normally" covers exceptions (OpenStax quote in notes.md, not re-fetched) | PASS | |
| 12 | Ep 004: index funds copy the index | Script: "the fund simply copies an index" | PASS | |
| 13 | Ep 026: investment grade | Script: "the safest group of American company bonds, called investment grade" | PASS | |
| 14 | Ep 043: efficiency; nine in ten over fifteen years, June 2026 | Script line 67 says the same; its notes give SPIVA 90.49% | PASS | |
| 15 | Ep 087: Wirecard short sellers | Script: "The short sellers had been right." | PASS | |
| 16 | Ep 098, December: lenders before owners | Dated 21 Dec; script: "workers, suppliers and lenders come first" | PASS | |
| 17 | P001 recap, five checks, bakery | Matches P001's five points and its promise to open the statements | PASS | |
| 18 | Methods of W10, W11, W16, W24 (K6) | One picture per statement, no ratios beyond margin, no spreads or bond pricing, no multiples. The "cash never follows" line touches W11 #4 in one sentence | PASS | |
| 19 | Tell it back | 3 questions, 4 debt questions and the bear case; the answer gives the same 8 items in the same order, all from this episode | PASS | |
| 20 | Strongest counter-view | Market efficiency and SPIVA stated plainly, no promise to beat the market | PASS | |
| 21 | Dates, teaser, close, K5 | 4 Jan 2027 is a Monday; P003 matches the schedule; no view on a share; last line correct | PASS | |
| 22 | Load | See the load note | PASS with note | T1 |

## Exact replacements
**F1.** Old: It found that the auditor had missed signs that Carillion's main business was losing money, and that the company relied on short-term measures to support its cash.
New: It found that the auditor had failed to respond to many signs that Carillion's main business was losing money, and that the company relied on short-term, unsustainable measures to support its cash.

**F2.** Old: Look at S&P's own record, for the groups on each side of it.
New: Look at S&P's own record since nineteen eighty-one, for the groups on each side of it.

**F3.** Old: In most bankruptcies, shareholders get nothing.
New: In most bankruptcies, shareholders get little or nothing.

**T1 (trim, needed for the word limit).** Old: An audit gives what is called reasonable assurance. That is a high level of confidence, not a guarantee.
New: An audit gives a high level of confidence, not a guarantee.

## Notes (change nothing)
- Load: about nine new terms, so "hard" by WRITER.md. Not blocked, as with P001: it is an unquizzed primer, one bakery carries every idea, there is a guess-first checkpoint, and the checklist recaps it. It is still dense for one hearing. T1 removes one term that is never used again.
- The FCA's 2026 final notice says revenue and margin figures in the March 2017 results were "materially misstated". The script only says what the accounts "showed", so it stays correct. Worth a line in notes.md.

## Not proven
- The start year 1981 comes from the 2024 study. The S&P page with the 2026 figures gives no start year.
- The BBB and BB groups are whole categories; rates for the single notches BBB- and BB+ were not found.
- The FRC's full decision notices were not read, only its announcement.
- Growth using up cash, and the habit of favouring an idea we like: sound and hedged, but no source opened.

## Round 2 (27 Dec 2026)
Verdict: **PASS**. Fresh critic; changed lines checked, whole script read once.

F1, F2, F3 and T1 are all in script.txt. Paragraphs read well; no new error; tell it back unchanged.

Length 1845 spoken words; final line exact; meta.json valid.

Optional notes.md clean-up (does not block):
- notes.md
  - Old: Lenders before owners; shareholders usually get nothing
  - New: Lenders before owners; shareholders usually get little or nothing
