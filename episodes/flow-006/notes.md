# F006 notes (Wed 30 Dec 2026)

Nightly Flow writer, run started 03:15 Berlin. Headline window: from F005's cutoff (Tue 29 Dec about 03:20 Berlin) to Wed 30 Dec about 03:20 Berlin (cutoff used).

## Data
- market-news-lab main at 7abe2e1 (Wed 30 Dec 02:16 UTC, started by hand; the night run had not fired). After the US close: S&P, gold, DXY, US10Y (Yahoo ^TNX) rows for 29 Dec usable; Bund 29 Dec usable.
- NOT used: N225 and HSI 29 Dec (snapshots of the 06:30 UTC run: 60,663 and 22,617, real closes 60,755.81 and 22,496.09); Brent 29 Dec 86.32 (contract switch, not a -4.25 % day); BTC 29 Dec (06:30 UTC snapshot); all 30 Dec rows (intraday); EURUSD 29 Dec (snapshot). No 29 Dec rows for SX5E, DAX, EEM.

| Spoken | Data | Source |
|---|---|---|
| S&P 500 about -0.3 %, about 7,390, about a third of a normal day | 7,393.40, -0.34 %, sd 1.00 % | prices.csv; Yahoo index table (link 1) |
| Chip index almost -2 % | SOX -1.9 % | TheStreet Pro (link 2) |
| DAX, Euro Stoxx 50 about +0.1 % | 26,494 and 6,297, both +0.1 % | Dow Jones Newswires on finanzen.ch (link 3) |
| Nikkei about +1.3 % | 60,755.81 vs 59,947.27 = +1.349 % | ad-hoc-news (link 4); Armenpress (link 5) |
| Hang Seng +0.5 % | 22,496.09, +0.50 % | ad-hoc-news (link 6); Armenpress |
| EEM -0.6 % on Mon 28 Dec | 56.77, -0.60 % | prices.csv |
| Bund almost 3.4 %, +4 hundredths, normal move | 3.33 -> 3.37, sd 3.95 bp | macro.csv BUND10Y |
| US 10y about 5.06 from about 5.04 | 5.036 -> 5.064 (AP: 5.03 -> 5.06) | prices.csv US10Y; AP |
| Gold a bit more than -1 %, second day, about 3,560 | 3,557.80, -1.26 %; Mon -1.2 % | prices.csv |
| Dollar index about +1/3 % | 106.77, +0.35 % | prices.csv |
| Dollar near 22-month high; Brent -0.9 % at 88.57 (early Wed) | same | Reuters via AOL, 30 Dec 01:33 UTC (link 7) |
| Bitcoin about 48,000 | 47,890 | investingLive 29 Dec 21:11 UTC (link 8); Yahoo 48,178 |
| VIX about 15.5 | 15.55 | Yahoo Finance (link 9) |
| HY spread about 3.5, Mon 28 Dec, almost unchanged | 3.53 -> 3.52 | macro.csv HY_OAS |
| Managed money, gold: about 129k buys, 24k sells, net long about 106k, more than 5 to 1, almost unchanged vs 5 days before | 21 Dec 129,294 / 23,643 / +105,651; 16 Dec 131,231 / 24,321 / +106,910 | cot.csv GOLD |

1. https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-213323473.html
2. https://pro.thestreet.com/stock-market-today/2026-12-29#update-wp:43777
3. https://www.finanzen.ch/nachrichten/aktien/maerkte-europa-gut-behauptet-weihnachtsrally-verliert-an-schwung-1036855752
4. https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-closes-1-35-prozent-higher-at-60-755-81-on-chip-rebound/70708917
5. https://armenpress.am/en/article/1269563
6. https://www.ad-hoc-news.de/boerse/news/marktberichte/hang-seng-closes-0-50-prozent-higher-as-tech-stocks-rebound/70708930
7. https://www.aol.com/articles/asia-shares-stumble-dollar-steady-013048000.html (same: https://wncy.com/2026/12/29/asia-shares-stumble-dollar-steady-ahead-of-fed-minutes/ )
8. https://investinglive.com/news/investinglive-americas-fx-news-wrap-29-dec-it-s-a-wrap-us-stocks-slip-as-the-10-year-yield-extends-above-5-gold-and-bitcoin-tumble/
9. https://finance.yahoo.com/markets/live/stock-market-today-tuesday-december-29-dow-sp-500-nasdaq-123917494.html

AP closing bell (Veiga), 29 Dec 4:21 PM: https://www.rockfmtriangle.com/2026/12/29/the-closing-bellstocks-close-lower-on-wall-street-as-another-pullback-in-big-tech-shares-weighs-on-market/

## Headlines
1. **Google / Gemini code.** Official: Alphabet 8-K, Item 1.05, signed 29 Dec: https://www.stocktitan.net/sec-filings/GOOG/8-k-alphabet-inc-reports-material-event-8156e929be1a.html (24 and 25 Dec; code of Gemini 4 Hydrogen and Carbon; vulnerability involving an employee credential; no sign of access to customer, user or training data; operations normal; weights not mentioned). Reuters (Satter, Vicens), 29 Dec, updated 18:51 UTC: https://www.aol.com/articles/google-says-attacker-stole-code-142131000.html (first disclosed theft of AI technology from a major Silicon Valley firm; Guerrero-Saade of SentinelOne: inference software "not all that worrying", model weights "a different level of concern altogether"). Alphabet -1.6 %, Okta +4.5 %: AP closing bell. TheStreet (link 2): Alphabet and semiconductors did most of the damage. Bloomberg's line on possible US curbs on AI developers: one source only, not used.
2. **7-year auction and yields.** TheStreet Pro 3:27 PM ET (link 2): 44 bn, 4.985 %, tail 1.5 bp vs 4.970 % when-issued, largest since Dec 2023; bid-to-cover 2.30, lowest since Dec 2021; Monday's 2- and 5-year auctions both tailed. Wallstreetcn on Longbridge, 29 Dec 22:33 UTC: https://longbridge.com/en/news/310008294 (same; 2.296, last month 2.430). Yield 5.06 from 5.03, briefly 5.10, highest in nearly four weeks: AP. Reasons (Monday's auctions at higher yields than expected; 7-year sale and Fed minutes ahead): Quartz citing CNBC, 29 Dec 13:40 UTC: https://qz.com/treasury-yields-rise-7-year-auction-fed-minutes-122926
3. **Tankers and oil.** Reuters (Ramadan, Abdallah), 29 Dec: https://duke.fm/2026/12/29/tanker-attacked-off-iraq-another-in-hormuz-ukmto-says/ . Settlement: Brent 89.37, -0.87 %, up more than 1 % earlier; API +8.5 m barrels vs Reuters poll about -0.5 m; EIA due Wednesday: AsiaOne, 30 Dec: https://www.asiaone.com/money/oil-prices-dip-despite-gulf-tanker-attacks ; The Nation: https://www.nationthailand.com/news/world/40075221 . AP quotes the next contract (87.15, -1 %). Forbes Middle East blames the stronger dollar, but only its summary could be read: not used as a cause.

## Mechanisms (textbook, said as "usually")
Copied advantage -> lower expected profits -> lower share price (CFA L1 Equity). Weak auction demand -> higher yield, lower price of existing bonds (CFA L1 Fixed Income; Fabozzi). Gold pays no interest: higher yields raise the cost of holding it (CFA L1 Alternatives; FXEmpire 29 Dec). Supply fear -> oil risk premium; oil -> inflation. Single-price auction: lowest yields accepted first, everyone gets the highest accepted yield (US Treasury). Bakery, painters, potatoes, taxi pictures are invented.

## Calendar
- CALENDAR.csv, all "yes": Xetra closes 14:00 on 30 Dec; FOMC minutes 20:00 (federalreserve.gov December calendar re-read: Dec 30, 2:00 p.m. ET); CFTC 21:30 (positions Mon 28 Dec); China PMI Thu 02:30; Xetra closed 31 Dec; both closed 1 Jan.
- Fed raised rates in December: AP. January hike odds 82 % (CME FedWatch): Yahoo (link 9); FXEmpire 85 %; Bloomberg nearly 90 %.
- EIA oil storage: due Wednesday per AsiaOne; time not confirmed, so none spoken.
- No Call it (next: Thu 7 Jan). No CALLS.md result due.
- ICI: newest long-term fund flows still the week to 16 Dec (ici.org pages read 30 Dec), already told in F004.

## Desk Talk
"The auction tailed": TheStreet 29 Dec. Meaning: high yield above the when-issued yield just before the deadline. No repeat in DESK_TALK.md.

## The Flow numbers, as of 2026-12-29 (build/flow_data.py, News Lab data, run 2026-12-30 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,393 on 2026-12-29 | -0.34 % vs 2026-12-28 | 1.00 % (250 trading days) | -0.3 |
| Nasdaq 100 | 27,756 on 2026-12-29 | -0.60 % vs 2026-12-28 | 1.53 % (250 trading days) | -0.4 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,291 on 2026-12-28 BEHIND | +0.53 % vs 2026-12-24 | 1.05 % (250 trading days) | +0.5 |
| DAX | 26,455 on 2026-12-28 BEHIND | +0.57 % vs 2026-12-23 | 1.08 % (250 trading days) | +0.5 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 60,663 on 2026-12-29 | +1.19 % vs 2026-12-28 | 1.92 % (250 trading days) | +0.6 |
| Hang Seng | 22,617 on 2026-12-29 | +1.04 % vs 2026-12-28 | 1.17 % (250 trading days) | +0.9 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 56.77 on 2026-12-28 BEHIND | -0.60 % vs 2026-12-24 | 1.85 % (250 trading days) | -0.3 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 106.77 on 2026-12-29 | +0.35 % vs 2026-12-28 | 0.34 % (250 trading days) | +1.0 |
| Euro in dollars | 1.0676 on 2026-12-29 | -0.21 % vs 2026-12-28 | 0.37 % (250 trading days) | -0.6 |
| Dollar in yen | 162.58 on 2026-12-29 | +0.42 % vs 2026-12-28 | 0.46 % (250 trading days) | +0.9 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,558 on 2026-12-29 | -1.26 % vs 2026-12-28 | 1.83 % (250 trading days) | -0.7 |
| Brent oil (front-month future, USD/bbl) | 86.32 on 2026-12-29 | -4.25 % vs 2026-12-28 | 3.63 % (250 trading days) | -1.2 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 48,935 on 2026-12-29 (UTC day) | -0.06 % vs 2026-12-28 | 2.60 % (365 days) | -0.0 |
| Ether (USD) | 1,573 on 2026-12-29 (UTC day) | +0.00 % vs 2026-12-28 | 3.24 % (365 days) | +0.0 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.85 on 2026-12-28 BEHIND | +0.00 bp vs 2026-12-24 | 5.12 bp (250 trading days) | +0.0 |
| US 10-year yield (%) | 5.04 on 2026-12-28 BEHIND | +0.00 bp vs 2026-12-24 | 4.70 bp (250 trading days) | +0.0 |
| German 10-year Bund yield (%) | 3.37 on 2026-12-29 | +4.00 bp vs 2026-12-28 | 3.95 bp (250 trading days) | +1.0 |
| US 10-year breakeven inflation (%) | 2.18 on 2026-12-29 | +1.00 bp vs 2026-12-28 | 2.09 bp (250 trading days) | +0.5 |
| US investment-grade credit spread (%) | 0.96 on 2026-12-28 BEHIND | +0.00 bp vs 2026-12-24 | 1.23 bp (250 trading days) | +0.0 |
| US high-yield credit spread (%) | 3.52 on 2026-12-28 BEHIND | -1.00 bp vs 2026-12-24 | 6.09 bp (250 trading days) | -0.2 |
| VIX | 15.43 on 2026-12-28 BEHIND | +0.61 pts vs 2026-12-24 | 1.96 pts (250 trading days) | +0.3 |
| Broad dollar index (Fed) | 125.37 on 2026-12-24 BEHIND | -0.27 % vs 2026-12-23 | 0.27 % (250 trading days) | -1.0 |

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
