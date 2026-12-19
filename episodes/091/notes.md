# Ep 091 notes: MM W7 #8 Trading costs and taxes (Sun 20 Dec 2026, slot B)

Written 20 Dec 2026, ~00:45 Berlin. No market numbers in this episode (markets update in ep 090). Spoken words about 1,940 (about 10.5 to 11 min at +12%). Last lesson of W7: after this episode W7 is fully taught (gate for Level 2 and the first W7 Atlas cards).

Sources: SOURCES.md tier 1 (gov.uk/HMRC, French BOFiP, gesetze-im-internet.de EStG/InvStG, Finanzamt NRW, EU PRIIPs Delegated Regulation 2017/653 as amended), tier 2 (CFA L1 Portfolio Management "Portfolio planning and construction"/Equity "Market Organization and Structure" on explicit vs implicit costs; Perold 1988 JPM; Edelen-Evans-Kadlec 2013 FAJ). Tier 4: fund-manager/docs/game-spec.md ("Costs: 0.10% per trade for stocks ... so overtrading hurts the way it does in real life") and curriculum.md lesson 79 "Rebalancing and costs" (interview "How often should you rebalance?" not used: rebalancing not yet taught; the cost idea used instead).

## Recap (start)
- Ep 090 (today, slot A, W7 #7): clearing, settlement, custody. One generic line only ("earlier today"); not quizzed.

## Idea 1: visible and hidden costs, implementation shortfall
- Explicit (visible) costs: commissions, exchange/clearing fees, transaction taxes. Implicit (hidden): bid-ask spread, market impact, delay (price drift while waiting), opportunity cost of unfilled orders. CFA Institute L1 (Equity: Market Organization and Structure; Portfolio Management: trade execution costs); Perold (1988).
- Ep 058 (OD-04) taught broker costs (TAUGHT row 303); ep 086 taught market impact and the fast-vs-slow trade-off (row 420); spread row 199 (ep 032).
- Example 1 (made up): 10,000 euro buy, 1 euro commission; buying at the ask = half the quoted spread above mid; with a 0.2% quoted spread (ep 032's 99.90/100.10) the half-spread is 0.1% → 10 euros. Hidden/visible = 10x. Calculation here only.
- Implementation shortfall: André F. Perold, "The Implementation Shortfall: Paper versus Reality", Journal of Portfolio Management 14(3), Spring 1988, pp. 4-9. Perold was a Harvard Business School professor. Definition: return of a paper portfolio executed at decision prices with no costs minus the real portfolio's return; captures explicit costs, impact, delay and opportunity cost of unexecuted shares.
- Example 2 (made up): decision 100,000 shares at 50 (paper 5 m). Real: 80,000 filled at average 50.25 (spread+impact+delay), 20,000 never filled. Share at 55 one week later. Paper gain 100,000 × 5 = 500,000. Real gain 80,000 × 4.75 = 380,000 (fees ignored, tiny). Shortfall 120,000: 100,000 from missed shares (20,000 × 5), 20,000 from price paid (80,000 × 0.25). Spoken: "about half a million", "under four hundred thousand", "most of that gap came from the twenty thousand shares the fund never bought".

## Idea 2: turnover, costs outside the yearly fee
- Turnover definition (lesser of purchases or sales / average assets; spoken simply as "how much of the portfolio it buys and sells in a year"; 100% ≈ replaced everything once): SEC Form N-1A Item 13 / Investor.gov "portfolio turnover"; CFA L1.
- Fund trading costs are paid from fund assets and are not in the expense ratio (US: N-1A fee table excludes brokerage costs, turnover disclosed instead; investor.gov "Mutual Fund Fees and Expenses"). EU: since 1 Jan 2023 UCITS use the PRIIPs KID; Annex VI of Delegated Reg (EU) 2017/653 (as amended by 2021/2268) requires transaction costs shown in the "composition of costs" table separately from management fees and other ongoing costs; implicit costs measured from the arrival price (Deloitte Luxembourg note "PRIIPs arrival price transaction costs"). Spoken "as of December twenty twenty-six".
- Edelen, Evans, Kadlec, "Shedding Light on 'Invisible' Costs: Trading Costs and Mutual Fund Performance", Financial Analysts Journal 69(1), 2013, pp. 33-44. UC Davis news release: nearly 1,800 US equity funds, 1995-2006; average annual aggregate trading costs 1.44% vs average expense ratio 1.19%; "strong negative relation between aggregate trading cost and fund return performance". https://www.ucdavis.edu/news/mutual-funds-have-invisible-costs ; https://ideas.repec.org/a/taf/ufajxx/v69y2013i1p33-44.html . Spoken "about one and a half percent" (1.44) and "about one point two percent" (1.19). Note: meta description says "about 1.4 percent".
- Example 1 (made up): 7% before trading costs, 0.5% a year trading → (1.065/1.07)^30 = 0.869 → "about an eighth less" (13.1%).
- Example 2: 2% a year trading → (1.05/1.065)^30 = 0.653 → "only about two thirds of what the first fund's investor has". (vs no-cost: 0.568.)
- Link: ep 058 "every euro paid in costs never grows again" (row 56, FULL ep058).

## Idea 3: taxes
- UK: gov.uk "Tax when you buy shares" (page updated 30 Sep 2026, fetched 20 Dec 2026): "When you buy shares, you usually pay a tax or duty of 0.5% on the transaction." Electronic purchases = Stamp Duty Reserve Tax (SDRT); paper transfers = Stamp Duty (over 1,000 pounds); applies to shares in UK companies (foreign shares bought outside the UK generally not). Spoken "half a percent on most purchases of shares in British companies, known as stamp duty" (SDRT is the electronic version; simplification). A planned reform ("securities transfer tax", KPMG note) is not in force: not spoken.
- Example (made up): 10,000 pounds × 0.5% = 50 pounds.
- France: taxe sur les transactions financières, art. 235 ter ZD CGI, rate raised from 0.3% to 0.4% for acquisitions from 1 Apr 2025 (Loi de finances 2025, art. 98); BOFiP BOI 14605-PGP (28 May 2025): "porte à 0,4 % le taux". Scope: shares of companies with registered office in France, listed on a regulated market, market cap above 1 bn euros on 1 Dec of the previous year (Legifiscal; 121 companies in 2025). Loi n° 2026-103 du 19 février 2026 (budget 2026, vie-publique summary) mentions no TTF change. Spoken "as of December twenty twenty-six".
- Germany has no tax on buying shares (no FTT in force; EU enhanced-cooperation FTT never adopted). 
- Germany capital income (as of Dec 2026): § 32d EStG flat 25%; Solidaritätszuschlag 5.5% of the tax (→ 26.375%); church tax 8-9% of the tax for members (Finanzamt NRW "Abgeltungsteuer"). Spoken "a little over a quarter". Sparer-Pauschbetrag § 20(9) EStG: 1,000 euros single, 2,000 jointly assessed (since 1 Jan 2023, was 801/1,602): Finanzamt NRW.
- Teilfreistellung § 20 InvStG: equity funds (Aktienfonds, > 50% equity, § 2(6) InvStG) 30% of income tax free for private investors; mixed funds 15%. Rationale: lump-sum compensation for tax already paid at fund level (e.g. 15% corporate tax on German dividends, § 6 InvStG). Spoken "thirty percent of the investor's fund income is tax free, because the fund itself already pays some tax, for example on German dividends".
- Vorabpauschale § 18 InvStG: Basisertrag = redemption price at start of year × 70% of the Basiszins (Bundesbank-derived, published by the BMF), capped at the year's actual increase plus distributions, minus distributions; deemed received on the first working day of the next year. Spoken "for funds that pay out little or none of their income, a small advance tax is charged each year, so not all of the tax waits until you sell". No rate spoken.
- Realisation principle: price gains on directly held shares taxed on sale (§ 20(2) Nr. 1 EStG; capital gains realised on disposal). Deferral mechanism: CFA L1/L3 tax drag (deferred vs annual taxation).
- Example (made up): 1,000,000 euros, 7% a year, 30 years, 26.375% tax, no dividends, no trading costs, so yearly gains (70,000+) are far above the 1,000 allowance. Without the allowance: ratio 1.299. With it (holder uses it once, seller yearly): hold 5,868,537 vs yearly sell 4,533,879, ratio 1.294 → "about thirty percent more". Not valid for small portfolios: at 100,000 the ratio is 1.25, and at 10,000 it is 0.95 (selling wins because the yearly gains sit inside the allowance). Hence the spoken clause "the gains are far above the allowance". In reality dividends are taxed yearly either way and loss offsetting changes the numbers; the example isolates the mechanism.

## Counter-view
- Trading costs worth paying with real information (Grossman-Stiglitz logic; CFA L1); Edelen et al. find a negative relation on average. "Don't let the tax tail wag the dog": common practitioner saying (e.g. CFA Institute private wealth readings on tax-aware investing). Not attributed to a person.
- Disclaimer: "Tax rules change and depend on the person: this is how the systems work, not advice for your own situation."

## Questions: concepts needed (TAUGHT.md grades)
- Checkpoint 1 / Q2: implementation shortfall → new row (this ep, FULL: def, mechanism, concert picture, made-up example).
- Checkpoint 2 / interview: turnover + fund trading costs outside expense ratio → new row FULL (taxi picture; two examples; Edelen data); expense ratio row 43 FULL (ep 013); spread 199 FULL; market impact 379/420 FULL (ep 086, within last 4 episodes).
- Checkpoint 3 / Q3: tax on gains only when sold, deferral → new row FULL (flat picture; 30-year example).
- Q1: explicit vs implicit costs → new row FULL; broker fees row 303 FULL (ep 058).
- Q4 (older, with cue): spread row 199 FULL (ep 032; reviewed ep 086 lesson, D 089) + turnover (today).
- Interview model answer: turnover, transaction-cost line, Edelen study, spread, impact: all FULL today or earlier.
- Teaser: ep 092 DC-04 Exxon and Mobil (completed 30 Nov 1999), "a merger that worked" (CURRICULUM.md DC-04).

## Voice check
"Perold" (PEH-rold), "André", "Edelen", "Kadlec".

## Critic round 1 changes (20 Dec)
- Edelen-Evans-Kadlec trading costs 1.44% → spoken "about one point four percent" (UC Davis release https://www.ucdavis.edu/news/mutual-funds-have-invisible-costs), matching meta and interview bank.
- German allowance exception added to idea three (§ 20(9) EStG; investor guides such as justETF Academy describe selling and buying back within the allowance). Q3 no longer says "a German investor"; tests deferral only (FULL). Example 2 now says the gains are far above the allowance.
- Back-reference fixed: ep 058 taught the broker's order fee (not exchange/clearing fees or purchase taxes).
- Vorabpauschale: § 18(1) InvStG, it applies where distributions fall short of the base return, so "funds that pay out little or none of their income".
- LEDGER turnover row marked as deepening row 277 (ep 048).
