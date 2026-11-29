# CRITIC REPORT: Episode 010 "Benchmarks" (round 1, 29 Nov 2026)

Critic: fresh agent, did not write the script. Inputs: `episodes/010/script.txt`, `episodes/010/notes.md`, `market-news-lab/data/prices.csv` (local repo at commit f098c9d, `git fetch` shows main up to date with origin), GLOSSARY.md, scripts of eps 001-009 (prior teaching), ep 011 script (only to check the teaser), CURRICULUM.md (only to check "later in the course" promises).
Recompute script: `/tmp/claude-0/-home-user/80aa9b58-d2bc-5482-8c78-ebe2c3e5d53a/scratchpad/critic010/calc.py`; word and number-per-sentence scan: `.../critic010/wc.py`.

Spoken length: **1,764 words** excluding [pause] lines (target 1,700-1,900): PASS.

## Recomputed market numbers (own script)

| Spoken | Data (prices.csv) | My result | Match |
|---|---|---|---|
| Nasdaq 100 this week "almost seven percent" | NDX 2026-11-20 25028.98 -> 2026-11-27 26726.39 | +6.78% | yes |
| S&P 500 this week "about five and a half" | SPX 6910.39 -> 7297.49 | +5.60% | yes |
| Nasdaq 100 past year "about five percent" | NDX 2025-11-28 25434.89 -> 2026-11-27 26726.39 | +5.08% | yes |
| S&P 500 past year "about six and a half" | SPX 6849.09 -> 7297.49 | +6.55% | yes |
| "the euro fell against the dollar" | EURUSD 1.159985 -> 1.097213 | euro -5.41%, dollar in euros +5.72% | yes |
| S&P 500 in euros "about twelve and a half", "roughly double" | SPX ratio x EURUSD ratio | +12.64%, 1.93x the dollar return | yes |

Data notes: 2026-11-26 (Thanksgiving) has no SPX/NDX row; 27 Nov is the latest close for both. All price returns (no dividends), as the script says.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1: "This is episode ten, Sunday, the twenty-ninth of November, the second of today's four." | Check 7: four numbers in one sentence (ten; the date; second; four). Dates count. | **FAIL** | Replace with: "This is episode ten, on Sunday, the twenty-ninth of November. It is the second of today's four episodes." |
| 2 | L27: "This week, from the Friday before to this Friday, the Nasdaq 100, full of technology companies, rose almost seven percent." (and L29, L33 "past year, Friday to Friday") | Check 2: numbers match the data (table above), but no spoken "as of" date anywhere for the market numbers. CRITIC.md: "Dates must say 'as of'." Ep 011 does this ("these are as of the twenty-seventh of November"). | **FIX** | Insert a new sentence before it: "These are closing prices as of Friday, the twenty-seventh of November." Then: "This week, from the Friday before to that Friday, the Nasdaq 100, full of technology companies, rose almost seven percent." |
| 3 | L27: "The fund just owned the sector that went up most." | Checks 2 and 3: the data contain no sector returns. It shows only that the Nasdaq 100 beat the S and P 500; "the sector that went up most" is unproven. | **FIX** | "The fund just owned the index that went up more." |
| 4 | L65 (model answer): "For example, a technology fund measured against the S and P 500 looked brilliant this week only because technology led." | Checks 2 and 3: same as #3. "Technology led" is a claim about the market that the data cannot show. What the data show is that the Nasdaq 100 beat the S and P 500. | **FIX** | "For example, a technology fund measured against the S and P 500 looked brilliant this week only because the Nasdaq 100 beat the S and P 500." |
| 5 | L35: "And it works the other way too: in a year when the euro rises, American assets lose value in euros." | Check 1: a simplification that becomes wrong. A rising euro takes away some euro value, but the assets lose value in euros only if the currency loss is bigger than their dollar gain (CFA L1 currency exchange rates; unhedged return is about local return plus currency return). | **FIX** | "And it works the other way too: in a year when the euro rises, the currency move cuts the euro value of American assets." |
| 6 | L41: "A style index, for example growth or value companies, or small companies, when the manager has a clear style." | Check 5: "growth" and "value" companies have not been taught (not in GLOSSARY or eps 1-9; styles come in W25 #4). | **FIX** | "A style index, for example growth companies, whose profits are expected to grow fast, or value companies, which look cheap compared with what they earn, or small companies, when the manager has a clear style." |
| 7 | L43: "A blended benchmark, a mix that matches a fund holding several asset classes. A balanced fund might use sixty percent a world stock index and forty percent a bond index." | Check 5: "asset classes" has not been taught (ep 1 taught asset allocation as "stocks, bonds and other things"). Check 8: "sixty percent a world stock index" is missing "in". | **FIX** | "A blended benchmark, a mix that matches a fund holding several kinds of assets, like stocks and bonds. A balanced fund might use sixty percent in a world stock index and forty percent in a bond index." |
| 8 | L47: "An absolute benchmark, like cash plus four percent, used by some hedge funds and multi-asset funds." | Check 5: "hedge funds" (W9 #6 / W39) and "multi-asset funds" have not been taught. | **FIX** | "An absolute benchmark, like cash plus four percent, used by some funds that are free to invest almost anywhere." |
| 9 | L51: "We'll measure it properly once you have learned standard deviation, in the next episode." | Checks 5 and 6: this reads as a promise that tracking error is measured next episode. Ep 011 never mentions tracking error. CURRICULUM: W26 #1 "Passive investing and tracking error", W50 "active risk". | **FIX** | "You will learn standard deviation in the next episode, and we will measure tracking error properly in the equity portfolio weeks." |
| 10 | L57: "Active return is the fund minus the benchmark." (and L1: "A return is the price change plus any income, as a share of what you put in.") | Check 7: formulas spoken in words ("minus", "plus ... as a share of"). This is borderline: L11 gives the same idea correctly as a definition ("the difference between ..."). The writer may contest it. | **FIX** | L57: "Active return is how far the fund finished above or below its benchmark." L1: "A return is what an investment earned, from its price and its income, compared with what you put in." |
| 11 | L9, L11, L13: benchmark definition; active (excess) return; passive defined by the benchmark | Check 1: CFA L3 Portfolio Performance Evaluation (benchmarks); BKM ch. 24; Grinold and Kahn ch. 1-2. Correct. | PASS | none |
| 12 | L15-25: properties (appropriate, specified in advance, investable, measurable and clear, owned) | Check 1: CFA L3 valid-benchmark properties (SAMURAI). Measurable plus unambiguous are merged fairly, and "owned" = accountable. "Reflective of current investment opinions" is left out, and the script says "the ones that matter most", so that is acceptable. | PASS | none |
| 13 | L39: cap weighting, "market value of the company's shares that investors can trade" | Check 1: S&P U.S. Indices Methodology (float-adjusted market cap); STOXX methodology (free float, capped). Correct. | PASS | none |
| 14 | L45: peer group weaknesses and survivorship bias | Check 1: CFA L3 (manager universes are not investable, cannot be specified in advance, and suffer survivorship bias); BKM ch. 24. Correct. | PASS | none |
| 15 | L33: currency mechanism, "roughly double" | Checks 1 and 2: the mechanism is correct; numbers recomputed (+12.64%, 1.93x). No arithmetic is spoken. | PASS | none |
| 16 | L49: liabilities as a benchmark; falling rates raise the value of the stream | Check 1: CFA L3 liability-relative benchmarks / LDI. Mechanism taught in ep 7 L11-17 and ep 8 recap ("A higher discount rate makes both worth less today"). | PASS | none |
| 17 | L55: extra risk beats the benchmark in good years; adjust "in the risk and return weeks" | Check 1: BKM ch. 24. CURRICULUM W5 "Risk and return" #5 Sharpe, Treynor, Sortino, M-squared confirms the promise. | PASS | none |
| 18 | Causes (check 3) | Apart from #3 and #4, the script gives no reason for any market move. | PASS after #3, #4 | see #3, #4 |
| 19 | Counter-view (check 4) | Best-known opposing views: benchmarking pushes managers to hug the index (Roll 1992 on tracking-error optimisation; Cremers and Petajisto 2009 on closet indexing; Baker, Bradley and Wurgler 2011, "Benchmarks as Limits to Arbitrage"), and goals-based investing says absolute or liability targets serve clients better. The script is fair: L51 names the "copy charging a higher fee" risk, and L47-49 give absolute and liability benchmarks with their trade-offs. It does not misstate either view. | PASS | none (an optional extra sentence is under "not proven") |
| 20 | Teaching clarity (check 5): examples | The 8 vs 10 example, the arrow and target image, the tech fund vs S and P 500 in two periods, and the currency example are correct and clear. Terms used before being taught: see #6, #7, #8. | PASS after #6-#8 | see #6-#8 |
| 21 | Numbers per sentence (check 7), all other sentences | My scan finds no other sentence with more than two numbers. Proper names are excluded; "twelve and a half ... double" is two. No step-by-step arithmetic. | PASS | none |
| 22 | Language (check 8) | "E T F", "S and P 500", "Nasdaq 100", "Euro Stoxx 50" are written so the voice reads them right. Only the grammar slip in #7. | PASS after #7 | see #7 |
| 23 | Rules (check 9) | No buy or sell advice. Ends with "Educational, not financial advice." No personal data. Slot B opens with a one-line link to ep 9 ("The markets were in episode nine"). | PASS | none |
| 24 | Length | 1,764 words | PASS | none |

## Check 6: questions match teaching

| Question | Where it was taught (episode, quote) | Result |
|---|---|---|
| Interview: "What makes a good benchmark, and why does the choice matter?" Model answer: yardstick; properties; investor's currency; total return; fake skill; tech fund example | Ep 10 L9 "A benchmark is the yardstick..."; L17-25 the five properties; L33-35 "must use a benchmark in euros"; ep 9 L19 "price return versus total return" and ep 10 L53 "total return, so dividends count on both sides"; L29 "A wrong benchmark turns market moves into fake skill"; L27 the tech fund example | PASS (example wording fixed by #4) |
| Q1: fund 8%, benchmark 10%, value added? | Ep 10 L11 "Fund up eight percent, benchmark up ten. The active return is minus two points." | PASS |
| Q2: euro investor, dollar rises: return in euros higher or lower? | Ep 10 L33 "When the dollar rises against the euro, everything priced in dollars is worth more euros." | PASS |
| Q3: why is the middle fund of a peer group weak (one reason)? | Ep 10 L45 "You don't know who is in the group until the end, you cannot invest in it, and funds that closed after bad results drop out ... survivorship bias" | PASS |
| Q4: what do we call a fund that simply copies an index? | Ep 4 L29 "In passive investing, the fund simply copies an index"; GLOSSARY ep 4 Passive / active; repeated in ep 10 L13 | PASS |
| Teaser: ep 11 average, standard deviation, volatility, "twenty percent volatility", a year of real prices | Ep 011 script L5 "Mean, standard deviation and volatility"; L15 "the past year from my data"; L23-25 "volatility of twenty percent" | PASS |
| Side promise L51: tracking error measured "in the next episode" | Ep 011 has no tracking error | FIX (see main table #9) |

## "Not proven" objections (listed only; they change nothing)
- EURUSD and the S and P 500 close at different times of day. This moves the euro figure by tenths of a point at most; "about twelve and a half" still holds.
- "Nasdaq 100, full of technology companies": technology is a majority of the weight, not the whole index. "Technology-heavy" (ep 9's wording) would be more precise.
- L35 "a European fund that holds American shares must use a benchmark in euros": a fund with a dollar share class can properly use a dollar benchmark for that class. The principle is the same currency basis as the fund's reported return.
- The counter-view could get one explicit sentence ("Critics say benchmarks push managers to hug the index"). The script is already fair without it.
- Ep 009 has the same four-number opening sentence as #1. It is already published, so it is not re-checked here; this is a pattern to avoid in eps 011-012 (ep 011 L1 has it too).
- Ep 4 says the evidence on active funds comes "in week nine", while ep 10 notes say W26. This is not in this episode, but it is inconsistent with the curriculum.

## Verdict
VERDICT: 9 FIX, 1 FAIL. FAIL: #1 (L1 has four numbers in one sentence). FIX: #2 no spoken "as of" date; #3 "sector that went up most" is unproven; #4 "only because technology led" is unproven; #5 "euro rises -> American assets lose value" is wrong as stated; #6 growth and value not taught; #7 "asset classes" not taught, plus the grammar slip; #8 hedge funds and multi-asset funds not taught; #9 tracking error falsely promised for the next episode; #10 formulas spoken in words in L57 and L1 (borderline).

## Round 2 (29 Nov 2026): re-check of changed lines only

| # | New line text (script.txt) | Check | Result |
|---|---|---|---|
| 1 | L1: "This is episode ten, on Sunday, the twenty-ninth of November. It is the second of today's four episodes." | Check 7: two numbers per sentence | PASS |
| 2 | L27: "These are closing prices as of Friday, the twenty-seventh of November. This week, from the Friday before to that Friday, ..." | Check 2: has an "as of" date; one number in the new sentence; figures unchanged and still match the data | PASS |
| 3 | L27: "The fund just owned the index that went up more." | Checks 2 and 3: supported by the data (NDX +6.78% vs SPX +5.60%) | PASS |
| 4 | L65: "...looked brilliant this week only because the Nasdaq 100 beat the S and P 500." | Checks 2 and 3: supported by the data | PASS |
| 5 | L35: "in a year when the euro rises, the currency move cuts the euro value of American assets." | Check 1: correct | PASS |
| 6 | L41: "A style index, for example an index of only small companies, when the manager has a clear style." | Check 5: no untaught terms; a small-company index is a valid style benchmark | PASS |
| 7 | L43: "...several kinds of assets, like stocks and bonds. A balanced fund might use sixty percent in a world stock index and forty percent in a bond index." | Checks 5 and 8: terms already taught; grammar now correct; two numbers | PASS |
| 8 | L47: "...used by some funds that are free to invest almost anywhere." | Check 5: no untaught terms | PASS |
| 9 | L51: "You'll learn standard deviation in the next episode, and that is the tool tracking error is built on." | Check 6: ep 011 L35 defines tracking error as "the standard deviation of the fund's active returns", so the promise is kept | PASS |
| 10 | L57: "Active return is how far the fund finished above or below its benchmark." | Check 7: no spoken formula | PASS |
| 10b | L1 recap "A return is the price change plus any income, as a share of what you put in." (kept) | I accept the writer's rebuttal. It is a definition taught in ep 9 L17 and contains no calculation. I flagged it as borderline in round 1. | PASS (resolved) |
| Length | 1,808 words excluding [pause] lines | target 1,700-1,900 | PASS |

Number-per-sentence scan of the whole script was re-run: no sentence has more than two numbers.

VERDICT: PASS
