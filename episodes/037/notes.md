# Ep 037 notes (Sat 5 Dec 2026, slot C: FI-01 Business models: who pays, for what, how often)

Series: Founder to Investor (FI), level 1, "open now" (CURRICULUM.md section 9). Rotation: Saturday C = Sector Passport, closed until W11; next open series in order (section 2 rule 3) = FI; FI used 0 of 3 this week. Real example: Spotify free with ads vs Premium (CURRICULUM.md FI-01). Markets: none (Saturday, slot A only); opening line links to ep 035. No News Lab prices used, so no prices.csv rows.
Supporting source (tier 4): fund-manager docs/curriculum.md lesson 16 "Industry analysis: competitive forces and moats" ("What makes a business great?") and lesson 11 "Profitability: margins" (origin/main, read 5 Dec). Consulted; no fact taken only from it.

## Sources
- **S1 Spotify Q3 2026 Update (shareholder deck), Form 6-K exhibit 99.1, 22 Oct 2026**: https://www.sec.gov/Archives/edgar/data/0001639920/000114036126040435/ef20084028_ex99-1.htm (also newsroom.spotify.com/2026-10-22/spotify-q3-2026-earnings/). Quarter ended 30 Sep 2026. Read 5 Dec 2026.
- **S2 Spotify Form 20-F for fiscal year ended 31 Dec 2025**: https://www.sec.gov/Archives/edgar/data/1639920/000162828026006874/ck0001639920-20251231.htm (same text: https://s29.q4cdn.com/175625835/files/doc_financials/2025/q4/Spotify-20-F-Filing.pdf). Read 5 Dec 2026.
- Business-model types, recurring revenue, gross margin, customer churn: CFA Program Level I, Corporate Issuers / Equity Investments (company analysis: business model, revenue drivers, "how the company makes money"); Damodaran, Investment Valuation (risk and predictability of cash flows feed the discount rate); Bodie-Kane-Marcus, Investments (gross margin in financial statement analysis). Present value and risk premium: TAUGHT rows 65, 67, 71, 187.

## Every number and claim (all "as of 30 Sep 2026" unless said)
| Spoken | Raw | Source |
|---|---|---|
| "almost eight hundred million people a month" | Total MAUs 788 m (+11% y/y) | S1: "Total MAUs grew 11% Y/Y to 788 million" |
| "about three hundred million Premium subscribers" | 306 m (+9% y/y; Q3 2025: 281 m) | S1: "Premium Subscribers grew 9% Y/Y to 306 million" |
| "most users do not pay" | Ad-supported MAUs 499 m vs 306 m subscribers | S1 summary table. Note: Spotify's ad-supported MAUs + Premium subscribers (805 m) exceed total MAUs (788 m) because the metrics are defined differently (subscriber accounts vs monthly active users); so we never add or subtract them on air and never say "x percent of users pay". |
| "almost five billion euros" revenue in the quarter | €4,969 m (+16% y/y; +14% constant currency) | S1 |
| "about ninety percent from Premium", "about ten percent from advertising" | Premium €4,487 m = 90.3%; Ad-supported €482 m = 9.7% | S1 (segment figures reflect Spotify's 1 Jan 2026 segment reclassification) |
| "a Premium subscriber paid about five euros a month" "on average, across all plans and countries" | Premium ARPU €4.95 per month (+9.3% y/y; +7.5% constant currency) | S1 |
| "a free listener brought in roughly a third of a euro a month in advertising" | Derived (ours, not a Spotify metric): 482 / 499 / 3 = €0.32 per ad-supported MAU per month (with average of Q2 and Q3 MAUs 496.5 m: €0.32). Ad revenue includes podcast advertising. | calc from S1 |
| "about fifteen times as much" | 4.95 / 0.32 = 15.4 | calc from S1 |
| Free tier is the funnel | "subscribers to our Premium Service are sourced primarily from converting users of our Ad-Supported Service" | S2, risk factors |
| Royalties to labels, publishers, other owners | "must pay all required royalties to record labels, music publishers, and other copyright owners in order to stream content" | S2 |
| "Premium margin improved because revenue grew faster than music and other content costs" | "Premium gains driven by Revenue growth outpacing music costs net of marketplace programs, audiobooks costs and video podcast costs" | S1. We do NOT claim a royalty share of revenue (not found in the parts of S2 read). |
| Premium "about thirty-five cents of each euro"; ad-supported "about nineteen cents" | Premium gross margin 34.5%; Ad-Supported gross margin 18.7%; total 33.0% | S1 |
| "Free listeners cost money to serve, because the songs still have to be paid for" | Ad-supported segment has its own cost of revenue (gross margin 18.7%, i.e. about 81% of ad revenue goes to cost of revenue) | S1 |
| Ad revenue and the economy | 20-F cites "impact from the macroeconomic environment on advertisers" as a factor in advertising revenue | S2 |
| "music ad pricing was soft, even as it sold more ad slots" | "music advertising performance was driven by growth in impressions sold, partially offset by softness in pricing" | S1. No cause for the softness is given or invented. |
| "Premium revenue grew about seventeen percent, and ad revenue about ten percent" (over that year) | Q3 2026 vs Q3 2025, reported currency: +17% and +10% (constant currency +15% and +9%) | S1 |
| "price increases helped lift what each subscriber paid in the past year, and its subscribers still grew" | "Excluding the impact of FX, ARPU growth was driven by price increase benefits, partially offset by product/market mix"; subscribers +9% y/y | S1 |
| "Spotify does not publish its churn rate" | No churn figure in S1 or the parts of S2 read; Spotify discloses MAUs, subscribers, ARPU, not churn | S1, S2 (as of 5 Dec 2026) |
| "Customers can cancel a monthly plan at any time, and Spotify's own report says so" | 20-F: subscribers "may cancel their subscriptions at any time" | S2 |
| Made-up churn: 2% a month → "about a fifth" a year | 1 − 0.98^12 = 21.5% | calc |
| Kitchen-table one-off sale; recession delays big purchases | Made-up; said as "a made-up example". Durable purchases are typically postponed in downturns (standard macro, CFA L1 Economics: business cycle, durable goods). Said "can drop sharply". |
| "Recurring revenue is worth more per euro" | Mechanism: more predictable cash flows → lower risk → lower discount rate → higher present value (Damodaran; CFA L1). Said "usually". No market multiples quoted. |
| "companies often cut their marketing budgets" in a slowdown | Advertising spending is cyclical (CFA L1 Economics; S2 macro risk language). Said "often", "can". |

Gross margin definition: (revenue − cost of revenue) / revenue. Formula only here, not spoken.

## Counter-view (CRITIC check 4)
Recurring revenue is not automatically safe or worth a premium: customers can cancel at any time (S2); price rises can raise churn; "subscription fatigue"; investors can overpay for subscription labels (a common practitioner critique of SaaS valuations; Damodaran's writing on user/subscriber-based valuation stresses that value depends on retention, revenue per user and cost to serve). Script gives this in one paragraph. Also fair to one-off businesses ("does not make it a bad business").

## CRITIC check 9
No alpha, Sharpe ratio, beta or confidence range used. Growth rates are reported-currency year-on-year (constant currency in this note).

## Questions: concepts needed (TAUGHT.md grades)
| Question | Concepts needed | Grade / row | Result |
|---|---|---|---|
| Interview: Spotify's model, who is the customer | business model (who pays, for what, how often): this episode, FULL (row 230); advertising model, user is not the customer: this episode, FULL (row 232); subscription/recurring: this episode, FULL (row 231/233); freemium funnel: this episode, FULL (row 234); gross margin: this episode, FULL (row 235); churn: this episode, FULL (row 237); ad revenue moves with the economy: this episode, FULL (row 232); royalties used only as "music costs" in the model answer, explained in the lesson (row 236 LIGHT, not asked) | PASS |
| Q1 ad business: who is the customer, what is sold | advertising model, user not the customer: this episode, FULL (row 232) | PASS |
| Q2 subscription vs one-off euro | recurring revenue more predictable → worth more: this episode, FULL (row 233); present value row 67 FULL (ep 007) and risk premium row 71 FULL (ep 026), both re-explained in this episode's primer and in link one | PASS |
| Q3 slowdown: which stream first | ad revenue moves with the economy: this episode, FULL (row 232; Spotify 20-F, Q3 ad pricing, growth comparison) | PASS |
| Q4 older term: risk premium | risk premium row 71 FULL (ep 026) and works-through-price row 187 FULL (ep 026); not reviewed in eps 031-034, so a one-sentence cue is given in the question (and in the primer) | PASS |

Primer (standalone series rule): present value (rows 65/67, FULL ep 007), risk premium (row 71/187, FULL ep 026), share price = expectations (row 22, FULL ep 002). No forward pointer to unplayed lessons ("Later in the series, some lessons become consultant's cases" describes the series format, names no lesson). Teaser = ep 038 review of the week (brief / STATUS.md). Opening links to ep 035 (markets, slot A) in the dated part only.

Voice notes: "Spotify", "freemium", "churn", "royalties" first appear in the feed. Numbers written as words.

## Ledger
Proposed TAUGHT.md rows 230 to 239, GLOSSARY.md lines and INTERVIEW_BANK.md entry: /tmp/run/ledger_037.md (shared files not edited by the writer).

## Critic round 1 fixes (applied by the lead)
- Spotify Q3 2026 Update: the Premium gross margin improvement is explained there as revenue growing faster than music, audiobook and video podcast costs (not "music costs as the key driver"). Script now says so.
- +17% Premium / +10% ads are year-on-year growth of Q3 2026 versus Q3 2025 (one quarter), now said that way.
- Recurring revenue and the risk premium: only market risk earns a premium (TAUGHT 192, ep 027; ep 036 today). Link one, Q2 and Q4 now rest on (1) more of the money likely to arrive (expected cash flows) and (2) subscriptions holding up better in an economy-wide slowdown (market risk). Sources: CFA L1 Portfolio Risk and Return II; Damodaran, Investment Valuation (firm-specific uncertainty belongs in expected cash flows).
- Forward pointer to consultant's cases removed. Interview model answer: "the cost of royalties" (LIGHT, row 236) replaced by "what the music costs it" (gross margin, row 235 FULL).
