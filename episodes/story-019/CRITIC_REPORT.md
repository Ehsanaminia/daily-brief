# CRITIC_REPORT: S019, Japan's bubble and the lost decades (Mon 4 Jan 2027)
Critic: fresh agent, 2 Jan 2027, round 1. Checks: CRITIC.md 1-5 and 7-10 (6 not applicable), STORIES.md sections 2-4 and 7.

**Result: 4 FIX, 0 FAIL.** Two are spoken lines (#12, #13), one is an unopened source (#27), one is notes only (#24).

Access, honestly: 7 web fetches, the cap. Opened through the fetch tool (short quotes, not full pages, stored copies): OSS twice, KW, CHK, BOJ17, BOJ26, and the RePEc page for Hayashi and Prescott, which returned the wrong abstract. OSS, KW and CHK were cut off at 100,000 characters. A direct download of four papers and pages with curl was blocked by the network settings. "Search title" = only a result's headline was seen. NOT opened: Hayashi and Prescott, the Plaza announcement, Ito 2004, Nikkei Inc. pages, The Nation page, Bernanke and Gertler's own paper, the AER version of CHK.

Mechanical: 1,840 words; no sentence with more than two numbers; one `[pause 60]`; retelling 113 words; last line correct; 4 Jan 2027 is a Monday, 5 Jan a Tuesday.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Ep 139 cushion; ep 105 quantitative easing | 139 lines 41-51; 105 lines 9, 23 | PASS | |
| 2 | Sept 1985, Plaza, five economies, weaker dollar | OSS p. 398 and Table 3 for the date; five countries and aim: general knowledge, announcement not opened | PASS | |
| 3 | Five cuts from Jan 1986 to 2.5% in early 1987 | OSS p. 419: 30 Jan 1986 to 23 Feb 1987, 5.0 to 2.5 | PASS | |
| 4 | Stayed more than two years | Next move 31 May 1989 (OSS p. 425) | PASS | |
| 5 | Influence of agreements; yen; demand at home | OSS pp. 419-420: "strongly influenced by the framework of international policy coordination"; "especially preventing the yen's appreciation" | PASS | |
| 6 | Lending on collateral, less on earnings | KW p. 5 | PASS | |
| 7 | Many borrowers up to 90% | KW fn. 8 (fetch tool says p. 8, notes say p. 9), "prior to 1991" | PASS | |
| 8 | City land almost four times, Sept 1985 to Sept 1990 | OSS p. 398 | PASS | |
| 9 | Nikkei almost 39,000, about three times Plaza level | OSS p. 398: 38,915, "3.1 times" | PASS | |
| 10 | "no single factor was responsible" | OSS p. 408, word for word | PASS | |
| 11 | Other factors | OSS p. 408 | PASS | |
| 12 | "Cheap money was necessary for the bubble, they write, but not enough on its own." | OSS p. 415 hedges: "it **appears** that monetary easing is a necessary but not a sufficient condition". A hedged source must stay hedged (STORIES.md section 3, S3) | FIX | "Cheap money, it appears, was necessary for the bubble, they write, but not enough on its own." (notes: p. 415, not 416) |
| 13 | "bubble", first used in part two | Never explained here, and no explanation found in TAUGHT.md, GLOSSARY.md or the earlier course scripts searched; ep 088 only uses it. It is the title word | FIX | Before "Was it all the fault of cheap money?" add: "When prices climb far above what's reasonable, people call it a bubble." To stay under 1,850 words, shorten "Why it recovered is another story, and we give no reason here." to "Why it recovered is another story." |
| 14 | Rises from May 1989 to 6% in Aug 1990; peak after several | OSS p. 425: 31 May, 11 Oct, 25 Dec 1989 (three before the peak), 20 Mar, 30 Aug 1990 | PASS | |
| 15 | April 1990 lending limit | KW p. 8 | PASS | |
| 16 | Aug 1992, more than 60% down | OSS p. 398: 14,309; recomputed 63.2% | PASS | |
| 17 | Commercial land roughly halved over about ten years | CHK: "roughly 50% after their 1992 peak over the next ten years". Different index from #8, each used correctly | PASS | |
| 18 | Banks waited; bad loans restructured and counted as good | KW pp. 22, 12 | PASS | |
| 19 | Seven home-loan companies, 1993 and 1995 | KW p. 24: ten-year plan; August 1995 "agreed to dissolve them". That the plan assumed a property recovery was not in the quotes returned to me; rests on the notes | PASS | |
| 20 | Nov 1997 failures; 1998 state takeovers | KW pp. 28, 32 | PASS | |
| 21 | March 1998 money; second round about four times | KW pp. 30, 32: 1.8 and 7.5 trillion yen = 4.2 times | PASS | |
| 22 | Prices slipping; zero rate Feb 1999, lifted 2000; QE March 2001; 2013; 2016 | BOJ17 for the policy steps; Ito (ep 131 notes S17) for prices, not re-fetched | PASS | |
| 23 | New high 22 Feb 2024, a little over 34 years | Search titles: Bloomberg, Japan Times, Boston Globe; recomputed 34 years and 8 weeks | PASS | |
| 24 | End 2026 about 61,000; record about 72,000 in June | Numbers hold. 61,060.46: search titles from BBN Times and Journal Arta; 61,060: Nikkin, Asahi/Yahoo. 72,366.34 as a record on 25 June: search title from Gentosha Gold. Year-end 15.6% below the high (fpyamagishi.com title) matches my 15.6%. But notes.md rests on one newspaper, which STORIES.md section 3 does not allow | FIX (notes only) | Add to [NT] in notes.md: "Second sources (search titles only): year-end close, Asahi via Yahoo Japan https://news.yahoo.co.jp/articles/41926be965ee4cda04899d1cdda4a2098f33b1b8 and Nikkin https://www.nikkinonline.com/article/449907 ; 25 June record close, https://gentosha-go.com/articles/-/79686 . Nikkei Inc. June 2026 report, to open: https://indexes.nikkei.co.jp/atoz/2026/07/202606.html". No change to the script |
| 25 | BoJ main rate about 1.5% since December | BOJ26: "remain at around 1.5 percent", 7-2, effective 21 Dec 2026 | PASS | |
| 26 | Zombies: about 30% of listed companies studied, early 2000s | CHK p. 2: "roughly 30% of these firms"; listed firms in selected industries; defined by subsidised credit | PASS | |
| 27 | Hayashi and Prescott: companies could find money; problem was low productivity growth | **Not verified.** The wording fits the published abstract as I remember it, but memory is not a source. Writer and critic have both not opened it; https://ideas.repec.org/p/fip/fedmwp/607.html shows an abstract for a different paper. CRITIC.md check 9 also asks if the paper names a second cause; I recall a shorter working week in its introduction, also unverified | FIX | Open https://ideas.repec.org/a/red/issued/v5y2002i1p206-235.html or https://mobile.minneapolisfed.org/research/wp/wp607.pdf and quote it in notes.md. If it confirms both sentences, keep the script. If it also names the shorter working week as a cause, use: "The main problem, they said, was low growth in productivity." If it can't be opened, don't publish these two sentences as checked; ask the main session |
| 28 | 2017 speech: burst bubble and ageing | BOJ17, word for word; about potential growth in the 1990s. Given in New York on 18 Oct 2017 per the fetch tool; notes say 19 Oct | PASS | |
| 29 | Bernanke and Gertler, about 8% in 1988 | OSS p. 429, second hand | PASS | |
| 30 | Yamaguchi quote | OSS p. 430, fn. 42, word for word; "BOJ Deputy Governor Yamaguchi" (1999) | PASS | |
| 31 | Waiting postpones a crisis, bigger bill | KW p. 36 | PASS | |
| 32 | Nikkei leaves out dividends | Standard fact; Nikkei Inc. page not opened | PASS | |
| 33 | Counter-view, no forecast, no invented reason for 2024-26 | Both sides of the bank debate given; script gives no cause | PASS | |
| 34 | Tell it back uses only facts told | Checked line by line | PASS | |
| 35 | Teaser: BioNTech, Tue 5 Jan | TOPICS.md row S014; story-014 line 3 has the same question | PASS | |

## Not proven (change nothing)
- "The state took over two more big banks": the 1997 firms failed but were not taken over, so "two more" could mislead. "Two other big banks" is cleaner.
- "So the real result was better": "real" can be heard as "after inflation". "Actual result" avoids it.
- Only the first 1986 cut was the Bank's own initiative (OSS p. 419); the script leaves this out, harmlessly.

## Round 2
Same critic role, fresh agent, 2 Jan 2027. Only changed lines and their neighbours checked, against round 1 and the evidence the main session fetched and passed on. No web fetches by me. 1,849 words; no new sentence above two numbers.

| Row | Changed line | Result |
|---|---|---|
| 12 | "Cheap money, it appears, was necessary..." | PASS, hedge restored; notes p. 415 |
| 13 | "When prices climb far above what's reasonable, people call it a bubble." | PASS, before first spoken use |
| 13 | "Why it recovered is another story." | PASS, still gives no cause |
| 27 | "The main problem, they said, was low growth in productivity." and the sentence before it | PASS: abstract says firms could get financing and names a low productivity growth rate |
| 24 | Second Nikkei sources in notes | PASS (marked as search titles only) |
| - | Retelling, teaching section, meta.json | PASS, consistent |

Optional, notes only: [HP] still sits under the heading "not opened", and weak point 2 still says "one newspaper page".

**Round 2 verdict: PASS.**
