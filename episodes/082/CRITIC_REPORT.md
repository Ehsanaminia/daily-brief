# CRITIC_REPORT: ep 082 (Myth vs Math weekly report, slot B, Fri 18 Dec 2026)

**VERDICT: FIX** (6 FIX, 0 FAIL, 5 NOTE)

Critic: fresh agent, 17 Dec 2026. Read only `script.txt`, `notes.md`, CRITIC.md, TAUGHT.md and earlier scripts (for repeats). Channel data checked against `/home/user/mythvsmath` main at 2b8c144 (after `git fetch`, origin/main = 2b8c144) and against the newer `origin/claude/*` branches (fetched 17 Dec). Numbers recomputed from `ideas/PERFORMANCE-2026-12-14.md`, `ideas/PERFORMANCE-2026-12-06.md`, `ideas/TRENDS-2026-12-15.md`, `ideas/TRENDS-2026-12-07.md`, `tracker/*.csv`, `tracker/digest.md`, `TRACKER.md`. No market prices are spoken, so prices.csv is not used.

## 1. Claim table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "So any Instagram claim today is about ten days old." | Last IG snapshot `tracker/followers.csv` row `2026-12-06,instagram,50`. Episode date Fri 18 Dec: 18 - 6 = **12 days**, not about ten. | **FIX** | "So any Instagram claim today is almost two weeks old." |
| 2 | "After that, the calendar had no video for Wednesday the sixteenth, today, or for next Monday, Wednesday and Friday." | (a) Heard aloud, "Wednesday the sixteenth, today" sounds as if today is Wednesday; "today" means Fri 18 Dec. (b) Correct for main as of the 14 Dec check (digest.md: 5 "No video planned" lines, 16/18/21/23/25 Dec), but stale by broadcast: on `origin/claude/project-thread-9pjf2t`, `videos/038-dow-points/SCENARIO.md` (commit 620aa59, 17 Dec) is a news video for **Fri 18 Dec 18:00**, "STATUS: APPROVED (… 17 Dec 2026)". Also drafts waiting for approval: #039 recession crash for Mon 28 Dec (`origin/claude/project-thread-n4jzu0`, 652767e) and #035 last year's winner for Wed 30 Dec (`origin/claude/project-thread-hfx5sn`, eaf5cf4). Telling a public feed "no video today" when one was approved yesterday for today misleads, even with "as of". | **FIX** | "After that, the calendar file had no video for Wednesday the sixteenth, for today, Friday, or for next Monday, Wednesday and Friday. That was Monday's picture. Since then, a news video on the Dow's big fall was approved for today, and two more drafts, for the twenty-eighth and the thirtieth, wait for approval. None of them is in the calendar file yet." |
| 3 | "One small housekeeping point. The Fed video is on YouTube, but it is not in the channel's own calendar file. So the tracker should add it. Otherwise next month nobody knows where it came from or how it was checked." | (a) Incomplete: `tracker/calendar.csv` (main) also has **no row for the six-up-days video** (#036, published 4 Dec, in PERFORMANCE-2026-12-14). Rows end at 024-027, 029. (b) Overstated: the Fed video's script, sources, analysis and critic do exist, as `videos/037-fed-rate-hike/` (SCENARIO "STATUS: APPROVED (Ehsan, 11 Dec 2026 …)", CRITIC_REPORT, SOURCES; commits e81e54d, 31baf6e, 930a88e) on side branches, just not merged into main. So "nobody knows how it was checked" is wrong. (c) Also stale: stages of #024-#027 still say "rendered" though all four are live on YouTube. | **FIX** | "One small housekeeping point. Two news videos, the six-up-days video and the Fed video, are on YouTube, but they are missing from the channel's own calendar file. Their scripts, sources and checks exist, but only in side work that was never merged into the main files. So the tracker should add both and merge their folders. Otherwise next month it is hard to see where they came from and how they were checked." |
| 4 | "Social apps have a version of this. They show what keeps people watching. That is why the number one topic is day trading, with titles like "best strategy to make money in trading". Big views there do not mean the claim is true. They mean the platform rewards it." | Unsourced single cause ("That is why"). The ranking (`TRENDS-2026-12-15.md` header) is the median views of the top 10 **search** matches, which reflects viewer demand plus recommendation; the files give no evidence that the platform specifically rewards day-trading claims. YouTube's own page says recommendations use signals such as watch time and satisfaction surveys (https://support.google.com/youtube/answer/16089387), which supports "show what keeps people watching", not "That is why". CRITIC check 3/9: no single invented cause. | **FIX** | "Social apps have a version of this. YouTube says its recommendations lean on signals like watch time, so it tends to show what keeps people watching. That helps explain how videos titled "best strategy to make money in trading" reach a million views. Big views there do not mean the claim is true. They mean people watch it." |
| 5 | "Attention works alike: the platform pays creators in reach for the content that keeps people watching." | Same evidence; "works alike" is ungrammatical-sounding for TTS ("works the same way"). Reach is not literally payment; keep as analogy. | **FIX** | "Attention works in a similar way: the platform gives more reach to content that keeps people watching." |
| 6 | Idea one: "Pick the next six topics now … The goal: every slot until mid-January has a finished, approved video by the Friday before." | Internal mismatch. Mon/Wed slots from 21 Dec to mid-January (21, 23, 28, 30 Dec; 4, 6, 11, 13 Jan) are **eight**, more with Friday news slots, so six topics cannot fill "every slot until mid-January". Also the year-end priority list already assigns topics to these slots (`ideas/YEAR-END-2026.md`, "Priority list (27 Nov)") and two of them are already drafted (#035, #039, see item 2), so "pick … now" should build on that. | **FIX** | "Pick the topics for every Monday and Wednesday slot until mid-January now, about eight, starting from the year-end list and the ranking's top topics where the data is strong. Two of them are already drafted. Start the two-source check on the rest this weekend." (keep the following sentences; the goal line can stay) |

### Checked and PASS
| Claim | Source | Result |
|---|---|---|
| 28 videos, three more | PERFORMANCE 12-14 header 28; 12-06 header 25 | PASS |
| about 1,860 views, up about 90 | 1,861 vs 1,774 = +87 | PASS |
| subscribers still four | both headers: 4 | PASS |
| inflation and Christmas videos about 20 each | 21, 21 | PASS |
| Fed video about 40 views in under three days; about 16 a day | 41 views, 15.8/day, published 11 Dec, check 14 Dec 07:19 UTC (6c294ae) | PASS |
| S&P vs world about 490, four more | 489 vs 485 | PASS |
| six-up-days about 18/day last week, +1 view, rate under five | 42 / 18.4 (12-06); 43 / 4.5 (12-14) | PASS |
| IG last snapshot 6 Dec, 50 followers; IG far ahead | followers.csv; ep 054 line 17 (21 of 22, about 3.5x) | PASS |
| Buffer key lacks statistics permission | PERFORMANCE-12-14 footer: "Insufficient scope. Required: insights:read" | PASS |
| no new comments; two replies drafted | digest.md "New comments: None"; comments.csv two `reply-drafted` rows | PASS |
| ageing-society video planned 14 Dec, waiting for check and Buffer | calendar.csv 029 rendered; digest "watch the render and schedule it in Buffer" | PASS |
| DCA draft: two wording points fixed, mostly myth, waits approval | `videos/draft-dca-vs-lump-sum/CRITIC_REPORT.md` line 56; SCENARIO "STATUS: DRAFT (waiting for Ehsan's approval)" | PASS |
| ranking 15 Dec: day trading ~790k from ~920k; 2nd "need a lot of money" ~420k; fund managers 3rd, almost same; DCA ~2,400 | TRENDS-12-15: 788,226; 420,298; 419,961; 2,402 (rank 16). TRENDS-12-07: 919,773; fund managers 2nd 398,322 | PASS |
| each score rests on ten videos | TRENDS header "(up to) 10 most-viewed" | PASS |
| example title | TRENDS-12-15 rank 1 "Best Strategy To Make Money In Trading" | PASS |
| "as January goes" in ideas file for early January | YEAR-END-2026.md idea 6, Mon 4 Jan | PASS |
| Taiwan day traders, Barber and co-authors, most lost money | Barber, Lee, Liu, Odean, "The cross-section of speculator skill: Evidence from day trading", J. Financial Markets 18 (2014) 1-24, Taiwan 1992-2006: "the vast majority of day traders lose money"; under 1% predictably profitable net of fees (https://faculty.haas.berkeley.edu/odean/papers/day%20traders/The%20Cross-Section%20of%20Speculator%20Skill.pdf). Spoken wording is a fair, non-overstated summary. | PASS |
| Free tools: Buffer statistics permission | Buffer's help page lists Analytics/Insights and API access (1 key) on the Free plan (https://support.buffer.com/articles/buffer-pricing-and-features-6pJrOPuzIt, stored copy 27 Oct 2026). Idea three needs no paid tool. | PASS |
| No implication Claude posts | Ideas speak of checks, approval, a weekly screenshot; nothing says an AI posts or uploads. | PASS |
| Privacy | No names, no account IDs, viewers paraphrased without handles; approval described as "a human approves it". | PASS |
| Formulas / numbers per sentence | No formula; max two numbers per sentence (see NOTE 3). Ends "Educational, not financial advice." No buy/sell advice. | PASS |
| Teaser | ep 083 meta: "On the Desk 7: prime brokers and the Lehman lesson", 2026-12-18 slot C | PASS |

## 2. Questions vs teaching (check 6)
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Q1: early views "too early" via market orders | market order; last price on screen is not the price you get | row 396 FULL, ep 077 line 19 (SEC). Ep 077 is five episodes back, but the concept is re-explained in this episode, Part two ("a market order trades at whatever the book offers when it arrives, not at the last price you saw"), so recall is covered. | PASS |
| Q1 model answer: compare at the same age | same-age comparison / fair benchmark | taught in this episode Part two ("Judge it next week, at the same age as the others"); ep 010 benchmark FULL per notes | PASS |
| Q2: limit order guarantee, hidden cost, channel version | limit order guarantees price not execution; hidden cost = trade that never happens | row 397 FULL, ep 077; re-explained in Part two ("A limit order guarantees the price, not the trade…") | PASS |
| PFOF links in Part two (not quizzed) | PFOF conflict, why market makers pay | rows 406-407 FULL, ep 078 | PASS |
Repeat check: question wording ("guarantees one thing", "This topic is a hit", "too early") not used as a question in any earlier script (grep of episodes/*/script.txt). Ledger: no new concepts; consistent with the script.

## 3. NOTES (optional)
1. "That is the strongest start since early December." True only if "since" includes the six-up-days video (4 Dec), which started faster (18.4/day at about 2.3 days vs 15.8 at 2.6). Clearer: "That is the strongest start since the six-up-days video on the fourth of December."
2. "Payment for order flow is how many of them earned money in the United States." Fair per TAUGHT row 408, but "is how" sounds like the only source. Suggest: "Payment for order flow is one of the main ways many of them earn money in the United States."
3. "The day-trading score fell from about nine hundred and twenty thousand to about seven hundred and ninety thousand in one week." Two big numbers plus "one week": within the rule, but heavy for the ear. Optional: "The day-trading score fell by about a seventh in one week, to about seven hundred and ninety thousand."
4. Part two calls early views "a first quote, not a final price", while Q1's answer compares them with "the last price on the screen". Both metaphors work, but mixing "quote" and "last price" may blur ep 077's distinction. Optional: use "the last price on the screen" in Part two too.
5. Public feed: the detail that the Buffer access key lacks a permission is harmless (no key shown), but keep it at that level; never read out key names or scopes.

## 4. "As of" check (task EXTRA)
All channel numbers are tied to "as of that Monday" (14 Dec) or dated (6 Dec IG, 15 Dec ranking). Missing or stale "as of": item 2 (the plan, now outdated by the 17 Dec approval) and item 1 (age of IG data). "Five open days in two weeks" in Part two is dated "as of Monday"; with fix 2 applied, add "then" if desired: "as of Monday, there were five open days in two weeks."

## 5. Strongest counter-view (check 4)
Creators and platform researchers would argue that high-view finance Shorts win on hook and format, not on being false, and the channel's own data (#037 fast start) shows timely news hooks work for honest content too. With fix 4 the script no longer claims the platform rewards false claims, so it is fair to that view.

## 6. Not proven (listed, change nothing)
- Whether #029 (ageing society) actually went live on 14 Dec: no newer YouTube check exists in the repo; the script correctly reports only Monday's state.
- Whether Buffer's Free-plan API key can be granted `insights:read`: the help page lists analytics and API on Free, but does not name scopes.

## Round 2

**VERDICT: FIX** (2 FIX, 0 FAIL). Critic: fresh agent, 17 Dec 2026. Re-checked only the lines changed in "Round 1 fixes". mythvsmath fetched again: origin/main still 2b8c144; side branches 9pjf2t (620aa59), n4jzu0 (8a2ae49), hfx5sn (594e019), bold-dirac-3ppyo4, eg7io9, 139p16.

### Round 1 items
| R1 # | Now in script | Check | Result |
|---|---|---|---|
| 1 | line 15 "almost two weeks old" | followers.csv last IG row 6 Dec; 18 - 6 = 12 days | PASS |
| 2 | line 19 plan update | #038 SCENARIO "STATUS: APPROVED (Ehsan, 17 Dec 2026 08:52 Berlin)", slot "Fri 18 Dec 2026, 18:00"; #039 "DRAFT … waiting for Ehsan's approval", Mon 28 Dec; #035 "DRAFT … Waiting for Ehsan's approval", Wed 30 Dec; none in main tracker/calendar.csv (last row 029). Facts right, but one sentence carries too many numbers, see FIX R2-1 | FIX |
| 3 | line 11 housekeeping; line 47 idea three | calendar.csv (main) has no 036 or 037 row; `videos/036-winning-streak/` (SCENARIO, SOURCES, CRITIC_REPORT, eg7io9) and `videos/037-fed-rate-hike/` (same, 139p16) exist only on side branches; main has no videos/035-039 folders | PASS |
| 4 | line 31 | YouTube recommendation signals (support page 16089387) cited in notes; "That helps explain how … reach big audiences" is no longer a single invented cause; "They mean people watch it" | PASS |
| 5 | line 33 "Attention works in a similar way: the platform gives more reach…" | grammar fine for TTS | PASS |
| 6 | line 43 idea one | Mon/Wed slots 21, 23, 28, 30 Dec; 4, 6, 11, 13 Jan = 8. "about eight" right. But "Two of them are already drafted" is wrong/ambiguous, see FIX R2-2 | FIX |
| NOTEs | line 9 "since the six-up-days video on the fourth of December"; line 45 "one of the main ways"; line 35 "about a seventh" (1 - 788,226/919,773 = 14.3%, a seventh = 14.3%); line 27 "last price on the screen" | all correct | PASS |

### Remaining items
| # | Exact line | Evidence | Result | Exact replacement |
|---|---|---|---|---|
| R2-1 | Line 19: "As of the channel files on Thursday the seventeenth, a news video on the Dow's big fall was approved for today at six in the evening, and two more drafts, for the twenty-eighth and the thirtieth, wait for approval." | Five numbers in one sentence (seventeenth, six, two, twenty-eighth, thirtieth). CRITIC check 7: more than two numbers in a sentence = FAIL-level rule; the wording came from the round-1 critic, but the rule still applies. Facts are right (see table above). | FIX | "As of the channel files on Thursday the seventeenth, a news video on the Dow's big fall was approved for today, at six in the evening. More drafts wait for approval, for the twenty-eighth and the thirtieth." |
| R2-2 | Line 43: "The year-end list already has candidates, for example "as January goes, so goes the year" for early January. Two of them are already drafted." | "them" reads as the year-end list's candidates. Only #035 (last year's winner) is on `ideas/YEAR-END-2026.md`; #039 (recession crash, 28 Dec) is not on that list (its news hook is the November jobs report). Also the script itself (line 19) says the spreading-money-out draft is ready and it has no slot ("Folder is unnumbered; Ehsan assigns the number after approval"), so there are three drafts that can fill these slots, not two. | FIX | "Two of those slots already have drafts, and the draft on spreading money out can fill a third." (move this sentence directly after "…where the data is strong.", before "The year-end list already has candidates…", so "those slots" clearly means the Monday and Wednesday slots) |

### NOTE (optional, changes nothing)
- Line 19 "a news video on the Dow's big fall": the #038 verdict is that the drop was big in points but an ordinary bad day in percent (−3.13%). "big fall" is fair, but "a news video on the Dow's fall of the tenth" would match the video's own message better.

### New problems introduced
None besides R2-1 and R2-2. Ending still "Educational, not financial advice." No spoken formula; all other changed sentences have at most two numbers; no buy/sell advice; no personal data; no claim that an AI posts (line 19 says a human posts through Buffer).
