# CRITIC REPORT: The Company File plan v1 (20 Dec 2026)

Critic: a fresh agent that did not write the plan. Files checked: `COMPANY_FILE_PLAN.md`, `COMPANY_FILE_SCHEDULE.csv`, `sp500_top80_weights_2026-12-20.txt`, `build_schedule.py`; repo `daily-brief` at `543dff2` (current main: "FLOW_STATUS: nightly Flow writer scheduled task id"): CRITIC.md, STORIES.md, stories/TOPICS.md, stories/STATUS.md, CURRICULUM.md, SCHEDULE.csv, STATUS.md, WRITER.md, SOURCES.md.

**VERDICT: FIX** (9 FIX, 10 NOTE). The idea and templates are sound. But the weights file is not an index-weight file, and the sector maps clash with Sector Passport. Both must be fixed before the schedule is final.

---

## A. Weights and scope

**1. FIX: the "weights" are shares of total market value, not S&P 500 index weights.**
Evidence: the source page's own heading is "Weights based on a total market capitalization of $66.55T" (https://www.slickcharts.com/sp500/analysis, and the same figures on https://www.slickcharts.com/sp500). The page says nothing about float. S&P 500 weights are float-adjusted, and the ETF holdings show it. Vanguard VOO holdings as of 30 Nov 2026 (https://companiesmarketcap.com/vanguard-sp-500-etf/holdings/) and SPDR SPY as of 19 Nov 2026 (https://stockanalysis.com/etf/spy/holdings) agree with each other but not with the file. The companies that differ most all have a large owner whose shares are not counted as free float:

| Company | File (20 Dec) | VOO (30 Nov) | SPY (19 Nov) | Large owner |
|---|---|---|---|---|
| Walmart | 1.45 | 0.91 | 0.91 | Walton family |
| Tesla | 2.34 | 1.84 | 1.70 | Musk |
| Oracle | 0.56 | 0.34 | n/a | Ellison |
| Dell | 0.33 | 0.16 | n/a | Michael Dell |
| T-Mobile US | 0.26 | not in top 140 | n/a | Deutsche Telekom |
| Meta | 2.74 | 2.20 | 2.12 | Zuckerberg |
| Berkshire | 1.84 | 1.69 | 1.72 | Buffett |

Three weeks of price moves cannot halve Dell or cut Walmart by 40%, so the gap is the float adjustment. The file's total of $66.6 trillion is a total market value, not an index figure.
Effects:
- Every `index_weight_pct` in the CSV, and every spoken "share of the S&P 500", would be wrong for these names. Critic check K7 would fail them.
- The 0.33% solo threshold picks the wrong companies. With float weights, Dell (0.16), Oracle (0.34), Morgan Stanley (0.32) and Arista (0.30) sit at or below it.
- The giant rule ("the top 10 lines") changes. With VOO weights, Eli Lilly (1.76) is 10th and Berkshire (1.69) is 11th.

Fix: rebuild the file from an ETF holdings file dated after the 18 Dec 2026 quarterly rebalance. Use IVV, SPY or VOO; ishares.com is blocked from this session. Label it "index weight, float-adjusted". If total market value is kept for teaching, call it "share of total market value", never "index weight".

**2. NOTE: the headline numbers survive; the list at the edge does not.** From the VOO data (30 Nov):
- top 10 lines = 36.9% (plan: 36.7%)
- top 50 = 62.1% (plan: 62.8%)
- top 100 = 74.2% (plan: 74.7%)
- top 136 lines = 79.6%, and 140 lines (139 companies) = 80.1% (plan: 136 lines = 80.1%)

So "about 135 to 140 companies make 80%" still holds. The membership near the cutoff changes, though:
- In the plan, not in VOO's top 140: Airbnb, Constellation Energy, HCA, Synopsys, T-Mobile US, Williams.
- In VOO's top 140, missing from the plan: ServiceNow, Adobe, Cadence, CSX, Emerson, Trane, Johnson Controls, PNC, U.S. Bancorp, Mondelez.

ServiceNow and Adobe fall out on the file's figures (0.12% each) but are in on float weights. Recheck after the rebuild.

**3. FIX: sector order and "IT, about 32% of the index" come only from the top 136 lines.** `build_schedule.py` adds up sector weights (`secw`) over the 136 names only. Results: Industrials 4.16%, Communication Services 9.58% (ahead of Financials 9.27%), Consumer Staples 4.25% (ahead of Industrials). Industrials and Financials have many mid-size members below the cutoff, so their full-index weights are much higher. The order "biggest sector first", the rotation shares, and the sector maps' spoken "share of the S&P 500" must use full-index sector weights. Source: the S&P DJI monthly US sector dashboard (https://www.spglobal.com/spdji/en/documents/performance-reports/dashboard-us-sector-2026-11.pdf; the fetch failed here, so retry it in the writer run).

**4. NOTE: GICS sectors in the file are all correct.** Checked from memory, with the doubtful ones reasoned out:
- Visa, Mastercard: Financials (moved March 2023).
- Uber: Industrials (passenger ground transportation).
- ADP: Industrials (moved 2023).
- AppLovin: IT (application software).
- Amazon, Tesla, Booking: Consumer Discretionary.
- Netflix, Disney, Alphabet, Meta, Verizon, T-Mobile, AT&T, Comcast: Communication Services.
- Linde, Newmont: Materials.
- GE Vernova, Quanta, Howmet: Industrials.
- Constellation Energy: Utilities.
- Motorola Solutions, Corning, Amphenol: IT.

The next GICS revision changes only sub-industries and takes effect in 2028 (S&P DJI and MSCI, 30 Nov 2026: https://press.spglobal.com/2026-11-30-S-P-DOW-JONES-INDICES-AND-MSCI-ANNOUNCE-REVISIONS-TO-THE-GLOBAL-INDUSTRY-CLASSIFICATION-STANDARD-GICS-R-STRUCTURE-IN-2028). It doesn't affect this run, though the list of affected companies goes to clients in Jan 2027. Also, SPY lists the XOM line as "ExxonMobil Holdings Corporation": the writer should check the company's current legal name.

**5. NOTE: the Nasdaq names outside the S&P 500 are right, but the list has gaps.**
- Nasdaq-100 members as of 12 Dec (https://stockanalysis.com/list/nasdaq-100-stocks/): ASML (0.60%), Shopify (0.95%), Arm (0.33%), MercadoLibre (0.36%). None of them is in the S&P 500 list.
- The annual reconstitution (Nasdaq, 12 Dec 2026, effective before the open on Mon 21 Dec: https://mondovisione.com/news/nasdaq-announces-annual-reconstitution-of-the-nasdaq100-index-20261212/) removes Alnylam, CoreWeave, DexCom, Microchip and Old Dominion. It adds Anthropic, General Motors, Hilton, Kimberly-Clark and Medline. Arm, Shopify, MercadoLibre and ASML stay.
- AstraZeneca is no longer a Nasdaq-100 member. That is fine, because the plan only places it in "Europe's drug makers".
- Missing: PDD Holdings (about $130 bn, bigger than MercadoLibre at about $74 bn), and Anthropic from 21 Dec.
- If Anthropic is ever covered, the episode must say that the podcast is written with Anthropic's model (a conflict of interest), and the critic should be extra strict on it.

## B. Plan logic and overlap

**6. FIX: all 11 sector maps (K003 to K013, 5 to 19 Jan) play before Sector Passport opens.**
- SP opens after W11. SCHEDULE.csv says 9 Jan, but STATUS.md (20 Dec) reports about 6 days of drift, so SP opens around mid to late January.
- A sector map's "how the sector makes money" is exactly SP Level 1's job ("L1: how it makes money"). Examples: the IT map comes before SP-01 Software and SP-02 Semiconductors (fabless and foundry, Nvidia and TSMC). The Health Care map comes before SP-09 (Novo Nordisk and GLP-1 drugs).
- So the plan's rule in section 6 ("never repeats an SP lesson's worked example; points back to SP lessons already played") cannot be met by any map.
- Fix options: (a) play each sector map after that sector's SP L1 lesson, right before the sector's first company episode; or (b) cut the maps to a who's-who tour (biggest names, links, index share) with no "how it makes money" part, and play them after W11.

**7. FIX: some company episodes play before the series lesson that owns the same worked example.** Dates are SCHEDULE.csv estimates, about a week later after drift; the order stays the same.
- K015 Apple part 2 (21 Jan) comes before DC-17, "Capital allocation" (16 Feb), whose example is Apple's capital return programme. Leave buybacks to DC-17.
- K018 Eli Lilly (26 Jan) and K019 Novo Nordisk (27 Jan) come on or before SP-09, which uses Novo and GLP-1 drugs (27 Jan, so the same day as K019).
- K035 JPMorgan (18 Feb) comes before SP-22 (JPMorgan annual report: interest margin, loan losses, CET1 ratio; 24 Feb).
- K031 ExxonMobil (12 Feb) comes before SP-30 (valuing ExxonMobil, buybacks). It must also point back to DC-04, "Exxon and Mobil" (ep 092, 20 Dec).

Fix: add a rule in section 6: "if a series lesson later uses this company as its worked example, the Company File leaves that angle to the lesson (one line at most)". Or move these episodes after the lesson.

**8. FIX: Amazon part 1 and Berkshire part 1 would retell Stories that have already played.**
- Stories S002 Amazon (Sun 20 Dec; stories/STATUS.md) is the Amazon founding story. S006 (Buffett, the partnership letters, 19 Dec) and S009 (Munger, 23 Dec) are the Berkshire story.
- Section 6 says the Company File "doesn't retell" them, so a giant's "part 1: the story" for these two has little left to say.
- Fix: make Amazon and Berkshire one episode each with a 30-second recap that points back. Or start their part 1 where the Story ended (Amazon after 2001; Berkshire after 1970). Also point back to S005 Toyota (18 Dec) in K103, and to S048 Fink and BlackRock (6 Feb) in K091.

**9. FIX: the timing claims are stale.**
- "W10 and W11, from 30 Dec" is out of date. STATUS.md says the course is at W8 #1 on Mon 21 Dec, with about 6 days of drift, so the accounts lessons start around 5 Jan.
- So K002 (Mon 4 Jan, "the money, the debt and the valuation question") would come before the accounts block it should point back to. It would also go against WRITER.md's no-forward-links rule.
- The valuation lessons (W24, about March) and the credit lessons (W16 to W18 bonds, from late January) also come after the first giant episodes. Those episodes include "the lender's view: investment grade".
- Fix: (a) teach every term in the Company File itself with an everyday picture (allowed, but then say so in section 5); or (b) move K002 after W10; and (c) keep the lender's view at a "who would lose first" level until bonds are taught.
- Rewrite section 5 so it doesn't name fixed dates.

**10. NOTE: the pilot on Thu 31 Dec is consistent, but the other buffer days are not.**
- Stories already plays on buffer days, and the Company File isn't quizzed, so a pilot on 31 Dec fits STORIES.md section 1.
- WRITER.md says buffer days have "no new lessons", yet the schedule plays new episodes on Good Friday 26 Mar (K061 SAP) and Easter Monday 29 Mar (K062 Morgan Stanley). Decide this one way and write it down.
- Feedback time is short: the Sunday 3 Jan writer would write K002 to K006 only three days after the pilot.
- No writer exists for K001 yet (the scheduled task needs Ehsan's yes), so name who writes it and when (by 30 Dec).

**11. NOTE: the Stories change needs edits to TOPICS.md and STORIES.md before the Saturday 2 Jan Stories run.**
- The writer on 2 Jan writes 4 to 9 Jan. S019's teaser must point to Wed S021, not to S020 Walmart.
- TOPICS.md says "Numbers S001 to S048 in date order": decide whether to renumber or leave gaps.
- STORIES.md sections 1 and 6 ("six stories a week") and section 9 need updating.
- Boeing loses depth. S044 was planned as a full 737 MAX story with five official reports; in K094 it becomes about 3 minutes in a four-company group. Consider a solo episode for Boeing.

**12. FIX: the group episodes don't fit the length.**
- The group template is: shared idea, then "3 minutes per company", then compare, ripple map, pitch with `[pause 30]` and close. With 4 companies that is 12 minutes for the companies alone, above the 10 to 12 minute cap.
- 3 x 4 numbers in one episode also goes against "few numbers".
- 13 of the 30 groups have 4 companies.
- Fix: 2 minutes and 2 numbers per company in 4-company groups, or a 14-minute cap for groups.

**13. FIX: ripple-map "likely links" without a source break the never-invent rule.** Section 4.5 allows an unsourced link if it is "said as a likely link". CRITIC.md check 3 and Stories S3 say no cause without a source. Require a published source even for a likely link (an analyst, an industry body, or the company naming its competitors or suppliers). If there is none, say "we don't know of a published link" and leave it out.

**14. NOTE: no view on the shares versus the bear case.** Published bear cases are often about valuation ("overvalued at X times earnings"). That breaks the "no cheap or expensive" rule even when someone else said it. Add this to K5: the bear case is about the business (demand, competition, debt, regulation, governance). A valuation critique may only be described as "some analysts argue the price already assumes ...", attributed and dated, never endorsed.

## C. Sources and feasibility

**15. NOTE: EDGAR.** The SEC allows automated access with a declared User-Agent (its fair-access policy asks for contact details), but the fetch tool's robots rule blocks it. The project's privacy rule forbids sending Ehsan's details. So test `data.sec.gov` (XBRL company facts) through the shell with a generic client name in the pilot, and use investor-relations PDFs as the fallback. Many investor-relations sites also block bots. Non-US companies (Samsung, Aramco, Tencent, Alibaba) need their own annual reports, sometimes only in local-language versions. Credit ratings are seldom in a 10-K, and the agencies' pages need a login. Allow "rating not disclosed by the company" as an outcome.

**16. NOTE: index weights have no free tier-1 source.** S&P DJI publishes only the top 10 in its factsheet. SOURCES.md tier 1 lists "index provider pages". Allow ETF holdings files (IVV, SPY, VOO) as the practical source and say so in section 5.

## D. Wording and accuracy in the plan

**17. FIX: the count is wrong.**
- Section 2 says "Solo 44 + 5". The CSV has 42 US solos plus 5 non-US: lines 11 to 53 are 43 names, and Linde goes to a group. The total of 108 is correct (2 + 11 + 18 + 42 + 5 + 30).
- "Every other company with at least 0.33% (Eli Lilly to Dell)" is also inaccurate. Linde (0.34) is in a group, and Disney and GE Vernova (0.33) come after Dell.

**18. NOTE: "Supply-chain links sit next to each other"** is true only for Nvidia, TSMC and ASML. Micron and Samsung, Oracle and SAP, and Eli Lilly and Novo Nordisk are competitors. Say "suppliers and rivals sit next to each other".

**19. NOTE: small wording and labelling points.**
- "The tools behind chips" includes Corning, whose main businesses are optical fibre, display glass and specialty materials, not chip tools. Retitle the group or move Corning to "Networks, connectors and security".
- "Oil producers and pipelines" includes Shell and Saudi Aramco, which are integrated companies (they also refine and sell).
- Accents differ: the CSV has "Hermes" and "Nestle", the plan has "Hermès" and "Nestlé". Check how the voice says them.

Sources used: the URLs above. Web budget: 12 calls (4 searches, 8 fetches; 1 fetch failed, and ishares.com is blocked by this session's network policy).

---

## Round 2 (20 Dec 2026, plan v2)

Critic: a fresh agent. Files checked: `COMPANY_FILE_PLAN.md` (v2), `COMPANY_FILE_SCHEDULE.csv`, `build_schedule.py`, `sp500_top80_weights_VOO_2026-11-30.txt`; repo `daily-brief` at `543dff2` (CURRICULUM.md, SCHEDULE.csv, STATUS.md, STORIES.md, stories/TOPICS.md). No web fetches used.

**VERDICT: FIX** (4 FIX, 10 NOTE). The weights, coverage and counts are now right. The main open problem is the new "no clash" rule: as written it can't be applied, and the CSV doesn't apply it.

### Checked and correct
- **Cumulative weights (section 1)**, recomputed from the weights file: top 10 lines 36.86%, top 50 62.14%, top 100 74.17%, top 140 80.13%. 139 rows (GOOG folded into GOOGL), so 139 companies. All match the plan.
- **Counts:** the CSV has 107 rows: 2 primers, 11 sector maps, 16 giant parts, 41 solos, 5 non-US solos and 32 groups (23 with 3 companies, 9 with 4). That matches the section 2 table. Every date falls on a weekday, from Thu 31 Dec 2026 to Mon 31 May 2027.
- **Coverage:** all 139 US names appear exactly once (the 8 giants twice, once per part, by design). The 20 non-US names appear once each. None of the six dropped names (Airbnb, Constellation, HCA, Synopsys, T-Mobile, Williams) is left in. Rerunning `build_schedule.py` gives a byte-identical CSV.
- **Sectors of the 10 new names** are all correct under GICS: ServiceNow, Adobe and Cadence (IT); CSX, Emerson, Trane and Johnson Controls (Industrials); PNC and U.S. Bancorp (Financials); Mondelez (Consumer Staples). Their group placements make sense.
- **Neighbours:** every sector map comes right before its sector's first company. The order Nvidia part 2, TSMC, ASML; Micron, Samsung; Oracle, SAP; and Eli Lilly part 2, Novo holds in the CSV.
- **Weights:** the round-1 VOO spot checks match the file (Walmart 0.91, Tesla 1.84, Oracle 0.34, Dell 0.16, Meta 2.20, Berkshire 1.69, Lilly 1.76).

### Items

**1. FIX: the "no clash" rule (section 2) can't be applied as written, and the CSV ignores it.**
Rule: if a Company File company is the main example of an unplayed course or series lesson, the episode moves to after that lesson. Checked against CURRICULUM.md and SCHEDULE.csv (nominal dates; add about 6 days of drift, STATUS.md):

| CF episode | CSV date | Lesson using the company | Lesson date (nominal) |
|---|---|---|---|
| K005 Apple pt 2 | 7 Jan | DC-17 Apple capital return | 16 Feb |
| K009-K011 Eli Lilly, Novo | 13-15 Jan | SP-09 Novo, GLP-1 drugs; SP-45 Novo and Eli Lilly | 27 Jan; 5 Jun |
| K015-K016 Alphabet | 21-22 Jan | SP-27 (Alphabet 10-K, buybacks) | 16 Apr |
| K023 TSMC | 2 Feb | SP-38 TSMC, CHIPS Act | 16 May |
| K024 ASML | 3 Feb | SP-26 ASML order book | 15 Apr |
| K025 JPMorgan | 4 Feb | SP-22 JPMorgan annual report | 24 Feb |
| K027 ExxonMobil | 8 Feb | SP-30 ExxonMobil | 21 Apr |
| K028-K029 Microsoft | 9-10 Feb | SP-25 "Microsoft or SAP" | 14 Apr |
| **K035-K036 Tesla** | 18-19 Feb | **SP-20 VW and Tesla deliveries** (not in the plan's examples) | 22 Feb |
| **K082 SAP** | 26 Apr | **SP-37 SAP annual report and margin guidance** | 15 May |
| **K101 (Nestlé)** | 21 May | **SP-40 Nestlé Vital Pursuit** | 22 May |

Applied literally, the rule moves about a dozen episodes, mostly giants, into April to June. Eli Lilly and Novo would move past SP-45 (about 11 Jun), after the run ends on 31 May. The run would then end with the biggest names, the opposite of section 2's order. Moving episodes also breaks the giant parts (they'd no longer play back to back) and the "map just before the sector's first company" placement (for example, the Energy map K026 would sit in front of Chevron K048).
Fix: (a) Narrow the rule. Move an episode only when a level 1 or 2 lesson uses the company for the *same angle* within the next few weeks. In every other case, the Company File leaves that angle (buybacks, net interest margin, valuation and so on) to the lesson, in one line at most. That was round 1's first option. (b) Put the moves into `build_schedule.py` so the CSV dates are real. Tell the writer to add the STATUS.md drift to SCHEDULE.csv dates when it checks.

**2. FIX: the Health Care block plays before SP-09, and JPMorgan before SP-10.**
K009 to K011 (Eli Lilly parts 1 and 2, then Novo, 13 to 15 Jan) play about two to three weeks before SP-09, "Patents, trials and blockbusters (Novo Nordisk and GLP-1 drugs)" (nominal 27 Jan, about 2 Feb with drift). Lilly's story today is the GLP-1 story, so both episodes would teach SP-09's level 1 angle and its example first. The plan's rule names only Novo. In the same way, K025 JPMorgan (4 Feb) plays before SP-10, "Banks: borrow short, lend long" (30 Jan nominal, about 5 Feb with drift).
Fix: start the Health Care block after SP-09 has played, and play JPMorgan after SP-10. Or keep the dates and cut the angle to one line that points forward to nothing ("how drug patents work is its own lesson").

**3. FIX: "Plus 18 important companies outside the S&P 500" (section 1) should be 20.** The list itself names 20 (5 solos and 15 in groups), and the CSV has 20.

**4. FIX: "Every other company with at least 0.32% of the index" (section 2, Solo row) is still not true.** This is round-1 item 17 again. Linde (0.39%) and Gilead (0.34%) are above the line but go into groups (`IN_GROUPS` in the script). Fix: add "except Linde and Gilead, which lead group episodes", or make them solos (43 + 5 solos; Gas/gold/mining and Big pharma groups then need a new lead, and the total changes to 109 unless two groups merge).

**5. NOTE: round-1 items, status.**
- Resolved: 1 (float weights), 3 (the plan no longer claims an order by weight; tours take S&P DJI figures), 8 (Amazon and Berkshire get one episode each), 13 (ripple-map links need a source), 14 (the bear case is about the business), 15 and 16 (EDGAR and ETF sources), 18 (the neighbours rule now says "suppliers and close rivals").
- Acceptably handled: 6 (tours cut to a who's-who; they still play before each sector's SP level 1 lesson, for example the IT tour on 5 Jan against SP-01 around 15 Jan, so a tour must not explain how the sector makes money), 9 (terms explained in place), 10 (buffer days: decided that episodes play on them; K001 is written "in this thread", but add a deadline, say by Wed 30 Dec).
- Partly open: 7 (see items 1 and 2); 11 (STORIES.md and TOPICS.md edits are still to do before Sat 2 Jan, and Boeing is still about 2 minutes in a 4-company group, K083); 12 (see item 9); 19 (Corning is still in a chips group, see item 7; Shell and Aramco sit under "Oil producers" although both are integrated; the CSV still has "Hermes" and "Nestle" while the plan has "Hermès" and "Nestlé").

**6. NOTE: the sector labels on two mixed groups are wrong.** K102 "China's internet platforms" is labelled Communication Services, but under GICS Alibaba and PDD are Consumer Discretionary (broadline retail); only Tencent is Communication Services. K107 "Nasdaq names outside the S&P 500" is labelled IT, but MercadoLibre is Consumer Discretionary. Label both "mixed" in the CSV and in the episode, or the K7 check (sector matches the data) fails.

**7. NOTE: the group title "The tools and materials behind chips" (KLA, Cadence, Corning) still stretches Corning.** Corning's main businesses are optical communications, display glass and specialty materials. Either say so in the episode, or move Corning to "Networks, connectors and security", the fibre link.

**8. NOTE: "So the biggest names come first" overstates it.** Amazon (4.01%) is K018, behind GE Aerospace (0.54%). Microsoft (5.71%) is K028, behind JPMorgan, ExxonMobil and Walmart. The interleave puts each *sector's* biggest name first. Say "each sector starts with its biggest company, and the group episodes mostly come in the second half". Also, "in proportion to how many it has" is unclear. Better: "in proportion to its number of episodes, so every sector is spread across the run".

**9. NOTE: group timing is still tight.** At 1,600 to 1,850 words for 10 to 12 minutes (about 155 to 160 words a minute), a 3-company group spends about 9 minutes on the companies. That leaves about 2 to 3 minutes for the shared idea, the comparison, the ripple map, the `[pause 30]` with a 60-word model answer, and the close. It will run over. Use about 2.5 minutes per company in 3-company groups. For numbers, "2 or 3 per company" allows up to 12 in a 4-company group; cap it at 2 there, as round 1 proposed.

**10. NOTE: primer part 2 (K002, 4 Jan) plays before the accounts block finishes and long before valuation (W24).** Under section 5 ("never teaches a full method"), "the valuation question" should stay at the level of the questions an analyst asks: no multiples, no discounting.

**11. NOTE: the Sunday writer can collide with the Stories overflow.** STORIES.md section 5, step 2 sends unfinished stories to "Sunday after 12:00 Berlin", the same window as the Company File writer (Sunday 13:00). If both run, they share the web-fetch limit. Start the Company File writer later on Sunday, or let it go second.

**12. NOTE: the weights source is an aggregator copy, as a share of fund assets.** The VOO figures come from companiesmarketcap.com, not Vanguard's own file, and they are percentages of the fund's net assets (cash included), not the index itself. The difference is small. The weekly re-check should use the issuer's file where it can be reached, and the CSV column could be called "weight in VOO (proxy for index weight)".

**13. NOTE: the CSV weight for mixed groups adds up only the US members.** For example, K075 "Oil producers" shows 0.26 (ConocoPhillips alone), and K102, K106 and K107 show 0. That's fine, but the episode must not speak this figure as the group's "share of the index".

**14. NOTE: grammar and wording.** The plan reads cleanly overall. Small points: "v2 applies the critic's round 1" should read "applies the round-1 critic findings". In section 1, "the 18 Dec rebalance" is correct: the third Friday, effective before the open on Mon 21 Dec. 31 May 2027 is Memorial Day; US markets are shut that day, but this isn't a problem for the podcast.
