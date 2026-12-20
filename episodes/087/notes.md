# Ep 087 notes: MM W7 #6 Short selling, margin, leverage (Sat 19 Dec 2026, slot B)

Written 19 Dec 2026, ~00:45 Berlin. No market numbers in this episode (markets update in ep 086). Spoken words about 1,960 (about 11 min at +12%).

Sources used: SOURCES.md tier 1 (SEC, investor.gov/SEC-FINRA, Federal Reserve Reg T, BaFin, Porsche SE press release as primary company document), tier 2 (Bodie-Kane-Marcus, Investments, ch. 3 "How securities are traded": margin and short sales; CFA L1 Equity "Market Organization and Structure": margin, leverage ratio, short positions), peer-reviewed papers (JFE, JF, RFS). Tier 4: fund-manager/docs/curriculum.md lesson 12 "Liquidity and leverage" (interview question "What does high leverage do to a shareholder's risk?" adapted to an investor's risk; corporate leverage itself comes in W10-W12).

## Recap (start)
- Ep 086 (today, slot A, W7 #5): spread, liquidity, market impact. Generic one-line recap; market impact is FULL since ep 072 (TAUGHT row 379), liquidity row 369.

## Idea 1: short selling
- Mechanism (borrow, sell, buy back, return; fee to lender; dividends passed to lender, "manufactured dividend"): Bodie-Kane-Marcus, Investments, ch. 3.8 Short sales; CFA L1 Market Organization and Structure (short position, securities lending, payments in lieu of dividends). Fee small for most shares ("general collateral"), high for "hard to borrow" shares: same sources; no number given on air.
- Gain capped at sale price, loss unlimited: BKM ch. 3.
- Round-number examples (no data): short at 100 → 50 = gain 50 (half of sale price); short at 100 → 300 = loss 200 (twice the sale price).
- Short squeeze definition: rising price forces short sellers to buy back, the buying pushes price up further. BKM; SEC staff report on GameStop (Oct 2021) describes squeeze mechanics (not used on air; ep 078 already used GameStop for PFOF).
- Volkswagen, Oct 2008:
  - Porsche SE press release "Porsche heads for domination agreement", Stuttgart, 26 Oct 2008 (a Sunday): "At the end of last week Porsche SE held 42.6 percent of the Volkswagen ordinary shares" and "31.5 percent in so called cash settled options relating to Volkswagen ordinary shares", "representing a total of 74.1 percent"; aim 75 percent in 2009. Spoken: "about three quarters ... counting shares and options linked to them"; "about forty-three percent were shares it owned". https://www.porsche-se.com/en/media/press-releases/detail/porsche-heads-for-domination-agreement-1
  - Lower Saxony "approximately 20%" (20.3% in a later passage); free float "just 5.6%" (upper bound) → spoken "about one share in twenty"; short position "about 13%" of ordinary stock known to the market (section 6.2: about 18% before the release) → spoken "more than twice that many" (13/5.6 ≈ 2.3). Source: Tengulov, Allen, Nowak, Haas, "Market Efficiency and Limits to Arbitrage: Evidence from the Volkswagen Short Squeeze", Journal of Financial Economics (working paper version at feeds.usi.ch/documents/attachment/2670/market-efficiency-and-limits-to-arbitrage.pdf; summary on Harvard Law School Forum on Corporate Governance, 15 Sep 2021).
  - Price: closed EUR 211 on Fri 24 Oct 2008 (spoken "about two hundred and ten"); "surged pass EUR 1,005" on Tue 28 Oct (intraday; record close EUR 919.50) → spoken "By Tuesday it passed one thousand euros"; briefly the most valuable listed company in the world (same paper, Harvard Forum summary).
  - Short sellers lost "more than EUR 20 billion" (authors' estimate; Porsche gained at least EUR 6 bn): same source. Spoken "A study in the Journal of Financial Economics estimates ... more than twenty billion euros."

## Idea 2: margin
- SEC/FINRA Investor Bulletin "Understanding Margin Accounts" (investor.gov, retrieved 18 Dec 2026): Regulation T of the Federal Reserve Board: "you may borrow up to 50 percent of the purchase price of margin securities"; some firms require more. FINRA "maintenance requirement" "at least 25 percent of the total market value"; many firms 30 to 40 percent. "Your brokerage firm may sell some or all of your securities without consulting you"; broker may not be required to make a margin call (spoken: "a broker can sell without asking you first"). Rules: 12 CFR 220.12 (Reg T); FINRA Rule 4210. "As of December 2026" on air.
- Example 1 (made up, round): 10,000 own + 10,000 loan = 20,000 of shares; fall of 25% → 15,000; loan 10,000 → own money 5,000 (halved). Calculation only here.
- Example 2: maintenance 25%: call when (V − 10,000)/V < 0.25 → V < 13,333, i.e. a fall of about one third from 20,000. Spoken "a fall of about a third ... triggers the call". Forced sale locks in the loss (mechanism; investor.gov bulletin).
- Short sellers post margin and get calls when the price rises: Reg T 150% for short sales (12 CFR 220.12(c)); FINRA 4210 maintenance on shorts. No number on air.

## Idea 3: leverage
- Definition and mechanism: CFA L1 Market Organization and Structure (leverage ratio = assets / equity; margin call); BKM ch. 3.
- Link to ep 083 (TAUGHT row 413): 100 m own + 50 m loan → 150 m, gains and losses grow by half.
- "Bigger, not better": Sharpe unchanged by borrowing at safe rate, ep 039 (row 240); not spoken in detail.
- Example 1 (made up): 100 m own, 500 m of shares = leverage 5; −10% → −50 m = half of own money. Example 2: −20% → −100 m = all own money. Market impact of forced selling: TAUGHT row 379 (ep 072).
- Archegos:
  - Family office investing Bill Hwang's fortune; borrowed from several banks, partly via total return swaps; each bank saw only its part (misled counterparties about exposure, concentration): SEC press release 2022-70 (27 Apr 2022) https://www.sec.gov/newsroom/press-releases/2022-70 and complaint.
  - SEC: "approximately $1.5 billion with $10 billion in exposure in March 2020" → "more than $36 billion with $160 billion in exposure at its peak in March 2021". Spoken: about 1.5 bn in March 2020; a year later more than 36 bn; peak positions about 160 bn, "more than four times its own money" (160/36 ≈ 4.4).
  - Collapse late March 2021: price declines in concentrated positions → margin calls it could not meet → default; banks sold positions in large blocks: SEC 2022-70; Credit Suisse independent report (Paul, Weiss), 29 Jul 2021 (block sales from 26 Mar 2021; ViacomCBS share offering 22 Mar 2021 as the trigger, not spoken).
  - Credit Suisse loss about 5.5 bn dollars: Credit Suisse Group Special Committee report on Archegos (Paul, Weiss), 29 Jul 2021; Fortune, 29 Jul 2021.
  - Hwang convicted: jury in Manhattan federal court, 10 Jul 2024, fraud and market manipulation (10 of 11 counts): Bloomberg / Al Jazeera / Fortune 10-11 Jul 2024; SDNY. Spoken "In twenty twenty-four, a New York jury convicted Hwang of fraud." (Sentence of 18 years, Nov 2024: not spoken.)
  - "swaps ... come later in the course": W21 (CURRICULUM.md).

## Counter-view (good or bad)
- Boehmer, E., and Wu, J. (2013), "Short Selling and the Price Discovery Process", Review of Financial Studies 26(2): more short selling → prices more informationally efficient. Spoken "more short selling makes prices more accurate".
- Wirecard: FT reports from 30 Jan 2019 (Dan McCrum and colleagues) on accounting in Singapore. BaFin general decree 18 Feb 2019, based on Art. 20 EU Short Selling Regulation 236/2012: ban on creating or increasing net short positions in Wirecard AG, until 18 Apr 2019 (two months); ESMA positive opinion. https://www.bafin.de (meldung_190218_Allg_Vfg_Wirecard_Verbot_Leerverkaufspositionen_en). Wirecard ad hoc release 22 Jun 2020: "prevailing likelihood that the bank trust account balances in the amount of 1.9 billion EUR do not exist"; insolvency application 25 Jun 2020 (Munich). Spoken "In June twenty twenty, Wirecard said one point nine billion euros on its books probably did not exist, and filed for insolvency within days."
- Beber, A., and Pagano, M. (2013), "Short-Selling Bans Around the World: Evidence from the 2007-09 Crisis", Journal of Finance 68(1): bans were detrimental for liquidity (esp. small caps, high volatility, no listed options), slowed price discovery, failed to support prices except possibly for US financial stocks. Spoken "mostly failed to hold up prices".
- Other side (rumours, piling on in panic): rationale of regulators for the 2008 bans and of EU SSR recitals. EU SSR 236/2012 as of Dec 2026: net short positions in shares reported to the national supervisor from 0.1% of issued share capital (Delegated Reg. (EU) 2022/27), public from 0.5%; Art. 20 temporary restrictions by national authorities (up to three months, renewable). Spoken without thresholds, "as of December twenty twenty-six".

## Quiz and interview: concepts needed (TAUGHT.md grades)
| Item | Concepts needed | Grade / where |
|---|---|---|
| Checkpoint 1, Quiz Q1 (max gain / loss of a short) | short selling, capped gain, unlimited loss | FULL today (idea 1: def, mechanism, two examples) |
| Quiz Q2 (short squeeze, Volkswagen) | short squeeze; Volkswagen 2008 (few shares left) | FULL today (def, mechanism, real case) |
| Checkpoint 2 (margin call) | maintenance margin, margin call | FULL today (idea 2) |
| Quiz Q3 (half borrowed, fall of a quarter → own money halves) | buying on margin, leverage | FULL today (idea 2 example 1) |
| Checkpoint 3 (5x leverage, −10% → half) | leverage | FULL today (idea 3 example 1) |
| Quiz Q4 (older: prime broker service that makes shorting possible) | prime broker, securities lending | FULL row 413 (ep 083, 18 Dec; within last 4 episodes) + cue in question; short selling FULL today |
| Interview (what leverage does to risk) | leverage, margin call/collateral, forced sale, market impact, concentration, Archegos | leverage, margin call, Archegos FULL today; collateral FULL row 208 (ep 034); market impact FULL row 379 (ep 072, re-explained today in recap and idea 3); concentration = plain word (few positions), explained in Archegos story |
Hedge fund (row 414 LIGHT) appears only in the Q4 cue as a description of the prime broker's client, not needed to answer. Family office explained in one line (LIGHT). Swaps, options: mentioned only (later in the course), not quizzed.

## Voice check
"Archegos" (ar-KAY-gos), "Hwang", "Boehmer" (BOH-mer), "Beber", "Pagano", "Wirecard", "BaFin", "FINRA", "Lower Saxony", "Porsche" (POR-shuh).

Educational, not financial advice.
