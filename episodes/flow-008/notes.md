# F008 notes (Fri 1 Jan 2027)

Nightly Flow writer. Run started 03:15 Berlin. Headline window: from F007's cutoff (Thu 31 Dec about 04:05 Berlin) to Fri 1 Jan about 03:20 Berlin.
Pages were read with a fetch tool that returns extracts; pages that could not be opened (CNBC, Times of Israel, Bloomberg) are not used as sources.

## Data
- market-news-lab main at 525a2dc (run started by hand, committed 1 Jan 02:16 UTC = 03:16 Berlin), after the US close. Usable 31 Dec rows: SPX, NDX, SX5E, HSI, GOLD, DXY, US10Y, BRENT.
- No 31 Dec rows for DAX and N225 (closed) and EEM (missing). NOT used: BTC and ETH 31 Dec rows (unchanged since the 06:38 Berlin snapshot) and all 1 Jan rows. Bitcoin from TheStreet.
- **Brent contract switch:** the 30 Dec row (87.03) is the February contract's last settlement, the 31 Dec row (90.26, +3.71 %) is March, so the row's percent is NOT the day's move. Reuters: 90.33, +6.01, +7.1 %, so March stood at 84.32 on Wednesday. ICE rule (trading stops one business day earlier when the last day falls on the day before New Year's Day, so 30 Dec): https://status.ice.com/api/productguide/spec/219/pdf . Bloomberg on 29 Dec quoted February 90.08 and March 88.02: https://ttnews.com/articles/oil-prices-big-annual-gain
- FRED VIX, US 2y, spreads end 30 Dec; FRED breakeven 31 Dec (2.20, not spoken).

| Spoken | Data | Source |
|---|---|---|
| S&P 500 -0.9 %, fourth fall; almost 9 of 10 fell; December fourth losing month, longest since 2011 | 7,265.61, -0.90 %; about 88 % | prices.csv; AP (1) |
| US 10y to about 5.2 from just under 5.1; +14 hundredths; about 3 x normal | 5.056 -> 5.200 (+14.4 bp; sd 4.7 bp); AP 5.06 -> 5.21 | prices.csv US10Y; flow_data.py; AP (1) |
| No year-end this high since 1999 | highest year-end level since 1999 | TheStreet (2) |
| Dollar index +0.4 %, a little more than normal; highest since Feb 2025 | 107.45, +0.42 %, size 1.2 | prices.csv; TheStreet (2) |
| Gold about +1.5 %, about 3,590 | 3,588.90, +1.56 % (TheStreet +1.4 % at about 3,585) | prices.csv |
| Euro Stoxx -0.2 %, Hang Seng +0.2 % | -0.17 %, +0.22 % | prices.csv |
| Bitcoin about +2 %, about 49,000 | futures about 49,400, +1.9 % | TheStreet (2) |
| VIX almost 18 from almost 17 | 17.69 from 16.82 | TheStreet (2); macro.csv for 30 Dec |
| HY spread about 3.6 on Wed 30 Dec, a little higher | 3.51 -> 3.56 | macro.csv HY_OAS |
| Year: S&P +6 %, DXY +9 %, gold -17 %, Bitcoin more than -40 %, Brent +48 % | 6,845.50 -> 7,265.61 (+6.1 %); 98.28 -> 107.45 (+9.3 %); 4,341.1 -> 3,588.9 (-17.3 %); 87,509 -> 49,400 (-44 %); Brent Reuters | prices.csv; TheStreet; Reuters (3) |
| Managed money, US crude (WTI): net +9,680 (21 Dec) -> -853 (28 Dec); buys -5,813, sells +4,720 | long 150,200 -> 144,387; short 140,520 -> 145,240 | cot.csv WTI_CRUDE |
| Jobless claims 188,000, a little over forecast, still very few | 188,000 vs 185,000; sixth week below 200,000; AP: near multi-decade lows | TheStreet (2); AP (1) |

1. AP (Alex Veiga), 31 Dec: https://www.nvdaily.com/associated_press_national/markets-slide-oil-prices-soar-and-treasury-yields-tick-higher-to-close-out-a-turbulent/article_9a07055d-f2f8-5293-bf26-d79f79202ad1.html ; earlier intraday version (jobless claims near multi-decade lows): https://www.cmg-plus.com/2026/12/31/20344/
2. TheStreet Pro, 31 Dec (close entry 4:37 PM ET; yields entry 10:26 AM): https://pro.thestreet.com/stock-market-today/2026-12-31
3. Reuters via Business Recorder, 1 Jan 05:38 PKT: https://www.brecorder.com/news/40456272/oil-prices-surge-7pc

## Headlines
1. **Iran and oil.** AP (1): NYT report, officials met Wednesday at Trump's Florida residence, military options. Reuters (3): two people familiar, Houthi attacks on Saudi Arabia, 90.33, +7.1 %, Ole Hansen (Saxo Bank): low liquidity likely amplified the rally. Overnight: Jerusalem Post, 1 Jan 04:06 (Israel time): https://www.jpost.com/international/article-920024 (Iranian media report explosions, Bandar Abbas; CENTCOM "There are no American strikes in Iran tonight"; Trump "Nothing imminent"). Second: Iran International liveblog, to 1 Jan 00:48 GMT: https://www.iranintl.com/en/liveblog/202612267802 (state media report explosions; US and Iran deny strikes).
2. **Bond yields.** AP (1); TheStreet (2): yields rose "as oil jumped on reports of possible new U.S. strikes on Iran"; for the fall in shares its closing entry names the Iran report, the copper tariff, the jump in yields and Fed hike expectations. Quartz ties the same: https://qz.com/treasury-yield-oil-jumps-trump-iran-strikes-123126 . Fed expects further increases: F007 notes (minutes).
3. **Copper tariff.** White House fact sheet, 30 Dec: https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-addresses-national-security-risks-by-protecting-the-american-copper-refining-industry/ (15 % from 1 Jan 2027, 30 % from 1 Jan 2028, national security, defence, grid). Proclamation: https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/ (Commerce may pause or modify for countries with a trade agreement by 1 Jan 2028). AP (1): +10.1 %, "by surprise", Freeport +12.5 %. London +4.4 % and New York +10.3 % shortly after midday New York: MINING.COM via https://www.northernminer.com/news/copper-soars-in-new-york-as-trump-imposes-tariff-on-refined-metal/1003903958/ (Chile is the largest supplier, 46 %). Reuters earlier the same day: London pared to +1 %, 8.6 % New York premium: https://www.brecorder.com/news/40456191/copper-surges-on-trump-tariffs-as-more-metal-due-to-move-to-us

## Mechanisms (textbook, said as "usually")
Supply risk -> precautionary buying -> higher price (CFA L1 Commodities). Higher expected inflation -> higher nominal yield -> lower price of old bonds (CFA L1 Fixed Income). Tariff -> domestic price above world price (CFA L1 Economics, trade). Bread, bond shop, garage, flat, flour, entrance fee and water bottle pictures are invented. 15 % of 100 = 15.

## Calendar
- NYSE and Xetra closed 1 Jan: CALENDAR.csv. Chip law: AP (1) "Friday's implementation"; China "resolute countermeasures": F005 notes (Reuters 27 Dec).
- CFTC Mon 4 Jan: CALENDAR.csv.
- German flash CPI Tue 5 Jan 14:00: https://aktiencheck.de/boersentermine/deutschland-inflation and https://www.financecalendar.com/event/germany-cpi-flash-january-2027/ (destatis.de could not be opened, so "is expected to").
- ISM Tue 5 Jan (adjusted for the holiday), 10:00 ET: https://ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/ ; JOLTS: CALENDAR.csv (BLS).
- Euro area flash inflation Wed 6 Jan 11:00: https://www.financecalendar.com/event/eurozone-flash-cpi-january-2027/ ; the ECB statistical calendar also gives 6 Jan (its own seasonally adjusted series, 15:00): https://www.ecb.europa.eu/press/calendars/statscal/ges/html/sthicp.de.html
- US jobs Fri 8 Jan: CALENDAR.csv (BLS). No Call it today (next: Thu 7 Jan). No CALLS.md result due.

## Desk Talk
"At a premium": Reuters, 31 Dec: New York copper at an 8.6 % premium to London. Not in DESK_TALK.md ("risk premium" on 30 Dec is a different term). "Tariff" and "yield" are repeated on purpose (beginner mode).

## The Flow numbers, as of 2026-12-31 (build/flow_data.py, News Lab data, run 2027-01-01 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,266 on 2026-12-31 | -0.90 % vs 2026-12-30 | 1.00 % (250 trading days) | -0.9 |
| Nasdaq 100 | 27,264 on 2026-12-31 | -1.06 % vs 2026-12-30 | 1.53 % (250 trading days) | -0.7 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,301 on 2026-12-31 | -0.17 % vs 2026-12-30 | 1.04 % (250 trading days) | -0.2 |
| DAX | 26,585 on 2026-12-30 BEHIND | +0.35 % vs 2026-12-29 | 1.07 % (250 trading days) | +0.3 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 61,060 on 2026-12-30 BEHIND | +0.50 % vs 2026-12-29 | 1.92 % (250 trading days) | +0.3 |
| Hang Seng | 22,773 on 2026-12-31 | +0.22 % vs 2026-12-30 | 1.17 % (250 trading days) | +0.2 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 56.37 on 2026-12-30 BEHIND | -0.63 % vs 2026-12-29 | 1.85 % (250 trading days) | -0.3 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 107.45 on 2026-12-31 | +0.42 % vs 2026-12-30 | 0.34 % (250 trading days) | +1.2 |
| Euro in dollars | 1.0597 on 2026-12-31 | -0.30 % vs 2026-12-30 | 0.37 % (250 trading days) | -0.8 |
| Dollar in yen | 162.43 on 2026-12-31 | -0.19 % vs 2026-12-30 | 0.46 % (250 trading days) | -0.4 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,589 on 2026-12-31 | +1.56 % vs 2026-12-30 | 1.82 % (250 trading days) | +0.9 |
| Brent oil (front-month future, USD/bbl) | 90.26 on 2026-12-31 | +3.71 % vs 2026-12-30 | 3.64 % (250 trading days) | +1.0 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 51,207 on 2026-12-31 (UTC day) | +2.54 % vs 2026-12-30 | 2.61 % (365 days) | +1.0 |
| Ether (USD) | 1,648 on 2026-12-31 (UTC day) | +3.36 % vs 2026-12-30 | 3.25 % (365 days) | +1.0 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.83 on 2026-12-30 BEHIND | -2.00 bp vs 2026-12-29 | 5.12 bp (250 trading days) | -0.4 |
| US 10-year yield (%) | 5.06 on 2026-12-30 BEHIND | -1.00 bp vs 2026-12-29 | 4.70 bp (250 trading days) | -0.2 |
| German 10-year Bund yield (%) | 3.35 on 2026-12-30 BEHIND | -2.00 bp vs 2026-12-29 | 3.95 bp (250 trading days) | -0.5 |
| US 10-year breakeven inflation (%) | 2.2 on 2026-12-31 | +4.00 bp vs 2026-12-30 | 2.09 bp (250 trading days) | +1.9 |
| US investment-grade credit spread (%) | 0.96 on 2026-12-30 BEHIND | +0.00 bp vs 2026-12-29 | 1.22 bp (250 trading days) | +0.0 |
| US high-yield credit spread (%) | 3.56 on 2026-12-30 BEHIND | +5.00 bp vs 2026-12-29 | 6.09 bp (250 trading days) | +0.8 |
| VIX | 16.82 on 2026-12-30 BEHIND | +1.27 pts vs 2026-12-29 | 1.96 pts (250 trading days) | +0.6 |
| Broad dollar index (Fed) | 125.37 on 2026-12-24 BEHIND | -0.27 % vs 2026-12-23 | 0.27 % (250 trading days) | -1.0 |

### CFTC positioning (futures, positions as of Tuesday 2026-12-28, change vs 2026-12-21; check the real release date on cftc.gov)
| Contract | Group | Net (long minus short) | Change in a week | Open interest |
|---|---|---|---|---|
| BITCOIN_CME | asset_managers | +1,238 | -648 | 16,404 |
| BITCOIN_CME | leveraged_funds | -4,845 | +428 | 16,404 |
| EURO_FX | asset_managers | +238,972 | -8,151 | 858,051 |
| EURO_FX | leveraged_funds | -84,354 | -4,229 | 858,051 |
| GOLD | managed_money | +104,473 | -1,178 | 370,175 |
| JAPANESE_YEN | asset_managers | -29,329 | -890 | 372,280 |
| JAPANESE_YEN | leveraged_funds | -40,599 | -22,379 | 372,280 |
| SP500_EMINI | asset_managers | +939,191 | +39,506 | 1,874,501 |
| SP500_EMINI | leveraged_funds | -435,924 | -59,741 | 1,874,501 |
| UST_10Y_NOTE | asset_managers | +3,256,758 | +13,984 | 6,284,659 |
| UST_10Y_NOTE | leveraged_funds | -2,696,935 | -89,703 | 6,284,659 |
| WTI_CRUDE | managed_money | -853 | -10,533 | 1,840,127 |

Source files: market-news-lab data/prices.csv (Yahoo/Stooq closes), data/macro.csv (FRED, Bundesbank), data/cot.csv (CFTC Commitments of Traders). Check the News Lab commit time: a run before the US close is a snapshot.
