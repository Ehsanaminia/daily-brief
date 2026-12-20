# CRITIC REPORT: Ep 052 (Thu 10 Dec 2026, slot E spaced review, no Atlas card)
Fresh critic. Inputs: script.txt, notes.md, ledger.md, meta.json; TAUGHT.md; earlier scripts 021, 022, 026, 027, 032, 035, 036, 037, 042, 046, 047, 050 (only to verify claims); WRITER.md s2, CURRICULUM.md s2, CRITIC.md.
No market prices are spoken, so prices.csv is not used. Per the run brief, the 14-day early-E conflict is accepted and not graded.

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Slot E format: no news (one-line link to ep 048), no new teaching, no interview corner, 8 items | WRITER.md s2 / CURRICULUM.md s2 slot E; eps 029/034/047 had the same format | PASS | - |
| 2 | Spoken length | My count: 1,341 words without [pause N]. Target for E without a card: 1,300-1,700 | PASS | - |
| 3 | Mechanism share | 4 of 8 (items 1, 3, 4, 7) = at most half | PASS | - |
| 4 | D overlap (D 042, D 046) | grep of 042/046 scripts: no quiz on GIGO, look-ahead, credit spread, paid risk, bid-ask, frontier, separation or advertising (042 line 87 only mentions "only market risk survives" in a week summary, not a question). Bootstrap limit, multiple testing, survivorship, optimiser, SML, volume and gross margin are avoided as the notes say | PASS | - |
| 5 | Early-E order: "picking up where Monday's review stopped", eps 021 to 037 | ep 047 is Mon 7 Dec (meta), and its notes name 021, 022, 025, 026, 027 as next. The ep 025 skip is explained in notes (today's D topic / D 042) | PASS | - |
| 6 | Item 1: GIGO; more paths make the answer less jumpy but cannot fix a wrong input; the average return is the input history tells us least about | ep 021 lines 33/49/63 say the same; tier 2: estimating a mean needs a long sample, while volatility can be estimated more precisely (Merton 1980, JFE; CFA L1 Quant) | PASS | - |
| 7 | Item 2: look-ahead bias; revised size-of-economy figure; point-in-time data | ep 022 line 37; definition matches TAUGHT row 178. GDP revisions are standard (BEA advance, second and third estimates) | PASS | - |
| 8 | Item 3: "the safest group of American company bonds paid about one percentage point over government bonds in early two thousand and seven" | The source series (ICE BofA US Corporate Index OAS, FRED BAMLC0A0CM, per notes and ep 026) covers the whole investment-grade group, AAA down to BBB. "The safest group" without a name suggests the top tier (AAA/AA), which is wrong for this series. Ep 026 said "the safest group ..., called investment grade"; today the name was dropped, so the claim gets less precise | FIX | Replace "the safest group of American company bonds paid about one percentage point over government bonds in early two thousand and seven." with "the safer, higher-rated group of American company bonds, called investment grade, paid about one percentage point over government bonds in early two thousand and seven." |
| 9 | Item 3 numbers: about 1 point early 2007, around 6 at end 2008 | Historical FRED values, taken from the ep 026 notes, which passed critic. I could not fetch FRED (host blocked by the proxy). From memory, the series was about 0.9-1.0 in early 2007 and peaked a little above 6 in December 2008, so "about"/"around" are fair. Historical values, so no "as of" is needed | PASS (not re-fetched) | - |
| 10 | Item 3 answer: wider spread, then higher yield, then lower price; most did not default; prices rose again when fear faded | ep 026 line 23; mechanism correct (government rate held constant in the question) | PASS | - |
| 11 | Item 4: only market risk earns a premium; index fund with 500 companies | ep 027 line 33; CAPM (CFA L1 PRR II; BKM ch. 9) | PASS | - |
| 12 | Item 5: last price vs bid/ask; you pay the ask; spreads widen in stress | ep 032; TAUGHT rows 199/200 | PASS | - |
| 13 | Item 6: frontier = top edge; inefficient = same risk more return or same return less risk; estimates carry error | ep 035/036 recap; Markowitz 1952 | PASS | - |
| 14 | Item 7: separation, Tobin 1958, cautious holds more cash, bold borrows | ep 036 line 13 uses the same wording. Tobin's paper was cash vs risky bundle; the borrowing/line form is the textbook version, and the notes say so. "In this model" plus "in real life ... mixes differ" is fair | PASS | - |
| 15 | Item 8: advertiser is the customer; ad money moves with the economy | ep 037 lines 19/53; Spotify 20-F risk factor (per ep 037 notes). Nothing that goes stale is spoken | PASS | - |
| 16 | Causes of market moves | Only historical: 2008 spreads widened on fear of defaults, from the published ep 026 sourcing (FRED + EGAM 2001 for the parts of the spread). No unsourced "why" | PASS | - |
| 17 | Check 7: formulas / numbers per sentence | No formulas or worked arithmetic. At most 2 numbers per sentence (most: "one percentage point ... two thousand and seven"; "two thousand and eight ... six") | PASS | - |
| 18 | Check 8: language / voice | Numbers are written as words. "Monte Carlo" and "Tobin" are fine for the TTS voice. No typos found | PASS | - |
| 19 | Check 9: statistical precision | No named performance statistic and no confidence range. Beta is named as a concept only | PASS | - |
| 20 | Names spoken | James Tobin only (1 person) | PASS | - |
| 21 | Teaser: "Tomorrow is Friday: week in review, Myth vs Math report, mock interview" | WRITER.md s2 v5: Fri A week review, Fri B Myth vs Math, Fri D mock interview | PASS | - |
| 22 | Check 10: ends with "Educational, not financial advice."; no buy advice; no personal data | Last line is correct. Item 7's "simple plan: one broad risky mix, and more or less cash" describes what the model implies, with no product or instruction to buy, so acceptable | PASS | - |
| 23 | Ledger: no new rows, no grade changes, reviewed-in additions to rows 52, 172, 178, 192, 199, 213, 214, 222, 232 | Each of these concepts is re-explained and quizzed in the script. A review does not raise a grade. Gap queue suggestions (rows 193, 223, 189 LIGHT) are correct per TAUGHT.md | PASS | - |

## Check 6: questions vs TAUGHT.md
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1 ten times more paths, wrong average | Monte Carlo (170), GIGO (172) | FULL 021 (rows 170, 172); re-explained in item 1 | PASS |
| Q2 revised economy figure, which bias | backtest (174), look-ahead bias (178) | FULL 022; re-explained in item 2 | PASS |
| Q3 fear rises, price of your company bond | credit spread (52), see-saw (32) | 52 FULL 026, re-explained in item 3; 32 FULL 003, explained in ep 050 primer line 7 (within the last 4 episodes) and in ep 047 | PASS |
| Q4 why market risk is paid, not specific | specific vs market risk (191), only market risk paid (192), diversification (35), beta (137/159) | 191/192 FULL 027; 35 FULL 014; 137 FULL 014, 159 FULL 018 (beta only named in the answer); re-explained in item 4 | PASS |
| Q5 buy now: bid or ask | bid, ask, spread (199), stress widening (200) | FULL 032; re-explained in item 5 | PASS |
| Q6 below the top edge | risk-return map (210), curve (211), inefficient (213), frontier (214) | FULL 035; re-explained in item 6 | PASS |
| Q7 cautious and bold hold the same risky mix | capital allocation line (220), separation (222) | FULL 036; re-explained in item 7. T-bill (221 LIGHT) and market portfolio (223 LIGHT) are not needed or named | PASS |
| Q8 who is the customer | business model (230), advertising model (232) | FULL 037; re-explained in item 8 | PASS |
| Teaser | Friday slots | WRITER.md s2 | PASS |

## "Not proven" objections (change nothing)
- Item 4 states the CAPM view that only market risk is paid without a counter-view. Empirically, beta alone explains returns poorly (Fama and French 1992), and some argue idiosyncratic risk is priced when investors are not diversified (Merton 1987). Acceptable for a review that recalls ep 027 as taught, since the question is framed as theory ("should ... expect").
- Item 3 spread values were not re-fetched (FRED blocked here). They rely on the ep 026 notes.
- Item 2 wording "uses this year's revised figure ... but on each past date" is slightly compressed, but clear enough.

VERDICT: FIX/FAIL (1 items)
