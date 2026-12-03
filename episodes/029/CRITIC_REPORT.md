# CRITIC REPORT: ep 029 (slot E: spaced review + Atlas card D1), round 1

Critic: fresh agent, 3 Dec 2026. Inputs: script.txt, notes.md, meta.json, eps 001 to 004 scripts, eps 021/022/025 (Brent snapshot), TAUGHT.md, CURRICULUM.md s2, WRITER.md s2, atlas/ATLAS_PLAN.md, INTERVIEW_BANK.md, STATUS.md, market-news-lab/data/prices.csv (no web access: re-fetch not possible; local file checked).

**Result: 5 FAIL, 4 FIX. Blocks the build.**

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L7-11 item 1: asset; three jobs of an asset manager | Matches ep 001 (asset = "anything that you own that has value, or that can make you money"; three jobs: allocation, choose investments, watch risk). Fact PASS. Check 6 problem in table 2 (row 1) | PASS (facts) | see table 2 |
| 2 | L13-17 item 2: fee as % of money managed; "ten billion ... about fifty million a year" | Ep 001: 10 bn at half a percent = 50 m. Mechanism question (what goes up and why) given, no arithmetic. Two quantities in the sentence | PASS | none |
| 3 | L19-23 item 3: share; price gain and dividend; "Not every company pays one" | Matches ep 002 bakery lesson | PASS (facts) | see table 2 (row 3) |
| 4 | L25-29 item 4: price = what people think future profits are worth; fall on good news | Matches ep 002 ("what people collectively think the company's future profits are worth") | PASS | none |
| 5 | L31: "Brent oil down about six and a half percent at midday on Tuesday"; L35 "the real close was down less than one percent" | prices.csv: 2026-12-01 BRENT 94.790001, -0.91 (revised close); old midday row 89.44, -6.5% (ep 025 notes; ep 021 L13 "saved around midday in Europe"). Numbers PASS. Four steps match ep 002 L"Here is a habit..." | PASS (numbers) | none |
| 6 | L31 question vs L35 answer | Check 5 (teaching): the question asks "Which of the four steps" (one), the answer gives two (step one and step three). A listener who answers one step is told they were half wrong | FIX | L31: replace "Which of the four steps should have stopped anyone from explaining it?" with "Which two of the four steps should stop anyone from explaining it?" |
| 7 | L37 "a bond has a face value of one thousand dollars and pays fifty dollars a year for ten years." | Check 7: three numbers in one sentence (1,000; 50; 10 years) | FAIL | L37: replace "Quick question: a bond has a face value of one thousand dollars and pays fifty dollars a year for ten years." with "Quick question: a bond has a face value of one thousand dollars and pays fifty dollars a year. It lasts ten years." |
| 8 | L55 "First, on the bond you just reviewed: one thousand dollars face value, fifty dollars a year, ten years." | Check 7: three numbers in one sentence | FAIL | L55: replace with "First, on the bond you just reviewed: one thousand dollars face value and fifty dollars a year. It runs for ten years." |
| 9 | L37-41 item 6: face value, coupon ("the yearly interest payment"), maturity | Matches ep 003 definitions. Ep 003's example was 5 years; 10 years here is a new illustration, not a contradiction | PASS | none |
| 10 | L49 recipe: products built from a small set of building blocks; card builds on eps 003 and 004 | ATLAS_PLAN "The card" part 1, and "each card names the lesson it builds on": done | PASS | none |
| 11 | L51 five questions | ATLAS_PLAN layer 3 decoder: who pays whom, how much, when, linked to what, who carries which risk. Exact match | PASS | none |
| 12 | L53 EU KID: "since the start of two thousand and eighteen", "no more than three pages", headings, risk score 1 to 7 | Reg. (EU) 1286/2014 applies from 1 Jan 2018 (after Reg. 2016/2340 postponement); Art. 6(4) max three sides of A4; Art. 8(3) headings as quoted ("What is this product?", "What are the risks and what could I get in return?", "What happens if ... is unable to pay out?", "What are the costs?", "How long should I hold it and can I take money out early?"); summary risk indicator 1 to 7 (Del. Reg. 2017/653). "many packaged products sold to ordinary savers" is correctly not "all". Facts PASS | PASS (facts) | none |
| 13 | L53 KID rules said as permanent | ATLAS_PLAN rule: "Facts that can change are said 'as of' the airing date". KID content and layout are under active EU review (Retail Investment Strategy amends PRIIPs), so the three-page format and headings are changeable facts. The Treasury part says "as of today"; the KID part does not | FIX | L53: replace "In the European Union, since the start of two thousand and eighteen, many packaged products" with "In the European Union, since the start of two thousand and eighteen, and still as of today, many packaged products" |
| 14 | L55 bond decoded; L57 share decoded ("last in line", "claim on whatever is left") | Consistent with eps 002/003 (lenders before shareholders, contract vs residual claim) | PASS | none |
| 15 | L59 "Who carries the risk? You do, for everything inside, minus a yearly fee to the manager." | Check 8/5: the sentence says the fee is subtracted from the risk, which is not what is meant; the fee is a cost paid whatever happens (ep 004, ep 013) | FIX | L59: replace "Who carries the risk? You do, for everything inside, minus a yearly fee to the manager." with "Who carries the risk? You do, for everything inside. And you pay the manager a yearly fee, whether the basket rises or falls." |
| 16 | L61 who uses it / wrong tool (does not tell if price is fair or future performance) | ATLAS_PLAN card part 4: done. No advice | PASS | none |
| 17 | L63 risk list: credit, market, liquidity, counterparty, in words | Plain definitions correct; risks "in words" as ATLAS_PLAN part 5 asks. (Issuer vs counterparty nuance in "not proven") | PASS | none |
| 18 | L65 US ten-year Treasury note: fixed rate set at auction, interest every six months, face value at maturity ten years after issue; "very little credit risk" | TreasuryDirect "Treasury Notes": fixed rate, interest every six months, terms 2/3/5/7/10 years, sold at auction, par at maturity. Coupon is set at the original auction (reopenings keep it): correct. "very little" rather than "none": correct. Said "as of today" | PASS | none |
| 19 | L65 TIPS "whose face value is linked to the consumer price index" | TreasuryDirect "TIPS": principal adjusts with CPI (CPI-U). Fact PASS. Check 5: "consumer price index" is not in TAUGHT.md and is used without a gloss (inflation is FULL ep 013) | FIX | L65: replace "whose face value is linked to the consumer price index, so question four" with "whose face value is linked to the consumer price index, the official measure of inflation, so question four" |
| 20 | L65 risks of the note: rates rise lowers price if sold early; inflation eats fixed payments | See-saw (row 32 FULL), inflation (row 60 FULL ep 013), hold to maturity (ep 003). Correct | PASS | none |
| 21 | Causes (check 3) | No market move is explained; item 5 explicitly refuses a "why" without a source | PASS | none |
| 22 | Counter-view (check 4) | Strongest objection: a structural decode (no pricing, no probabilities) can make a product look simpler or safer than it is; behavioural research (e.g. the EU's own consumer testing of the KID, and critics of the KID's performance scenarios) shows disclosure alone often does not change retail decisions. L61 ("does not tell you whether its price is fair, or whether it will do well") is fair to this view | PASS | none |
| 23 | Atlas balanced framing / Mystery rules | D1 is the decoder tool, not a risky retail product; no Mystery sheet. Gate W2 taught (STATUS). Model-answer example product is unnamed and illustrative; "Only then would we talk about whether it fits the client" is not advice | PASS | none |
| 24 | Check 7 mechanisms | No spoken formulas or worked arithmetic anywhere; item 2 and item 4 are mechanism questions with "why" | PASS (apart from rows 7, 8) | none |
| 25 | Check 9 statistical precision | No named performance statistics, no confidence ranges | PASS | none |
| 26 | Rules (check 10) | Ends "Educational, not financial advice." No buy advice, no personal data | PASS | none |
| 27 | L77 teaser: Friday first episode = week review, markets, vocabulary sprint | WRITER.md s2: "Fri A = week review + vocabulary sprint"; A carries the markets. STATUS.md Fri 4 Dec A matches | PASS | none |
| 28 | Ledger updates (TAUGHT rows 194 to 197; INTERVIEW_BANK Ep 29; STATUS Atlas progress) | Row 194 decoder FULL: definition + mechanism + four worked examples: agreed. Row 195 KID LIGHT, row 196 counterparty/liquidity LIGHT: agreed (honest). Row 197 note structure FULL / TIPS MENTIONED: agreed. INTERVIEW_BANK Ep 29 present; STATUS Atlas progress updated. Note: row 196 omits "market risk" (also one sentence, LIGHT); harmless | PASS | (optional) add "market risk" to row 196 |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| E1 (L7) "what are the three jobs?" | Asset manager three jobs; asset allocation as name | Row 10 FULL ep 001; last reviewed 002/004/005 sprint, not in eps 025 to 028. Row 11 FULL ep 017. The item's re-explanation (L7) says only that there are three jobs: no one-sentence cue for what they are, so this is pure recall of a concept not reviewed in the last 4 episodes (memory-risk rule). CURRICULUM s2 also says each E item is re-explained before the quick question | FAIL. Fix L7: replace "Quick question: what are the three jobs?" with "One job is about where the money goes, one about what to buy, and one about what could go wrong. Quick question: what are the three jobs, in the professional's words?" |
| E2 (L13) fee income when markets rise | Management fee as % of money managed | Row 13 FULL ep 001; cue given in L13 ("a small percentage of the money they manage") | PASS |
| E3 (L19) "what are the two ways?" | Price gain, dividend | Rows 16, 17 FULL ep 002; last reviewed ep 003/005/009, not in eps 025 to 028. No cue in L19 | FAIL. Fix L19: replace "Quick question: what are the two ways?" with "One way comes when you sell, the other while you still hold the share. Quick question: what are the two ways?" |
| E4 (L25) price falls on good news | Share price = expectations of future profits | Row 22 FULL ep 002; mechanism re-stated in L25 (cue) | PASS |
| E5 (L31) Brent snapshot and the four steps | Reading news in four steps; midday snapshot is not a close | Row 24 FULL ep 002 (steps re-stated in L31 as cue); row 178 FULL ep 022 (midday snapshot as point-in-time example), and the Brent snapshot was explained in ep 025 (within last 4 episodes) | PASS (wording FIX in main table row 6) |
| E6 (L37) which number is the coupon, what at maturity | Face value, coupon, maturity | Rows 27, 28, 29 FULL ep 003; all three re-defined in L37 (cue) | PASS |
| Interview (L69) explain a product with a complicated name | Five decoder questions; credit risk; exit/liquidity; costs | Row 194 FULL ep 029; row 31 FULL ep 003 | PASS |
| Interview model answer (L73) | Key Information Document ("read the short key information document ... for the risk score and the costs"); "issuer" | Row 195 KID LIGHT (the writer's own grade, agreed); row 30 issuer LIGHT. A model answer may use only FULL concepts | FAIL. Fix L73: replace "Then I would read the short key information document, if there is one, for the risk score and the costs, and ask what happens if the issuer cannot pay and whether the client can get out early." with "Then I would ask what it costs, what happens if the bank or company that made it cannot pay, and whether the client can get out early." (Mirror the change in INTERVIEW_BANK.md Ep 29: replace "Read the Key Information Document for the risk score and costs; ask what happens if the issuer cannot pay and whether the client can exit early." with "Ask what it costs, what happens if the maker cannot pay, and whether the client can exit early.") |
| Teaser (L77) | Fri A week review + vocabulary sprint | WRITER.md s2, STATUS.md | PASS |

Mechanism-question share: E2 and E4 (and arguably E5) of 6, so at most half: PASS (CURRICULUM s2).

## Summary of blocking items
- FAIL (check 7): L37 three numbers in one sentence.
- FAIL (check 7): L55 three numbers in one sentence.
- FAIL (check 6): E1 three jobs, pure recall without cue.
- FAIL (check 6): E3 two ways a share pays, pure recall without cue.
- FAIL (check 6): model answer relies on KID (LIGHT) and "issuer" (LIGHT).
- FIX: L31 question asks for one step, answer gives two.
- FIX: L53 KID facts need "as of today" (Atlas rule).
- FIX: L59 "risk ... minus a yearly fee" garbled.
- FIX: L65 "consumer price index" used without a gloss.

Totals: **5 FAIL, 4 FIX.**

## Not proven (listed; they change nothing)
- Data re-fetch: no web access, so prices.csv could not be re-fetched; the local file (BRENT 2026-12-01 94.790001, -0.91) matches the script. The writer should re-fetch before the build as usual.
- Whether the EU Retail Investment Strategy amendments to the PRIIPs KID (new layout or sections) had been adopted or apply as of 3 Dec 2026: not verifiable here; this is why row 13 asks for "as of today".
- L63 "if the bank that made this goes bust" sits under counterparty risk; for a note bought from a bank, regulators usually call this issuer (credit) risk, and counterparty risk is for derivatives and private contracts. Common retail usage blurs the two; not wrong enough to block.
- Coupon taught as "the yearly interest payment" (ep 003) vs the Treasury note paying "every six months" (L65): both true (annual rate, paid in halves), but a listener may wonder. A half-sentence would help; optional.
- Spoken intro (L1, L5) has three or more number words in a sentence, but they are labels and dates (episode numbers, day), not quantities; not counted under check 7.
- E rule "Never review a lesson from the last 14 days in E" is not met (eps 001 to 003 are 8 to 12 days old). The writer flagged the conflict with Ehsan's 2 Dec switch decision in STATUS.md; Ehsan decides.
- E4 (future profits) overlaps in theme with ep 028 D's question on rates and share prices (row 187/169), but it is a different ledger concept (row 22), so the "skip what D quizzed in the last 4 days" rule is arguably met.
- Card length: the Atlas part is about 900 words, likely 5 to 6 minutes at +12%, longer than the "about 4 minutes" target; total episode about 10 minutes, inside the 12 to 14 minute E budget.

## Round 2 (3 Dec 2026, changed lines only)

| Line | Item | Result |
|---|---|---|
| L1 | Intro split into two sentences; each has at most two number labels | PASS |
| L7 | E1 cue added (where the money goes, what to buy, what could go wrong) | PASS |
| L19 | E3 cue added (when you sell / while you hold) | PASS |
| L31 | "Which two of the four steps" now matches the two-step answer | PASS |
| L37 | Bond question split: at most two numbers per sentence | PASS |
| L53 | "and still as of today" added to KID facts | PASS |
| L55 | Bond decode split: at most two numbers per sentence | PASS |
| L59 | Fund fee sentence rewritten; meaning correct | PASS |
| L65 | CPI glossed as "the official measure of inflation" | PASS |
| L73 | Model answer no longer uses KID or "issuer"; only FULL concepts (decoder row 194, credit risk row 31) | PASS |
| INTERVIEW_BANK.md Ep 29 | Mirrors the new model answer | PASS |

Round 2 verdict: PASS
