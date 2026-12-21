# COMPANY FILE: the weekday company episode (slot P, from Thu 31 Dec 2026)

Ehsan, 20 Dec 2026 (thread "Plan company fundamentals series"): understand the companies that make up most of the US market (S&P 500 and Nasdaq, plus key companies outside them), and their sectors, from a fundamental point of view. Story first, only the most important numbers. Giants get more time; smaller companies are grouped 3 or 4 to an episode. Start with "what does a fundamental analyst actually check". Decided on the card: **one episode each weekday; Stories' company days fold into it.** Plan approved by Ehsan on 20 Dec 2026 ("Approve, write the pilot").

v3 applies the round-1 and round-2 critic findings (`company-file/CRITIC_REPORT_plan.md`): float-adjusted weights from an ETF holdings file, sector maps changed to a who's-who tour placed before each sector's first company, no clash with lessons that use the same company, Amazon and Berkshire not retold, group timing, ripple-map sourcing, PDD added, giant parts always back to back, Health Care and JPMorgan after their Sector Passport lessons.

## 1. Scope: the companies that make about 80% of the S&P 500
- **Weights:** Vanguard S&P 500 ETF (VOO) holdings as of 30 Nov 2026, as a share of the fund's assets (cash included; float-adjusted, so they track the index closely). Copied from companiesmarketcap.com's VOO holdings page; the weekly re-check uses the issuer's own file where it can be reached. Top 10 lines = 36.9%, top 50 = 62.1%, top 100 = 74.2%, **top 140 lines = 80.1%**. Alphabet has two share lines, so that is **139 companies**. List: `company-file/sp500_top80_weights_VOO_2026-11-30.txt`. The writer re-checks weights after the 18 Dec rebalance from an S&P 500 ETF holdings file (IVV, SPY or VOO) before each week's episodes. Names near the 80% line can swap in or out; that's noted in the schedule, never silent.
- **Plus 20 important companies outside the S&P 500:** TSMC, ASML, Samsung Electronics, Novo Nordisk and SAP get their own episodes. Arm, Shopify and MercadoLibre (Nasdaq-100 members outside the S&P 500), Tencent, Alibaba, PDD, LVMH, Hermès, Roche, AstraZeneca, Novartis, Nestlé, Saudi Aramco, Shell and BHP go into group episodes.
- The rest of the 500 waits. After the run, the list is refreshed and the next tier can be added.

## 2. Shape: 113 episodes, Thu 31 Dec 2026 to Tue 8 Jun 2027
| Type | Count | What it is |
|---|---|---|
| Primer | 2 | "How an analyst reads a company": an analyst's checklist told as a story. Part 1: the business, customers, suppliers, competitors, management. Part 2: the money, the debt, the valuation question and "what could go wrong". |
| Sector tour | 11 | "Who is who in the sector", one per GICS sector, played just before that sector's first company episode. It covers the sector's share of the S&P 500 (from S&P Dow Jones Indices data at the time of writing), its sub-industries, its biggest names, which other sectors it sells to or buys from, and the Company File episodes coming up. It doesn't teach how the sector makes money or how to value it; that's Sector Passport's job. |
| Giant, 2 parts | 8 x 2 = 16 | Apple, Nvidia, Microsoft, Alphabet, Broadcom, Meta, Tesla, Eli Lilly: the companies in the top 10 index lines, except Amazon (see Solo). Part 1: the story. Part 2: the business today. |
| Solo | 41 + 5 | Every other company with at least 0.32% of the index (Amazon, Berkshire Hathaway, JPMorgan down to GE Vernova and Morgan Stanley), except Linde and Gilead, which lead group episodes. Plus TSMC, ASML, Samsung, Novo Nordisk, SAP. Amazon and Berkshire get one episode each because Stories already told their early story (S002 Amazon; S006 and S009 Buffett and Munger): those episodes point back and cover the business today. |
| Group | 32 | 3 or 4 companies that share one business idea (for example "Refiners", "Medical devices", "Exchanges and ratings"). |
| Case file | 6 | Company stories moved from Stories (Wirecard, BMW, Maersk, Kodak, Boeing 737 MAX, Sony), each placed after the closest episode (section 3). |

**Order** (`company-file/SCHEDULE.csv`, made by `company-file/build_schedule.py`): the two primers, then companies. Each sector's episodes are spread evenly across the run, each sector starts with its biggest company, and the group episodes mostly come in the second half. The two mixed groups (Nasdaq names outside the S&P 500; China's internet platforms) close the run. A giant's two parts always play on consecutive weekdays. Suppliers and close rivals sit next to each other: Nvidia, then its chip maker TSMC and TSMC's machine maker ASML. Micron, then its rival Samsung. Oracle, then its rival SAP. Eli Lilly, then its rival Novo Nordisk.

**No clash with lessons:** two level-1 lessons teach the core of a company's story, so the schedule already plays those companies after them. The Health Care block (tour, Eli Lilly, Novo Nordisk) starts Fri 5 Feb, after SP-09 "Patents, trials and blockbusters (Novo Nordisk and GLP-1 drugs)". JPMorgan plays Thu 11 Feb, after SP-10 "Banks: borrow short, lend long". The dates allow for the course's current drift of about 6 days; the writer checks STATUS.md and moves the episode later if a lesson slips. In every other case the Company File keeps its date and leaves the lesson's angle to the lesson, in one line at most, with no pointer forward. Examples: Apple's buybacks (DC-17), Alphabet's stock-based pay (SP-27), TSMC and the CHIPS Act (SP-38), ASML's order book (SP-26), JPMorgan's annual report (SP-22), ExxonMobil (SP-30), Microsoft vs SAP (SP-25), Tesla's deliveries (SP-20), SAP's margin guidance (SP-37), Nestlé (SP-40), Novo and Eli Lilly (SP-45). When the lesson plays later, it can point back to the Company File episode.

## 3. Where it plays
- **Mon to Fri, one episode, own slot P**, right after The Flow (news first, then a company). Own numbering P001 to P113, folders `episodes/company-NNN/`, release tag `company-NNN`, file `road-to-cio-company-NNN.mp3` (`build/names.py`). Like Stories, it also plays on course buffer days (it isn't a lesson).
- **Stories:** from Tue 5 Jan 2027 the Tue/Fri company stories stop, and Stories runs four days a week: Mon/Thu economy, Wed/Sat investor portraits. Planned company stories for companies in the Company File (Walmart, McDonald's, Costco, Visa) are told there instead. The other six dropped company stories become Company File **case files** (Ehsan, 21 Dec 2026: "also the stories"): Wirecard (after Visa), BMW (after Tesla), Maersk (after "Moving goods and people"), Kodak (after Netflix), Boeing and the 737 MAX (after "Defence and aerospace") and Sony (after Disney). S017 Nokia (Fri 1 Jan) still plays. STORIES.md and stories/TOPICS.md changed on 20 Dec (PR 12).
- **Pilot:** P001 plays on Thu 31 Dec, a buffer day with no new lessons, so Ehsan can say keep or change before the series starts on Mon 4 Jan.

## 4. Episode templates (10 to 12 minutes, 1,600 to 1,850 spoken words at +12%)
**Company episode (solo, or a giant's part 2):**
1. Opening: "Road to CIO, The Company File", number, date, company, sector, and the one question this episode answers.
2. **The story:** founding and 3 to 5 turning points, in time order, with real people and dates.
3. **What it sells and who pays:** the business in one everyday picture. Main products, main customer types, where the money comes from.
4. **Who it depends on:** key suppliers, key competitors, and the main risks the company itself names in its annual report.
5. **The ripple map:** if this company grows or shrinks, who wins and who loses: suppliers, customers, competitors, lenders, its home region. Only links that a source states, such as a filing ("customer X was about 10% of revenue"), the other company's filing, or a named analyst or industry body (said as their view). With no source, the link is left out.
6. **Five numbers worth remembering:** at most five, in round numbers, "as of" the latest annual report or quarter. Usually revenue size, growth, profit margin, cash it generates, and debt or one sector-specific number. They are said once here and repeated in the summary. All other numbers go in notes.md only.
7. **The lender's view (one minute):** how much it owes compared with what it earns, in plain words. Whether its debt is "investment grade" (explained once as "lenders see it as safe"). Who would get hurt first if it failed. Ratings come from the company's own disclosure, "as of" the date. This stays at that level until the bond lessons (W16) have played.
8. **The critics:** the strongest published bear case about the business, not the share price. Sources can be named analysts, short-seller reports (said as such), regulators, or court cases "as of" the date. Always at least one.
9. **What to watch next:** the next results date (from investor relations) and 3 things to check then.
10. **30-second pitch:** "Tell it back: what it does, how it makes money, one risk." `[pause 30]`, then a model answer of about 60 words that uses only facts from this episode.
11. Close: "This is a profile of a company, not a view on its shares. Educational, not financial advice."

**Giant part 1 (the story):** sections 1, 2 (longer, 5 to 7 turning points), 3 (short), and "what the story teaches" with one counter-view, then the pitch and close. Part 2 is the full template, with the story cut to a 30-second recap.

**Group episode:** the shared business idea first, in one everyday picture. Then each company: about 2.5 minutes in a 3-company group (at most 3 numbers each), about 2 minutes in a 4-company group (at most 2 numbers each). For each: the story in 3 lines, what makes it different, its numbers, one risk. Then "how they compare" and the group's ripple map. One pitch, about the group.

**Case file** (6 episodes: Wirecard, BMW, Maersk, Kodak, Boeing 737 MAX, Sony; starting sources in their struck-through rows of stories/TOPICS.md): a company story told for its lesson, Stories style (STORIES.md section 4, company stories): founding, turning points, what went right or wrong, and "what it teaches", with at least one counter-view. For a company still listed: a short "the business today" (what it sells, at most three numbers "as of" the date) and the close "a profile, not a view on its shares". Wirecard: reported figures said "reported, later found false"; people not convicted said "accused" and "denies the charges", as of the date. Boeing: points back to its 2 minutes in the group episode.

**Sector tour:** see section 2. A tour never explains how the sector makes money; it names who is in it and how it connects. Mixed groups have no tour and say which sector each company is in.

**Primer part 2:** "the valuation question" stays at the level of the questions an analyst asks (is the price high or low compared with what the business earns, and why might that be). No multiples, no discounting: those are taught in W24.

## 5. Rules
- All project rules apply: plain English, short sentences, each new word explained once with an everyday example, mechanisms not formulas, at most two numbers in a sentence, round numbers.
- **Terms before the course teaches them:** the series starts while the accounts lessons (W10 and W11, about 5 to 15 Jan after the course's drift) are just starting. So the Company File explains every accounting or bond word it uses with an everyday picture, the first time it appears in the series (for example "profit margin: of every 100 dollars of sales, how many are left after costs"). It never teaches a full method that a course lesson still has to teach.
- **Never invent a reason.** A cause needs a published source, and a hedged source stays hedged.
- **Sources (SOURCES.md tiers):** tier 1 = the company's annual report or 10-K/20-F, latest quarterly report and results release, investor-relations pages, the earnings call as published by the company. For index weights and sectors: S&P Dow Jones Indices pages, and ETF holdings files (IVV, SPY, VOO) as the practical source for full weights, because S&P publishes only the top 10. Tier 2 = serious books and journalism, used to add colour and corroborate, never the only source for a number. Critics: named analysts, published short reports, regulators, courts. Podcasts and blogs are never the only source.
- **"As of" everything that changes:** numbers, leaders, ratings, court cases, index weight, the company's legal name.
- **No view on the shares.** No "buy", no target price, no "cheap" or "expensive". Teach what to check.
- **Linked to the course:** points back to lessons already played, never forward.
- **Not quizzed:** like Stories, the Company File adds no rows to TAUGHT.md, and slots D and E don't quiz it. The 30-second pitch is the practice. (Open choice for Ehsan later: a monthly company quiz in slot D.)
- **Conflict of interest:** Nasdaq adds Anthropic (the maker of Claude, which writes this podcast) to the Nasdaq-100 from 21 Dec 2026. It isn't in this plan. If it is ever covered, the episode must say who writes the podcast.
- Each episode's notes.md is a **company card**: the five numbers with sources, the full claims table, the ripple map with its sources, the bear case and what to watch. Later the cards can become one searchable page on the podcast site.

## 6. Overlap with the other series
- **Sector Passport (SP)** teaches how a sector works (how it makes money, its key numbers, how to value it), as lessons that are quizzed. The Company File's sector tours only cover who is who and how the sectors connect. Company episodes point back to SP lessons already played, and the "no clash" rule in section 2 keeps them after any SP lesson that uses the same company.
- **Stories, Atlas, Deals, Founder to Investor:** a company used there can still have a Company File episode. It points back in one line ("you heard Amazon's early story in Stories") and doesn't retell it.

## 7. The writer (scheduled task created 21 Dec 2026; Ehsan: "start the whole thing")
- A weekly scheduled task, **"Road to CIO weekly Company File writer", every Sunday 15:00 Berlin** (after any Stories overflow run, which uses Sunday from 12:00), new session per run. Each run writes the next five unwritten rows of `company-file/SCHEDULE.csv` dated within the next 14 days, so episodes are ready about a week early. First run Sun 27 Dec 2026: P002 to P006 (4 to 8 Jan). The Stories writer (Saturday) and this one don't share the web-fetch limit. The pilot P001 was written by hand on 20 Dec.
- For each episode: research, write script.txt, notes.md and meta.json. Then a fresh critic agent checks it against CRITIC.md and the Company File checks below. Fix every FIX/FAIL, at most 2 rounds. If it still fails, set `"publish": false` and move the next episode up. Push to main. GitHub Actions builds the MP3, and the feed shows each episode on its date.
- Company File critic checks (in addition to CRITIC.md checks 1 to 5 and 7 to 10):
  - K1: every number matches its tier-1 source and is "as of".
  - K2: at most five numbers in "numbers worth remembering", and no more than two in a sentence.
  - K3: every ripple-map link has a source.
  - K4: at least one published bear case, about the business.
  - K5: no view on the shares.
  - K6: course links only point back, and no unplayed lesson's method is taught.
  - K7: index weight and sector match the latest data.
  - K8: no retelling of a Stories episode.

## 8. Keeping it fresh
- The writer re-checks weights each week (section 1).
- Later, optional (ask Ehsan): when a covered company reports results, The Flow adds one line, "what changed against our file".

## 9. Risks and open checks
- **SEC EDGAR blocks automated page fetching** (robots rule). The writer uses each company's investor-relations site (annual report PDF, results release), and tests the SEC's data service (data.sec.gov, with a generic client name) in the pilot.
- **Sector weights for the tours:** the S&P DJI sector dashboard couldn't be fetched in the critic round. The writer fetches it when writing each tour.
- **Listening load:** one more episode a weekday, about 10 to 12 minutes, partly offset by two fewer Stories a week.
- **Company facts age fast:** every episode says "as of", and the card keeps the date.

## 10. Files and numbering
- Own numbering P001, P002, ... (row `no` in `company-file/SCHEDULE.csv`), folders `episodes/company-NNN/` with meta `"number": N` and `"slot": "P"` (`build/names.py`: release tag `company-NNN`, file `road-to-cio-company-NNN.mp3`, art `rtc-company-NNN.png`, plays right after The Flow each day).
- Each folder: `script.txt`, `notes.md` (the company card: claims table with source and exact figure for every claim), `meta.json`, `CRITIC_REPORT.md`.
- meta.json: `{"number": 1, "title": "...", "date": "2026-12-31", "slot": "P", "series": "CF", "cf_type": "primer|sector map|giant|solo|group", "description": "... link to notes.md ... Educational, not financial advice.", "publish": false}`.
- Written a week ahead and published early: Actions builds the MP3 at once and `build/make_feed.py` keeps it out of the feed until its date (Berlin).
- `company-file/STATUS.md` is the log (written, critic result, published, next, schedule moves). The Company File writer never edits STATUS.md, TAUGHT.md, GLOSSARY.md, course episodes, Stories or The Shelf; the other writers never edit `episodes/company-*` or `company-file/`.

## 11. The weekly Company File writer, step by step (scheduled task only after Ehsan's yes)
1. Pull `main`. Read this file, `company-file/SCHEDULE.csv`, `company-file/STATUS.md`, SOURCES.md, CRITIC.md, and STATUS.md/SCHEDULE.csv for the course position and drift.
2. Re-check weights from an S&P 500 ETF holdings file; note any company that crosses the 80% line in company-file/STATUS.md (no silent changes). Check the no-clash dates (section 2) against the drift.
3. For each of next week's five weekdays: skip if `episodes/company-NNN` already has `"publish": true`. Otherwise research (company investor-relations pages, annual report and latest quarterly results first), write script.txt, notes.md and meta.json. One agent per episode, in parallel.
4. Critic: a fresh agent per episode checks CRITIC.md and checks K1 to K8, writes CRITIC_REPORT.md. Fix every FIX/FAIL after checking the evidence; at most 2 rounds. Still failing: `"publish": false`, move the next episode up, note it in company-file/STATUS.md.
5. Set `"publish": true` on each episode that passed, print each meta.json, update company-file/STATUS.md, one commit "Company File P0NN-P0NN for week of <date>", `git pull --rebase`, push to main (retry on network errors).
6. Summary in 3 lines: numbers and titles, critic result, anything Ehsan should know.
