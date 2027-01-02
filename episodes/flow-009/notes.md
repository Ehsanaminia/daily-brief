# F009 notes (Sat 2 Jan 2027)

Nightly Flow writer. Run started 03:15 Berlin. Headline window: from F008's cutoff (Fri 1 Jan about 03:20 Berlin) to Sat 2 Jan about 03:20 Berlin.
Pages were read with a fetch tool that returns extracts. Pages that could not be opened (CNN, NBC, Baltimore Sun, Daily News Egypt) are not used as sources.

## Data
- market-news-lab main at f752dcc (run started by hand, 2 Jan 02:16 UTC = 03:16 Berlin). Markets closed Fri 1 Jan: last closes are Thu 31 Dec.
- NOT used: 1 Jan EURUSD and USDJPY rows (holiday ticks); BTC 1 Jan row (49,099, unchanged since the 06:57 Berlin snapshot). BTC 2 Jan row is spoken only as a snapshot with its time. BTC 31 Dec row was revised (51,207 -> 49,323); F008 had used TheStreet (about 49,000), fine.
- flow_data.py takes 30 Dec as its as-of date (DAX and N225 have no 31 Dec row), so the 31 Dec closes below come straight from prices.csv.

| Spoken | Data | Source |
|---|---|---|
| Brent about 90 (31 Dec) | 90.33 | prices.csv BRENT; Reuters (F008 notes) |
| Gold about 3,600 | 3,596.70 (revised from 3,588.90, F008 said about 3,590) | prices.csv GOLD |
| S&P 500 about 7,270 | 7,265.61, -0.90 % | prices.csv SPX |
| US 10y 5.2 % | 5.200 | prices.csv US10Y |
| DXY a little above 107 | 107.44 | prices.csv DXY |
| EEM almost unchanged Thu 31 Dec | 56.42, +0.09 % | prices.csv EEM |
| HY spread about 3.6 points, Wed 30 Dec, newest | 3.56 | macro.csv HY_OAS |
| Bitcoin about 47,200 a little after 03:00 | 47,194.69, commit 02:16 UTC | prices.csv BTC 2027-01-02 |
| Euro lost a little on Thursday | 1.0597, -0.30 % | prices.csv EURUSD |
| Asset managers net long euro about 239,000; a week earlier about 8,000 more; buys hardly changed, sells added | 28 Dec: 487,188 long, 248,216 short, net 238,972; 21 Dec: 487,506 / 240,383 / 247,123 (net -8,151; long -318; short +7,833) | cot.csv EURO_FX asset_managers |
| Dollar ended the year very strong | 2026: +9.3 %; highest since Feb 2025 | F008 notes (prices.csv; TheStreet) |
| Money market funds about 8.1 trillion on 30 Dec, about +7 billion | 8,088.49 bn, +7.47 bn, released 31 Dec | https://www.ici.org/research/stats/mmf |

## Headlines
1. **Strikes on Iran.**
   - AP (CAIRO), updated 1 Jan 15:31 PST (00:31 Berlin): https://www.kcra.com/article/iranian-state-media-reports-explosions-in-tehran-and-mashhad-as-us-iran-tensions-ratchet-up/74828073 (Trump: new joint strikes; Iranian state media explosions incl. Tehran; about a fifth of world's traded oil and gas passed Hormuz before the war; US naval blockade).
   - Al-Monitor, 1 Jan: https://www.al-monitor.com/originals/2027/01/us-israel-launch-new-strikes-against-iran-explosions-heard-nationwide (start about 17:00 ET Friday = 23:00 Berlin; Iran fired missiles at Israel; no direct hits or injuries immediately reported).
   - Bloomberg via The Spokesman-Review, updated 1 Jan 17:43 PT (02:43 Berlin): https://www.spokesman.com/stories/2027/jan/01/us-launches-missile-and-drone-strikes-in-iran-trum/ (too early to say one-time or longer; Trump's energy warning; casualties unclear; oil fell by more than a quarter from its April peak).
   - AFP via Arab News, 2 Jan 02:00 Berlin: https://arabnews.com/middle-east/eisenkot-says-iran-strikes-target-nuclear-capacity-seek-long-term-change-3018536 (Israel's prime minister Eisenkot: may be a prolonged effort); also Iran International liveblog 01:06 GMT.
   - Brent rose sharply on Thursday in anticipation of the strikes: Bloomberg (above).
   - IntelliNews, 2 Jan 01:31 CET: https://www.intellinews.com/iran-expected-to-target-gulf-oil-facilities-after-us-strikes/ (US intelligence expects attacks on Gulf oil sites, not officially confirmed; none verified so far).
   - Forecasts before the strikes: The National (Abu Dhabi), 1 Jan 07:17 UTC: https://www.thenationalnews.com/business/energy/2027/01/01/brent-posts-biggest-annual-gain-in-five-years-as-iran-looms-over-2027/ (Goldman about 78 by December; IEA surplus about 2.5 m barrels a day; EIA average 85; Barclays raised to 88; blockade stopped Iran's crude exports).
   - Left out: who was targeted, unconfirmed reports on Iran's leadership.
2. **Bitcoin.** Bitcoin Magazine, 1 Jan 20:56 ET (02:56 Berlin): https://bitcoinmagazine.com/markets/bitcoin-price-falls-below-47000-iran (about 49,600 Friday morning, 48,800 at 16:00 ET, near 47,100 at writing; ties the drop to the strikes). BeInCrypto via Yahoo Finance, 1 Jan 15:36 PST: https://finance.yahoo.com/markets/crypto/articles/us-israel-strikes-iran-wipe-233623931.html (79 of the top 100 coins up at 07:00 ET = 13:00 Berlin, 11 up at 18:00 ET = midnight; same link to the strikes). 47,100 / 49,600 = -5.0 %.
3. **South Korea exports.** Korea Herald (Yonhap), 1 Jan 11:46 KST (03:46 Berlin): https://www.koreaherald.com/article/10985947 (trade ministry; 141.3 bn, +103.3 %, record; chips 74.45 bn, +258 % = 3.6 times; 52.7 % of exports; ministry warns of protectionism, supply chains, geopolitics; wants less dependence on a few products). Same ministry release reported independently by N Globe: https://nglobenews.com/en/article/south-korea-exports-record-141-billion-december-chips-258-percent-2026-full-year-1-19-trillion-2027-01-01 (AI infrastructure demand). Preliminary figures.

Chip law: China's "resolute countermeasures" warning (24 Dec) and advisers expecting small steps: https://world.storm.mg/articles/1196227 . No announced answer found up to the cutoff.

## Mechanisms (textbook, said as "usually")
Supply risk -> dearer oil -> higher inflation -> tighter policy, lower bond prices (CFA L1 Commodities, Economics, Fixed Income). World price: a shortage in one place lifts the price everywhere. Bakeries, flea market, cinema door, truck, kitchen table, umbrella and lift pictures are invented.

## Calendar
- Crude futures reopen Sunday 18:00 ET = Monday 00:00 Berlin (CME); Brent Sunday 23:00 London, the same time: https://www.ebc.com/forex/when-does-futures-market-open . Some small contracts and crypto venues trade at weekends, so the script says "the big American oil market".
- Tokyo opens Mon 4 Jan (not a holiday): https://www.jpx.co.jp/english/corporate/about-jpx/calendar/index.html
- CFTC Mon 4 Jan 15:30 ET, positions of Wed 30 Dec (Friday-report rule): https://cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm . Oil jumped Thu 31 Dec.
- German flash CPI Tue 5 Jan 14:00 (dpa-AFX calendar): https://aktiencheck.de/artikel/inflation-dezember-2026-tankrabatt-ende-destatis-5-januar-dax ("is expected to": destatis.de not opened). ISM and JOLTS 16:00: CALENDAR.csv. Euro area flash Wed 6 Jan 11:00: F008 notes.
- US jobs Fri 8 Jan: consensus 67,000, unemployment 4.1 %, November -6,000, Reuters (LSEG poll), 2 Jan 05:37 PKT: https://www.brecorder.com/news/40456397/wall-street-week-ahead-jobs-data-could-provide-early-2027-jolt-for-us-stocks . Call it is due Thu 7 Jan; none today, no CALLS.md result due.

## Desk Talk
"It gapped": Deutsche Boerse glossary https://www.deutsche-boerse.com/dbg-en/about-us/contact/glossary/glossary-article/Gap-244506 (price move that does not overlap the previous range; often after trading interruptions); forex.com https://www.forex.com/en-ca/glossary/gap-gapping/ . Not in DESK_TALK.md. CIO check two: Thu 31 Dec S&P -0.90 %, US 10y +14.4 bp, Brent +7.1 % (F008 notes).

## The Flow numbers, as of 2026-12-30 (build/flow_data.py, News Lab data, run 2027-01-02 UTC)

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
| Dollar index (DXY) | 107.00 on 2026-12-30 | +0.18 % vs 2026-12-29 | 0.34 % (250 trading days) | +0.5 |
| Euro in dollars | 1.0629 on 2026-12-30 | -0.44 % vs 2026-12-29 | 0.37 % (250 trading days) | -1.2 |
| Dollar in yen | 162.74 on 2026-12-30 | +0.09 % vs 2026-12-29 | 0.46 % (250 trading days) | +0.2 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,534 on 2026-12-30 | -0.86 % vs 2026-12-29 | 1.83 % (250 trading days) | -0.5 |
| Brent oil (front-month future, USD/bbl) | 87.03 on 2026-12-30 | -2.62 % vs 2026-12-29 | 3.64 % (250 trading days) | -0.7 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 49,938 on 2026-12-30 (UTC day) | +3.97 % vs 2026-12-29 | 2.60 % (365 days) | +1.5 |
| Ether (USD) | 1,595 on 2026-12-30 (UTC day) | +3.80 % vs 2026-12-29 | 3.24 % (365 days) | +1.2 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.83 on 2026-12-30 | -2.00 bp vs 2026-12-29 | 5.12 bp (250 trading days) | -0.4 |
| US 10-year yield (%) | 5.06 on 2026-12-30 | -1.00 bp vs 2026-12-29 | 4.70 bp (250 trading days) | -0.2 |
| German 10-year Bund yield (%) | 3.35 on 2026-12-30 | -2.00 bp vs 2026-12-29 | 3.95 bp (250 trading days) | -0.5 |
| US 10-year breakeven inflation (%) | 2.16 on 2026-12-30 | -2.00 bp vs 2026-12-29 | 2.09 bp (250 trading days) | -1.0 |
| US investment-grade credit spread (%) | 0.96 on 2026-12-30 | +0.00 bp vs 2026-12-29 | 1.22 bp (250 trading days) | +0.0 |
| US high-yield credit spread (%) | 3.56 on 2026-12-30 | +5.00 bp vs 2026-12-29 | 6.09 bp (250 trading days) | +0.8 |
| VIX | 16.82 on 2026-12-30 | +1.27 pts vs 2026-12-29 | 1.96 pts (250 trading days) | +0.6 |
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
