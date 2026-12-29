# F005 notes (Tue 29 Dec 2026)

Nightly Flow writer, run started 03:15 Berlin. Headline window: from F004's cutoff (Thu 24 Dec about 03:18 Berlin; pause 25 to 28 Dec, FLOW_STATUS.md) to Tue 29 Dec about 03:20 Berlin (cutoff used).

## Data
- market-news-lab main at 9832249 (Mon 28 Dec 05:27 UTC, 06:27 Berlin): taken BEFORE Monday's closes. The scheduled night run had not fired; started by hand 03:16 Berlin, still queued at GitHub when this was written. So NO Monday close is in our data: Monday numbers come from named published reports. The 28 Dec rows in prices.csv (N225, HSI, gold, Brent, FX, BTC) are snapshots: not used.
- "Normal day" = sd over the last year, flow_data.py: S&P 1.00 %, Hang Seng 1.17 %, Bitcoin 2.60 %.
- EEM: newest 24 Dec, no Monday number (said so). Bund and HY spread newest Wed 23 Dec.

| Spoken | Data | Source |
|---|---|---|
| S&P 500 -0.2 %, about 7,420, about a fifth of a normal day | 7,418.97, -11.96, -0.16 % against 7,430.93 (24 Dec) | AP index table (KRMG); Yahoo Finance; Seoul Economic Daily |
| DAX about +0.6 % (against Wed 23 Dec; Xetra closed 24 and 25 Dec) | +0.57 % | Yahoo Finance, European stocks close (link 1 below) |
| Euro Stoxx 50 about +0.5 %; London closed | 6,290.64, +0.53 % against 6,257.19 (24 Dec, = prices.csv) | ad-hoc-news.de (link 2); London: Yahoo |
| Nikkei about -0.5 % against Friday | 59,947.27, -0.49 % (Fri 25 Dec 60,245.04 prices.csv: -0.49 %) | Armenpress (link 3), stamped 16:51 Yerevan = 12:51 UTC, after the Tokyo close; cross-check: Tue report 60,400.62 = +0.76 % implies 59,945 |
| Hang Seng about -1.4 %, a bit more than normal | 22,383.55, -1.38 % against 22,697.41 (24 Dec); 1.38 / 1.17 = 1.2 | ad-hoc-news.de (link 4); N Globe News same |
| US 10y close to 5 %, hardly moved | 5.03 % from 5.04 % (AP); 5.028 on 24 Dec (prices.csv) | AP closing bell (WPTF) |
| Gold a bit more than -1 %, about 3,600 | Feb contract settled 3,603.10, -43.60 = -1.2 % | AP BC-Gold-Silver (link 5) |
| Dollar index about +0.3 % | 106.44, +0.27 % | Babypips recap (link 6) |
| Bitcoin almost -2 %, a normal day | 48,620, -1.87 %; sd 2.60 % | Babypips (link 6) |
| VIX a bit over 15, up a little | 15.43, +0.61 | Yahoo Finance live blog (link 7) |
| Bund 3.3 %, Wed 23 Dec | 3.30 | macro.csv BUND10Y |
| HY spread about 3 1/2, Wed 23 Dec, almost unchanged | 3.58 -> 3.55 | macro.csv HY_OAS |
| Leveraged funds, yen: net short about 28k -> 18k, about a third smaller; buys flat; about 10k sells closed | 16 Dec 84,988 / 112,737 / -27,749; 21 Dec 84,589 / 102,809 / -18,220 (-34 %; sells -9,928) | cot.csv JAPANESE_YEN |

1. https://finance.yahoo.com/markets/world-indices/articles/european-stocks-close-higher-again-191828424.html
2. https://www.ad-hoc-news.de/boerse/news/marktberichte/euro-stoxx-50-closes-monday-0-53-prozent-higher-at-6-290-64/70706991
3. https://armenpress.am/en/article/1269469
4. https://www.ad-hoc-news.de/boerse/news/marktberichte/hang-seng-closes-1-38-prozent-lower-at-22-383-55-on-monday/70705377 ; https://nglobenews.com/en/article/hong-kong-hang-seng-closes-down-138-percent-chip-stocks-2026-12-28
5. https://finance.yahoo.com/markets/commodities/articles/bc-gold-silver-200014354.html
6. https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-28
7. https://finance.yahoo.com/markets/live/stock-market-today-monday-december-28-dow-sp-500-nasdaq-cuba-strike-143308358.html

AP index table: https://krmg.com/2026/12/28/how-major-us-stock-indexes-fared-monday-12-28-2026/ . AP closing bell, 28 Dec 4:24 PM: https://www.wptf.com/2026/12/28/the-closing-bell-7/ . Asia this morning: Bloomberg via swissinfo, 29 Dec 02:47: https://www.swissinfo.ch/eng/asian-equities-rise-on-tech,-bonds-and-dollar-slip:-markets-wrap/92608019 (MSCI Asia Pacific +0.8 %, led by Taiwan and South Korea; yen 162.91 on Monday, weakest since July).

## Headlines
0. **Loose ends.** Truce confirmed: Reuters (Lawder, Shakil), 24 Dec: https://www.investing.com/news/world-news/us-and-china-agree-on-6month-extension-of-busan-trade-pact-5102970 . Tokyo core CPI 3.1 %, forecast 3.2 %: Reuters (Kihara), 25 Dec: https://kfgo.com/2026/12/24/core-inflation-in-japans-capital-accelerates-cements-case-for-more-boj-hikes/ . Both read by the 25 Dec run (unpublished draft, branch claude/project-thread-nova5f).
1. **Chip bill (Export Controls Modernization Act of 2026).** Reuters, Sun 27 Dec 3:01 PM PST: https://ca.finance.yahoo.com/news/trump-wont-sign-china-ai-230140585.html (won't sign, will let it become law; earlier pledge; "resolute countermeasures"). ABC News, 27 Dec 8:35 PM: https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507 (no licences for restricted chips such as Blackwell to companies in China; covered chips such as H200 with 15 days' notice to Congress). Al Jazeera, 28 Dec: https://www.aljazeera.com/news/2026/12/28/trump-refuses-to-sign-us-congresss-effort-to-restrict-chip-sales-to-china (China asked the US not to implement it, before Trump's post). "Resolute countermeasures": foreign ministry spokesperson Guo Jiakun, Fri 25 Dec, PTI: https://www.greaterkashmir.com/world/china-urges-trump-to-block-us-chip-bill-warns-of-resolute-countermeasures-12947805/amp . Effective Friday: AP closing bell (some reports say Sat 2 Jan). Christmas Eve pledge: AP via PBS, 24 Dec: https://www.pbs.org/newshour/politics/trump-says-hell-sign-chips-export-bill-after-announcing-extension-of-trade-truce-with-china . Chip index (SOX) low -1.8 %, close +0.8 %, Micron -1.8 %: TheStreet Pro, 28 Dec 6:08 PM: https://pro.thestreet.com/market-commentary/stocks-shake-off-most-of-a-cuba-driven-drop-as-semiconductors-reverse-higher ; SOX and Micron also Seoul Economic Daily: https://en.sedaily.com/world/2026/12/29/cuba-strike-chip-curbs-drag-wall-street-lower-nasdaq-falls
2. **Cuba and oil.** AP via KSL, 28 Dec 6:27 AM: https://www.ksl.com/article/51654964/us-launches-airstrikes-on-cuba-a-major-escalation-after-threatening-the-island-for-months (F-35s, naval shipyard, Port of Havana, one injured per Diaz-Canel, denial). Ties cut, travel shares (Carnival -1.9 %): AP closing bell. Oil: Reuters (Somasekhar) via Euronext, 28 Dec 21:38: https://live.euronext.com/en/financial-news/oil-prices-settle-lower-shaking-us-strike-cuba (Brent -0.65 to 90.15, -0.7 %, brief spike, Cuba not a major supplier). investingLive confirms ties and Brent February contract: https://investinglive.com/commodities/economic-and-event-calendar-in-asia-tuesday-december-29-2026-all-eyes-on-the-warmonger . (AP quotes the March contract, 87.88.)
3. **Goods trade gap.** Official: US Census Bureau, 28 Dec 8:30 ET: https://www.census.gov/econ/indicators/advance_report.pdf (Nov: deficit 162.7 bn, imports 373.6, exports 210.9). Record, AI investment, exports -3 %, trade cut more than 3 points from Q3 growth of 4.3 %: Reuters (Burns), 28 Dec: https://whbl.com/2026/12/28/us-goods-trade-deficit-hits-a-record-on-ai-led-imports-surge/ . Expected 147.2: investingLive: https://investinglive.com/news/investinglive-americas-fx-news-wrap-28-dec-us-stocks-fall-as-chip-concerns-temper-santa-claus-rally/ (Zero Hedge gives 145.6; surveys differ).

## Mechanisms (textbook, said as "usually")
Lost customers -> lower expected profits -> lower share prices (CFA L1 Equity). Supply fear -> oil risk premium. GDP counts home production: imports are subtracted in the spending formula because they sit inside consumption and investment (CFA L1 Economics; BEA). Slower growth -> lower expected policy rate -> lower yields. Investment-driven deficits can raise later output (CFA L1 Economics, balance of payments). Apples, side street and oven pictures are invented.

## Flow data
- CFTC: positions Mon 21 Dec, released Wed 23 Dec. Next: Wed 30 Dec 21:30 Berlin. Leveraged funds: CFTC explanatory notes.
- ICI money market fund assets 8.08 tn USD, +13.45 bn, week to Wed 23 Dec, released 24 Dec: https://www.ici.org/research/stats/mmf (long-term fund flows to 16 Dec were in F004).

## Calendar
- CALENDAR.csv, all "yes": FOMC minutes Wed 30 Dec 20:00; CFTC 21:30; Xetra closed 31 Dec; both closed 1 Jan. NYSE open 31 Dec (no early close on the NYSE calendar).
- Xetra closes 14:00 on 30 Dec: https://aktiencheck.de/artikel/boersen-oeffnungszeiten-zwischen-den-jahren ; https://admiralmarkets.com/analytics/traders-blog/stock-market-holiday-hours-christmas-new-year-2026 ; the Deutsche Boerse calendar PDF marks 30 Dec "trading hours may differ".
- China PMI: Thu 31 Dec 9:30 Beijing = 02:30 Berlin, NBS calendar: https://www.stats.gov.cn/english/PressRelease/ReleaseCalendar/202512/t20251226_1962154.html . Above 50 = expansion.
- Fed raised rates at the December meeting: AP closing bell.
- No Call it (next: Thu 7 Jan). No CALLS.md result due.

## Desk Talk
Santa Claus rally: Yahoo Finance, 24 Dec (window 24 Dec to 5 Jan, S&P 500 fell in each of the past three windows): https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-24-dow-sp-500-nasdaq-santa-claus-rally-121804405.html ; 28 Dec live blog (link 7): second day weak. S&P 24 Dec +0.71 %, 28 Dec -0.16 %. No repeat (only in the unpublished draft).

## The Flow numbers, as of 2026-12-24 (build/flow_data.py, News Lab data, run 2026-12-29 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,431 on 2026-12-24 | +0.71 % vs 2026-12-23 | 1.00 % (250 trading days) | +0.7 |
| Nasdaq 100 | 28,004 on 2026-12-24 | +0.50 % vs 2026-12-23 | 1.53 % (250 trading days) | +0.3 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,257 on 2026-12-24 | +0.25 % vs 2026-12-23 | 1.05 % (250 trading days) | +0.2 |
| DAX | 26,306 on 2026-12-23 BEHIND | +1.41 % vs 2026-12-22 | 1.07 % (250 trading days) | +1.3 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 60,615 on 2026-12-24 | +0.70 % vs 2026-12-23 | 1.92 % (250 trading days) | +0.4 |
| Hang Seng | 22,697 on 2026-12-24 | +0.46 % vs 2026-12-23 | 1.17 % (250 trading days) | +0.4 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 57.11 on 2026-12-24 | +0.30 % vs 2026-12-23 | 1.85 % (250 trading days) | +0.2 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 106.06 on 2026-12-24 | -0.29 % vs 2026-12-23 | 0.34 % (250 trading days) | -0.9 |
| Euro in dollars | 1.0675 on 2026-12-24 | -0.26 % vs 2026-12-23 | 0.37 % (250 trading days) | -0.7 |
| Dollar in yen | 161.81 on 2026-12-24 | +0.12 % vs 2026-12-23 | 0.47 % (250 trading days) | +0.3 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,647 on 2026-12-24 | +0.78 % vs 2026-12-23 | 1.83 % (250 trading days) | +0.4 |
| Brent oil (front-month future, USD/bbl) | 90.80 on 2026-12-24 | +0.17 % vs 2026-12-23 | 3.64 % (250 trading days) | +0.0 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 48,337 on 2026-12-28 (UTC day) | -1.66 % vs 2026-12-27 | 2.60 % (365 days) | -0.6 |
| Ether (USD) | 1,556 on 2026-12-28 (UTC day) | -1.27 % vs 2026-12-27 | 3.24 % (365 days) | -0.4 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.85 on 2026-12-22 BEHIND | -1.00 bp vs 2026-12-21 | 5.13 bp (250 trading days) | -0.2 |
| US 10-year yield (%) | 5.02 on 2026-12-22 BEHIND | +0.00 bp vs 2026-12-21 | 4.70 bp (250 trading days) | +0.0 |
| German 10-year Bund yield (%) | 3.3 on 2026-12-23 BEHIND | +2.00 bp vs 2026-12-22 | 3.95 bp (250 trading days) | +0.5 |
| US 10-year breakeven inflation (%) | 2.17 on 2026-12-24 | +0.00 bp vs 2026-12-23 | 2.09 bp (250 trading days) | +0.0 |
| US investment-grade credit spread (%) | 0.96 on 2026-12-23 BEHIND | -1.00 bp vs 2026-12-22 | 1.23 bp (250 trading days) | -0.8 |
| US high-yield credit spread (%) | 3.55 on 2026-12-23 BEHIND | -3.00 bp vs 2026-12-22 | 6.09 bp (250 trading days) | -0.5 |
| VIX | 15.68 on 2026-12-23 BEHIND | -1.67 pts vs 2026-12-22 | 1.96 pts (250 trading days) | -0.9 |
| Broad dollar index (Fed) | 125.88 on 2026-12-18 BEHIND | +0.08 % vs 2026-12-17 | 0.27 % (250 trading days) | +0.3 |

### CFTC positioning (futures, positions as of Tuesday 2026-12-21, change vs 2026-12-16; check the real release date on cftc.gov)
| Contract | Group | Net (long minus short) | Change in a week | Open interest |
|---|---|---|---|---|
| BITCOIN_CME | asset_managers | +1,886 | -1,051 | 17,633 |
| BITCOIN_CME | leveraged_funds | -5,273 | -2,331 | 17,633 |
| EURO_FX | asset_managers | +247,123 | +5,304 | 849,851 |
| EURO_FX | leveraged_funds | -80,125 | -901 | 849,851 |
| GOLD | managed_money | +105,651 | -1,259 | 370,718 |
| JAPANESE_YEN | asset_managers | -28,439 | +4,433 | 371,632 |
| JAPANESE_YEN | leveraged_funds | -18,220 | +9,529 | 371,632 |
| SP500_EMINI | asset_managers | +899,685 | +8,808 | 1,873,642 |
| SP500_EMINI | leveraged_funds | -376,183 | -199,899 | 1,873,642 |
| UST_10Y_NOTE | asset_managers | +3,242,774 | +48,120 | 6,300,708 |
| UST_10Y_NOTE | leveraged_funds | -2,607,232 | -68,010 | 6,300,708 |
| WTI_CRUDE | managed_money | +9,680 | +10,325 | 1,826,935 |

Source files: market-news-lab data/prices.csv (Yahoo/Stooq closes), data/macro.csv (FRED, Bundesbank), data/cot.csv (CFTC Commitments of Traders). Check the News Lab commit time: a run before the US close is a snapshot.
