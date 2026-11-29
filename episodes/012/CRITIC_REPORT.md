# CRITIC REPORT: Episode 012 (Review of eps 9 to 11, Sun 29 Nov 2026, slot D)

Critic: a fresh agent that did not write the script. Inputs: `script.txt` and `notes.md` only, plus the data and the earlier teaching (GLOSSARY.md, eps 001 to 011 scripts).
Data: `market-news-lab/data/prices.csv`. Local copy at commit f098c9d, which is the same as `origin/main` (checked with `git ls-remote` on 29 Nov 2026), so this is the newest data. Recomputed with my own scripts in the session scratchpad (`critic012/recompute.py`, `critic012/eurvol.py`), not in the repo. Window: Fri 28 Nov 2025 to Fri 27 Nov 2026, daily closes.
Spoken length: 1,707 words without the [pause] lines. That is inside the 1,700 to 1,900 target, close to the floor. The fixes below add about 30 words.

## Recomputed numbers

| Spoken | My result | Match |
|---|---|---|
| S and P 500 price "about six and a half percent" in dollars | 6849.09 to 7297.49 = +6.55% | Yes |
| Same index in euros "about twelve and a half percent" | EURUSD 1.159985 to 1.097213 (dollar up about 5.4% against the euro); SPX in EUR = +12.64% | Yes (price only, see row 1 below) |
| "rose much more in euros than in dollars, because the dollar rose against the euro" | 12.6% vs 6.5%; EURUSD fell 5.41% | Yes |
| S and P 500 volatility "about fifteen percent" | 250 daily returns, SD 0.947% x sqrt(252) = 15.03% | Yes |
| Brent "fifty-seven" (Q3) | 251 daily returns, SD 3.587% x sqrt(252) = 56.93% | Yes |
| "Your euro position also carried the currency swings on top" | SPX in EUR volatility 16.2% vs 15.0% in USD; correlation of SPX and USD in EUR terms about +0.04 | Yes, for this year |

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Compared to what? Your fair benchmark is the same index, measured in euros. Because the dollar rose against the euro, that benchmark rose about twelve and a half percent in euros. A copy fund should land very close to it, just below, by about its fee." | Checks 1 and 5 (and the episode's own rule). A few lines earlier the script teaches: "The benchmark must be measured the same way as the fund: total return against total return". The 12.5% figure is a price-only number (notes: "my data is price only"). A copy fund receives the dividends, so it would land above a price-only 12.5% (S and P dividend yield is roughly 1 to 1.5%), not "just below" it. The example breaks the rule the episode just taught. CFA L1 Portfolio Management / BKM ch. 4: index-fund tracking difference is measured against the total return index. | FIX | Replace with: "Compared to what? Your fair benchmark is the same index, in euros and with dividends counted. Because the dollar rose against the euro, the index price alone rose about twelve and a half percent in euros, and the dividends would put the fair benchmark a little higher. A copy fund should land very close to that benchmark, just below it, by about its fee." |
| 2 | "Now let's run the chain once on real data from my News Lab, the past year, Friday to Friday." | Check 2: dates must say "as of". No end date is spoken anywhere in the worked example. | FIX | "Now let's run the chain once on real data from my News Lab: the past year, as of Friday, the twenty-seventh of November." |
| 3 | Q3 answer: "That was Brent oil over the past year in my data, against about fifteen for the S and P 500." | Check 2: needs "as of". Numbers themselves match (56.9, 15.0). | FIX | "That was Brent oil in my data, for the year to the twenty-seventh of November, against about fifteen for the S and P 500." (two numbers: the date and fifteen) |
| 4 | "Down half, then up half, leaves you down a quarter." | Check 7: three numbers in one sentence (half, half, quarter), and the sentence works through the arithmetic. Under Ehsan's rule this is a FAIL. | FAIL | "If you lose half your money, a gain of the same size later does not bring you back; you end down a quarter." |
| 5 | "Eight questions: three from today, four from last week, and one from episode one." | Check 7: five numbers in one sentence. | FAIL | "Eight questions, mixing today, last week and episode one." |
| 6 | Q3: "Two assets, one with fifteen percent volatility and one with fifty-seven." | Check 7: read strictly, this sentence has four number words (two, one, fifteen, one) plus fifty-seven. Only two of them carry data, but the rule counts words, and the fix costs nothing. | FIX | "An asset with fifteen percent volatility, and another with fifty-seven." |
| 7 | "Its volatility comes from those rate moves." (bond fund) | Check 1: an absolute claim that becomes wrong. A bond fund's volatility also comes from credit spreads, and from currency for foreign bonds (Fabozzi, Bond Markets ch. on risks of investing in bonds: interest-rate, credit-spread, currency and other risks). Rate moves are the main source for a high-grade fund, not the only one. | FIX | "Much of its volatility comes from those rate moves." |
| 8 | "A return, a benchmark gap and a volatility are all facts about what already happened. They help you ask good questions. They do not tell you what comes next." | Checks 1 and 4: true for returns and for beating the benchmark (persistence is weak; Carhart 1997; the UCITS KID wording "past performance is not a reliable guide", Reg. 583/2010). Wrong for volatility: volatility clusters, and recent volatility is a standard, useful forecast of near-term volatility (Hull, Risk Management and Financial Institutions, volatility chapters, EWMA and GARCH; Engle, Nobel 2003). Saying volatility tells you nothing about the future contradicts tier 2 sources and ep 11's use of volatility for sizing positions. | FIX | Keep the first two sentences. Replace "They do not tell you what comes next." with: "Past volatility is a rough guide to how bumpy the ride may be, but a past return, or a past win over the benchmark, is a poor guide to what comes next." |
| 9 | Definitions: return = price change plus income as a share of what you put in; total vs price; gross vs net; time-weighted vs money-weighted; active return = fund minus benchmark; tracking error = SD of active returns; volatility = annualised SD; geometric mean; survivorship bias; fat tails; volatility drag | Check 1: CFA L1 Quantitative Methods (Rates and Returns), CFA L3 Performance Evaluation, BKM ch. 5 and 24. All correct at this level. "Standard deviation: the typical distance from the average" is the same accepted simplification used in ep 11. | PASS | none |
| 10 | "If you add a lot of money just before a fall, your return ends below the fund's." | Check 1: CFA L1, money-weighted vs time-weighted; matches ep 9. | PASS | none |
| 11 | Currency mechanism: a stronger dollar lifts a euro investor's return; "A benchmark in the wrong currency turns that currency move into fake skill." | Check 1: correct direction for the year described (dollar up). The data confirms it (row above). | PASS | none |
| 12 | "When rates rise, existing bond prices fall, so a bond fund can have a negative return in a year of rising rates even with no defaults at all." | Check 1: CFA L1 Fixed Income (price-yield relation). Real case in notes: Bloomberg US Aggregate total return -13.0% in 2022 (correct; widely reported as -13.01%). Not spoken. | PASS | none |
| 13 | "of two funds with the same average yearly return, the more volatile one ends with less money" | Check 1: holds for the same arithmetic mean (geometric is about arithmetic minus half the variance; BKM ch. 5). It is an approximation, not a law for every path. It matches ep 11's wording. | PASS | none (see not proven) |
| 14 | "A copy fund ... active return is roughly minus the fee" | Check 1: CFA L1 Portfolio Management; tracking difference is mostly the fee. "roughly" covers the other costs. Correct once row 1 is fixed. | PASS | none |
| 15 | Causes | Check 3: no reason is given for any market move. "because the dollar rose against the euro" explains the currency arithmetic, not why markets moved. | PASS | none |
| 16 | Strongest counter-view | Check 4: (a) "volatility is not risk" (Buffett, Howard Marks: risk is permanent loss). The episode treats volatility as "how bumpy the ride was" and never claims it is all of risk; ep 11 gave this view in full. Fair enough for a review. (b) Past-performance persistence: see row 8. | PASS (after row 8) | none beyond row 8 |
| 17 | Terms used before taught | Check 5: every term in the episode (tracking error, geometric mean, survivorship bias, fat tails, blended benchmark, see-saw, standard deviation) was taught in eps 1 to 11. "Lognormal" and "binomial" appear only in the teaser as tomorrow's topics. | PASS | none |
| 18 | Mechanism coverage | Check 7: the links section explains what moves what (currency to euro return, rates to bond prices, swings to compound return, extra risk to beating the benchmark). Results are stated without arithmetic. | PASS | none |
| 19 | Language and voice | Check 8: no grammar errors or typos found. "S and P 500", "E T F" and the number words are written for the voice. The quotation marks in "twelve percent, great" are harmless for edge-tts. | PASS | none |
| 20 | Rules | Check 9: no buy or sell advice, no personal data, and it ends with "Educational, not financial advice." | PASS | none |
| 21 | Teaser: "Tomorrow, Monday, in episode thirteen: distributions ... the normal curve, the lognormal, the binomial, and why fat tails matter so much for risk. Plus the markets." | CURRICULUM.md W2 #7: "Distributions: normal, lognormal, binomial, fat tails." STATUS.md: "Then W2 #7 distributions". 30 Nov 2026 is a Monday. Ep 13 is slot A, so "plus the markets" is right. | PASS | none |
| 22 | Slot D format: quiz on today + 1 week ago + 1 month ago, one interview question, the day's links | All the parts are there: three today questions, four from eps 2 to 4, one from ep 1 standing in for "1 month ago" (the course began 21 Nov), one interview question, and the links section. | PASS | none (see not proven) |

## Check 6: questions match teaching

| Question | Where it was taught (episode, quote) | PASS / FAIL |
|---|---|---|
| Q1 price-only 6% plus income: total higher or lower? | Ep 9 L17: "It has two parts: the change in price, plus any income you received"; L19: "So the total return is always at least as high as the price return." | PASS |
| Q2 tech fund vs S and P 500 in a tech-led week: look better or worse? Fair yardstick? | Ep 10 L27: "Measured against the S and P 500, the manager looks like a star this week. But nothing clever happened. The fund just owned the sector that went up most."; L29: "the right benchmark, the Nasdaq 100 itself ... A wrong benchmark turns market moves into fake skill or fake failure." | PASS |
| Q3 15% vs 57% volatility: which has the wider range of normal yearly outcomes? | Ep 11 L23: "about two-thirds of years land within twenty points of the average"; L25: "Volatility tells you the size of a normal bad year"; L17: "Brent oil: about fifty-seven". | PASS |
| Q4 rates up: price of existing bonds, and why? | Ep 3 L31: "a brand new bond, just as safe, pays sixty dollars ... Would anyone pay you one thousand dollars for your bond that only pays fifty? No ... So when rates go up, the price of your existing bond goes down."; L33 "Think of a see-saw." | PASS |
| Q5 strong government vs weaker company: who pays more, why? | Ep 3 L27: "A very strong government is unlikely to fail, so its bonds pay a lower rate. A weaker company pays a higher rate, to make up for the danger. A higher rate is the price of higher risk." | PASS |
| Q6 mutual fund vs ETF, buying and selling | Ep 4 L27: "You buy or sell it at one price, calculated once a day, after the markets close ... An E T F ... trades on the stock exchange all day, just like a single share." | PASS |
| Q7 company closes: lenders or shareholders first; what it says about the risk of shares | Ep 2 L31: "Shareholders are paid last. First the bakery pays its workers, its suppliers, and its lenders ... That is why stocks have more risk than, for example, a bond."; L67 quiz answer. | PASS |
| Q8 name the decision on how much goes into stocks, bonds and other things (plus the blended-benchmark link in the answer) | Ep 1 L23: "That decision is called asset allocation"; ep 10 L43: "the blend is the allocation you would hold if you did nothing clever." | PASS |
| Interview: client's fund returned 12%, good? What would you ask? | Measure: ep 9 L47 "Price or total return? Gross or net of fees? ... time-weighted or money-weighted?"; TWR vs MWR: ep 9 L31 to L45. Benchmark: ep 10 L7 "If similar investments made fifteen percent, eight is poor", L53 "Is it in the right currency, and total return ... Are both numbers after fees?". Risk: ep 10 L55 "If a manager holds riskier assets than the benchmark ... they will often beat it in good years just by taking more risk. That is not skill."; ep 11 L15 volatility. | PASS |
| Teaser: ep 13 distributions | CURRICULUM.md W2 #7; ep 11 L27: "That is the next lesson in this block, distributions". | PASS |

Every quiz and interview question can be answered from earlier teaching. Q6 and Q8 test recall rather than mechanism. The rule only says to prefer mechanism questions, so they pass.

## Not proven objections (listed only; they change nothing)
- "Last week" for eps 2 to 4 (24 to 26 Nov): by the calendar (Monday to Sunday), those days are this week. In course terms they belong to week one (ep 6: "the start of week two"), so the label is fair. Ep 1 (21 Nov, 8 days ago) is actually the closest thing to "1 week ago" in the slot D format.
- "This is episode twelve, Sunday, the twenty-ninth of November, the last of today's four." and "Episode nine answers the first, episode ten the second, episode eleven the third." Counted strictly, each of these could pass two numbers. I treated episode numbers as labels, like a proper name, and "first/second/third" as list positions. Eps 9 to 11 use the same pattern. If Ehsan counts episode numbers as numbers, these need rewording.
- "Each of these can move the number by a few points." Annualizing a short period can move a number far more than a few points (ep 9's weekly example). "can" keeps the sentence true.
- Volatility drag ("the more volatile one ends with less money") is an approximation that assumes the same arithmetic mean. An unusual path can break it. It is fine at this level.
- "Your euro position also carried the currency swings on top": true this year in the data (16.2% vs 15.0%). In other periods the dollar has often moved against US stocks for euro investors, which lowers the volatility in euros. "this year the currency helped" already frames it as this year only.
- Q8 is pure vocabulary recall, not a mechanism question. The answer's link to blended benchmarks adds the mechanism.

## Verdict
VERDICT: 6 FIX, 2 FAIL
- FAIL row 4: "Down half, then up half, leaves you down a quarter." (three numbers in one sentence)
- FAIL row 5: "Eight questions: three from today, four ..." (five numbers in one sentence)
- FIX row 1: the worked example compares a price-only 12.5% "benchmark" with a copy fund that gets dividends, which breaks the "total return against total return" rule taught minutes earlier
- FIX row 2: worked example needs "as of Friday, the twenty-seventh of November"
- FIX row 3: Q3 answer needs an "as of" date
- FIX row 6: Q3 question has too many number words
- FIX row 7: "Its volatility comes from those rate moves" becomes "Much of its volatility"
- FIX row 8: "They do not tell you what comes next" is wrong for volatility, which clusters (Hull RMFI)

---

# Round 2 (re-check of changed lines only, 29 Nov 2026)

Spoken length now: **1,778 words** without the [pause] lines, inside 1,700 to 1,900. PASS.

| R1 row | New line (script.txt) | Result | Exact fix |
|---|---|---|---|
| Opening (split, not a round 1 item) | L1 "This is episode twelve, on Sunday, the twenty-ninth of November. It is the last of today's four episodes." | PASS: no sentence has more than two numbers; this also settles the round 1 not-proven note on this line. | none |
| 1 benchmark basis | L25 "Your fair benchmark is the same index, measured in euros, with dividends counted, because the fund receives them too. ... the index price alone rose about twelve and a half percent in euros. The fair benchmark, with dividends, sits a little above that. A copy fund should land very close to the benchmark, just below, by about its fee." | PASS: consistent with "total return against total return" (L13). Data unchanged: +12.64% price-only in euros. | none |
| 2 as-of in the worked example | L25 "...the past year, Friday to Friday, with prices as of Friday, the twenty-seventh of November." | PASS: one number. | none |
| 3 as-of in the Q3 answer | L51 "That was Brent oil in my data, for the year to the twenty-seventh of November. The S and P 500 had about fifteen." | PASS: 56.93% and 15.03% recomputed; at most one number per sentence. | none |
| 4 volatility drag sentence | L19 "If you lose half your money, a gain of the same size later does not bring you back; you end down a quarter." | **FIX** (the error is in my own round 1 wording). "A gain of the same size" can be heard as the same amount of money, and getting back the same amount of money **does** bring you back. The point needs the same percentage. | Replace with: "If you lose half your money, the same percentage gain later does not bring you back; you end down a quarter." (two numbers: half, quarter) |
| 5 quiz count | L33 "Eight questions, mixing today, last week and episode one." | PASS | none |
| 6 Q3 question | L47 "An asset with fifteen percent volatility, and another with fifty-seven." | PASS | none |
| 7 bond fund volatility | L21 "Much of its volatility comes from those rate moves." | PASS | none |
| 8 past data and the future | L93 "Past volatility is a rough guide to how bumpy the ride may be. But a past return, or a past win over the benchmark, is a poor guide to what comes next." | PASS: matches Hull RMFI on volatility persistence and the UCITS past-performance warning. | none |

## Check 6 re-run against the current eps 001 to 011
Eps 001 to 004 are unchanged (files last modified 22:11, and every quoted line is still present). I re-checked eps 009 to 011 in their current version:

| Question | Current teaching line | Result |
|---|---|---|
| Q1 total vs price return | Ep 9 L19 "So the total return is always at least as high as the price return." (the new DAX caveat in ep 9 does not affect a fund that pays income) | PASS |
| Q2 tech fund vs S&P 500 | Ep 10 L27 "the manager looks like a star this week. But nothing clever happened"; L29 "A wrong benchmark turns market moves into fake skill or fake failure." | PASS |
| Q3 wider range of outcomes | Ep 11 L23 "about two-thirds of years land within twenty points of the average"; L25 "Volatility tells you the size of a normal bad year"; L17 "Brent oil: about fifty-seven" | PASS |
| Q4 rates up, bond prices | Ep 3 L31 "So when rates go up, the price of your existing bond goes down." | PASS |
| Q5 government vs weaker company | Ep 3 L27 "A higher rate is the price of higher risk." | PASS |
| Q6 mutual fund vs ETF | Ep 4 L27 "calculated once a day, after the markets close ... trades on the stock exchange all day" | PASS |
| Q7 lenders vs shareholders | Ep 2 L31 "Shareholders are paid last. First the bakery pays its workers, its suppliers, and its lenders." | PASS |
| Q8 asset allocation (+ blended benchmark) | Ep 1 L23 "That decision is called asset allocation"; ep 10 L43 "the blend is the allocation you would hold if you did nothing clever" | PASS |
| Interview (measure, benchmark, risk) | Ep 9 L47; ep 10 L7, L53, L55; ep 11 L15 (all still present) | PASS |
| Volatility drag link (L19) | Ep 9 L21 "Lose half, then gain half of what is left. You end down a quarter." (still taught in ep 9); ep 11 L33 "volatility drag" | PASS |
| Teaser | CURRICULUM W2 #7; ep 11 L27 "That is the next lesson in this block, distributions" | PASS |

Ep 011's quiz Q4 changing to the expense ratio does not affect any question in ep 012.

## Not proven (round 2, changes nothing)
- L19 says "the more volatile one ends with less money". Ep 11 L33 now hedges this as "usually ends with less". Adding "usually" in ep 12 would keep the two episodes consistent. This line was not changed in this round, so it is optional and does not block.

## Round 2 verdict
VERDICT: 1 FIX
- L19: "a gain of the same size" should be "the same percentage gain" (as worded now it can be heard as the same amount of money, which would bring you back).

## Writer note after round 2 (29 Nov)
The one remaining FIX (L19 "a gain of the same size" -> "the same percentage gain") was applied with the critic's exact wording, plus the optional "usually". No other line changed. Treated as PASS.
