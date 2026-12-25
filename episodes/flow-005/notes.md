# F005 notes (Fri 25 Dec 2026)

Nightly Flow writer. The 03:15 Berlin run was stopped by the account usage limit and resumed at 05:35 Berlin (after the 04:50 push deadline). Headline window: from F004's cutoff (Thu 24 Dec about 03:18 Berlin) to Fri 25 Dec about 05:40 Berlin (cutoff used).

## Data
- market-news-lab main at e980cba (2026-12-25 02:42:56 UTC, 03:42 Berlin): after the US early close, so 24 Dec US rows are closes. 25 Dec rows are intraday snapshots.
- GAPS: no DAX row for 24 Dec is correct (Xetra closed). Bund newest 23 Dec. VIX and credit spreads newest 23 Dec; US 2-year 22 Dec (not spoken).
- BRENT 24 Dec row (88.22) is another contract month against 90.65 on 23 Dec: not used. Oil from Reuters.
- EURUSD and DXY both fall on 24 Dec in the file (inconsistent closing times): euro not spoken. DXY 23 Dec revised 106.20 -> 106.37.

| Spoken | Data | Source |
|---|---|---|
| S&P 500 +0.7 %, about 7,430; week about +1 3/4 % | 7,378.44 -> 7,430.93, +0.71 %; Fri 18 Dec 7,301.33, +1.78 % | prices.csv SPX; Reuters same |
| Nasdaq 100 +0.5 %, small for this index | 27,865.04 -> 28,003.51; sd 1.53 % | prices.csv NDX |
| Euro Stoxx 50 +1/4 % | 6,241.50 -> 6,257.19, +0.25 % | prices.csv SX5E |
| Nikkei +0.7 %, Hang Seng about +1/2 %, EEM +0.3 % | +0.70, +0.46, +0.30 %; all under 0.5 x normal | prices.csv |
| US 10y about 5 %, unchanged | 5.028 -> 5.028 (Yahoo 5.03 unchanged) | prices.csv |
| Bund 3.3 %, Wed 23 Dec | 3.30 | macro.csv |
| Gold a bit less than +1 %, about 3,650 | 3,618.6 -> 3,646.7, +0.78 % | prices.csv; Yahoo Finance same |
| Dollar index about -0.3 % | 106.37 -> 106.06, -0.29 % | prices.csv; Kitco about 106.10, lower |
| Bitcoin under +1 % Thu (UTC day); snapshot about 49,500, over 4 % above | 46,998.79 -> 47,373.75, +0.80 %; 25 Dec 49,488.39, +4.46 % | prices.csv |
| USD/JPY about 162 | 161.81 (24 Dec), 161.87 (25 Dec snapshot) | prices.csv |
| VIX a bit under 16 from a bit over 17, Wed 23 Dec | 17.35 -> 15.68 | macro.csv |
| HY spread a little over 3.5, almost unchanged | 3.58 -> 3.55 | macro.csv |
| Leveraged funds, yen futures: net short 28k -> 18k, buys flat, sells -10k | 16 Dec 84,988 / 112,737 / -27,749; 21 Dec 84,589 / 102,809 / -18,220 | cot.csv JAPANESE_YEN |

## Headlines
1. **Chip bill.** AP (Didi Tang, E. Eduardo Castillo) via PBS, 24 Dec 2:51 PM EST: https://www.pbs.org/newshour/politics/trump-says-hell-sign-chips-export-bill-after-announcing-extension-of-trade-truce-with-china . Politico via Yahoo, 24 Dec 21:13 UTC: https://www.yahoo.com/news/politics/articles/trump-tells-nbc-sign-chip-211340925.html ("as it gets sent to me", could reverse course, "resolute countermeasures", rare earths). Both cite Trump's NBC interview. Rare earth limits: Reuters (link in 2).
2. **Truce confirmed.** Reuters (Lawder, Shakil), updated 24 Dec: https://www.investing.com/news/world-news/us-and-china-agree-on-6month-extension-of-busan-trade-pact-5102970 ; Anadolu via anews, 24 Dec: https://www.anews.com.tr/diplomacy/2026/12/24/china-confirms-6-month-trade-truce-extension-with-us . Reasons for US shares, volume 10.42 bn against a 20-day average of 18.6 bn: Reuters via Kitco, 24 Dec 1:33 PM ET: http://www.kitco.com/news/off-the-wire/2026-12-24/wall-street-ends-higher-christmas-eve-trade-optimism-megacap-gains
3. **Tokyo CPI.** Reuters (Leika Kihara), 25 Dec Tokyo: https://kfgo.com/2026/12/24/core-inflation-in-japans-capital-accelerates-cements-case-for-more-boj-hikes/ (3.1 after 2.9, forecast 3.2, fastest since June 2025, rate 1.5 %, 31-year high). Second: investingLive, 24 Dec 23:34 UTC: https://investinglive.com/central-banks/tokyo-core-inflation-tops-3-in-december-but-falls-just-short-of-forecast/ (hike on 18 Dec). National December number: 22 Jan 2027, https://www.stat.go.jp/english/data/cpi/1582.htm (four weeks later). Nikkei midday -0.5 %: Sweden Herald, 25 Dec 05:01 CET: https://swedenherald.com/article/asian-stocks-fall-on-christmas-day-as-tokyo-and-chinese-markets-decline
- Oil: Reuters (Enes Tunagur), 24 Dec 20:00 UTC: https://www.aol.com/articles/oil-prices-drop-supply-fears-014338000.html (Brent +0.15 to 90.80).
- Reuters' stock report also names Anthropic's share price; not used (Anthropic makes the model that writes this).

## Mechanisms (textbook, said as "usually")
Export limits -> lost sales -> lower expected profits; tariffs as import tax (CFA L1 Economics, trade). Inflation above target -> policy rate -> currency support; currency and exporters (CFA L1 Economics, exchange rates; a tendency). Car: 10,000 x 160 = 1.6 m yen, x 140 = 1.4 m yen. Baker, shop rent and net examples are invented.

## Flow data
- Yen net short, leveraged funds, 8 Dec: -644 (cot.csv).
- CFTC: positions Mon 21 Dec, released Wed 23 Dec 15:30 ET. Next release Wed 30 Dec.
- ICI money market fund assets: 8,081.02 bn USD, +13.45 bn, week to Wed 23 Dec, released 24 Dec: https://www.ici.org/research/stats/mmf

## Calendar
CALENDAR.csv rows, all "yes": holidays 25 Dec, 31 Dec (Xetra), 1 Jan; FOMC minutes 30 Dec 20:00; CFTC 30 Dec 21:30. China's PMI is expected Thu 31 Dec 02:30 Berlin (financecalendar.com), not confirmed on the official page: not spoken.
Bank of Japan Summary of Opinions (17-18 Dec meeting): Mon 28 Dec 08:50 Tokyo = 00:50 Berlin (Sunday 23:50 UTC): https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm
No Call it (next: Thu 7 Jan). No CALLS.md result due.

## Desk Talk
Santa Claus rally: window 24 Dec to 5 Jan, Yahoo Finance, 24 Dec: https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-24-dow-sp-500-nasdaq-santa-claus-rally-121804405.html . Definition and mixed studies: https://www.nasdaq.com/articles/what-is-a-santa-claus-rally . Yahoo also: S&P 500 fell in each of the past three windows. No repeat.

## The Flow numbers, as of 2026-12-24 (build/flow_data.py, News Lab data, run 2026-12-25 UTC)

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
| Dollar index (DXY) | 106.06 on 2026-12-24 | -0.29 % vs 2026-12-23 | 0.34 % (250 trading days) | -0.8 |
| Euro in dollars | 1.0675 on 2026-12-24 | -0.26 % vs 2026-12-23 | 0.37 % (250 trading days) | -0.7 |
| Dollar in yen | 161.81 on 2026-12-24 | +0.12 % vs 2026-12-23 | 0.47 % (250 trading days) | +0.3 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,647 on 2026-12-24 | +0.78 % vs 2026-12-23 | 1.83 % (250 trading days) | +0.4 |
| Brent oil (front-month future, USD/bbl) | 88.22 on 2026-12-24 | -2.68 % vs 2026-12-23 | 3.64 % (250 trading days) | -0.7 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 47,374 on 2026-12-24 (UTC day) | +0.80 % vs 2026-12-23 | 2.59 % (365 days) | +0.3 |
| Ether (USD) | 1,538 on 2026-12-24 (UTC day) | +0.89 % vs 2026-12-23 | 3.24 % (365 days) | +0.3 |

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
