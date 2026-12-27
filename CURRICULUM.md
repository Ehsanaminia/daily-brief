# Curriculum v5 (29 Nov 2026): six series, five levels, one daily feed

Status: APPROVED by Ehsan on 29 Nov 2026 ("Yes, from Mon 7 Dec"); on 2 Dec 2026 Ehsan moved the start to **Thu 3 Dec 2026** ("push the plan from tomorrow. Let's have 5 episodes"). Critic PASS after two rounds (`CRITIC_REPORT_curriculum_v5.md`). **Applies to runs for dates from Thu 3 Dec 2026.** Runs for earlier dates (to Wed 2 Dec) follow `CURRICULUM_v4.md`. Switch day Thu 3 Dec only: C stays a main-course lesson (W5 #2 Diversification math, promised for Thursday in ep 020); from Fri 4 Dec C follows the rotation. Planned dates for every lesson: `SCHEDULE.csv` (an estimate from `build/schedule_sim.py`; the rules in section 2 are binding, the dates are not).

Built from: `CURRICULUM_v4.md` (after two critic rounds), the approved plan "Daily Brief: the bigger plan" (Claude Doc, all six decisions ticked by Ehsan on 29 Nov 2026), the idea log `IDEAS.md` (ideas 1 to 6), `TAUGHT.md` (eps 001 to 012) and the fund-manager repo (`docs/curriculum.md`, required supporting source).

## 1. What changes from v4
- **Six series, one feed.** The v4 course becomes series 1, "Markets and Money", the major series. Five new series are added: Risk and Insurance, Deals and Corporate Finance, Sector Passport, Founder to Investor, On the Desk. Ehsan hears them interleaved in one feed; each series is also written to stand alone for later publishing.
- **Five levels in every series**, beginner to master (section 3). Levels 1 to 4 are planned lesson by lesson. Level 5 is an ongoing stream after the course, with seed topics listed per series.
- **A 5th weekday episode (slot E)**: spaced review of older lessons from all series. Weekends stay at 4 episodes.
- **New lessons per week stay at 19** (same as v4). The new series take the C slot, so the main course slows from 19 to 12 lessons a week instead of Ehsan learning faster.
- **Real example in every lesson** (Ehsan, 29 Nov): at least one real, sourced example per lesson (a company, a market day, a deal, a document), on top of the round-number explanation. For the new series the example is named below; for the main course the writer picks it (v4 cases already named stay).
- **First two new formats**: deal of the week (the Deals series, on Mondays) and consultant's case (7 lessons of the Founder to Investor series, on Tuesdays). A monthly valuation lab is scheduled from spring 2027. The other formats (investment committee, brand to balance sheet, one shock five chairs) are built into named lessons; they become weekly only if Ehsan asks.
- **Already taught stays taught**: eps 001 to 012 (Phase 0 and W2 lessons 1 to 6) are unchanged and count as Markets and Money level 1.
- **Main course themed blocks are now numbered lessons** (W37 to W60 were themes in v4).

## 2. Schedule
| Slot | When Ehsan listens | Mon to Thu | Friday | Sat and Sun |
|---|---|---|---|---|
| A | Gym | Markets news + main course lesson | Week review + vocabulary sprint | Main course lesson (markets closed: say so, last close) |
| B | Gym | Main course lesson | Weekly Myth vs Math report + growth ideas | Main course lesson |
| C | Gym | Series lesson (rotation below) | Series lesson | Series lesson (first Sunday of the month from spring 2027: valuation lab) |
| D | Gym | Review: today + one week ago | Mock interview (5 questions) | Review of the week |
| E (new) | Way to work | Spaced review: 30 and 90 days ago + misses | Spaced review | none |

New lessons per week: main course 12 (A and B, Mon to Thu and Sat to Sun), series 7 (C every day) = **19**.

**C-slot rotation**
| Day | Series | Format |
|---|---|---|
| Mon | Deals and Corporate Finance | Deal of the week: one real deal, told from the buyer, seller, banker, lender and fund seats as far as the level allows |
| Tue | Founder to Investor | Consultant's case when the next lesson is a case (7 of 28) |
| Wed | Sector Passport | |
| Thu | Risk and Insurance | |
| Fri | On the Desk | |
| Sat | Sector Passport | |
| Sun | Catch-up: the open series with the most lessons left | |
Rules: (1) A series lesson plays only when its level's gate is met ("opens after Wxx"); the writer checks before every C lesson. (2) At most 3 C lessons per series in one week (Mon to Sun), so no series runs as a block. (3) If the day's series is closed or at its cap, the slot takes the next open series in this order: Founder to Investor, On the Desk, Deals, Sector Passport, Risk and Insurance; if none, the next main-course lesson. Because of the gates, deal of the week runs on most but not all Mondays and ends when the Deals series reaches the end of level 4 (about June 2027); section 11 gives the real pattern.

**Slot D (Mon to Thu), about 10 min**: today's lessons plus the lessons of one week ago (Monday D also covers the previous Friday to Sunday lessons, which no other D reviews after one week): one key concept per lesson, re-explained in one or two sentences, then a mechanism question with a pause, plus one interview question.

**Slot E, spaced review (about 10 min)**: one key concept from each lesson taught 30 and 90 days ago (about 7 to 8 items a day across the week), plus anything on the review log. Each item is re-explained in one or two sentences, then a quick question; at most half are full mechanism questions. Only FULL concepts are quizzed (the TAUGHT rule). No markets news and no new teaching. If a concept due for review is only LIGHT in TAUGHT.md, E does not quiz it: the writer adds it to the Gap queue in STATUS.md so a lesson slot teaches it properly (only a lesson can raise a grade).

**Slot E before anything is 30 days old (Ehsan moved the switch to Thu 3 Dec, 2 Dec 2026):** the first lesson turns 30 days old on 21 Dec (ep 001). Until then E reviews the oldest lessons not yet reviewed in E, in episode order from ep 001 (one key concept each, about 7 to 8 items), skipping anything D quizzed in the last 4 days; `REVIEW_LOG.md` items still come first. Never review a lesson from the last 14 days in E. When every older lesson has had one E review, start again from ep 001 with a second key concept. Only FULL concepts are quizzed; a LIGHT one goes to the Gap queue. From 21 Dec use the 30 and 90 day rule, and fill up to about 7 items with this early-E order while fewer are due.

**Review log**: Ehsan can say in any episode thread what he got wrong or forgot. The writer keeps it in `REVIEW_LOG.md` (private, never in the feed or audio) and puts those concepts first in E. Episodes never say whose miss it was.

**Weekend D**: review of the week (Mon to Sun lessons).

**Buffers**: review-only days with no new lessons (holidays, the last Sunday of each month for catch-up, big market days, catch-up after a FAIL). The calendar in section 11 counts 15 of them to August 2027.

**Load check (monthly)**: on the last-Sunday buffer day, D ends with one question for Ehsan: is the pace right? If he says it is too much (likely from level 3 on), the writer drops to 15 new lessons a week (main course 10, series 5) for the next month. Each such month moves the end date by about one week; up to four such months still end by about September 2027.

## 3. The five levels
| Level | Ehsan can... | Benchmark | Format |
|---|---|---|---|
| 1 Beginner | explain the words and the basic mechanisms | intro books; the news makes sense | audio lessons |
| 2 Intermediate | link the ideas and read real documents (annual reports, factsheets) | CFA Level I, FRM Part I | audio + quizzes |
| 3 Professional | do the job: value a company, build a deal case, run a risk report | CFA Level II, FRM Part II, analyst or associate | audio + monthly valuation lab |
| 4 Expert | judge between methods, spot what others miss, defend a view | CFA Level III, PM, VP or director | investment committee, cases, mock interviews |
| 5 Master | lead and teach: set strategy, know current research and debates | head of investments, CIO, partner | ongoing stream: research reviews, debates, live cases |
A series lesson opens only when the main course has taught what it needs ("opens after" on each level). The gates are the minimum; the writer may not move a lesson earlier.

## 4. Rules for every lesson (all series)
- Plain definition, mechanism (what moves what, and why), a round-number example with the result stated, **one real sourced example** (dated; tier 1 or 2 source, or the company's, fund's or regulator's own document), one "what a pro checks", quiz and interview questions that test only FULL concepts (TAUGHT.md).
- The example column names only the case and its year. Every number about it is checked by the writer and the critic when the episode is made, and marked "as of" if it can change. Paywalled sell-side research, news articles and leaked documents are never the source of a fact.
- Mechanisms, not math (Ehsan, 28 Nov): no spoken formulas or worked calculations; formulas and calculations go to notes.md.
- Never invent a reason for a market move; never say what to buy. Investment committee and debate episodes about companies that are listed today (for example Birkenstock) judge a past decision with what was known then, and never give a view on buying or selling the stock now. End with "Educational, not financial advice."
- **Standalone series** (for publishing later): every series lesson opens with a 30-second primer of the main-course ideas it uses (named, in one or two sentences each), and never points forward to a lesson that has not played yet. Back-references ("in the Deals series we saw...") are fine.
- **Built to publish** (plan, 29 Nov): the feed is already public (unlisted link), so nothing personal goes into it: no quiz misses named as Ehsan's, no real account, portfolio or money amounts. Practice-trade lessons use a made-up portfolio. Markets news stays in slot A only. We say "covers topics from the CFA and FRM programs", never anything that suggests a link to CFA Institute or GARP. Our own words only.
- Overlaps with the main course are taught once at each depth: the series lesson goes deeper or uses a different case, and says what it builds on.
- Episode numbers in the feed keep counting (013, 014...). Each episode's `meta.json` also gets `"series"` (MM, RI, DC, SP, FI, OD), `"series_no"` and `"level"` (1 to 5), so each series can become its own feed later. This needs a small writer and feed change (ask Ehsan first).
- Show notes: transcript and sources for every episode. On the Desk lessons also get labelled diagrams or screenshots from free, public tools.

## 5. Series 1: Markets and Money (MM), the main course
The v4 course, in v4 order, with block numbers unchanged. Slots A and B. Every lesson gets one real sourced example (the writer picks it unless named). Lesson lists for W2 to W36 are as in v4; only additions are written out here. Blocks that were themes in v4 are now numbered.

**Level 1 Beginner** (Phase 0, W2 to W9): Phase 0 (done, eps 001 to 005). W2 Money and time (lessons 1 to 6 done in eps 006 to 011; 7 Distributions and 8 Correlation, covariance, beta are next). W3 Statistics that investors use. W5 Risk and return. W6 Clients, minds and ethics I. W7 How markets really work. W8 Economics I. W9 Economics II and the players.

**Level 2 Intermediate** (W10 to W32, W36; CFA Level I and FRM Part I depth): W10 and W11 Reading company accounts. W12 Corporate finance. W13 Ethics II and why risk management exists. W14 Cash and money markets. W15 Derivatives I. W16 to W18 Bonds I to III. W19 Options I. W20 Bonds IV. W21 Swaps and credit derivatives. W22 Bond portfolios. W23 Equities I, plus three lessons from the fund-manager plan: 9 Japan (governance reform, NISA). 10 China, India and emerging Asia. 11 Currency in equity returns. W24 Equities II: valuation. W25 Equities III: return drivers, plus: 9 Sum of the parts. 10 The "football field" of valuations. 11 Building a coverage list. 12 Catalysts and exit conditions. 13 The one-page investment thesis. 14 The two-minute stock pitch. W26 Equity portfolios. W27 to W28 Real estate and real assets. W29 to W30 Commodities and gold. W31 to W32 Currencies. W36 Digital assets.

**Level 3 Professional** (W33 to W35, W37 to W50; CFA Level II and FRM Part II depth):
W33 Options II: the Greeks, W34 Volatility, W35 Derivatives in portfolios: as v4.

**W37 to W38 Private markets** [L1, PMk, F2]: 1 GP/LP structures and fund terms. 2 The investment process, sourcing to exit. 3 Buyouts and LBO logic. 4 Venture and growth equity. 5 Private debt and direct lending. 6 Special situations and distressed. 7 Private real estate funds. 8 Infrastructure funds. 9 The J-curve. 10 IRR vs TVPI and DPI. 11 Valuation and smoothing in private funds. 12 Secondaries and co-investments. 13 Fees and carried interest. 14 Due diligence on a private fund. 15 Private credit risks today. 16 Review.

W39 Hedge funds: as v4.

**Phase 3. How assets interact**
**W40 Interactions**: 1 Correlations that change. 2 Stock-bond correlation regimes. 3 The dollar and everything else. 4 Real rates and gold. 5 Oil and inflation. 6 Credit vs equity: one company, two views. 7 Risk-on and risk-off. 8 Liquidity and central banks.
**W41 Crises**: 1 October 1987. 2 1998: Russia, emerging markets and LTCM revisited. 3 2000: the dot-com bust. 4 2008. 5 March 2020, the dash for cash. 6 2022: stocks and bonds fall together. 7 2023: the banking stress, an overview from SVB (10 Mar) to Credit Suisse (19 Mar); the liquidity mechanics come in W49. 8 When diversification failed, and why.
**W42 to W43 Capital market expectations** [L3, L2]: 1 The framework. 2 Why forecasting from history is hard. 3 Macro inputs. 4 Growth and potential GDP. 5 The business cycle and policy in forecasts. 6 Forecasting bond returns. 7 Forecasting equity returns. 8 Approaches to the equity risk premium. 9 Forecasting real estate returns. 10 Forecasting currencies. 11 Regimes and scenario thinking. 12 Volatility and correlation forecasts. 13 Building a multi-asset view. 14 Published long-term assumptions compared. 15 A full worked example. 16 Review.

**Phase 4. Risk management** [FRM] (these blocks are also tagged RI, so the public Risk and Insurance series can include them)
**W44 Foundations** [F1]: 1 Risk governance and risk appetite. 2 The three lines model. 3 Enterprise risk management. 4 Risk data aggregation and reporting (BCBS 239). 5 Credit risk transfer. 6 Risk-adjusted performance measurement. 7 The 2007 to 2009 crisis through a risk lens. 8 Review.
**W45 Bank capital and regulation** [F1, F2]: 1 Basel I and II. 2 Basel III: capital. 3 Leverage ratio and buffers. 4 Economic vs regulatory capital. 5 RAROC. 6 Stress testing basics. 7 Climate risk as a financial risk. 8 Review.
**W46 Market risk** [F1, F2]: 1 VaR: historical simulation. 2 VaR: parametric. 3 VaR: Monte Carlo. 4 Expected shortfall and coherence. 5 Backtesting VaR. 6 Extreme value theory. 7 Stress tests and scenarios. 8 Correlation and copulas. 9 FRTB.
**W47 Credit risk** [F2]: 1 Expected and unexpected loss. 2 Credit VaR. 3 Portfolio credit and default correlation. 4 Counterparty exposure. 5 xVA I: CVA. 6 xVA II: DVA, FVA, KVA in plain words. 7 Securitization risk. 8 Bank stress testing.
**W48 Operational risk and resilience** [F2]: 1 The op-risk framework. 2 Cyber risk. 3 Third parties and DORA (EU, from 17 Jan 2025). 4 Fraud and AML. 5 Model risk and validation. 6 Business continuity. 7 Op-risk capital. 8 Review.
**W49 Liquidity and treasury risk** [F2]: 1 Funding vs market liquidity. 2 LCR and NSFR. 3 Liquidity stress tests. 4 Contingency funding plans. 5 Funds transfer pricing. 6 Asset-liability management. 7 Fund liquidity tools: swing pricing, gates, notice periods. 8 Case: Northern Rock. 9 Case: SVB in depth: deposits, duration and the run (W41 gave the overview).
**W50 Risk in investment management** [F2]: 1 Factor risk models. 2 Risk budgeting. 3 Active risk and the information ratio. 4 Risk monitoring. 5 Risk due diligence on managers. 6 Asset liquidity. 7 Current issues I: AI and private credit. 8 Current issues II: geopolitics and government debt.

**Level 4 Expert** (W51 to W60; CFA Level III depth)
**W51 Clients** [L3]: 1 The IPS in depth. 2 Defined benefit pensions. 3 Endowments and foundations. 4 Sovereign wealth funds. 5 Insurers as clients. 6 Private wealth and goals-based planning. 7 LDI revisited. 8 Behavioural finance in client work.
**W52 Asset allocation** [L3]: 1 Strategic allocation. 2 Limits of mean-variance. 3 Black-Litterman. 4 Risk parity. 5 Tactical allocation. 6 Rebalancing. 7 Constraints and taxes. 8 Alternatives in the allocation.
**W53 Trading and execution** [L3]: 1 Market microstructure. 2 Algorithms: VWAP, TWAP, implementation shortfall. 3 Transaction cost analysis. 4 Best execution (MiFID II). 5 Electronic bond and FX markets. 6 Choosing a trade strategy: urgency vs impact. 7 A day on a trading desk. 8 Review.
**W54 Performance** [L3]: 1 Return attribution. 2 Fixed-income attribution. 3 Risk attribution. 4 Appraisal measures. 5 GIPS. 6 Manager selection. 7 Fee structures. 8 Review.
**W54b Investment data** (fund-manager plan): 1 Holdings, positions and transactions data. 2 How official fund returns (NAV) are calculated. 3 Risk and portfolio platforms such as Aladdin, and how an order flows through them (OMS and EMS basics are in On the Desk OD-12). 4 Data quality in an investment firm.
**W55 Cases and the Asset Manager Code** [L3]: 1 Sovereign fund case. 2 Pension fund case. 3 Family office case. 4 Endowment case. 5 The Asset Manager Code. 6 Standards application cases I. 7 Standards application cases II. 8 Review.
**W56 Quant and modern tools** [L1, L2, F1]: 1 Machine learning in finance. 2 Big and alternative data. 3 AI and LLMs in investing. 4 Python and spreadsheets for analysts. 5 Free data sources. 6 Backtesting done right. 7 Reading filings with AI, and checking it. 8 A bond pricer and a backtest with AI as coding partner. 9 Why ML signals fail. 10 The AI operating model of a firm. 11 AI governance and model risk.
**W57 to W58 Leading a firm** [Lead]: 1 Economics of asset management: AUM, fees, margins. 2 The passive shift and fee pressure. 3 Distribution. 4 Client service. 5 Product design. 6 Investment committees. 7 Risk culture. 8 Compliance. 9 People and talent. 10 Technology and operations. 11 M&A among asset managers. 12 Boards and governance. 13 Crisis leadership. 14 Founding an asset manager I: from first fund to first outside client. 15 Founding an asset manager II: scaling, partners, succession. 16 Review.
**W59 to W60 Career and exams**: 1 CFA and FRM paths and how this course maps to them. 2 Roles and firm types. 3 The experienced-hire career-change story. 4 Networking plan. 5 CV and LinkedIn. 6 The stock pitch. 7 The macro pitch. 8 A house view on markets. 9 Technical questions I. 10 Technical questions II. 11 Behavioural questions. 12 Big 4 and consulting interviews: the process and a timed case (builds on the Founder to Investor cases). 13 The mock superday. 14 Full mock interview I. 15 Full mock interview II. 16 A 12-month plan.

**Level 5 Master (stream after the course)**: one research paper or official report a week, reviewed in plain English (for example central bank financial stability reports, BIS papers, the CFA Institute Research Foundation); the yearly debates (active vs passive, the equity risk premium, private markets valuations, the stock-bond correlation); "teach it back" episodes where Ehsan explains and the episode checks him.

## 6. Series 2: Risk and Insurance (RI), Thursday C
The asset and investment manager's view (Ehsan, 29 Nov): how insurers and pension funds think about liabilities, and what that means for what they buy. Not actuarial exam level. FRM content stays in the main course (W44 to W50) and is tagged RI for publishing.

**27 Dec 2026:** the ten-part detour Inside Insurance (UW, `underwriting/PLAN.md`, 4 to 15 Jan 2027) touches some of these ideas from the insurer's side. All lessons below still play; where UW taught an idea, they recap it briefly and use a new example.

| # | Lesson | Real example (name and year only; numbers checked at writing) |
|---|---|---|
| **Level 1 Beginner** (opens after W9) | | |
| RI-01 | Insurance in plain words: pooling risk, the law of large numbers | Lloyd's of London, from Edward Lloyd's coffee house (1680s) |
| RI-02 | How an insurer makes money: premiums, claims and the float | Berkshire Hathaway's insurance float (Buffett's shareholder letters) |
| RI-03 | The combined ratio: underwriting profit vs investment income | Munich Re annual report: combined ratio by segment |
| RI-04 | Life vs non-life vs health: short and long promises | Allianz segments (property-casualty, life/health, asset management) |
| RI-05 | Pension funds: defined benefit vs defined contribution | The Dutch pension reform (Future of Pensions Act, Wtp, in force 1 Jul 2023) |
| RI-06 | Why insurers and pension funds are huge bond buyers | EIOPA insurance statistics: what EU insurers hold |
| **Level 2 Intermediate** (opens after W17) | | |
| RI-07 | Mortality and longevity risk: why living longer is a risk | Human Mortality Database; Destatis life tables |
| RI-08 | Reserves: money set aside for future claims; releases and strengthening | Lloyd's asbestos and pollution losses and Equitas (1996) |
| RI-09 | Reinsurance: the insurers' insurers | Hurricane Katrina (2005) losses shared with reinsurers (Swiss Re sigma) |
| RI-10 | Catastrophe bonds and insurance-linked securities | World Bank cat bond for Mexico (Aug 2017), paid out after the Chiapas earthquake of 7 Sep 2017 |
| RI-11 | Matching assets to liabilities: why low rates hurt life insurers | Germany's additional interest reserve for life insurers (Zinszusatzreserve, from 2011; reformed 2018) |
| RI-12 | Solvency II: three pillars, the capital requirement, the solvency ratio | Solvency II in force from 1 Jan 2016 (EIOPA) |
| **Level 3 Professional** (opens after W24) | | |
| RI-13 | Reading an insurer's annual report: combined ratio, solvency ratio, investment yield | Allianz annual report |
| RI-14 | Solvency II capital charges by asset class, and the matching adjustment: why insurers buy what they buy | EIOPA standard formula; the PRA's matching adjustment rules |
| RI-15 | IFRS 17: the new insurance accounting and the contractual service margin | IFRS 17 effective 1 Jan 2023; an insurer's restated 2022 figures |
| RI-16 | Guarantees hidden in policies | Equitable Life and its guaranteed annuity rates (closed to new business Dec 2000) |
| RI-17 | Pension funding: funding ratio and the discount-rate debate | Research on US public pension discount rates (Novy-Marx and Rauh, 2011) |
| RI-18 | Pension risk transfer: buy-ins, buyouts, longevity swaps | General Motors and Verizon pension transfers to Prudential (2012) |
| RI-19 | Valuing insurers: price-to-book, return on equity, embedded value; why not EV/EBITDA | Munich Re or Hannover Re annual report and investor-day slides |
| RI-20 | AIG 2008: the insurer whose trouble was not insurance | AIG Financial Products, CDS and collateral calls (2008) |
| **Level 4 Expert** (opens after W52) | | |
| RI-21 | Private equity-owned life insurers and private credit | Apollo and Athene (merger completed 1 Jan 2022) |
| RI-22 | Insurers vs banks: two capital rulebooks, two ways to invest | Solvency II vs Basel III; Solvency UK, phased in from 31 Dec 2023 to 31 Dec 2024 |
| RI-23 | Climate and catastrophe risk for investors | Hurricanes Harvey, Irma and Maria (2017) and the ILS market |
| RI-24 | When policyholders run: lapse and liquidity risk | Executive Life seized by California regulators (1991) |
| RI-25 | Investment committee: an insurer's asset allocation under Solvency II | EIOPA data and Allianz's investment portfolio disclosure |
| RI-26 | Review and mock interview: insurance asset management roles | Questions built on RI-01 to RI-25 |
**Level 5 Master (stream)**: longevity research, PE-backed insurers (IMF and BIS reports), Bermuda reinsurance, climate stress tests (EIOPA), pension system design debates.

## 7. Series 3: Deals and Corporate Finance (DC), Monday C, "deal of the week"
Every lesson is told through one real deal. Level 1 is deal stories in plain words, so the format starts at once (Ehsan chose deal of the week first); the technical levels wait for the main-course blocks they need. This is one change from the plan's order, which said the series starts after valuation; now only its technical levels do.

| # | Lesson | The deal |
|---|---|---|
| **Level 1 Beginner** (open now) | | |
| DC-01 | What a deal is, and why companies buy companies | Disney buys Pixar (2006) |
| DC-02 | An IPO: a company sells shares to the public | Saudi Aramco IPO (December 2019) |
| DC-03 | A merger that failed | AOL and Time Warner (announced 2000) |
| DC-04 | A merger that worked | Exxon and Mobil (completed 1999) |
| DC-05 | Who is in the room: boards, bankers, lawyers, regulators, shareholders | Microsoft buys Activision Blizzard (announced 2022, closed 2023) |
| DC-06 | Private equity in plain words | KKR and RJR Nabisco (1988 to 1989) |
| DC-07 | Venture capital in plain words | Sequoia and Kleiner Perkins invest in Google (1999) |
| DC-08 | Spin-offs and break-ups | General Electric splits into three (2023 to 2024) |
| **Level 2 Intermediate** (opens after W12) | | |
| DC-09 | The M&A process step by step: approach, NDA, due diligence, signing, closing | Microsoft and Activision, the timeline |
| DC-10 | Paying with cash, shares or both: who carries the risk | Broadcom buys VMware (announced May 2022, closed Nov 2023) |
| DC-11 | Synergies: cost vs revenue, and why they often fail to appear | Daimler-Benz and Chrysler (1998) |
| DC-12 | Hostile bids and defences | Kraft and Cadbury (2009 to 2010) |
| DC-13 | Competition authorities can say no | EU blocks Siemens and Alstom (2019) |
| DC-14 | Raising capital: rights issues and bonds | Rolls-Royce rights issue and bonds (2020) |
| DC-15 | IPO mechanics: bookbuilding, pricing, lock-ups, the greenshoe | Facebook IPO (May 2012) |
| DC-16 | Joint ventures and alliances | Sony Ericsson (2001 to 2012) |
| DC-17 | Capital allocation: reinvest, buy, or pay out | Apple's capital return program (from 2012) |
| **Level 3 Professional** (opens after W25) | | |
| DC-18 | Comparable companies in depth | European luxury peers (LVMH, Hermès, Kering) from their annual reports |
| DC-19 | Precedent transactions and control premiums | The premium Microsoft paid for Activision |
| DC-20 | Goodwill and purchase price allocation: what the buyer's balance sheet shows after a deal | Microsoft's annual report after Activision (fiscal 2024) |
| DC-21 | Earnings accretion and dilution: the logic | Disney buys 21st Century Fox assets (2019) |
| DC-22 | The three-statement model: how the pieces link | Model built from Adidas's annual report (valuation lab) |
| DC-23 | Restructuring and bankruptcy: who gets paid | Hertz Chapter 11 (2020 to 2021) |
| DC-24 | When a giant fails: creditors across borders | Evergrande winding-up order (Hong Kong, January 2024) |
| DC-25 | Boards, fairness opinions and the duty to get the best price | Revlon court case (Delaware, 1986) |
| DC-26 | Valuing banks in a deal | UBS takes over Credit Suisse (March 2023) |
| **Level 4 Expert** (opens after W39) | | |
| DC-27 | The leveraged buyout in depth | Blackstone buys Hilton (2007) |
| DC-28 | Leveraged finance: loans, high yield, covenant-lite | The Twitter buyout debt the banks could not sell (2022) |
| DC-29 | Merger arbitrage from the deal side | Microsoft and Activision: the spread over 21 months |
| DC-30 | Private equity value creation, and when it destroys value | Toys "R" Us: buyout 2005, bankruptcy 2017 |
| DC-31 | Exits: trade sale, IPO, secondary buyout, re-listing | Burger King: 3G buyout 2010, partial exit by re-listing through Justice Holdings (2012) |
| DC-32 | Venture terms: liquidation preference, anti-dilution, IPO ratchets | Square's IPO prospectus (2015): the Series E ratchet |
| DC-33 | Cap tables and dilution across rounds | Airbnb's IPO prospectus (2020) |
| DC-34 | Down rounds and unicorn markdowns | Stripe's 2023 round below its 2021 valuation; Klarna 2022 (from FI-19) |
| DC-35 | Cross-border deals and national security review | Nippon Steel and US Steel (2023 to 2025) |
| DC-36 | When due diligence misses | HP buys Autonomy (2011) and the write-down (2012) |
| DC-37 | Hidden liabilities in a deal | Bayer buys Monsanto (2018) and the glyphosate lawsuits |
| DC-38 | Activists and capital allocation | Carl Icahn and Apple's buybacks (2013) |
| DC-39 | Investment committee: approve or reject a real past deal, then the outcome | One deal from DC-01 to DC-38, judged with what was known then |
**Level 5 Master (stream)**: live deals from filings and press releases; research on whether acquirers win; PE performance debates (Kaplan and Schoar; Phalippou); continuation funds and NAV loans.

## 8. Series 4: Sector Passport (SP), Wednesday and Saturday C
Twelve sectors. Each gets four lessons across the levels: L1 how it makes money, L2 its key numbers and cycle, L3 how to value it and what moves the stock, L4 the expert debate. All level 1 and 2 lessons run first, then level 3, then level 4. The real company is named per lesson.

**Level 1 Beginner and Level 2 Intermediate** (open after W11)
| # | Sector | L1: how it makes money (example) | # | L2: key numbers and cycle (example) |
|---|---|---|---|---|
| SP-01 | Software | Subscriptions and recurring revenue (Adobe moves to Creative Cloud, 2013) | SP-13 | ARR, churn, net revenue retention (SAP annual report: cloud backlog) |
| SP-02 | Semiconductors | Design vs manufacturing: fabless and foundry (Nvidia and TSMC) | SP-14 | Capex, utilisation, the chip cycle (memory downturn 2022 to 2023, Micron reports) |
| SP-03 | Internet and media platforms | Selling attention: ads vs subscriptions (Alphabet's search ads; Netflix) | SP-15 | Users, engagement, revenue per user (Netflix shareholder letters; Meta 10-K for FY2023 or earlier) |
| SP-04 | Consumer staples | Brands that sell everyday goods (Nestlé) | SP-16 | Volume vs price, organic growth (Unilever's results: price vs volume, 2022 to 2023) |
| SP-05 | Retail and luxury | Stores, stock and fashion speed (Inditex/Zara) | SP-17 | Like-for-like sales, margins, inventory (LVMH annual report: organic growth by division) |
| SP-06 | Oil and gas | Upstream, midstream, downstream (Shell's segments) | SP-18 | Reserves, break-even oil price, refining margins (Shell or BP results in 2022) |
| SP-07 | Mining and commodity producers | Digging, costs and a price you can't set (BHP) | SP-19 | Cost curves and capex cycles (iron ore and Rio Tinto results) |
| SP-08 | Industrials and autos | Machines, cars and order books (Siemens) | SP-20 | Order backlog, operating leverage, the EV shift (Volkswagen and Tesla deliveries) |
| SP-09 | Healthcare and pharma | Patents, trials and blockbusters (Novo Nordisk and GLP-1 drugs) | SP-21 | Pipeline, patent cliffs, pricing rules (Roche annual report; US drug price negotiation, Inflation Reduction Act 2022) |
| SP-10 | Banks | Borrow short, lend long (Deutsche Bank's businesses) | SP-22 | Net interest margin, loan losses, CET1 ratio (JPMorgan annual report) |
| SP-11 | Real estate (listed) | Rent, valuations and debt (Vonovia) | SP-23 | Occupancy, rent growth, debt maturities (Vonovia annual report, 2022 to 2023) |
| SP-12 | Utilities and telecom | Regulated returns and networks (E.ON; Deutsche Telekom) | SP-24 | Regulated asset base, grid capex, debt (E.ON annual report: Energy Networks; Bundesnetzagentur) |

**Level 3 Professional** (opens after W29-30)
| # | Sector | How to value it and what moves the stock (example) |
|---|---|---|
| SP-25 | Software | EV/sales, "Rule of 40", stock-based pay (Microsoft or SAP) |
| SP-26 | Semiconductors | Valuing through the cycle (ASML: order book and export rules) |
| SP-27 | Internet and media platforms | Profit after stock-based pay; buybacks (Alphabet 10-K) |
| SP-28 | Consumer staples | Steady cash flows, P/E vs bond yields (Nestlé, 2023 to 2024) |
| SP-29 | Retail and luxury | Brand premium and China exposure (LVMH or Kering results) |
| SP-30 | Oil and gas | Valuing on cash flow at futures-curve prices; buybacks (ExxonMobil) |
| SP-31 | Mining | NAV models and commodity price decks (Glencore) |
| SP-32 | Industrials and autos | Margins through the cycle; sum of the parts (Siemens and Siemens Healthineers) |
| SP-33 | Healthcare and pharma | Risk-adjusted pipeline value (Roche's tiragolumab late-stage trial setback, 2022) |
| SP-34 | Banks | Price-to-book and return on tangible equity (European banks 2023 to 2024) |
| SP-35 | Real estate | NAV vs earnings; cap rates, LTV and FFO in a listed landlord (Vonovia's 2022 to 2023 write-downs) |
| SP-36 | Utilities and telecom | Regulated asset base valuation; dividends (National Grid rights issue 2024) |

**Level 4 Expert** (opens after W37-38)
| # | Sector | The expert debate (example) |
|---|---|---|
| SP-37 | Software | Will AI eat software margins? (SAP annual report and margin guidance, as of date) |
| SP-38 | Semiconductors | Concentration and geopolitics (TSMC; US CHIPS Act 2022) |
| SP-39 | Internet and media platforms | Platform rules: the EU Digital Markets Act (gatekeepers designated 2023) |
| SP-40 | Consumer staples | GLP-1 drugs and snack brands (Nestlé's Vital Pursuit range, 2024) |
| SP-41 | Retail and luxury | Online vs stores (Zalando; Galeria's three insolvencies, 2020 to 2024) |
| SP-42 | Oil and gas | Energy transition and stranded assets (IEA World Energy Outlook) |
| SP-43 | Mining | Critical minerals and supply security (EU Critical Raw Materials Act 2024) |
| SP-44 | Industrials and autos | China's EV makers vs European incumbents (BYD; EU tariffs on Chinese EVs 2024) |
| SP-45 | Healthcare and pharma | Weight-loss drugs and the patent cliff (Novo Nordisk and Eli Lilly) |
| SP-46 | Banks | Private credit vs banks (IMF Global Financial Stability Report, April 2024) |
| SP-47 | Real estate | Offices after 2020 (builds on the W27 to W28 case) |
| SP-48 | Utilities and telecom | Who pays for the grid and for 5G (Bundesnetzagentur decisions) |
**Level 5 Master (stream)**: one sector deep dive a month from fresh annual reports; "one shock, five chairs" episodes on real events.

## 9. Series 5: Founder to Investor (FI), Tuesday C
Ehsan's marketing and consulting lens: how a business is built, sold and funded, and how an investor judges it. Consultant's cases use real public data; where the company is hypothetical, the market data is real.

| # | Lesson | Real example |
|---|---|---|
| **Level 1 Beginner** (open now) | | |
| FI-01 | Business models: who pays, for what, how often | Spotify: free with ads vs paid subscription |
| FI-02 | Consultant's case 1: market sizing ("How many public EV chargers does Germany need?") | KBA vehicle registrations; Bundesnetzagentur charging-point register |
| FI-03 | Unit economics: cost to win a customer vs what the customer is worth | Blue Apron's IPO prospectus (2017) |
| FI-04 | Consultant's case 2: why are profits falling? (a regional bakery chain) | Destatis producer prices for flour and energy, 2022 |
| FI-05 | Pricing power | Netflix price rises and subscriber numbers (shareholder letters) |
| **Level 2 Intermediate** (opens after W11) | | |
| FI-06 | Brand as an asset that the balance sheet doesn't show | Coca-Cola: brand value vs book value |
| FI-07 | Consultant's case 3: market entry ("Should a German drugstore chain enter Poland?"), then the real answer | dm-drogerie markt's first Polish store (April 2023); Rossmann in Poland since 1993 |
| FI-08 | Go-to-market: sales-led vs product-led growth | Atlassian |
| FI-09 | Brand to balance sheet 1: a price rise | Procter & Gamble's price increases (2022) |
| FI-10 | Consultant's case 4: pricing ("A streaming service wants to raise prices: by how much?") | Spotify's 2023 price rise (company announcement and results) |
| FI-11 | Brand to balance sheet 2: when a brand decision backfires | Bud Light (2023) in AB InBev's results |
| FI-12 | Brand to balance sheet 3: loyalty programs and the cash they hold | Starbucks Rewards: stored-value cards as a liability (10-K) |
| FI-13 | Marketing return: what really pays back | Airbnb shifts from performance to brand marketing (shareholder letters, 2020 to 2022) |
| FI-14 | Starting a company in Germany: GmbH, UG, founders' agreements | GmbH Act: minimum share capital 25,000 euros |
| **Level 3 Professional** (opens after W24) | | |
| FI-15 | Funding rounds: pre-seed to growth, and dilution | Airbnb's funding history (IPO prospectus 2020) |
| FI-16 | The investment story: what investors look for in a pitch | Airbnb's IPO prospectus (2020): "Our story" and the founders' letter |
| FI-17 | Consultant's case 5: commercial due diligence for a PE buyer ("a German fitness chain") | DSSV and Deloitte German fitness market study |
| FI-18 | How VCs judge a startup: team, market, traction, metrics | Sequoia's own published guidance on business plans |
| FI-19 | Valuing a startup: the VC method, and why DCF struggles | Klarna's 2022 funding round |
| FI-20 | Consultant's case 6: growth strategy ("double revenue in five years") | Beiersdorf annual report: segment and regional data |
| FI-21 | Marketing numbers in company filings: users, subscribers, revenue per user | Spotify annual report (MAUs, premium subscribers, ARPU) |
| **Level 4 Expert** (opens after W38) | | |
| FI-22 | Valuing a brand: relief from royalty, and brand write-downs | Kraft Heinz writes down Kraft and Oscar Mayer brands (February 2019) |
| FI-23 | Founder, CEO, board: governance in a fast-growing company | WeWork and Adam Neumann (2019) |
| FI-24 | Hype and fraud: what an investor should have checked | Theranos (2015 to 2018) |
| FI-25 | Founder exits: trade sale, IPO, PE | Zalando IPO (2014) |
| FI-26 | Consultant's case 7: the PE case interview, full length | Vet clinic roll-ups (IVC Evidensia, EQT-backed) |
| FI-27 | Investment committee: a consumer brand under PE ownership, judged with what was known then | Birkenstock: L Catterton deal (2021) and IPO (2023) |
| FI-28 | Review and mock interview: consulting and PE interviews | Questions built on FI-01 to FI-27 |
**Level 5 Master (stream)**: brand and marketing research (marketing-finance link studies), live consumer IPOs, Ehsan's own consulting experience told as anonymised teaching cases.

## 10. Series 6: On the Desk (OD), Friday C
Platforms, trading and real trades. Teaches how to judge tools and brokers, never which one to pick. Show notes carry labelled diagrams or screenshots from public sources and free tools.

| # | Lesson | Real example |
|---|---|---|
| **Level 1 Beginner** (open now) | | |
| OD-01 | What a market screen shows: price, bid and ask, volume, chart | SAP's quote page on Xetra (Deutsche Börse) |
| OD-02 | Free tools that pros also use: FRED, ECB Data Portal, Bundesbank, TradingView, Koyfin, OpenBB | Pulling the 10-year Bund yield from the Bundesbank |
| OD-03 | Terminals: what Bloomberg and LSEG Workspace are and who uses them | Their public product pages; price quoted "as of" date |
| OD-04 | Choosing a broker: costs, market access, custody, safety, regulation | BaFin's consumer guidance; German investor compensation scheme (EdW) |
| OD-05 | How an exchange day runs: auctions and continuous trading | Xetra opening and closing auctions |
| **Level 2 Intermediate** (opens after W7) | | |
| OD-06 | Retail brokers and payment for order flow | GameStop and Robinhood (January 2021); banned EU-wide from 30 June 2026, when national exemptions such as Germany's ended (MiFIR Art. 39a) |
| OD-07 | Prime brokers: financing, lending and custody for hedge funds | Lehman Brothers International (Europe), 2008: client assets stuck in administration |
| OD-08 | A real trade walk-through: buying an ETF, from order to settlement, with costs | A broad world-equity ETF on Xetra (T+2 in the EU until the T+1 move on 11 Oct 2027) |
| OD-09 | Paper trading: set-up and rules (made-up portfolio) | TradingView's paper-trading help pages |
| OD-10 | Bloomberg's daily functions in words: description, chart, financials, world indices, economic calendar | Bloomberg's public help pages; a real data-release day |
| OD-11 | Bloomberg vs LSEG Workspace vs FactSet vs S&P Capital IQ: who uses which | Vendors' product pages; LSEG annual report (Data & Analytics) |
| **Level 3 Professional** (opens after W26) | | |
| OD-12 | OMS and EMS: the life of an institutional order | BlackRock Aladdin; State Street's Charles River (public descriptions) |
| OD-13 | How bonds trade: dealers, RFQ, electronic platforms | Tradeweb and MarketAxess (annual reports) |
| OD-14 | Block trades and information leaks | SEC case against Morgan Stanley over block trading (12 January 2024) |
| OD-15 | Market and reference data: tickers, ISINs, LEIs, and why bad data costs money | GLEIF (the LEI system) and ISIN agencies |
| OD-16 | When the machine breaks: trading errors | Knight Capital (1 August 2012) |
| OD-17 | Fat fingers and kill switches | Citigroup's European "flash crash" (2 May 2022), fined by the PRA and FCA (May 2024) |
| OD-18 | Practice-trade review 1 (made-up portfolio, no personal data) | Paper trades on the OD-09 rules |
| **Level 4 Expert** (opens after W53) | | |
| OD-19 | Measuring trading cost: implementation shortfall on a real trade | Perold's "The Implementation Shortfall" (1988) |
| OD-20 | Best execution in practice | ESMA guidance on best execution |
| OD-21 | How a big investor runs its trading | NBIM annual report (trading and transaction costs) and its market-structure submissions |
| OD-22 | Dark pools and market structure debates | SEC and New York settlement with Barclays over its dark pool (2016) |
| OD-23 | A crisis day on the desk | US Treasury market in March 2020 and the Fed's purchases |
| OD-24 | Practice-trade review 2, and desk interview questions | Paper trades on the OD-09 rules |
| OD-25 | Mock interview: trader and dealing-desk roles | Questions built on OD-01 to OD-24 |
**Level 5 Master (stream)**: market structure research and regulator reports (ESMA, SEC, FCA), the EU T+1 move (11 Oct 2027) as it happens.

## 11. Calendar (first estimate; `SCHEDULE.csv` has every lesson's date)
Assumes the switch on Thu 3 Dec 2026 (v4 runs from 30 Nov to 2 Dec; moved from Mon 7 Dec by Ehsan on 2 Dec; the end date is unchanged), 15 review-only buffer days (24 to 26 Dec, 31 Dec, 1 Jan, Good Friday and Easter Monday 2027, and the last Sunday of each month), a valuation lab on the first Sunday of each month once W25 is done (April to August 2027), the gates and the 3-a-week cap. A simulation script placed every lesson; dates move if Ehsan pauses, if an episode is blocked, if the load check slows the pace, or if the switch comes later.

| Month | Main course (A, B, and C when no series is open) | C slot: series lessons and labs |
|---|---|---|
| 30 Nov to 31 Dec 2026 | W2 #7 to W10 (52, incl. v4 30 Nov to 2 Dec) | OD 11, DC 7, FI 5 |
| Jan 2027 | W10 to W16 (52) | SP 10, FI 7, RI 6, DC 4 |
| Feb 2027 | W16 to W22 (47) | SP 12, RI 6, DC 6, FI 2 |
| Mar 2027 | W22 to W27-28 (57) | FI 7, RI 6, DC 3, OD 3, SP 2 |
| Apr 2027 | W27-28 to W35 (55) | SP 9, DC 6, OD 4, RI 2, lab 1 |
| May 2027 | W35 to W42-43 (59) | SP 10, FI 7, DC 5, lab 1 |
| Jun 2027 | W42-43 to W50 (65) | DC 8, SP 5, lab 1 |
| Jul 2027 | W50 to W57-58 (66) | OD 7, RI 6, lab 1 |
| Aug 2027 | W57-58 to W59-60 (23) | lab 1 |

When each series finishes level 4: Founder to Investor about 28 May 2027, Sector Passport about 11 June, Deals about 16 June, Risk and Insurance about 17 July, On the Desk about 26 July (its level 4 waits for W53). Once a series finishes, its C slots go back to the main course, so the main course speeds up in June and July.

What the gates do to the pattern (honest): deal of the week plays on 17 of the 27 Mondays up to mid-June (the others wait for a gate or the cap); all 7 consultant's cases fall on Tuesdays. Risk and Insurance pauses for about three months (April to July) and On the Desk for about three months (January to March, and April to July), because their next levels need main-course blocks first. In the gaps, slot E keeps their lessons alive.

**End of levels 1 to 4: about 9 August 2027.** With a 2 to 4 week summer break, or a few months at the slower pace, that lands at late August to September 2027, in line with the approved plan (about September 2027). Level 5 streams start after that.

## 12. Size and honesty
- Lessons to level 4: 12 already taught (eps 001 to 012) + 476 main-course lessons still to teach (v4 plus the numbered W37 to W60 blocks and fund-manager additions) + 166 new series lessons (SP 48, DC 39, FI 28, RI 26, OD 25) = **about 654 lessons**, plus 5 valuation labs, a review (D) every day and a spaced review (E) every weekday.
- The new series add 166 lessons, fewer than the plan's first estimate of about 200: each sector got 4 lessons instead of 6, and overlaps with the main course (insurer accounts W11, M&A W12, private markets W37 to W38, trading W53, Aladdin W54b) are taught once at each depth instead of twice.
- Audio builds understanding and interview answers. Levels 3 and 4 also need practice: the monthly valuation lab, written cases and, for exams, the official question banks (CFA Institute: over 300 hours per level on average; GARP: about 275 hours for FRM).
- Breadth vs depth: six series is a lot of breadth. Markets and Money is the major series (about three quarters of new lessons); the others are minors with 25 to 48 lessons each. The monthly load check (section 2) is the brake.
- Master needs the real world: real work, published analysis (Myth vs Math helps) and people in the industry.
- Some sector data sits behind paywalls; those lessons use free sources (annual reports, regulators, statistics offices) and say so.

## 13. What the writer needs before the switch (ask Ehsan first)
1. WRITER.md: 5 weekday episodes (slot E), the new D and E review rules, C-slot rotation with gates and the 3-a-week cap, the valuation lab, series fields in meta.json, `REVIEW_LOG.md` for misses, the primer and no-forward-link rules.
2. CURRICULUM.md replaced by this file and `SCHEDULE.csv` added to the repo; STATUS.md "Next episodes" updated.
3. Feed: unchanged (one feed). Separate public feeds per series are a later, separate decision.
4. Run time: 5 episodes a night instead of 4 means about 25 percent more writing, critic and voice time; the run starts 00:17 Berlin and must finish by about 05:00.

## 14. Instrument Atlas (added 30 Nov 2026, Ehsan)
Every investment instrument, down to the details, as a ~4-minute card at the end of slot E (Mon to Fri) from Thu 3 Dec 2026 (moved from Mon 7 Dec on 2 Dec), plus a weekly Mystery term sheet on Fridays once W21 is taught. 232 cards in 17 families, each gated on the main-course block that teaches its parts; ends about 27 Oct 2027. Plan and rules: `atlas/ATLAS_PLAN.md`; order: `atlas/ATLAS_SCHEDULE.csv`; critic: `atlas/CRITIC_REPORT_atlas.md` (PASS after 2 rounds). Writer rules: WRITER.md section 2.

## Change log after critic round 1 (29 Nov, `CRITIC_REPORT_v5.md`: 1 FAIL, 33 FIX, 7 ADD)
- Facts: RWE replaced by E.ON as the regulated-grid example; Mexico cat bond names the Chiapas quake (7 Sep 2017); Solvency UK phased dates; Galeria not "ended"; Vonovia 2022 to 2023; Square's Series E ratchet replaces WeWork for venture terms; Burger King as a re-listing; NBIM sources; Munich Re's own reports replace analyst coverage; Airbnb prospectus replaces the unofficial pitch deck; Meta ARPU year; dm's real 2023 Poland entry.
- Order: RI L3 now after W24 and RI L4 after W52; Solvency II moved before the insurer annual-report lesson; brand-as-asset moved after W11; LBO, leveraged finance and merger arbitrage moved to DC level 4 (after W39); SP level 3 after W29-30 and level 4 after W37-38; LTV and FFO moved from SP L2 to SP L3; Archegos removed from OD-07 (it stays in W21); Aladdin taught once (W54b), OD-15 is now market and reference data; no forward links (FI-19, DC-34); SVB overview vs depth split; consulting and founder lessons in W57 to W60 reworded to build on, not repeat, the FI series.
- Added: Solvency II capital charges and the matching adjustment (RI-14), goodwill and purchase price allocation (DC-20), a 12th sector (internet and media platforms, 4 lessons), named examples for every lesson, the valuation lab in the calendar, primer and no-forward-link rules, the "judge with what was known then, no stock views" rule, privacy rule for the public feed, overload rule, major-series note.
- Round 2 (critic: PASS after 3 one-line fixes, applied): three quarters wording, SAP named in SP-37, Monday D reviews Friday to Sunday lessons.
- Schedule: 3-a-week cap per series in slot C; D covers today + one week ago and E covers 30 and 90 days with one key concept per lesson; E no longer tries to raise LIGHT concepts (they go to the Gap queue); the calendar and counts were recomputed.
