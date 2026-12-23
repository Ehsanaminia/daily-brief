# F003 notes (Wed 23 Dec 2026)

Nightly Flow writer, run started 03:15 Berlin. Headline window: from F002's cutoff (Tue 22 Dec about 03:20 Berlin) to Wed 23 Dec about 03:18 Berlin (cutoff used).

## Data
- market-news-lab main at a78bea6 (2026-12-23 02:16:20 UTC, 03:16 Berlin), started by hand (scheduled run had not fired). After the US close, so 22 Dec US rows are closes.
- GAPS: no 22 Dec row for SX5E, DAX, EEM. Europe spoken from AP ("edged higher"). (Not spoken: MLQ.ai citing Yahoo, DAX +0.59 %, Euro Stoxx 50 +0.21 %.)
- 23 Dec rows are intraday: not used. BTC/ETH 22 Dec rows are identical to the 06:00 UTC snapshot of 22 Dec: not a finished day, not used. Bitcoin from Bloomberg.
- BRENT 22 Dec row (90.91) is the March contract against February on 21 Dec (90.61): not used. Brent from AP: 93.90, +3.6 % (90.61 to 93.90 = +3.63 %). Newsquawk's 91.34 is another contract month.
- VIX, credit spreads, 2-year: newest values Mon 21 Dec. FRED broad dollar 18 Dec (not spoken).

| Spoken | Data | Source |
|---|---|---|
| S&P 500 a bit less than half a percent down, about 7,320, less than half a normal day | 7,349.16 -> 7,318.07, -0.42 %, size -0.4 | prices.csv SPX (AP 7,318.07) |
| Nasdaq 100 about -1 1/3 %, close to a normal day | 27,897.92 -> 27,528.26, -1.33 %, size -0.9 | prices.csv NDX |
| Nikkei about -2/3 %, Hang Seng up a little | -0.62 % (AFP: official close 61,013.60, -0.7 %); +0.41 % | prices.csv N225, HSI; AFP via Taipei Times https://www.taipeitimes.com/News/biz/archives/2026/12/23/2003869926 |
| US 10y hardly moved, about 5 % | 5.010 -> 5.011 (AP: 5.01 from 5.02) | prices.csv US10Y |
| Bund +3 bp, about 3 1/4 % | 3.25 -> 3.28 | macro.csv BUND10Y |
| Gold a bit more than half a percent down, about 3,600 | 3,635.9 -> 3,613.6, -0.61 % | prices.csv GOLD |
| Dollar index flat | 106.16 -> 106.18 | prices.csv DXY |
| Bitcoin up as much as 5.7 % (intraday high); a normal full day about 2.5 % | 5.7 %; sd 2.56 % | Bloomberg; flow_data.py |
| VIX 17 on Mon 21 Dec | 17.00 | macro.csv VIX |
| HY spread narrowed to about 3.6, slightly bigger step than normal (size -1.3), on Mon 21 Dec | 3.65 -> 3.57 | macro.csv HY_OAS |
| Breakeven about 2.2 %, almost unchanged on Tue | 2.15 -> 2.16 | macro.csv BE10Y |
| Asset managers, 10-year Treasury futures, 16 Dec: almost 4 m buys, under 800k sells, net about 3.2 m; early Sept about 2.6 m | 3,965,770 / 771,116 / +3,194,654; 8 Sep 3,258,404 / 696,723 / +2,561,681 | cot.csv UST_10Y_NOTE |

## Headlines
1. **Trump noncommittal on chip bill; chip shares fall; Nvidia rating cut.** Reuters (Slattery, Shepardson), 22 Dec 23:36 UTC: https://www.yahoo.com/news/articles/trump-says-well-see-asked-233337600.html ("We'll see"; told WSJ it could hurt the US chip industry). ABC News, 22 Dec 18:45: https://abcnews.com/Politics/trump-noncommittal-signing-chip-export-control-bill-congress/story?id=139132170 . Rating AA to AA-, outlook negative: Investing.com via Yahoo Finance, 22 Dec 9:45 AM PST: https://finance.yahoo.com/markets/stocks/articles/p-cuts-nvidia-credit-rating-174553261.html (weak oversight, management and governance, export compliance investigations); Quartz, 22 Dec: https://qz.com/sp-nvidia-credit-rating-downgrade-governance-export-122226 ; also AP below. Share move and reason: AP (Stan Choe), 22 Dec 4:34 PM: https://www.wptf.com/2026/12/22/the-closing-bell-tech-stocks-fall-and-help-break-wall-streets-4-day-winning-streak/ (Nvidia -4.6 %, heaviest weight; fears the bill limits revenue and brings Chinese retaliation). Asia this morning: Bloomberg via swissinfo, 23 Dec 01:34 UTC (9:34 Tokyo prices): https://www.swissinfo.ch/eng/asian-stocks-rise-as-trump-cautious-on-chip-curbs:-markets-wrap/92586361 (MSCI Asia Pacific +0.4 %).
2. **Oil.** Reuters (Dareen), 22 Dec 19:04 UTC: https://boereport.com/2026/12/22/oil-prices-up-more-than-3-on-escalating-middle-east-attacks/ (Houthi claims: Jazan port, Uthmaniyah gas plant, Aramco Riyadh; IRGC: four tankers on fire). AP above: Brent +3.6 % to 93.90. Trump: Reuters, 23 Dec: https://investing.com/news/commodities-news/oil-prices-fall-slightly-after-trump-says-no-iran-attack-plan-5101838 (Brent 93.42, -0.5 %, at 01:50 GMT = 02:50 Berlin); Al-Monitor (Loeb, Kemp, Tandon), 22 Dec: https://www.al-monitor.com/originals/2026/12/trump-says-no-iran-plans-after-meeting-new-israel-pm ("There's no immediate plan").
3. **Consumer confidence.** Conference Board press release, 22 Dec 10:00 ET: https://www.prnewswire.com/news-releases/us-consumer-confidence-retreated-in-december-302973651.html : 92.2 from 102.4; survey 1 to 16 Dec; McCormick: equity losses, higher rates signalled by the Fed, persistent inflation, weaker perceived job growth. November was 103.3 when F002 quoted it. Expected: 101.6 Newsquawk wrap, 22 Dec 21:27 UTC: https://www.newsquawk.com/headlines/us-market-wrap---indices-hit-on-tech-slide-after-house-passed-chip-export-bill (101.5 in F002, Barron's). Same wrap: S&P 500 technology -2.06 %, energy +1.52 %.
- **Seoul -2.2 %** on 22 Dec: AP above.
- **Bitcoin (scoreboard).** Bloomberg (Muyao Shen) via FA magazine, 22 Dec: https://www.fa-mag.com/news/bitcoin-rallies-after-anthropic-research-on-quantum-threat-89681.html : up as much as 5.7 % to around 47,400 in New York afternoon trading. CoinDesk, 22 Dec 17:04 ET, same link to the research. Disclosure for the reader of these notes: the writer of this script is Claude, made by Anthropic; the research is reported only as Bloomberg's link, with no view on it.
Not used: Saudi East-West pipeline fire and US-Cuba reports (single or unread sources), RBA and BoJ minutes.

## Mechanisms (textbook, said as "usually")
Uncertain cash flows -> higher required return -> lower price (Damodaran, Investment Valuation). Supply risk -> oil price -> inflation -> policy rates; consumer spending -> sales -> profits (CFA L1 Economics, Equity). Yields up = bond prices down (SEC investor bulletin, F002). Credit rating = opinion on ability to repay (CFA L1 Fixed Income; SEC investor.gov). Asset managers use futures to add duration to match long liabilities (CFA L3 liability-driven investing).

## Flow data
- CFTC: positions Wed 16 Dec, released Fri 18 Dec. Next: Wed 23 Dec 21:30 Berlin, positions Mon 21 Dec: https://cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm
- ICI: newest release read 16 Dec, week to 9 Dec, total -11,153 m USD (page copy of 22 Dec): https://www.ici.org/research/stats/combined_flows

## Calendar
- BEA PCE and GDP third estimate Wed 23 Dec 14:30, CFTC, holidays: CALENDAR.csv (confirmed yes). No row for Mon 28 Dec.
- PCE consensus: Newsquawk primer, 22 Dec 21:38 UTC: https://www.newsquawk.com/headlines/primer-us-pce-due-wednesday-december-23rd-at-1330gmt0830est : headline 3.7 % after 3.8 %, core 3.4 % after 3.3 %; about 83 % for a 25 bp hike on 27 Jan.
- EIA weekly oil stocks 10:30 ET = 16:30 Berlin: Reuters oil story of 23 Dec above.
- No Call it (next: Thu 7 Jan). No result due.

## Desk Talk
"Drag": a share that pulls the index down; index weights by company size (S&P Dow Jones Indices methodology, float-adjusted market cap). AP: Nvidia the heaviest weight on the S&P 500. No repeat.

## The Flow numbers, as of 2026-12-22 (build/flow_data.py, News Lab data, run 2026-12-23 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,318 on 2026-12-22 | -0.42 % vs 2026-12-21 | 1.00 % (250 trading days) | -0.4 |
| Nasdaq 100 | 27,528 on 2026-12-22 | -1.33 % vs 2026-12-21 | 1.52 % (250 trading days) | -0.9 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,160 on 2026-12-21 BEHIND | +0.65 % vs 2026-12-18 | 1.05 % (250 trading days) | +0.6 |
| DAX | 25,787 on 2026-12-21 BEHIND | +1.26 % vs 2026-12-18 | 1.07 % (250 trading days) | +1.2 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 61,058 on 2026-12-22 | -0.62 % vs 2026-12-21 | 1.92 % (250 trading days) | -0.3 |
| Hang Seng | 22,305 on 2026-12-22 | +0.41 % vs 2026-12-21 | 1.17 % (250 trading days) | +0.3 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 57.54 on 2026-12-21 BEHIND | +0.86 % vs 2026-12-18 | 1.84 % (250 trading days) | +0.5 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 106.18 on 2026-12-22 | +0.02 % vs 2026-12-21 | 0.34 % (250 trading days) | +0.1 |
| Euro in dollars | 1.0707 on 2026-12-22 | +0.24 % vs 2026-12-21 | 0.37 % (250 trading days) | +0.7 |
| Dollar in yen | 161.69 on 2026-12-22 | +0.00 % vs 2026-12-21 | 0.47 % (250 trading days) | +0.0 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,614 on 2026-12-22 | -0.61 % vs 2026-12-21 | 1.85 % (250 trading days) | -0.3 |
| Brent oil (front-month future, USD/bbl) | 90.91 on 2026-12-22 | +0.33 % vs 2026-12-21 | 3.63 % (250 trading days) | +0.1 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 44,753 on 2026-12-22 (UTC day) | -0.51 % vs 2026-12-21 | 2.56 % (365 days) | -0.2 |
| Ether (USD) | 1,459 on 2026-12-22 (UTC day) | -1.77 % vs 2026-12-21 | 3.23 % (365 days) | -0.5 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.86 on 2026-12-21 BEHIND | +5.00 bp vs 2026-12-18 | 5.13 bp (250 trading days) | +1.0 |
| US 10-year yield (%) | 5.02 on 2026-12-21 BEHIND | +4.00 bp vs 2026-12-18 | 4.70 bp (250 trading days) | +0.9 |
| German 10-year Bund yield (%) | 3.28 on 2026-12-22 | +3.00 bp vs 2026-12-21 | 3.95 bp (250 trading days) | +0.8 |
| US 10-year breakeven inflation (%) | 2.16 on 2026-12-22 | +1.00 bp vs 2026-12-21 | 2.09 bp (250 trading days) | +0.5 |
| US investment-grade credit spread (%) | 0.96 on 2026-12-21 BEHIND | -1.00 bp vs 2026-12-18 | 1.22 bp (250 trading days) | -0.8 |
| US high-yield credit spread (%) | 3.57 on 2026-12-21 BEHIND | -8.00 bp vs 2026-12-18 | 6.07 bp (250 trading days) | -1.3 |
| VIX | 17.00 on 2026-12-21 BEHIND | -0.39 pts vs 2026-12-18 | 1.96 pts (250 trading days) | -0.2 |
| Broad dollar index (Fed) | 125.88 on 2026-12-18 BEHIND | +0.08 % vs 2026-12-17 | 0.27 % (250 trading days) | +0.3 |

### CFTC positioning (futures, positions as of Tuesday 2026-12-16, change vs 2026-12-14; check the real release date on cftc.gov)
| Contract | Group | Net (long minus short) | Change in a week | Open interest |
|---|---|---|---|---|
| BITCOIN_CME | asset_managers | +2,937 | +713 | 20,669 |
| BITCOIN_CME | leveraged_funds | -2,942 | -253 | 20,669 |
| EURO_FX | asset_managers | +241,819 | -4,228 | 846,693 |
| EURO_FX | leveraged_funds | -79,224 | -2,786 | 846,693 |
| GOLD | managed_money | +106,910 | -719 | 365,321 |
| JAPANESE_YEN | asset_managers | -32,872 | +3,754 | 373,225 |
| JAPANESE_YEN | leveraged_funds | -27,749 | -6,865 | 373,225 |
| SP500_EMINI | asset_managers | +890,877 | -8,998 | 2,648,405 |
| SP500_EMINI | leveraged_funds | -176,284 | -17,907 | 2,648,405 |
| UST_10Y_NOTE | asset_managers | +3,194,654 | +9,118 | 6,315,217 |
| UST_10Y_NOTE | leveraged_funds | -2,539,222 | +43,845 | 6,315,217 |
| WTI_CRUDE | managed_money | -645 | +7,030 | 1,832,155 |

Source files: market-news-lab data/prices.csv (Yahoo/Stooq closes), data/macro.csv (FRED, Bundesbank), data/cot.csv (CFTC Commitments of Traders). Check the News Lab commit time: a run before the US close is a snapshot.
