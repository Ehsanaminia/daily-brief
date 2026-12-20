# CRITIC REPORT, ep 084 (Fri 18 Dec 2026, slot D, Friday mock interview)

**Verdict: FIX** (1 FIX, 0 FAIL, 4 NOTE)

Reviewed: episodes/084/script.txt, episodes/084/notes.md, TAUGHT.md, WRITER.md, CRITIC.md, meta.json of eps 066-083, earlier scripts (grep for question wording). No market numbers in this episode, so prices.csv is not used (correct: markets are in ep 081).

## Items

1. **FIX (dates in a cue, check 5/8).** Q5 cue: "Cue: on Thursday you learned that a broker acts as your agent ... And yesterday you learned that some brokers are paid by market makers ..."
   Evidence: ep 076 (broker/dealer, best execution) and ep 078 (payment for order flow) are both dated 2026-12-17 (episodes/076/meta.json, episodes/078/meta.json). Ep 084 is Fri 18 Dec, so "Thursday" and "yesterday" are the same day; the cue makes it sound like two different days.
   Replace with: "Cue: yesterday, Thursday, you learned that a broker acts as your agent and owes you best execution: the best overall result, counting price, costs, speed and the chance the trade happens. A dealer trades from its own account. And in the same day's On the Desk lesson, you learned that some brokers are paid by market makers for sending them client orders, called payment for order flow."

2. **NOTE (Q1 consistency).** Brochure in the question: "the fund made ten percent a year and will keep doing so." Model answer: "the fund made about ten percent a year over these five years". The question never gave a period. Optional: in the question, "says the fund made ten percent a year for five years and will keep doing so."

3. **NOTE (Q5, settlement wording).** "It found that customers got worse prices than at other brokers, about thirty-four million dollars worse, even after counting the saved commissions." Correct per SEC press release 2020-321 (https://www.sec.gov/newsroom/press-releases/2020-321: 65 m penalty, about 34.1 m net of commission savings). Robinhood settled without admitting or denying the findings. Optional: "The S E C found, in a settlement Robinhood neither admitted nor denied, that ...".

4. **NOTE (Q2, Aramco amount).** "raised about twenty-five point six billion dollars, a record at the time." Correct for the base deal; with the greenshoe it rose to about 29.4 bn. "At the time" is right: SpaceX's IPO (12 Jun 2026, about 75 bn) has since beaten it (https://foxbusiness.com/markets/spacex-set-new-record-ipos-worlds-5-largest). No change needed; the notes.md could add the SpaceX source for "at the time".

5. **NOTE (Q3, Xetra precision).** "So Xetra requires at least one designated sponsor for less liquid shares." The guide (10 Nov 2025, https://www.cashmarket.deutsche-boerse.com/resource/blob/4745902/d4fe85cd0be6586cec8809e934e7ace1/data/designated-sponsor-guide_DB_en.pdf) says less liquid (category B) shares trade continuously only if at least one designated sponsor supports them; otherwise they trade in auctions only. Close enough for audio; optional: "So on Xetra, a less liquid share can only trade all day if at least one designated sponsor supports it."

## Fact checks (all PASS)

| # | Claim | Check and source | Result |
|---|---|---|---|
| a | Misrepresentation = untrue statement or omission that misleads (Q1 cue) | CFA Standard I(C) Misrepresentation | PASS |
| b | Dissociation: raise inside, then step away; CFA rules don't require reporting to a regulator, some laws do | CFA Standards Handbook, guidance under Standard I(A) (dissociation; members not required to report to regulators, may be appropriate) | PASS |
| c | Aramco: existing shares, money to Saudi government; top of range; about 25.6 bn; record at the time; +10% day one = Tadawul limit | ep 068 notes; Fox Business (Aramco 25.6 bn, record until SpaceX 2026) | PASS |
| d | Ritter: US IPOs since 1980, about 19% first-day average | Ritter IPO-Statistics.pdf (1980-2025: 18.8%; 1980-2026: 19.0%) https://site.warrington.ufl.edu/ritter/files/IPO-Statistics.pdf | PASS |
| e | Over three years US IPOs trailed the market on average; list when investors are excited (Loughran-Ritter 1995) | Ritter long-run tables (market-adjusted 3-year returns negative); TAUGHT row 366 | PASS |
| f | Designated sponsor ≥90% of trading time, min size, max spread, fee refunds, rating; guide of Nov 2025 | DB Designated Sponsor Guide 10 Nov 2025 (90% for equities; passive fees reimbursed; rating A-D/AA) | PASS (see NOTE 5) |
| g | 6 May 2010: "some market makers widened their quotes, and a significant number withdrew"; penny and 100,000 dollars | SEC-CFTC report Sep 2010: "some market makers and other liquidity providers widened their quote spreads, others reduced offered liquidity, and a significant number withdrew completely"; "as low as one penny or as high as $100,000" https://www.sec.gov/files/marketevents-report.pdf | PASS |
| h | EU cap: 7% of a share's EU trading over the past year, for dark trading at a borrowed (reference) price, since Oct 2025 | ESMA: single volume cap 7%, reference price waiver, last 12 months, first data 9 Oct 2025, double volume cap (4%/8%) no longer applies https://www.esma.europa.eu/press-news/esma-news/publication-first-single-volume-cap-data. The script correctly does NOT use the old 4%/8% double cap. | PASS |
| i | Barclays + Credit Suisse 2016, about 154 m dollars, misleading dark-pool clients | SEC press release 2016-16 (31 Jan 2016, 154.3 m combined with NY AG) https://www.sec.gov/news/press-release/2016-16 | PASS |
| j | Robinhood 2020: 65 m dollars; about 34 m worse even after commission savings | SEC press release 2020-321 (17 Dec 2020) | PASS (NOTE 3) |
| k | 2025 study: identical orders at the same moment through different brokers, noticeably different prices | Schwarz, Barber, Huang, Jorion, Odean, "The 'Actual Retail Price' of Equity Trades", J. Finance 80(5), 2025, pp. 2507-2541 https://ideas.repec.org/a/bla/jfinan/v80y2025i5p2507-2541.html | PASS |
| l | Midpoint dark trade saves each side about half the spread | ep 072 / TAUGHT row 378 | PASS |

Causes (check 3): no market-move explanations. Counter-views (check 4): each answer gives a limit (Ritter long-run, contract doesn't remove risk, PFOF defence + counter-study). Mechanisms, not math (check 7): no formulas or worked arithmetic; no sentence has more than two numbers (checked every numeric sentence; dates count as one). Language (check 8): TTS-friendly ("S E C", years spelled out); a trailing space at the end of Q5's model answer (harmless). Rules (check 10): ends "Educational, not financial advice."; no buy/sell view; no personal data. Word count 1,883 (excluding pause lines), within 1,700-1,900. Prime brokers (ep 083) are not quizzed or mentioned (grep "prime": 0 hits).

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode | Result |
|---|---|---|---|
| Q1 Brochure promise | misrepresentation; past return ≠ promise; honest description of real guarantees | 341 FULL (066), reviewed 069 D; cue re-explains | PASS |
| | dissociation (raise inside, compliance, step away, no CFA duty to report to regulator) | 344 FULL (066); cue re-explains | PASS |
| | trust is the product (one closing line, not asked) | 308 FULL (062), reviewed 074 D | PASS |
| Q2 Going public | IPO; primary vs secondary sale, who gets the money, dilution | 359, 360 FULL (068) | PASS |
| | underwriters, bookbuilding | 361 FULL (068); cue re-explains | PASS |
| | underpricing and why sellers accept | 362 FULL (068); cue re-explains | PASS |
| | long-run IPO record | 366 FULL (068), reviewed 069 D | PASS |
| Q3 Paid market makers | market maker, spread pays for inventory and information risk | 388 FULL (076); cue re-explains | PASS |
| | designated sponsors | 390 FULL (076); cue re-explains | PASS |
| | withdrawal in stress, flash crash 2010, stub-quote extremes | 391 FULL (076), 079 interview | PASS |
| | liquidity | 369 FULL (071); explained in the answer ("a buyer finds nobody on the other side, or a very wide gap"); also in 081, 083 | PASS |
| Q4 Dark pools | lit market, price discovery | 375 FULL (072); cue re-explains | PASS |
| | dark pool, midpoint, catch, EU cap, Barclays/CS | 378 FULL (072), reviewed 074 D; cue re-explains | PASS |
| | market impact | 379 FULL (072); explained in the answer | PASS |
| Q5 Best execution | broker vs dealer, capacity conflict | 386 FULL (076); cue re-explains | PASS |
| | best execution | 387 FULL (076); cue re-explains | PASS |
| | PFOF, conflict, Robinhood 2020 | 406, 407 FULL (078); cue re-explains PFOF | PASS |
| | PFOF defence + Schwarz et al. 2025 | 408 FULL (078) | PASS |
| | market impact | 379 FULL (072); explained in Q4's answer in this episode | PASS |

Repeated wording (grep of episodes/0*/script.txt): no earlier D/E or interview question uses the wording of Q1-Q5. Closest topics: 069 D ("Same ten percent ... why misleading"), 069 D ("buy every hot one on its first day"), 074 interview (block sale), 076 interview (broker vs dealer), 078 interview ("is it really free?"). Q1-Q5 ask different things in different words. PASS.

No TAUGHT.md rows are added by this episode (review only). Teaser: ep 085 = slot E spaced review; matches notes.md. PASS.

## Not proven objections (change nothing)
- Q1's "example" (deposit guarantee) is more a contrast than an example of the situation; acceptable for a model answer.
- Q5 "Market makers often match the public best price or beat it slightly": supported by TAUGHT row 408 (ep 078 sources); not re-checked against a fresh primary source.

## Round 2 (fresh critic, 17 Dec 2026)

**Verdict: FIX** (1 FIX, 0 FAIL). Re-checked only the lines changed after round 1 (script lines 9, 33, 47, 53) against notes.md "Round 1 fixes".

| # | Round-1 item | Changed line | Check | Result |
|---|---|---|---|---|
| 1 | FIX: Q5 cue dates | L47 "Cue: yesterday, Thursday, ... And in the same day's On the Desk lesson ..." | ep 076 (slot A) and ep 078 (slot C, "On the Desk 6") both dated 2026-12-17 (meta.json; ep 078 script opens "On the Desk, lesson six"). Ep 084 is Fri 18 Dec, so "yesterday, Thursday" is right; consistent with Q3 cue "on Thursday" (ep 076). No numbers; TTS-friendly. | PASS |
| 2 | NOTE: Q1 period | L9 "... made ten percent a year for five years and will keep doing so." | Now matches the model answer ("over these five years"). Two numbers in the sentence: OK. | PASS |
| 3 | NOTE: Robinhood settlement | L53 "In a settlement that Robinhood neither admitted nor denied, the S E C found ..." | SEC press release 2020-321 (https://www.sec.gov/newsroom/press-releases/2020-321): "Without admitting or denying the SEC's findings, Robinhood agreed to ... pay $65 million". Robinhood agreed to (consented to) the settlement; what it neither admitted nor denied is the findings. The line says it neither admitted nor denied the *settlement*, which is wrong. | **FIX** |
| 4 | NOTE: Aramco | L23 unchanged on air; notes.md adds greenshoe (about 29.4 bn) and SpaceX source for "at the time" | Matches round-1 evidence. | PASS |
| 5 | NOTE: Xetra precision | L33 "So on Xetra, a less liquid share can only trade all day if at least one designated sponsor supports it." | Deutsche Börse Designated Sponsor Guide (10 Nov 2025, cited in notes.md): less liquid shares trade in continuous trading only with at least one designated sponsor, otherwise auctions only. "Trade all day" is a fair plain-English rendering of continuous trading. No numbers. (Source host blocked from this session; guide confirmed present via web search, wording relied on round-1 reading.) | PASS |

New problems: none other than item 3. Number count per sentence ≤2 in all changed lines; no spoken formulas; script still ends "Educational, not financial advice."

### Exact fix (item 3)
Line 53, replace:
"In a settlement that Robinhood neither admitted nor denied, the S E C found that customers got worse prices than at other brokers, about thirty-four million dollars worse, even after counting the saved commissions."
with:
"The S E C found that customers got worse prices than at other brokers, about thirty-four million dollars worse, even after counting the saved commissions. Robinhood settled without admitting or denying those findings."
Optional notes.md line: "Robinhood agreed to the settlement without admitting or denying the SEC's findings (SEC 2020-321)."
