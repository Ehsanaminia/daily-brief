# WRITER: the nightly run (every day, 00:17 Berlin)

Ehsan, 27 Nov 2026: **fully automatic**. The writer pushes straight to `main` after the critic pass; GitHub Actions (`.github/workflows/publish.yml`) then builds the MP3s, stores them in Releases and updates the feed. Nobody approves in between, so the critic pass is the only gate. Mistakes are corrected in the next episode, never by re-rendering.

**PAUSE (Ehsan, 14 Dec 2026): Tue 15 Dec 2026 only** (Ehsan ended the pause early on 15 Dec: he caught up). If today (Berlin) is 15 Dec 2026, write nothing. From Wed 16 Dec write as normal, continuing from the next lesson in STATUS.md, exactly where Mon 14 Dec ended (SCHEDULE.csv drifts; note it in STATUS.md).

**Moved episodes (Ehsan, 20 Dec 2026):** after any pause or missed run, an episode that was moved plays on the first free day (at most 2 days late), and its opening says the real play date plus "moved from <old date>". Never leave a moved episode for a week or more.

Read first: PROJECT.md, CURRICULUM.md (format and order), SOURCES.md, CRITIC.md, TAUGHT.md, STATUS.md, GLOSSARY.md, INTERVIEW_BANK.md, PRETRADE_CHECKLIST.md.

## 1. Set up
- Today = the date in Europe/Berlin. Runs every day; on weekends markets are closed: say so and use the last close.
- `git clone` (or pull) `Ehsanaminia/daily-brief`, `Ehsanaminia/market-news-lab` and `Ehsanaminia/fund-manager`, all `main`. For every lesson, read the matching lesson in `fund-manager/docs/curriculum.md` (and `docs/plan.md`) and use its examples and interview question where they fit (Ehsan, 27 Nov: required supporting source, never the only one). Work on `main` of daily-brief.
- Re-fetch `market-news-lab/data/prices.csv` now; rows can be revised. Note the newest close per market. Never guess a missing day; say which close you use.
- Check the last "Publish episodes" run and Releases: if yesterday's episodes did not get an `audio_url`, say so in STATUS.md (Open items) and in the run summary.

## 2. Plan today's episodes
**Which curriculum (Ehsan, 29 Nov 2026, start moved on 2 Dec 2026: "push the plan from tomorrow. Let's have 5 episodes").** Target date up to Wed 2 Dec 2026: `CURRICULUM_v4.md` and the v4 rules in this box. Target date from **Thu 3 Dec 2026**: `CURRICULUM.md` (v5) and the v5 rules below. Switch day Thu 3 Dec: A = W3 #8 + markets, B = W5 #1, C = W5 #2 (main course, kept as promised in ep 020), D = v5 review, E = spaced review (early-E rule below) + Atlas card D1; from Fri 4 Dec the normal v5 rules.

*v4 (to Wed 2 Dec):* 4 episodes every day. A, B and C new lessons (A carries the markets news); D review (spaced quiz, interview question). Friday: A week review + vocabulary sprint, B weekly Myth vs Math report + growth ideas (read `mythvsmath` main: `tracker/`, `ideas/`), C new lesson, D mock interview.

*v5 (from Thu 3 Dec): 5 episodes Mon to Fri (A to E), 4 on Sat and Sun (A to D).* Full rules in CURRICULUM.md section 2 and 4; in short:
- A: markets news + next main-course (MM) lesson. B: next MM lesson. Fri A = week review + vocabulary sprint, Fri B = Myth vs Math report + growth ideas (as v4). Sat/Sun A and B: MM lessons, markets closed.
- C: series lesson by rotation (Mon DC deal of the week, Tue FI, Wed SP, Thu RI, Fri OD, Sat SP, Sun the open series with most lessons left). Gates: a series lesson plays only when its level's "opens after Wxx" block is fully taught. Cap: at most 3 C lessons per series per Mon-Sun week. Consultant's case lessons (FI) only on Tuesdays. Closed or capped: next open series in the order FI, OD, DC, SP, RI; none open: next MM lesson. First Sunday of each month once W25 is taught: C = valuation lab (a real company from its annual report, one-page template in the show notes; not a new lesson). Series lessons are taken in the order listed in CURRICULUM.md.
- D: Mon to Thu = today's lessons + the lessons of one week ago (Monday D also the previous Fri to Sun lessons), one key concept per lesson re-explained then a mechanism question, plus one interview question. Fri D = mock interview (5 questions). Sat/Sun D = review of the week. Last Sunday of each month is a buffer day (no new lessons: A, B, C become catch-up/review) and D ends with the load check question (CURRICULUM.md section 2).
- E (Mon to Fri only, the way to work): spaced review of one key concept from each lesson taught 30 and 90 days ago, plus concepts in `REVIEW_LOG.md` first. No news, no new teaching. Only FULL concepts are quizzed; a due concept that is only LIGHT goes to the Gap queue in STATUS.md instead. Until a lesson is 30 days old (first: ep 001 on 21 Dec), E reviews the oldest lessons not yet reviewed in E, in episode order from ep 001, skipping anything D quizzed in the last 4 days. Never review a lesson from the last 14 days in E (exception, Ehsan 3 Dec 2026: until a lesson is 14 days old, which first happens Sat 5 Dec, E keeps reviewing the oldest lessons not yet reviewed in E anyway). When every older lesson has had one E review, start again from ep 001 with a second key concept. Only FULL concepts are quizzed; a LIGHT one goes to the Gap queue. From 21 Dec use the 30 and 90 day rule, and fill up to about 7 items with this early-E order while fewer are due. (CURRICULUM.md section 2).
- **Instrument Atlas card (Ehsan, 30 Nov 2026, from Thu 3 Dec since 2 Dec: end of slot E).** Plan and rules: `atlas/ATLAS_PLAN.md`; order and gates: `atlas/ATLAS_SCHEDULE.csv` (estimate; made by `atlas/atlas_schedule.py`). After the spaced review, E ends with one card (about 4 minutes): take the next unplayed card in the CSV order whose gate block is fully taught (if the main course has drifted, check the gate against STATUS.md, not the CSV date). Mon to Thu always a card; Fri a card until the W21 block is fully taught, then a Mystery term sheet (decoder practice on a real public document, using only parts already played). No card on buffer days; from the day after the main course ends, two cards a day. Audio core in 6 parts + one interview question, show-notes card sheet, balanced framing for risky retail products, [plumbing]/[strategy] labels, "as of" for changeable facts: all as in ATLAS_PLAN.md. Each card names the lesson it builds on and uses a different real case. Record each card in TAUGHT.md (grade honestly) and keep "Atlas progress" in STATUS.md (last card, next card, next Mystery number). meta.json for E also gets `"atlas_card"` (card name, or "Mystery #N"). E with a card runs about 12 to 14 minutes.
- Deep dives (Ehsan, 2 Dec 2026): Sun 6 Dec C = DD-1 Monte Carlo at work, Sun 13 Dec C = DD-2 Bootstrap at work. Briefs and meta fields in `DEEP_DIVES.md`. They replace the Sunday catch-up series lesson on those dates.
- Buffer days (no new lessons): 24, 25, 26, 31 Dec 2026, 1 Jan 2027, Good Friday 26 Mar and Easter Monday 29 Mar 2027, the last Sunday of each month. On these days all slots are review or catch-up.
- `SCHEDULE.csv` shows the planned date of every lesson. It is an estimate: if it disagrees with the rules above, follow the rules and note the drift in STATUS.md.
- Keep a "Series progress" table in STATUS.md (per series: last lesson taught, next lesson, its gate, open yes/no) and update it every run.
- Every series lesson opens with a 30-second primer of the main-course ideas it uses and never points forward to a lesson not yet played. Investment-committee and debate episodes never give a view on buying or selling a listed stock today.
- Privacy: the feed is public. Never name Ehsan's misses, accounts or money in audio or notes; `REVIEW_LOG.md` stays in the repo only (not read aloud as his). Practice trades use a made-up portfolio.

*Both versions:*
- Corrections: work through the "Gap queue" in STATUS.md Open items on the dates and slots it names (any day of the week), upgrade TAUGHT.md, and delete each item once taught.
- Next lessons: the "Next episodes" list in STATUS.md, else the next untaught lessons in curriculum order (v5: per slot, as above).
- Numbers continue from the highest existing episode number. One folder per episode: `episodes/NNN/`.
- If a folder for today already exists **without** `"publish": true`, it is one of today's slots: keep its content, refresh every market number from today's data, and send it through the critic like a new episode. Never touch an episode that already has `"publish": true`.

## 3. Write each episode
- Pace (Ehsan, 27 Nov): he has a Master of Finance; basics move fast, plain English stays. Teach at the depth of the CFA/FRM topic, with one real example and real data where possible.
- Style (Ehsan, 28 Nov): teach **mechanisms and links**, not math. Say what goes up, what goes down, why, and how it connects to rates, stocks, bonds, currencies and gold. No spoken formulas and no step-by-step calculations; examples use round numbers with the result stated ("a thousand at 7 percent roughly doubles in ten years"). At most two numbers per sentence. Formulas and calculations go in notes.md only.
- Questions (Ehsan, 28 and 29 Nov): only ask what was FULLY taught. `TAUGHT.md` is the ledger: concept, episode, grade (FULL = definition + mechanism + example in a lesson; LIGHT; MENTIONED). After writing each lesson, add or upgrade its rows honestly. Before writing the quiz, interview corner, sprint and model answers, list in notes.md every concept each one needs with its TAUGHT.md grade; use only FULL concepts. Older concepts only if explained or reviewed in the last 4 episodes, or with a one-sentence cue in the question. Slot D review re-explains each older concept it quizzes in one or two sentences first. The teaser must match the next lesson in STATUS.md.
- `script.txt` (blank line between paragraphs, `[pause N]` for silence), `notes.md` (every number and claim with its source), `meta.json`:
  `{"number": N, "title": "...", "date": "YYYY-MM-DD", "slot": "A", "description": "...", "publish": false}`
  From 3 Dec (v5) also `"series"` (MM, RI, DC, SP, FI, OD; review and special episodes: "REV"), `"series_no"` (e.g. 3 for DC-03; MM: block and lesson like "W5-2") and `"level"` (1 to 5). Slot E uses `"slot": "E"`.
- 1,700 to 1,900 spoken words (about 10 minutes at +12%). Follow the episode order in PROJECT.md. Only one slot per day carries the markets news (A); the other slots open with a one-line link to A instead (series lessons keep that link inside the personal/dated part, so the lesson itself can be published alone later).
- Write numbers the way the voice should say them. End every episode with "Educational, not financial advice."

## 4. Critic (CRITIC.md)
- For each episode, a **fresh agent** that did not write it gets only `script.txt`, `notes.md` and the data, and writes `CRITIC_REPORT.md` in the folder.
- Fix every FIX and FAIL (verify the critic's evidence first). Re-check changed lines. At most 2 rounds.
- Still FIX or FAIL after 2 rounds: that episode stays `"publish": false`; publish the others; write it under Open items in STATUS.md for Ehsan.

## 5. Publish
- Set `"publish": true` on each episode that passed, then print each meta.json and confirm it says true (Actions builds audio only for those; the 27 Nov test run missed this). Update STATUS.md (table and Next episodes), TAUGHT.md, GLOSSARY.md, INTERVIEW_BANK.md.
- One commit to `main`: "Episodes NNN-NNN for <date>", push (retry on network errors). Aim to push by about 01:30 Berlin (from 3 Dec, 5 episodes on weekdays: write and critic in parallel to keep that time): Andrew's voice service often refuses GitHub's servers, so Actions may need hours of retries before Ehsan wakes at 05:30. Backup voices only as a last resort (Ehsan, 29 Nov): scheduled runs from 04:40 Berlin try Andrew briefly, then a female voice (Ava, then Piper lessac), then Brian (Piper ryan). If a published meta.json has a `"voice"` field, a backup voice was used: say so in STATUS.md and the summary.
- If data or the clone fails: publish nothing, write the reason in STATUS.md if you can, and end with a short failure summary. Never guess.

## 6. Summary
End the run with 3 lines: episode numbers and titles, critic result per episode, anything Ehsan should know (data gaps, blocked episodes).
