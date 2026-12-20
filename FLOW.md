# THE FLOW: slot F, the daily "where did the money move" episode

Ehsan approved on 3 Dec 2026 ("All three, in order", idea 1 of the report "Road to CIO: five new ideas, honest take and launch plan"). Pilot: Sat 5 Dec 2026 from Friday 4 Dec's close. Live: Mon 7 Dec 2026, **only after Ehsan approves the pilot**. Until then slot A keeps its markets news; once he approves, slot A drops the news part (WRITER.md and STATUS.md say so on that day).

## What it is
One episode a day, **first in the feed** (it plays before A), 10 to 12 minutes (1,700 to 2,000 spoken words at +12%). It answers one question a CIO asks every morning: *where did money move yesterday, how sure are we, and what do I check next?* It covers stocks, bonds, credit, gold, oil, the dollar and crypto, by region (US, Europe, Asia, emerging markets). It never says what to buy.

**Upgrade, Ehsan 10 Dec 2026 (thread "Discuss market news idea"):** The Flow is Ehsan's **one daily news episode**. It now opens with **the headlines**: the news most likely to matter for markets anywhere (central banks, data, policy, energy, big companies, not only the S&P 500), read fresh from about **03:15 Berlin** (headline cutoff about 03:45) so it is ready by 05:30. Slot A drops its news part once The Flow is live (as before).

Same voice, rules and tools as every Road to CIO episode (PROJECT.md): Andrew, +12%, plain English, mechanisms not math, at most two numbers per sentence, "as of" dates, numbers in notes.md with their source, "Educational, not financial advice." at the end.

## The three boxes (the core rule)
Every statement about markets belongs to exactly one box, and the script says which box out loud:
1. **Price says** (News Lab prices, FRED, Bundesbank): what moved and how much. This is *what*, never *who* or *why*. Every share sold was also bought, so a falling price is not "money leaving"; say "sellers were more eager than buyers at these prices".
2. **Flow data says** (counts of futures positions and of money into and out of funds, always older than prices):
   - CFTC Commitments of Traders: futures positions as of Tuesday, *usually* published that Friday at 15:30 ET; holidays and shutdowns delay it (Thanksgiving 2026: Monday 30 Nov). notes.md gives the real release date (cftc.gov release schedule).
   - ICI weekly *estimated* long-term fund flows (stock, bond and hybrid funds; mutual funds plus ETF net issuance), published Wednesdays for the week to the previous Wednesday. Money market fund *assets* are a separate ICI release on Thursdays: a change in assets is flows plus income, so say "money market fund assets rose", not "flowed in".
   - When relevant, ECB or Fed statistics (monthly or quarterly), with the period they cover.
   - Always say the date the data covers.
3. **Published sources say** (news facts and published views): a news fact, a reason or a forecast from a named, dated, published source (central bank statement, statistics office release, Reuters, AP, FT, Bloomberg, WSJ, Handelsblatt, an official research note). Name the source in the audio ("according to Reuters"). Two sources when it is disputed. Quote a reason only from text actually read (the article or the official release itself, URL in notes.md); a headline or search snippet alone is not a source. If no published reason exists: "price data tells us what happened, not why".

## Fixed plain definitions (use these words, so every episode says the same)
- **Credit spread:** the extra yield a company pays over a government bond of the same length, for the risk of not being paid back. Wider spread = lenders want more for that risk. Investment grade = safer borrowers, high yield = riskier ones.
- **Breakeven inflation:** the inflation rate at which an ordinary Treasury and an inflation-protected Treasury pay the same; read it as a rough market inflation expectation, blurred by risk and liquidity effects, so it can sit above or below what investors really expect.
- **VIX:** how big a swing in the S&P 500 option buyers are paying to protect against over the next month; it usually jumps when stocks fall.
- **Dollar index (DXY):** the dollar against six currencies, more than half of it the euro, so a stronger euro pulls it down.
- **Bund:** a German government bond, the benchmark safe bond for the euro area.
- **Futures position:** a contract to buy (long) or sell (short) later at a price fixed now.
- **Size:** today's move compared with that market's normal daily move over the last year (flow_data.py). "Twice its normal move" is big.

## The headlines (rules)
- **Window:** news published since the cutoff in the newest published Flow's notes.md (24 h if there is none, 48 h at most), up to about 03:45 Berlin; after that, only central bank news or official data. Say each story once: a released number goes in the headlines (or the Call it result), not again in the scoreboard or calendar. Overnight news (Asia, US after-hours) counts. Write the cutoff time in notes.md.
- **Pick 3 or 4 stories** (5 only if two are one-liners; the headlines take at most 3 min, a disputed story's counter-view included), by how likely they are to matter for markets, in this order of weight: (a) central bank decisions, minutes or speeches by the chair, president or governor (Fed, ECB, BoJ, BoE, PBoC, SNB); (b) top-tier data released since the last Flow (inflation, jobs, GDP, PMIs, retail sales) in the US, euro area, Germany, China, Japan, UK; (c) government policy: tariffs and trade, budgets and debt, sanctions, elections, regulation of banks or tech; (d) geopolitics and energy supply (OPEC+, wars, shipping routes); (e) results or guidance of the largest companies (S&P 500 top 10, the biggest in Europe and Asia) and big deals; (f) financial stress (a bank or fund in trouble, a default, a rating downgrade of a country). The lead story of a newswire's daily markets wrap is a strong signal. Never pick a story only because it is dramatic.
- **Sources:** read the article or the official release itself (never a headline or snippet alone). Prefer what can be read for free: official pages (central banks, statistics offices, governments, company press releases and investor pages), Reuters, AP, CNBC, Handelsblatt; Bloomberg, FT and WSJ only when the text could be read. A story not from an official release needs **two independent sources**: each did its own reporting (a story that cites the other source does not count); an official page or company press release counts as one full source. If only a paywalled source has it, drop the story. Name the source in the audio, URL and publish time in notes.md.
- **For each story, four short parts:** (1) what happened, said as the source's ("according to Reuters"); (2) why it can matter: the **mechanism**, which assets usually react and which way, and why, said as "usually", never as a forecast; (3) the price check, Price says, as a separate sentence that starts "Separately, price says..." (never join a story and a price move with "after", "on" or "as"): if it came out before the last close, what our data shows since then, as a pattern, not a cause; if it came overnight, "our price data has not traded on this yet"; (4) a cause only when a named published source says it ("Reuters reported that oil rose after ..."). Never "markets fell because" on our own.
- **Honesty about the hour:** at 04:00 Berlin, Asia is trading and Europe and US have not opened. Intraday Asia numbers only from a named published report, with its time, and never mixed into the scoreboard of closes.
- **In plain English (Ehsan, 10 Dec), right after the headlines, about 1 min:** the jargon words that came up in today's stories (up to 3, the ones a beginner would trip on, e.g. "hawkish", "guidance", "basis points", "spreads"), each in one plain sentence plus a real-life comparison, and what it meant in today's story. A word explained in the last 30 days gets one short reminder line instead. Log each in `DESK_TALK.md` like Desk Talk phrases. On days with Desk Talk, pick Desk Talk phrases from the headlines first, so the two don't repeat each other.
- **Same story every day?** Say what is new since yesterday in one sentence, or drop it.
- If fewer than three stories pass the source rule, use fewer and say so. If none can be checked in time, the episode runs without headlines (fallback below).

## Episode order (Tuesday to Saturday: the previous trading day)
1. **Cold open (20 s).** The day in one sentence, from data only ("Stocks up in New York, flat in Europe, bonds sold, gold quiet"), plus "and the headlines this morning: ..." in a few words.
2. **The headlines (about 3 min), Published sources say** (rules above), then **In plain English** (about 1 min).
3. **The scoreboard (about 2.5 min), Price says.** Region by region, with the date of each value. Pick what to talk about by *size*, not by the raw percent: a 1 percent day is big for the dollar and normal for Bitcoin. Always cover: US and Europe stocks, Asia (Nikkei, Hang Seng), emerging markets, US 10-year and German 10-year yields, credit spreads, dollar, gold, oil, Bitcoin, VIX. One plain sentence each for the quiet ones, more for the big ones. Name a cross-asset pattern only from values of the **same day** (FRED values often lag a day: then say "as of Wednesday" and keep them out of a pattern with Thursday's stocks), and call it a pattern, not a cause. Gold and Brent in the data are front-month futures: on a contract roll a jump can be the switch to the next contract, so check before calling it big.
4. **Where the money went (about 2 min), Flow data says.** The newest CFTC positioning change that matters (who added or cut, in which contract) and the newest ICI weekly flows. Say how old each is. Then what it can and cannot tell: a futures position can be a hedge or half of a paired trade, not a bet on direction. In Treasury futures, leveraged funds' big net short is mostly the "basis trade" (own the bond, sell the future, to earn a small price gap), and asset managers' net long in stock futures is often cash kept invested through futures. A week is noisy; one fund group is not "the market".
   (The old optional "Published views" step is now part of the headlines: give the strongest published counter-view when a story is disputed.)
   On Call it days and on Mondays, keep the scoreboard to about 2 min and the CIO checks to 2, so the episode stays within 12 min.
5. **The calendar (about 1.5 min).** The next five days from `CALENDAR.csv`: what is released, when in Berlin time, and the mechanism (what a surprise usually pushes up or down, and why). Consensus forecasts only with a named published source. The calendar file is not complete (no Bank of Japan, Bank of England, PCE or GDP rows yet; nothing from 18 Dec to 4 Jan): never say "no events"; say "nothing on our official list" after checking the official calendars.
6. **What a CIO would check next (about 1 min).** Two or three checks, each a question with what would change the picture ("If high-yield spreads keep widening while stocks rise, one of them is wrong: check which"). Never buy or sell.
7. **Call it** (only on the day before a US CPI, US jobs, Fed or ECB decision day; rules below).
8. **Desk Talk (about 30 s).** One phrase not already explained in "In plain English" today (rules below).
9. **Close.** Tomorrow's main event in one line, and "Educational, not financial advice."

## Saturday, Sunday and Monday
- **Saturday** (the pilot is a Saturday): as Tuesday to Saturday, from Friday's close. Crypto trades on weekends: say its time stamp (UTC day). A Friday release (jobs report) is reported here.
- **Sunday: the weekly CIO memo** (same length). Part 1: the week by region and asset (`flow_data.py --week`: last value vs the last value on or before the previous Friday, so every row covers the same week; FRED values usually end Thursday until Monday: say "as of Thursday"), the week's flow data, and what the week's published views said. Part 2: three things a CIO would watch next week. Part 3: next week's calendar day by day, in Berlin time. Last: last week's Call it log (CALLS.md). The memo is also written as `memo.md` in the episode folder (one page, plain English).
- **Monday:** Friday's close was covered on Saturday, so Monday covers the weekend (crypto, any published weekend news with its source), Friday's CFTC report in more depth, and **the whole week's calendar** in detail, then Call it for any event that week, Desk Talk and the close.
- **Headlines every day**, right after the cold open, Saturday to Monday too: Saturday has Friday's and overnight news, Sunday's memo has any weekend news, and stories from earlier in the week said as "earlier this week", not as new, Monday has the weekend's news.

## Call it (the "before the number" question)
- On the day **before** a US CPI release, a US jobs report, a Fed decision or an ECB decision (CALENDAR.csv `call_it` = yes), the episode asks one question, with `[pause 10]` after it:
  - **CPI:** "Will inflation come in above or below the published forecast, and if above, which way do the two-year yield, the dollar and stocks move?" Textbook: hotter = higher US two-year yield, stronger dollar, weaker stocks.
  - **Jobs:** "Will payrolls come in above or below the forecast?" Hot = payrolls above the published consensus. Textbook: higher two-year yield, stronger dollar. Stocks have no fixed direction (good jobs news can lift or sink them depending on the cycle; Boyd, Hu and Jagannathan 2005), so stocks are told but not scored.
  - **Fed or ECB:** "Will the Fed (or ECB) sound tougher on inflation (more hawkish) or softer than markets expect?" The expectation comes from a named published report of market pricing. Textbook if more hawkish: that currency's yields up, that currency up, stocks down. Fed: US two-year yield, dollar index, S&P 500. ECB: Bund 10-year (our only German yield), euro in dollars, Euro Stoxx 50 (a stronger euro means a weaker dollar index).
  - Give the published consensus with its source and explain the mechanism in plain words. Every term used is explained in the same episode.
- The **next Flow** (Saturday for a Friday release) opens the headlines (step 2) with the result as its first story: the actual number from the official release (BLS, Fed, ECB), the published consensus, and how the scored markets moved. It says whether markets did what the mechanism predicted; when they did not, it says so and does not invent why.
- Log every call in `CALLS.md` (the "mechanism held" rule is at the top of that file). Ehsan scores himself out loud. His own calls are **not** written to the repo (the repo and feed are public).
- This is a prediction, not a quiz, so the TAUGHT rule does not block it.

## Desk Talk (one phrase a day, plus the In plain English words)
- Descriptive phrases are fine whenever today's data shows the move: "bid", "offered", "the curve steepened", "spreads widened", "carry", "duration".
- Phrases that name a cause or a type of trader ("short covering", "flight to quality", "risk-on", "profit-taking", "capitulation", "real money buying") only when a named published report of that day uses them about that market; quote it as theirs.
- For each: what it means in one plain sentence, a real-life comparison, and one sentence a PM would say using it about today's market. The PM sentence describes, never recommends.
- No repeats within 60 days. Append each to `DESK_TALK.md` (date, phrase, meaning, example sentence, episode, source).

## Teaching rules (TAUGHT.md)
- The Flow is a news show, not a lesson. Terms not yet taught in the course get the fixed definition above (or one plain sentence) and a real-life comparison when they first appear in an episode.
- Nothing in The Flow makes a concept quizzable elsewhere: the Flow writer does **not** edit TAUGHT.md. The Flow asks no quiz questions; Call it is the only question.

## Data and sources (re-fetch every run)
- `market-news-lab` main: `data/prices.csv`, `data/macro.csv` (FRED: VIX, US 2y and 10y yields, 10y breakeven, IG and HY credit spreads, broad dollar; Bundesbank: German 10y Bund), `data/cot.csv` (CFTC). Run `python3 build/flow_data.py ../market-news-lab` (add `--week` on Sundays) and paste its output into notes.md; the critic recomputes from the CSVs.
- `flow_data.py` takes the as-of date from the last stock-market day, uses crypto only for finished UTC days, flags any value older than the as-of date ("BEHIND"), and shows a CFTC report only once published. Still check the News Lab commit times: a weekday row committed before 22:00 UTC is a snapshot, not a close (1 Dec 2026 lesson). Never fill a gap.
- ICI weekly flows: read ICI's release on ici.org with web search or fetch (it blocks automated downloads); quote the week it covers and the URL in notes.md. If it cannot be read: "no new fund-flow data this week".
- Calendar: `CALENDAR.csv` (official sources only: BLS, Federal Reserve, ECB, Eurostat, Destatis). Rows whose `confirmed` column is not "yes" must be confirmed on the official page before they are spoken; then set them to yes. Every Sunday run: confirm the next 14 days and add missing events (Eurostat flash HICP, euro area GDP, Germany flash CPI, US PPI, JOLTS, PCE, retail sales, Bank of Japan, Bank of England) from the official calendars, with URLs. Berlin time: CET until 28 Mar 2027, then CEST; US events are ET + 6 h, except 14 to 27 Mar 2027 and 31 Oct to 6 Nov 2027 (+ 5 h).
- Published views: tier 1 or 2 in SOURCES.md, or the newswires and financial papers named above. Never a podcast, social post or AI summary as the only source.

## Files per episode
`episodes/flow-NNN/` (own numbering F001, F002 ..., so it never collides with the course episodes of the 00:17 writer):
- `script.txt`, `notes.md` (flow_data output pasted in, every other number and claim with its source and URL), `CRITIC_REPORT.md`, and on Sundays `memo.md`.
- `meta.json`: `{"number": 1, "title": "...", "date": "YYYY-MM-DD", "slot": "F", "series": "FLOW", "series_no": "", "level": 1, "description": "...", "publish": false}`. Title style: "The Flow: <the day in a few words>" (the art shows the date). Date = the day Ehsan hears it (the morning after the close).
- The feed puts slot F first on its day; audio `road-to-cio-flow-NNN.mp3`, release tag `flow-NNN`, art `art/rtc-flow-NNN.png` (build/names.py).

## Critic (CRITIC.md, all checks, plus these)
- F1 **Boxes.** Every claim is in the right box and said so; a price move described as "money flowing" is a FIX; a reason without a named published source actually read is a FAIL.
- F2 **Numbers.** Recompute every spoken number from the CSVs with its own script (not flow_data.py output alone); the dates of every value, CFTC week and ICI week are spoken or clearly implied; no pattern mixes values from different days.
- F3 **Calendar.** Every date and time matches the official page and the Berlin-time rule above.
- F4 **Call it.** The right question type; the consensus has a source; the result matches the official release; "mechanism held" follows CALLS.md.
- F5 **Desk Talk.** Meaning correct (tier 1 or 2 glossary, or a named market source); cause phrases only with a published source; not repeated within 60 days; no recommendation.
- F6 **No advice.** No "this is a buying opportunity", no "investors should". CIO checks are questions, not trades.
- F7 **Headlines and In plain English.** Each jargon word in the headlines that a beginner would not know is explained (or reminded) once, correctly (tier 1 or 2 glossary).  Each story was read in full (URL and publish time in notes.md); non-official stories have two independent sources; the mechanism is said as "usually", not as a forecast; no cause for a price move without a named source saying it; no intraday number mixed into the closes; nothing older than the window presented as new.

## Nightly Flow writer (separate from the 00:17 writer)
A separate scheduled run at **03:15 Berlin** every day writes only slot F (late, so the headlines are fresh; after the US close and the News Lab update; the 00:17 writer trig_01Sy95SmZozY9STPfZaF7onj stays as it is). It is created only after Ehsan says yes. Ehsan wants it ready by about 05:30.

**Deadlines:** headlines and data in parallel; headline cutoff about 03:45; critic round 1 starts by 04:10. At **04:25**, if the critic has not passed, switch to the **fallback**: cold open, scoreboard, flow data, calendar, Call it (if due), close (no headlines, no Desk Talk; about 6 to 8 min, the length rule does not apply), with one line at the start: "No headlines this morning: I could not check enough sources in time." One critic round, push by **04:50** at the latest. Normal push by **04:35**: the push itself starts the build (publish.yml), and from 04:40 retries may use a backup voice, so a backup voice is more likely than with an earlier run; log any `voice` field in FLOW_STATUS.md. If even the fallback fails its critic, keep `"publish": false` and write why in FLOW_STATUS.md. Both nightly runs share one usage allowance: if the account limit stops a run, log it in FLOW_STATUS.md.
1. Clone or pull `daily-brief` and `market-news-lab` (main). Today = date in Europe/Berlin.
2. If an `episodes/flow-*` folder has today's date and `"publish": true`, stop. If it exists with `"publish": false`, keep its content, refresh every number, and send it through the critic like a new one. Only once, on the first live run after Ehsan approves the pilot: reuse F001 (the unpublished 5 Dec pilot draft) and replace its content. Otherwise keep blocked drafts as evidence: next number = highest flow number + 1.
3. Headlines and data in parallel (headline rules above, cutoff time in notes.md); data: as above, `flow_data.py`, ICI, calendar. Read CALLS.md (any result to report today?) and DESK_TALK.md (no repeats).
4. Write script, notes, meta (and memo on Sundays). Update only Flow files: CALLS.md, DESK_TALK.md, CALENDAR.csv, FLOW_STATUS.md (data gaps, blocked episodes, backup voice). Never edit STATUS.md, TAUGHT.md or other course files (the 00:17 writer owns them; this avoids merge conflicts).
5. Critic: a fresh agent, CRITIC.md + the F checks (F1 to F7), at most 2 rounds and within the deadlines above; a headline that still fails is cut (not the whole episode); anything else still FIX or FAIL: fallback, then FLOW_STATUS.md.
6. Set `"publish": true`, print meta.json, commit "The Flow FNNN for <date>" to main, `git pull --rebase` (the 00:17 writer may have pushed), push with retries. Push by 04:35 Berlin (deadlines above).
7. Summary: 4 lines (episode, headlines used, critic result, data gaps).

Educational, not financial advice.
