# Critic report: ep 126 = RM-2 (29 Dec 2026, for Wed 30 Dec)
Result: **blocked until the FIX rows are applied**. 0 FAIL, 5 FIX (4 content, 1 length). No quiz, checkpoint or interview: by design (PLAN.md), not flagged.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Scenario 9: "In their road, there were cuts next year." | Contradicts "Starting world" in the same scenario: there investors "expect a quiet time", road 3, two-year 3.25. No cuts to erase | FIX | Message: "Inflation still worries us. Our rate may have to go higher next year, and stay high for longer than you think." Then: "But investors change their road. Until now, it stayed at about three. Now they expect more than that, next year and for some time after. So the road goes up, for two years and also for ten." |
| 2 | "So in short: rates don't follow the step." | Too broad: in the same scenario the one-night rate follows the step exactly ("there's no question"); also against RM-1 | FIX | "So in short: the two-year and the ten-year rate don't follow the step." |
| 3 | Scenario 10: "In three or four years, the rate will be back to normal." Road "from three to about two" | Rate 1 for 3 to 4 years, then 3, gives an average of about 2.3 to 2.4, not 2 | FIX | "It will take some years, but then the rate will be back to normal." (also fits the ep 127 story) |
| 4 | "to about one hundred and eight" | Own calculation at 3%: 108.53, rounds to 109 | FIX | "to more than one hundred and eight" |
| 5 | Length 2,438 words (RM-1: 2,037) | Own count | FIX | Cuts below: 2,199 with all fixes and cuts |
| 6 | Other bond prices: 98, 98, 96 | 98.39 / 98.00 / 96.04; S8 97.60 to 98.39, "rises a bit" | PASS | |
| 7 | Gaps 0.75, 1.5, below zero; S7 0.75 to 0.45; S12 road 3 + 1 | Recomputed | PASS | |
| 8 | 4 May 2022 | BNN Bloomberg: half a point, Powell quote, S&P +3%, ten-year -5 bp. Investing.com: two-year down up to 18 bp. "More than twenty years": NPR headline | PASS | |
| 9 | 20/21 Sept 2023 | Investing.com and CNBC: 2024 cuts half a point against a full point; ten-year +12 to 15 bp, 4.49%, highest since Nov 2007; two-year 5.202%, highest since July 2006; claims 201,000 vs 225,000 | PASS | |
| 10 | Sept 2024 to Jan 2025 | FRED Blog: 3.65% to 4.79%, extra "more than half"; suggested by Brooke Hathhorn and Mark Wright | PASS | |
| 11 | Inversion 2022 to 2024, no recession by then | SoFi: July 2022 to early Sept 2024. Fortune: 111 bp in March 2023, first inversion March 2022 | PASS | |
| 12 | San Francisco Fed | Every recession Jan 1955 to Feb 2018, 6 to 24 months, one false positive mid-1960s; uses the ONE-year rate, and the script avoids saying two-year | PASS | |
| 13 | Gap on 24 Dec 2026 | macro.csv: 5.04 and 4.85, gap 0.19 | PASS | |
| 14 | RM-1 wording (players, road, extra, starting world, bond) | Compared with ep 121 | PASS | |
| 15 | Teaser; LEDGER 545 "127 story" | PLAN.md RM-3, scenarios 13 to 18; ep 127 tells scenario 10 with the same rates | PASS | |

## Cuts (row 5): delete unless a replacement is given
1. "If there are roadworks just outside the town, both are delayed. For the first driver, it's half of his trip. The second one hardly notices." -> "Roadworks just outside the town are half the trip for the first driver. The second one hardly notices."
2. "Four, minus three and a quarter. So the gap is three quarters of a point." -> "In our starting world, that's three quarters of a point." (also removes spoken arithmetic)
3. S7: "The first step was a surprise. And if there was one, there may be another." -> "After one surprise, there may be another."
4. S8: "The road is lower than it was this morning."
5. S9: "The one-night rate doesn't move. Nobody has touched it." (already said two paragraphs earlier)
6. S9: "The central bank did nothing at all. It only spoke."
7. S9 real case: "The two-year rate went to its highest level since two thousand and six."
8. S10: "The one-night rate has fallen by two points. That's a lot."
9. S10: "Now it's three, minus one and a half. That's one and a half points." -> "Now it's one and a half."
10. S10: "That's why people say that safe bonds can help when the economy is weak."
11. S11: "The one-night rate is down, the ten-year rate is up."
12. S11 real case: "More than a full point up, while the central bank was cutting."
13. S11: "So if you wait for a cheaper long loan, don't only look at the one-night rate. A long loan follows the long end." (also sounds like advice)
14. S12: whole paragraph "So nobody is being silly. ... her four for sure."
15. S12 real case: "In the spring of twenty twenty-three, the difference was more than a full point."
16. End: "You don't have to keep the numbers. If one picture stays, take the two drivers: the short trip and the long trip."
17. Closing list, from "Let's put the six side by side" to "whether they're right." -> "Let's put the six side by side. / A surprise rise, or strong words: the two-year and the ten-year rate go up, and your bond falls. / A rise that's smaller than feared: those two rates go down, and your bond rises. / Cuts in a weak economy: all the rates go down, the short ones most, and your bond rises. / Cuts in a strong economy: the long rate can go up, and then your bond falls. / And a short rate above the long one: investors expect cuts." ("/" = new paragraph)

Dropping the closing list completely would bring it to about 2,110, but a hard lesson needs an end recap, so not recommended.

## Not proven (change nothing)
- A curve can also invert because the extra shrinks or turns negative, not only because cuts are expected. Script's version is the series' simple model.
- Not opened: Axios (third cut, 18 Dec 2024).

Check 6: no questions in this episode, so no question table. LEDGER 544 to 548: definition, mechanism and example present; quoted lines survive the cuts.

## Round 2
**Not yet: 1 line in script.txt, 1 in notes.md.** All other fixes and all cuts are in and read well (2,231 words).
1. script.txt, scenario 9: after the cut, "But" has nothing to contrast with (the message is the reason for the change). Old: `But investors change their road.` New: `And investors change their road.`
2. notes.md still has the old bond price. Old: `3% 108.5 ("about one hundred and eight")` New: `3% 108.5 ("more than one hundred and eight")`

PASS once both are applied; no further round needed.
