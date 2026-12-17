# CRITIC REPORT: ep 081 (Fri 18 Dec 2026, slot A: week review + vocabulary sprint + markets), round 1

**VERDICT: FAIL** (4 FAIL, 5 FIX, 4 NOTE)

Data: News Lab `prices.csv`. `git fetch` run 17 Dec; origin/main = local HEAD = 9e67f53, committed 2026-12-17 02:40:24 UTC (03:40 Berlin, Thursday). The file has no newer commit. Rows recomputed with our own script (Fri 11 Dec close → Wed 16 Dec close).

## Check 2: numbers (all PASS)
| Spoken | Data (prices.csv) | Recomputed | Result |
|---|---|---|---|
| S&P 500 "a little over one percent" down, "just under seven thousand" | SPX 12-11 7066.17 → 12-16 6974.08 | -1.30% | PASS |
| S&P Mon/Tue "both down more than one percent", Wed "a little more than one percent" up | SPX 12-14 -1.15, 12-15 -1.30, 12-16 +1.17 | | PASS |
| Tuesday close about 6,890, AP agrees | SPX 12-15 6893.46; AP "fell 91.12 points, or 1.3%, to 6,893.46" (lanacion.com.ar/usa/how-major-us-stock-indexes-fared-tuesday-12152026-nid15122026/) | match | PASS (wording: item 7) |
| Nasdaq 100 "almost where it started"; down Mon, Tue; Wed "about two percent" | NDX 26312.85 → 26252.68; -1.37, -0.86, +2.04 | -0.23% | PASS |
| DAX and Euro Stoxx 50 "about two percent" down; Wed "about one percent each" down | DAX 25315.60 → 24823.37 (-1.94%), Wed -1.27; SX5E 6075.43 → 5948.72 (-2.09%), Wed -0.99 | | PASS |
| EM fund "about two and a half percent" down | EEM 57.30 → 55.85 | -2.53% | PASS |
| 10-year down Mon, Tue, up Wed; flat, "a little under four point nine percent" | US10Y 4.883 → 4.859 → 4.839 → 4.895 | +1.2 bp | PASS |
| Gold "about one percent" down, about 3,700 | GOLD 3743.70 → 3699.70 | -1.18% | PASS |
| Brent "about one percent" up, about 86; down Tue, "about three percent" Wed | BRENT 84.77 → 85.83; -1.9, +3.2 | +1.25% | PASS |
| Euro "where it started", about 1.08 | EURUSD 1.076195 → 1.075963 | -0.02% | PASS |
| Bitcoin "about seven percent" down, about 44,000 | BTC 46930.45 → 43806.43 | -6.66% | PASS |
| "last saved early on Thursday morning"; newest full closes Wed 16 Dec; no Thursday closes for shares, bonds, oil, gold | commit 03:40 Berlin Thu; 12-17 rows only BTC, ETH, EURUSD, USDJPY | | PASS |
| Correction: Tuesday oil, gold, euro, Bitcoin unchanged | `git diff 63123b0 9e67f53`: 12-15 BRENT/GOLD/EURUSD/BTC not in diff; 12-15 SPX 6966.68 → 6893.46 etc. replaced. Ep 076 L9 did say Tuesday stock/bond rows were "saved before the close" | | PASS |
| Last Thursday a "slide" | SPX 12-10 -2.91; AP "2.9% shellacking" | | PASS |
| Dollar index not quoted | no DXY in script | | PASS |

Close dates: stated correctly throughout ("last Friday's close to Wednesday's close"; Bitcoin "from Friday to Wednesday"). PASS.

## Check 3: causes
- Headline 1 AP quote verified word for word: "That's when stocks tumbled in a wipeout because of worries about higher interest rates and the resilience of the AI economy." AP, Stan Choe, 14 Dec 2026 (timesfreepress.com/news/2026/dec/14/sp-500-drops-1-2-after-an-early-gain-for-us-stocks-quickly-evaporates/). "Shaky day of trading", "erasing a gain of nearly 1% from the morning": PASS.
- Headline 2 Williams verified: TheStreet Pro, Neil Sethi, 15 Dec 3:24 PM EST, "in prepared remarks"; both quotes match. Framed as one official's reading: PASS.
- Headline 3: no reason given: PASS.
- "Last week, the Fed raised rates and said more rises could come next year": confirmed (AP via wfsb.com/2026/12/09/federal-reserve-lifts-key-interest-rate-signals-more-hikes-come/; stockanalysis.com/news/fed-raises-rates-december-2026/). PASS.
- Two causal problems: items 5 and 6.

## Items

1. **FAIL** (check 6, memory risk). L"Free float." Row 364 FULL ep 068. Last reviewed in D 074, outside the last 4 episodes (077-080). No cue. The ep 053 critic applied the same rule to sprint words.
   Fix: `Free float. A cue: Aramco sold only a small slice of its shares.`

2. **FAIL** (check 6, memory risk). L"Material nonpublic information." Row 349 FULL ep 067. Last reviewed in D 069. No cue. "Four from Monday's lessons on ethics" names a topic, not a one-sentence cue.
   Fix: `Material nonpublic information. A cue: a takeover offer you hear about before it is announced.`

3. **FAIL** (check 6, memory risk). L"Mosaic theory." Row 350 FULL ep 067. It has not been reviewed since 067. No cue.
   Fix: `Mosaic theory. A cue: many small tiles make one picture.`

4. **FAIL** (check 6, memory risk). L"Spoofing." Row 352 FULL ep 067. Last reviewed in D 074, outside the 077-080 window. No cue. The chain's "faking prices" is not a cue for this word.
   Fix: `Spoofing. A cue: fake orders in the order book.`

5. **FIX** (check 3). L"Headline one: last Thursday's fall still echoed on Monday." This says Thursday's fall caused or carried into Monday's move. AP only compares the two days ("more modest than the index's 2.9% shellacking from last Thursday") and gives no link between them.
   Fix: `Headline one: a shaky Monday, after last Thursday's big fall.`

6. **FIX** (check 3). Lines "Part of that is timing. … so news that arrives late in the day reaches American prices first. Europe can only answer the next morning. That is why a week that ends on a Wednesday close can look different in Frankfurt than in New York. It is about when each market closes, not a reason for the moves." These lines blame timing for part of this Wednesday's split without any evidence: no intraday data and no published source say when the US gain came. "Part of that is timing" also contradicts the closing "not a reason for the moves." The closing-times facts themselves are correct (Xetra continuous trading to about 17:30, TAUGHT row 382; NYSE 15:30-22:00 Berlin).
   Fix (replace from "Part of that is timing." to the end of the paragraph): `Keep the clock in mind when you compare them. European exchanges close in the late afternoon, Berlin time, while New York trades for several more hours. So news that arrives late in the day can reach American prices first, and Europe can only answer the next morning. Our closing prices can't tell us whether that happened this Wednesday, and I found no published reason for the split.`

7. **FIX** (check 8, language). L"On Tuesday it closed at about six thousand eight hundred and ninety, a number the Associated Press and our file agree on exactly." "About" and "exactly" in the same sentence clash when heard. The close was 6,893.46.
   Fix: `On Tuesday it closed at six thousand eight hundred and ninety-three, the same figure the Associated Press reported.`

8. **FIX** (check 1, simplification becomes wrong). L"Real-life example: it is like a parent who cuts the monthly allowance. Spending slows, but it takes a few months before you see it." Monetary policy works with "long and variable lags" (Friedman). The Fed and CFA L1 Economics (monetary policy) describe the full effect on activity and inflation as taking about a year or more, not "a few months". Also, in the picture itself, a cut allowance slows spending at once, so the lag does not fit it.
   Fix: `Real-life example: it is like a parent who cuts the monthly allowance: spending slows, though not overnight. For a whole economy, the full effect can take a year or more to show.`

9. **FIX** (check 8, language). Iceberg answer: L"The price is a place further back in the queue." In a sprint about orders, the voice's "price" will be heard as the trading price. TAUGHT row 399 calls this the cost ("lose queue priority").
   Fix: `The cost is a place further back in the queue.`

10. **NOTE.** Market impact answer "A big order moves the price against the trader just by being seen." This matches what was taught (row 379, ep 072 L71). In practice, impact also comes from the trade itself eating through the order book, even when hidden. The W7 #5 lesson on Saturday could add that. No change needed today.

11. **NOTE.** "So on nervous days like Monday and Tuesday": AP called Monday "shaky", and Tuesday was down 1.3%, but no source called Tuesday nervous. The sentence is framed as a mechanism, so it is acceptable. Optional: `on shaky days like Monday`.

12. **NOTE** (teaser, PASS). "tomorrow, Saturday, the main course goes on with the bid-ask spread, liquidity and market impact" matches STATUS.md L107 (W7 #5, Sat 19 Dec, slot A). Next episode (082 Myth vs Math report + growth ideas) and On the Desk lesson 7, prime brokers (083), also match. Optional: say the date, `tomorrow, Saturday the nineteenth of December,`. "And what a trade really costs" is a fair framing of that lesson.

13. **NOTE** (not proven, changes nothing). "On Monday it gave no single cause": the visible AP text gives no reason for Monday's drop, but the stored copy is cut off by a paywall, so the rest of the article could not be read.

## Check 6 table (sprint, recap, chain, links)
| Item | Concepts | TAUGHT grade / last review | Result |
|---|---|---|---|
| Secondary market | 368 | FULL 071; explained in this episode's chain (Part 4) | PASS |
| Rights issue | 370 | FULL 071; cue | PASS |
| Free float | 364 | FULL 068; last 074, no cue | FAIL (item 1) |
| Dark pool | 378 | FULL 072; reviewed 078 Q4 cue and 077 L55 | PASS |
| Market impact | 379 | FULL 072; 077, 079 | PASS |
| Closing auction | 381, 385 | FULL 073; cue + chain | PASS |
| Best execution | 387, 407 | FULL 076/078; 079 | PASS |
| Iceberg order | 399 | FULL 077; 079 | PASS |
| Stop-loss | 400 | FULL 077; 079 | PASS |
| PFOF | 406 | FULL 078; 079, recap | PASS |
| Volatility interruption | 384 | FULL 073; cue | PASS |
| Underpricing | 362 | FULL 068; cue | PASS |
| MNPI | 349 | FULL 067; last 069, no cue | FAIL (item 2) |
| Mosaic theory | 350 | FULL 067; last 067, no cue | FAIL (item 3) |
| Spoofing | 352 | FULL 067; last 074, no cue | FAIL (item 4) |
| Misrepresentation | 341 | FULL 066; cue | PASS |
| Recap: broker, dealer, market maker, market and limit orders, PFOF | 386, 388, 396, 397, 406 | FULL 076-078 | PASS |
| Links: efficient market, nearly efficient | 258, 262 | FULL 043, with a one-sentence restatement in the script | PASS |
| Wider spreads when uncertain | 389 | FULL 076; 079 | PASS |
| See-saw; far-future profits | 32, 225 | FULL, restated in the script | PASS |
| Tightening/easing | new LIGHT row (LEDGER.md) | Not quizzed; LIGHT grade correct | PASS |

## Other checks
- Check 7: no spoken formula. No sentence has more than two numbers (market sentences checked one by one). PASS.
- Check 10: no advice to buy or sell. Ends "Educational, not financial advice." No personal data. PASS.
- Check 4 counter-view: "surprises move prices" is framed as "a way of thinking, not proof", which is fair to the excess-volatility view (Shiller). PASS.
- LEDGER.md: no new FULL rows claimed; the tightening row is correctly LIGHT. PASS.

## Round 2

**VERDICT: PASS** (0 FIX, 0 FAIL, 1 optional NOTE)

Data re-fetched 17 Dec: `git fetch` → origin/main = HEAD = 9e67f53 (2026-12-17 02:40:24 UTC), no newer commit; SPX 12-15 close 6893.459961 unchanged.

| Round-1 item | Current line | Check | Result |
|---|---|---|---|
| 1 Free float | L75 "A cue: Aramco sold only a small slice of its shares." | TAUGHT row 364 example: "Aramco sold 1.5%" (ep 068) | PASS |
| 2 MNPI | L137 "A cue: a takeover offer you hear about before it is announced." | TAUGHT row 349 example: "takeover offer about 30% above price" (ep 067) | PASS |
| 3 Mosaic theory | L143 "A cue: many small tiles make one picture." | TAUGHT row 350 example: church-floor mosaic (ep 067) | PASS |
| 4 Spoofing | L149 "A cue: fake orders in the order book." | TAUGHT row 352 definition; the cue points to the idea without giving away the intent test in the answer | PASS |
| 5 Headline one | L31 "a shaky Monday, after last Thursday's big fall." | Sequence only, no causal link; AP "shaky", "2.9% shellacking" | PASS |
| 6 Wednesday split | L43 "Keep the clock in mind … I found no published reason for the split." | Matches the round-1 fix word for word; no cause claimed; closing-times facts correct | PASS |
| 7 Tuesday close | L15 "six thousand eight hundred and ninety-three, the same figure the Associated Press reported." | prices.csv 6893.46; AP 6,893.46; rounds down to 6,893; one number in the sentence | PASS |
| 8 Tightening | L49 "… spending slows, though not overnight. For a whole economy, the full effect can take a year or more to show." | Long and variable lags (Friedman; CFA L1 Economics); one number | PASS |
| 9 Iceberg | L109 "The cost is a place further back in the queue." | TAUGHT row 399 "cost: lose queue priority" | PASS |
| Note 11 | L41 "on shaky days like Monday" | AP's own word for Monday | PASS |
| Note 12 | L163 "tomorrow, Saturday the nineteenth of December" | 19 Dec 2026 is a Saturday; matches STATUS W7 #5 | PASS |

New problems: none. No spoken formula; no changed sentence has more than two numbers; numbers are written as words for TTS. Ends "Educational, not financial advice." PASS.

**NOTE (optional, changes nothing):** L49 now has two colons in one sentence ("Real-life example: it is like a parent who cuts the monthly allowance: spending slows…"). Reads fine aloud; optional smoother version: `Real-life example: it is like a parent who cuts the monthly allowance. Spending slows, though not overnight.`
