# CRITIC_REPORT ep 032 (OD-01: what a market screen shows, SAP on Xetra)

Critic: fresh agent, 3 Dec 2026. Inputs: script.txt, notes.md, TAUGHT.md, CRITIC.md, PROJECT.md, CURRICULUM.md sections 4 and 10. No market data is quoted in the episode (all prices are said as made-up), so check 2 has no prices.csv numbers to recompute.

**Verdict: BLOCKED. 1 FAIL, 5 FIX.** All fixes are text-only. Re-check only the changed lines.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 date, "Friday, the fourth of December"; new series; "how to judge a tool, never which one to pick" | Calendar 2026-12-04 is a Friday; CURRICULUM s10 wording | PASS | — |
| 2 | L5 primer: share, price = expected future profits, volatility | TAUGHT rows 14, 22, 37/116 FULL; wording matches the defining lines; about 30 s | PASS | — |
| 3 | L9 Xetra = Deutsche Börse's electronic trading system in Frankfurt; no trading floor; computer matches orders | Deutsche Börse "Our trading venues" (tier 1). Strictly, Xetra is a venue of the Frankfurter Wertpapierbörse run by Deutsche Börse; simplification is fair at level 1 | PASS | — |
| 4 | L11 "one of the biggest companies in the DAX" | True (largest or near-largest DAX weight, STOXX/Deutsche Börse). But DAX is never explained; TAUGHT row 3 is LIGHT and the series must stand alone (CURRICULUM s4: primer names every main-course idea used) | **FIX** | Old: `Our real example is SAP, the German software company, one of the biggest companies in the DAX.` New: `Our real example is SAP, the German software company, one of the biggest companies in the DAX, Germany's main share index of forty large companies.` |
| 5 | L15 "The W K N, a six-digit German securities number" | WKN is six **characters**, digits and letters (letters allowed since 2003, e.g. A1EWWW). SAP's 716460 happens to be all digits; notes.md itself says "6-character". As a general definition "six-digit" is wrong | **FIX** | Old: `The W K N, a six-digit German securities number.` New: `The W K N, a six-character German securities number.` |
| 6 | L15 ISIN 12 characters, unique worldwide, DE = Germany; same share on many venues and currencies; check ISIN, venue, currency | ISO 6166 (tier 1); Deutsche Börse SAP page (DE0007164600). Correct and well framed: ISIN identifies the security, not the venue, which is exactly why venue and currency are checked separately | PASS | — |
| 7 | L17 regular hours 9:00 to 17:30; longer hours 8:00 to 22:00 for private investors whose bank or broker takes part; since December 2025; "as of today" | Deutsche Börse circular "Planned introduction of Extended Xetra Retail Service, effective as of 1 December 2025" and live.deutsche-boerse.com/en/xetraplus (tier 1, checked 3 Dec 2026); trading calendar page for 9:00-17:30 | PASS | — |
| 8 | L17 delayed quotes "often fifteen minutes"; "A price without a time is a rumour" | Common practice; said as "often", not a rule | PASS | — |
| 9 | L21 last price = most recent trade, "history" | BKM ch. 3; CFA L1 market organisation | PASS | — |
| 10 | L23 bid = highest buyer price now, ask/offer = lowest seller price now, size at each | BKM ch. 3; CFA L1 | PASS | — |
| 11 | L25 booth analogy; buy at once pay the ask, sell at once get the bid; "spread is the price of trading immediately" | Demsetz (1968) "price of immediacy"; CFA L1. Correct at level 1 (see not-proven note on half-spread) | PASS | — |
| 12 | L27 made-up 99.90 / 100.10, lose twenty cents, "about a fifth of a percent" | Recomputed: 0.20 / 100 = 0.2 % ≈ a fifth of a percent. Result stated, no spoken arithmetic, at most two numbers per sentence | PASS | — |
| 13 | L31 order book of waiting orders; best buyer and seller set bid and ask | BKM ch. 3 (limit order book); CFA L1 | PASS | — |
| 14 | L33 busy share narrow spread, rare share wide; designated sponsors "promise to show a buy price and a sell price, so there is **always** someone to trade with. SAP's page even has a field that **names them**." | Deutsche Börse designated sponsor concept (tier 1): binding quotes with maximum spread and minimum size, under a minimum quoting-time requirement for continuous trading, not 100 % of the time. "Always" over-claims. "Names them" implies SAP has sponsors; notes.md says this is not claimed (field may be empty for a DAX share) | **FIX** | Old: `For such shares, Xetra uses firms called designated sponsors, which promise to show a buy price and a sell price, so there is always someone to trade with. SAP's page even has a field that names them.` New: `For such shares, Xetra uses firms called designated sponsors, which promise to show a buy price and a sell price for most of the trading day, so there is nearly always someone to trade with. Deutsche Börse's quote pages, SAP's included, have a field for them.` |
| 15 | L35 spreads widen with fewer traders, uncertainty before results, stress; "wild markets are expensive markets" | Glosten-Milgrom (1985) adverse selection; CFA L1; BIS QR (March 2020). Stated as "usually"; mechanism given | PASS | — |
| 16 | L37 size at ask, "eat through the order book"; for a big fund often a bigger cost than the spread | BKM ch. 3 (market depth/price impact); Perold (1988) implementation shortfall. Two numbers in the sentence | PASS | — |
| 17 | L41 "volume tells you how many **people** stand behind a move"; "ten times its normal volume ... has many buyers **agreeing**"; Q3 answer L81 "few people stand behind it ... A move on high volume has many traders agreeing" | Check 1 + 4. Every share bought is also sold, so volume measures trading activity, not agreement; volume comes from disagreement (Karpoff 1987; Harris and Raviv 1993). Counter-evidence: Campbell, Grossman and Wang (1993, QJE) find that price moves on high volume tend to reverse more (liquidity-driven trades); Llorente, Michaely, Saar and Wang (2002) find continuation only where trading is information-driven. "Many agreeing" is a simplification that becomes wrong; the useful, defensible point (a move on a handful of trades is fragile) stays | **FIX** | (a) Old: `Because volume tells you how many people stand behind a move.` New: `Because volume tells you how much trading stands behind a move.` (b) Old: `A share that rises three percent while ten times its normal volume trades has many buyers agreeing.` New: `A share that rises three percent while ten times its normal volume trades has been pushed up by many trades, not a handful. Careful, though: every share bought was also sold, so volume shows activity, not that everyone agrees.` (c) L81 Old: `Because only a few trades made the move, so few people stand behind it, and it can reverse easily. A move on high volume has many traders agreeing.` New: `Because only a few trades made the move, so little trading stands behind it, and it can reverse easily. A move on high volume rests on many trades, not a handful.` Also update TAUGHT row 202 defining line to "volume tells you how much trading stands behind a move". |
| 18 | L43 day range, previous close, change "always measured from the previous close"; dividend and market value describe the business | Standard screen layout; see not-proven note on "always" | PASS | — |
| 19 | L47 candlestick: body open to close, green/white up, red/black down, wicks high and low, long wick = went far and came back; volume bars; chart tricks back-reference | Correct (standard definition; colours said "usually"). Back-reference to earlier course is allowed and is restated inline. But TAUGHT row 203 grades candlestick FULL with no example: "a long wick means..." is a rule, not an example (CRITIC check 6: FULL needs definition, mechanism **and** example) | **FIX** | After `A long wick means the price went far, then came back.` insert: `For example, a share opens at one hundred euros and closes at one hundred and one, so the body is small and green. But during the day it touched one hundred and ten, so a long wick sticks out on top: the price went far up, then came back.` (Or, if the writer prefers no change, downgrade TAUGHT row 203 to LIGHT; it is not quizzed.) |
| 20 | L51 five-step screen check | Matches the lesson; teaches judging, not picking | PASS | — |
| 21 | L55-59 interview + model answer | All concepts FULL in this lesson (see check 6 table) | PASS | — |
| 22 | L65-69 Q1 49.95 / 50.05, pay the ask, gap = spread | Correct; two numbers in the sentence | PASS | — |
| 23 | L83 Q4 log scale, cue "in episode twenty-three you learned that charts can use a normal scale or a log scale" | Check 6 memory rule: row 183 FULL ep 023, last reviewed ep 025 L39 (7 episodes ago, outside the last 4). The cue only names the two scales; it carries no content of the concept (same as ep 029 E1, FAIL'd for "there are three jobs"). Recall of an un-reviewed concept without a real cue | **FAIL** | Old: `Question four, an older idea. Cue: in episode twenty-three you learned that charts can use a normal scale or a log scale. On a long chart of a share that grew a lot, why does a log scale give a fairer picture?` New: `Question four, an older idea. Cue, from episode twenty-three. On a normal chart, every step of a hundred points looks the same size, even though such a step matters far more when the price is low. On a long chart of a share that grew a lot, why does a log scale give a fairer picture?` |
| 24 | L91 teaser: "Friday mock interview, five questions on this week's lessons" | Ep 033 is the Friday mock interview, five questions on this week's lessons: matches. Not a pointer to an unplayed lesson; same pattern as eps 026/027 | PASS | — |
| 25 | Check 3 causes | No "why the market moved" claims | PASS | — |
| 26 | Check 7 numbers per sentence / formulas | Scripted count: no sentence has more than two numbers (prices count as one number each); no spoken formula; examples have stated results | PASS | — |
| 27 | Check 8 language | Grammar clean. "S A P", "W K N", "I S I N", "D E" spelled for the voice. See not-proven note on "Xetra" and "Börse" | PASS | — |
| 28 | Check 9 statistics | No named performance or risk statistic, no confidence range | PASS (n/a) | — |
| 29 | Check 10 rules | No buy advice, no broker or tool picked, no personal data, ends "Educational, not financial advice." | PASS | — |

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Interview (L55) + model answer (L59): last price 100, is that what you pay? | last price; bid; ask; spread; size at the ask; order book / eating through it; time stamp / delay; volume; price impact of a big order | Rows 198, 199, 200, 202 new FULL ep 032 (L17, L21-27, L31-37, L41); price impact L37 inside row 200 | PASS |
| Q1 (L65) bid 49.95 / ask 50.05, which price, what gap | bid, ask, spread | Row 199 FULL ep 032 L23-27 | PASS |
| Q2 (L71) small company wider spread than SAP | order book; best buyer/seller; liquidity | Row 200 FULL ep 032 L31-33 | PASS |
| Q3 (L77) 3 % jump on low volume | volume vs the share's own normal volume | Row 202 FULL ep 032 L41 | PASS (answer wording fixed in #17) |
| Q4 (L83) log scale fairer | log scale: equal percent moves, equal heights | Row 183 FULL ep 023 L37; last reviewed ep 025 L39; not in eps 028-031; cue names the topic only | **FAIL** (fix #23 adds a content cue) |
| Primer (L5) | share; price = expected profits; volatility | Rows 14, 22, 37/116 FULL | PASS |

**Writer's TAUGHT.md rows (198-203):**
- 198 FULL: definition (L15), why (wrong venue, currency, delay), example (SAP page). Agree.
- 199 FULL: agree (booth + made-up 99.90/100.10).
- 200 FULL: agree (mechanism L31-35, SAP vs small company, stress).
- 201 LIGHT: agree.
- 202 FULL: agree once fix #17 is in; change the defining line as noted.
- 203 FULL for candlestick: **not yet**, no example; FULL only after fix #19, otherwise LIGHT.
- Optional: row 20 (stock exchange, LIGHT ep 002) now has definition, mechanism (computer matches orders when prices meet) and example (Xetra) in L9; the writer may raise it to FULL ep 032.

## Not proven (listed; they change nothing)
- **Pronunciation:** "Xetra" may be read "Zetra" by the en-US Andrew voice (German/Deutsche Börse say "Ksetra"), and "Börse" with the umlaut may come out oddly. First time either word is in the feed. Suggest a one-sentence edge-tts test before the full build; if wrong, consider a spoken-text tweak only in the TTS input.
- L25 "the spread is the price of trading immediately": strictly, one immediate trade costs about half the spread against the midpoint; the full spread is the round trip (which L27 shows). Standard textbook phrasing, fine at level 1.
- L43 "That change is always measured from the previous close": with Xetra's 8:00-22:00 retail hours, sites differ on which close is used (17:30 closing auction vs later last price). "Usually" would be safer.
- L17 "it still runs as of today": the episode date is said in L1, so acceptable; "as of December twenty twenty-six" would age better if the series is republished.
- L15 "abroad, sometimes in another currency": SAP's US ADR is a different security with its own ISIN; the line is still true via foreign venues, and it supports the lesson's point.
- Counter-view on candlesticks (pattern-trading has little predictive value, e.g. Marshall, Young and Rose 2006): the script only teaches reading a candle, makes no predictive claim, so it is fair.

Sources checked: Deutsche Börse circular "Planned introduction of Extended Xetra Retail Service (trading hour extension) effective as of 1 December 2025" (cashmarket.deutsche-boerse.com); live.deutsche-boerse.com/en/xetraplus; Deutsche Börse trading venues page; ISO 6166; BKM Investments ch. 3; CFA L1 market organisation; Campbell, Grossman and Wang (1993); Llorente et al. (2002); Karpoff (1987).

## Round 2 (re-check of changed lines only, 3 Dec 2026)

| # | Line | Check | Result | Exact fix |
|---|---|---|---|---|
| 4 | L11 DAX cue | Applied as given; DAX has 40 members since Sept 2021 | PASS | — |
| 5 | L15 "six-character" | Applied | PASS | — |
| 14 | L33 designated sponsors | Applied; no longer over-claims or implies SAP has sponsors | PASS | — |
| 17 | L41 (a), (b); L81 (c) | Applied; at most two numbers per sentence; TAUGHT row 202 defining line updated | PASS | — |
| 19 | L47 candle example | Applied; two numbers, then one, per sentence; result stated; row 203 FULL now justified | PASS | — |
| 23 | L83 Q4 cue | Applied; cue carries content (row 182 wording), one number per sentence, does not give the answer away | PASS | — |
| N1 | L43 "usually measured from the previous close" | Writer's change from not-proven note | PASS | — |
| N2 | L17 "That offer started in December two thousand twenty-five, and it still runs as of the fourth of December two thousand twenty-six." | New line. Check 7: three numbers in one sentence (2025, the 4th, 2026) | **FAIL** | Old: `That offer started in December two thousand twenty-five, and it still runs as of the fourth of December two thousand twenty-six.` New: `That offer started in December two thousand twenty-five. As of the fourth of December two thousand twenty-six, it still runs.` |

Optional, not blocking: the Concept column of TAUGHT row 202 still reads "how many people stand behind a move"; change to "how much trading stands behind a move" to match the defining line.

**Round 2 verdict: one FAIL left (N2). PASS once it is applied; no further critic round needed for that one-line split.**
