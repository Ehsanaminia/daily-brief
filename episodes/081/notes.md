# Ep 081 notes (Fri 18 Dec 2026, slot A, Friday week in review + vocabulary sprint)

Week reviewed: Mon 14 to Thu 17 Dec, eps 066-080. The last sprint block "four from Monday's lessons on ethics" = eps 066-067 (Mon 14 Dec): MNPI, mosaic, spoofing, misrepresentation.

## 1. Markets (News Lab `market-news-lab/data/prices.csv`, main)
Re-fetched at 00:22 Berlin 18 Dec. origin/main = 9e67f53 "Update prices for 2026-12-17", committed 2026-12-17 02:40:24 UTC (03:40 Berlin Thu) = after Wednesday's US close, before Thursday's sessions.
- 9e67f53 replaced the 15 Dec midday stock/bond rows (63123b0) with full closes (SPX 6966.68 -> 6893.46, NDX, DAX, SX5E, EEM, US10Y, DXY) and the 16 Dec morning snapshot with full Wed 16 Dec closes (Brent 82.16 -> 85.83).
- 17 Dec rows: only BTC, ETH, EURUSD, USDJPY (overnight snapshot). Not used. No Thursday closes for shares, bonds, oil, gold ("no Thursday closes yet").
- Ep 076 (Thu 17 Dec) used 15 Dec BRENT 83.17, GOLD 3738.1, EURUSD 1.0743, BTC 44,234: identical in 9e67f53 -> no correction ("Oil, gold, the euro and Bitcoin for Tuesday did not change"). Eps 077-080 quoted no market numbers (checked by grep). Ep 071 used Mon 14 Dec closes: 14 Dec rows unchanged.
- Dollar index not quoted (15 Dec DXY -0.19% and EURUSD -0.39% both fell: inconsistent).

| Spoken | Data rows (close) | Calc |
|---|---|---|
| S&P 500 "a little over one percent" down, "just under seven thousand" | 2026-12-11 SPX 7066.169922 (matches AP week base 6893.46 + 172.71 = 7066.17); 2026-12-16 SPX 6974.08 | -1.30% |
| "Monday and Tuesday were both down more than one percent" | SPX 12-14 -1.15, 12-15 -1.30 | |
| "Wednesday won back a little more than one percent" | SPX 12-16 +1.17 | |
| AP Monday: "gave up a morning gain and fell" | AP, Stan Choe, Mon 14 Dec 2026 (timesfreepress.com/news/2026/dec/14/sp-500-drops-1-2-after-an-early-gain-for-us-stocks-quickly-evaporates/): S&P 500 fell 1.2% "after erasing a gain of nearly 1%"; trading "shaky"/"unsettled", no single cause | |
| Tuesday close "about six thousand eight hundred and ninety", AP and file agree exactly | file 12-15 SPX 6893.459961; AP "How major US stock indexes fared Tuesday 12/15/2026" (republished La Nacion, lanacion.com.ar/usa/how-major-us-stock-indexes-fared-tuesday-12152026-nid15122026/): "fell 91.12 points, or 1.3%, to 6,893.46" | match |
| Nasdaq 100 "almost where it started"; fell Mon, Tue; "jumped about two percent on Wednesday" | NDX 26312.85 -> 26252.68 (-0.23%); 12-14 -1.37, 12-15 -0.86, 12-16 +2.04 | |
| DAX, Euro Stoxx 50 "each lost about two percent"; "did not join Wednesday's rebound"; Wed "fell about one percent each" | DAX 25316 -> 24823.37 (-1.94%), 12-16 -1.27; SX5E 6075 -> 5948.72 (-2.09%), 12-16 -0.99 | |
| Emerging markets fund "about two and a half percent" down | EEM 57.30 -> 55.85 (-2.53%) | |
| US 10-year fell Mon, Tue, rose Wed; "ended almost exactly where it began, a little under four point nine percent" | US10Y 4.883 -> 4.859 -> 4.839 -> 4.895 | +1.2 bp |
| Gold "about one percent" down, "about three thousand seven hundred dollars" | GOLD 3744 -> 3699.70 | -1.18% |
| Brent "about one percent" up, "about eighty-six dollars"; fell Tue, "about three percent" Wed | BRENT 84.77 -> 85.83 (+1.25%); 12-15 -1.9, 12-16 +3.2 | |
| Euro "where it started, about one dollar and eight cents" | EURUSD 1.0760 -> 1.0760 (-0.02%) | |
| Bitcoin "about seven percent" down, "about forty-four thousand" | BTC 46,930.45 -> 43,806.43 | -6.66% |

Calc script: inline python over prices.csv (date, symbol, close); Friday 11 Dec to Wednesday 16 Dec closes.

## 2. Headlines (each read at the source named on air)
1. AP, Stan Choe, Mon 14 Dec 2026 (URL above): last Thursday's slide "because of worries about higher interest rates and the resilience of the AI economy" (quoted on air exactly); Monday: no single cause. Spoken: "On Monday it gave no single cause, only that trading was unsettled. So I won't give one either."
2. TheStreet Pro, Neil Sethi, 15 Dec 2026, 3:24 PM ET update (pro.thestreet.com/stock-market-today/williams-sees-some-further-tightening-next-year-as-ai-has-become-a-persistent-inflation-driver): NY Fed President John Williams, prepared remarks: "Some further tightening of the stance of policy will likely be appropriate next year"; "pricing pressures resulting from the AI boom have now clearly become a persistent driver of inflation." Spoken as one official's reading, not a Fed decision.
3. Wednesday tech rebound and Brent +3.2%: searched (AP "How major US stock indexes fared Wednesday 12/16/2026", general news) and found no checkable published reason -> "price data tells us what moved, not why."
Last week's Fed hike and "more rises next year" = ep 053 (J.P. Morgan Wealth Management, 9 Dec 2026).

## 3. What to notice / links (TAUGHT.md)
- Nearly efficient market, surprises move prices: rows 258, 262 (ep 043 FULL). Framed "a way of thinking, not proof".
- Uncertainty -> wider spreads, smaller sizes: row 389 (ep 076 FULL). Framed "a mechanism to watch for, not something our closing prices can show".
- Exchange closing times: Xetra continuous trading to about 17:30 Berlin (row 382, ep 073); NYSE/Nasdaq regular session 9:30-16:00 New York = 15:30-22:00 Berlin. Spoken as timing, "not a reason for the moves".
- See-saw (row 32 FULL); far-future profits hit hardest when safe rate rises (row 225, ep 036 FULL); "tends to, never must".

## 4. In plain English (LIGHT, not quizzed)
- Tightening / easing: central bank makes borrowing harder and more expensive (mainly raising its key rate) / cheaper (cutting). Standard usage (CFA L1 Economics, Monetary policy: contractionary vs expansionary). Allowance picture: our analogy; "takes a few months" = policy lags (stated as a picture, no number).

## 5. Week in one chain (all FULL)
Primary vs secondary (368), Aramco IPO 2019 (359), liquidity -> cheaper capital (369), lit exchange / OTC / dark pool (375, 376, 378), auctions and crowded close (381, 385), broker (386), market maker earns spread (388), market vs limit (396, 397), PFOF and best execution (406, 407), MNPI / manipulation (349, 351).

## 6. Sprint (CRITIC check 6: concepts and grades)
| Word | TAUGHT.md | Grade |
|---|---|---|
| Secondary market | 368 (071) | FULL |
| Rights issue | 370 (071) | FULL |
| Free float | 364 (068) | FULL |
| Dark pool | 378 (072) | FULL |
| Market impact | 379 (072) | FULL |
| Closing auction (+ why index funds use it) | 381, 385 (073) | FULL |
| Best execution | 387 (076) | FULL |
| Iceberg order | 399 (077) | FULL |
| Stop-loss order | 400 (077) | FULL |
| Payment for order flow | 406, 407 (078) | FULL |
| Volatility interruption | 384 (073) | FULL |
| Underpricing | 362 (068) | FULL |
| Material nonpublic information | 349 (067) | FULL |
| Mosaic theory | 350 (067) | FULL |
| Spoofing | 352 (067) | FULL |
| Misrepresentation | 341 (066) | FULL |
Recap (Thu 17 Dec): broker vs dealer 386, market maker 388, market order 396, limit order 397, PFOF 406: all FULL.

## 7. Teaser
Today: B = 082 Myth vs Math report + growth ideas; C = 083 OD-07 Prime brokers. Tomorrow Sat 19 Dec A = MM W7 #5 bid-ask, liquidity, market impact (STATUS.md "Next episodes").


## Round 1 fixes (critic items)
- Items 1-4 (FAIL, memory risk): one-sentence cues added to sprint words free float, MNPI, mosaic theory, spoofing.
- Item 5: headline one reworded (no implied link between last Thursday and Monday).
- Item 6: Wednesday Europe/US split paragraph no longer gives timing as a partial cause; says no published reason found.
- Item 7: Tuesday S&P close said as 6,893 (AP: 6,893.46).
- Item 8: tightening example: full effect can take a year or more (long and variable lags).
- Item 9: iceberg answer "The cost is a place further back in the queue."
- Note 11: "shaky days like Monday" (AP's word). Note 12: teaser says Saturday the nineteenth of December.
