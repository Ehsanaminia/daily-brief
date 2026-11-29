# Ep 010 notes: Benchmarks (Sun 29 Nov 2026, slot B)

Curriculum v4 W2 #5. Supporting source (tier 4): fund-manager `docs/curriculum.md` day 65 "Active vs passive, ETFs and fees" and day 73 "Performance attribution" (benchmark comparison); their interview questions need attribution/fee evidence not yet taught, so this episode uses "What makes a good benchmark?" instead.

## Market data
Source: `Ehsanaminia/market-news-lab` main `data/prices.csv`, re-fetched 29 Nov 2026 ~01:50 Berlin (commit f098c9d). All are price-only closes (no dividends); script says "price returns without dividends, a rough guide". EEM is an ETF price, not used here.

| Spoken | Data | Calc |
|---|---|---|
| This week (Fri 20 -> Fri 27 Nov) Nasdaq 100 almost seven percent | NDX 25028.98 -> 26726.39 | +6.78% |
| S&P 500 about five and a half | SPX 6910.39 -> 7297.49 | +5.60% |
| Past year Friday to Friday (Fri 28 Nov 2025 -> Fri 27 Nov 2026): Nasdaq 100 about five percent | NDX 25434.89 -> 26726.39 | +5.08% |
| S&P 500 about six and a half | SPX 6849.09 -> 7297.49 | +6.55% |
| Euro fell against the dollar | EURUSD 1.159985 -> 1.097213 | euro -5.41%; dollar in euros +5.72% |
| S&P 500 in euros about twelve and a half percent, roughly double | (7297.49/6849.09) x (1.159985/1.097213) - 1 | +12.64% (1.94x of 6.55%) |

Note: Fri 27 Nov 2026 was a shortened US session; the close is in the data.

## Lesson claims and sources
- Benchmark = the standard a manager is measured against, usually an index or blend matching the mandate. CFA Program Level I Portfolio Management; Level III "Portfolio Performance Evaluation" (benchmarks). BKM Investments ch. 24 (performance evaluation).
- Active (excess) return = portfolio return minus benchmark return. CFA L3 Performance Evaluation; Grinold and Kahn, Active Portfolio Management ch. 1-2. Example 8% vs 10% = -2 points.
- Properties of a valid benchmark: CFA Institute curriculum lists them as Specified in advance, Appropriate, Measurable, Unambiguous, Reflective of current investment opinions, Accountable (accepted/owned by the manager), Investable (often taught by the acronym SAMURAI). Script covers appropriate, specified in advance, investable, measurable and clear (measurable + unambiguous), owned (accountable); "reflective of current investment opinions" omitted for time (script says "the ones that matter most").
- Passive vs active: ep 4 (glossary). Active fee justified only if beating benchmark after fees over time: general principle, BKM ch. 24; evidence on active funds comes in W26 (not claimed here).
- Index = ep 1 glossary.
- Market-cap weighting: S&P 500 is float-adjusted market-cap weighted (S&P Dow Jones Indices, S&P U.S. Indices Methodology). Euro Stoxx 50 is free-float market-cap weighted with a component cap (STOXX index methodology guide). Biggest companies move the index most. Equal-weighting differs from cap-weighting.
- Currency mechanism: a stronger dollar raises the euro value of dollar assets; unhedged return in euros ≈ (1+local return)(1+currency return)-1. CFA L1 Economics (currency exchange rates) and L3 currency management. Hedged vs unhedged benchmark: CFA L3. Formula in notes only.
- Benchmark types (broad market, style, blended/custom, peer group, absolute return, liability-based): CFA L3 Performance Evaluation lists market indexes, style indexes, factor-model-based, returns-based, manager universes (peer groups), custom security-based, and absolute; liability-relative benchmarks for pensions/insurers (CFA L3 Asset allocation with liabilities / LDI).
- Peer-group (manager universe) weaknesses: not investable, not specifiable in advance, survivorship bias (CFA L3 Performance Evaluation). Survivorship bias also BKM ch. 24.
- 60/40 blended benchmark: common illustrative balanced benchmark (example, not a claim about a specific fund).
- Absolute benchmark "cash plus 4%": illustrative; CFA L3 lists absolute return benchmarks as having the weakness of not reflecting the manager's opportunity set.
- Liabilities: ep 8 taught that pension funds owe a stream like an annuity and value it today; ep 7 taught higher rate -> lower present value, so lower rates -> higher liability value.
- Tracking error: standard deviation of active returns (CFA L1/L3; Grinold and Kahn). Script defines it in words only and says it will be measured once standard deviation is taught; not quizzed.
- Taking more risk than the benchmark (e.g. small caps vs large-cap index) can beat it in good years without skill: BKM ch. 24 (risk adjustment); risk-adjusted measures come in W5.

## Counter-view (critic check 4)
- Some argue benchmarks push managers to "hug" the index (closet indexing) and that absolute-return or goal-based measures serve clients better (e.g. goals-based wealth management literature). Script lists absolute and liability benchmarks as alternatives with their trade-offs.

## Question map
| Question | Taught where |
|---|---|
| Interview: what makes a good benchmark, why the choice matters | Ep 10 properties paragraphs (One to five), currency paragraph, Nasdaq example |
| Q1 fund 8% vs benchmark 10%: value added? | Ep 10: "Fund up eight percent, benchmark up ten. The active return is minus two points." |
| Q2 euro investor, dollar rises: return in euros higher or lower | Ep 10: "When the dollar rises against the euro, everything priced in dollars is worth more euros." |
| Q3 why is a peer-group median weak (one reason) | Ep 10 peer-group paragraph: not known in advance, can't invest, survivorship bias |
| Q4 fund that copies an index (older term) | Ep 4 glossary "Passive / active"; ep 10 repeats it |
| Teaser: ep 11 mean, SD, volatility | STATUS.md Next episodes: C = 011 |
