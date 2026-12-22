# F002 critic report (Force 2), Tue 22 Dec 2026, round 1

**Verdict: FIX (7 rows, no FAIL).** Every market number recomputed from the CSVs matches. All headline sources in notes.md were fetched and support the wording.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L55 S&P 500 +0.66 %, 7,349; Nasdaq 100 +0.26 % | Own script: +0.655 %, size 0.66; +0.256 %, size 0.17 | PASS | |
| 2 | L57 Nikkei, Hang Seng | +1.44 % and +0.88 %, size 0.75 each | PASS | |
| 3 | L29, L61 US 10-year, Bund | 4.979 to 5.010 (+3.1 bp); 3.23 to 3.25; AP 5.01 from 4.98. "Back above five": 5.01 on 8 Dec (FRED) | PASS | |
| 4 | L63 gold, dollar index vs Fri 18 Dec | -1.29 % to 3,630.5, size 0.69; -0.03 % | PASS | |
| 5 | L67 VIX, high-yield spread, 2-year | 17.39 / 26.23 (10 Dec); 3.65 / 3.91 (15 Dec); 4.81 | PASS | |
| 6 | L79 managed money, WTI | 142,987 long, 143,632 short, net -645 (16 Dec); +79,592 (29 Sep) | PASS | |
| 7 | L11 House vote, Blackwell, location check | AP via PBS, 21 Dec 18:05 EST: 331-0, all three points; ABC 17:26: 331-0. Newsquawk 21:48 UTC still had the vote ahead, so after the close | PASS | |
| 8 | L15 "largely writes down limits that already exist" | Bloomberg via swissinfo: "largely codifying existing AI chip export controls" | PASS | |
| 9 | L21 ships | Newsquawk (UKMTO, 8 NM north of Sohar, 21 Dec); Gulf News (tanker and bulk carrier, both fires, no casualties) | PASS | |
| 10 | L25 Brent 90.61 and reasons | Reuters: settled 90.61, about +0.7 %; tanker and Houthi attacks against oversupply forecasts | PASS | |
| 11 | L29 three reasons for the yield rise | Newsquawk wrap names all three; attributed | PASS | |
| 12 | L59 DAX, L65 Bitcoin, L111 volume | AP 1.3 %; Bloomberg 44,942.97; volume "roughly 20% below its 30-day average" | PASS | |
| 13 | L93, L95 forecasts and previous values | Oninvest citing Barron's: 101.5 / 103.3; 3.7 % / 3.8 %. Conference Board: 103.3 | PASS | |
| 14 | L93 to L99 dates and times | Conference Board 10:00 ET; BEA 23 Dec 8:30 ET; CFTC Wed 15:30 ET. Berlin times right. Holidays checked against CALENDAR.csv only | PASS | |
| 15 | L87 ICI | ici.org: -11,153 m USD, week to 9 Dec | PASS | |
| 16 | L75 "Every week, the US futures regulator, the CFTC, shows..." | cftc.gov: reports now come Wednesday and Friday. F001 told the listener "twice a week" | **FIX** | "Twice a week, the US futures regulator, the CFTC, shows who holds which futures." |
| 17 | L75 "so before this week's ship attacks"; L107 "one bad weekend" | Ships were already being hit before the position date: Newsquawk 14 Dec (tanker near Limah), Gulf News 15 Dec (bulk carrier near Khasab, 14 Dec). The risk did not begin this weekend | **FIX** | L75: "The date is Wednesday the sixteenth of December, so before the latest ship attacks, but not before the first ones." L107: "If oil stays up when there are no new attacks, the worry about supply may run deeper than the latest attacks." |
| 18 | L83 "Some of these contracts are one half of a paired trade." | Beginner mode bans paired trades unless a round-number picture comes first; not in TAUGHT.md | **FIX** | Delete the sentence. |
| 19 | L87 "US long-term funds" | Jargon, not explained | **FIX** | "...about eleven billion dollars out of US long-term funds, meaning stock, bond and mixed funds." |
| 20 | L63 dollar index | Beginner mode: comparison needed until FULL; no FULL row in TAUGHT.md. Definition correct, comparison missing | **FIX** | "The dollar index was almost unchanged. It measures the dollar against six other currencies, like one team's score against six opponents." |
| 21 | L49 "Priced in" | The phrase is in no headline today and the entry never says what it meant in today's story (FLOW.md, In plain English) | **FIX** | Delete the paragraph; L39: "In plain English. Four words from today." |
| 22 | Length | 2,057 spoken words without pause marks; target up to 2,000 | **FIX** | Rows 18 and 21, plus delete L45 "Brent settled at about ninety dollars and sixty cents." and L67 "The US two-year yield was about four point eight percent on Friday." (both dispensable) |
| 23 | Boxes, causes, "usually", two numbers per sentence | Causes are attributed; mechanisms say "usually". "100 buys, 60 sells, net long 40" is FLOW.md's own required picture | PASS | |
| 24 | Desk Talk "thin trading"; no advice; closing line | Meaning right, not in DESK_TALK.md, Bloomberg source; checks are questions; disclaimer present | PASS | |

Check 6 (questions): no quiz and no Call it, so nothing to grade.

## Not proven (change nothing unless the writer agrees)
- L33 "that pressure did not win": price data cannot show that a pressure existed. Safer: "on Monday, shares and yields rose together."
- L105 "the five percent line has begun to hurt": "may have begun" is safer.
- L5 "in the Gulf": the places are the Strait of Hormuz and the Gulf of Oman. "Near the Strait of Hormuz" is more exact.
- L95 "final look": BEA calls it the third estimate; annual revisions can still change it. Oninvest says "final".
- L11: Newsquawk, citing Semafor, says the White House has not said whether Trump would sign. "Can sign" is accurate; the extra fact would help.
- L21: the Sohar hit has one relay (Newsquawk) of one agency (UKMTO). Reuters confirms tanker attacks in general, not this one.
- Story two has no "Separately, price says" line. Our Brent row is unusable; the script could say so.
- The scoreboard (about 390 words) runs over the 1.5-minute guide.
- Voice: listen to "UKMTO", "Sohar", "Xetra" and "Oninvest" after the render.

# Round 2, Tue 22 Dec 2026 (changed lines only; line numbers are the current script.txt)

| Changed line | Check | Result |
|---|---|---|
| Row 16, L73 "Twice a week, the US futures regulator, the CFTC, shows who holds which futures." | Applied word for word | PASS |
| Row 17, L73 "before the latest ship attacks, but not before the first ones" | Applied word for word; cot.csv position date is 16 Dec | PASS |
| Row 17, L105 "If oil stays up when there are no new attacks..." | Applied word for word; follows the question before it | PASS |
| Row 18, L81 paired-trade sentence | Deleted; "Hedge or bet?" still reads as a complete answer | PASS |
| Row 19, L85 "meaning stock, bond and mixed funds" | Applied | PASS |
| Row 20, L61 dollar index comparison | Applied word for word; 106.29 to 106.25, almost unchanged | PASS |
| Row 21, L39 to L47 "Priced in" | Deleted; "Four words" matches the four entries (Codify, Chokepoint, Settle, Treasury yield) | PASS |
| Row 22, length | Brent repeat and two-year sentence deleted; 1994 spoken words without pause marks, target up to 2,000 | PASS |
| Extra edit, L5 "near the Strait of Hormuz" | Fits both places in story two (the strait itself, and off Sohar in Oman) | PASS |
| Extra edit, L33 "on Monday, shares and yields rose together" | SPX +0.66 %, NDX +0.26 %, US 10-year 4.979 to 5.010; same day, no cause claimed; agrees with L67 and L103 | PASS |
| Flow and facts around the edits | No leftover reference to deleted text; the numbers next to the edits still match the CSVs | PASS |

Not proven (changes nothing): L93 now has the first mention of the "two-year yield". "Treasury yield" is explained at L47, so it can be followed.

**Final verdict: PASS. No FIX or FAIL left.**
