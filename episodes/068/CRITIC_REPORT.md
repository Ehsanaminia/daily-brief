# CRITIC REPORT: Ep 068 (DC-02 Saudi Aramco IPO, Dec 2019), round 1, 13 Dec 2026

Critic: fresh agent, did not write the script. Inputs: script.txt, notes.md, LEDGER.md, CRITIC.md, SOURCES.md, TAUGHT.md, CURRICULUM.md s7, STATUS.md.

**Overall verdict: NOT PASS** (1 FAIL, 6 FIX, 7 NOTE). All fixes are small; the facts hold up well.

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L41 "And those who kept their shares for six months were promised one free bonus share for every ten." | Check 7: three numbers in one sentence (six, one, ten) = FAIL. Check 1: the bonus was only for Saudi **retail** (individual) investors, capped at 100 bonus shares (Aramco Intention to Float, 3 Nov 2019). As spoken it implies every buyer, institutions included. | **FAIL** | Replace with: "And Saudi individual buyers who held on for six months were promised a free bonus. It was one extra share for every ten they were given." |
| 2 | Spoken length | `grep -v '^\[pause' script.txt \| wc -w` = **1,906** words; limit 1,700 to 1,900. The fixes below add about 40 words. | **FIX** | Cut L77 entirely ("What a professional checks in any I P O: ... how big the free float is.", 24 words; the interview model answer says the same). In L63 cut ": the value of the shares that can actually trade" (10 words; L61 has just defined it). Recount after all fixes; target 1,850 to 1,890. |
| 3 | L21 "This is called a secondary offering." | Check 1 (simplification that becomes wrong). In CFA L1 Equity (primary vs secondary markets) and common market usage, "secondary offering" usually means a later sale **after** a company is listed (as in Aramco's own June 2024 deal, L67). Shares sold by existing owners inside an IPO are usually called a "secondary sale" or "secondary shares". notes.md admits the double meaning but the listener is not told; an interviewer could challenge "Aramco's IPO was a secondary offering". | **FIX** | L21 replace "This is called a secondary offering." with: "This is called a secondary sale. You will also hear secondary offering, which usually means owners selling later, after the listing." Also update LEDGER row 360 and GLOSSARY row to "secondary sale (existing shares sold by owners; 'secondary offering' usually means a later sale after listing)". |
| 4 | L43 "the banks also sold some extra shares, which they had already placed during bookbuilding." | S&P Global Platts 12 Jan 2020 (Tadawul statement): 450 million extra shares at 32 riyals via the over-allotment option **granted by the government**; shares already allocated during bookbuilding; total 29.4 bn dollars. Date and total correct. But "the banks sold" suggests the banks were the seller and got the money, which cuts against the episode's own first question, "who gets the money". The government was the seller. | **FIX** | Replace L43 first sentence with: "In January two thousand and twenty, the government also sold some extra shares, which the banks had already handed out during bookbuilding." Keep the second sentence. |
| 5 | L75 counter-view: long-run IPO underperformance, and LEDGER row 366 graded FULL "(counter-view paragraph with data and mechanism)" | Numbers verified against Ritter's PDFs: first-day 19.0% mean, 9,345 IPOs, 1980-2025 (IPO-Statistics.pdf, dated 4 Dec 2026); 3-year buy-and-hold from first close, market-adjusted -20.5, style-adjusted -8.9, IPOs 1980-2024. But the paragraph gives **no mechanism** (why IPOs trail). Check 6: a FULL row needs definition, mechanism and example. The interview model answer (L89) relies on this concept. | **FIX** | After "...by about twenty percentage points." insert: "One reason Ritter and others give: companies tend to list when investors are most excited about their industry, so prices start high." (Loughran and Ritter 1995, "The New Issues Puzzle"; Ritter and Welch 2002.) Add that source to notes.md. Otherwise grade row 366 LIGHT and drop the last sentence of the model answer. |
| 6 | L75 "His data on American I P Os runs from nineteen eighty to twenty twenty-five." followed by the three-year result | The first-day table runs 1980-2025, but the long-run table covers IPOs from **1980-2024** (returns to end-2025). As spoken, the listener assumes both figures cover the same years. | **FIX** | Replace with: "His data on American I P Os goes back to nineteen eighty." (Keeps one number; the exact periods stay in notes.md.) |
| 7 | notes.md, foreign share of institutional tranche (L41 "less than a quarter ... according to a lead Saudi bank") | Claim correct, but notes back it only with OilPrice.com (tier 3), which SOURCES.md says cannot be the only source for a fact. Reuters, 10 Dec 2019 (via Zawya, https://www.zawya.com/uae/en/story/TR20191210nD5N27001RX9/): lead manager **Samba Capital** said non-Saudi investors were allocated **23.1%** of the institutional tranche. | **FIX** (notes only) | In notes.md replace the source line with: "Non-Saudi investors allocated 23.1% of the institutional tranche: Samba Capital (lead manager) statement, Reuters 10 Dec 2019, https://www.zawya.com/uae/en/story/TR20191210nD5N27001RX9/ (tier 2); also NCB's Wassim al-Khatib to Al Arabiya (23%), via OilPrice.com." Script unchanged. |
| 8 | L5 "Own one share out of a hundred, and you own one hundredth of the company and of its profits." | Check 7: arguably three numbers (one, a hundred, one hundredth). Borderline. | **FIX** | Replace with: "Own one share out of a hundred, and you own that same slice of the company and of its profits." |
| 9 | L39 32 riyals, top of range, about 8.5 dollars, 1.5%, about 25.6 bn, beat Alibaba about 25 bn (2014) | Al Jazeera 5 Dec 2019 (Reuters/Bloomberg); range was 30 to 32 riyals; 3 bn shares x 32 riyals / 3.75 = 25.6 bn dollars; Alibaba 25.0 bn including greenshoe. | PASS | none |
| 10 | L41 valuation about 1.7 trn dollars vs 2 trn; NY/London roadshows dropped; foreign funds balked; cheap loans | 200 bn shares x 8.53 = about 1.71 trn (own calculation); Bloomberg/BNN 12 Dec 2019 and Al Jazeera. | PASS | none |
| 11 | L45 listing 11 Dec 2019 on Tadawul, +10% (daily limit) day one, +10% at next open, touched 2 trn then fell back | CNBC 12 Dec 2019 (day one +10% limit, 1.88 trn; day two 38.70 riyals, 2 trn); BNN Bloomberg (later 37.20). | PASS | none |
| 12 | L61, L65 MSCI free float about 0.5%; most valuable listed company at first close; MSCI EM inclusion 18 Dec 2019; weight about a sixth of one percent | MSCI blog "Aramco IPO shows importance of timely index inclusion": free float 0.5%, 1,877 bn at 11 Dec close, largest globally, 0.16% of MSCI EM on 18 Dec 2019. | PASS | none |
| 13 | L67 June 2024: about 12 bn dollars, mostly international | Argaam / Bloomberg Law: 11.2 bn base, 12.35 bn with over-allotment; Aramco said the "majority" went to foreign investors (AFP via Khaleej Times, Inquirer, Daily Sabah, June 2024). | PASS | none |
| 14 | L25 offering only existing shares sold by the government; government owned all of Aramco before | Aramco Intention to Float, 3 Nov 2019: "solely comprise existing Shares". | PASS | none |
| 15 | L47-49 underpricing definition and reasons | Ritter's definition (first-day close vs offer price); reasons follow Benveniste-Spindt 1989 and Ritter-Welch 2002. Round example with the result stated, no arithmetic spoken. | PASS | none |
| 16 | L63 float-adjusted weighting; inclusion forces index-fund buying | MSCI, FTSE and S&P all float-adjust (CFA L1 Equity, index construction). Mechanism explained in plain English. | PASS | none |
| 17 | Check 3 (causes) | The day-one and day-two moves are reported without invented causes. "Why lower?" (L41) is backed by Bloomberg and Al Jazeera on foreign funds balking. | PASS | none |
| 18 | Check 10, series rules | No view on buying Aramco today; no current price; ends "Educational, not financial advice."; no personal data. No forward pointer to unplayed lessons (greenshoe and lock-ups, which are DC-15, are not named). The teaser (ep 069 review) matches STATUS.md. | PASS | none |
| 19 | Check 7 spoken formulas | None. All other sentences have two numbers or fewer (checked line by line). | PASS | none |

## Table 2: questions match teaching (check 6)

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 (L95) who received the money and why it matters | IPO; primary vs secondary (existing shares go to the owners) | New row 359 FULL (L15, L25); row 360 FULL (L19-25: definition, mechanism, 10x10 example, Aramco) | PASS (after fix 3 to the wording) |
| Q2 (L101) 10 to 12, who gained, the name of the gap | Underpricing, money left on the table | Row 362 FULL (L47-49) | PASS |
| Q3 (L107) tiny index weight | Free float; float-adjusted weighting | Rows 364 and 365 FULL (L59-65) | PASS |
| Q4 (L113) dilution in an IPO | Dilution, and when it is fine | Row 269 FULL ep 045 (7 Dec); last reviewed ep 060, which is outside the last 4 episodes, but the question gives a one-sentence cue and the primer (L5) restates it | PASS (cue rule) |
| Interview model answer (L89) | Who gets the money (360); price vs value of future profits (plain words; row 67 present value FULL ep 007); free float and index weight (364, 365); who is in the book (361 FULL); IPO long-run record (366) | 360, 361, 364, 365 FULL; row 67 is recall from ep 007 but phrased in plain words with no technical term needed; 366 lacks a mechanism | **PASS only after fix 5** (otherwise FAIL) |
| Checkpoints L29, L53, L71 | Same as Q1 to Q3 | FULL | PASS |
| Teaser L121 | ep 069 = review of today + Fri to Sun + last Monday | STATUS.md "Next run" | PASS |

Ledger checks: rows 359, 360, 361, 362, 364 and 365 deserve FULL. Row 363 (daily limit) and row 367 (2024 follow-on) are correctly LIGHT and not tested. Row 366 FULL only after fix 5. Row 360 wording should be updated per fix 3. Row 365's "upgrades row 105 to FULL" is acceptable for the float-adjusted version: L63 gives definition, mechanism and example.

## NOTES (do not block)
- N1 L1 "the biggest stock market listing the world had seen": true at the time (25.6 bn; 29.4 bn with extra shares). Past tense is fine.
- N2 L41 "Saudi citizens were also offered cheap loans": Bloomberg says the authorities encouraged locals through cheap loans; the loans came through Saudi banks. Acceptable simplification.
- N3 MSCI is written as letters only in this episode (no earlier script uses it). Consider "M S C I" to match "I P O" if a test render reads it as a word.
- N4 notes.md attributes the 23% to NCB; Reuters attributes 23.1% to Samba Capital. Both were lead managers, and the spoken "a lead Saudi bank" covers both.
- N5 L39 Alibaba's 25 bn includes its greenshoe while Aramco's 25.6 bn does not: the comparison favours Alibaba, so "beat the record" still holds.
- N6 L117 Q4 answer "fine if the money raised makes the company worth more than the slice they gave away" matches row 269's wording. Good.
- N7 Primer L5 and L113 call ep 045 "last Monday": correct, it was 7 Dec 2026.

## "Not proven" objections (change nothing)
- Strongest counter-view on underpricing: for Aramco, some argue the state wanted a domestic retail success, so the "money left on the table" was partly a deliberate transfer to Saudi citizens rather than a cost. No primary source states this as policy, so it is not required.
- Fama (1998) and Brav and Gompers (1997) argue long-run IPO underperformance is largely a matter of how it is measured. The script's "compared with similar young and small companies, the gap is smaller" treats this fairly.

## Sources checked (13 Dec 2026)
- Aramco Intention to Float, 3 Nov 2019 (via notes; tier 1)
- MSCI blog, https://www.msci.com/research-and-insights/blog-post/aramco-ipo-shows-importance-of-timely-index-inclusion
- Reuters via Zawya, 10 Dec 2019, https://www.zawya.com/uae/en/story/TR20191210nD5N27001RX9/
- S&P Global Platts, 12 Jan 2020, https://www.spglobal.com/energy/en/news-research/latest-news/crude-oil/011220-aramco-ipo-value-to-rise-to-294-bil-with-exercise-of-over-allotment-option
- CNBC, 12 Dec 2019, https://www.cnbc.com/2019/12/12/saudi-aramco-hits-2-trillion-market-cap-on-second-day-of-trading.html
- Ritter, IPO-Statistics.pdf (4 Dec 2026) and IPOs-long-run-returns-on-IPOs.pdf, site.warrington.ufl.edu
- June 2024 offering: AFP reports (Inquirer, Daily Sabah, Khaleej Times)

## Round 2 (13 Dec 2026, fresh critic; re-check of changed lines only)

Spoken length: 1,895 words excluding [pause] tags (in range 1,700 to 1,900). Ending "Educational, not financial advice." PASS. No spoken formulas. Changed lines L5, L21, L41, L43, L63, L75, L87 re-checked: none has more than two numbers in a sentence.

| # | Round-1 item | Round-2 check | Result | Exact fix |
|---|---|---|---|---|
| 1 | FAIL #1 L41 bonus | Now limited to Saudi individuals, two numbers per sentence. New problem in the critic's own round-1 text: "for every ten they were given" suggests the shares were free; they were bought in the offer (bonus = 1 per 10 allotted shares, ITF 3 Nov 2019). | **FIX** | L41: replace "It was one extra share for every ten they were given." with "It was one extra share for every ten they bought." (word count unchanged, 1,895) |
| 2 | FIX #2 length | 1,895 (recounted). | PASS | none |
| 3 | FIX #3 secondary sale | L21 and LEDGER row 360 updated. The LEDGER GLOSSARY row was not updated as round 1 asked. | **FIX** (ledger only) | LEDGER.md GLOSSARY: replace the row "\| 68 \| Primary offering vs secondary sale \| New shares (money to the company) vs existing shares sold by owners (money to them) \|" with "\| 68 \| Primary offering vs secondary sale \| New shares (money to the company) vs existing shares sold by owners (money to them); \"secondary offering\" usually means a later sale after the listing \|" |
| 4 | FIX #4 L43 | Government named as seller; matches Platts/Tadawul 12 Jan 2020. | PASS | none |
| 5 | FIX #5 mechanism | L75 sentence added; Loughran-Ritter 1995 and Ritter-Welch 2002 in notes and LEDGER row 366. Row 366 FULL justified. | PASS | none |
| 6 | FIX #6 Ritter periods | Script now says only "goes back to nineteen eighty": consistent with both tables (first-day 1980-2025; three-year IPOs 1980-2024, returns from first close). Round-1 fixes section of notes.md and LEDGER rows 362/366 give the right periods and the Ritter URLs. But the Counter-view bullet in notes.md still describes the old spoken text. (Ritter PDFs could not be re-fetched today, host blocked; round-1 figures 19.0%, 9,345, -20.5, -8.9 taken as verified.) | **FIX** (notes only) | notes.md Counter-view: replace "Spoken (data period 1980-2025 named; long-run table ends 2024)" with "Spoken: only \"goes back to nineteen eighty\" (first-day table 1980-2025; long-run table IPOs 1980-2024)" |
| 7 | FIX #7 source | Reuters/Samba 23.1% line in notes. | PASS | none |
| 8 | FIX #8 L5 | Applied; one number per clause. | PASS | none |
| 9 | (new) notes.md stale lines | Two notes still quote pre-fix spoken text, which breaks the notes-to-script audit trail. | **FIX** (notes only) | (a) Deal facts, retail bonus bullet: replace "Spoken: \"kept their shares for six months ... one free bonus share for every ten\"." with "Spoken: \"Saudi individual buyers who held on for six months were promised a free bonus. It was one extra share for every ten they bought.\"" (b) Concepts, first bullet: replace "script uses it for \"existing shares sold\"." with "script calls existing shares sold inside the IPO a \"secondary sale\" and says \"secondary offering\" usually means a later sale after the listing." |

Check 6 (questions vs teaching): unchanged from round 1; interview model answer now PASS (row 366 has its mechanism).

**Round 2 verdict: NOT PASS** (1 script FIX of one word, 3 notes/ledger FIXes). All are exact text swaps with no new facts: once applied as written, the episode is PASS without a round 3.

## Round 2 fixes applied
The writer applied the round-2 exact texts above (the critic said no round 3 is needed once applied). Final: PASS.
