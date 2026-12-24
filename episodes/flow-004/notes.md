# F004 notes (Thu 24 Dec 2026)

Nightly Flow writer, run started 03:15 Berlin. Headline window: from F003's cutoff (Wed 23 Dec about 03:18 Berlin) to Thu 24 Dec about 03:18 Berlin (cutoff used).

## Data
- market-news-lab main at 1dd4f1b (2026-12-24 02:16:29 UTC, 03:16 Berlin), started by hand (scheduled run had not fired). After the US close, so 23 Dec US rows are closes. 24 Dec rows are intraday: not used.
- GAPS: no 23 Dec row for SX5E, DAX, EEM. Europe from Newsquawk; EEM spoken as of Tue 22 Dec.
- BRENT 23 Dec row (88.42, -5.84 %) is the March contract against February on 22 Dec (93.90): not used. Oil from Reuters (February contract). AP and Newsquawk quote March: 88.45.
- VIX, credit spreads, 2-year: newest FRED values Tue 22 Dec. (Yahoo's page showed VIX 15.77 for Wed; not spoken.)
- News Lab revised some 22 Dec rows since F003 (N225 61,013.60, HSI 22,230.68, BTC 47,983.52); changes below use the revised rows.

| Spoken | Data | Source |
|---|---|---|
| S&P 500 +0.8 %, about 7,380, a little less than a normal day, more than made up Tuesday | 7,318.07 -> 7,378.44, +0.82 %, size +0.8; Mon 7,349.16 | prices.csv SPX (AP 7,378.44) |
| Nasdaq 100 about +1 1/4 % | 27,528.26 -> 27,865.04, +1.22 % | prices.csv NDX |
| DAX +1.4 %, a bit more than normal; Euro Stoxx 50 +1.1 % | +1.44 % (26,315); +1.14 % (6,243); DAX sd 1.07 % | Newsquawk wrap; ABC News (Australia) same direction and size; flow_data.py |
| Hang Seng almost +2 %, clearly more than normal | 22,230.68 -> 22,666.63, +1.96 %, size +1.7 | prices.csv HSI |
| Nikkei about -1 1/4 % | 61,013.60 -> 60,271.57, -1.22 % (AP -1.3 %) | prices.csv N225 |
| EEM about -1 1/2 % on Tue 22 Dec | 57.54 -> 56.69, -1.48 % | prices.csv EEM |
| US 10y around 5 %, quiet | 5.011 -> 5.028 | prices.csv US10Y (Newsquawk 5.028, +0.8 bp; AP 5.02, held) |
| US yields and dollar up only a touch | 2y 4.867, +1.5 bp (Newsquawk); 10y above; DXY 106.11 -> 106.20, +0.08 % | Newsquawk; prices.csv |
| Bund +2 bp to 3.3 % | 3.28 -> 3.30 | macro.csv BUND10Y |
| Gold a bit less than +1 %, about 3,640 | 3,607.3 -> 3,637.8, +0.85 % | prices.csv GOLD |
| Bitcoin about -2 %, about 47,000, a normal day | 47,983.52 -> 47,040.73, -1.96 %, size -0.8 (UTC day; Bloomberg -2.2 %) | prices.csv BTC |
| VIX about 17, Tue 22 Dec | 17.35 | macro.csv VIX |
| HY spread about 3.6, Tue 22 Dec | 3.57 -> 3.58 | macro.csv HY_OAS |
| Leveraged funds, S&P 500 E-mini, Mon 21 Dec: 136k buys, 513k sells, net short 376k; Wed 16 Dec net short 176k; buys about halved | 136,459 / 512,642 / -376,183; 16 Dec 285,988 / 462,272 / -176,284 | cot.csv SP500_EMINI |
| Early October net short above 400k | 6 Oct: -415,087 | cot.csv |

## Headlines
1. **PCE inflation.** Official: BEA, 23 Dec 8:30 ET: https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026 : PCE prices +3.8 % y/y, core +3.4 % y/y. October revised 3.8 to 3.9 %, core Oct 3.3 %: https://hubbardobrieneconomics.com/2026/12/23/bea-confirms-strong-gdp-growth-as-headline-inflation-falls-and-core-inflation-rises/ and https://stockanalysis.com/news/us-pce-inflation-november-2026/ . Consensus 3.7 % and 3.4 % core: Newsquawk (same source as F003). (Yahoo Finance gives 3.3 % for core: consensus surveys differ.) Fed pricing January 21.3 bp of a 25 bp step (21.3 / 25 = 85 %, own calculation): Newsquawk US market wrap, 23 Dec 21:38 UTC: https://www.newsquawk.com/headlines/us-market-wrap----stocks-gain-on-tech-rebound-despite-hot-leaning-pce (Yahoo 82.7 %). Fed raised on 9 Dec to 4 to 4.25 % (Hubbard O'Brien). Oil helping hold yields down: AP (Stan Choe), 23 Dec 5:44 PM: https://www.cmg-plus.com/2026/12/23/the-closing-bell-us-stocks-rise-in-their-last-full-day-of-trading-for-the-week/
2. **Trade truce and chip bill.** AP, 23 Dec: https://www.ksat.com/news/politics/2026/12/23/trump-administration-says-the-us-and-china-have-agreed-to-extend-their-trade-truce-for-6-months/ (to 10 July 2027, from 10 Jan; tariffs low, export restrictions eased, rare earths). Al Jazeera (John Power), 24 Dec: https://www.aljazeera.com/economy/2026/12/24/us-and-china-extend-trade-truce-by-6-months-trump-administration-says (China had not confirmed). Chip bill deadline 1 Jan, sign/veto/ignore, rare earth report: Reuters explainer (Courtney Rozen), 23 Dec 9:48 PST: https://finance.yahoo.com/news/explainer-nvidia-scandal-trump-must-174658135.html . Nvidia +4.4 % after -4.6 %, gains picked up late after Bessent: AP above. Asia early trading: Bloomberg via swissinfo, 24 Dec 01:05, prices 9:04 Tokyo: https://www.swissinfo.ch/eng/asian-stocks-gain-on-tech-rebound,-trade-truce:-markets-wrap/92591270 (MSCI Asia Pacific +0.5 %).
3. **Oil.** Reuters via AsiaOne, 24 Dec 01:20 UTC: https://www.asiaone.com/money/oil-prices-settle-3-lower-after-trump-rules-out-immediate-military-action-against-iran : Brent -3.25 to 90.65 (-3.46 %); Trump on Iran; US crude stocks +828,000 barrels against an expected draw; firm dollar; thin trading; three tankers hit near Basra. Second source: AP above (oil down, "no immediate plan", airline shares up: Southwest, United, American). Tuesday: 90.61 -> 93.90 (prices.csv, F003).

## Mechanisms (textbook, said as "usually")
Inflation -> policy rate -> yields up, bond prices down; higher discount rate -> shares (CFA L1 Economics, Fixed Income). Tariff = tax on imports, paid by the importer (CFA L1 Economics, trade). Supply fear -> oil risk premium -> inflation. Core inflation: BEA definition (without food and energy). Round-number pictures (cafe loan, toy, shares plus futures) are invented examples.

## Flow data
- CFTC: positions Mon 21 Dec, released Wed 23 Dec 15:30 ET. Next: Wed 30 Dec (positions Mon 28 Dec): https://cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm
- E-mini S&P 500 December contract expired Fri 18 Dec: https://www.cmegroup.com/trading/equity-index/rolldates.html . Open interest 2,648,405 -> 1,873,642.
- Hedge funds' short futures as half of a pair (cash and futures arbitrage): CFA L3 / CFTC explanatory notes (leveraged funds: hedge funds and money managers, incl. arbitrage). The report shows futures only.
- ICI, week to 16 Dec: mutual funds -81,702 m USD, release 23 Dec: https://www.ici.org/research/stats/flows ; ETFs +59,161 m, release 22 Dec: https://www.ici.org/research/stats/etf_flows . Sum -22,541 m (own sum; the combined release page copy was still the 9 Dec week, -11,153 m).

## Calendar
- Xetra and NYSE holidays, NYSE close 13:00 ET = 19:00 Berlin: CALENDAR.csv (yes).
- Tokyo CPI December: Fri 25 Dec, Statistics Bureau: https://www.stat.go.jp/english/data/cpi/1582.html ; 23:30 GMT Thu = 00:30 Berlin Fri, core consensus 3.2 % after 2.9 %: https://investinglive.com/central-banks/economic-and-event-calendar-in-asia-thursday-december-24-2026-boj-gov-ueda-speaks/
- FOMC minutes: Wed 30 Dec 14:00 ET = 20:00 Berlin: https://www.federalreserve.gov/newsevents/2026-december.htm
- No Call it (next: Thu 7 Jan). No CALLS.md result due (PCE is not a Call it event).

## Desk Talk
"Give back gains": lose an earlier rise (Reuters: oil "erased Tuesday's gains"). 90.61 -> 93.90 -> 90.65. No repeat.

## The Flow numbers, as of 2026-12-23 (build/flow_data.py, News Lab data, run 2026-12-24 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,378 on 2026-12-23 | +0.82 % vs 2026-12-22 | 1.00 % (250 trading days) | +0.8 |
| Nasdaq 100 | 27,865 on 2026-12-23 | +1.22 % vs 2026-12-22 | 1.53 % (250 trading days) | +0.8 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,173 on 2026-12-22 BEHIND | +0.21 % vs 2026-12-21 | 1.05 % (250 trading days) | +0.2 |
| DAX | 25,940 on 2026-12-22 BEHIND | +0.59 % vs 2026-12-21 | 1.07 % (250 trading days) | +0.6 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 60,272 on 2026-12-23 | -1.22 % vs 2026-12-22 | 1.92 % (250 trading days) | -0.6 |
| Hang Seng | 22,667 on 2026-12-23 | +1.96 % vs 2026-12-22 | 1.17 % (250 trading days) | +1.7 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 56.69 on 2026-12-22 BEHIND | -1.48 % vs 2026-12-21 | 1.84 % (250 trading days) | -0.8 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 106.20 on 2026-12-23 | +0.08 % vs 2026-12-22 | 0.34 % (250 trading days) | +0.3 |
| Euro in dollars | 1.0703 on 2026-12-23 | -0.03 % vs 2026-12-22 | 0.37 % (250 trading days) | -0.1 |
| Dollar in yen | 161.61 on 2026-12-23 | -0.05 % vs 2026-12-22 | 0.47 % (250 trading days) | -0.1 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,638 on 2026-12-23 | +0.85 % vs 2026-12-22 | 1.85 % (250 trading days) | +0.5 |
| Brent oil (front-month future, USD/bbl) | 88.42 on 2026-12-23 | -5.84 % vs 2026-12-22 | 3.63 % (250 trading days) | -1.6 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 47,041 on 2026-12-23 (UTC day) | -1.96 % vs 2026-12-22 | 2.59 % (365 days) | -0.8 |
| Ether (USD) | 1,519 on 2026-12-23 (UTC day) | -1.70 % vs 2026-12-22 | 3.24 % (365 days) | -0.5 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.85 on 2026-12-22 BEHIND | -1.00 bp vs 2026-12-21 | 5.13 bp (250 trading days) | -0.2 |
| US 10-year yield (%) | 5.02 on 2026-12-22 BEHIND | +0.00 bp vs 2026-12-21 | 4.70 bp (250 trading days) | +0.0 |
| German 10-year Bund yield (%) | 3.3 on 2026-12-23 | +2.00 bp vs 2026-12-22 | 3.95 bp (250 trading days) | +0.5 |
| US 10-year breakeven inflation (%) | 2.17 on 2026-12-23 | +1.00 bp vs 2026-12-22 | 2.09 bp (250 trading days) | +0.5 |
| US investment-grade credit spread (%) | 0.97 on 2026-12-22 BEHIND | +1.00 bp vs 2026-12-21 | 1.23 bp (250 trading days) | +0.8 |
| US high-yield credit spread (%) | 3.58 on 2026-12-22 BEHIND | +1.00 bp vs 2026-12-21 | 6.09 bp (250 trading days) | +0.2 |
| VIX | 17.35 on 2026-12-22 BEHIND | +0.35 pts vs 2026-12-21 | 1.96 pts (250 trading days) | +0.2 |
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
