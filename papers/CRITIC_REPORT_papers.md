# Critic report: The Paper (PAPERS_PLAN.md, PAPERS_SCHEDULE.csv, build_schedule.py)

Critic: a fresh agent that did not write the plan, 21 Dec 2026. Repo checked at `main` after a pull (CURRICULUM.md v5, CURRICULUM_v4.md, SCHEDULE.csv, STATUS.md, TAUGHT.md, STORIES.md, stories/TOPICS.md, SHELF.md, shelf/LIST.md, COMPANY_FILE.md, build/names.py, build/make_art.py).

## Verdict: FIX

The concept is sound and the list is mostly the right canon. Authors, years and journals are right for all 47 papers. But 14 titles are shortened or labels rather than the real titles, and the CSV has no journal or free-copy column. Three gates point to blocks that don't teach the paper's core idea. Three or four papers have no free full text. And there are clear gaps for a CFA/FRM asset manager (credit correlation, ESG, real estate, insurance and risk management, central bank credibility). None of this is hard to fix. Nothing is FAIL: no wrong author or year was found.

---

## 1. Bibliographic accuracy

Checked from memory first. Web searches were used only for the doubtful cases: Whaley 2000, Almgren-Chriss, Grinold 1989, Litterman-Scheinkman and Sloan (5 searches, no fetches).

**Correct (authors, year, journal):** Markowitz 1952 *JF*. Sharpe 1964 *JF*. Kahneman-Tversky 1979 *Econometrica*. Jensen 1968 *JF*. Diamond-Dybvig 1983 *JPE*. Fama 1970 *JF*. Taylor 1993 *Carnegie-Rochester Conference Series on Public Policy* 39 (a conference volume, not a journal like the AER; the notes should say so). Barber-Odean 2000 *JF*. Shiller 1981 *AER*. Friedman 1968 *AER* (AEA presidential address). Sloan 1996 *Accounting Review*. Modigliani-Miller 1958 *AER*. Piotroski 2000 *JAR* (supplement). Jensen-Meckling 1976 *JFE*. Campbell-Shiller 1991 *Review of Economic Studies*. Litterman-Scheinkman 1991 *Journal of Fixed Income*. Altman 1968 *JF*. Gorton-Metrick 2012 *JFE*. Campbell-Shiller 1998 *Journal of Portfolio Management* (Winter 1998). Mehra-Prescott 1985 *Journal of Monetary Economics*. Fama-French 1992 *JF* and 1993 *JFE*. Jegadeesh-Titman 1993 *JF*. Harvey-Liu-Zhu 2016 *RFS*. Asness-Moskowitz-Pedersen 2013 *JF*. Carhart 1997 *JF*. Sharpe 1991 *FAJ*. Grinold 1989 *JPM*. Grossman-Stiglitz 1980 *AER*. Frazzini-Pedersen 2014 *JFE*. Gorton-Rouwenhorst 2006 *FAJ*. Erb-Harvey 2013 *FAJ*. Meese-Rogoff 1983 *Journal of International Economics*. Black-Scholes 1973 *JPE*. Merton 1974 *JF*. Engle 1982 *Econometrica*. Bollerslev 1986 *Journal of Econometrics*. Whaley 2000 *JPM* 26(3), Spring 2000 (year is right). Nakamoto 2008 (white paper). Kaplan-Schoar 2005 *JF*. Shleifer-Vishny 1997 *JF*. Fung-Hsieh 2001 *RFS* (title in the CSV is right). Schularick-Taylor 2012 *AER*. Artzner-Delbaen-Eber-Heath 1999 *Mathematical Finance*. Brunnermeier-Pedersen 2009 *RFS*. Brinson-Hood-Beebower 1986 *FAJ* (Jul/Aug). Black-Litterman 1992 *FAJ* (Sep/Oct).

**1.1 FIX: shortened titles and labels.** The plan opens every episode with the "title", so it must be exact. Replace these in build_schedule.py:
| No | CSV title | Exact title |
|---|---|---|
| R002 | Capital Asset Prices (CAPM) | Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk |
| R003 | Prospect Theory | Prospect Theory: An Analysis of Decision under Risk |
| R004 | The Performance of Mutual Funds 1945-1964 | The Performance of Mutual Funds in the Period 1945-1964 |
| R006 | Efficient Capital Markets: A Review | Efficient Capital Markets: A Review of Theory and Empirical Work |
| R008 | Trading Is Hazardous to Your Wealth | ... : The Common Stock Investment Performance of Individual Investors |
| R009 | Do Stock Prices Move Too Much? | Do Stock Prices Move Too Much to be Justified by Subsequent Changes in Dividends? |
| R011 | Do Stock Prices Fully Reflect Information in Accruals and Cash Flows? | ... in Accruals and Cash Flows about Future Earnings? |
| R013 | Value Investing: The Use of Historical Financial Statement Information | ... Information to Separate Winners from Losers |
| R021 | The Cross-Section ...; Common Risk Factors | The Cross-Section of Expected Stock Returns (1992); Common Risk Factors in the Returns on Stocks and Bonds (1993) |
| R022 | Returns to Buying Winners and Selling Losers | ... : Implications for Stock Market Efficiency |
| R032 | Empirical Exchange Rate Models of the Seventies | ... : Do They Fit Out of Sample? |
| R035 | On the Pricing of Corporate Debt | On the Pricing of Corporate Debt: The Risk Structure of Interest Rates |
| R036 | ARCH and GARCH | Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation (1982); Generalized Autoregressive Conditional Heteroskedasticity (1986) |
| R042 | Credit Booms Gone Bust | ... : Monetary Policy, Leverage Cycles, and Financial Crises, 1870-2008 |

**1.2 FIX: no journal or source column.** The CSV has no journal, volume or free-copy URL, so nothing in the plan can be checked against a citation. Add `journal` and `free_copy` columns (see section 5). The opening may use the short title, but notes.md must give the full citation.

**1.3 NOTE: dates that need a footnote.**
- Almgren-Chriss: *Journal of Risk* 3(2), winter 2000/01. The DOI is 10.21314/JOR.2001.041, so many sources cite it as 2001. Say "2000 (published in the winter 2000/01 issue)".
- Brunnermeier-Nagel-Pedersen 2008: *NBER Macroeconomics Annual 2008*, vol. 23, printed 2009. Give the venue.
- Fama-French "1992-1993" and Engle 1982 / Bollerslev 1986 are two papers each. That's fine, but the opening should name both papers and both years.
- Whaley 2000 describes the **old VIX**: S&P 100 options and Black-Scholes implied vols, now called VXO. Cboe changed the method in Sept 2003 to the model-free S&P 500 variance method (the variance-swap idea of Demeterfi, Derman, Kamal and Zou 1999). If the episode says "what the VIX really measures" from Whaley alone, it will mislead. It must say that the paper's index is not today's VIX (see 3.3).

## 2. Gates and drift

Course position (STATUS.md, 21 Dec): MM at W8 #2. W8 #3-#4 play Tue 22 Dec, then buffer days 24 to 27 Dec. Drift is about 4 to 7 days against SCHEDULE.csv. Under the build rule every paper plays long after its block (W5 papers 1 to 3 months later, W53 four months later), so no paper plays before its block's dates. The problems are about **content**: a few gates name blocks that don't teach the paper's core idea.

Already FULL in TAUGHT.md: efficient markets / Fama 1970 (row 258), Markowitz frontier (214), CAPM and its evidence (224, 228), Jensen's alpha (226), loss aversion and prospect theory (272), overconfidence and Barber-Odean (275, 276), Grossman-Stiglitz (262), arithmetic of active management / Sharpe 1991 (261), factor models with FF 1993 and Carhart (247). **Not yet in TAUGHT.md:** Taylor rule, Phillips curve or natural rate, bank runs or deposit insurance, excess volatility.

**2.1 FIX: R005 Diamond-Dybvig, gate W9 is wrong.** The W9 lesson list has only "3 Banks: how they make money". Runs and deposit insurance aren't taught there. CURRICULUM.md says liquidity mechanics come in W49, and "Bank deposits and funding" is W14 #7 (nominal 21 Jan). Change the gate to W14. The build rule then gives 18 Jan + 13 days = 31 Jan, so the first Friday is 5 Feb, the same date as now. It also lands after S034 "1930-33 bank runs" (Thu 21 Jan), which it can point back to. The writer must confirm W14 #7 (or SP-10 "Borrow short, lend long") made maturity transformation FULL.

**2.2 FIX: R007 Taylor 1993 and R010 Friedman 1968, gate W8 is not proven.** W8 #5 "Central banks and policy rates" and #4 "Inflation" don't list the Taylor rule, the Phillips curve or the natural rate. Without them, these episodes would teach those ideas new, and the plan says a paper "never teaches". Make the gate a TAUGHT.md check rather than a block. Taylor needs "policy rate reacts to inflation gap and output gap" FULL. Friedman needs "Phillips curve / no lasting trade-off" FULL. Ask the W8 #5 writer (Wed 23 Dec) to include the Taylor rule as the "what a pro checks" idea. If neither is FULL by mid-February, move the papers later.

**2.3 FIX: R009 Shiller 1981, gate W5 is too early.** The test compares prices with the "ex-post rational price", the present value of later dividends. That is the dividend discount model of W24 #2 (nominal 8 Mar), a later block's method. Move the gate to W24. This would also put Shiller 1981 next to Campbell-Shiller 1998, so merge the two into one Shiller episode or place them apart (see 4.2). Fill 5 Mar with a paper that is ready now, for example Harvey-Liu-Zhu 2016 (needs only W3 #2 p-values and W3 #6 backtests, which are taught). That frees a W25 slot later.

**2.4 FIX: R045 Brinson-Hood-Beebower, gate W52 should be W54.** BHB is a performance-attribution paper (policy vs timing vs selection), which is W54 #1 Return attribution (nominal 13 Jul). The date of 12 Nov still works.

**2.5 FIX: the gate is a date rule, not a content check.** build_schedule.py uses a fixed `DRIFT=6` and the block's **first** lesson. The plan says the writer "checks STATUS.md". Make that binding in section 3 of the plan: before writing, the writer confirms that the paper's key concept(s) are FULL in TAUGHT.md and names the TAUGHT rows in notes.md. Drift is growing (2 days on 10 Dec, 6 on 20 Dec) and the monthly load check can slow the course further.

**2.6 NOTE: weak gates, all fine but should be stated.**
- Grossman-Stiglitz (R028) and Sharpe 1991 (R026) are gated W26 but were taught in W5 (ep 043). They could move into the Jan-Mar W5 group, which would give the 2.3 swap more options.
- Merton 1974 is also taught in W20 #7. W33 is the right gate because it needs BSM.
- Piotroski needs "value / book-to-market" (row 247) as well as W11.

## 3. Missing must-knows, weak picks, balance

**3.1 FIX: gaps for a CFA/FRM asset manager or CIO.** Whole blocks have no paper: W14 money markets, W21 swaps, W22 LDI, W27-28 real estate, W35 derivatives in portfolios, W40 interactions, W42-43 CME, W44-45 risk foundations and Basel, W47 credit risk, W50, W51, W54, W56 ML, W57-58. Insurance has nothing, though Ehsan values it (RI series, Shelf). ESG has nothing, though the EU rulebook and SFDR matter in his market. Highest-value additions (each has a free copy):
1. **Li 2000, "On Default Correlation: A Copula Function Approach"**, *Journal of Fixed Income*. The FRM classic and the 2008 CDO story. Gate W47 #3. (The RiskMetrics working-paper version is free.)
2. **Vasicek 2002, "Loan Portfolio Value"**, *Risk*. The model under Basel IRB capital. Gate W45. (A free KMV/Moody's version exists.) Or fold it into the Li episode.
3. **Kydland and Prescott 1977, "Rules Rather than Discretion: The Inconsistency of Optimal Plans"**, *JPE*. Why central banks are independent and need credibility. It pairs naturally with Taylor 1993. Gate W8 #5.
4. **Ibbotson and Kaplan 2000, "Does Asset Allocation Policy Explain 40, 90, or 100 Percent of Performance?"**, *FAJ*. Pair it with BHB in one episode as the counter-view. That makes BHB honest (see 6.3).
5. **Berg, Kölbel and Rigobon 2022, "Aggregate Confusion: The Divergence of ESG Ratings"**, *Review of Finance*. ESG for a European asset manager. Gate W25 #7. (Alternative: Pástor, Stambaugh and Taylor 2021, *JFE*.)
6. **Froot, Scharfstein and Stein 1993, "Risk Management: Coordinating Corporate Investment and Financing Policies"**, *JF*. Why firms hedge at all, the FRM foundation. Gate W44 or W15.
7. **Berk and Green 2004, "Mutual Fund Flows and Performance in Rational Markets"**, *JPE*. Why skill doesn't show in fund returns. This is the economics of the asset management business, for W57-58.
8. **Real estate: Geltner 1991, "Smoothing in Appraisal-Based Returns"** (*Journal of Real Estate Finance and Economics*), or Case and Shiller 1989, "The Efficiency of the Market for Single-Family Homes" (*AER*). Gate W27-28.
9. **Gu, Kelly and Xiu 2020, "Empirical Asset Pricing via Machine Learning"**, *RFS*. Gate W56.
10. **Rey 2013, "Dilemma not Trilemma: The Global Financial Cycle and Monetary Policy Independence"** (Jackson Hole). Non-US, capital flows and the dollar. Gate W40.
- Also strong: Cox, Ross and Rubinstein 1979 (binomial, W19 #5). Ball and Brown 1968 (earnings announcements, W25 #8). McLean and Pontiff 2016, "Does Academic Research Destroy Stock Return Predictability?" (could join HLZ). Benartzi and Thaler 1995, myopic loss aversion (the behavioural answer to Mehra-Prescott). Cochrane 2011, "Discount Rates" (W42-43). Moskowitz, Ooi and Pedersen 2012, "Time Series Momentum".

**3.2 FIX: swaps to keep the total near 47.** Suggested cuts or merges, which free about 5 slots for items 1, 3, 4 (merged), 5, 6 and 8:
- **Jensen 1968 (R004):** fold into Carhart 1997 as "the world before". Jensen's alpha is already FULL (row 226), and three fund-performance papers plus the taught SPIVA and Fama-French 2010 bootstrap (row 332) is too many.
- **Sharpe 1991 (R026):** a three-page argument already taught FULL (row 261). Fold it into the Carhart or Jensen episode, or keep it and cut something else.
- **Whaley 2000 (R037):** outdated method (1.3). Either keep it with a clear "old VIX vs new VIX" segment, or replace it with Carr and Wu 2009, "Variance Risk Premiums" (*RFS*), which is what a desk uses today. Folding the VIX into the ARCH/GARCH episode is also possible.
- **Erb-Harvey 2013 (R031):** good but not landmark-level. It could merge with Gorton-Rouwenhorst as "commodities and gold".
- **Almgren-Chriss (R047):** NOTE only. It is math-heavy, so tell it through the "trader's dilemma" picture. Perold 1988, "The Implementation Shortfall: Paper versus Reality", is the more practitioner classic but is paywalled.

**3.3 NOTE: balance.** Counted from the CSV: about 21 equity, asset-pricing or fund papers, 4 rates, 3 credit, 4 macro or central bank, 3 banking or crisis, 2 FX, 2 commodities, 3 derivatives or vol, 2 risk, 1 each for PE, hedge funds, crypto and execution. That is 0 real estate, 0 insurance and 0 ESG. Almost all use US data. Only Artzner et al. (French and Swiss authors), Schularick-Taylor (14 countries, 1870-2008) and Asness-Moskowitz-Pedersen (several markets) are non-US. The listener works toward a European asset manager role (EU rulebook, DAX, ECB). The additions in 3.1 (Rey, Berg-Kölbel-Rigobon, Li or Vasicek for Basel) move the balance. Each data check should prefer a European series (Bundesbank, ECB SDW, Kenneth French's European factors) where the claim allows.

## 4. Overlap and Friday slot

**4.1 OK: the Friday slot is free from 8 Jan.** STORIES.md and stories/TOPICS.md say there are no Tue/Fri stories from **Tue 5 Jan**. Fri 1 Jan still plays S017 Nokia, so Fri 8 Jan is the first free Friday (S023 McDonald's dropped). Company File (slot P) runs Mon-Fri, but in its own slot, so there's no clash. The Friday count stays the same: R replaces S.

**4.2 FIX: too much Shiller and CAPE in 10 weeks.** R009 Shiller 1981 (5 Mar), K016 *Irrational Exuberance* (Sun 18 Apr, whose data check is "the CAPE today vs history") and R019 Campbell-Shiller 1998 (14 May) all cover the same idea. R019's natural data check is also CAPE vs later 10-year returns. Give R019 a different check, such as dividend yield vs later returns on a non-US index, or the 1998 forecast vs what happened from 1998 to 2008. Also apply 2.3.

**4.3 NOTE: repeats of taught lessons and stories.** Jan to Mar papers retell lessons already taught FULL: Markowitz (row 214, plus S012 Markowitz on Sat 26 Dec, only 13 days before R001), CAPM and its evidence (224, 228), Fama 1970 (258), Barber-Odean with the same numbers (276). Add a rule: notes.md lists the TAUGHT rows and the Story or Shelf episodes on the same paper, and the script covers what they didn't, such as the paper's method, its reception and later replications. R001 should spend at most one sentence on Markowitz's life. Other clusters to point back to rather than retell: efficient markets (S033 Bogle 20 Jan, R004 29 Jan, R006 12 Feb, K008 Malkiel 21 Feb), K025-26 Kahneman after R003, and K049-50 Grinold-Kahn after R027 (fine, the paper comes first). Bagehot (K007, 14 Feb) after Diamond-Dybvig (5 Feb) is a good pair: point back.

**4.4 FIX: the slot R build change is more than names.py OWN.** `build/names.py` needs `"R": ("paper", "R", "THE PAPER")` in `OWN` and R in `SLOT_ORDER = "FPABCDESK"`. Without it, R sorts as A and plays at the top of Friday. `build/make_art.py` `SLOT_COLOR` needs an R colour. Also check that the "publish early, hide until date" logic in `make_feed.py` treats R like S. The Saturday Stories writer is a scheduled task. Changing its prompt to add the paper is a change to Ehsan's automation, so list it in the plan as a step that needs his OK.

## 5. Feasibility: free full text

Free author or official working-paper copies exist for most papers: NBER (Shiller 1981 w0456, Campbell-Shiller 1991, Gorton-Metrick, Gorton-Rouwenhorst, Erb-Harvey, Kaplan-Schoar, Schularick-Taylor, Brunnermeier-Pedersen, BNP, Frazzini-Pedersen, HLZ), SSRN (Jensen 1968, Jensen-Meckling), the Minneapolis Fed (Diamond-Dybvig reprint, Mehra-Prescott), author pages (Taylor 1993 at Stanford, Sharpe 1991 at Stanford, Almgren, Shleifer, AQR or NYU for AMP, Piotroski, Merton 1974 MIT working paper), plus the Bitcoin white paper. The older JSTOR papers (Markowitz, Sharpe 1964, K-T, Fama 1970, MM, Black-Scholes, Altman, Friedman, Engle, Bollerslev, Jegadeesh-Titman, Carhart, Grossman-Stiglitz) have no author copy. They are readable through JSTOR's free register-and-read or a library, and widely posted on course pages. Say which copy was read.

**FIX: no free full text was found** for:
- **Grinold 1989** (*JPM*)
- **Whaley 2000** (*JPM*, ProQuest only)
- **Litterman-Scheinkman 1991** (*JFI*)
- probably **Brinson et al. 1986** and **Black-Litterman 1992** (*FAJ*; CFA Institute site, members only)

Sloan 1996 is only on third-party university workshop pages. Under the plan's own rule, these episodes would rest on an abstract and a secondary summary. Fill a `free_copy` column before scheduling. Where there is none, pick a free stand-in by the same authors, or label the episode clearly:
- Black-Litterman: the 1990 Goldman Sachs Fixed Income Research paper, or He and Litterman 1999, "The Intuition Behind Black-Litterman Model Portfolios" (free on SSRN).
- Litterman-Scheinkman: Bliss 1997, Atlanta Fed *Economic Review*, free, as the peer summary.
- Grinold: the CFA curriculum reading is not free. Use Grinold and Kahn's own later articles, or Clarke, de Silva and Thorley 2002 (*FAJ*). Check whether a free version exists.

## 6. Wording, grammar, misleading items

**6.1 FIX:** "no Tuesday or Friday stories from 4 Jan" should say **from 5 Jan** (STORIES.md, COMPANY_FILE.md). "Papers whose block has already played (W5 to W9)" is wrong: W9 starts about 29 Dec. Say "W5 to W8 have played; W9 plays by early January".

**6.2 FIX:** "A paper plays on the first Friday at least 13 days after its block's first lesson" reads as if papers play right after their block. The script actually takes the first ready paper in list order, so most play one to four months later. Say: "A paper may play from the first Friday at least 13 days after ...; the hand-made order decides which ready paper comes next."

**6.3 FIX, misleading questions:**
- R045 "Does asset allocation explain most of the return?" BHB explain about 94% of the **variation over time** of a fund's quarterly returns, not the level of returns or the differences between funds. Ibbotson-Kaplan 2000 is the standard correction. Change it to "How much of a fund's ups and downs come from its asset mix?" and require the Ibbotson-Kaplan counter-view.
- R020 "Why have shares paid so much more than bonds?" The puzzle is that the premium over **short-term safe bills** is far too large for standard models with reasonable risk aversion. Change it to "Why have shares paid much more than safe bills, more than theory can explain?"
- R043 "What should a good risk number do, and why VaR fails it?" is ungrammatical, and VaR doesn't always fail: subadditivity fails only in some cases, such as non-normal or credit-type losses. Change it to "What should a good risk number do, and when does VaR fail the test?"
- R016 "three moves explain almost all bond-curve changes": fine if the episode says "on average, in their US Treasury sample".
- R037 "What does the VIX really measure?" See 1.3. Add "and how has it changed?"

**6.4 NOTE:** The "Living authors" rule should name the living authors to check on the writing day (Markowitz died 2023, Sharpe living, Kahneman died 2024, Fama living, etc.). Nakamoto is anonymous: say so and make no guesses about identity.

**6.5 NOTE:** The episode shape is good: "world before", afterlife with a named counter-view, a data check "never presented as a new study", and a 30-second interview answer. Add to the critic checks: "the episode names which copy of the paper was read (journal, NBER, SSRN, author page)".

---

## Summary of required changes
1. Use exact titles (1.1) and add `journal` and `free_copy` columns (1.2, 5).
2. Change gates: Diamond-Dybvig to W14 (date stays 5 Feb), BHB to W54, Shiller 1981 to W24 (swap in HLZ on 5 Mar). Make Taylor and Friedman conditional on a FULL TAUGHT row. Make the TAUGHT check binding (2.1 to 2.5).
3. Add Li 2000 (or Vasicek 2002), Kydland-Prescott 1977, Ibbotson-Kaplan (merged with BHB), Berg-Kölbel-Rigobon (ESG), Froot-Scharfstein-Stein, a real estate paper and Rey 2013. Fold Jensen 1968 and Sharpe 1991 into Carhart. Fix or replace Whaley (3.1, 3.2).
4. Give R019 a different data check from K016's CAPE check, and add an overlap rule against TAUGHT, Stories and the Shelf (4.2, 4.3).
5. Slot R: names.py OWN plus SLOT_ORDER, make_art SLOT_COLOR, make_feed. The writer prompt change needs Ehsan's OK (4.4).
6. Fix the wording (6.1 to 6.3).
