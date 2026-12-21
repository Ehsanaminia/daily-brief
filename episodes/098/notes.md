# Ep 098 notes (Mon 21 Dec 2026, slot E: spaced review + Atlas card 3 "Common shares: what you really own")

No markets news (see ep 094). Words: about 2,100 (about 12.5 min at +12%).

## Part one: spaced review
Rule (CURRICULUM.md s2): from 21 Dec the 30/90-day rule. Due 30 days: ep 001 (Sat 21 Nov). Nothing 90 days old. REVIEW_LOG.md empty. Filled to 7 items with the early-E second round from ep 051 on (eps 048-050 not before Tue 22 Dec; 052-055 are reviews/reports or OD-03 which E 085 already covered; 066-068 and 081-093 left to today's D 097). None of these concepts was quizzed in D 084, E 085, D 089 or D 093.

| # | Ep | Concept | TAUGHT row, grade | Example here | Source of numbers |
|---|---|---|---|---|---|
| 1 | 001 | Management fee rises and falls with assets | 13 FULL | 10 bn x 0.5% = 50 m; 8 bn x 0.5% = 40 m | arithmetic, made up |
| 2 | 056 | Constraints shape the asset mix (horizon, liquidity) | 297 FULL | made-up: two clients with 200,000 euros, 30 years vs fees next autumn; "shares fall by a third" is illustrative | made up |
| 3 | 057 | Human capital (stable salary bond-like, bonus pay share-like) | 299 FULL | civil servant vs stockbroker on bonuses (same type as lesson) | none |
| 4 | 058 | Cash at a broker is a claim: deposit guarantee 100,000 euros per person per bank; securities firm: trust accounts + EdW 90% up to 20,000 euros (as of Dec 2026) | 305 FULL | | ep 058 notes (EinSiG § 8; AnlEntG § 4) |
| 5 | 062 | Trust but verify: independent custody, outside audit; Madoff self-custody | 311 FULL | 1% every month as warning sign (as in lesson) | ep 062 notes |
| 6 | 063 | Priority of transactions (Standard VI B) | 323 FULL | 50 m client order vs own few thousand (as in lesson) | ep 063 notes |
| 7 | 064 | Bootstrap range for a short record: 3-year Sharpe about 1.2, 90% range about 0.2 to 2.2; four times longer, about half as wide | 336 FULL | | ep 064 notes (made-up fund, episodes/064/bootstrap.py) |

Mechanism questions: items 2, 3, 5 (3 of 7, at most half). Quick questions: 1, 4, 6, 7.

## Part two: Atlas card 3, Common shares: what you really own
Gate W7 (fully taught: W7 #8 ep 091). CSV row dated 17 Dec (first card after the gate; schedule drift). Builds on ep 002 (what is a stock: owners paid last) and ep 090 (chain of records, custody). Not a [plumbing]/[strategy] card (no label in ATLAS_SCHEDULE.csv). Not a risky retail product, so no balanced-framing block needed; no buy/sell view.

Audio core in 6 parts (ATLAS_PLAN.md): 1 recipe (one ownership claim: residual claim, vote, limited liability); 2 why invented (VOC 1602, limited liability, Britain 1855/56); 3 how it works (made-up 100 m profit after lenders, 40 m dividend proposed, 60 m retained; German AGM votes on use of profit; dividend a choice, coupon a promise; one share one vote; collective custody pool at the CSD); 4 who uses it, wrong tool for money needed next year, costs from ep 091; 5 risks in words (volatility, beta, last in line, dilution, liquidity of small caps); 6 real case Hertz 2020-21.

### Claims and sources
- Dutch East India Company (VOC) 1602 often called the first company to offer shares to the public: Petram, *The World's First Stock Exchange* (2014); also Stories S001 (repo stories/). Said as "often called".
- Limited liability widely available in Britain by law in the mid 1850s: Limited Liability Act 1855 (18 & 19 Vict. c. 133; only companies with more than 25 members, insurers excluded, not Scotland) and Joint Stock Companies Act 1856 (general, UK-wide). https://en.wikipedia.org/wiki/Limited_Liability_Act_1855 ; https://ueaeprints.uea.ac.uk/64258 . Said "for example", "widely available", "mid eighteen-fifties".
- Owners elect the board: in Germany shareholders elect the shareholder members of the supervisory board, which appoints the managers (AktG § 119, § 101, § 84) https://www.gesetze-im-internet.de/aktg/__119.html
- "Many small investors started buying" Hertz in bankruptcy: BNN Bloomberg 8 Jun 2020 https://www.bnnbloomberg.ca/retail-traders-flout-legal-logic-by-buying-up-bankrupt-stocks-1.1447480 ; Business Insider https://www.businessinsider.in/stock-market/news/hertz-skyrockets-825-since-filing-for-bankruptcy-as-robinhood-traders-pile-in/articleshow/76222561.cms
- Germany: the annual general meeting decides on the use of the balance-sheet profit (dividend) on the proposal of management and supervisory board: Aktiengesetz § 119 (1) Nr. 2, § 174.
- Germany: shares usually in collective safe custody (Girosammelverwahrung) at the central securities depository Clearstream Banking AG, Frankfurt; owner holds a co-ownership share of the pool: Depotgesetz §§ 5, 6.
- One share, one vote usual for common shares: AktG § 12 (1), § 134 (1) (multiple voting rights not allowed in Germany for listed companies except the 2023 Future Financing Act option for newly listed firms, AktG § 135a; not spoken: dual-class is tomorrow's card).
- Hertz: filed Chapter 11 on 22 May 2020; shares 40 cents intraday on 26 May; above 6 dollars on Mon 8 Jun; plan to sell up to 500 m dollars of common stock while warning the equity could be worthless; SEC review; sale suspended in a filing on Wed 17 Jun 2020 (terminated 18 Jun). CNBC 17 Jun 2020 https://www.cnbc.com/2020/06/17/hertz-halts-plan-to-sell-500-million-in-shares-after-sec-review.html ; CNBC 18 Jun 2020 (terminated). Prospectus wording: "it is possible that our common stock will be worthless" / "almost certain" per CNBC; script says "could well end up worthless".
- Hertz plan confirmed by the bankruptcy court, announced 10 Jun 2021: "payment in cash in full to all creditors", existing shareholders "more than $1 billion of value": Hertz press release 10 Jun 2021 https://newsroom.hertz.com/press-releases/press-release-details/hertz-s-plan-of-reorganization-confirmed-by-bankruptcy-court-creditors-to-be-paid-in-full/ . "Travel came back and used-car prices rose" as the reason the business value rose: Hertz 10-K FY2021 (higher vehicle disposition values and demand recovery) https://www.sec.gov/Archives/edgar/data/1657853/000165785322000012/htz-20211231.htm . Said as "by the company's count".
- Lehman Brothers Holdings shareholders got nothing in the 2008 bankruptcy: the 2011 Chapter 11 plan cancelled equity interests with no distribution (Lehman plan, confirmed 6 Dec 2011).

### Show-notes card sheet (not spoken)
- **Pricing in words:** a share is worth the present value of the cash it is expected to pay owners in future (dividends and buybacks, or the profits behind them), discounted at a rate that includes the equity risk premium. Higher rates or higher risk premium: lower price; higher expected growth: higher price.
- **Risk measures:** volatility (standard deviation of returns), beta to the market, maximum drawdown, value at risk / expected shortfall, liquidity (spread, average daily volume, days to sell), concentration; credit-like risk: position in the capital structure (last).
- **Return and performance:** total return = price change + dividends (reinvested); compare with a benchmark index (e.g. DAX is a total-return index, ep 009); risk-adjusted with Sharpe or alpha (eps 036, 039).
- **How it trades and settles:** on exchanges (e.g. Xetra) and other venues (MTFs, dark pools, OTC; eps 072, 073); central counterparty clears (Eurex Clearing for Xetra); settlement T+2 in the EU (T+1 from 11 Oct 2027), T+1 in the US since 28 May 2024 (ep 090); held at a custodian through the CSD chain.
- **Market size (as of a date):** world listed equity market value is of the order of 100 trillion dollars or more (see the latest World Federation of Exchanges statistics or SIFMA Capital Markets Fact Book for the exact as-of figure; not verified tonight, not spoken).
- **Second story:** Wirecard 2020 (ep 087 covered short ban): shares fell to near zero after the insolvency filing on 25 Jun 2020; shareholders last in line.
- **Sources:** as listed above; ATLAS_PLAN.md.

## TAUGHT check (interview and card)
Interview model answer needs: residual claim, vote, limited liability, dividend not promised (all FULL in this card, new rows below); chain of records / custody (ep 090, FULL); last in line in bankruptcy (ep 002 claim priority, FULL by ep 016 gap fix; Hertz here). Teaser "dual-class shares" = next card in ATLAS_SCHEDULE.csv (row dated 18 Dec) for Tue 22 Dec.

## Voice check
"Hertz", "Madoff", "sixteen-oh-two", "S E C".
