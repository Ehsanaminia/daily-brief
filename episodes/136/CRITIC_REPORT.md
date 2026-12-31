# Critic report: ep 136 = RM-4 (for Fri 1 Jan 2027)
Result: **blocked until the FIX rows are applied**. 0 FAIL, 11 FIX. No quiz, checkpoint or interview: by design, not flagged.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | S23, line 137. Old: "Now, when the central bank lets its pile run off, there's a side effect. The spare cash that banks keep at the central bank gets less. For a long time, nobody notices. There's plenty of it." | Series promise is every step explained, but this one is only asserted: why does run-off shrink the banks' spare cash? The whole scenario rests on it. Mechanism: ep 105 lines 23 and 47 (reserves; the government pays the central bank back and that money is gone). | FIX | New: "Now, when the central bank lets its pile run off, there's a side effect. Somebody else buys the new bond, and pays for it from a bank account. The government uses that money to pay back the central bank. And there, the money is gone. It doesn't come back to the banks. So the banks have less spare cash. For a long time, nobody notices. There's plenty of it." |
| 2 | S22, line 127. Old: "But careful: the run-off wasn't the only reason. You remember scenario eleven. People also expected fewer cuts later on, and they wanted a bigger extra for other reasons too." | Check 3. "The run-off wasn't the only reason" states that run-off was one reason. The cited St. Louis Fed post does not mention run-off, and it covers only Sept 2024 to Jan 2025, not Nov 2025. | FIX | New: "But careful: nobody can say how much of that came from the run-off, if anything. You remember scenario eleven. In the first months after that cut, people expected fewer cuts later on, and they wanted a bigger extra. There can be many reasons for that." |
| 3 | S20, line 65. Old: "And the news reports explained that with inflation and with the coming rate rises. Hardly anyone could say which part came from the pile." | "The news reports" is one report (CNBC, 1 June 2022), and "hardly anyone could say" has no source. CNBC: +7.5 bp to 2.919%, inflation and rate hikes named; run-off not mentioned. | FIX | New: "One news report that day named inflation and the coming rate rises as the reasons. It didn't even mention the pile." |
| 4 | Close, line 197. Old: "At the long end, it can only be one buyer among many, even if it's a very big one." | "It can only be one buyer among many" is false as a general rule. The Bank of Japan introduced yield curve control on 21 Sep 2016, to control short and long rates through market operations: https://www.boj.or.jp/en/mopo/outline/ref_qqe.htm (fetched; add to notes). The ten-year target near zero and the end in March 2024 are background knowledge, not on that page. | FIX | New: "At the long end, it's usually one buyer among many, even if it's a very big one." |
| 5 | Intro, line 17. Old: "Now, one new thing. Until today, the central bank had only one lever: the one-night rate. But it has a second one. It can buy bonds, long ones, and keep them." | Contradicts RM-2 (scenario 9: "the central bank has two tools, its rate and its words") and RM-3 (scenario 17 already introduced bond buying as "a second tool"). | FIX | New: "Now, today's topic. In our stories so far, the central bank moved the one-night rate, and it talked. But it has a second lever, and you met it briefly yesterday. It can buy bonds, long ones, and keep them." |
| 6 | S21 story B, line 93. Old: "And people do believe the central bank. They think:" | Nothing in story B is news, so by the series' own rule (scenarios 2 and 8) the road should not move. The belief must be new that day. | FIX | New: "But something else is new. Its words are so firm that people now really believe the central bank. They think:" |
| 7 | S21, line 105. Old: "As long as the government pays, the hundred comes back." | Inflation is at four in this story. "Only a number on paper ... the hundred comes back" drops the warning RM-3 gave the day before (what will the hundred buy?). | FIX | New: "As long as the government pays, the hundred comes back. How much it will buy by then is another question." |
| 8 | S22, line 123. Old: "Then only the extra is left, and it pushes up. In that case, the ten-year rate would even rise a little, during a time of cuts." | Overclaim, and at odds with S20: if everything was expected, most of the run-off is in the price too. So "could", not "would". | FIX | New: "Then only the extra is left. And if that still grows, the ten-year rate can even rise a little, during a time of cuts." |
| 9 | S22, line 121. Old: "Your bond rises to between one hundred and one and one hundred and two." | Price at 3.8% is 101.64. The spoken range "between one hundred and one and one hundred and two" is very hard to hear correctly. | FIX | New: "Your bond rises a little, to almost one hundred and two." |
| 10 | S23, line 151. Old: "It happened in America on the sixteenth and seventeenth of September, twenty nineteen. The price for one night jumped to more than five percent." | Dates blur: SOFR was 2.43% on the 16th; the jump above 5% and the 9:30 repo operation were both on the 17th (Fed note). "That same morning" has no clear day. | FIX | New: "It happened in America on the sixteenth and seventeenth of September, twenty nineteen. On the second day, the price for one night jumped to more than five percent." |
| 11 | S24, line 177. Old: "In a real panic, they run to cash, and then a central bank has to be the buyer." | "Then a central bank has to be the buyer" is a policy opinion stated as a rule, from one case. | FIX | New: "In a real panic, they run to cash. Then even safe bonds can fall, until a big buyer steps in." |
| 12 | Bond prices 95, 101, 104, 98, 106 | Recomputed (4% yearly coupon, 10 years): 4.6% 95.28; 3.9% 100.82; 3.5% 104.16; 4.25% 98.00; 3.25% 106.32 | PASS | |
| 13 | Road and extra sums | 1.5+1=2.5; 1.5+0.5=2; 3.4+1.2=4.6; 2.7+1.2=3.9; 2.6+1.2=3.8 | PASS | |
| 14 | March 2009 | CNN fetched: 3.01% to 2.499%, largest one-day drop since 20 Oct 1987. Fed release fetched: up to 300 bn of longer-term Treasuries, up to 750 bn more mortgage-backed securities | PASS | |
| 15 | Run-off dates 2022 and 2025 | Fed page fetched: 26 Jan 2022, 4 May 2022, June 2022, ended from 1 Dec 2025 | PASS | |
| 16 | Sept 2024 to Nov 2025 | US10Y 4.02 on 28 Nov 2025 (macro.csv). 3.65% and the five cuts (1.5 points) match the notes and ep 126; not re-fetched | PASS | |
| 17 | Sept 2019 | Fed note fetched: above 5% on the 17th, range top 2.25%, reserves lowest since 2012, tax and 54 bn settlement on the 16th. Ten-year 1.899, 1.843, 1.7996% (Reuters, fetched) | PASS | |
| 18 | March 2020 | New York Fed fetched: 0.55% on 9 March, 1.20% on 18 March, 0.67% on 27 March; at least 500 bn on 15 March; "in the amounts needed" on 23 March | PASS | |
| 19 | Mechanisms: buying shrinks the extra; run-off; dash for cash as the exception to scenario 4 | Sound and consistent with eps 104, 105, 107, 121, 126, 131, apart from the FIX rows. Size of the buying effect is fairly called disputed | PASS | |
| 20 | Rules, teaser, voice | Teaser matches PLAN RM-5; no advice; closing line present; no named statistics; no unpronounceable words found | PASS | |

LEDGER.md: row 561 (scarce overnight cash) is FULL only once fix 1 is in; the other rows hold.

Check 6 table: no questions in this episode, so nothing to grade.

## Suggested cuts (optional, no step is lost)
| Where | Cut | Words in the passage | Why |
|---|---|---|---|
| S20, line 59 | "That's the whole story of run-off. A bond is paid back. The central bank doesn't buy a new one. Somebody else has to." | 23 | Third telling within a minute, and again in the "So in short". |
| S21, line 97 | "Do you see it? The same central bank, the same two decisions, on the same day. In story A, your bond loses. In story B, it even gains a little." | 30 | Both results were just given; the "three hands" paragraph does the job. |
| S21, line 79 | "The one-night rate goes up at once. The central bank sets it, so there's no question." | 16 | Said in scenarios 2, 7 and 8. |
| S22, line 115 | "Making the pile smaller is more like tidying up after a big party. You can go on tidying in the background, while you're already doing something else." | 27 | Replace with: "Making the pile smaller is a slow job in the background." The party picture competes with the brake here and with the street party in S23. |
| S23, line 145 | "If there's a trade fair in town, a room for one night may cost three times as much. But nobody pays more for a ten-year lease because of it. Everybody knows that the fair will be over on Friday." | 39 | Replace with: "During a trade fair, one night may cost three times as much. But nobody pays more for a ten-year lease because of it." |
| S24, line 165 | "That's not the old house, and not the share in a small company." | 13 | Colour only. |
| S24, line 167 | "And that's happening while the central bank is cutting its one-night rate as fast as it can. / You see, lever one doesn't help here. The problem isn't the price of money for one night. The problem is that nobody is buying the bonds." | 43 | Replace with: "The central bank is cutting its one-night rate as fast as it can. But lever one doesn't help here. The problem is that there are too few buyers for the bonds." (Also corrects "nobody is buying" against "too few buyers" two paragraphs earlier.) |

Passages total 191 words, about 125 net of the replacements. The fixes add 74 back, so expect roughly 2,950 words. Going much lower would cost a step or a real case.

## Not proven (changes nothing)
- S19: buying may also lower the road, by signalling low rates for longer (the signalling view). The script credits only the extra. Fair for this level.
- S20: real run-off had monthly caps, so part of the repaid money was still reinvested. The one-bond story is a fair simplification.
- S24: the 500 billion promise came on 15 March, and the ten-year rate still peaked on the 18th. "The central bank had cut its rate" is correct, but one could add "That wasn't enough at first."
- S21: "So in short" names only belief, while the text names three forces. Acceptable as a short version.
- QE and QT, the names taught in eps 105 and 107, are never linked to "buying" and "run-off". Deliberate per notes; a listener may wonder if they are the same thing.

## Round 2 (1 Jan 2027)
**Result: FIX (2 lines).** All 11 fixes are applied (3 with a shorter ending, which is fine). The cuts lose no step. The new Q E / Q T sentence matches eps 105 and 107 (23 Dec). "You met it briefly yesterday" matches ep 131 (31 Dec), and scenario eleven matches ep 126. Prices, sums and dates still hold. LEDGER row 561 may now stay FULL.

| # | Line | Problem | Exact fix |
|---|---|---|---|
| R2-1 | S21, story B | "Its words" comes before "the central bank" is named; the last noun is "the rise". | OLD: "But something else is new. Its words are so firm that people now really believe the central bank." NEW: "But something else is new. This time, the central bank's words are so firm that people really believe it." |
| R2-2 | S23, real case | "That same morning" now follows "in those two days" and "the tax day" (the 16th), so it points to the wrong day. The operation was on the 17th. | OLD: "The central bank stepped in that same morning." NEW: "On the morning of the second day, the central bank stepped in." |

Optional, not blocking: in the last sentence, "it's usually one buyer" follows "The one-night rate" as subject; "the central bank is usually one buyer among many" would be clearer.
