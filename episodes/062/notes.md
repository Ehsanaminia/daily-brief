# Ep 062 notes: Ethics, why trust is the product (MM W6-5), Sun 13 Dec 2026, slot A

## Markets (weekend, markets closed)
Source: News Lab `market-news-lab/data/prices.csv`, main, commit d357b8b ("Update prices for 2026-12-12", committed 12 Dec 2026 11:56 UTC = 12:56 Berlin, after Friday's US close). The 11 Dec rows now include US rows and replace the 11 Dec midday snapshot of commit 78d2ae9 (11:41 UTC; e.g. Brent 83.69 → 84.77, DAX 25,130 → 25,316). Ep 056 called the 11 Dec rows a snapshot; ep 062 says they are now complete closes. Closes used: Fri 11 Dec; week = Fri 4 Dec close to Fri 11 Dec close. Recomputed by `markets_calc.py`.

| Market | Fri 11 Dec close | Fri vs Thu | Week | Spoken |
|---|---|---|---|---|
| S&P 500 | 7,066.17 | +0.28% | −3.16% | about a quarter of a percent; about 7,066; week about 3% |
| Nasdaq 100 | 26,312.85 | +1.28% | −2.17% | about one percent; week about 2% |
| DAX | 25,315.60 | −1.13% | −2.32% | about one percent; week about 2% |
| Euro Stoxx 50 | 6,075.43 | −0.74% | −2.03% | almost one percent; week about 2% |
| Brent | 84.77 | −6.00% | −7.49% | about 6%, about 85 dollars; week about 7.5% |
| Gold | 3,743.70 | −0.06% | −1.05% | flat, about 3,740; week about 1% |
| US 10-year yield | 4.883% | −0.046 pts | −0.139 pts (5.022 → 4.883) | about 4.88%; week about 14 basis points lower |
| Bitcoin | Sat 12 Dec snapshot 47,702 (saved 11:56 UTC) | | | about 47,700, snapshot |

Not quoted: EUR/USD (Fri −1.19% while the dollar index fell 0.15%, inconsistent; also Thu). Dollar index not quoted.
Why oil fell on Friday: no published report for Fri 11 Dec found that I could check (searches found reports for 3, 4, 7, 9 Dec only). Said "price data tells us what moved, not why".

## Lesson facts and sources
- Information gap (asymmetric information) and credence goods: standard economics (Akerlof 1970 "The Market for Lemons"; Darby and Karni 1973 credence goods). Plain-English use only; no term "asymmetric" spoken.
- Ep 017 taught that one year proves little (TAUGHT row 150, P value; S&P year example). Used as link, not a new claim.
- Wells Fargo: CFPB press release, 8 Sep 2016, "Consumer Financial Protection Bureau Fines Wells Fargo $100 Million for Widespread Illegal Practice of Secretly Opening Unauthorized Accounts" (consumerfinance.gov). Largest penalty the CFPB had imposed (at that time). "more than two million deposit and credit card accounts that may not have been authorized" (about 1.5 million deposit, about 565,000 credit card). Quote: "Spurred by sales targets and compensation incentives, employees boosted sales figures by covertly opening accounts." Also OCC 35 million and City and County of Los Angeles 50 million: total 185 million.
- Fed asset cap: Federal Reserve consent order Feb 2018 (growth restriction on total assets); removed: Federal Reserve press release 3 June 2025 (federalreserve.gov/newsevents/pressreleases/enforcement20250603a.htm); Wells Fargo newsroom same date. "about seven years". The 2018 order cited widespread consumer abuses and compliance breakdowns, so script says "after these and other failures".
- Conflict of interest handling (avoid, disclose, client first): CFA Institute Standards (VI(A) Disclosure of Conflicts, III(A) loyalty) as background only; the Standards themselves are taught in ep 063, so not named here. Round-number commission example is made up (3% of 100,000 = 3,000).
- Madoff: SEC Office of Inspector General, "Investigation of Failure of the SEC to Uncover Bernard Madoff's Ponzi Scheme", Report No. OIG-509 (public version 31 Aug 2009), executive summary: six substantive complaints June 1992 to Dec 2008 (about 16 years); three examinations and two investigations; never verified Madoff's trading with an independent third party (DTC, the Depository Trust Company, the central securities depository = "central record-keeper for shares"); OIG expert: verification is "the most critical step in examining or investigating a potential Ponzi scheme"; two 2001 articles questioned his returns; Markopolos 2005 complaint listed about 30 red flags (steady returns among them). Madoff's firm held the assets itself (self-custody) and issued the statements.
- Collapse Dec 2008 (arrest 11 Dec 2008); guilty plea 12 Mar 2009; sentence 150 years on 29 Jun 2009: FBI New York press release 29 Jun 2009 (archives.fbi.gov) and US Attorney SDNY press release.
- SEC custody rule amendments, 16 Dec 2009, press release 2009-269: advisers with custody must "engage an independent public accountant to conduct an annual 'surprise exam' to verify that client assets exist" (exceptions exist, e.g. some audited pooled funds; script says "in many cases"); if adviser or affiliate is the custodian, also an internal-control report.
- Trustee recoveries: madofftrustee.com Recoveries page, as of 24 Nov 2026: about 15.511 billion dollars recovered or agreed to recover; 14.799 billion distributed. Spoken "recovered, or agreed to recover, about fifteen and a half billion dollars ... as of late November 2026".
- "Gains about one percent every month" is a hypothetical red-flag example; Madoff's reported returns described as "unusually steady" (OIG summary: articles questioned returns; Markopolos red flags). Link to ep 039/061 smoothed prices (TAUGHT row 242, FULL; reviewed in ep 061).
- Counter-view: reputation as self-enforcement (Klein and Leffler 1981, "The Role of Market Forces in Assuring Contractual Performance", Journal of Political Economy): firms keep promises to protect future income. Script: fair to it, with the limit that punishment can come too late (Madoff ran for decades).
- Custody (ep 058, TAUGHT row 304, FULL; reviewed 059): used in idea three and Q4.
- Supporting source: fund-manager/docs/curriculum.md lesson 20 (Ethics: the CFA Code and Standards, inside information). Its interview question ("A friend gives you inside information. What do you do?") is NOT used: insider information is W6 #8, not yet taught.

## Questions: concepts needed and TAUGHT grades
| Question | Concepts needed | Grade |
|---|---|---|
| Checkpoint: conflict of interest | Conflict of interest | FULL ep 062 (new row 309: def + waiter picture + mechanism + commission and Wells Fargo examples) |
| Interview: why ethics matters beyond the law | Trust is the product / information gap (062, new 308 FULL); conflict of interest and handling (309, 310 FULL); independent custody and verification (311 FULL; custody row 304 FULL ep 058) | FULL |
| Q1 why trust is the product | Information gap, trust is the product (308) | FULL ep 062 |
| Q2 commission conflict, three ways | Conflict of interest (309), avoid-disclose-client first (310) | FULL ep 062 |
| Q3 Madoff missing check | Independent custody and verification (311); Madoff case | FULL ep 062 |
| Q4 older: custody when a broker fails | Custody row 304 (FULL ep 058; reviewed ep 059 = within the last 4 episodes is not strict, so cue given in the question) | FULL + cue |

Words: about 1,890 spoken (pauses excluded). Max two numbers per sentence checked by hand (index names like "S and P 500" not counted as numbers, as in earlier episodes).
