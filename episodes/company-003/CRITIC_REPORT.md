# CRITIC REPORT: P003 "Information Technology: who is who in the sector" (round 1, 27 Dec 2026)

Critic: a fresh agent that did not write the script. Checked: script.txt, notes.md, meta.json against CRITIC.md checks 1-5 and 7-10 and COMPANY_FILE.md sections 2, 4, 5, 7 (K1-K8). Web fetches used: 14 of 15, plus 3 searches. WebFetch answers come from a small model and some are stored copies; where it only paraphrased, the table says so.

## Verdict: FIX (2 FIX, 0 FAIL, 5 NOTE)

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "That building has a floor for broad retailers" (Amazon) | The script defines a floor as an industry group. In the GICS methodology (Aug 2024) Broadline Retail is industry 255030, inside industry group 2550, Consumer Discretionary Distribution & Retail. So broad retailers are part of a floor, not a floor. | FIX | OLD: "That building has a floor for broad retailers, meaning shops that sell a bit of everything, and that is where Amazon sits." NEW: "That building has a floor for shops of all kinds. Amazon sits there among the broad retailers, meaning shops that sell a bit of everything." |
| 2 | "Not what the company says about itself." | GICS methodology: "The primary source of information used for classification is a company's annual reports and accounts." The office does use what the company reports; only its self-chosen label doesn't decide. | FIX | OLD: "Not what the company says about itself." NEW: "Not what the company calls itself." |
| 3 | Floor of all 17 IT names | "List of S&P 500 companies" (Wikipedia, copy of 21 Dec 2026), GICS Sub-Industry column. Semiconductors: NVDA, AVGO, MU, AMD, INTC. Semiconductor Materials & Equipment: AMAT, LRCX. Technology Hardware, Storage & Peripherals: AAPL, DELL. Communications Equipment: CSCO. Systems Software: MSFT, PANW, CRWD. Application Software: PLTR, ORCL. IT Consulting & Other Services: IBM, ACN. All on the floor the script gives. | PASS | |
| 4 | Alphabet, Meta, Amazon, Visa, Mastercard, Linde, Constellation: sector today | Same list: Communication Services (GOOGL, META), Consumer Discretionary / Broadline Retail (AMZN), Financials (V, MA), Materials / Industrial Gases (LIN), Utilities (CEG) | PASS | |
| 5 | GICS changes in 2026 | S&P DJI and MSCI press release, 30 Nov 2026: revisions announced, but in force only from 31 Jan 2028 (S&P indices after the close on 17 Mar 2028). The answer read described sub-industry changes only and no change to the sectors or industry groups. The script is right today. | PASS | See note A |
| 6 | 35 dollars; Financials 12; "nearly three times" | IVV, 24 Dec 2026 (coordinator's data): 35.18 / 12.28 = 2.86 | PASS | |
| 7 | "about half"; "about eighteen percent"; "nearly a fifth" | 7.92 + 5.21 + 4.96 = 18.09; 18.09 / 35.18 = 51.4% | PASS | |
| 8 | Order: Nvidia, Broadcom, Micron, then AMD and Intel | IVV: 4.96, 2.85, 1.50, 1.23. Intel 0.46 in VOO (30 Nov), ahead of Applied Materials 0.42 and Texas Instruments 0.41 | PASS | |
| 9 | Sept 2018: Alphabet, Facebook, Netflix | S&P press release, 11 Jan 2018: names all three; Alphabet and Facebook from IT, Netflix from Internet & Direct Marketing Retail; after the close on 28 Sep 2018 | PASS | |
| 10 | Visa and Mastercard, March 2023, "most significant" | Indexology blog, H. Huitzil (Analyst, S&P DJI): "Visa and Mastercard represent the most significant inter-sector change, moving from Information Technology to Financials." After the close on 17 Mar 2023 | PASS | |
| 11 | "more than sixty percent"; profits; market view; annual report check | GICS methodology s3.1 and s4: "generate more than 60% of the company's revenues"; earnings "an important secondary consideration"; market perception "relevant"; reviewed "when a new annual report is available" | PASS | |
| 12 | Nvidia: TSMC, Samsung; three memory suppliers; Hon Hai | 10-K for fiscal 2026 (Fortune-hosted copy): foundries TSMC and Samsung; memory from "SK Hynix Inc., Micron Technology, Inc., and Samsung"; Hon Hai, Wistron and Fabrinet for assembly, testing and packaging | PASS | |
| 13 | ASML "only maker" | 2025 annual report, p. 17: "ASML is currently the world's only manufacturer of EUV lithography systems." | PASS | |
| 14 | Linde | 2025 shareholder letter: "Demand from semiconductor manufacturers and the expansion of AI-related digital infrastructure remain strong." | PASS | |
| 15 | Constellation and Microsoft | Press release, 20 Sep 2024: 20-year power purchase agreement, matched to Microsoft's data centers in PJM. ANS, 12 Nov 2026: the plant restart is on track for the second half of 2027 | PASS | See note B |
| 16 | AMD and Meta | AMD release, 24 Feb 2026: multi-year, multi-generation, up to 6 gigawatts (paraphrased by the tool) | PASS | |
| 17 | Microsoft: data center needs; customer list | Annual Report 2026: land, energy, networking supplies, servers; volume licensing for large, mid-sized and small organizations, schools, governments (paraphrased by the tool) | PASS | |
| 18 | Kritzman and Turkington | CFA Institute page: "The Fallacy of Concentration", FAJ 82(2), 10 Apr 2026. Agrees concentration rose; page summary: it "does not increase risk or warrant portfolio rebalancing". Script says it as their view | PASS | |
| 19 | "the lesson on benchmarks" | episodes/010/script.txt (29 Nov 2026, played): "So the biggest companies move the index the most." | PASS | |
| 20 | "about thirty times between now and June", order of episodes | SCHEDULE.csv: 30 IT rows after this one, 6 Jan to 4 Jun 2027 (TSMC, ASML, Samsung and SAP included). January and February order matches | PASS | |
| 21 | Doesn't teach how the sector makes money | Names, connections and concentration only; no margins, pricing or valuation | PASS | |
| 22 | Tell it back | Four items asked, the same four answered, all from this episode | PASS | |
| 23 | Rules: numbers per sentence, five-number limit, no share view, dates, teaser, length | At most two numbers a sentence; four numbers to remember; 5 Jan 2027 is a Tuesday; P004 is Apple part 1; 1,819 words now, 1,821 after both fixes | PASS | |

## Notes (nothing to change in the script)
- A. notes.md could record the GICS revisions announced on 30 Nov 2026 for 2028. The Company File ends in June 2027, before they apply.
- B. Constellation's plant isn't running yet, so no power has flowed under this deal. "Announced a deal to sell" and "agreed to buy" are both still correct.
- C. The "most significant move" quote comes from an analysis of the S&P Global 1200. The script's "in that round" is fair.
- D. ASML and extreme ultraviolet light were already mentioned in episode 094. Explaining them again in one line is fine.
- E. notes.md "Open points" on each company's floor, on Amazon and on Constellation's sector can be closed with rows 3 and 4.

## Not proven
- Company floors and sectors come from Wikipedia's copy of the GICS column, not from an S&P or MSCI page for each company.
- The full Kritzman and Turkington paper is behind a paywall; only the abstract page was read.
- IVV weights were taken from the coordinator's data and not fetched again.
- Whether AMD's first shipments to Meta have started was not checked; the script doesn't claim it.

## Round 2 (27 Dec 2026)
Verdict: **PASS**. Fresh critic; changed lines checked, whole script read once.

Both fixes are in. The Amazon paragraph and the address-office paragraph read well and agree with notes.md.

Length 1821 spoken words; final line exact; meta.json valid.
