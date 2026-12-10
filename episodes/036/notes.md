# Ep 036 notes: CAPM and beta (Sat 5 Dec 2026, slot B)

MM W5 #4 (curriculum v5). Saturday: markets closed; markets live in ep 035 (slot A), so no market numbers here and no prices.csv rows are used. Spoken words (excluding [pause] markers): 1,889.

Sources used: CFA Institute L1 Portfolio Management, "Portfolio Risk and Return: Part I" (capital allocation line, risk-free asset, two-fund separation) and "Part II" (CML, market portfolio, systematic vs unsystematic risk, CAPM, SML, Jensen's alpha) (tier 1). Bodie, Kane, Marcus, Investments, ch. 6 (capital allocation line), ch. 7 (optimal risky portfolio, separation), ch. 9 (CAPM), ch. 11/13 (empirical evidence) (tier 2). Fund-manager repo (tier 4, consulted): `docs/curriculum.md` lesson 63 "CAPM, beta and alpha" (interview Q "Your fund beat the market. Was it skill?"; used for the quiz Q3 framing) and lesson 22 "Cost of capital: WACC, CAPM and beta" ("Why would two analysts get different WACCs?"; used for the "what a pro checks" part). `docs/plan.md` not needed for facts.

## Recap of ep 035 (written in parallel)
Only the points the part brief lists: risk-return map; two-asset curve bends left because correlation < 1; minimum-variance mix; mixes below the top edge inefficient; efficient frontier = top edge (Markowitz 1952, "Portfolio Selection", Journal of Finance 7(1)); inputs are estimates and optimisers magnify errors; "add a safe asset and the picture changes".

## Formulas and calculations (notes only; not spoken)
- Mix of risk-free asset (weight 1−w) and risky portfolio P (weight w): E(R) = rf + w·(E(Rp) − rf); σ = w·σp (σ_rf = 0, so the covariance term is zero: a straight line, the capital allocation line). Example: rf 3%, E(Rp) 8%, w = 0.5 → 5.5%, σ = 0.5σp ("about five and a half, with half the swing").
- Best line = steepest slope (E(Rp) − rf)/σp = the tangency portfolio. This slope is the Sharpe ratio, deliberately NOT named in the script (Sunday's lesson W5 #5; TAUGHT row 125 is only MENTIONED). Script: "On Sunday we give that reward per unit of risk a name."
- w > 1 = borrowing at the risk-free rate (CAPM assumption: unlimited lending and borrowing at rf).
- CAPM (Sharpe 1964; Lintner 1965; Mossin 1966): E(Ri) = rf + βi·(E(Rm) − rf). β_i = Cov(Ri, Rm)/Var(Rm), in CAPM defined on excess returns (Ri − rf vs Rm − rf); with a constant rf this equals the raw-return beta.
  - rf 3, premium 5: β = 1 → 8%; β = 2 → 13%; β = 0.5 → 5.5%. Interview: β = 1.5 → 3 + 7.5 = 10.5% ("roughly ten and a half").
- Security market line: E(R) against β; intercept rf (β = 0), passes the market at β = 1, slope = market risk premium. rf up → parallel shift up; premium up → steeper (required return rises by β·Δpremium, so most for high β).
- Price link: P = PV of expected cash flows at the required return (ep 007, row 67); higher required return → lower price today.
- Jensen's alpha (Jensen 1968, "The Performance of Mutual Funds in the Period 1945–1964", Journal of Finance 23(2)): α = (Rp − rf) − βp·(Rm − rf), i.e. on EXCESS returns (CRITIC check 9). Illustration (made-up round numbers, not a real fund): rf 3, Rm 11, β 1.5 → predicted 3 + 1.5·8 = 15; fund 13 → α = 10 − 12 = −2 ("about minus two"; beat the market by 2 but negative alpha). A one-year ex-post number; in practice α is the intercept of a regression of fund excess returns on market excess returns over many periods. Ep 018's intercept was on raw returns (row 155: "leftover return"); the script says so ("In episode eighteen, alpha was the leftover return of a line fitted on plain returns"). No confidence range is spoken; "a positive alpha over a few years can be luck" links to ep 017 (rows 148-151). For fewer than 30 observations the range uses the t-distribution (row 185) and is wider; not spoken.

## Claims and sources
| Claim (script) | Source |
|---|---|
| Treasury bill: short US government loan, a few weeks up to a year | US Treasury, TreasuryDirect "Treasury Bills" (terms 4 to 52 weeks): https://www.treasurydirect.gov/marketable-securities/treasury-bills/ |
| Safe asset + risky mix = straight line; halfway on both | CFA L1 PRR I; BKM ch. 6 (capital allocation line) |
| Best line touches the frontier; same estimates → same risky mix; investors only choose the cash/mix split; borrowing goes further along the line | CFA L1 PRR I/II; BKM ch. 7; Tobin, J. (1958), "Liquidity Preference as Behavior Towards Risk", Review of Economic Studies 25(2), 65-86 (separation; Tobin's version was cash vs a bundle of risky assets; the market-portfolio form is CAPM's) |
| Market portfolio: every asset in proportion to market value; CML | CFA L1 PRR II; BKM ch. 9 |
| Sharpe, Lintner, Mossin mid-1960s | Sharpe, W. (1964), Journal of Finance 19(3); Lintner, J. (1965), Review of Economics and Statistics 47(1); Mossin, J. (1966), Econometrica 34(4) |
| 1990 Nobel: Markowitz, Miller, Sharpe | NobelPrize.org, Economic Sciences 1990: https://www.nobelprize.org/prizes/economic-sciences/1990/summary/ |
| Only market risk earns a premium; specific risk diversifiable | ep 027 (TAUGHT rows 191-192 FULL); CFA L1 PRR II; BKM ch. 9 |
| Beta definition | ep 014 (row 137 FULL), ep 018 (rows 154, 157-160) |
| Rates up → SML lifts → prices down; premium up → steeper → high beta falls most | CFA L1 PRR II (SML); BKM ch. 9; ep 007 (PV), ep 020 (row 169), ep 026 (row 187). Mechanism only, no market move claimed |
| Jensen's alpha on excess returns, 1968 | Jensen (1968), above; CFA L1 PRR II |
| Cost of equity uses CAPM; used in valuation, projects, impairment tests | CFA L1 Corporate Issuers "Cost of capital"; IAS 36 (impairment, discount rate) |
| **Real example: Vonovia goodwill test, Value-add segment** | Vonovia SE Annual Report 2025, Notes, "25 Intangible Assets", table "Parameters for WACC calculation – Value-add segment": https://report.vonovia.com/2025/q4/en/intangible-assets . 31 Dec 2025: risk-free rate 3.25%, market risk premium 5.25%, levered beta 1.01, WACC before tax 7.25%, growth 1.5%. 31 Dec 2024: 2.50%, 6.75%, 0.78, 6.62%. Text: risk-free rate "calculated as a three-month average using the Svensson method" (yield-curve fit; script: "from the government bond yield curve"); beta and equity ratios "determined on the basis of a peer comparison" (script: "taken from similar companies"). Cross-check of the 2024 figures: Annual Report 2024, note 25: https://report.vonovia.com/2024/q4/en?p=1130 (2.50%, 6.75%, 0.78, 6.62%; 2023: 2.75%, 7.00%, 0.73, 7.12%). As of 31 Dec 2025. |
| "roughly eight and a half" / "from roughly eight" | OUR CAPM calculation from Vonovia's inputs (Vonovia does not publish a separate cost of equity and does not use the word CAPM; the inputs are the standard CAPM set): 3.25 + 1.01 × 5.25 = 8.55% (2025); 2.50 + 0.78 × 6.75 = 7.77% (2024). Script says "In C A P M, that gives…" |
| Goodwill = price paid above net assets | IFRS 3 / CFA L1 Financial Statement Analysis |
| IDW FAUB lowered recommended market risk premium, October 2026; reason | FAUB (Fachausschuss für Unternehmensbewertung, IDW) decision 12 Oct 2026, published about 19 Oct 2026: before personal taxes 5.25-6.75% → 4.50-6.00%; after personal taxes 4.50-5.75% → 4.00-5.25%. Reasons reported: base rate (Basiszins) up since Sept 2025 (3.25% → 3.75%), implied return expectations stabilised, keeping the old range would push total returns above the roughly 6-10% observed in a normal inflation environment. Reported by Grant Thornton: https://www.grantthornton.de/themen/2026/faub-senkt-empfehlung-zur-marktrisikopramie-erneut/ ; Rödl & Partner (26 Oct 2026): https://www.roedl.com/insights/erneute-anpassung-der-marktrisikopraemie-durch-den-faub-des-idw-implikationen-fuer-die-rechnungslegung/ ; Kleeberg (20 Oct 2026): https://www.kleeberg.de/2026/10/20/faub-veroeffentlicht-neue-kapitalkostenempfehlung-fuer-die-marktrisikopraemie/ . IDW's own notice not fetched (see Doubts). Script says only "lowered its recommended range… again" and the reason; no numbers spoken. "Again": previous cut Sept 2025 (Grant Thornton 2025: https://www.grantthornton.de/themen/2025/faub-veroeffentlicht-angepasste-empfehlung-zur-hoehe-der-marktrisikopraemie/). |
| Raw vs adjusted beta; drift toward one | ep 018 row 160 (Blume 1971/1975); Bloomberg-style adjustment 2/3 raw + 1/3 × 1 (BKM ch. 8) — script says only "part of the way there" |
| Premium from history, today's prices, surveys | ep 026 row 188 |
| Black, Jensen and Scholes (1972): low-beta earned more than predicted, high-beta less (flat SML) | Black, F., Jensen, M. and Scholes, M. (1972), "The Capital Asset Pricing Model: Some Empirical Tests", in M. Jensen (ed.), Studies in the Theory of Capital Markets, Praeger; summarised in Fama and French (2004) |
| Fama and French (1992): almost no link between beta and average return among US shares | Fama, E. and French, K. (1992), "The Cross-Section of Expected Stock Returns", Journal of Finance 47(2), 427-465 (NYSE, AMEX, Nasdaq, 1963-1990: "the relation between β and average return is flat") |
| Fama and French (2004) review: record poor; several reasons | Fama and French (2004), "The Capital Asset Pricing Model: Theory and Evidence", Journal of Economic Perspectives 18(3), 25-46: https://ideas.repec.org/a/aea/jecper/v18y2004i3p25-46.html . Abstract: empirical record "poor enough to invalidate the way it is used in applications"; may reflect theoretical failings (simplifying assumptions; the paper's later sections point to other risks/factors) and/or "poor proxies for the market portfolio". Script gives both reasons ("risks the model leaves out, and a market index that is a poor stand-in for all wealth"), not a single cause (check 9). |
| Roll (1977): true market portfolio unobservable | Roll, R. (1977), "A Critique of the Asset Pricing Theory's Tests Part I", Journal of Financial Economics 4(2), 129-176 |
| Graham and Harvey (2001): 392 CFOs; about three quarters use CAPM | Graham, J. and Harvey, C. (2001), "The Theory and Practice of Corporate Finance: Evidence from the Field", Journal of Financial Economics 60(2-3), 187-243 (abstract: 392 CFOs; "large firms rely heavily on… the capital asset pricing model": https://casact.org/abstract/theory-and-practice-corporate-finance-evidence-field). The figure 73.5% "always or almost always" use CAPM to estimate the cost of equity is in the paper's cost-of-capital section (Table 3 / Fig. 3); script "about three quarters". |
| "Other models add more factors" | Not taught; Sunday W5 #6 (factor models) |

Check 9 (statistical precision): beta in CAPM is defined on excess returns (equal to raw-return beta with a constant safe rate; ep 018 betas were raw daily returns). Alpha = Jensen's alpha on excess returns, stated in script ("measured on returns above the safe rate"). No significance test or confidence range spoken.

No market-move causes claimed. No buy advice. No personal data.

## Questions: concepts needed (TAUGHT.md grades)
| Question | Concepts needed | Grade and row | Result |
|---|---|---|---|
| Interview: beta 1.5, CAPM expected return, why wrong | CAPM (this episode, FULL, proposed row 224); beta (row 137 FULL ep014; re-explained here; reviewed ep033); market risk premium as an estimate (row 188 FULL ep026; re-mentioned here in "what a pro checks"); beta is an estimate with a range (row 157 FULL ep018; reviewed ep033 Q2); beta changes over time (row 158 FULL ep018; reviewed ep033 Q2); flat SML (this episode, FULL, proposed row 228); specific vs market risk (rows 191-192 FULL ep027; reviewed ep033 Q4; re-explained here) | PASS |
| Q1 huge specific risk, beta one | specific vs market risk, only market risk paid (rows 191-192 FULL; reviewed ep033; re-explained here); CAPM (this ep, FULL) | PASS |
| Q2 safe rate up, premium same: SML and prices | SML and what moves it (this ep, FULL, proposed row 225); present value / required return → lower price (row 67 FULL ep007; re-explained in this lesson in one sentence; also row 169 FULL ep020) | PASS |
| Q3 beat the market but negative alpha | Jensen's alpha (this ep, FULL, proposed row 226: definition, mechanism, beta 1.5 example); beta (row 137 FULL; cue in answer context) | PASS |
| Q4 older idea: do high measured betas drift, toward what | adjusted beta / drift toward one (row 160 FULL ep018; re-explained in this lesson's "what a pro checks"; cue in the question defines beta and says betas are estimates) | PASS |
- Teaser: ep 037 = slot C, Founder to Investor lesson 1, business models: who pays, for what, how often, Spotify free and paid tiers (part brief). Matches.

## Doubts for the lead
1. IDW FAUB October 2026 change: verified only through three independent audit/advisory-firm reports (Grant Thornton, Rödl & Partner, Kleeberg), which agree; IDW's own notice was not fetched. No numbers from it are spoken.
2. Vonovia does not name "CAPM" in the note; it lists risk-free rate, market risk premium and levered beta (the CAPM set). The 8.55% / 7.77% cost-of-equity figures are our own calculation, flagged as such in the script ("In C A P M, that gives…").
3. Graham and Harvey 73.5%: abstract verified online; the exact percentage is from the paper body (well-known figure), not re-read in full here.

## Ledger
Proposed TAUGHT rows 220 to 228 (row 229 unused; 220 CAL/best line, 221 Treasury bill LIGHT, 222 separation, 223 market portfolio/CML LIGHT, 224 CAPM, 225 SML, 226 Jensen alpha, 227 cost of equity inputs, 228 flat SML + Roll), GLOSSARY lines and INTERVIEW_BANK entry: /tmp/run/ledger_036.md. Shared files not edited.

## Critic round 1 fixes (applied by the lead)
- Two spoken formulas removed (check 7): the CAPM sentence and the interview model answer now describe the mechanism in words; the formula stays only in these notes.
