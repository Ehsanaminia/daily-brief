# CRITIC_REPORT: ep 115 (Myth vs Math weekly report, slot B, Fri 25 Dec 2026)

**VERDICT: FAIL** (3 FAIL, 4 FIX). Critic: fresh agent, 24 Dec 2026. mythvsmath main c83ca09 plus the unmerged `origin/claude/*` branches (fetched 24 Dec); Instagram CSV of 20 Dec recomputed.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "Both scripts were approved, and on Sunday both were still waiting for the last steps before posting. I can't see from the files whether they went out. For today, no video was planned." | Main's digest says so, but newer side files do not. #040 "three down months" is a news video for Fri 25 Dec 18:00: approved 20 Dec, ending and upload text final 24 Dec (branch project-thread-woweip, af756fe). #032 was marked in Buffer on 20 Dec (zrsv91, 4e76e54); another file says "POSTED 20 Dec" (b076ic, f02388a), so scheduled is the safe wording. | **FAIL** | OLD: the three sentences quoted left. NEW: "Both scripts were approved. The side files, newer work that isn't in the main files yet, say the Bitcoin video was finished and scheduled on Sunday. For the forecasts video, I can't see whether it went out. And for today, there's a news video, although the calendar file doesn't show it: do three down months in a row mean a crash is coming? It's approved and finished. The posting itself is done by a human." |
| 2 | "But it's not in the calendar file yet. For Wednesday the thirtieth and Friday the first of January, the calendar is empty. Two drafts are waiting for a yes: ..." | (a) Wed 30 Dec is taken: #035 "Last year's winner wins again", approved 21 Dec (branch hfx5sn). (b) Drafts: main also holds `draft-small-start`, "You need a lot of money to start investing", status DRAFT. That is the ranking's number two topic. (`draft-inflation-stocks` became #026; `draft-party-vs-stocks` is parked.) | **FAIL** | OLD: from "But it's not in the calendar file yet." to "... invest it all at once?\"" NEW: "For Wednesday the thirtieth, there's another one: does last year's winner win again? Neither is in the calendar file yet. For Friday the first of January, I found nothing. And at least three drafts are waiting for a yes: \"stocks always go up in the long run\", \"is it better to spread your money out, or to invest it all at once?\", and \"you need a lot of money to start investing\"." |
| 3 | Idea one: "One of the two waiting drafts has a similar shape ... it could fill the empty slot on Wednesday the thirtieth." | Slot is not empty (item 2). Also hides evidence against the idea: this topic ranks 13th of 15 with a median of 3,423 views (TRENDS-2026-12-21). | **FAIL** | OLD: "One of the two waiting drafts has a similar shape:" NEW: "One of the waiting drafts has a similar shape:". OLD: "If it gets its yes, it could fill the empty slot on Wednesday the thirtieth." NEW: "To be fair, the topic ranking puts it near the bottom, so the topic alone won't bring viewers. That makes it a good test of the recipe. If it gets its yes, it could go out on Monday the fourth of January." |
| 4 | "Put the approved recession video into the calendar. Otherwise the calendar says \"nothing planned\" on a day when something is ready." | Three approved videos are missing from calendar.csv: #040, #039, #035. | **FIX** | NEW: "Put the three approved videos into the calendar: today's, Monday's and Wednesday's. Otherwise the calendar says \"nothing planned\" on days when something is ready." |
| 5 | "Core leaves out the items that jump around, so that you can see the quiet trend underneath." | Ep 100 line 41 and TAUGHT 492: core leaves out food and energy, a fixed list chosen in advance, not whatever jumped. Dropping the winner afterwards is only similar. | **FIX** | NEW: "Core leaves out food and energy, because their prices jump around a lot. So you see the quieter trend underneath." And OLD: "Do the same here." NEW: "Let's borrow that idea here. It's not exactly the same: core always leaves out the same things, and we pick the one that jumped." |
| 6 | Q1 cue: "headline counts everything, core leaves out what jumps." | Same error, in a quiz cue. | **FIX** | NEW: "A cue: headline counts everything, core leaves out the prices that jump around most, food and energy." |
| 7 | "In thirty days, about two thousand three hundred people saw a reel, and there were twenty-six visits to the profile." | Numbers right (2,258; 26), but three numbers in one sentence (check 7). | **FIX** | NEW: "In the last thirty days, about two thousand three hundred people saw a reel. The profile got twenty-six visits." |

notes.md: correct the rows "calendar", "recession video" and "two drafts waiting" with the sources in items 1 to 3.

## Checked and PASS
- YouTube: 31 vs 28 videos; 2,003 vs 1,861 (+142), before that +87; 4 subscribers; 14, 100, 13 views; next best December video 43; Fed video 41 and 41.
- Instagram: 31 reels, sum 9,019; 689; 711 (only unpaid reel above it; 18 Nov); others 102 to 159; 25 old reels 7,652 to 7,683 (+31); followers 53 vs 50; 2,929 views, 95.5%, 26 visits, 2,258 viewers (1 in 87).
- Six new reels 1,336; without the winner 647, or 129 each; winner 52%; average 223.
- Ranking: 1,848,395 vs 788,226 (six days earlier); second 292,527; at most ten videos. Nasdaq -78% and HALF TRUE (#030). Recession script approved 20 Dec.
- Causes: why the winner worked is labelled "a guess"; the ranking jump says "probably not". Ideas have a test and a measure.
- Continuity with ep 082: "judge it next week" is followed up. Ideas two and three are new. No private data, no advice, closing line present. Teaser matches STATUS.md (116 = Replay 2).

## Check 6: questions
| Question | Concepts needed | TAUGHT.md grade and episode | Result |
|---|---|---|---|
| Q1 | headline vs core; mean pulled by one value | 492 FULL ep 100; mean 114 FULL ep 011, shown in part two | PASS after item 6 |
| Q2 | more workers vs productivity | 484, 487 FULL ep 099, with cue | PASS |
| Part two | first print is a draft | 467 FULL ep 095 | PASS |

No chain of more than two links.

## Not proven (change nothing)
- "Two replies are still waiting": comments.csv says "reply-drafted"; they may have been sent without a mark.
- #028 is marked "maybe" paid, so a few of the 30-day Instagram views could be from an advert.

## Round 2 (24 Dec 2026): PASS
All 7 items fixed. #032 in Buffer 20 Dec for Mon 21 Dec (zrsv91, 4e76e54); #040 approved 20 Dec, news slot Fri 25 Dec, upload text final 24 Dec (woweip, af756fe); #035 approved 21 Dec for Wed 30 Dec (hfx5sn, 6eadc0f). Nothing found for Fri 1 Jan. "Three approved videos" agrees with the plan; core matches ep 100; number rule and notes.md rows fine.
Not proven (changes nothing): ideas/YEAR-END-2026.md pencils an unchecked idea ("As January goes, so goes the year") for Mon 4 Jan. Our line says only "could go out", so it stands.
