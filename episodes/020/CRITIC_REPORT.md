# CRITIC REPORT: episode 020 (Tue 1 Dec 2026, slot D review)

Critic: independent fresh agent (Force 2). Inputs: 020 script.txt and notes.md; sibling scripts and notes 017 to 019; 009 (TWR/MWR example); 003, 004, 006 (earlier promises); TAUGHT.md; SCHEDULE.csv; CURRICULUM_v4.md. Numbers recomputed with my own Python (scipy).

## Main table (checks 1 to 9)

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Every euro of extra interest is a euro less profit for the shareholders." | Check 1. Interest is tax-deductible (interest tax shield; CFA L1 Corporate Issuers, cost of capital: after-tax cost of debt = rate x (1 - tax rate)). A euro of extra interest cuts profit before tax by a euro, but shareholders' profit after tax by less (about 70 to 75 cents at usual tax rates). The notes themselves say the example "ignores tax shield". A finance-master listener will notice; the fix costs two words. | FIX | Old: "Every euro of extra interest is a euro less profit for the shareholders." New: "Every euro of extra interest is a euro less profit before tax." |
| 2 | "There are two channels." (and Q7 "Name the two channels through which higher rates hurt a company's share value.") | Checks 1 and 4. The ECB "Transmission mechanism of monetary policy" (tier 1, cited in notes) and CFA L1 Economics (monetary transmission) both include the demand channel: higher rates cool household and business spending, so company sales fall. Presenting two channels as the complete list is a simplification that becomes wrong, and Q7 then asks for "the two channels" as if exhaustive. The script's own caveat already talks about sales, so the fix fits. | FIX | (a) Old: "First, how interest rates hit company profits and share prices. There are two channels." New: "First, how interest rates hit company profits and share prices. There are two direct channels." (b) Old: "Other things are not always equal, of course." New: "Higher rates also work more slowly through customers: borrowing costs more, so people and firms spend less, and sales can fall later. And other things are not always equal, of course." (c) Old: "Question seven. Name the two channels through which higher rates hurt a company's share value." New: "Question seven. Name the two direct channels through which higher rates hurt a company's share value." |
| 3 | "The fund's time-weighted return was about plus four percent a year." (TWR is needed for Q8 and the GIPS reasoning) | Checks 5 and 6. TWR is FULL in ep009 (TAUGHT row 93) and was last reviewed in ep012, so it was not reviewed in the last 4 episodes (016 to 019; grep finds no "time-weighted" in 013 to 019 except the 019 teaser). Ep020 gives a number for TWR but never says what it measures. Rule: review episodes must re-explain older concepts they quiz. Q8 asks why normal funds use the time-weighted return. | FIX | Old: "The fund's time-weighted return was about plus four percent a year." New: "The fund's time-weighted return, which measures how the fund did with each euro and ignores when money came in or went out, was about plus four percent a year." |
| 4 | "Private equity is different." (Q8 and interview of GIPS reasoning) | Checks 5 and 6. "Private equity" itself is never defined in any lesson (TAUGHT row 97 LIGHT, only the timing aside in ep009). Ep020 gives the mechanism (manager calls and returns money) but not what a private equity fund is. The listener is a beginner per CLAUDE.md. Q8 needs it. | FIX | Old: "Private equity is different." New: "Private equity is different. These funds buy whole companies that are not on the stock exchange, usually over about ten years." |
| 5 | 100 euros in 10 years: "about sixty" at 5%, "about fifty" at 7% | Check 2. My Python: 61.39 and 50.83. Rounding fine. Result stated, no arithmetic spoken. | PASS | none |
| 6 | 100 million debt, 4% to 6%: "rises by about two million euros" | Check 2: 2,000,000 exactly. Assumes all debt reprices; "especially debt whose rate resets often" covers it. | PASS | none |
| 7 | Ep009 example: TWR "about plus four percent a year", MWR "about minus eight percent a year" | Check 2: TWR = 3.92% a year; MWR/IRR solves to -7.72% a year. Matches ep009 script lines 35 and 37 (same two years). | PASS | none |
| 8 | "a lead of a few percent a year over three years can easily come from luck" with typical tracking error | Check 2: ep017 example 2% a year, TE 5%, 3 years gives t = 0.69, two-sided p = 0.49. Consistent. | PASS | none |
| 9 | IRR definition: "the one steady yearly rate that, applied to every euro you put in and took out, at the moments you did, would leave you exactly where you ended"; mechanism "more weight to the periods when more of your money was invested" | Check 1: CFA L1 Quant "Rates and Returns" (money-weighted return = IRR). Correct and plain. | PASS | none |
| 10 | GIPS: TWR for normal funds because clients control flows; private equity judged on IRR because manager controls timing | Check 1: GIPS 2020 (CFA Institute) requires TWR for composites and pooled funds, and permits money-weighted returns when the firm controls external cash flows and the portfolio is closed-end, fixed-life, fixed-commitment or illiquid. Script is correct in substance (see "not proven" note on "required" vs "permitted"). | PASS | none |
| 11 | Discount-rate channel; far-future profits hit hardest; "usually"; stocks and bonds can fall together | Check 1: present value (ep007, CFA L1 Equity); equity duration (Dechow, Sloan and Soliman 2004). Hedged with "usually", "other things equal". No specific market move explained (check 3). | PASS | none |
| 12 | Part one review lines (null hypothesis, signal vs noise, thousand managers, alpha from regression, beta above one in a rising market, low R squared gives loose estimates, levels vs changes, common cause, reverse causation, data mining) | Checks 1 and 5 against scripts 017 to 019. Consistent with what was taught; no new facts. | PASS | none |
| 13 | Plan update dates | SCHEDULE.csv: W5 #2 diversification math Thu 3 Dec ("on Thursday"); W17 #4 duration Wed 3 Feb 2027 ("early February"); W20 #8 inflation-linked Sat 20 Feb 2027 ("late February"); W26 17 to 22 Mar 2027 ("in March"). Ep014 was Mon 30 Nov = "yesterday". Ep004 indeed said "week nine". Hedged "planned dates". | PASS | none |
| 14 | Teaser: ep021 Wed 2 Dec, Monte Carlo and bootstrapping, plus the markets | SCHEDULE: 2026-12-02 slot A = W3 #5 = "Monte Carlo and bootstrapping" (CURRICULUM_v4 line 26). Slot A carries the markets (as 013, 017). | PASS | none |
| 15 | Check 7, numbers per sentence and spoken math | No sentence has more than two numbers; no formula; examples state results ("about sixty", "about fifty"). | PASS | none |
| 16 | Check 8, language | No typos found. "I R R" spelled for the voice. "GIPS" is normally said as one word, which the voice will do. Numbers in words. | PASS | none |
| 17 | Check 9, rules | Ends with "Educational, not financial advice." No buy advice ("start small" is inside a model answer about testing a strategy). No personal data. | PASS | none |

## Check 6 table: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 very small P value | P value; not proof of cause | FULL ep017 (proposed row, same day; ep017 Q2) | PASS |
| Q2 three years weak evidence | signal vs noise, small sample, multiple testing | FULL ep017 (lesson + Q3), confidence interval FULL ep015; reviewed ep020 Part one | PASS |
| Q3 slope and leftover return | regression line, beta, intercept/alpha | FULL ep018 (proposed rows; ep018 Q1) | PASS |
| Q4 R squared ten percent | R squared, beta has a range | FULL ep018 (ep018 Q2, same idea) | PASS |
| Q5 two upward drifting prices | spurious correlation of levels, correlate returns | FULL ep019 (trap three; ep019 Q2) | PASS |
| Q6 young vs mature company | present value / discount rate (FULL ep007, rows 67 and 68; re-explained ep020 Part two with example); far-future profits shrink most (new, ep020 Part two: definition, mechanism, 100 in 10 years example) | FULL ep020 | PASS |
| Q7 two channels | interest bill, discount rate | New FULL ep020 Part two (both with mechanism and example). Wording needs "direct" (main table #2) | PASS after FIX #2 |
| Q8 PE on IRR vs TWR | IRR (row 95 LIGHT -> FULL ep020: definition, mechanism, ep009 example: verified); time-weighted return (row 93 FULL ep009, not reviewed in 016 to 019, not re-defined in ep020); private equity (row 97 LIGHT, never defined); GIPS (row 96 LIGHT -> FULL ep020: verified, definition + why + both cases) | TWR and private equity not re-explained | FAIL until FIX #3 and FIX #4 are applied, then PASS |
| Interview: backtest 9 of 10 years + indicator | multiple testing / data mining (FULL ep017, ep019); out-of-sample test (FULL ep019 check three); regression, beta, alpha, range (FULL ep018); benchmark (FULL ep010, used ep017 to 018); levels vs changes, common cause, mechanism (FULL ep019); all reviewed ep020 Part one | eps 017 to 019, ep020 Part one | PASS |
| Writer's TAUGHT updates | IRR -> FULL ep020: OK. GIPS -> FULL ep020: OK. Two rate channels new FULL: OK (label it "two direct channels" after FIX #2). "Private equity manager controls timing" -> FULL: OK only for the timing point; the row should not imply private equity itself is taught unless FIX #4 is applied. Duration LIGHT: OK. | | PASS with note |

## "Not proven" objections (listed, they change nothing)
- GIPS 2020 permits, rather than requires, money-weighted returns for private equity (GIPS 2010 required since-inception IRR for private equity composites). "Private equity funds are judged on the I R R" is true of practice, so it stays. Optional wording if the writer wants exactness: "so GIPS allows private equity funds to be judged on the I R R, and that is how they usually report."
- "Evidence on whether active funds beat index funds comes in March": W26 (#1 passive, #3 active) fits, but W5 #7 (market efficiency, Sun 6 Dec) may also touch the evidence. Not wrong as a plan statement.
- Ep003 promised duration "in week eight". The plan update gives the new date (early February) without naming the old promise. Fine; it is still a correction.
- "If R squared is low, the alpha and the beta are both loose estimates": precision also depends on the number of observations, but for typical windows this holds and matches ep018 teaching.

VERDICT: 4 FIX, 0 FAIL

## Round 2 (re-check of changed lines only)

| # | Changed line | Check | Result |
|---|---|---|---|
| 1 | "Every euro of extra interest is a euro less profit before tax." (line 23) | Applied exactly; correct with the interest tax shield (CFA L1 Corporate Issuers). | PASS |
| 2a | "There are two direct channels." (line 21) | Applied exactly. | PASS |
| 2b | "Higher rates also work more slowly through customers: borrowing costs more, so people and firms spend less, and sales can fall later. And other things are not always equal, of course." (line 27) | Applied exactly; demand channel matches ECB transmission mechanism and CFA L1 Economics. The earlier phrase "these two channels" in the same paragraph still reads correctly, since it refers to the two direct channels just described. No numbers. | PASS |
| 2c | "Question seven. Name the two direct channels..." (line 65) | Applied exactly; the model answer (interest bill, discount rate) still matches. | PASS |
| 3 | Time-weighted return gloss (line 29) | Applied exactly; matches ep009 definition (TAUGHT row 93). One number in the sentence. Q8 now has its TWR re-explanation. | PASS |
| 4 | "Private equity is different. These funds buy whole companies that are not on the stock exchange, and they usually run for about ten years." (line 33) | Reworded version checked: private equity buyout funds buy unlisted companies (or take listed ones private); a closed-end fund life of about ten years, often with extensions, is standard (CFA L1 Alternative Investments). "Whole companies" fits buyouts, the main form; venture and growth funds buy stakes instead, but that simplification does not mislead here. One number. Q8 now has private equity defined. | PASS |

Check 6 update: Q8 is now PASS (TWR re-explained, private equity defined, IRR and GIPS FULL in ep020). The other rows are unchanged and still PASS.

VERDICT: PASS
