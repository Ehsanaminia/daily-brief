# F004 critic report (Force 2), Thu 24 Dec 2026, round 1

**Verdict: FIX (4 rows, no FAIL).** Every number that comes from the CSVs matches my own recomputation. The headline sources support the claims, apart from the four wording fixes below. Length 1,960 words without pause marks; about 1,978 after the fixes.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | S&P 500, Nasdaq 100 | Own script: 7,318.07 to 7,378.44, +0.82 % (sd 1.00), above Monday's 7,349.16; +1.22 % | PASS | |
| 2 | Hang Seng, Nikkei, EEM (22 Dec) | +1.96 % (sd 1.17); -1.22 %; -1.48 % | PASS | |
| 3 | DAX +1.4, Euro Stoxx 50 +1.1; missing in our data | Newsquawk: +1.44 %, +1.14 %; CSVs end 22 Dec; DAX sd 1.07 | PASS | |
| 4 | US 10-year, Bund, dollar index | 5.011 to 5.028; 3.28 to 3.30; +0.08 % | PASS | |
| 5 | Gold, Bitcoin | +0.85 % to 3,637.8; -1.96 % to 47,040.73 | PASS | |
| 6 | VIX about 17, high-yield spread about 3.6, Tuesday | 17.35; 3.58 | PASS | |
| 7 | Hedge funds, S&P 500 futures, 21 and 16 Dec, early October | 136,459 / 512,642 / -376,183; -176,284; longs -52 %, about 75 % of the change; 6 Oct -415,087 | PASS | |
| 8 | PCE 3.8, core 3.4; October 3.8 to 3.9, core 3.3 | BEA; Hubbard O'Brien; stockanalysis.com | PASS | |
| 9 | Consensus 3.7 and core 3.4 | Newsquawk primer (URL in F003 notes); wrap: core 'in line' | PASS | |
| 10 | "Newsquawk had given a consensus of three point seven, so this was slightly hotter than expected." | Beginner mode: jargon is explained every time until FULL in TAUGHT.md. My search of TAUGHT.md found no 'consensus' row, and this script does not explain it | **FIX** | Replace with: "The consensus, meaning economists' typical forecast, was three point seven, according to Newsquawk, so this was slightly hotter than expected." |
| 11 | "And Newsquawk says traders see a chance of about eighty-five percent that the Fed raises rates again in January." | The cited wrap gives 21.3 basis points, no percentage. 85 % is the writer's own sum (21.3 / 25), so 'Newsquawk says' is a wrong attribution. 'Again' is right (rise on 9 Dec) | **FIX** | Replace with: "And market prices quoted by Newsquawk point to a chance of about eighty-five percent that the Fed raises rates again in January." (add 21.3 / 25 = 85 % to notes.md) |
| 12 | Cheaper oil helped hold yields down | AP: 'Helping to keep Treasury yields in check was a drop in oil prices' | PASS | |
| 13 | Truce to 10 July, tariffs, export limits, rare earths; China not confirmed | AP via KSAT; Al Jazeera, 24 Dec | PASS | |
| 14 | "And the chip bill is still open." | The script never says what the bill does, so a listener who missed F003 cannot follow the veto part or CIO question two | **FIX** | Replace with: "And the chip bill, against selling advanced chips to China, is still open." |
| 15 | 1 January; sign, veto or no action; rare earth limits | Reuters explainer via Yahoo | PASS | |
| 16 | Nvidia +4.4 after -4.6; gains picked up late after the truce news | AP: 'Their gains accelerated near the end of the day's trading' (chip shares) | PASS | |
| 17 | Brent about -3.5 % to 90.65; reasons; three tankers near Basra | Reuters via AsiaOne: -3.46 %; Trump, stocks +828,000 against an expected draw, firmer dollar, 'thin holiday trading' | PASS | |
| 18 | Oil gave back nearly all of Tuesday's rise; airlines rose | 90.61 to 93.90 to 90.65; AP on airlines. CSV row 88.42 is a different contract month, rightly unused | PASS | |
| 19 | Asian shares rose early today | Bloomberg via swissinfo, 24 Dec 01:05 | PASS | |
| 20 | "About eighty-two billion dollars left US mutual funds. Those are funds with one price a day." | ICI: 'outflows from LONG-TERM mutual funds were $81.70 billion'. Money market funds are not in this number, so 'US mutual funds' is too wide | **FIX** | Replace with: "About eighty-two billion dollars left long-term US mutual funds, the kind that hold shares and bonds. They have one price a day." |
| 21 | ETFs +59 billion; together about 23 billion out | ICI: +59,161 m; sum -22,541 m | PASS | |
| 22 | Calendar: Xetra, New York 19:00, Tokyo prices 00:30 Friday, Fed minutes Wed 20:00 | Newsquawk (18:00 GMT); stat.go.jp 25 Dec; investingLive 23:30 GMT, 3.2 after 2.9; federalreserve.gov 30 Dec 2 p.m. | PASS | |
| 23 | Mechanisms, definitions, pictures | 'Usually' present; cafe, toy, hedge pair and net examples are correct | PASS | |
| 24 | Boxes, two numbers per sentence, no advice, disclaimer, Desk Talk | Read in full; no 'give back gains' among the recent DESK_TALK.md rows I read | PASS | |

Check 6 (questions match teaching): not applicable, no quiz.

## Not proven (change nothing)
- The calendar leaves out two items for today: a speech by Bank of Japan governor Ueda (no start time published) and weekly US jobless claims (both on Newsquawk's list). The script does not claim the list is complete. Optional.
- The cold open says "from price data", but the Frankfurt number is Newsquawk's. The scoreboard says so clearly.
- Newsquawk's wrap calls yearly PCE 'unchanged at 3.8' because it uses the unrevised October figure. The script uses the revised 3.9, which is right.
- AP's Brent (88.45, -3.2 %) differs from Reuters' (90.65) because of the contract month. The script names Reuters.
- Part of the jump in the net short may come from the contract change. The script mentions it and does not claim to know.
- The CFTC schedule page is marked tentative. The 21 Dec data is already in cot.csv.
- Voice: listen to "investingLive", "Xetra" and "PCE" in the finished audio.

---

## After round 1 (writer)
All 4 FIX rows applied with the critic's exact wording; notes.md updated (21.3 / 25). No other spoken line changed. No separate second-round agent was run. **Status: PASS after round-1 fixes applied verbatim.**
