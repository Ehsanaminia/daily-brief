# F001 notes (first live Flow, Mon 21 Dec 2026; replaces the unpublished 5 Dec pilot draft)

Written by the nightly Flow writer, run started 03:15 Berlin. Monday version (FLOW.md): headlines, Friday 18 Dec closes, weekend crypto, Friday's CFTC report in depth, the whole week's calendar.

## Data
- market-news-lab main at 2f5a7f9 2026-12-20T15:53:30+00:00 (re-fetched this run). Friday 18 Dec rows came in commit badac93 at 2026-12-19 01:30 UTC, after the US close (21:00 UTC), so they are closes. 2f5a7f9 (20 Dec 15:53 UTC) added the 18 Dec rows for SX5E, DAX, N225, HSI, EEM and REVISED 18 Dec BRENT (88.23 -> 87.80), GOLD (3,675.1 -> 3,677.9), DXY (106.44 -> 106.29), NDX, BTC, ETH, plus weekend crypto rows. The 20 Dec BTC/ETH rows are a mid-day snapshot (commit 15:53 UTC, before the UTC day ended): NOT used; newest full crypto day = Sat 19 Dec (BTC 47,046.8 +2.94 %, size ~1.15; ETH 1,563.4 +3.21 %, size ~0.99).
- BRENT CONTRACT SWITCH: the 18 Dec row 87.80 is the March (H7) contract. Newsquawk crude wrap, 18 Dec 2026 20:02 UTC: "BRENT (H7) SETTLES USD 0.09 HIGHER AT USD 87.80/BBL" https://www.newsquawk.com/headlines/crude-wrap-wti-g7-settles-usd-022-lower-at-usd-8069bbl . So the -2.07 % and the +3.57 % week mix two contracts: not spoken. Week move spoken from Bloomberg wrap ("more than 6% last week").
- Not used: EURUSD row dated 2026-12-19 (Saturday, weekend FX tick).
- US 10-year yield in the script = prices.csv US10Y (Yahoo ^TNX): 4.883 (11 Dec) -> 4.979 (18 Dec) = +9.6 bp week; 18 Dec change +0.16 % relative = +0.8 bp ("almost unchanged"). FRED DGS10 is BEHIND (3 Dec), not used.
- DATA GAP: macro.csv FRED series (DGS2, DGS10, T10YIE, IG/HY OAS, VIX) end 3 or 4 Dec; broad dollar ends 27 Nov. Not spoken except as a gap.
- DXY +0.23 % on 18 Dec while EURUSD +0.55 % and USDJPY -0.40 %: inconsistent (euro is ~58 % of DXY); likely different closing times of the Yahoo series. Said "oddly edged up ... treat with care"; no number spoken.
- Brent in flow_data.py tables (87.80, -2.07 %, week +3.57 %) mixes two contracts: see BRENT CONTRACT SWITCH above; not spoken.

## The Flow numbers, as of 2026-12-18 (build/flow_data.py, News Lab data, run 2026-12-21 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,301 on 2026-12-18 | +1.46 % vs 2026-12-17 | 0.99 % (250 trading days) | +1.5 |
| Nasdaq 100 | 27,827 on 2026-12-18 | +1.53 % vs 2026-12-17 | 1.52 % (250 trading days) | +1.0 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,121 on 2026-12-18 | +1.15 % vs 2026-12-17 | 1.05 % (250 trading days) | +1.1 |
| DAX | 25,465 on 2026-12-18 | +1.15 % vs 2026-12-17 | 1.07 % (250 trading days) | +1.1 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 60,482 on 2026-12-18 | +1.20 % vs 2026-12-17 | 1.92 % (250 trading days) | +0.6 |
| Hang Seng | 22,007 on 2026-12-18 | +0.61 % vs 2026-12-17 | 1.18 % (250 trading days) | +0.5 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 57.05 on 2026-12-18 | -0.83 % vs 2026-12-17 | 1.84 % (250 trading days) | -0.5 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 106.29 on 2026-12-18 | +0.23 % vs 2026-12-17 | 0.34 % (250 trading days) | +0.7 |
| Euro in dollars | 1.0731 on 2026-12-18 | +0.55 % vs 2026-12-17 | 0.36 % (250 trading days) | +1.5 |
| Dollar in yen | 161.50 on 2026-12-18 | -0.40 % vs 2026-12-17 | 0.47 % (250 trading days) | -0.9 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,678 on 2026-12-18 | -1.52 % vs 2026-12-17 | 1.85 % (250 trading days) | -0.8 |
| Brent oil (front-month future, USD/bbl) | 87.80 on 2026-12-18 | -2.07 % vs 2026-12-17 | 3.63 % (250 trading days) | -0.6 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 46,394 on 2026-12-20 (UTC day) | -1.39 % vs 2026-12-19 | 2.56 % (365 days) | -0.5 |
| Ether (USD) | 1,532 on 2026-12-20 (UTC day) | -2.00 % vs 2026-12-19 | 3.23 % (365 days) | -0.6 |

(Crypto: the 2026-12-20 rows above are a mid-day snapshot, commit 15:53 UTC; not used. Spoken: Sat 19 Dec.)

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.86 on 2026-12-03 BEHIND | +0.00 bp vs 2026-12-02 | 5.08 bp (250 trading days) | +0.0 |
| US 10-year yield (%) | 5.08 on 2026-12-03 BEHIND | +1.00 bp vs 2026-12-02 | 4.63 bp (250 trading days) | +0.2 |
| German 10-year Bund yield (%) | 3.23 on 2026-12-18 | +4.00 bp vs 2026-12-17 | 3.95 bp (250 trading days) | +1.0 |
| US 10-year breakeven inflation (%) | 2.11 on 2026-12-04 BEHIND | -2.00 bp vs 2026-12-03 | 2.05 bp (250 trading days) | -1.0 |
| US investment-grade credit spread (%) | 0.93 on 2026-12-03 BEHIND | -1.00 bp vs 2026-12-02 | 1.16 bp (250 trading days) | -0.9 |
| US high-yield credit spread (%) | 3.48 on 2026-12-03 BEHIND | +0.00 bp vs 2026-12-02 | 5.87 bp (250 trading days) | +0.0 |
| VIX | 18.46 on 2026-12-03 BEHIND | +0.08 pts vs 2026-12-02 | 1.88 pts (250 trading days) | +0.0 |
| Broad dollar index (Fed) | 123.99 on 2026-11-27 BEHIND | -0.09 % vs 2026-11-25 | 0.27 % (250 trading days) | -0.3 |

### CFTC positioning (futures, positions as of Wednesday 2026-12-16 [flow_data.py label says Tuesday; wrong since the twice-weekly schedule], change vs 2026-12-14; check the real release date on cftc.gov)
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

## Week view (flow_data.py --week)
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| S&P 500 | 7,301 on 2026-12-18 | +1.46 % vs 2026-12-17 | 0.99 % (250 trading days) | +1.5 | +3.33 % since 2026-12-11 |
| Nasdaq 100 | 27,827 on 2026-12-18 | +1.53 % vs 2026-12-17 | 1.52 % (250 trading days) | +1.0 | +5.75 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| Euro Stoxx 50 | 6,121 on 2026-12-18 | +1.15 % vs 2026-12-17 | 1.05 % (250 trading days) | +1.1 | +0.74 % since 2026-12-11 |
| DAX | 25,465 on 2026-12-18 | +1.15 % vs 2026-12-17 | 1.07 % (250 trading days) | +1.1 | +0.59 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| Nikkei 225 | 60,482 on 2026-12-18 | +1.20 % vs 2026-12-17 | 1.92 % (250 trading days) | +0.6 | +5.07 % since 2026-12-11 |
| Hang Seng | 22,007 on 2026-12-18 | +0.61 % vs 2026-12-17 | 1.18 % (250 trading days) | +0.5 | -0.99 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 57.05 on 2026-12-18 | -0.83 % vs 2026-12-17 | 1.84 % (250 trading days) | -0.5 | -0.44 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| Dollar index (DXY) | 106.29 on 2026-12-18 | +0.23 % vs 2026-12-17 | 0.34 % (250 trading days) | +0.7 | +0.74 % since 2026-12-11 |
| Euro in dollars | 1.0731 on 2026-12-18 | +0.55 % vs 2026-12-17 | 0.36 % (250 trading days) | +1.5 | -0.29 % since 2026-12-11 |
| Dollar in yen | 161.50 on 2026-12-18 | -0.40 % vs 2026-12-17 | 0.47 % (250 trading days) | -0.9 | -0.04 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,678 on 2026-12-18 | -1.52 % vs 2026-12-17 | 1.85 % (250 trading days) | -0.8 | -1.76 % since 2026-12-11 |
| Brent oil (front-month future, USD/bbl) | 87.80 on 2026-12-18 | -2.07 % vs 2026-12-17 | 3.63 % (250 trading days) | -0.6 | +3.57 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| Bitcoin (USD) | 46,394 on 2026-12-20 (UTC day) | -1.39 % vs 2026-12-19 | 2.56 % (365 days) | -0.5 | -1.14 % since 2026-12-11 |
| Ether (USD) | 1,532 on 2026-12-20 (UTC day) | -2.00 % vs 2026-12-19 | 3.23 % (365 days) | -0.6 | +5.76 % since 2026-12-11 |
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) | Week change |
|---|---|---|---|---|---|
| US 2-year yield (%) | 4.86 on 2026-12-03 BEHIND | +0.00 bp vs 2026-12-02 | 5.08 bp (250 trading days) | +0.0 | n/a (no value after Friday) |
| US 10-year yield (%) | 5.08 on 2026-12-03 BEHIND | +1.00 bp vs 2026-12-02 | 4.63 bp (250 trading days) | +0.2 | n/a (no value after Friday) |
| German 10-year Bund yield (%) | 3.23 on 2026-12-18 | +4.00 bp vs 2026-12-17 | 3.95 bp (250 trading days) | +1.0 | +5.00 bp since 2026-12-11 |
| US 10-year breakeven inflation (%) | 2.11 on 2026-12-04 BEHIND | -2.00 bp vs 2026-12-03 | 2.05 bp (250 trading days) | -1.0 | n/a (no value after Friday) |
| US investment-grade credit spread (%) | 0.93 on 2026-12-03 BEHIND | -1.00 bp vs 2026-12-02 | 1.16 bp (250 trading days) | -0.9 | n/a (no value after Friday) |
| US high-yield credit spread (%) | 3.48 on 2026-12-03 BEHIND | +0.00 bp vs 2026-12-02 | 5.87 bp (250 trading days) | +0.0 | n/a (no value after Friday) |
| VIX | 18.46 on 2026-12-03 BEHIND | +0.08 pts vs 2026-12-02 | 1.88 pts (250 trading days) | +0.0 | n/a (no value after Friday) |
| Broad dollar index (Fed) | 123.99 on 2026-11-27 BEHIND | -0.09 % vs 2026-11-25 | 0.27 % (250 trading days) | -0.3 | n/a (no value after Friday) |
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

## Spoken numbers (all from the tables above unless a source is named)
| Spoken | Data | Source |
|---|---|---|
| S&P 500 about 7,300, up about 1.5 %, ~1.5x normal; week about 3 % | 7,301.33, +1.46 %, size +1.5; week +3.33 % | prices.csv SPX; matches AP/La Nacion 7,301.33 +104.73 (1.5 %) and Xinhua |
| Nasdaq 100 up about 1.5 %, ordinary day; week almost 6 % | +1.53 %, size +1.0; week +5.75 % | prices.csv NDX |
| Euro Stoxx 50 and DAX up a bit more than 1 %, normal; week less than 1 % | +1.15 % both, size +1.1; week +0.74 % / +0.59 % | prices.csv SX5E, DAX |
| Nikkei about 1 %, week about 5 % | +1.20 %, week +5.07 % | prices.csv N225 |
| Hang Seng about half a percent, week down about 1 % | +0.61 %, week -0.99 % | prices.csv HSI |
| EEM fell almost 1 %, normal | -0.83 %, size -0.5 | prices.csv EEM |
| Bund up 4 bp to about 3.2 %, normal | 3.19 -> 3.23, +4 bp, size +1.0 | macro.csv BUND10Y (Bundesbank) |
| US 10y almost unchanged at about 4.98 %, week about +10 bp | 4.979, +0.8 bp; 4.883 -> 4.979 | prices.csv US10Y |
| Euro up about half a percent to about \$1.07, 1.5x normal, about as big as S&P by size | 1.0731, +0.55 %, size +1.53 vs S&P +1.47 | prices.csv EURUSD |
| Dollar slipped vs yen to about 161.5 | 161.50, -0.40 % | prices.csv USDJPY |
| Gold down about 1.5 % to about \$3,680 | 3,677.9, -1.52 % | prices.csv GOLD |
| Brent: contract switch, March settled almost unchanged at about \$88; week more than 6 % (Bloomberg) | 87.80 (H7) +0.09 per Newsquawk; our -2.07 % is the roll | Newsquawk 18 Dec 20:02 UTC; Bloomberg wrap 21 Dec |
| Bitcoin Sat about +3 % to about \$47,000 | 47,046.8 (+2.94 %) | prices.csv BTC (UTC day 19 Dec) |
| Ether ended Saturday about \$1,560 | 1,563.4 (+3.21 %) | prices.csv ETH |

## CFTC (Flow data says)
Release schedule: CFTC moved to twice-weekly Commitments of Traders from 16 Dec 2026 (release 9336-26): Wednesday release = Monday positions, Friday release = Wednesday positions, 15:30 ET. Release dates Dec 2026: 4, 11, 16, 18, 23, 30 Dec. Source: https://cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm ; https://cryptobriefing.com/cftc-semiweekly-commitments-of-traders-report (cites CFTC release 9336-26). Friday 18 Dec release = positions as of Wed 16 Dec. Next: Wed 23 Dec (positions Mon 21 Dec), 21:30 Berlin.
Comparison used in the script: 16 Dec vs 8 Dec (last Tuesday report), from data/cot.csv:
| Contract / group | 8 Dec | 14 Dec | 16 Dec | 16 vs 8 Dec |
|---|---|---|---|---|
| JAPANESE_YEN leveraged_funds | -644 | -20,884 | -27,749 | -27,105 |
| SP500_EMINI asset_managers | +929,881 | +899,875 | +890,877 | -39,004 |
| SP500_EMINI leveraged_funds | -228,878 | -158,377 | -176,284 | +52,594 (short cut) |
| GOLD managed_money | +98,851 | +107,629 | +106,910 | +8,059 |
| UST_10Y_NOTE leveraged_funds | -2,617,385 | -2,583,067 | -2,539,222 | +78,163 (net short still ~2.5 m) |
Quarterly stock index futures expiry: third Friday of December = Fri 18 Dec 2026 (CME equity index quarterly cycle). Open interest in S&P e-mini rose 2.16 m (8 Dec) -> 2.65 m (16 Dec), consistent with roll overlap.

## ICI fund flows (Flow data says)
Combined estimated long-term mutual fund flows and ETF net issuance, week ended 9 Dec 2026, released 16 Dec 2026: total -\$11.153 bn; equity -\$3.033 bn (domestic +\$1.792 bn, world -\$4.825 bn); bond -\$4.641 bn; hybrid -\$4.106 bn. https://www.ici.org/research/stats/combined_flows (read via web fetch, 21 Dec).

## Headlines (Published sources say)
Window: no earlier published Flow, so 48 h max: from Sat 19 Dec 03:15 Berlin to cutoff Mon 21 Dec 03:45 Berlin (articles read by ~03:20 Berlin).
1. Senate chip export bills.
   - AP (Lisa Mascaro), carried by ABC News, 20 Dec 2026 2:46 PM (ET): https://abcnews.com/Technology/wireStory/congress-rushes-tighten-ai-export-controls-aftermath-nvidia-139077299 . Facts: Senate unanimously approved, without objection, three export-control bills early Sunday in an overnight session (Chip Security Act: location verification/tracking; AI Overwatch Act: tighter limits on advanced AI chips to China and some other countries; MATCH Act: work with allies on chipmaking equipment). House planned a brief session Monday, expected to approve similar legislation. Context: congressional investigations into how Nvidia's most advanced chips reached China despite US restrictions.
   - Bloomberg markets wrap via swissinfo.ch, 21 Dec 2026 02:07: https://www.swissinfo.ch/eng/asian-stocks-track-us-peers-higher,-oil-advances:-markets-wrap/92575480 . Independent report: "US Senate passed measures to tighten export controls on advanced chips and chip equipment ... House is expected to take it up quickly"; S&P 500 futures little changed; Kyle Rodda (Capital.com) quote "The move to more heavily restrict chips to China could water down the rebound in equities."
   - Also: Al Jazeera 21 Dec 01:46 (Al Jazeera Staff, AP and Reuters): https://www.aljazeera.com/news/2026/12/21/us-senate-passes-chip-export-controls-amid-nvidia-scandal (not counted as independent).
   - Mechanism ("usually"): export limits shrink a firm's addressable sales -> pressure on chipmakers with large China sales; chipmakers are a large weight in the Nasdaq 100. Textbook, no forecast.
2. Houthis threaten Saudi Red Sea ports.
   - Reuters (Yasmine Ghania, Ahmed Tolba), Yahoo repost 19 Dec 2026 19:47 UTC: https://www.yahoo.com/news/world/articles/yemens-houthis-threaten-saudi-ports-194718906.html . Facts: coalition acted against three vessels it accused of smuggling to Houthi-held Ras Isa; Houthi spokesman Yahya Saree told workers and ships to evacuate Saudi ports; Bab el-Mandeb called a key route for Gulf oil producers. Only a threat reported.
   - The Defense Post, 20 Dec 01:08 UTC (own news desk; SPA, Saudi energy ministry): https://thedefensepost.com/2026/12/19/houthis-declare-jeddah-saudi-red-sea-ports-targets-urge-evacuation/ : Houthis declared Jeddah and all Saudi Red Sea ports targets; no actual port attack reported. Second independent source for the threat.
   - Bloomberg wrap (above): "Oil rose after Iran intensified attacks on Middle East shipping and Iran-backed Houthi rebels targeted a Saudi Arabian port"; Brent +0.4 % (early Asia, Monday). Cause attributed to Bloomberg in audio.
3. China LPR hold.
   - Reuters (Shanghai newsroom), whbl.com repost, dateline Shanghai 21 Dec: https://whbl.com/2026/12/20/china-holds-lending-benchmarks-in-december-for-19th-successive-month/ . 1-year LPR 3.00 %, 5-year 3.50 %, 19th straight month; all 26 market participants in a Reuters survey expected the hold; tightening abroad limits room to ease; Fed raised rates this month and signalled more next year.
   - Investing.com (Ayushman Ojha), Yahoo Finance 20 Dec 5:50 PM PST: https://finance.yahoo.com/economy/policy/articles/china-keeps-loan-prime-rates-015021719.html . Same rates, announced by the PBoC, in line with expectations. Independent second source.
   - Offshore yuan little changed (6.7092): Bloomberg wrap above.
Not used: Anthropic joining the Nasdaq 100 (only one source read); Fed's Williams speech 18 Dec (before the window); Friday Xinhua story (published 19 Dec 00:06 CET, before the window; used only for the Desk Talk breadth fact as a Friday market report).

## Scoreboard quote
- Bloomberg wrap (above): 'Markets were cheered last week by encouraging news from Anthropic PBC, Apple Inc. and other heavyweights, including Samsung Electronics Co.'s massive spending plans on new US chipmaking operations. That offset an underwhelming sales forecast from Micron.' Spoken as Bloomberg's reading.

## Calendar (all Berlin = ET + 6 h, CET)
- Wed 23 Dec 08:30 ET = 14:30 Berlin: BEA GDP third estimate Q3 2026 and Personal Income and Outlays Nov 2026. https://www.bea.gov/index.php/news/schedule/full (fetched; page lists 8:30 AM; BEA releases are ET).
- PCE forecast: Newsquawk "Week in Focus 21st-24th December 2026" says Oxford Economics expects headline +0.1 % m/m, core +0.2 % m/m (core y/y 3.3 %); Pantheon ~+0.26 % core. https://www.newsquawk.com/headlines/week-in-focus--21st-24th-december-2026-highlights-include-us-pce-chinese-lpr-tokyo-cpi-minutes-from-rba-and-boc . Spoken: Oxford Economics core about two tenths (a forecast, not a consensus).
- Wed 23 Dec 15:30 ET = 21:30 Berlin: CFTC COT (positions Mon 21 Dec). CFTC schedule above.
- Thu 24 Dec: Xetra closed; NYSE early close 1:00 p.m. ET = 19:00 Berlin. Fri 25 Dec: NYSE and Xetra closed. Thu 31 Dec: Xetra closed. NYSE: https://www.nyse.com/trade/hours-calendars ; Xetra: https://www.cashmarket.deutsche-boerse.com/resource/blob/4481272/0b9e7b9077d51d574b42224af5f425c9/data/deutsche-Boerse-Handelskalender-2026.pdf
- CALENDAR.csv had no rows 21-27 Dec; rows added this run (confirmed yes, official URLs).
- Next Call it: Thu 7 Jan 2027 (jobs report Fri 8 Jan 14:30 Berlin, CALENDAR.csv, BLS).

## In plain English and Desk Talk
- Export controls, loan prime rate (PBoC: benchmark lending rate quoted monthly by panel banks; banks price loans off it), tightening (central bank raising rates / reducing money supply; CFA L1 Economics, monetary policy).
- Desk Talk: "breadth" = how many stocks/sectors take part in a move (Investopedia "Market Breadth"; CFA technical analysis). Fact: Xinhua 18 Dec (The Star, 19 Dec 07:06 MYT): "All 11 S&P 500 sectors closed higher". https://www.thestar.com.my/news/world/2026/12/19/us-stocks-close-higher-extending-rebound-for-3rd-session

## Judgement calls
- Headline window: FLOW.md says 24 h when no Flow has been published, but the Monday rule says Monday has the weekend's news; the Reuters Houthi story (Sat 19 Dec 19:47 UTC) is used as weekend news and said as "on Saturday".
- Chipmakers' weight in the Nasdaq 100: general knowledge (Nvidia, Broadcom, AMD among the largest NDX members; Nasdaq NDX factsheet), said without a number.
