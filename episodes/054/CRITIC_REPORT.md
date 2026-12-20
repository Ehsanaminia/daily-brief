# CRITIC REPORT: episode 054 (Fri 11 Dec 2026, slot B, Myth vs Math weekly report)

Critic: fresh agent, did not write the script. Data: /home/user/mythvsmath main (HEAD b6ab693 "Topic ranking 2026-12-07"). Recomputed with `python3 -I` over tracker/social.csv and the PERFORMANCE tables; YouTube titles mapped to catalog numbers by hand from CATALOG.md and the TRACKER.md "Results by video" table.

Recomputed: YouTube 25 videos (22 a week earlier), 1,774 views (header; rows sum 1,775) vs 1,694 (+80), median of 25 = 42, subscribers 4 and 4. Instagram 25 rows dated 2026-12-06, sum 7,652; median of the 23 rows with an empty paid column = 198; top unpaid = #017, 710; #006 = 1,951 paid=yes; #028 = 170 paid=maybe. Pairs by catalog number (001-005, 007, 010-025): 22 pairs, 21 with IG > YT, only #002 (YT 289 vs IG 149) the other way; IG/YT = 5,400 / 1,539 = 3.51. Topic ranking 7 Dec: #1 day trading 919,773; #2 fund managers 398,322 (30 Nov: #3, 258,871).

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "twenty-five videos, three more than a week earlier" | PERFORMANCE 12-06 Videos 25; 11-29 Videos 22 | PASS | |
| 2 | "about one thousand seven hundred and seventy views, up by about eighty" | 1,774 vs 1,694 = +80 | PASS | |
| 3 | "Subscribers: four, the same as before." | 4 and 4 | PASS | |
| 4 | Three new videos (AI bubble, most stocks, six up days) | published 30 Nov, 2 Dec, 4 Dec | PASS | |
| 5 | "about forty views in its first two days"; "best start" | 42 views, published 4 Dec, check 6 Dec; AI video 30 in 6 days, stocks 3 | PASS | |
| 6 | "only three views in four days" | 3 views, 2 Dec to 6 Dec | PASS | |
| 7 | S&P video "about four hundred and eighty-five", "only two more" | 485 vs 483 | PASS | |
| 8 | "first time since late October ... numbers for every reel" | social.csv: only dates 2026-10-26 (6 rows) and 2026-12-06 (25 rows) | PASS | |
| 9 | "Instagram had fifty followers, one more than on the twenty-second of November." | followers.csv 50; 49 from VIDEO_RULES.md header (22 Nov, as in ep 031). Values right, but THREE numbers in one sentence (fifty, one, twenty-second): check 7 | FAIL | Replace with: "Instagram had fifty followers. That is one more than on the twenty-second of November." |
| 10 | "twenty-five reels ... a little more than seven thousand six hundred views" | 25 rows, 7,652 | PASS | |
| 11 | "sell in May" reel "almost two thousand", paid | #006 1,951, paid=yes; TRACKER.md rule quoted correctly | PASS | |
| 12 | ten percent drop reel "possibly promoted" | #028 paid=maybe | PASS | |
| 13 | "typical reel had about two hundred views" | median of 23 = 198 | PASS | |
| 14 | top unpaid reel S&P "about seven hundred" | #017 710 | PASS | |
| 15 | 22 videos, 21 more on Instagram, "about three and a half times", exception October crash | own pairing: 22 / 21 / 3.51 / #002 | PASS | (see not-proven note 1) |
| 16 | Comments: nothing new on YouTube; IG quote; ageing-society video Monday 14 Dec | digest "None"; comments.csv 2026-11-28 quote exact (case only); calendar #029 2026-12-14 rendered | PASS | |
| 17 | "Two finished videos were waiting for a final check and a slot: high inflation and stocks, for Monday the seventh, and the Christmas rally, for Wednesday the ninth." | Facts right (calendar #026 12-07, #027 12-09 rendered; digest). But THREE numbers (two, seventh, ninth): check 7 | FAIL | Replace with: "Two finished videos were waiting for a final check and a slot. High inflation and stocks was planned for Monday the seventh, and the Christmas rally for Wednesday the ninth." |
| 18 | No video for today, next Wednesday and Friday; Buffer access key lacks one permission | digest; PERFORMANCE Buffer error "Required: insights:read" | PASS | |
| 19 | "But that big number is an anchor: the first high number we saw." | TAUGHT row 280: anchoring = start from a number seen first, adjust too little. The S&P video (18 Nov) was not the first high number: the October crash video (289 views, 14 Oct) came earlier. The point is salience, and the line drops the "adjust too little" half of the definition (check 5) | FIX | Replace with: "But that big number is an anchor: a number we keep starting from, and then we adjust too little away from it." |
| 20 | "The typical YouTube video has about forty views." | median of 25 = 42 | PASS | |
| 21 | Episode ten link: benchmark chosen in advance | TAUGHT row 101 FULL ep 010 | PASS | |
| 22 | Paid reel as a fund that borrowed money to boost its return | Analogy: leverage raises return and risk, so a leveraged fund vs unleveraged peers is not like-for-like; "a good benchmark is something you could have achieved the same way" matches the investable property (row 101). Acceptable as analogy | PASS | |
| 23 | Overconfidence / single snapshot / primary source from ep 050 | TAUGHT rows 275, 283; YouTube via API weekly; IG from screenshots (TRACKER.md "others from screenshots"), single 6 Dec snapshot | PASS | |
| 24 | Topic ranking: day trading still first "near nine hundred thousand"; fund managers second "about four hundred thousand"; last week third "about two hundred and sixty thousand"; "only ten videos per topic" | TRENDS 12-07: 919,773; 398,322; TRENDS 11-30: rank 3, 258,871; method "(up to) 10" | PASS | |
| 25 | Volatility clustering, ep 13; "after a ten percent drop, recent swings usually are bigger" | TAUGHT row 132 FULL ep 013; clustering (Mandelbrot 1963), volatility up after falls (Black 1976, Schwert 1989) | PASS | |
| 26 | "This week the Fed raised rates and announced more rises for next year." | Sourced in ep 053 (J P Morgan news page: officials "now expect two more rises in 2027"), not in ep 054 notes.md. "Announced" overstates: the dot plot is officials' projections, not an announcement or commitment (ep 053 taught "dot plot" as where officials think the rate should be). Check 1 and 2 | FIX | Script: replace with "This week the Fed raised rates, and its officials now expect more rises next year." Notes.md: add the ep 053 source line (J P Morgan wealth management news page, Fed decision Wed 9 Dec 2026, dot plot two more rises in 2027). |
| 27 | Rising rates video, 23 Nov, "fewer than a hundred views on each app" | YT 43, IG #021 97 | PASS | |
| 28 | "three empty slots, today, next Wednesday and next Friday" | digest | PASS | |
| 29 | Q1 "our best video has almost five hundred"; answer "typical video ... about forty views in total" | 485; median 42 | PASS | |
| 30 | Teaser: On the Desk lesson three, Terminals, Bloomberg and L S E G Workspace, who uses them, what they cost | ep 055 script covers both products, users, price (lines 19-49); CURRICULUM OD-03 | PASS | |
| 31 | Check 7 count, all other sentences | Every other spoken sentence has at most two numbers (counting "S and P 500" as one); no formula or worked calculation spoken | PASS | |
| 32 | Check 9 statistics | No alpha/Sharpe/confidence ranges spoken | PASS | |
| 33 | Check 10 rules | No money amounts (the promotion's cost is not given), only public channel stats; comment quoted without a name; no buy advice; ends "Educational, not financial advice." | PASS | |
| 34 | Language | No typos found; "L S E G", "S and P" spelled for the voice; numbers in words | PASS | |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Q1: forty views vs best video, which bias, fairer comparison | anchoring; "typical video" as yardstick (plain word, explained in this episode, no "median" term needed); compare at same age | Anchoring row 280 FULL ep 049; reviewed ep 051 (review + Q) and ep 053 recap line 3 and sprint line 89 (within last 4) | PASS |
| Q2: copying the topic ranking, bias, why crowd may be right | herding incl. rational side | Row 279 FULL ep 049 (rational side in the row); ep 051 link + interview; ep 053 recap line 3 and sprint line 83 | PASS |
| (no interview question, sprint or model answer beyond Q1/Q2 answers) | | | |

TAUGHT.md updates by the writer: none claimed as new FULL rows in notes.md; nothing to check.

## Not proven (listed, they change nothing)
1. Instagram row #036 (131 views) is probably the six-up-days reel (YouTube 42), which is not yet in CATALOG.md. If so, 23 videos have unpaid numbers on both apps, 22 of them higher on Instagram, ratio (5,531 / 1,581) = 3.50, so "about three and a half times" still holds. Writer may want "Twenty-two older videos" or "Twenty-two catalogued videos" to be exact; not required.
2. "The Instagram numbers are one snapshot ... because the feed from the scheduling tool still isn't working": the reason for screenshots is inferred from TRACKER.md and the Buffer error, not stated as a cause anywhere. Plausible.
3. "Its views came early, and then they stopped": two views in a week; "nearly stopped" would be more literal.
4. Topic ranking is US YouTube results only; the script says "most watched myth in Shorts" without "in the US". Minor.
5. Strongest counter-view (check 4): on herding, the script already gives the rational-herding side (informational cascades, Bikhchandani, Hirshleifer and Welch 1992). Fair.

## Round 2 (11 Dec 2026, fresh critic)

Re-checked only the changed lines.
- #9 (line 13): "Instagram had fifty followers. That is one more than on the twenty-second of November." Has one and two numbers. PASS.
- #17 (line 21): "Two finished videos were waiting for a final check and a slot. High inflation and stocks was planned for Monday the seventh, and the Christmas rally for Wednesday the ninth." Has one and two numbers. "Was" is right because the subject is a video title. PASS.
- #19 (line 27): the anchor definition is applied word for word and matches TAUGHT row 280. PASS.
- #26 (line 47): "and its officials now expect more rises next year" is applied. notes.md line 64 adds the J.P. Morgan source (9 Dec 2026, 4.00-4.25%, two more rises in 2027). PASS.

**Result: PASS.**
