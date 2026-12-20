# Ep 054 notes (Fri 11 Dec 2026, slot B, weekly Myth vs Math report + growth ideas)

Sources: `Ehsanaminia/mythvsmath` main, fetched 11 Dec 00:18 Berlin, newest commit b6ab693 (7 Dec 18:06 UTC "Topic ranking 2026-12-07"). Newest channel check: Sun 6 Dec (commit d42598f "Channel analytics 2026-12-06", 6 Dec 23:49 UTC; commit 5dda77b "Stats snapshot 6 Dec: IG views per reel, followers, comment log"). Everything spoken "as of that Sunday".

## 1. YouTube (ideas/PERFORMANCE-2026-12-06.md vs ideas/PERFORMANCE-2026-11-29.md)
| Spoken | Data |
|---|---|
| 25 videos, "three more" | 6 Dec: Videos 25; 29 Nov: 22 |
| "about one thousand seven hundred and seventy views", "up by about eighty" | 1,774 vs 1,694 (+80) |
| Subscribers four, same | 4 and 4 |
| Three new videos: AI bubble (30 Nov), most stocks go up (2 Dec), 6 up days (4 Dec) | table rows published 2026-11-30, 2026-12-02, 2026-12-04 |
| Six-up-days "about forty views in its first two days" | 42 views, 18.4/day -> about 2.3 days old at the check |
| Single stocks "only three views in four days" | 3 views, 0.7/day -> about 4.3 days |
| S&P video "about four hundred and eighty-five", "only two more than a week earlier" | 485 (6 Dec) vs 483 (29 Nov) |
| "The typical YouTube video has about forty views" | median of the 25 lifetime view counts = 42 (python statistics.median) |

## 2. Instagram (tracker/social.csv rows dated 2026-12-06; tracker/followers.csv)
| Spoken | Data |
|---|---|
| "first time since late October" per-reel numbers | previous per-reel rows dated 2026-10-26 |
| 50 followers, "one more than on the twenty-second of November" | followers.csv 2026-12-06 instagram 50; 49 on 22 Nov (ep 031, daily-brief STATUS) |
| 25 reels, "a little more than seven thousand six hundred views" | 25 rows, sum 7,652 |
| "sell in May" reel "almost two thousand views", "paid promotion" | num 006, 1,951, paid = yes |
| tracker rule | TRACKER.md line 108: "Paid posts are not comparable with the others: judge topics on unpaid views only." |
| 10% drop reel "marked as possibly promoted", left out | num 028, paid = maybe |
| "typical reel about two hundred views" without those two | median of the 23 rows with empty paid = 198 |
| top unpaid S&P vs world "about seven hundred" | num 017, 710 |
| 22 videos on both apps, 21 more views on Instagram, about 3.5 times | pairs by catalog number (CATALOG.md maps numbers to titles): 001, 002, 003, 004, 005, 007, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 024, 025; only 002 (October crash: YT 289, IG 149) higher on YouTube; ratio 3.51 (IG sum / YT sum for the 22) |
| "Instagram numbers are one snapshot ... feed from the scheduling tool still isn't working" | followers.csv/social.csv single date; PERFORMANCE-2026-12-06 Buffer error "Insufficient scope. Required: insights:read" |
| Rising rates video "fewer than a hundred views on each app" | YT 43; IG num 021 97 |
Calc (python -I over tracker/social.csv): 22 pairs, 21 with IG > YT, IG/YT = 3.509. The 6-up-days video (YT 42) is not in CATALOG.md numbers, and IG num 036 (131) is not matched; both left out of the pairs.

## 3. Comments and plan (tracker/comments.csv, tracker/digest.md, tracker/calendar.csv)
- YouTube: digest 6 Dec "New comments: None."
- Instagram comment 2026-11-28 on #028 "A 10% drop = crash coming?": "My guess is Standard Deviation has gone up recently", status reply-drafted (6 Dec). Quoted as a public comment, no name.
- Ageing-society request (YouTube, 22 Nov): answered by #029 "Does an ageing society mean falling house prices?", calendar 2026-12-14, rendered; reply drafted 6 Dec.
- Plan as of 6 Dec: #026 "Does high inflation always hurt stocks?" 2026-12-07 rendered; #027 "Do stocks always rise at Christmas?" 2026-12-09 rendered (digest: "watch the render and schedule it in Buffer"); no video planned Fri 11, Wed 16, Fri 18 Dec (digest). Buffer stats missing (digest; access scope error above).

## 4. Topic ranking (ideas/TRENDS-2026-12-07.md vs TRENDS-2026-11-30 as reported in ep 031)
- Rank 1 day trading, median views of top 10 Shorts 919,773 ("near nine hundred thousand").
- Rank 2 fund managers beat the market 398,322 ("about four hundred thousand"); 30 Nov: rank 3, about 260 thousand (ep 031 notes / TRENDS-2026-11-30).
- "only ten videos per topic": method line "median views of the (up to) 10 most-viewed on-topic short videos".

## 5. Concepts used (TAUGHT.md)
- Anchoring row 280 (ep 049 FULL; ep 053 sprint): Q1.
- Herding incl. rational side (crowd may know something) row 279 (ep 049 FULL; ep 053 sprint): Q2.
- Benchmark chosen in advance, investable (row 101, ep 010 FULL): spoken link only; not quizzed.
- Overconfidence row 275 (ep 048, 053 sprint); primary source row 283 (ep 050).
- Volatility clustering row 132 (ep 013 FULL): "after a ten percent drop, recent swings usually are bigger" (Schwert 1989 / Mandelbrot 1963: large changes followed by large changes; volatility rises after falls — the leverage effect, Black 1976). Not quizzed.
- Small sample swings (ep 015 FULL concepts): link only.
- Leveraged fund analogy ("borrowed money to boost its return"): analogy only, not taught or quizzed.

## 6. Questions (CRITIC check 6)
| Question | Concepts | Grade |
|---|---|---|
| Q1 forty views vs best video | anchoring; typical/median as yardstick | row 280 FULL ep049, reviewed ep053 sprint (within 4 episodes) |
| Q2 copying the topic ranking | herding + rational side | row 279 FULL ep049, reviewed ep053 sprint |

## 7. Privacy and rules
Only public channel statistics (views, followers, public comments without names). No money amounts; the promotion is named only so its views are set aside. Growth ideas are about the channel, not investments. Ends with "Educational, not financial advice."
Teaser: ep 055 OD-03 Terminals.

## 8. News link (growth idea three)
Fed raised rates Wed 9 Dec 2026 to 4.00-4.25%; officials' 2027 median implies two more rises: J.P. Morgan Wealth Management, 9 Dec 2026 (chase.com/personal/investments/learning-and-insights/article/december-2026-federal-reserve-raises-rates-25-basis-points); see ep 053 notes.
Instagram num 036 (131 views) is probably the six-up-days video (not yet in CATALOG.md); including it gives 22 of 23 and a ratio of 3.50, so the spoken 'about three and a half times' holds either way.
