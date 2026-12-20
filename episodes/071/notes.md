# Ep 071 notes: W7 #1 Primary vs secondary markets (Wed 16 Dec 2026, slot A)

## Data used (News Lab, re-fetched 16 Dec 2026 ~00:20 Berlin)
Source: Ehsanaminia/market-news-lab `data/prices.csv`, main, newest commit ea874e7 "Update prices for 2026-12-15" (15 Dec 2026 16:09 UTC).
- The 15 Dec rows were saved at 16:09 UTC = 17:09 Berlin: Xetra/Euro Stoxx still trading (close 17:30 Berlin), US open since 15:30 Berlin. So they are an intraday snapshot, NOT closes. Not used on air.
- The same commit added the 14 Dec rows (Mon closes) and revised the 12 Dec crypto snapshot rows: BTC 47,702.22 → 47,602.06; ETH 1,463.99 → 1,457.71. Ep 066 had said "about forty-seven thousand seven hundred" (Saturday snapshot): corrected on air to "about forty-seven thousand six hundred".

| Spoken | Data row (close, change_pct vs previous row) |
|---|---|
| S&P 500 "a little more than one percent" down, "just under seven thousand" | 2026-12-14 SPX 6,984.58, −1.15% (Fri 11 Dec 7,066.17) |
| Nasdaq 100 "about one point four percent" down | 2026-12-14 NDX 25,951.63, −1.37% |
| DAX "about two tenths of a percent" up | 2026-12-14 DAX 25,358.32, +0.17% |
| Euro Stoxx 50 "flat" | 2026-12-14 SX5E 6,075.15, −0.00% (Fri 6,075.43) |
| Brent "flat, at about eighty-five dollars a barrel", "after last Friday's big fall" | 2026-12-14 BRENT 84.78, +0.01%; Fri 11 Dec 84.77, −6.0% |
| Gold "about one and a half percent" down, "about three thousand six hundred and ninety dollars an ounce" | 2026-12-14 GOLD 3,689.60, −1.45% |
| US 10-year "about four point eight six percent, from four point eight eight on Friday" | 2026-12-14 US10Y 4.859; Fri 11 Dec 4.883 (change_pct −0.49 is % of the yield, i.e. about 2.4 bp lower) |
| Euro "close to one dollar and eight cents" | 2026-12-14 EURUSD 1.0785 (+0.21%) |
| Bitcoin Monday "about forty-five thousand seven hundred dollars", "about four percent below Sunday" | 2026-12-14 BTC 45,696.64, −3.97% (13 Dec 47,585.77) |
| Saturday Bitcoin revised to "about forty-seven thousand six hundred" | 2026-12-12 BTC 47,602.06 (was 47,702.22 before ea874e7) |
Not quoted: dollar index DXY +0.39% on Mon while EUR/USD also rose +0.21% (looks inconsistent again, as on 10 Dec); EEM −1.47%; USDJPY.
- Cause of Monday's US fall: no published source checked; none given on air ("price data tells us what moved, not why").
- What to notice uses asynchronous closes (TAUGHT row 135, FULL ep 018): Xetra closes 17:30 Berlin, NYSE 22:00 Berlin. Stated as a timing mechanism, not as the cause.

## Lesson sources and claims
- Definitions primary vs secondary market: CFA Program Level I, Equity Investments, "Market Organization and Structure" (primary markets: issuers sell new securities to investors; secondary markets: investors trade among themselves); SEC Investor.gov glossary. Tier 1.
- Liquidity (ability to sell quickly at a fair price, i.e. without moving the price much): CFA L1 Market Organization and Structure.
- Liquid secondary markets lower issuers' cost of capital: CFA L1 (well-functioning secondary markets make primary markets work; investors pay more for securities they can resell). Tier 1.
- Amihud, Y. and Mendelson, H. (1986), "Asset pricing and the bid-ask spread", Journal of Financial Economics 17(2), 223-249: expected returns increase with the bid-ask spread (trading cost). Spoken as "shares that cost more to trade earned higher returns on average". Tier 2.
- Counter-view: Ben-Rephael, Kadan and Wohl (2015), "The Diminishing Liquidity Premium", Journal of Financial and Quantitative Analysis 50(1-2): the liquidity premium in US stocks has fallen sharply in recent decades as trading costs fell. Spoken: "later studies find this extra return has shrunk... the size is debated."
- Example one (locked 10 years, "perhaps a couple of percentage points a year more"): made-up round-number illustration; labelled "imagine" and "perhaps". Formula not spoken.
- Follow-on (seasoned) offering, rights issue, pre-emption rights: CFA L1 Equity (seasoned offerings, rights offerings). EU: Directive (EU) 2017/1132 Art. 72 gives shareholders pre-emption rights for new shares issued for cash (can be limited or withdrawn by shareholder resolution; Germany AktG § 186) — hence "the law usually gives".
- Rights can usually be sold (tradeable subscription rights; Germany AktG § 186; Deutsche Bank 2017 rights traded on Xetra). Value of a right ≈ (market price − subscription price) / (rights per new share + 1) — notes only, not spoken.
- Dilution: TAUGHT row 269 (ep 045 FULL), re-explained in one sentence.
- Example (10 of 100 shares; 50 new; buy 5 → still 15 of 150 = a tenth): arithmetic in notes only.
- Deutsche Bank rights issue: announced 5 March 2017, about 8 bn euros gross, 687.5 m new shares at 11.65 euros, subscription period March-April 2017, completed April 2017 (Deutsche Bank press releases 5 March 2017 and 7 April 2017). Spoken: "In spring twenty seventeen... about eight billion euros... offered well below the market price". Price discount not quantified on air.
- Announcement effect: Asquith, P. and Mullins, D. (1986), "Equity issues and offering dilution", Journal of Financial Economics 15(1-2), 61-89: average two-day announcement return about −3% for industrial firms' seasoned equity offerings. Spoken "about three percent... for American industrial firms".
- Signal explanation: Myers, S. and Majluf, N. (1984), "Corporate financing and investment decisions when firms have information that investors do not have", JFE 13(2). Spoken as "one explanation" (the papers also discuss other reasons, e.g. price pressure/dilution; not presented as the single cause).
- Direct listing: Spotify Technology listed on the NYSE on 3 April 2018 through a direct listing: no new shares, no capital raised, no underwritten offering; NYSE reference price 132 dollars; opening trade 165.90 dollars (Spotify Form F-1 2018; NYSE and press reports 3 April 2018). Spoken "about one hundred and sixty-six dollars". Trade-offs (no underpricing, lower fees; no new money, no banks lining up buyers): SEC / NYSE descriptions of direct listings; since 2020 NYSE allows primary direct listings that raise money (not mentioned to keep three ideas; spoken claims refer to Spotify's 2018 listing).
- Bund auctions: Finanzagentur (German Finance Agency) issues federal securities via auctions to members of the Bund Issues Auction Group (Bietergruppe Bundesemissionen), banks; results published per auction (deutsche-finanzagentur.de). Tier 1. Bund = TAUGHT row 286 (ep 050 FULL).
- US Treasury: bills, notes and bonds sold at auction (TreasuryDirect.gov). Treasury note structure TAUGHT row 197 (ep 029 FULL, "fixed rate from auction").
- Strong vs weak auction → lower vs higher yield; spillover to secondary-market yields because new and old bonds compete for buyers; bond prices and yields move opposite. Mechanism per CFA L1 Fixed Income (primary and secondary bond markets; price-yield relation). Not tied to any specific auction or date.

## Questions: concepts needed and TAUGHT grades
| Item | Concepts needed | Grade / where |
|---|---|---|
| Checkpoint 1 (Aramco on exchange today) | secondary market; Aramco IPO money to seller | new row 368 FULL (this ep); rows 359-360 FULL ep 068 |
| Checkpoint 2 (sell your rights) | rights issue, tradeable rights, dilution | new row 370 FULL (this ep); row 269 FULL ep 045, re-explained here |
| Checkpoint 3 (direct listing vs IPO) | direct listing; bookbuilding | new row 372 FULL; row 361 FULL ep 068 (reviewed 069) |
| Interview | primary/secondary market (368), liquidity lowers cost of capital (369), follow-on/rights issue (370), dilution (269 FULL ep 045, re-explained today), paying in shares (269 FULL ep 045, cue "as Disney did with Pixar") | all FULL |
| Q1 | primary vs secondary market | row 368 FULL |
| Q2 | rights issue protects against dilution | rows 370, 269 FULL |
| Q3 | bond auction demand → yield | new row 373 FULL |
| Q4 (older term) | underpricing, buyers in the book | row 362 FULL ep 068; reviewed in D 069 (within last 4 eps) |

## Teaser
- Next in the day: ep 072 W7 #2 Exchanges, OTC, dark pools.
- Tomorrow Thu 17 Dec: ep 076 (slot A) = markets + W7 #3 Brokers, dealers, market makers (curriculum order).

## Round-1 critic fixes (16 Dec)
- US Treasury auctions: primary dealers must bid; non-dealers may also bid (NY Fed primary dealer operating policy; TreasuryDirect non-competitive bids).
- Direct listing: spoken claims now limited to Spotify's 2018 classic direct listing; NYSE primary direct listings (SEC approval Dec 2020) can raise money, not taught.
