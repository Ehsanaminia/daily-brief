# SHELF: the Sunday book episode (slot K, from Sun 3 Jan 2027)

Ehsan, 20 Dec 2026: wants to know the famous books of finance and insurance (US, Germany, Britain, Asia), with the key take-aways, so he has an edge when he talks to people. He chose **one book episode a week, on Sunday** (Sunday has no Story), list approved, first episode Sun 3 Jan 2027, written by the **Saturday Stories writer** (STORIES.md section 6). The list is a start: keep adding books (section 6).

## 1. What it is
- One book a week, one episode per book; about ten big books get two parts (the list says so). Order and dates: `shelf/LIST.md` (row = episode number K001, K002, ...).
- Stories tell a person's life; The Shelf tells a **book's ideas**. When a Story already covered the author, link back to it and do not retell the life.
- Not a lesson: no rows in TAUGHT.md, never quizzed by slots D or E. Never point forward to a course lesson not yet played; pointing back is good.

## 2. Episode shape (about 10 to 12 minutes: 1,600 to 1,850 spoken words at +12%)
1. Opening: "Road to CIO, The Shelf", book number, Sunday and the real date, title, author, year. **The book in 60 seconds**: who wrote it, why it mattered, the one question it answers.
2. **Three to five key ideas**, in short parts with `[pause 1]` between. Each: the idea as "the author argues ...", an everyday picture, one round-number example with its result. Mechanisms, not formulas.
3. **What is out of date** (said "as of" the date) and **what critics say**: at least one named counter-view from a published source.
4. **Data check**: test one claim from the book against real data (News Lab prices.csv/macro.csv, FRED, central banks, index providers, official yearbooks), Myth vs Math style: claim, what the data says, verdict in one line. Each book's check has a different job (no two in a row on the same bubble or crash).
5. **Three lines for a conversation**: short sentences Ehsan could say when someone asks "What are you reading?" or mentions the book (fair to the book, no fake quotes).
6. **Read it yourself?** One line: read it whole, read only some chapters (named from the publisher's table of contents only), or this summary is enough.
7. Every 4th to 5th book, a 2-minute **versus** with an earlier book (Graham vs Fisher, Kostolany vs Kommer, Siegel vs Dimson, Bagehot vs King, Mody vs Issing).
8. Teaser: next Sunday's book. "The sources are in the show notes." "Educational, not financial advice."

## 3. Rules
- Project rules apply (plain English, short sentences, each new word explained once with an everyday example, at most two numbers per sentence, round numbers with the result said).
- **Honest about sources.** Claude cannot read the whole book. Sources, best first: the book's own pages that are public (publisher sample, preface), the author's own articles, letters, lectures and long interviews, the publisher's page and table of contents, serious reviews (FT, Economist, academic journals, CFA Institute), then textbooks that discuss the book. Never Blinkist, getAbstract or other summary services, and never a podcast as the only source. Say "the author argues"; quote at most a sentence or two, word for word and sourced.
- Every fact and every claim about what the book says has a row in notes.md: claim, source, and for numbers the exact figure and rounding. A claim about the book's content that no source supports is cut.
- Never invent a reason for a market move. No view on any share or fund today; for a fund manager's book: "This is about a book, not a view on the fund."
- Edition: say which edition the episode follows when editions differ.
- Privacy: the feed is public. Never mention Ehsan, his accounts, his work or his money.

## 4. Files and numbering
- Folders `episodes/book-NNN/` with `script.txt`, `notes.md`, `meta.json`, `CRITIC_REPORT.md`. meta: `{"number": 1, "title": "The Intelligent Investor (part 1): ...", "date": "2027-01-03", "slot": "K", "series": "SH", "book": "Graham, The Intelligent Investor (1949)", "description": "... link to notes.md ... Educational, not financial advice.", "publish": false}`.
- `build/names.py` slot K: release tag `book-NNN`, file `road-to-cio-book-NNN.mp3`, art `rtc-book-NNN.png` (badge THE SHELF), plays last in the feed on Sunday.
- Written a week ahead with `"publish": true`; the feed hides it until its date (same as Stories).
- Log: `shelf/STATUS.md` (written, critic result, published). The Shelf writer never edits STATUS.md, TAUGHT.md, GLOSSARY.md or course episodes.

## 5. Critic checks for The Shelf (in addition to CRITIC.md checks 1 to 5 and 7 to 10)
- K1 The book: title, author, year, edition right; every "the author argues" backed by a source in notes.md; the book is represented fairly (no straw man, nothing it does not say).
- K2 Counter-view named and sourced; out-of-date parts marked "as of".
- K3 Data check: data from a tier 1 or 2 source, numbers match the source and rounding, verdict follows from the data.
- K4 Quotes: at most a sentence or two each, word for word, sourced; no summary services used.
- K5 Shape and length: section 2 order, 1,600 to 1,850 words, ends with "Educational, not financial advice."

## 6. Adding books
Every 8 weeks, with the Stories topics (next by Sat 30 Jan 2027), the writer proposes 2 to 4 new books (gaps in regions, insurance, the course block being taught), runs them through the critic and adds them to `shelf/LIST.md` (at the end or in a better place, never moving a book already published). Ehsan may add or drop books at any time.
