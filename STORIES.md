# STORIES: the daily story episode (slot S, from Mon 14 Dec 2026)

Ehsan, 3 Dec 2026: approved "Stories" as launch 2 of the ideas report ("All three, in order"). People remember a story far longer than a definition, and telling a story well is a real skill in investment committees, client meetings and interviews. Stories adds what lessons miss: the history, the people and the turning points, told as one story a day.

## 1. Rotation
| Day | Story |
|---|---|
| Mon, Thu | **Economy story**: a turning point in the economy or markets, timed with the course (Economics I from 17 Dec, then banks, money markets, bonds) |
| Tue, Fri | **Company story** until Fri 1 Jan 2027 only. From Tue 5 Jan 2027: no story on Tuesday and Friday; companies are covered by the weekday Company File (COMPANY_FILE.md, Ehsan 20 Dec 2026) |
| Wed, Sat | **Investor portrait**: life and ideas from published sources only |
| Sun | No story |

**Pause (Ehsan, 25 Dec 2026):** no story on 26, 27 and 28 Dec 2026. New dates for S012 to S018 are in `stories/TOPICS.md` and `stories/STATUS.md`; they win over the rotation above and include two one-off Tuesday company stories (5 and 12 Jan). The Saturday 26 Dec run still happens and writes ahead.

Six stories a week until Sat 2 Jan 2027; from Mon 4 Jan, four a week (Mon, Wed, Thu, Sat). Stories also run on the course's buffer days (24, 25, 31 Dec, 1 Jan): they are not new lessons and nothing in them is quizzed. The topic list is `stories/TOPICS.md` (8 weeks at a time, critic-checked).

## 2. Episode shape (about 10 to 12 minutes: 1,600 to 1,850 spoken words at +12%, plus the 60-second pause)
1. Opening (two or three sentences): "Road to CIO Stories", story number, weekday and date, the story type, one line on the question the story answers. One link to the course where it fits (only to lessons already played).
2. The story in four to six short parts ("Part one. ..."), each with `[pause 1]` between. Real people, real dates, real numbers, in time order. An everyday picture for every mechanism (a market stall, a bridge, a central kitchen).
3. "What it teaches": two to four mechanisms in plain words (what goes up, what goes down, why, how it links to other assets). At least one counter-view or limit ("survivorship bias", "the dark side", "he later doubted it himself").
4. **The 60-second tell it back.** A prompt in three parts (situation; problem; what happened and what it teaches), asking for two or three key words from the episode. Then `[pause 60]`. Then "Here's one way to tell it": a model retelling of about 80 to 110 words that uses only facts told in this episode.
5. Teaser: the next story in `stories/TOPICS.md` (on Saturday: Monday's story).
6. One line naming the main sources ("The sources are in the show notes"), and for listed companies, or a portrait of a listed company's leader, "This is a story about a company, not a view on its shares today."
7. "Educational, not financial advice."

## 3. Rules for every story
- Project rules apply: plain English, short sentences, each new word explained once with an everyday example, mechanisms not formulas, at most two numbers in a sentence, round numbers with the result said ("about nine times as much"). Calculations and full tables go in notes.md only.
- **Never invent a reason.** A cause ("the price rose because ...") needs a published source and is said as that source's view when the source hedges ("Petram thinks the most likely reason was ...").
- **Every fact has a source in notes.md** (podcasts and blogs never the only source). Notes have a claims table: script claim, source, and for numbers the exact figure and the rounding. Tiers for Stories: tier 1 = filings, official records, central bank and statistics pages, court records; tier 2 = peer-reviewed papers, university-press or serious biographies, the person's own books and letters (said as "he wrote"); newspapers and obituaries only to corroborate, never the only source (CURRICULUM.md section 4).
- Historical market numbers come from the official index provider, FRED or a central bank; News Lab prices.csv only covers recent data.
- Mark anything that can change "as of" the date (latest annual report, a living person's role, a court case).
- Not a lesson: Stories add **no rows to TAUGHT.md**, and slots D and E never quiz a Story. The tell it back only asks for what the episode itself told.
- Never point forward to a course lesson not yet played. Pointing back is good ("you met survivorship bias in the backtesting lesson").
- Privacy: the feed is public. Never mention Ehsan, his accounts, his work or his money.

## 4. Type rules
**Economy stories.** Pick the block the course is teaching that week (SCHEDULE.csv, checked against STATUS.md). Official and academic sources first: central banks (Federal Reserve History, ECB, Bundesbank, Bank of England, BoJ), IMF, BIS, statistics offices, FRED; then economic historians. Tell what people at the time knew and did, then what economists still disagree about.

**Company stories.** Founding, products, impact, and year-by-year milestones from the company's own annual reports and filings (SEC 10-K/20-F/S-1, company annual reports, results releases). Spoken: three to six milestones as round numbers. notes.md: the full year-by-year table with the source of every row. The latest full year is said "as of" the date. Years before the company's first filing come from its official history or archive or a serious history, labelled as such in the table. Never a view on the shares, never "a good buy". Avoid overlap: no company used by Sector Passport, Deals, Founder to Investor, Risk and Insurance, On the Desk or an Atlas card; if a company is in both, tell the human history and leave the sector mechanics to the series.

**Investor portraits.** Published sources only: the investor's own letters, books, filings and long interviews; serious biographies; official records. No gossip, no private life beyond what those sources state, no rumours about wealth or feuds. Living people: their own published words first; anything disputed is said as disputed. Each portrait names where the picture comes from, includes one real limit or failure, and builds the people map (who learned from whom).

## 5. Files and numbering
- Own numbering, so Stories never collide with the course episodes: S001, S002, ... in folders `episodes/story-NNN/` with meta `"number": N` and `"slot": "S"` (`build/names.py`: release tag `story-NNN`, file `road-to-cio-story-NNN.mp3`, art `rtc-story-NNN.png`, plays last in the feed each day).
- Each folder: `script.txt`, `notes.md`, `meta.json`, `CRITIC_REPORT.md`.
- meta.json: `{"number": 4, "title": "...", "date": "2026-12-17", "slot": "S", "series": "ST", "story_type": "economy|company|portrait", "story_no": "E02", "description": "... link to notes.md ... Educational, not financial advice.", "publish": false}`. The description links to the episode's notes.md on GitHub (the show notes).
- **Written a week ahead.** A story can be published (`"publish": true`) before its date: Actions builds its MP3 at once, and `build/make_feed.py` keeps it out of the feed until its date (Berlin). The feed is rebuilt by every push to main (the nightly writer pushes daily), so the story appears on its morning.
- **Moved stories (Ehsan, 20 Dec 2026).** A story moved by a pause or a skipped day goes back on the first free day after the pause ends (at most 2 days later), never a week or more later. If it still plays on another day than first planned, its opening must say the real play date (never the old weekday and date) and add one line: "This story was moved from <old date>." When a pause ends, the next writer run checks `stories/STATUS.md` for moved stories and does this first.
- `stories/STATUS.md` is the Stories log (written, critic result, published, next). The Stories writer never edits STATUS.md, TAUGHT.md, GLOSSARY.md or the course episodes; the course writers never edit `episodes/story-*` or `stories/`.

## 6. The weekly Stories writer (needs Ehsan's yes before the scheduled task is created)
Proposed: every **Saturday at 13:00 Berlin** (after 12:00, so publish.py never uses a backup voice for a story built a week early), a separate scheduled task writes the next week's stories (Mon, Wed, Thu, Sat from 4 Jan 2027; six, Mon to Sat, before that). It does not depend on the nightly course writer or on The Flow's writer, and it runs in daylight, so a slow voice service has the whole weekend.
1. Pull `main` of daily-brief. Read this file, `stories/TOPICS.md`, `stories/STATUS.md`, SOURCES.md, CRITIC.md, and SCHEDULE.csv/STATUS.md for the course position.
2. For each of next week's story dates (the rows in stories/TOPICS.md): if `episodes/story-NNN` already exists with `"publish": true`, skip it. Otherwise research (web search; filings and official pages first), write script.txt, notes.md and meta.json. Write and critic the stories in parallel (one agent per story); if the run ends early, the unfinished stories are written on Sunday after 12:00 Berlin. Course links: only lessons already played on the writing day (STATUS.md), or due by the story's date with no buffer day in between; otherwise point back to an older lesson.
3. Critic: for each story a fresh agent that did not write it checks it against CRITIC.md (checks 1 to 5, 7 to 10) and section 7 below and writes CRITIC_REPORT.md. Fix every FIX/FAIL after checking the critic's evidence; at most 2 rounds. Still failing: keep `"publish": false`, swap in a reserve topic if there is time, and note it in stories/STATUS.md. A swap after the previous story is published must keep the same story type and topic area, or the previous story's teaser is rewritten and rebuilt before its date.
4. Set `"publish": true` on each story that passed, print each meta.json to confirm, update stories/STATUS.md, then one commit "Stories S0NN-S0NN for week of <date>", `git pull --rebase`, push to main (retry on network errors).
5. Summary in 3 lines: numbers and titles, critic result, anything Ehsan should know.
6. Every 8 weeks (next: by Sat 30 Jan 2027): draft the next 8 weeks of topics with sources, run them through the critic, and add them to `stories/TOPICS.md`.

**From Sat 26 Dec 2026 the same run also writes the Sunday book episode** (The Shelf, `SHELF.md`): the Sunday right after next week's Saturday story, the next row of `shelf/LIST.md`, same steps (writer agent, fresh critic with SHELF.md section 5, at most 2 rounds), its own folder `episodes/book-NNN`, log in `shelf/STATUS.md`, in the same commit ("Stories S0NN-S0NN and Shelf K0NN for week of <date>").

**From Sat 2 Jan 2027 the same run also writes the next Friday's paper episode** (The Paper, `PAPERS.md`, Ehsan 21 Dec 2026): the next ready row of `papers/SCHEDULE.csv` (its TAUGHT gate checked first), same steps (writer agent, fresh critic with PAPERS.md section 3 checks, at most 2 rounds), its own folder `episodes/paper-NNN`, log in `papers/STATUS.md`, in the same commit.

## 7. Critic checks for Stories (in addition to CRITIC.md)
- S1 Sources: every claim in the claims table; portraits use only published sources; no gossip; living people treated fairly; disputed claims said as disputed.
- S2 Company numbers match the filing (rounding included), latest full year said "as of"; no view on the shares.
- S3 Causes: no reason without a source; a hedged source stays hedged.
- S4 Overlap: no company or angle that a series lesson or Atlas card already owns.
- S5 Tell it back: the prompt and the model retelling use only facts told in the episode; the teaser matches the next row of TOPICS.md; links to the course point only to lessons already played.
- S6 Shape and length: section 2 order, 1,600 to 1,850 words, `[pause 60]` present, ends with "Educational, not financial advice."

## 8. Reserve topics (weeks 9 onward, not yet critic-checked)
Economy: Tulip mania and what historians now say (Goldgar 2007); Black Monday 1987; Latin American debt crisis 1982; Plaza Accord 1985; German reunification and the Bundesbank 1990; LTCM 1998 (economy side); China joins the WTO 2001; the Swiss franc floor ends 2015; Silicon Valley Bank 2023 (economy side); UK gilt crisis 2022 (only after the Pension buy-ins Atlas card; BoE Financial Stability Report Dec 2022, FPC Summary and Record Oct 2022, BoE market notice 28 Sep 2022, Pinter BoE Staff Working Paper No. 1,019, 2023); a money market fund breaks the buck, 2008 (only after the Money market funds Atlas card, 3 Feb 2027). Companies: IKEA, Airbus, Siemens Energy (check SP-08), Ørsted, Infineon, Samsung, Huawei (filings limits), Netflix (check SP-03 first), Ferrari, Adyen, Daimler Truck, Hapag-Lloyd, Zara (no: SP-05). Portraits: Ray Dalio, Bill Gross (letters only), Abby Joseph Cohen, Jeremy Grantham, Seth Klarman, Stanley Druckenmiller, Jack Bogle's critics, Paul Samuelson, Eugene Fama, Robert Shiller, Norway's oil fund (an institution portrait).

## 9. Check-in
After two weeks live (Sat 26 Dec), one short question to Ehsan: keep, change or cut. If seven episodes a day is too much, Stories drops to three a week first (Mon economy, Tue company, Wed portrait). Once a week Ehsan can send a voice note of his tell it back in the Stories thread and get feedback.
