# Critic report: S024 Peter Lynch (round 1, 2 Jan 2027)
Result: **1 FIX, 0 FAIL.** All else passes. Fresh critic.

Method: 7 WebFetch calls (the cap), one for each source in notes.md, plus 4 web searches. The tool answers questions about a page and shortens quotes; most pages were stored copies. So "verbatim" means the tool returned the same words, not that I read the page by eye.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "But scores depend on who counts ... CBS ... gives a lower number: about twenty-six percent a year" | 26.4% and 13.3% match CBS. But the script leaves out evidence from its own source. TIME (9 Apr 1990) says the shares "have surged 25-fold in value". My sums: 26.4% over 13 years is about 21-fold; 25-fold over about 12.8 years is about 28.5% a year, close to Lynch's 28-fold (29.2%). A living person's own figure is set against a lower one while a report from the time that fits his is not mentioned. | **FIX** | After "The S and P five hundred, an index of large American companies, made about thirteen." add: "Time magazine, writing in nineteen ninety, said the fund's shares had grown twenty-five-fold. That fits Lynch's own number better." Add to notes claims: "TIME, 25-fold, about 28.5% a year over about 12.8 years (our calculation)". Before adding, confirm in TIME that the 25-fold covers his whole time from 1977; I saw the fragment, not the full sentence. Adds 20 words (1,818). |
| 2 | 1981 public opening | CBS: "the public wasn't permitted to invest in Magellan until 1981". No second source opened. Script says "A report by CBS says" | PASS, attributed | |
| 3 | Public years 22% and 16% | CBS 21.8%, 16.2%; attributed ("the same article") | PASS | |
| 4 | Average dollar about 13% | CBS: "the average Magellan investor earned ... 13.4 percent from 1981 to 1990". "Average dollar" is the more careful wording for a flow-adjusted figure; attributed | PASS | |
| 5 | $1,000 to $28,000; about 29% a year | PBS dates: 31 May 1977 to 31 May 1990, exactly 13 years. 28^(1/13) = 29.2% | PASS | |
| 6 | Caddie at 11; shares he heard about later rose | Start age: PBS. Rise: podcast, "I'd look it up. A few months later, they were higher." PBS separately has him overhearing executives discuss stocks | PASS, said as his | |
| 7 | 1966 job, 75 for three, eight years' caddying; back in 1969 | PBS and podcast for the job. 1969 is podcast only, and garbled there: "two as the Army, came back in 69" | PASS | |
| 8 | Vice chairman, October 2025 | Podcast host: "Vice Chairman of Fidelity Management and Research". The publisher's author note also says he became a vice chairman at Fidelity. My search showed no headline about a change or death | PASS, dated | |
| 9 | On holiday in the crash; a third lost in two business days | One PBS account covers it: left on Thursday, went to Ireland, market fell 508 on Monday, cut the trip short. Not a stitched claim. My fetch did not return the "a third" line; notes quote it | PASS | |
| 10 | Huberman 2001 | "more accounts than any other RBOC in 47 out of the 48 states" (Montana the exception, D.C. counted). Intro: "more people hold shares of the local RBOC than of any other single RBOC". Paper hedges: "It seems that the bias ... does not reflect the exploitation of informational advantage"; script: "He doesn't think so" | PASS | |
| 11 | "doesn't advise you to buy stock in your favorite store just because you like shopping in the store" | Publisher's page, same words | PASS | |
| 12 | "That's gambling, and it's not good"; "If you can't understand the balance sheet, you probably shouldn't own it" | WSJ via Fox Business, same words | PASS | |
| 13 | Coffee at the mall; people know nothing about the stock; Amazon | Paraphrases match WSJ and the publisher's excerpt | PASS | |
| 14 | Ten-bagger baseball line; right six times out of ten | PBS, same sense | PASS | |
| 15 | $20m start, a third redeemed, $1bn in 1983, $14bn; over a million investors | PBS; TIME ($22m, $13.3bn in April 1990, more than 1 million) | PASS | |
| 16 | Flying Tiger, 20 to 80, graduate school | PBS | PASS | |
| 17 | L'eggs, Hanes, 48 pairs, "not as good", buyout | PBS. Not returned by my fetch: the two test cities, and department stores against supermarkets | PASS on notes | |
| 18 | 13-hour days, 1,400 stocks; left at 46, family, father died at 46; not the pressure | TIME; podcast; PBS | PASS | |
| 19 | Keynes letter (story 18); luck and survivorship bias (ep 017) | Opened both scripts: taught as said | PASS | |
| 20 | Dates and teaser | 9 Jan 2027 is a Saturday, 11 Jan a Monday. TOPICS.md S025: "1997: the Asian financial crisis" | PASS | |
| 21 | Shape | 1,798 words; no sentence over two figures; [pause 60] once; retelling about 108 words, only facts told; correct last line | PASS | |
| 22 | Teaching, fairness, advice | New words explained at first use; own reading labelled; no gossip; no view on Fidelity or any share | PASS | |

## Not proven (change nothing)
- STORIES.md section 3 says newspapers are never the only source. CBS is, for rows 2 to 4. I passed them because every figure is attributed aloud; the writer decides if that exception is acceptable. Possible second source, found in search but not opened: https://awealthofcommonsense.com/2016/07/peter-lynchs-track-record-revisited/ (a blog).
- I did not confirm that "Nathan Hale" is a pen name.
- Part two may puzzle a listener: investors left, yet "the public couldn't even buy in". CBS says only Fidelity insiders could put money in before 1981.
- Notes weak point 4 can be relaxed (row 9).
- story-025 is not written yet, so the teaser's "spread from one country to the next" was checked only against TOPICS.md.

## Round 2
Same critic role, fresh agent, 2 Jan 2027. Only changed lines and their neighbours checked, against round 1 and the evidence the main session fetched and passed on. No web fetches by me. 1,817 words; no sentence above two numbers.

| Row | Changed line | Result |
|---|---|---|
| 1 | "Time magazine, writing in nineteen ninety, said the fund's shares had grown twenty-five-fold since he took over. That fits Lynch's own number better." | PASS: TIME says "since Lynch began running ... its shares have surged 25-fold in value" |
| 1 | Neighbour: "For the years when the public could buy in, the same article gives Magellan..." | **FIX**: "the same article" now points to Time, but the 22 and 16 percent are from CBS. Use: "For the years when the public could buy in, the CBS article gives Magellan about twenty-two percent, and the index about sixteen." (word count unchanged) |
| 2 | "And the public couldn't even buy in until nineteen eighty-one." without naming CBS | PASS: Fidelity's own page and Morningstar confirm it. CBS is still introduced properly in part four |
| - | Retelling, teaching section, notes, meta.json | PASS, consistent |

**Round 2 verdict: FIX (one sentence). PASS once that exact text is in.**
