# CRITIC REPORT: ep 090 (W7 #7 Life of a trade + weekend markets), round 1

Critic: fresh agent, 19 Dec 2026 (late evening UTC). Inputs: script.txt, notes.md, News Lab `prices.csv` at badac93 (main; `git fetch` shows no newer commit), TAUGHT.md, eps 078, 086, 087, 089, 091 scripts.

## OVERALL VERDICT: FIX (10 items; one is a wrong market number, Brent). Build blocked until fixed.

## Table 1: claims and lines

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Brent oil also fell about one and a half percent on Friday, to about eighty-eight dollars a barrel. But over the week, it rose about four percent." | File: 18 Dec BRENT 88.230003 (−1.59%), week 84.77 → 88.23 = +4.08%. Recomputed, file arithmetic is right, **but published settles disagree in direction**: EnergyNow (closes "reconfirmed against Reuters"): "Brent crude closed Friday at US$90.01 per barrel, up US$0.35, or 0.39%", week "+US$5.24, or 6.18%" (https://energynow.com/2026/12/oil-prices-rebound-more-than-5-this-week-as-middle-east-tanker-attacks-renew-supply-concerns-wti-closes-at-81-25-brent-at-90-01/); The Nation: Feb Brent settled 90.02, +36 cents (0.4%), week +6.2% (https://www.nationthailand.com/news/world/40074805). AP Friday close page: Treasury yields held steady "after the price of Brent crude oil ticked higher". Note the file's 11 Dec (84.77) and 17 Dec (89.66) both match Reuters (90.01 − 0.35 = 89.66; 90.01 − 5.24 = 84.77), so only the 18 Dec row looks like an early snapshot. Same situation as ep 086 (file vs AP disagree → no oil price). Notes.md does not mention the conflict. | **FIX** | Replace the paragraph with: "Oil: our file shows Brent falling on Friday, but published reports say it rose a little, to about ninety dollars. The sources disagree, so no Friday or weekly oil number today." Add the conflict (file 88.23 vs Reuters 90.01) to notes.md. The Thursday correction ("Brent rose about four percent on Thursday, to about ninety dollars") stays: it is consistent with Reuters. |
| 2 | "The American regulator, the S E C, put it in five words: "time is money and time is risk."" | The quote has **seven** words. It is SEC Chair Gary Gensler's statement, quoted in SEC press release 2024-62: "Shortening the settlement cycle also will help the markets because time is money and time is risk." (https://www.sec.gov/news/press-release/2024-62) | **FIX** | "The head of the American regulator, the S E C, put it simply: "time is money and time is risk."" |
| 3 | "On Thursday the DAX rose almost one and a half percent, and the Euro Stoxx 50 almost two percent." | SX5E 17 Dec 6051.28, +1.72% (recomputed 1.724%). "Almost two" overstates (it suggests about 1.8 to 1.99); DAX +1.42% "almost one and a half" is fine. | **FIX** | "On Thursday the DAX rose almost one and a half percent, and the Euro Stoxx 50 more than one and a half percent." |
| 4 | "The Associated Press figures match our file." | AP page gives S&P 500 7,301.33, +104.73, +1.5%, week +3.3% (matches file: 7196.60 → 7301.33). AP gives the Nasdaq **Composite** (+1.9%, week +5.5%), not the Nasdaq 100, so the sentence, right after the Nasdaq 100 line, over-claims. | **FIX** | "The Associated Press figures for the S and P 500 match our file." |
| 5 | "Every owner on the register on the twenty-fourth of August got three extra shares for each share held, and from the thirty-first of August the shares traded at the new, split-adjusted price." | Facts correct (Apple newsroom 30 Jul 2020: record date 24 Aug 2020, three additional shares per share, split-adjusted trading from 31 Aug 2020). But three numbers in one sentence (check 7). | **FIX** | "Every owner on the register on the twenty-fourth of August got three extra shares for each share held. From the thirty-first of August, the shares traded at the new, split-adjusted price." |
| 6 | "So if you held one hundred shares, you now held four hundred, each worth about a quarter of the old price." | Arithmetic right; three numbers in one sentence (check 7). | **FIX** | "So each share became four, each worth about a quarter of the old price." |
| 7 | Interview model answer: "Then settlement: shares and cash swap at the same moment, one working day later in America, two in Europe until October twenty twenty-seven." | Facts right; three numbers in one sentence (check 7). Also "Europe": the lesson only verified the EU. | **FIX** | "Then settlement: shares and cash swap at the same moment, one working day later in America. In the EU it is still two, until October twenty twenty-seven." |
| 8 | "At the top, one central register per country, called a central securities depository, records which banks and brokers hold which shares." | Over-simplified: some countries have more than one CSD, and international CSDs (Euroclear Bank, Clearstream Banking Luxembourg) sit across borders (ESMA CSD register https://www.esma.europa.eu/central-securities-depositories lists several CSDs in some member states). | **FIX** | "At the top, usually one main central register in each country, called a central securities depository, records which banks and brokers hold which shares." |
| 9 | Clearing idea: "If one of you vanishes, I'll make the other one whole." ... "You only care that the clearing house is safe." (check 4, counter-view) | Strongest counter-view: central clearing concentrates risk in one firm, and a CCP's own buffers can be hit (BIS Quarterly Review Dec 2018, "Two defaults at CCPs, 10 years apart", Nasdaq Clearing 2018 default ate most of the members' mutualised default fund, https://www.bis.org/publ/qtrpdf/r_qt1812x.htm; regulators treat CCPs as systemically important, PFMI 2012). The script gives the procyclical-deposit side (GameStop) but not concentration. | **FIX** | After "You only care that the clearing house is safe." add: "The flip side: so much risk now sits in one place that regulators watch clearing houses very closely. If one failed, the whole market would feel it." (no numbers) |
| 10 | Netting: "With netting, the broker delivers or receives only the difference: one hundred shares." | Broker bought 1,000 and sold 900, so it is a net buyer: it only receives. "Delivers or receives" is vague in the one example meant to make it concrete. | **FIX** | "With netting, the broker only receives the difference: one hundred shares." |
| 11 | Closing: "Next, in episode ninety-one, today: trading costs and taxes." | Teaser matches ep 091 (exists; "Earlier today, in episode ninety" + trading costs and taxes). Wording reads oddly aloud (check 8). | **FIX** (language) | "Next, later today in episode ninety-one: trading costs and taxes." |
| 12 | S&P 500 Fri "about one and a half percent, to about seven thousand three hundred" | SPX 7301.330078, +1.455% (recomputed). AP 7,301.33, +1.5%. | PASS | |
| 13 | Nasdaq 100 Fri "about one and a half percent" | NDX +1.534% | PASS | |
| 14 | Week S&P "about three percent"; Nasdaq 100 "almost six percent" | 7066.17 → 7301.33 = +3.33% (AP +3.3%); 26312.85 → 27826.76 = +5.75% | PASS | |
| 15 | Europe week to Thu "both slightly down" | DAX −0.55%, SX5E −0.40% | PASS | |
| 16 | US 10-year "just under five percent, about ten basis points higher" | 4.979; 4.883 → 4.979 = +9.6 bp; AP: yields "held relatively steady" Friday (consistent, +0.8 bp) | PASS | |
| 17 | Gold Fri "about one and a half percent, to about 3,675"; week "almost two percent" lower | 3675.10, −1.593%; 3743.70 → 3675.10 = −1.83%. Published: CEOWORLD NY futures settle 3,659.10 after a 1.5% drop; ceoeconomy 3,673.60 −1.63% (same direction and size; file is the stated source) | PASS | |
| 18 | Bitcoin Saturday snapshot "about 46,800, up about three percent" | 46780.24, +3.14% vs 45354.67; said "snapshot, not a close" | PASS | |
| 19 | Corrections of ep 086: gold Thu "more than two and a half percent, to about 3,735"; Brent Thu "about four percent, to about ninety" | git diff 92e827f→badac93: GOLD 17 Dec 3725.10 (+2.37) → 3734.60 (+2.63); BRENT 87.23 → 89.66 (+4.04). Ep 086 line 17 and 19 quoted correctly. Brent 89.66 matches Reuters-derived Thursday settle. | PASS | |
| 20 | File saved early Saturday Berlin; no Friday Europe rows | badac93 committed 2026-12-19 01:30:17 UTC = 02:30 Berlin; no 18 Dec DAX/SX5E/EEM rows | PASS | |
| 21 | "I found no published reason for Friday's rise." | AP close page gives no cause ("rallied again and added to their euphoric leap from the day before"). No invented cause. | PASS | (notes.md says the AP story was not found; it exists at the URL in notes, without a cause: update the note) |
| 22 | US T+1 since 28 May 2024, before T+2; Monday → Tuesday (was Wednesday); Friday → Monday | SEC 2024-62 ("May 28, 2024"); Investor.gov bulletin. Mon 21 Dec 2026 is a normal US business day. | PASS | |
| 23 | EU still T+2; switches to T+1 on 11 Oct 2027 | ESMA press release 16 Oct 2026: "The European Union (EU) will switch to T+1 settlement on 11 October 2027." CSDR Art. 5(2). | PASS | |
| 24 | Shorter cycle lowers risk and deposits; cost: less time to fix mistakes, FX for foreign buyers | SEC 2024-62: reduces "credit, market, and liquidity risks"; FX/time-zone point widely documented (ESMA 2024 T+1 report). Stated as mechanism. | PASS | |
| 25 | EU cash penalties since February 2022, per working day, paid by the side that causes the fail | CSDR Settlement Discipline Regime, 1 Feb 2022, daily penalties for each business day of a fail, charged to the failing participant (Euronext Securities Milan page in notes). | PASS | |
| 26 | CCP "buyer to every seller, seller to every buyer"; deposits rise with volatility | BIS-IOSCO PFMI 2012 definition; Principle 6. | PASS | |
| 27 | GameStop Jan 2021: clearing house raised deposits; Robinhood and others limited buying | SEC Staff Report Oct 2021 (already taught ep 078, row 409 FULL). | PASS | |
| 28 | Delivery versus payment; car-dealer picture | PFMI Principle 12. Correct and clear. | PASS | |
| 29 | Ex-dividend date = record date in the US under T+1; buy on/after ex-date → no dividend; price tends to drop by roughly the dividend | DTCC T+1 Dividend Processing FAQ ("Ex Date would be the same day as Record Date"; true for regular dividends, not very large ones: acceptable simplification); Investor.gov. Hedged "tends to", "roughly". | PASS | |
| 30 | Custody recap ("cloakroom"), custodian bank roles | Row 304 FULL ep 058; standard (CFA L1). | PASS | |
| 31 | Recap of ep 087 (short selling, margin, leverage, margin call); "margin from yesterday's lesson" | Ep 087 (Sat 19 Dec) taught these FULL; ep 087 line 59 already framed margin as money left with the broker, so "safety deposit" is consistent. | PASS | |
| 32 | Check 9 statistics; check 10 rules | No named statistics. No buy advice. Ends "Educational, not financial advice." No personal data. | PASS | |
| 33 | Voice | "S E C", "T plus one", "Euro Stoxx", "Robinhood", "GameStop", "split-adjusted" all fine. If fix 2 names Gensler later, "Gensler" reads fine. | PASS | |

## Table 2: check 6, questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint 1: what does a clearing house do? | clearing house/CCP, netting, deposits (margin) | New here, FULL (definition "steps in between the two sides", mechanism netting + deposits, examples used-car middleman, 1,000/900 netting, GameStop). Row 411 (LIGHT ep 078) can be upgraded to FULL. | PASS |
| Checkpoint 2: why does a shorter settlement time lower risk? | settlement, T+n, counterparty failure, price move, deposits | New here, FULL (definition, mechanism "time is money and time is risk" paragraph, Monday/Tuesday and European-fund examples) | PASS |
| Checkpoint 3: buy on ex-dividend date, get the dividend? | dividend; record date; ex-dividend date; price drop | Dividend row 17 FULL (ep 002); record and ex-dividend date new here, FULL (definition, mechanism via settlement time, dividend example) | PASS |
| Interview: what happens after a fund manager buys a share | exchange (row 375 FULL ep 072), clearing, CCP, netting, deposits, settlement, T+1/EU T+2, custody (row 304 FULL ep 058, re-explained idea three), custodian bank, corporate actions, split | All FULL here or earlier; split taught here with Apple example; corporate action FULL here (definition, record/ex-date mechanism, dividend + split examples) | PASS |
| Q1: prices swing wildly: deposits? why? | CCP deposits rise with volatility; risk while trades wait | Taught here idea one ("asks for more when prices swing wildly", GameStop) + idea two (waiting risk) | PASS |
| Q2: T+2 → T+1, one benefit, one cost | settlement risk, deposits, fixing mistakes, FX for foreign investors | Taught here idea two (both examples) | PASS |
| Q3: broker bust, are your shares shared out? | custody, segregation, insolvency; wait and price-fall not covered (model answer) | Row 304 FULL ep 058; reviewed 059, 062, 083 (last review > 4 episodes ago) but the question gives a one-sentence cue and idea three re-explains custody: allowed | PASS |
| Recap of last lesson | short selling, margin, leverage, margin call | Rows 424, 426, 427 FULL ep 087 (previous episode) | PASS |
| Teaser | ep 091 trading costs and taxes | Ep 091 script line 1-5 and STATUS Next episodes match | PASS |

Writer's TAUGHT updates (notes.md "Concepts needed"): clearing house, settlement/T+1, ex-dividend date, corporate action as FULL are justified by the script (definition + mechanism + example each). Row 411 → FULL justified. Note: TAUGHT.md has no ep 090 rows yet (last row 439, ep 088); the writer must add them.

Check 7 summary: no spoken formula; netting and split examples state results; sentences over two numbers are fixed in items 5, 6, 7.

## "Not proven" objections (listed, change nothing)
- Gold: the file's 3,675.10 is higher than the published New York futures settle (3,659.10, CEOWORLD) but close to other late quotes (3,673.60); the file is a later close than the 1:30 pm settle. Direction and size agree, so no fix.
- Exact identical −1.59% for both gold and Brent on 18 Dec looks like coincidence, but together with item 1 it may be worth a look at the News Lab 18 Dec save time.
- "In America, with T plus one, the ex-dividend date is now the same day as the record date": true for ordinary dividends; for very large distributions (25% or more) other rules apply. Simplification acceptable for a beginner.
- Not mentioning UK/Switzerland T+1 (11 Oct 2027) is fine; notes say only the EU date was verified.
- 18 Dec EURUSD +0.55% and DXY +0.37% both up (writer flagged and did not quote): agreed.

Sources used: AP close page (https://www.wral.com/news/ap/d4b68-how-major-us-stock-indexes-fared-friday-12-18-2026/), SEC 2024-62, ESMA 16 Oct 2026, Apple newsroom 30 Jul 2020, EnergyNow (Reuters-confirmed closes), The Nation 18 Dec 2026, CEOWORLD and ceoeconomy gold reports, BIS Quarterly Review Dec 2018.

## Round 2

Critic: fresh agent, 19 Dec 2026. Inputs: CRITIC_REPORT.md round 1, CHANGES_R1.md, script.txt (1,991 words by `wc -w`), notes.md, LEDGER.md, News Lab `prices.csv` (`git fetch`: still badac93, no newer commit). Checked only changed lines and the lines next to them.

## ROUND 2 VERDICT: FIX (2 items in the script, 1 item in notes/ledger). The 11 round-1 fixes went in as written; one length trim broke a sentence.

### Round-1 fixes re-checked

| R1 # | Script line now | Check | Result |
|---|---|---|---|
| 1 | L23 Brent paragraph | Replaced as asked. Published 90.01/90.02 → "about ninety". One number. Thursday correction L31 kept, and it matches file 17 Dec 89.660004 (+4.04). The new sentence, though, contradicts itself: see R2-2 | Applied; see R2-2 |
| 2 | L83 "The head of the American regulator, the S E C, put it simply" | SEC 2024-62 (statement by Chair Gary Gensler, 21 May 2024): "...because time is money and time is risk." Quote matches word for word | PASS |
| 3 | L17 Euro Stoxx 50 "more than one and a half percent" | SX5E 17 Dec 6051.279785, +1.72 (file); DAX +1.42 "almost one and a half" | PASS |
| 4 | L11 "The Associated Press figures for the S and P 500 match our file." | AP 7,301.33, +1.5% = file 7301.33 | PASS |
| 5 | L107 Apple split, now two sentences | Each sentence has at most two numbers (24th + three; 31st) | PASS |
| 6 | L107 "So each share became four, each worth about a quarter of the old price." | 4-for-1 → a quarter. Two numbers | PASS |
| 7 | L131 "...one working day later in America. In the EU it is still two, until October twenty twenty-seven." | ESMA 16 Oct 2026: EU T+1 on 11 Oct 2027. Two numbers. "still two" makes sense after "one working day" | PASS |
| 8 | L99 "usually one main central register in each country" | Fits the ESMA CSD register. Grammar OK | PASS |
| 9 | L51 counter-view added | No numbers. Fair to the BIS 2018 concentration point and PFMI systemic status. Grammar OK | PASS |
| 10 | L57 "the broker only receives the difference: one hundred shares" | A net buyer (bought 1,000, sold 900) receives 100. Correct | PASS |
| 11 | L157 "Next, later today in episode ninety-one: trading costs and taxes." | Matches ep 091. Reads fine | PASS |

Length trims re-checked:
- "Bitcoin trades on weekends." removed: this **breaks L25** (R2-1).
- "What happens after you press "buy"?" removed: L41 still opens with "When you press "buy"". Fine.
- "from the Friday before to this Friday," removed: L15 "Over the whole week" still clear. Fine.
- EU penalty sentence removed: no quiz question, checkpoint, model answer or recap depends on it (Q2 model answer L147 only uses mistakes and dollars). LEDGER settlement row correctly says "in notes only, not spoken". Fine.

### New items

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| R2-1 | L25 "A Saturday snapshot, not a close, showed it at about forty-six thousand eight hundred dollars, up about three percent from Friday." | After the trim, "it" has no antecedent. The sentence before it is the oil paragraph (L23), so a listener hears that oil is at 46,800 dollars. Numbers are right: BTC 19 Dec 46780.238281, +3.14 vs 18 Dec 45354.671875 | **FIX** (wrong meaning) | "Bitcoin: a Saturday snapshot, not a close, showed it at about forty-six thousand eight hundred dollars, up about three percent from Friday." (two numbers; adds 1 word) |
| R2-2 | L23 "...published reports say it rose a little, to about ninety dollars. The sources disagree, so no Friday or weekly oil number today." | The second sentence says "no oil number" right after one was spoken ("about ninety dollars"). It contradicts itself aloud. (Round 1 proposed this wording; I am correcting it.) | **FIX** (language/clarity) | "...published reports say it rose a little, to about ninety dollars. The sources disagree, so I won't give a Friday or weekly change for oil today." |
| R2-3 | notes.md data table and LEDGER.md | Stale after round 1. (a) The notes table "Spoken" column still lists Brent Fri "about one and a half percent, to about eighty-eight", Brent week "about four percent" and Euro Stoxx 50 "almost two percent", none of which is spoken now. (b) The notes "Lesson sources" bullet on EU cash penalties does not say "not spoken". (c) LEDGER corporate-action row example says "Apple 100 → 400 shares", but the script now says "each share became four"; LEDGER CSD row still says "one central register per country". The script is unaffected, but the notes must match what is spoken (CRITIC Force 1) | **FIX** (notes/ledger only, no re-voice) | notes table: replace the two Brent rows with "Brent Fri: not given (file 88.23 −1.59% vs Reuters 90.01 +0.39%); spoken 'published reports ... about ninety dollars' (Reuters/EnergyNow 90.01)", and change Euro Stoxx 50 "almost two percent" → "more than one and a half percent". Add "(removed in round 1 trim; not spoken)" to the EU penalties bullet. LEDGER: "Apple 100 → 400 shares at about a quarter of the price" → "Apple: each share became four, each about a quarter of the price"; "one central register per country" → "usually one main central register in each country". |

### Check 6 (questions vs teaching), changed lines only
- No quiz, checkpoint or model-answer question changed except the L131 model answer split, which still uses only settlement/T+1 (FULL here). PASS.
- Removing the EU penalty sentence leaves no question that needs it. PASS.
- TAUGHT grades in LEDGER still match the script: clearing, settlement and corporate action are FULL; CSD/custodian bank is LIGHT and not quizzed on its own. PASS (wording fixes in R2-3).

### Check 7 / 8, changed lines
- No spoken formula. No changed sentence has more than two numbers (index names "S and P 500" and "Euro Stoxx 50" are counted as names, the same as in earlier episodes).
- Grammar OK in all changed lines except R2-1.

### "Not proven" objections (change nothing)
- L83 "The head of the American regulator ... put it": Gensler was chair in May 2024; today's chair is someone else. The past tense makes it acceptable. "Then-head" would be more exact, but it reads awkwardly aloud.
- L107 "In August twenty twenty, Apple did a four-for-one split.": you could count three numbers if "four-for-one" counts as two. The line was not changed in round 1, and a ratio name reads as one unit.

Sources: SEC 2024-62 (fetched 19 Dec 2026), News Lab prices.csv badac93, ESMA 16 Oct 2026 (as cited in round 1).
