# F001 notes (pilot, Sat 5 Dec 2026; data as of Fri 4 Dec 2026 US close)

Data: market-news-lab branch claude/project-thread-byj18v commit d0f35ed (workflow_dispatch run 47454288622, 00:26 UTC 5 Dec, after the US close). main's scheduled 22:30 UTC Friday run had not fired by then. Friday rows missing for SX5E, DAX, N225, HSI (Yahoo returned through 3 Dec) and BTC/ETH 4 Dec; BTC/ETH rows dated 5 Dec are running snapshots, not used. FRED US2Y/US10Y/OAS/VIX only to 3 Dec. US 10y in script = Yahoo ^TNX: 5.076 (3 Dec) -> 5.022 (4 Dec) = -5.4 bp.

## The Flow numbers, as of 2026-12-04 (build/flow_data.py, News Lab data, run 2026-12-05 UTC)

BEHIND = older than the as-of date (say its own date). Crypto = finished UTC days only.

### US stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| S&P 500 | 7,297 on 2026-12-04 | -1.47 % vs 2026-12-03 | 0.95 % (250 trading days) | -1.6 |
| Nasdaq 100 | 26,895 on 2026-12-04 | -2.59 % vs 2026-12-03 | 1.47 % (250 trading days) | -1.8 |

### Europe stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Euro Stoxx 50 | 6,221 on 2026-12-03 BEHIND | +0.17 % vs 2026-12-02 | 1.03 % (250 trading days) | +0.2 |
| DAX | 25,813 on 2026-12-03 BEHIND | +0.04 % vs 2026-12-02 | 1.05 % (250 trading days) | +0.0 |

### Asia stocks
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Nikkei 225 | 61,610 on 2026-12-03 BEHIND | +1.61 % vs 2026-12-02 | 1.91 % (250 trading days) | +0.8 |
| Hang Seng | 22,537 on 2026-12-03 BEHIND | -0.56 % vs 2026-12-02 | 1.18 % (250 trading days) | -0.5 |

### Emerging markets
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Emerging markets ETF (EEM, US-listed) | 59.13 on 2026-12-04 | -2.35 % vs 2026-12-03 | 1.80 % (250 trading days) | -1.3 |

### Dollar and currencies
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Dollar index (DXY) | 104.94 on 2026-12-04 | -0.09 % vs 2026-12-03 | 0.33 % (250 trading days) | -0.3 |
| Euro in dollars | 1.0813 on 2026-12-04 | -0.29 % vs 2026-12-03 | 0.35 % (250 trading days) | -0.8 |
| Dollar in yen | 160.93 on 2026-12-04 | +0.22 % vs 2026-12-03 | 0.47 % (250 trading days) | +0.5 |

### Commodities
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Gold (front-month future, USD/oz) | 3,820 on 2026-12-04 | +1.30 % vs 2026-12-03 | 1.84 % (250 trading days) | +0.7 |
| Brent oil (front-month future, USD/bbl) | 91.44 on 2026-12-04 | -1.61 % vs 2026-12-03 | 3.59 % (250 trading days) | -0.4 |

### Crypto
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| Bitcoin (USD) | 52,761 on 2026-12-03 (UTC day) | -10.37 % vs 2026-12-02 | 2.29 % (365 days) | -4.5 BIG |
| Ether (USD) | 1,611 on 2026-12-03 (UTC day) | -2.07 % vs 2026-12-02 | 3.13 % (365 days) | -0.7 |

### Bonds, credit and fear gauge
| Market | Value (date) | Change | Normal daily move (sd, window) | Size (x normal) |
|---|---|---|---|---|
| US 2-year yield (%) | 4.86 on 2026-12-03 BEHIND | +0.00 bp vs 2026-12-02 | 5.08 bp (250 trading days) | +0.0 |
| US 10-year yield (%) | 5.08 on 2026-12-03 BEHIND | +1.00 bp vs 2026-12-02 | 4.63 bp (250 trading days) | +0.2 |
| German 10-year Bund yield (%) | 3.29 on 2026-12-04 | -3.00 bp vs 2026-12-03 | 3.93 bp (250 trading days) | -0.8 |
| US 10-year breakeven inflation (%) | 2.11 on 2026-12-04 | -2.00 bp vs 2026-12-03 | 2.05 bp (250 trading days) | -1.0 |
| US investment-grade credit spread (%) | 0.93 on 2026-12-03 BEHIND | -1.00 bp vs 2026-12-02 | 1.16 bp (250 trading days) | -0.9 |
| US high-yield credit spread (%) | 3.48 on 2026-12-03 BEHIND | +0.00 bp vs 2026-12-02 | 5.87 bp (250 trading days) | +0.0 |
| VIX | 18.46 on 2026-12-03 BEHIND | +0.08 pts vs 2026-12-02 | 1.88 pts (250 trading days) | +0.0 |
| Broad dollar index (Fed) | 123.99 on 2026-11-27 BEHIND | -0.09 % vs 2026-11-25 | 0.27 % (250 trading days) | -0.3 |

### CFTC positioning (futures, positions as of Tuesday 2026-12-01, change vs 2026-11-24; check the real release date on cftc.gov)
| Contract | Group | Net (long minus short) | Change in a week | Open interest |
|---|---|---|---|---|
| BITCOIN_CME | asset_managers | +963 | -242 | 16,424 |
| BITCOIN_CME | leveraged_funds | -868 | +73 | 16,424 |
| EURO_FX | asset_managers | +188,237 | +37,675 | 914,133 |
| EURO_FX | leveraged_funds | -62,701 | -6,478 | 914,133 |
| GOLD | managed_money | +92,294 | -9,117 | 349,733 |
| JAPANESE_YEN | asset_managers | +53,047 | -37,499 | 458,509 |
| JAPANESE_YEN | leveraged_funds | -25,512 | -17,830 | 458,509 |
| SP500_EMINI | asset_managers | +931,356 | +14,806 | 2,093,279 |
| SP500_EMINI | leveraged_funds | -248,360 | -15,923 | 2,093,279 |
| UST_10Y_NOTE | asset_managers | +3,246,975 | -86,117 | 6,256,437 |
| UST_10Y_NOTE | leveraged_funds | -2,468,464 | +98,452 | 6,256,437 |
| WTI_CRUDE | managed_money | +11,962 | +48 | 1,850,112 |

Source files: market-news-lab data/prices.csv (Yahoo/Stooq closes), data/macro.csv (FRED, Bundesbank), data/cot.csv (CFTC Commitments of Traders). Check the News Lab commit time: a run before the US close is a snapshot.

## Jobs report (published, read)
BLS Employment Situation, November 2026, released 8:30 a.m. ET Fri 4 Dec 2026 (USDL-26-1747), https://www.bls.gov/news.release/empsit.nr0.htm : "Total nonfarm payroll employment was essentially unchanged in November (-6,000)"; "average monthly gain of 67,000 over the prior 12 months"; unemployment rate "changed little at 4.0 percent"; September revised +60,000 -> +3,000, October +165,000 -> +144,000 (combined -78,000, said "about eighty thousand"). Next release Fri 8 Jan 2027.
Consensus forecast: none read and verified -> not claimed. No published source linking the report to Friday's price moves was read -> not claimed.

## CFTC
Positions as of Tue 1 Dec 2026 (cot.csv from CFTC public reporting API; TFF futures-only and Disaggregated futures-only). Euro asset managers net +188,237 (+37,675); yen asset managers +53,047 (-37,499); gold managed money +92,294 (-9,117); 10y note leveraged funds -2,468,464. Basis-trade caveat: Fed FEDS Notes 2023; BIS Quarterly Review Sep 2023.

CFTC release date: normally Fri 4 Dec 2026 15:30 ET (cftc.gov release schedule); not verified this run, the script does not state it.

## ICI
Not read this run (ici.org returns 403 to automated download); said so.

## Calendar (CALENDAR.csv)
FOMC decision Wed 9 Dec 2026, statement 2:00 pm ET = 20:00 Berlin, with SEP (federalreserve.gov/monetarypolicy/fomccalendars.htm). CPI Nov 2026 Thu 10 Dec 08:30 ET = 14:30 Berlin (bls.gov/schedule/news_release/cpi.htm). ECB 17 Dec not spoken (row still "check").

## Definitions
Fixed wording from FLOW.md (Bund, breakeven, credit spread, VIX, dollar index, futures position). Mechanism for CPI: CFA L1 Economics (monetary policy expectations), FLOW.md Call it CPI row.

## Desk Talk
"bid" (descriptive; Treasury yields fell Friday in data). "net short" (descriptive; CFTC data). No cause phrases.

## TAUGHT
Flow asks no quiz questions; TAUGHT.md not edited (FLOW.md rule).
