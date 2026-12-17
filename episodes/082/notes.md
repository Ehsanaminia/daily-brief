# Ep 082 notes: Myth vs Math weekly report (Fri 18 Dec 2026, slot B)

Source repo: Ehsanaminia/mythvsmath, main at 2b8c144 (15 Dec 2026 00:09 UTC). Newest channel check = commit 6c294ae "Channel analytics 2026-12-14" (14 Dec 07:19 UTC), file ideas/PERFORMANCE-2026-12-14.md; TRACKER.md and tracker/digest.md (same run). Previous check: ideas/PERFORMANCE-2026-12-06.md (d42598f). Everything "as of Mon 14 Dec" unless stated.

Length: about 1,610 spoken words (target 1,700-1,900). Shorter on purpose: no new Instagram data and no new comments this week, so there is less to report; padding would add nothing (ep 054 was 1,579).

## Numbers (spoken -> source)
| Spoken | Exact | Source |
|---|---|---|
| 28 videos, three more | 28 vs 25 | PERFORMANCE-2026-12-14 vs -12-06 header |
| about 1,860 views, up about 90 | 1,861 vs 1,774 (+87) | same |
| subscribers still four | 4 / 4 | same |
| inflation and Christmas videos about 20 views each | 21 and 21 | PERFORMANCE-2026-12-14 (published 7 Dec, 9 Dec) |
| Fed video about 40 views in under three days; about 16 a day | 41 views, 15.8/day, published 11 Dec (=2.6 days at the 14 Dec 07:19 UTC check) | same |
| Fed video not in calendar | tracker/calendar.csv and TRACKER.md calendar have no row dated 11 Dec | calendar.csv |
| S&P vs world portfolio about 490, four more | 489 vs 485 | both PERFORMANCE files |
| six-up-days: about 18 a day last week, one more view this week, rate under five | 18.4/day and 42 views (6 Dec); 43 views, 4.5/day (14 Dec) | both files |
| Instagram last snapshot 6 Dec, 50 followers | 2026-12-06,instagram,50 | tracker/followers.csv; ep 054 (21 of 22 videos more views on Instagram) |
| Buffer stats missing, permission for statistics | "Insufficient scope. Required: insights:read" | PERFORMANCE-2026-12-14 footer; digest.md |
| no new comments; two replies drafted | comments.csv statuses reply-drafted (ageing society, Instagram SD comment); digest "New comments: None" | tracker/comments.csv, digest.md |
| ageing-society video planned Mon 14 Dec, waiting for check and Buffer | #029, 2026-12-14, stage rendered | calendar.csv; TRACKER "Needs you" |
| DCA draft: two wording points fixed, verdict mostly myth, waits for approval | "2 FIX fixed, 0 FAIL. Verdict kept: Mostly myth"; SCENARIO "STATUS: DRAFT (waiting for Ehsan's approval)" | videos/draft-dca-vs-lump-sum/CRITIC_REPORT.md, SCENARIO.md (commit effb407, 14 Dec) |
| no video Wed 16, Fri 18, Mon 21, Wed 23, Fri 25 Dec (five open days in two weeks) | 5 "No video planned" lines | TRACKER.md / digest.md (as of 14 Dec) |
| ranking 15 Dec: day trading about 790,000, down from about 920,000 | 788,226 vs 919,773 | ideas/TRENDS-2026-12-15.md vs TRENDS-2026-12-07.md |
| second "need a lot of money to start" about 420,000 | 420,298 | TRENDS-2026-12-15 |
| fund-manager myth third, almost the same | 419,961 (was 2nd, 398,322) | both TRENDS files |
| DCA topic about 2,400 | 2,402 (rank 16) | TRENDS-2026-12-15 |
| each score rests on ten videos | "median views of the (up to) 10 most-viewed" | TRENDS header |
| example title "best strategy to make money in trading" | top example for rank 1 | TRENDS-2026-12-15 |
| "as January goes" idea for early January | idea 6, Mon 4 Jan | ideas/YEAR-END-2026.md |

## Claims from earlier lessons (spoken as links, not new teaching)
- Market order guarantees the trade, not the price; last price on screen is not necessarily the price you get (SEC): ep 077, TAUGHT row 396 FULL.
- Limit order guarantees the price, not the trade; hidden cost = the trade that never happens: ep 077, row 397 FULL.
- PFOF conflict (broker may route to who pays most) and why market makers pay (small retail orders are less likely informed, easy to trade against): ep 078, rows 406-407 FULL.
- PFOF helped fund zero commissions in the US: ep 078 script line 47, row 408 FULL.
- Small samples swing: eps 015/025 (sampling), also used in ep 054.

## Outside fact
- Day traders in Taiwan: Barber, Lee, Liu and Odean, "Do Individual Day Traders Make Money? Evidence from Taiwan" (working paper 2004, later versions; also "The cross-section of speculator skill", 2014): the large majority of day traders lose money; under 1% are predictably profitable net of fees. Spoken only as "most of them lost money". The mythvsmath ranking itself names "Barber et al. studies on day traders" as the data source for rank 1.

## Questions: concepts needed and TAUGHT grades
- Q1: market order / last price is not the price you get (row 396, FULL, ep 077, within last 4 episodes: yes, ep 077 = 17 Dec); comparing at the same age (benchmark chosen in advance, ep 010 FULL; re-explained in Part two).
- Q2: limit order guarantee and hidden cost (row 397, FULL, ep 077).
- Fed video: the Fed rate rise itself was reported in ep 054 (Fed raised rates that week); no new market claim here.

## Privacy
No personal data. Approval rule described as the channel's process only. No suggestion to post on anyone's behalf.

## Teaser
Next episode = 083 OD-07 Prime brokers (Lehman Brothers International (Europe) 2008), per STATUS.md "Next episodes".

## Round 1 fixes (18 Dec, after CRITIC_REPORT.md)
- FIX 1: Instagram data age "almost two weeks" (last snapshot 6 Dec, tracker/followers.csv).
- FIX 2: plan update as of the 17 Dec channel files: #038 Dow points news video APPROVED by Ehsan 17 Dec for Fri 18 Dec 18:00 (mythvsmath origin/claude/project-thread-9pjf2t, commit 620aa59, videos/038-dow-points/SCENARIO.md); drafts waiting approval: #039 recession crash for 28 Dec (652767e), #035 last year's winner for 30 Dec (eaf5cf4). None in tracker/calendar.csv on main (2b8c144). Said on air that a human posts via Buffer.
- FIX 3: calendar.csv (main) lacks both the six-up-days video and the Fed video (#037; files on side branches, e.g. e81e54d). Rows 024-027 still say "rendered" (not read on air).
- FIX 4/5: "That is why ... platform rewards it" softened; YouTube recommendation signals source: https://support.google.com/youtube/answer/16089387. Analogy reworded.
- FIX 6: idea one now "about eight" Mon/Wed slots to mid-January (21, 23, 28, 30 Dec; 4, 6, 11, 13 Jan), starting from ideas/YEAR-END-2026.md; two drafted (#035, #039).
- NOTEs applied: named six-up-days start (4 Dec); "one of the main ways"; day-trading fall now "about a seventh" (788,226 vs 919,773 = −14.3%); one metaphor (last price on the screen); Buffer permission kept non-specific.


## Round 2 fixes
Applied the round-2 critic's own replacement text (see CRITIC_REPORT.md, Round 2); no third round per WRITER.md.
