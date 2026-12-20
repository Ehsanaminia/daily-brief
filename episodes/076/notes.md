# Ep 076 notes: W7 #3 Brokers, dealers, market makers (Thu 17 Dec 2026, slot A)

## Data used (News Lab, re-fetched 17 Dec 2026 ~00:20 Berlin)
Source: Ehsanaminia/market-news-lab `data/prices.csv`, main, newest commit 63123b0 "Update prices for 2026-12-16" (16 Dec 2026 09:56 UTC = 10:56 Berlin).
- That save refreshed the 15 Dec rows of BRENT, GOLD, EURUSD, USDJPY, BTC, ETH (diff vs ea874e7). These are full Tuesday closes (fetched the next morning).
- The 15 Dec rows of SPX, NDX, DAX, SX5E, US10Y, DXY, EEM are byte-identical to the ea874e7 snapshot saved 15 Dec 16:09 UTC (17:09 Berlin, before the Xetra close at 17:30 and the US close at 22:00 Berlin). Not refreshed, so not closes: NOT used on air. A web search for an AP "How major US stock indexes fared Tuesday 12/15/2026" found none, so no Tuesday US closes from another source either.
- The 16 Dec rows were saved 09:56 UTC (morning, no US rows): snapshot, NOT used.
- No correction needed: the 15 Dec 16:09 snapshot values (e.g. Brent 82.01, gold 3,719.10) were never said on air (ep 071 did not use them).

| Spoken | Data row (close, change vs previous row) |
|---|---|
| Brent "fell about two percent, to about eighty-three dollars a barrel" | 2026-12-15 BRENT 83.17, −1.90% (Mon 14 Dec 84.78) |
| Gold "rose about one point three percent, to about three thousand seven hundred and forty dollars an ounce" | 2026-12-15 GOLD 3,738.10, +1.31% (Mon 3,689.60) |
| Euro "slipped about four tenths of a percent, to about one dollar and seven cents" | 2026-12-15 EURUSD 1.0743, −0.39% (Mon 1.0785) |
| Bitcoin "about forty-four thousand two hundred dollars", "about three percent below Monday" | 2026-12-15 BTC 44,234.39, −3.20% (Mon 45,696.64) |
Recomputed: 83.17/84.78−1 = −1.90%; 3738.10/3689.60−1 = +1.31%; 1.074322/1.078493−1 = −0.39%; 44234.39/45696.64−1 = −3.20%.
Not quoted: USD/JPY 161.76 (+0.22%), ETH 1,379.59 (−0.28%) (fewer numbers).
- Cause of Tuesday's moves: no published source checked/found; none given on air ("price data tells us what moved, not why").

## Lesson sources and claims
- Broker = agent (acts for client, executes on client's behalf, paid commission, does not own the securities); dealer = principal (trades for own account, earns the spread, carries inventory risk). CFA Program Level I, Equity Investments, "Market Organization and Structure" (brokers are agents who fill orders for clients; dealers fill clients' orders by trading with them, from their own inventory; broker-dealers face a conflict of interest). SEC Investor.gov "broker-dealer" (a broker acts on behalf of customers, a dealer trades for its own account). Tier 1.
- "In America they are even called broker-dealers": SEC registers firms as broker-dealers (Exchange Act §15). Tier 1.
- Best execution EU: MiFID II, Directive 2014/65/EU Art. 27(1): firms must "take all sufficient steps to obtain, when executing orders, the best possible result for their clients taking into account price, costs, speed, likelihood of execution and settlement, size, nature or any other consideration". Spoken: price, costs, speed, chance the trade actually happens (simplified, subset). Tier 1.
- US: FINRA Rule 5310 (Best Execution and Interpositioning): reasonable diligence to find the best market so the resulting price is as favourable as possible. FINRA = US self-regulatory organisation for broker-dealers ("its industry regulator", simplified). Tier 1.
- "In this trade, are you my agent, or principal?": practical question following from the broker-dealer conflict (CFA L1 market organization). Advice-style tip, not a legal claim.
- Example 1 (broker 100 shares at 100 euros, 5 euros fee): made-up round numbers.
- Example 2 (dealer buys bond at 99, hopes 100, rates rise → 98): made-up; mechanism rates up → bond prices down (TAUGHT bond price-yield rows, FULL earlier). "When rates are jumpy, dealers hold fewer bonds and quote wider gaps": follows from inventory risk (CFA L1 market structure: dealers' spreads compensate inventory risk; spreads widen with volatility). Stated as mechanism.
- Market maker = dealer continuously quoting a bid and an ask; spread compensates (1) inventory risk and (2) adverse selection (trading with better-informed traders). Glosten and Milgrom (1985, Journal of Financial Economics) adverse-selection model; Stoll (1978) / Ho and Stoll (1981) inventory models; Harris, "Trading and Exchanges" (2003), ch. on dealers. Term "adverse selection" not used on air (said "trading against someone who knows more").
- Airport exchange booth: ep 032 picture (TAUGHT row 199).
- Market maker example 1: quotes 99.90/100.10, earns 0.20 per round trip; ×1,000 round trips = 200 euros (made-up; notes-only arithmetic: 0.20 × 1,000 = 200).
- Example 2: holds 1,000 shares, price 100 → 98: loss about 2,000 euros (1,000 × 2) ≈ 10 quiet days of 200 euros. Made-up round numbers.
- Mechanism "uncertainty up → both risks up → wider spreads / smaller sizes → higher trading costs when people most want to trade": CFA L1; SEC-CFTC 6 May 2010 report (market makers widened spreads under stress).
- Xetra designated sponsors: Deutsche Börse "Designated Sponsor Guide", 10 November 2025 (cashmarket.deutsche-boerse.com): presence in continuous trading at least 90% of effective trading time (80% for ETFs/ETPs); minimum quote volume and maximum spread by class; participation in auctions (90% regular auctions); transaction fees for designated sponsors' passive executions reimbursed in full when performance requirements are met; designated sponsor rating published (incentive and marketing tool toward issuers). Deutsche Börse page "Designated sponsor requirements": a share failing the liquidity test (XLM ≤ 100 bp and order book turnover ≥ 2.5 m euros, 3-month daily average) is liquidity category B and needs at least one designated sponsor for Xetra trading. As of Dec 2026. Tier 1/2 (exchange operator rules).
  - Spoken "a share that doesn't trade enough needs at least one, or it can't trade on Xetra" = simplification of category B rule.
  - Spoken "refunds its fees for the trades where it provided prices" = passive executions.
- 6 May 2010 flash crash: SEC and CFTC staff report "Findings Regarding the Market Events of May 6, 2010" (30 Sep 2010): market makers' systems widened their quotes; "a significant number withdrew completely from the markets"; trades "at irrational prices as low as one penny or as high as $100,000", from stub quotes generated by market makers; "over 20,000 trades ... across more than 300 separate securities, including many ETFs, were executed at prices 60% or more away from their 2:40 p.m. prices" and were broken (cancelled) by the exchanges and FINRA. Tier 1.
  - "American shares crashed and recovered within minutes": report (Dow/S&P fell and largely recovered within about 20-30 minutes). Spoken without numbers.
- SEC press release 2010-216 (8 Nov 2010): rules banning stub quotes, effective 6 Dec 2010; market makers must keep continuous two-sided quotes within a band of the national best bid/offer (8% for circuit-breaker-pilot securities, 20% near open/close, 30% others). Spoken: "within a set band around the best price". Tier 1.
- Counter-view (critic check 4): market makers are not only a cost: research shows electronic market makers/HFT narrowed spreads in normal times (e.g. Hendershott, Jones, Menkveld 2011, Journal of Finance); the episode says spreads are their pay for real risks, not a rip-off, and that the issue is stress, not calm days. Also: obligations are costly, so exchanges pay with fee rebates (balanced).
- Not taught in depth: payment for order flow (ep 078 OD-06 later today), so not mentioned.
- Knight Capital 2012 (SEC 2013-222) was researched but cut for length.

## Concepts used by checkpoints, quiz and interview (TAUGHT grades)
| Use | Concept | Grade |
|---|---|---|
| Checkpoint 1, Q1, interview | Broker (agent, fee) vs dealer (principal, own account, inventory) | FULL here (new row 386; upgrades 302) |
| Q2, interview | Best execution | FULL here (row 387: definition, why, venue example) |
| Checkpoint 2, Q3, interview | Market maker; two risks; spreads widen with uncertainty | FULL here (rows 388, 389) |
| Checkpoint 3, interview | Designated sponsors, obligations and rewards; stress withdrawal, stub quotes | FULL here (rows 390, 391; upgrades 201) |
| Q4 (older term, cue given) | Bid-ask spread (ep 032) | FULL (row 199); cue re-defines it in the question |
| Interview | Liquidity shrinking in stress | FULL here (391) + row 369 liquidity FULL (ep 071) |

## Round 1 critic fixes
- Best execution: dealers trading with clients often owe it too (FINRA 5310(e); EU Delegated Reg 2017/565 recital 103).
- Flash crash: "some market makers widened their quotes, others offered less, and a significant number withdrew completely" (SEC-CFTC report 30 Sep 2010).
- Market-maker examples rewritten without spoken arithmetic.
