# THE PAPER: one landmark research paper every Friday (slot R, from Fri 8 Jan 2027)

Ehsan, 21 Dec 2026 (thread "Plan company fundamentals series"): cover important papers too. He chose "Yes, Fridays, draft the list" and approved the list on 21 Dec ("Approve and start"): one paper episode a week on Friday, in the Friday slot that Stories gives up from 8 Jan 2027 (no Tuesday or Friday stories from Tue 5 Jan), so the daily load does not change. The course planned papers only for the Level 5 Master stream after the course (CURRICULUM.md); this brings the landmark papers forward, one at a time, each after the lessons it builds on.

## 1. The list (`papers/SCHEDULE.csv`, made by `papers/build_schedule.py`; critic report `papers/CRITIC_REPORT_papers.md`)
52 papers, Fri 8 Jan to Fri 31 Dec 2027 (v2, after the critic's round 1: exact titles, journal and copy-to-read columns, gates fixed, gaps filled). Each paper has a gate: the course block that teaches its topic (CURRICULUM.md, SCHEDULE.csv). A paper may play from the first Friday at least 13 days after its block's first lesson (20 days for two-week blocks); the script takes the first ready paper in list order, so most play one to four months after their block. W5 to W8 have played; W9 plays by early January.

**Binding gate check:** before writing, the writer confirms that the paper's key ideas are FULL rows in TAUGHT.md and names those rows in notes.md (for example Taylor 1993 needs "the policy rate reacts to the inflation gap and the output gap"; Friedman 1968 needs the Phillips curve; Diamond-Dybvig needs maturity transformation from W14 #7 or SP-10). If they are not FULL yet, the paper moves to a later Friday and the next ready paper moves up.

Themes (v2 adds real estate, insurance, ESG, credit correlation, global money cycle and central-bank credibility; Jensen 1968 and Sharpe 1991 are folded into the Carhart episode; Whaley's old VIX is replaced by Carr and Wu on variance risk premiums, which also explains how today's VIX is built): portfolio theory and asset pricing (Markowitz, Sharpe, Fama, Fama-French, momentum, low beta, the equity premium); behaviour (Kahneman-Tversky, Barber-Odean); markets and banks (Diamond-Dybvig, Gorton-Metrick, Brunnermeier-Pedersen, Schularick-Taylor); central banks (Friedman 1968, Taylor 1993); accounts (Sloan, Piotroski, Altman); corporate finance (Modigliani-Miller, Jensen-Meckling); bonds (Campbell-Shiller, Litterman-Scheinkman, Merton 1974); fund management (Jensen 1968, Carhart, Sharpe 1991, Grinold, Grossman-Stiglitz, Brinson et al., Black-Litterman); derivatives and volatility (Black-Scholes, ARCH/GARCH, the VIX); other assets (commodities, gold, currencies, carry, Bitcoin, private equity, hedge funds); risk (coherent risk measures, limits of arbitrage); trading (Almgren-Chriss); research honesty (Harvey, Liu and Zhu on false discoveries).

## 2. Episode shape (about 10 to 12 minutes, 1,600 to 1,850 spoken words at +12%)
1. Opening: "Road to CIO, The Paper", number, Friday and the real date, authors, year, title, and the one question the paper asks (in plain words).
2. **The world before**: what people believed, and why the question mattered then.
3. **What they did**: the data and the test, in plain words and an everyday picture. No formulas, no spoken calculations (formulas go to notes.md).
4. **What they found**: the main result, with at most three round numbers.
5. **What happened next**: how the paper was received, what later research confirmed, extended or overturned (at least one named counter-view or failed replication where one exists, from a peer-reviewed paper or a serious review).
6. **How practitioners use it today**: where it shows up on a desk, in an investment committee or a risk report.
7. **Data check** (when the paper makes a testable claim): one claim re-checked on real data (News Lab, FRED, Kenneth French Data Library, central bank or index-provider data), Myth vs Math style: claim, what the data says, a one-line verdict. Never presented as a new study.
8. **30-second interview answer**: "In an interview: what did this paper show, and what is its main limit?" `[pause 30]`, then a model answer of about 60 words using only facts from the episode.
9. Close: next Friday's paper; "The sources are in the show notes."; "Educational, not financial advice."

## 3. Rules
- All project rules: plain English, short sentences, each new word explained once with an everyday example, mechanisms not formulas, at most two numbers in a sentence, never invent a reason.
- **Read the paper itself** (journal version or the authors' own working-paper copy, SSRN, NBER, a university page or the journal's free copy). Every claim about the paper cites the page or section. Textbook or Wikipedia summaries are never the source for what the paper says. If the paper cannot be read in full, say so in notes.md and use only its abstract and a peer-reviewed summary, labelled.
- **After its lesson, never before**: the paper deepens a lesson already played and points back to it. It never teaches a later block's method.
- **Overlap**: Stories told Markowitz's life (S012) and The Shelf covers books by some of the same authors (for example Shiller's *Irrational Exuberance*, K016). notes.md lists the TAUGHT rows, Stories and Shelf episodes on the same paper; the script covers the paper's question, method and afterlife, points back to them, and never reuses another episode's data check (Campbell-Shiller 1998 checks the 1998 forecast against what followed, not the CAPE chart).
- Not a lesson: no rows in TAUGHT.md, never quizzed by slots D or E; the interview answer is the practice. (Later, optional: slot D could ask one paper question a month, after asking Ehsan.)
- Mark changeable facts "as of" the date (for example "the factor has been weak since ...").
- Living authors (check on the writing day; Markowitz died 2023, Kahneman 2024): their own published words first; no gossip. Nakamoto is anonymous: say so, no guesses about identity.
- The notes name which copy was read (journal, NBER, SSRN, author page). Where the list says no free copy was found, the named stand-in is read and the episode says so.

## 4. Files, numbering and writer
- Own slot **R** and numbering R001, R002, ... (folders `episodes/paper-NNN/`, tag `paper-NNN`, file `road-to-cio-paper-NNN.mp3`), playing where the Friday story used to play. Build: `"R": ("paper", "R", "THE PAPER")` in `OWN` and R in `SLOT_ORDER` in `build/names.py`, an R colour in `build/make_art.py`; `make_feed.py` already hides any episode dated after today.
- Writer: the Saturday Stories writer writes the next Friday's paper along with next week's four stories and the Sunday book, so its weekly load stays at six episodes (as before 4 Jan). Fresh critic per paper (CRITIC.md checks plus: the copy read is named and claims cite page or section; TAUGHT gate rows named; counter-view present; no data check reused). The Stories writer's scheduled-task prompt gets one added line for this (Ehsan's OK covers it).
- First paper: R001 Markowitz 1952 on Fri 8 Jan 2027, written by the Stories writer run on Sat 2 Jan.

- Each folder: script.txt, notes.md (claims table with page or section, copy read, TAUGHT rows), meta.json (`"slot": "R", "series": "PA", "number": N`, publish early; the feed hides it until its date), CRITIC_REPORT.md. Log: `papers/STATUS.md`.
