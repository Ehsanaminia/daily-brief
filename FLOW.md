# THE FLOW: slot F, the daily "where did the money move" episode

Ehsan approved on 3 Dec 2026 ("All three, in order", idea 1 of the report "Road to CIO: five new ideas, honest take and launch plan"). Pilot: Sat 5 Dec 2026 from Friday 4 Dec's close. Live: Mon 7 Dec 2026, **only after Ehsan approves the pilot**. Until then slot A keeps its markets news; once he approves, slot A drops the news part (WRITER.md says so on that day).

## What it is
One episode a day, **first in the feed** (it plays before A), 10 to 12 minutes (1,700 to 2,000 spoken words at +12%). It answers one question a CIO asks every morning: *where did money move yesterday, how sure are we, and what do I check next?* It covers stocks, bonds, credit, gold, oil, the dollar and crypto, by region (US, Europe, Asia, emerging markets). It never says what to buy.

Same voice, rules and tools as every Road to CIO episode (PROJECT.md): Andrew, +12%, plain English, mechanisms not math, at most two numbers per sentence, "as of" dates, numbers in notes.md with their source, "Educational, not financial advice." at the end.

## The three boxes (the core rule)
Every statement about money belongs to exactly one box, and the script says which box out loud:
1. **Price says** (News Lab prices, FRED, Bundesbank): what moved and how much. This is *what*, never *who* or *why*. Every share sold was also bought, so a falling price is not "money leaving"; say "sellers were more eager than buyers at these prices".
2. **Flow data says** (real money counts, always older than prices): CFTC Commitments of Traders (futures positions as of Tuesday, published Friday), ICI weekly fund flows (US mutual funds and ETFs, published Wednesdays), and when relevant ECB or Fed statistics. Always say the date the data covers.
3. **Published views say**: a reason or forecast taken from a named, dated, published source (central bank statement, statistics office release, Reuters, AP, FT, Bloomberg, WSJ, Handelsblatt, an official research note). Name the source in the audio ("according to Reuters"). Two sources when it is disputed. Never our own guess. If no published reason exists: "price data tells us what happened, not why".

## Episode order (Tuesday to Saturday: the previous trading day)
1. **Cold open (20 s).** The day in one sentence, from data only ("Stocks up in New York, flat in Europe, bonds sold, gold quiet").
2. **The scoreboard (about 3 min), Price says.** Region by region, with the close date of each. Pick what to talk about by *size* (today's move divided by that market's normal daily move, from `build/flow_data.py`), not by the raw percent: a 1 percent day is big for the dollar and normal for Bitcoin. Always cover: US and Europe stocks, Asia (Nikkei, Hang Seng), emerging markets, US 10-year and German 10-year yields, credit spreads, dollar, gold, oil, Bitcoin, VIX. One plain sentence each for the quiet ones, more for the big ones. Name the pattern if there is one (stocks and yields up together, dollar and gold both up, spreads wider while stocks rise), as a pattern, not a cause.
3. **Where the money went (about 3 min), Flow data says.** The newest CFTC positioning change that matters (who added or cut, in which contract) and the newest ICI weekly flows (stock funds, bond funds, money market funds). Say how old each is. Then what it can and cannot tell: positions are not trades, a week is noisy, one fund group is not "the market".
4. **Published views (about 1 min), optional.** At most two named reasons or views from published sources, said as theirs, with the strongest counter-view if one is published.
5. **The calendar (about 1.5 min).** The next five days from `CALENDAR.csv`: what is released, when in Berlin time, and the mechanism (what a hot number usually pushes up or down, and why). Consensus forecasts only with a named published source.
6. **What a CIO would check next (about 1.5 min).** Two or three checks, each a question with what would change the picture ("If high-yield spreads keep widening while stocks rise, one of them is wrong: check which"). Never buy or sell.
7. **Call it** (only on the day before a CPI, US jobs, Fed or ECB decision day; rules below).
8. **Desk Talk (about 1 min).** Two phrases a trader or PM would have used that day (rules below).
9. **Close.** Tomorrow's main event in one line, and "Educational, not financial advice."

## Monday and Sunday
- **Monday:** Friday's close is already covered on Saturday, so Monday's Flow covers the weekend (crypto, any published weekend news with its source), Friday's CFTC report in more depth, and **the whole week's calendar** in detail, then Call it for any event that week, Desk Talk and the close.
- **Sunday: the weekly CIO memo** (same length). Part 1: the week Friday to Friday by region and asset (5-day change and size from `flow_data.py --week`), the week's flow data, and what the week's published views said. Part 2: three things a CIO would watch next week. Part 3: next week's calendar day by day, in Berlin time. Last: last week's Call it scorecard (CALLS.md). The memo is also written as `memo.md` in the episode folder (one page, plain English) so Ehsan can re-read it before an interview.
- **Saturday:** as Tuesday to Saturday, from Friday's close (the pilot is a Saturday). Crypto trades on weekends: say its time stamp.

## Call it (the "before the number" question)
- On the day **before** a US CPI release, a US jobs report, a Fed decision or an ECB decision (CALENDAR.csv column `call_it` = yes), the episode asks one question: "Tomorrow: will the number come in above or below the forecast, and if it comes in hot, which way do the two-year yield, the dollar and stocks move?" Give the published consensus with its source, explain the mechanism in plain words, then `[pause 10]`.
- The **next day's** Flow (or Monday's for a Friday event) opens step 2 with the result: the actual number from the official release (BLS, Fed, ECB, Eurostat), the published consensus, and how the three markets moved on the day (from the data). It says what the mechanism predicted and whether markets did that; when they did not, it says so and does not invent why.
- Log every call in `CALLS.md` (event, question, consensus and source, result, what markets did). Ehsan scores himself out loud; if he writes his call in the Main thread, the writer adds it to his column. A running "mechanism worked" count is kept there.
- This is a prediction, not a quiz, so the TAUGHT rule does not block it, but every term in the question must be explained in the same episode.

## Desk Talk (two phrases a day)
- Two phrases a professional would say about that day's market ("risk-on", "bid", "carry", "duration", "crowded trade", "the curve steepened", "spreads gapped wider", "short covering", "flight to quality"). "Heard that day" means: it fits a real move in today's data, or it appears in a published market report of that day (name the source in notes.md).
- For each: what it means in one plain sentence, a real-life comparison, and one sentence a PM would say using it about today's market.
- No repeats within 60 days. Append each to `DESK_TALK.md` (date, phrase, meaning, example sentence, episode). The list goes on the podcast web page later (thread "Desk Talk and People").

## Teaching rules (TAUGHT.md)
- The Flow is a news show, not a lesson. Terms not yet taught in the course (credit spread, yield curve, breakeven inflation, futures positioning) get one plain sentence and a real-life comparison when they first appear in an episode.
- Nothing in The Flow raises a TAUGHT.md grade above LIGHT, so The Flow never makes a concept quizzable elsewhere. Add new concepts to TAUGHT.md as LIGHT (Flow) with the episode label (for example F001).
- The Flow asks no quiz questions. Call it is the only question.

## Data and sources (re-fetch every run)
- `market-news-lab` main: `data/prices.csv` (closes), `data/macro.csv` (FRED: VIX, US 2y and 10y yields, 10y breakeven, IG and HY credit spreads, broad dollar; Bundesbank: German 10y Bund), `data/cot.csv` (CFTC). Run `python3 build/flow_data.py ../market-news-lab` (add `--week` on Sundays) and paste its output into notes.md: the critic checks the script against it.
- Check the News Lab commit time: rows committed before 22:00 UTC on a weekday are a snapshot, not a close (1 Dec 2026 lesson). FRED often lags a day: say "as of" with the date the table shows; never fill a gap.
- ICI weekly flows: read ICI's weekly release on ici.org (it blocks automated downloads, so use web search or fetch); quote the week it covers and the URL in notes.md. If it cannot be read, say "no new flow data this week" rather than guessing.
- Calendar: `CALENDAR.csv` (official sources only: BLS, Federal Reserve, ECB, Eurostat, Destatis). Rows marked `check` must be confirmed on the official page before they are spoken; after confirming, change the row to `yes`. Every Sunday run: confirm the next 14 days and add missing events (Eurostat flash HICP, euro area GDP, Germany flash CPI, US PPI, JOLTS, retail sales) from the official calendars, with their URLs.
- Published views: tier 1 or 2 in SOURCES.md, or the major newswires and financial papers named above. Never a podcast, social post or AI summary as the only source.

## Files per episode
`episodes/flow-NNN/` (own numbering F001, F002 ..., so it never collides with the course episodes of the 00:17 writer):
- `script.txt`, `notes.md` (flow_data output pasted in, every other number and claim with its source and URL), `CRITIC_REPORT.md`, and on Sundays `memo.md`.
- `meta.json`: `{"number": 1, "title": "...", "date": "YYYY-MM-DD", "slot": "F", "series": "FLOW", "series_no": "", "level": 1, "description": "...", "publish": false}`. Title style: "The Flow: <the day in a few words>" (the art already shows the date). Date = the day Ehsan hears it (the morning after the close).
- The feed puts slot F first on its day; audio file `road-to-cio-flow-NNN.mp3`, release tag `flow-NNN`, art `art/rtc-flow-NNN.png` (build/names.py).

## Critic (CRITIC.md, all checks, plus these)
- F1 **Boxes.** Every claim about money is in the right box and said so; a price move described as "money flowing" is a FIX; a reason without a named published source is a FAIL.
- F2 **Numbers.** Recompute every spoken number from the CSVs with its own script (not flow_data.py output alone); dates of every close, FRED value, CFTC week and ICI week are spoken or clearly implied.
- F3 **Calendar.** Every date and time matches the official page; Berlin time is right (CET until 28 Mar 2027, then CEST; US events: ET + 6 h, except 14 to 27 Mar 2027 (US clocks change first) when it is + 5 h).
- F4 **Call it.** The consensus has a source; the result matches the official release; the mechanism is stated correctly.
- F5 **Desk Talk.** Meaning correct (tier 1 or 2 glossary, or a named market source), used correctly about today's data, not repeated within 60 days.
- F6 **No advice.** No "this is a buying opportunity", no "investors should". CIO checks are questions, not trades.

## Nightly Flow writer (separate from the 00:17 writer)
A separate scheduled run at **01:30 Berlin** every day writes only slot F (after the US close and the News Lab update; the 00:17 writer trig_01Sy95SmZozY9STPfZaF7onj stays as it is). It is created only after Ehsan says yes.
1. Clone or pull `daily-brief` and `market-news-lab` (main). Today = date in Europe/Berlin.
2. If `episodes/flow-*` already has one with today's date and `"publish": true`, stop. Next number = highest flow number + 1.
3. Data: as above, `flow_data.py`, ICI, calendar, published views (web search, named sources only). Read CALLS.md (any result to report today?) and DESK_TALK.md (no repeats).
4. Write script, notes, meta (and memo on Sundays). Update CALLS.md, DESK_TALK.md, TAUGHT.md (LIGHT rows only), CALENDAR.csv (confirmations).
5. Critic: a fresh agent, CRITIC.md + the F checks, at most 2 rounds; still FIX or FAIL: keep `"publish": false` and note it in STATUS.md.
6. Set `"publish": true`, print meta.json, commit "The Flow FNNN for <date>" to main, `git pull --rebase` (the 00:17 writer may have pushed), push with retries. Aim to push by 03:30 Berlin so Andrew's voice has time (backup voices from 04:40 as for every episode).
7. Summary: 3 lines (episode, critic result, data gaps).

Educational, not financial advice.
