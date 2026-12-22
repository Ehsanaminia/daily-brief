# F002 notes (Tue 22 Dec 2026)

Nightly Flow writer, run started 03:15 Berlin. Headline window: from F001's cutoff (Mon 21 Dec 03:45 Berlin) to Tue 22 Dec about 03:20 Berlin (cutoff used).

## Data
- market-news-lab main at 21ebd2a (2026-12-22 02:16:45 UTC, 03:16 Berlin). The scheduled run had not fired, so the writer started the "Daily prices" workflow by hand. After the US close (21:00 UTC Mon), so US rows of 21 Dec are closes.
- FRED series are fresh again (2y, 10y, VIX, IG/HY spreads, broad dollar to Fri 18 Dec; breakeven to 21 Dec). F001's gap is closed.
- GAPS: no 21 Dec row for SX5E, DAX, EEM. DAX spoken from AP; EEM left out. (Euro Stoxx 50 +0.65 % to 6,160.26, ad-hoc-news, not spoken.)
- 22 Dec rows (N225, HSI, FX, crypto) are intraday: not used. Sunday 20 Dec rows for BRENT, DXY, GOLD are Sunday-evening futures ticks: day changes are computed against Fri 18 Dec, not against 20 Dec as flow_data.py does.
- BRENT 20 and 21 Dec rows (both 88.30) are the March contract and unchanged ticks, 18 Dec (90.02) is February: not used. Spoken from Reuters: February Brent settled 90.61, +0.66 % (90.02 on Friday agrees with our row).
- BTC/ETH 21 Dec rows are identical to the 04:46 UTC snapshot of 21 Dec (45,619.52), so not a finished day: not used. Bitcoin from Bloomberg (44,942.97, published 23:06).
- EURUSD: 18 Dec 1.0731, 21 Dec 1.0681, weekend tick 1.0669: series timing unclear, not spoken.

| Spoken | Data | Source |
|---|---|---|
| S&P 500 about two thirds of a percent, to about 7,350, a bit less than normal | 7,301.33 -> 7,349.16, +0.66 %, size +0.7 | prices.csv SPX (AP 7,349.16) |
| Nasdaq 100 about a quarter percent, very quiet | 27,826.76 -> 27,897.92, +0.26 %, size +0.2 | prices.csv NDX |
| Nikkei almost 1.5 %, Hang Seng almost 1 %, normal | +1.44 % size +0.7; +0.88 % size +0.8 | prices.csv N225, HSI |
| DAX +1.3 % | 1.3 % | AP |
| US 10y about +3 bp, 4.98 -> 5.01 | 4.979 -> 5.010 = +3.1 bp | prices.csv US10Y, AP |
| Bund +2 bp to 3.25 % | 3.23 -> 3.25 | macro.csv BUND10Y |
| Gold down a bit more than 1 %, about 3,630, normal | 3,677.9 (18 Dec) -> 3,630.5 = -1.29 %, size -0.7 | prices.csv GOLD |
| Dollar index almost unchanged | 106.29 (18 Dec) -> 106.25 = -0.03 % | prices.csv DXY |
| VIX about 17 Fri 18 Dec, from about 26 on 10 Dec | 17.39; 26.23 | macro.csv VIX |
| HY spread about 3.65 points Fri, from about 3.9 on 15 Dec | 3.65; 3.91 | macro.csv HY_OAS |
| Managed money WTI, 16 Dec: about 143k long, 144k short, net almost zero; net long about 80k end of Sept | 142,987 / 143,632 / -645; 29 Sep +79,592 | cot.csv WTI_CRUDE |

## Headlines
1. **House passes chip bill.** AP (Kevin Freking) via PBS, 21 Dec 2026 6:05 PM EST: https://www.pbs.org/newshour/politics/watch-house-passes-bill-to-limit-ai-chip-exports-in-wake-of-nvidia-hearings-following-the-senate : 331-0; goes to Trump for signature; location verification; Blackwell sales to China banned. ABC News (John Parkinson, Nicholas Kerr), 21 Dec 5:26 PM: https://abcnews.com/Politics/house-vote-senate-passed-chip-export-control-package/story?id=139093252 . Counter-view, Bloomberg markets wrap via swissinfo, 21 Dec 23:06: https://www.swissinfo.ch/eng/asian-tech-stocks-may-decline-as-ai-rally-wavers:-markets-wrap/92581178 : legislation "largely codifies" existing AI chip export controls. All vote reports read were published after 21:00 UTC.
2. **Ships hit, oil.** Newsquawk, 21 Dec 12:04 UTC (UKMTO: tanker hit by unknown projectile 8 NM north of Sohar, 09:55 GMT): https://www.newsquawk.com/headlines/ukmto-says-a-tanker-was-hit-by-an-unknown-projectile-8nm-north-of-sohar-oman-at-0955-gmt-on-21st-december . Gulf News live blog, updated 21 Dec 09:21 (UKMTO: tanker and bulk carrier hit Sunday in Hormuz, fires, no casualties): https://gulfnews.com/uae/middle-east-war-houthis-attack-saudi-port-as-two-ships-hit-in-strait-of-hormuz-1.500790905 . Reuters (Nasralla, Hampton), 21 Dec 20:25 UTC: https://lufkindailynews.com/news_reuters/business/oil-settles-higher-as-middle-east-attacks-outweigh-concerns-about-oversupply/article_15cd66c5-a88e-508e-90b7-2c8293a4df33.html : Brent Feb 90.61 (+0.66 %); tanker attacks and Houthi attacks on Saudi oil and gas facilities up; oversupply forecasts down.
3. **US 10-year above 5 %.** AP (Stan Choe) via BNN Bloomberg, 21 Dec, updated 4:24 PM EST: https://www.bnnbloomberg.ca/markets/2026/12/21/us-stocks-roll-to-another-gain-and-wall-streets-longest-winning-streak-since-october/ : 5.01 % from 4.98 % late Friday; DAX +1.3 %. Newsquawk US market wrap, 21 Dec 21:48 UTC: https://newsquawk.com/headlines/us-market-wrap---stocks-and-yields-climb-in-quiet-holiday-trade-as-attention-turns-to-pce : 10y 5.014 %; reasons: risk-on equities, more hike bets, higher energy prices.
Not used: RBA minutes (22 Dec), Anthropic joining the Nasdaq 100, China's response.

## Mechanisms (textbook, said as "usually")
Fewer customers -> lower expected cash flows -> lower share value (Damodaran, Investment Valuation). Supply risk -> higher prompt oil price -> inflation -> policy rate expectations -> yields; higher discount rate hits long-dated profits most (CFA L1 Economics, Equity, Fixed Income). Price and yield move opposite: SEC investor bulletin https://www.investor.gov/news-alerts/investor-bulletins/interest-rate-risk-when-interest-rates-go-prices-fixed-rate-bonds-fal .

## Flow data
- CFTC: positions Wed 16 Dec, released Fri 18 Dec (twice-weekly schedule). https://cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm . Next: Wed 23 Dec 21:30 Berlin. Managed money = CTAs, CPOs, hedge funds (CFTC Disaggregated explanatory notes).
- ICI: newest release 16 Dec, week to 9 Dec, total -11,153 m USD: https://www.ici.org/research/stats/combined_flows

## Calendar
- Conference Board consumer confidence Tue 22 Dec 10:00 ET = 16:00 Berlin; November 103.3: https://conference-board.org/topics/consumer-confidence/ . Forecasts (confidence 101.5; PCE 3.7 % y/y after 3.8 %) Oninvest citing Barron's, 21 Dec: https://en.oninvest.com/article/u-s-inflation-and-anthropic-s-debut-on-the-nasdaq-100-what-investors-can-expect-this-week . PCE 3.7 % also Plus500 citing a Bloomberg survey.
- BEA PCE and GDP Wed 23 Dec 14:30; holidays: CALENDAR.csv (all confirmed yes in F001).
- No Call it (next: Thu 7 Jan). No result due (CALLS.md empty).

## Desk Talk
"Thin trading": low volume, so single orders move prices more (liquidity, CFA L1 market organization). Bloomberg wrap above: S&P 500 volume about 20 % below its 30-day average; thin holiday trading could amplify swings. No repeat in DESK_TALK.md.

## The Flow numbers, as of 2026-12-21 (build/flow_data.py, News Lab data, run 2026-12-22 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,349 on 2026-12-21 | +0.66 % vs 2026-12-18 | 1.00 % (250 trading days) | +0.7 |
| Nasdaq 100 | 27,898 on 2026-12-21 | +0.26 % vs 2026-12-18 | 1.52 % (250 trading days) | +0.2 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,121 on 2026-12-18 BEHIND | +1.15 % vs 2026-12-17 | 1.05 % (250 trading days) | +1.1 |
| DAX | 25,465 on 2026-12-18 BEHIND | +1.15 % vs 2026-12-17 | 1.07 % (250 trading days) | +1.1 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 61,353 on 2026-12-21 | +1.44 % vs 2026-12-18 | 1.92 % (250 trading days) | +0.7 |
| Hang Seng | 22,201 on 2026-12-21 | +0.88 % vs 2026-12-18 | 1.17 % (250 trading days) | +0.8 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 57.05 on 2026-12-18 BEHIND | -0.83 % vs 2026-12-17 | 1.84 % (250 trading days) | -0.5 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 106.25 on 2026-12-21 | -0.06 % vs 2026-12-20 | 0.34 % (250 trading days) | -0.2 |
| Euro in dollars | 1.0681 on 2026-12-21 | +0.11 % vs 2026-12-19 | 0.37 % (250 trading days) | +0.3 |
| Dollar in yen | 161.69 on 2026-12-21 | +0.12 % vs 2026-12-18 | 0.47 % (250 trading days) | +0.3 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,630 on 2026-12-21 | -1.30 % vs 2026-12-20 | 1.85 % (250 trading days) | -0.7 |
| Brent oil (front-month future, USD/bbl) | 88.30 on 2026-12-21 | +0.00 % vs 2026-12-20 | 3.63 % (250 trading days) | +0.0 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 45,620 on 2026-12-21 (UTC day) | -1.70 % vs 2026-12-20 | 2.56 % (365 days) | -0.7 |
| Ether (USD) | 1,507 on 2026-12-21 (UTC day) | -2.15 % vs 2026-12-20 | 3.23 % (365 days) | -0.7 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.81 on 2026-12-18 BEHIND | +0.00 bp vs 2026-12-17 | 5.13 bp (250 trading days) | +0.0 |
| US 10-year yield (%) | 4.98 on 2026-12-18 BEHIND | -1.00 bp vs 2026-12-17 | 4.71 bp (250 trading days) | -0.2 |
| German 10-year Bund yield (%) | 3.25 on 2026-12-21 | +2.00 bp vs 2026-12-18 | 3.95 bp (250 trading days) | +0.5 |
| US 10-year breakeven inflation (%) | 2.15 on 2026-12-21 | +1.00 bp vs 2026-12-18 | 2.09 bp (250 trading days) | +0.5 |
| US investment-grade credit spread (%) | 0.97 on 2026-12-18 BEHIND | -2.00 bp vs 2026-12-17 | 1.22 bp (250 trading days) | -1.6 |
| US high-yield credit spread (%) | 3.65 on 2026-12-18 BEHIND | -6.00 bp vs 2026-12-17 | 6.06 bp (250 trading days) | -1.0 |
| VIX | 17.39 on 2026-12-18 BEHIND | -2.99 pts vs 2026-12-17 | 1.95 pts (250 trading days) | -1.5 |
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
