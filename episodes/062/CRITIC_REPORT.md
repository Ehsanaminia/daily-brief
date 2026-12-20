# CRITIC REPORT, ep 062 (Ethics: why trust is the product), round 1, 12 Dec 2026

Overall: FIX/FAIL

Critic: fresh agent, did not write the script. Inputs: script.txt, notes.md, ledger.md, TAUGHT.md, SOURCES.md, News Lab prices.csv at commit d357b8b (committed 2026-12-12T11:56:00Z; `git fetch` showed no newer commit on origin/main). Market numbers recomputed with my own script (/tmp/crit062/calc.py), not markets_calc.py.

Word count: 1,894 spoken words now (pauses removed). With all fixes below applied exactly as written: 1,897 (I tested this on a copy). The two trims (rows 1 and 15) are there to stay under 1,900. Do not drop them unless you cut the same number of words somewhere else.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 "This one has the weekend markets, then the start of a new part of the course: ethics." | Fine as written. Trimmed only to make room for the fixes below (word budget). "Four episodes today" matches STATUS.md (062 to 065). | FIX (word budget) | "This one: weekend markets, then a new part of the course, ethics." |
| 2 | L3 recap of ep 056 (IPS) and ep 057 (risk tolerance, the lower one rules) | TAUGHT rows 294, 298, 300, 301 (all FULL) | PASS | — |
| 3 | L9 "saved on Saturday around midday, Berlin time"; "Yesterday I said the rows for Friday were only a midday snapshot" | Commit d357b8b at 11:56 UTC = 12:56 Berlin. Ep 056 (dated 12 Dec, line 9) did call the Friday rows a snapshot, and 13 Dec minus 1 day = 12 Dec. | PASS | — |
| 4 | L11 S&P 500 "about a quarter of a percent", "about seven thousand and sixty-six" | Recomputed: 7,066.17, +0.28% | PASS | — |
| 5 | L11 Nasdaq 100 "about one percent" | +1.28% | PASS | — |
| 6 | L11 DAX "fell about one percent" | −1.13% | PASS | — |
| 7 | L11 Euro Stoxx 50 "fell almost one percent" | −0.74%. "Almost one" suggests something like 0.9 or more, so it overstates a 0.74 fall. Check 2: rounding must match. | FIX | "and the Euro Stoxx 50 fell about three quarters of a percent." |
| 8 | L13 Brent "about six percent ... about eighty-five dollars" | 84.77, −6.00% | PASS | — |
| 9 | L13 Gold "flat, at about three thousand seven hundred and forty" | 3,743.70, −0.06% | PASS | — |
| 10 | L13 US 10-year "about four point eight eight percent" | 4.883 | PASS | — |
| 11 | L15 week: S&P −3%, Nasdaq −2%, DAX and Euro Stoxx 50 −2% each, Brent −7.5%, Gold −1%, 10-year −14 bp | 4 Dec to 11 Dec: −3.16, −2.17, −2.32, −2.03, −7.49, −1.05; yield 5.022 → 4.883 = −13.9 bp | PASS | — |
| 12 | L15 Bitcoin "about forty-seven thousand seven hundred", snapshot from Saturday | 2026-12-12 BTC 47,702.22, saved 11:56 UTC; it is labelled as a snapshot and dated | PASS | — |
| 13 | notes.md 10-year "Fri vs Thu −0.047 pts" | 4.883 − 4.929 = −0.046. Not spoken, but notes must be right. | FIX (notes only) | In the notes.md table, US 10-year row: replace "−0.047 pts" with "−0.046 pts" |
| 14 | L17 no reason given for oil's fall | Check 3: no cause stated without a source | PASS | — |
| 15 | L19 to L33 information gap, mechanic, bread, "one good year proves very little" (ep 017) | Akerlof 1970 / credence goods (Darby and Karni 1973) are standard textbook economics; the ep 017 link matches TAUGHT row 150 (FULL) and was reviewed in ep 061 | PASS | — |
| 16 | L35 "If it is false, you would not know until you try to take your money out." | This rules out every other way of finding out. Independent custody statements, audits and regulators (idea three) can all expose a false statement earlier. Simplification that becomes wrong (check 1). | FIX | "If it is false, you might not find out until you try to take your money out." |
| 17 | L43 to L45 conflict of interest definition; 3% commission example | Matches CFA Institute Standard VI(A) as background; the round-number result is stated, with no worked sum | PASS | — |
| 18 | L47 CFPB Sep 2016, 100 million dollars, "its largest penalty up to then", "more than two million ... may not have asked for", quote, about 185 million in total | CFPB press release 8 Sep 2016 (consumerfinance.gov): "the largest penalty the CFPB has ever imposed"; "more than two million deposit and credit card accounts that may not have been authorized"; quote "Spurred by sales targets and compensation incentives" is exact; OCC 35 million + Los Angeles 50 million → 185 million | PASS | — |
| 19 | L49 Fed cap in 2018, lifted June 2025, "about seven years" | Fed press release 3 Jun 2025 (enforcement20250603a); original order 2 Feb 2018 | PASS | — |
| 20 | L51 avoid, disclose, client first | Matches CFA Standards III(A) and VI(A) in plain words | PASS | — |
| 21 | L67 "custody means a separate firm holds and keeps safe the securities that belong to clients" | Gets ep 058 wrong. TAUGHT row 304 and ep 058 line 43 say "a firm holds and keeps safe the securities that belong to its clients"; the broker itself can be that firm, keeping clients' assets apart from its own (Q4's cue on L113 says exactly that). Custody does not by definition mean a separate firm. Madoff's firm was itself the custodian (self-custody); being independent is the extra safeguard. As written, L67 and L113 contradict each other. | FIX | "You learned in episode fifty-eight that custody means a firm holds and keeps safe the securities that belong to clients. If that custodian is independent, its records don't depend on the manager's word." |
| 22 | L69 Madoff: self-custody, own statements, Ponzi, collapsed Dec 2008, 150 years the next year | SEC OIG-509 exec summary; FBI/SDNY 29 Jun 2009 (150 years). Ponzi is defined in the same sentence (ledger row 312 LIGHT is correct). | PASS | — |
| 23 | L71 six complaints over about 16 years; trades never checked with an independent third party; "most critical step" | OIG-509 exec summary: "six substantive complaints", June 1992 to Dec 2008; "at no time did the SEC ever verify Madoff's trading through an independent third-party"; expert: "the most critical step in examining or investigating a potential Ponzi scheme". Facts PASS. Wording problem: "It never checked" and "Its expert" come straight after a sentence that names two bodies (the watchdog and the regulator), so a listener can take "it" to mean the watchdog. | FIX (clarity) | "The SEC never checked Madoff's trades with an independent third party, the central record-keeper for shares. The watchdog's expert called that the most critical step in checking for a Ponzi scheme." |
| 24 | L71 SEC custody rule Dec 2009, surprise check, "in many cases" | SEC press release 2009-269 (16 Dec 2009): annual surprise exam by an independent public accountant "to verify that client assets exist". Saying "in many cases" covers the exceptions. | PASS | — |
| 25 | L71 trustee "about fifteen and a half billion ... as of late November 2026" | madofftrustee.com: 15.511 billion in recoveries and settlement agreements as of 24 Nov 2026 | PASS | — |
| 26 | L73 "Two lessons for any investor, with round numbers." | Fine as written. Trimmed only to make room for the fixes (word budget). | FIX (word budget) | "Two lessons for any investor." |
| 27 | L73 too-smooth returns as a red flag; link to ep 061 | OIG summary and Markopolos 2005 red flags; TAUGHT row 242 FULL, reviewed in ep 061 | PASS | — |
| 28 | L77 counter-view: "markets punish bad behaviour on their own ... There is truth in that; Wells Fargo paid for years." | Check 4. Klein and Leffler (1981) argue that reputation makes firms keep their promises; that is the right counter-view. But the only Wells Fargo costs the script gives are a regulator's fine and a Fed growth cap. Those are punishment by regulators, not by the market, so the example backs the script's own view (rules) rather than the counter-view. To be fair to the counter-view, its evidence must be market discipline. No sourced Wells Fargo customer-loss figure is in notes.md, so this is fixed without a new fact. | FIX | "There is truth in that: a good name brings future clients." |
| 29 | L79 recap | Matches the lesson | PASS | — |
| 30 | L85 to L117 interview and quiz | See the check 6 table | PASS | — |
| 31 | L121 teaser for ep 063 | Ep 063 meta: "The CFA Code and Standards" (Code of Ethics and Standards of Professional Conduct) | PASS | — |
| 32 | Check 7: max two numbers per sentence, no formulas | Counted every sentence by hand; at most 2 (index names not counted, as in earlier episodes); no spoken formula or worked arithmetic | PASS | — |
| 33 | Check 8: language | No typos found; numbers are written in words; "Ponzi", "Madoff", "Stoxx" and "DAX" all read correctly in earlier episodes or are common words | PASS | — |
| 34 | Check 9: statistical precision | No named statistic, confidence range or single-cause study summary | PASS | — |
| 35 | Check 10: rules | No buy or sell advice; ends with "Educational, not financial advice."; no personal data | PASS | — |
| 36 | Word count | 1,894 now (in range); 1,897 after every fix above | PASS (if the trims in rows 1 and 26 are kept) | — |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Checkpoint (L55): what is a conflict of interest? | Conflict of interest | Proposed 309 FULL, ep 062 L43 to L49 (definition, waiter picture, commission and Wells Fargo examples) | PASS |
| Interview (L85 to L89): why ethics matters beyond the law; model answer | Information gap / trust is the product; conflict of interest; avoid, disclose, client first; independent custody and checks; Madoff case | 308 FULL ep 062 L29 to L37; 309 FULL L43 to L49; 310 FULL L51; 311 FULL L63 to L73; custody 304 FULL ep 058 L43 | PASS |
| Q1 (L95): why is trust the product? | Information gap, client can't check | 308 FULL ep 062 L31 to L37 | PASS |
| Q2 (L101): 3% commission vs nothing; the problem and three ways to deal with it | Commission, conflict of interest, avoid/disclose/client first | 309 FULL L43 to L45 (commission explained in the example); 310 FULL L51 | PASS |
| Q3 (L107): which missing check let Madoff run so long? | Independent custody and verification; Madoff case | 311 FULL ep 062 L67 to L71; 304 FULL ep 058 | PASS (after the row 21 fix, L67 and the answer on L111 use the same idea of an independent custodian) |
| Q4 (L113): broker goes bust; what happens to the shares, and what is not covered? | Custody, property kept separate, creditors, waiting, price fall not covered | 304 FULL ep 058 L43 to L45; reviewed ep 059 (within the last 4 episodes: 058 to 061); cue given in the question | PASS |

Ledger check (rows 308 to 313):
- 308 FULL: definition (information gap), mechanism (you can't taste the result, it takes years to tell skill from luck, the statement is just paper) and examples are all in the script. PASS.
- 309 FULL: PASS.
- 310 FULL: definition and an example ("not paying staff on sales of one product") are there; why this is the order of strength is only implied. Accepted as FULL (see not proven 2).
- 311 FULL: PASS. Row 304 upgrade note ("062 idea three + Q4 (cue)") is fine once the row 21 fix is in. Do not write "separate firm" into row 304 or 311.
- 312 LIGHT and 313 LIGHT: correctly graded; no question needs them.
- Row 242 upgrade note: PASS.

## Not proven objections (listed, they change nothing)
1. L49 "The fine was not the biggest cost ... Broken trust cost far more than the fine." Neither the script nor notes.md gives a dollar estimate for what the cap cost, but a seven-year limit on growth for a bank of that size plainly outweighs a 100 million fine, and Wells Fargo later paid far larger penalties anyway (for example the 2020 DOJ/SEC settlement of 3 billion). It holds up as judgment.
2. Row 310 "in order of strength": the script never says why avoiding beats disclosing (disclosure leaves the pull of the incentive in place). One sentence would make the FULL grade more solid, but there is no word budget for it.
3. L71 "must now check": the 2009 rule is still the SEC custody rule (the 2023 safeguarding proposal was withdrawn in June 2025). An "as of" would be stricter, but this is a historical rule, not a moving number.
4. L69 "For decades": Madoff said his fraud began in the early 1990s; investigators and the trustee date it earlier. "Decades" holds either way.

Sources checked: consumerfinance.gov CFPB press release, 8 Sep 2016; federalreserve.gov press release enforcement20250603a (3 Jun 2025); sec.gov/files/oig-509-exec-summary.pdf; sec.gov/news/press/2009/2009-269.htm; madofftrustee.com (as of 24 Nov 2026); News Lab prices.csv at d357b8b.

## Round 2 (12 Dec 2026, fresh critic; re-checked changed lines only)

Spoken words (pauses removed): 1,897. In range (1,700-1,900).

| # | Round-1 item | Current line | Checks 1, 6, 7, 8 | Result |
|---|---|---|---|---|
| 1 | L1 trim | "This one: weekend markets, then a new part of the course, ethics." | Reads cleanly; no numbers | PASS |
| 7 | Euro Stoxx 50 rounding | "fell about three quarters of a percent" | −0.74% matches; one number in the sentence | PASS |
| 13 | notes 10-year | notes.md row: "−0.046 pts" | 4.883 − 4.929 = −0.046 | PASS |
| 16 | "you would not know" | "you might not find out until you try to take your money out" | No longer rules out audits or regulators finding it first | PASS |
| 21 | custody definition | "custody means a firm holds and keeps safe ... If that custodian is independent, its records don't depend on the manager's word." | Matches TAUGHT row 304 and ep 058; now agrees with Q4's cue (L113) and Madoff self-custody (L69) | PASS |
| 23 | unclear "it" | "The SEC never checked ... The watchdog's expert called ..." | Both subjects named; facts as OIG-509 | PASS |
| 26 | trim | "Two lessons for any investor." | — | PASS |
| 28 | counter-view evidence | "There is truth in that: a good name brings future clients." | Gives market discipline (Klein and Leffler's reputation idea) its own reason; no new unsourced fact | PASS |
| — | Check 6 | Q3 answer (L111) and L67 now use the same idea of an independent custodian; Q4 cue unchanged | — | PASS |
| — | Check 7 | Changed sentences have at most one number each; no formulas | — | PASS |

Round 2 overall: PASS
