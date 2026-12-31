# F007 notes (Thu 31 Dec 2026)

Nightly Flow writer. Run started 03:15 Berlin, cut off by an API error, resumed about 04:03. Headline window: from F006's cutoff (Wed 30 Dec about 03:20 Berlin) to Thu 31 Dec about 04:05 Berlin.
China's PMI (official data, 02:30 Berlin) and the CFTC, EIA and Fed releases are official data inside the window.

## Data
- market-news-lab main at d35633d (Thu 31 Dec 02:55 UTC = 03:55 Berlin), after the US close; 30 Dec rows for SPX, NDX, DAX, SX5E, N225, HSI, EEM, GOLD, DXY and BUND10Y usable (N225 and HSI were revised from the 06:37 Berlin snapshot to closes).
- NOT used: BRENT 30 Dec 86.50, -3.21 % (differs from Reuters' settlement 87.03, -2.62 %; contract switch likely); BTC 30 Dec (unchanged since the 06:37 Berlin snapshot); all 31 Dec rows (intraday).
- FRED VIX, US 2y, spreads end 29 Dec (VIX 30 Dec from TheStreet).

| Spoken | Data | Source |
|---|---|---|
| S&P 500 about -0.8 %, third fall; a normal day | 7,331.44, -0.84 %, size 0.8 | prices.csv; AP (1) |
| More than 9 of 10 S&P companies fell; Nvidia -2.5 %; Okta > +5 % | about 92 %; -2.5 %; +5.3 % (TheStreet +4.8 % and Vista about 7 % at other times) | AP (1); TheStreet (2) |
| DAX +1/3 %, Euro Stoxx about +1/4 % | +0.35 %, +0.23 % | prices.csv |
| Nikkei +0.5 %, Hang Seng +1 % | +0.50 %, +1.01 % | prices.csv |
| EEM about -0.6 % | -0.63 % | prices.csv |
| US 10y about 5.06, hardly moved | 5.064 -> 5.056 | prices.csv; AP 5.07 -> 5.06 |
| Bund about 3.35, a touch lower | 3.37 -> 3.35 | macro.csv BUND10Y |
| Gold about -0.6 %, about 3,540 | 3,541.70, -0.63 % | prices.csv |
| Dollar index about +0.2 %; heading for highest close since Feb 2025 | 107.01, +0.19 % | prices.csv; TheStreet (2) |
| Bitcoin about 48,000 at the New York close | 48,217, +0.22 % | Babypips (3) |
| VIX almost 17 from about 15.5 | 16.8 from 15.56 (Vista 16.82) | TheStreet (2) |
| HY spread about 3.5 on Tue 29 Dec, almost unchanged | 3.52 -> 3.51 | macro.csv HY_OAS |
| Leveraged funds, yen: net short about 18k (21 Dec) -> about 41k (28 Dec); sells +14k, buys -8k | -18,220 -> -40,599; short 102,809 -> 117,094; long 84,589 -> 76,495 | cot.csv JAPANESE_YEN |
| Mutual funds about -78 bn, ETFs about +92 bn, week to 23 Dec | -46.104 -5.962 -26.383 = -78.449; ETF +91.838 (includes 2.3 bn commodity ETFs); sum +13.4 | ICI https://www.ici.org/research/stats/flows (30 Dec), https://www.ici.org/research/stats/etf_flows (29 Dec) |

1. AP closing bell (Veiga), 30 Dec 4:13 PM: https://www.wptf.com/2026/12/30/the-closing-bell-wall-streets-losses-mount-in-final-stretch-of-2026-as-u-s-stocks-fall-for-third-straight-day/
2. TheStreet Pro, 30 Dec: https://pro.thestreet.com/stock-market-today/the-us-day-ahead-the-fomc-minutes-headline-another-light-day
3. https://babypips.com/news/daily-financial-forex-market-recap-2026-12-30

## Headlines
1. **Fed minutes.** Official: https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm (12-0; 4 to 4-1/4 %; further increases likely appropriate; a couple saw some merit in 50 bp; "Almost all participants viewed inflation risks as elevated and tilted to the upside"). "Almost all" expect more increases: Quartz, 30 Dec 19:11 UTC https://qz.com/fed-minutes-december-quarter-point-hike-half-point-123026 ; TheStreet (2); Reuters https://kelo.com/2026/12/30/fed-minutes-to-detail-debate-over-inflation-longer-term-economic-changes/ ("solid majority"). S&P already down about 1 % before the release: TheStreet; pullback intensified around the release: AP. "Hawkish": Bloomberg headline and text, https://www.swissinfo.ch/eng/asian-stocks-dip-in-thin-trading,-dollar-steadies:-markets-wrap/92616744
2. **Oil storage.** Reuters (Nicole Jao), 30 Dec, updated 19:48 UTC: https://www.aol.com/articles/oil-prices-dip-despite-fresh-020034000.html (EIA +5.0 m to 428.3 m, week to 25 Dec; poll -2.1 m; refiners cut runs, exports eased; storage the main driver; Brent 87.03, -2.62 %, +43 % for the year). Same: https://www.nationthailand.com/news/world/40075254
3. **China PMI.** Reuters, 31 Dec: https://finance.yahoo.com/economy/articles/chinas-factory-sector-extends-contraction-013932242.html (49.5 after 49.4, poll 49.5, third month, sluggish consumer demand). FXStreet, 01:32 UTC (same numbers). The NBS page itself was not opened.

Week before (to 18 Dec): +0.8 m to 423.3 m: https://boereport.com/2026/12/23/eia-says-us-crude-stocks-gasoline-and-distillate-inventories-rise/ (found by the critic), https://www.finanznachrichten.de/nachrichten-2026-12/70460491-u-s-crude-oil-inventories-unexpectedly-edge-modestly-higher-020.htm

## Mechanisms (textbook, said as "usually")
Higher policy rate -> dearer loans -> less spending -> lower inflation and profits; stronger currency (CFA L1 Economics; Fed). More storage -> lower price (CFA L1 Commodities; EIA). China orders -> raw materials, exporters. House, baker, umbrella, parents, cellar and station pictures are invented. 0.25 % of 100,000 = 250 a year.

## Calendar
- Xetra closed 31 Dec and 1 Jan, NYSE closed 1 Jan: CALENDAR.csv. NYSE full session 31 Dec: https://gazewire.com/economy/capital-markets/us-stock-markets-to-hold-full-session-on-new-year-s-eve-ahead-of-2027 . Tokyo closed 31 Dec: Bloomberg via swissinfo.
- US jobless claims Thu 14:30: AP (Thursday), Babypips (13:30 GMT).
- Chip law: AP Friday; The Edge says 2 January: https://theedgemalaysia.com/node/831518
- CFTC delayed release Mon 4 Jan: https://cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm
- US jobs Fri 8 Jan: CALENDAR.csv (BLS). January hike odds 85 %: AP (CME data).
- No Call it (next: Thu 7 Jan). No CALLS.md result due.

## Desk Talk
"Priced in": Babypips says the January increase was largely priced in and pricing changed little after the minutes. Not in DESK_TALK.md.

## The Flow numbers, as of 2026-12-30 (build/flow_data.py, News Lab data, run 2026-12-31 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,331 on 2026-12-30 | -0.84 % vs 2026-12-29 | 1.00 % (250 trading days) | -0.8 |
| Nasdaq 100 | 27,555 on 2026-12-30 | -0.72 % vs 2026-12-29 | 1.53 % (250 trading days) | -0.5 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,311 on 2026-12-30 | +0.23 % vs 2026-12-29 | 1.04 % (250 trading days) | +0.2 |
| DAX | 26,585 on 2026-12-30 | +0.35 % vs 2026-12-29 | 1.07 % (250 trading days) | +0.3 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 61,060 on 2026-12-30 | +0.50 % vs 2026-12-29 | 1.92 % (250 trading days) | +0.3 |
| Hang Seng | 22,724 on 2026-12-30 | +1.01 % vs 2026-12-29 | 1.17 % (250 trading days) | +0.9 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 56.37 on 2026-12-30 | -0.63 % vs 2026-12-29 | 1.85 % (250 trading days) | -0.3 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 107.01 on 2026-12-30 | +0.19 % vs 2026-12-29 | 0.34 % (250 trading days) | +0.6 |
| Euro in dollars | 1.0629 on 2026-12-30 | -0.44 % vs 2026-12-29 | 0.37 % (250 trading days) | -1.2 |
| Dollar in yen | 162.74 on 2026-12-30 | +0.09 % vs 2026-12-29 | 0.46 % (250 trading days) | +0.2 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,542 on 2026-12-30 | -0.63 % vs 2026-12-29 | 1.83 % (250 trading days) | -0.3 |
| Brent oil (front-month future, USD/bbl) | 86.50 on 2026-12-30 | -3.21 % vs 2026-12-29 | 3.64 % (250 trading days) | -0.9 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 48,534 on 2026-12-30 (UTC day) | +1.04 % vs 2026-12-29 | 2.60 % (365 days) | +0.4 |
| Ether (USD) | 1,568 on 2026-12-30 (UTC day) | +2.09 % vs 2026-12-29 | 3.24 % (365 days) | +0.6 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.85 on 2026-12-29 BEHIND | +0.00 bp vs 2026-12-28 | 5.12 bp (250 trading days) | +0.0 |
| US 10-year yield (%) | 5.07 on 2026-12-29 BEHIND | +3.00 bp vs 2026-12-28 | 4.69 bp (250 trading days) | +0.6 |
| German 10-year Bund yield (%) | 3.35 on 2026-12-30 | -2.00 bp vs 2026-12-29 | 3.95 bp (250 trading days) | -0.5 |
| US 10-year breakeven inflation (%) | 2.16 on 2026-12-30 | -2.00 bp vs 2026-12-29 | 2.09 bp (250 trading days) | -1.0 |
| US investment-grade credit spread (%) | 0.96 on 2026-12-29 BEHIND | +0.00 bp vs 2026-12-28 | 1.23 bp (250 trading days) | +0.0 |
| US high-yield credit spread (%) | 3.51 on 2026-12-29 BEHIND | -1.00 bp vs 2026-12-28 | 6.09 bp (250 trading days) | -0.2 |
| VIX | 15.55 on 2026-12-29 BEHIND | +0.12 pts vs 2026-12-28 | 1.96 pts (250 trading days) | +0.1 |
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
