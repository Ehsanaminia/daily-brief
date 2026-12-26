# CRITIC_REPORT: S018, Keynes the investor: King's College and changing your mind (Sat 2 Jan 2027)
Critic: fresh agent, 26 Dec 2026, round 1. Checks: CRITIC.md 1-5 and 7-10 (check 6 not applicable), STORIES.md sections 2, 3, 4, 7, TOPICS.md rows S018/S019.
Access, honestly: 12 web fetches used. **Neither final article could be read in full.** JFQA 2015: abstract page only (paywall). JEP 2013: only listings found by search, full text not opened. So the numbers were checked against the authors' later NBER paper 20421 (2014) and their 2012 draft [WP12], not against the final articles. The fetch tool returns short quotes and summaries, not full pages; its cached copies are used. "Not re-fetched" = rests on the writer's notes.
Evidence URLs: [NBER] https://www.nber.org/papers/w20421.pdf ; [WP12] https://benny.aeaweb.org/conference/2013/retrieve.php?pdfid=315 ; [FX] https://core.ac.uk/download/77410714.pdf ; [JFQA] https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/keynes-the-stock-market-investor-a-quantitative-analysis/284CCF9BD28D7DA57521846727239809 ; [JBS] https://www.jbs.cam.ac.uk/2013/investing-in-2013-ask-john-maynard-keynes/ ; [CL] https://cumbrianlives.org.uk/lives/francis-clayton-scott.html ; [QI-1] https://quoteinvestigator.com/2011/07/22/keynes-change-mind/ ; [QI-2] https://quoteinvestigator.com/2011/08/09/remain-solvent/
Mechanical: 1,819 words (count.py); `[pause 60]` present; last line correct; no digits; meta.json valid.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Saturday 2 January; Monday 4 January | Calendar 2027 | PASS | |
| 2 | Links: story ten, episodes 17 and 39 | story-010 line 13 (Keynes, Bretton Woods); 017 line 17 (survivorship bias); 039 line 31 (Sharpe, on excess returns) | PASS | |
| 3 | Spring 1920: short franc, mark, lira; long dollar; all three rose in April and May | FX | PASS | |
| 4 | Lost almost 21,000 pounds in May; over ten times yearly income; "probably very close to being bankrupt" | FX: 20,806; "over ten times"; hedge kept | PASS | |
| 5 | Raised new money from Sir Ernest Cassel, same idea | FX: letter to Cassel, "raised new funds from Cassel"; resumed in June 1920 by borrowing 5,000 pounds. Script does not say loan or gift, which is safe. "Financier" not checked in a source | PASS | |
| 6 | Stopped 1927, all made back plus about 11,000 pounds | FX: stopped May 1927, cumulative profit 11,456 | PASS | |
| 7 | Second bursar soon after the war, first bursar 1924, until death 1946 | NBER for the first two; the end date not re-fetched | PASS | |
| 8 | A third of property sold by 1927; 1921 agreement; trust law limits | NBER (one-third of real estate, 1920-1927); WP12 (Trustee Act restrictions) | PASS | |
| 9 | About three quarters in ordinary shares in the 1920s | WP12 (75%, 1922-29); NBER (75%) | PASS | |
| 10 | Institutions relied mainly on bonds and property | JBS | PASS | |
| 11 | No sign he could time the market; top-down first | JFQA abstract: "no evidence of any market-timing ability" | PASS | |
| 12 | Missed autumn 1929; sold a fifth over 12 months, into government bonds | NBER ("failed to see the sharp falls"); WP12 (one-fifth by value) | PASS | |
| 13 | "By nineteen thirty, his portfolio was roughly thirteen percent behind the British share benchmark." | Only in WP12: "a cumulative 12.6% behind the equally-weighted equity benchmark since inception". The later NBER paper gives no such figure and the final article could not be checked. Script states it as settled, and does not say it is a running total (a listener may hear "13% a year") | FIX | "In an early draft of their study, the researchers put him roughly thirteen percent behind the British share benchmark by nineteen thirty, counting from the start." |
| 14 | 1938 memorandum quote | NBER, word for word up to "ordinary shares" | PASS | |
| 15 | "Francis Scott, the chairman of an insurance company" | Wrong office. CL: Francis was managing director from 1913; his brother Samuel was chairman until 1946, then Francis. NBER section 2 also says "Francis Scott, the managing director". WP12 calls him chairman; that is a slip in the draft | FIX | "In about two years, he and Francis Scott, who ran an insurance company, wrote about individual shares on seventy-four occasions." |
| 16 | 74 occasions in about two years | WP12 | PASS | |
| 17 | August 1934 quote, told to Scott | NBER has the words, addressed to the unnamed "chairman of Provincial"; WP12 names Scott (per notes). Wording matches | PASS | |
| 18 | Turnover 55% then 14% | NBER: 55%, 30%, 14% | PASS | |
| 19 | Purchases lagged, then beat, by about 5% | WP12: -5.3% (1921-32) and +5.4% (1933-46) over 12 months. The first is only marginally significant (10% level). NBER, a different measure, points the same way: monthly selection return 0.2%, then 0.7% after August 1932. "Early draft" label is right, but must follow from #13 | FIX (wording only, after #13) | "In the same early draft, the researchers followed each purchase of a British share for one year." |
| 20 | Year to August 1938: about 14 points worse | NBER: 13.9%. The same paper also gives 13.9% as the 1921-46 tracking error; see Not proven | PASS | |
| 21 | From August 1937 kept most money in shares and added a little | Not re-fetched (WP12 per notes); NBER agrees he held on | PASS | |
| 22 | "In the same period, he resigned as chairman of a different insurance company, because its board would not follow his strategy." | NBER names it: National Mutual, chairman from 1921, resigned 1938 after "considerable disagreement over his investment policy". JBS: board "unwilling to stick with his strategy". "Same period" points to the year to August 1938, which no source states; "a different" also leans on the wrong title in #15 | FIX | "In nineteen thirty-eight, he also resigned as chairman of another insurer, the National Mutual, after its board would not stick with his strategy." |
| 23 | Full confidence of his Fellows | WP12 | PASS | |
| 24 | About 16% against a little over 10% a year | WP12: 15.97 and 10.37 (averages of annual returns); NBER: 16.0 and 10.4 | PASS | |
| 25 | Behind in six of 25 years | WP12: "only six out of the 25 financial years". Not found in NBER | PASS | |
| 26 | Check 9: raw or excess | Script says the returns are raw, and defines Sharpe on return above the safe rate. Recomputed: 0.73 x 19.08 = 13.9 and 0.49 x 17.11 = 8.4; the gap of 5.5 matches the raw gap of 5.6, so both ratios use the same safe rate. Alpha is not spoken | PASS | |
| 27 | Sharpe 0.7 against about a half; more swing | NBER: 0.73; WP12: 19.08 against 17.11. Market 0.49 rests on WP12 per notes | PASS | |
| 28 | "When the facts change": no record; Samuelson 1970 | QI-1: NBC, 20 Dec 1970; Skidelsky "apocryphal", Moggridge "no evidence" | PASS | |
| 29 | 1924 quote | QI-1, word for word; he writes of "the inactive investor", which "the investor who" covers | PASS | |
| 30 | "The earliest print version found so far quotes ... Gary Shilling, in nineteen eighty-six." | QI-2 also lists an earlier 1983 match (Shilling too), found but not verified. "Found so far" is therefore not right | FIX | "The earliest confirmed print version quotes a financial analyst, Gary Shilling, in nineteen eighty-six." |
| 31 | "Mildly suggestive"; UK rules on inside information from 1980 | WP12, both | PASS | |
| 32 | Smaller companies and high dividends | JFQA abstract (smaller and value stocks) supports the tilt; "high dividends" not re-fetched | PASS | |
| 33 | Did not change in an instant; better in connected companies; impossible to know inside information use | Not re-fetched (WP12 per notes); my fetch did not return these lines | PASS | |
| 34 | "Talent alone is not enough." | Not re-fetched: not in the last part of WP12 (from character 90,000). Direct quote, so the writer should confirm it word for word in the text before publishing | PASS | |
| 35 | Low costs for less skilled investors | NBER: minimise management costs, move towards a passive approach | PASS | |
| 36 | Costs in the returns not confirmed | NBER and WP12 as fetched do not say. Honest line | PASS | |
| 37 | Counter-view and causes (checks 3, 4) | Luck, style tilt, connections, inside information and weak break evidence are all told. No market move is given an unsourced cause | PASS | |
| 38 | At most two numbers a sentence; no formulas | Scripted pass plus hand check: maximum two. New sentences above also hold two at most | PASS | |
| 39 | Terms, pictures, load, language | Short selling, endowment, bursar, bonds, discretionary, benchmark, top-down, bottom-up, turnover, solvent explained when used; no typos | PASS | |
| 40 | Tell it back; model retelling | Only facts told | PASS | |
| 41 | Teaser: Japan, 1989 | TOPICS row S019, Mon 4 Jan | PASS | |
| 42 | Shape, rules, meta.json | Order right; no share view needed; nothing personal; meta accurate | PASS | |

## Corrections for notes.md (not spoken)
- Row and weak point on Scott: managing director, not chairman, in the 1930s (CL, NBER).
- Row on the resignation and weak point 7: NBER names the National Mutual; add it as the second source.

## Not proven (listed; they change nothing)
- No number was confirmed in the final JFQA or JEP text. Items resting on the 2012 draft alone: 13% behind by 1930, purchases lagging then beating, six of 25 years, market Sharpe of 0.49.
- NBER uses 13.9% for two different things (1938 shortfall and tracking error). It could be coincidence or a slip in the paper; no evidence either way.
- The benchmark is equally weighted; another index would change the gap a little.
- Pronunciation to listen for: Accominotti, Dimson, Cassel, lira.

Length after all fixes: 1,828 words by count.py's method (limit 1,850).

Round 1 verdict: 5 FIX (#13, #15, #19, #22, #30), 0 FAIL. Blocked until fixed; then re-check only those lines.

## Round 2
Critic: fresh agent, 26 Dec 2026. Only the changed lines were re-checked. No new page fetches for this episode; evidence is the round-1 reading.

| Round-1 row | Check | Result |
|---|---|---|
| 13 Thirteen percent behind | Applied; now labelled as an early draft and a running total; notes give 12.6% cumulative | PASS |
| 15 Francis Scott | Applied; "ran an insurance company" fits managing director; notes row corrected | PASS |
| 19 "In the same early draft" | Applied; the draft is introduced in part three, so the reference works | PASS |
| 22 National Mutual, 1938 | Applied; "another insurer" follows from Scott's company; notes cite NBER 20421 and JBS; weak point 7 closed | PASS |
| 30 Shilling, 1986 | Applied; "earliest confirmed" allows for the unverified 1983 match, which the notes mention | PASS |
| 34 "Talent alone is not enough." | Notes say the writer re-checked it word for word; not re-fetched here | PASS |
| Numbers, retelling, meta.json, length | At most two numbers in each changed sentence; retelling uses told facts only; meta accurate; 1,828 words | PASS |

Round 2 verdict: PASS
