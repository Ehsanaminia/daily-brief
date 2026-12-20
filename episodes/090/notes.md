# Ep 090 notes: MM W7 #7 Life of a trade + weekend markets (Sun 20 Dec 2026, slot A)

Curriculum: CURRICULUM_v4.md line 34 / CURRICULUM.md W7 "7 Life of a trade: clearing, settlement (US T+1 since 28 May 2024; EU, UK, Switzerland move to T+1 on 11 Oct 2027), custody, corporate actions". STATUS.md Next episodes: Sun 20 Dec A = 090 W7 #7. Teaser of ep 089 promised it. Style (Ehsan 6 Dec): three ideas, everyday picture + two round-number examples each, checkpoints, recap, max two named cases (GameStop, Apple). fund-manager/docs/curriculum.md: no settlement/clearing lesson found by grep (searched "settle", "T+1", "clearing", "custod"); nothing used from it. UK and Switzerland dates not spoken (only EU verified from ESMA).

## Data
- News Lab `market-news-lab/data/prices.csv`, main commit badac93 (committed 2026-12-19 01:30 UTC = 02:30 Berlin Sat). Re-fetched 20 Dec ~00:25 Berlin; no newer commit.
- Newest full US closes: Fri 18 Dec 2026 (rows saved after the US close). No 18 Dec rows for DAX, SX5E, EEM → Europe ends Thursday 17 Dec (rows now present for 17 Dec). 19 Dec rows: BTC, ETH only (Saturday snapshot).
- Not quoted: 18 Dec EURUSD +0.55% and DXY +0.37% both up (inconsistent: a stronger euro should mean a weaker dollar index). USDJPY not used.
- AP closes Fri 18 Dec: https://www.wral.com/news/ap/d4b68-how-major-us-stock-indexes-fared-friday-12-18-2026/ — S&P 500 7,301.33 (+104.73, +1.5%; week +235.16, +3.3%), Nasdaq Composite week +5.5% (not spoken; Nasdaq 100 used instead). Matches the file.
- Reason for Friday's move: none found (web searches 20 Dec ~00:25 Berlin: AP story for Friday not found; no published reason used). Spoken: "price data tells us what happened, not why".

| Spoken | Data | Calc |
|---|---|---|
| S&P 500 Fri "about one and a half percent, to about seven thousand three hundred" | SPX 18 Dec 7301.330078, +1.46% | |
| Nasdaq 100 Fri "also about one and a half percent" | NDX 27826.761719, +1.53% | |
| Week S&P "about three percent" | SPX 11 Dec 7066.169922 → 7301.33 | +3.33% (AP +3.3%) |
| Week Nasdaq 100 "almost six percent" | NDX 26312.849609 → 27826.76 | +5.75% |
| Thu DAX "almost one and a half percent" | DAX 17 Dec 25175.509766, +1.42% | |
| Thu Euro Stoxx 50 "more than one and a half percent" | SX5E 17 Dec 6051.279785, +1.72% | |
| Week to Thu, both "slightly down" | DAX 25315.60 → 25175.51; SX5E 6075.43 → 6051.28 | −0.55%; −0.40% |
| US 10-year "just under five percent, about ten basis points higher than a week earlier" | US10Y 18 Dec 4.979; 11 Dec 4.883 | +9.6 bp |
| Gold Fri: not given (file 3675.10, −1.59%, same % as the Brent row; not confirmed by a published source) | GOLD 3675.100098, −1.59% | not spoken |
| Gold week: not given | 3743.70 → 3675.10 | not spoken |
| Brent Fri: not given (file 88.23 −1.59% vs Reuters 90.01 +0.39%); spoken 'published reports ... about ninety dollars' (Reuters/EnergyNow 90.01) | BRENT 88.230003, −1.59% | |
| Brent week: not given | 84.77 → 88.23 (file); Reuters week +6.18% | not spoken |
| Bitcoin Sat snapshot "about forty-six thousand eight hundred, up about three percent from Friday" | BTC 19 Dec 46780.24, +3.14% vs 18 Dec 45354.67 | snapshot, said so |

## Corrections of ep 086 (Sat 19 Dec)
- Ep 086 said Thu gold "more than two percent, to about three thousand seven hundred and twenty-five" (file 92e827f: 3725.10, +2.37%). File badac93 revised 17 Dec GOLD to 3734.600098, +2.63% → spoken "more than two and a half percent, to about three thousand seven hundred and thirty-five".
- Ep 086 gave no oil price (file 87.23 vs AP 89.66). File badac93 revised 17 Dec BRENT to 89.660004, +4.04%, now matching AP (ep 086 notes: AP, BNN Bloomberg republication, "rose 4% to settle at 89.66") → spoken "about four percent, to about ninety dollars".

## Lesson sources
- Clearing / central counterparty (CCP becomes buyer to every seller and seller to every buyer; netting; margin): standard market-structure definitions (CFA Level I, Equity: market organization and structure; BIS-IOSCO Principles for Financial Market Infrastructures 2012, CCP definition "interposes itself between counterparties ... becoming the buyer to every seller and the seller to every buyer"). Netting example 1,000 bought vs 900 sold → 100 net: made-up round numbers.
- "Raises deposits when prices swing wildly": CCP margin models scale with volatility (PFMI Principle 6); GameStop case below.
- GameStop Jan 2021: SEC Staff Report on Equity and Options Market Structure Conditions in Early 2021 (Oct 2021): NSCC deposit (clearing fund) requirements for some broker-dealers rose sharply on 28 Jan 2021; several brokers, including Robinhood, restricted buying. Already taught ep 078 (TAUGHT rows 409 FULL, 411 LIGHT); no new numbers spoken.
- Settlement, delivery versus payment: standard definition (PFMI Principle 12).
- US T+1 since 28 May 2024, before that T+2 (since 2017); Monday sale settles Tuesday (was Wednesday): SEC press release 2024-62 https://www.sec.gov/news/press-release/2024-62 ("will take place on May 28, 2024"; "time is money and time is risk") and Investor.gov bulletin https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin. "Friday's trades settle on Monday": working days only (Mon 21 Dec 2026 is a normal US business day).
- EU T+2 today (CSDR Art. 5(2), since 2014); EU T+1 on 11 Oct 2027: ESMA press release 16 Oct 2026 "One year to go for T+1 settlement" https://esma.europa.eu/press-news/esma-news/one-year-go-t1-settlement-regulatory-framework-complete-now-lets-make-it ("will switch to T+1 settlement on 11 October 2027").
- Shorter cycle lowers credit, market and liquidity risk and margin: SEC 2024-62 (says shorter cycles reduce credit, market and liquidity risks); smaller deposits follows from shorter exposure (SEC adopting release 2023 discussed NSCC margin reduction; stated as mechanism).
- Cost: less time to fix errors; FX for foreign buyers of US shares: widely reported T+1 challenge (ESMA T+1 report 2024, FX section); stated as mechanism, example made-up.
- EU cash penalties: CSDR Settlement Discipline Regime in effect 1 Feb 2022; penalties "calculated on a daily basis for each business day" a matched instruction fails, charged to the party that caused the fail: Euronext Securities Milan https://www.euronext.com/en/csd/milan/regulatory-landscape/csdr/settlement-discipline-regime. (removed in round 1 trim; not spoken)
- Central securities depository (CSD) as top register; custodian bank role (safekeeping, settlement, income collection, corporate actions): standard (CFA L1; ESMA CSD page https://www.esma.europa.eu/central-securities-depositories). Custody itself: TAUGHT row 304 (FULL, ep 058).
- Record date / ex-date; under T+1 ex-date = record date in the US: DTCC T+1 Dividend Processing FAQ https://www.dtcc.com/-/media/Files/PDFs/T2/T1-Dividend-Processing-FAQ.pdf ("Ex Date would be the same day as Record Date"). Price tends to drop by roughly the dividend on the ex-date: standard (Investor.gov ex-dividend glossary); said "tends to" and "roughly" (taxes and other news blur it).
- Apple 4-for-1 split: Apple newsroom 30 Jul 2020 https://www.apple.com/newsroom/2020/07/apple-reports-third-quarter-results/ — "Each Apple shareholder of record at the close of business on August 24, 2020 will receive three additional shares for every share held", trading split-adjusted from 31 Aug 2020. 100 → 400 shares, each about a quarter of the price: arithmetic of the ratio.

## Concepts needed for checkpoints, quiz and interview (TAUGHT grades)
- Checkpoint 1 / Q1 / interview: clearing house (new, FULL here: definition + mechanism + GameStop and netting examples). Row 411 (clearing deposit, LIGHT ep 078) upgraded to FULL here.
- Checkpoint 2 / Q2 / interview: settlement, T+1 (new, FULL here).
- Checkpoint 3: ex-dividend date (new, FULL here); dividend (row 17 FULL).
- Q3 (older idea): custody, client's shares kept separate, not shared out in insolvency, price fall not covered (row 304 FULL, ep 058; quizzed 083 with cue). Cue given in the question.
- Recap of last lesson: short selling (424 FULL), margin (426 FULL), leverage (427 FULL), margin call (426).
- Interview: corporate action (new, FULL here: definition + record/ex-date mechanism + dividend and split examples).
- Teaser: ep 091 W7 #8 Trading costs and taxes, matches STATUS.md Next episodes (Sun 20 Dec B).

## Voice check
- "S E C" spelled; "GameStop"; "Robinhood"; "Euro Stoxx"; "T plus one" written out.

## Critic round 1 changes (20 Dec)
- Friday/weekly Brent dropped. File 18 Dec BRENT 88.23 (−1.59%) disagrees with published settles: EnergyNow (closes reconfirmed against Reuters) Brent 90.01, +0.39%, week +6.18% (https://energynow.com/2026/12/oil-prices-rebound-more-than-5-this-week-as-middle-east-tanker-attacks-renew-supply-concerns-wti-closes-at-81-25-brent-at-90-01/); The Nation 90.02, +0.4% (https://www.nationthailand.com/news/world/40074805); AP close page: Brent "ticked higher". File 11 Dec 84.77 and 17 Dec 89.66 agree with Reuters, so only the 18 Dec row looks like an early snapshot. Spoken: "published reports say it rose a little, to about ninety dollars. The sources disagree, so I won't give a Friday or weekly change for oil today." (round 2 wording)
- AP Friday close page exists (URL above) and gives no cause ("rallied again ... euphoric leap"): no reason given on air stays right. "AP figures match" now limited to the S&P 500 (AP gives the Nasdaq Composite, not the Nasdaq 100).
- SEC quote: Chair Gary Gensler, SEC press release 2024-62 ("time is money and time is risk", seven words, not five): https://www.sec.gov/news/press-release/2024-62
- Euro Stoxx 50 Thu +1.72% → "more than one and a half percent".
- Clearing counter-view added (concentration of risk in a CCP): BIS Quarterly Review Dec 2018, "Two defaults at CCPs, 10 years apart" (Nasdaq Clearing 2018), https://www.bis.org/publ/qtrpdf/r_qt1812x.htm; CPMI-IOSCO PFMI 2012.
- CSD wording: "usually one main central register in each country" (ESMA CSD register lists several CSDs in some member states).
- Number-per-sentence splits (Apple split, interview model answer); netting "only receives"; teaser wording.

## Writer change after round 2
- Friday gold removed from audio: file 18 Dec GOLD 3675.10 −1.59% is exactly the same % as BRENT −1.59%, and Brent's Friday row contradicts Reuters (90.01, +0.39%). Gold Friday not confirmed by a published source, so not given. Thursday gold correction (3,734.60, +2.63%) kept.

- Round 2: L25 now opens "Bitcoin: a Saturday snapshot..." (R2-1); L23 wording R2-2 applied.
