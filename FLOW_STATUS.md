# The Flow: status (slot F; FLOW.md)

Written only by the Flow writer and this launch thread; the course writer keeps STATUS.md.

| Ep | Date | Title | Critic | Notes |
|---|---|---|---|---|
| F001 | 2026-12-21 | The Flow: chip export bill, Red Sea threat, China holds rates | PASS after round 2 (round-2 fixes applied verbatim) | First live run; reuses pilot folder. Brent 18 Dec row is a contract switch (H7), not spoken as a move; Sunday crypto row a snapshot, not used. |
| F002 | 2026-12-22 | The Flow: chip bill goes to Trump, ships hit, US yield above 5% | PASS after round 2 | Beginner mode. No 21 Dec rows for SX5E, DAX, EEM (DAX from AP). Brent and crypto 21 Dec rows not usable (Reuters, Bloomberg used). |
| F003 | 2026-12-23 | The Flow: Trump unsure on chip bill, oil jumps, US mood drops | PASS after round 2 | No 22 Dec rows for SX5E, DAX, EEM (Europe from AP). Brent (contract switch) and crypto 22 Dec rows not usable (AP, Bloomberg used). |
| F004 | 2026-12-24 | The Flow: hotter US inflation, truce extended, oil falls back | PASS after round 1 (4 fixes applied verbatim) | No 23 Dec rows for SX5E, DAX, EEM (Europe from Newsquawk, EEM as of 22 Dec). Brent 23 Dec row is a contract switch (Reuters used). |
| F005 | 2026-12-25 | The Flow: Trump will sign chip bill, China confirms truce, Tokyo prices | PASS after round 2 | Late run (usage limit). DAX closed. Brent 24 Dec row is another contract (Reuters used). |

## Open items
- 25 Dec 2026 (F005 run): the 03:15 run was stopped by the account usage limit and resumed at 05:35 Berlin, after the 04:50 deadline. Finished late; publishing waits for Ehsan. News Lab nightly run fired at 03:42 Berlin. Brent row still switches contract; DXY and EURUSD closes inconsistent on 24 Dec. Next Flow (Sat 26): markets were closed on Fri 25; check whether the chip bill is signed and how China answers; Bank of Japan summary Mon 28 Dec 00:50.
- 24 Dec 2026 (F004 run): News Lab nightly run again had not fired by 03:15 Berlin (started by hand). European closes and EEM arrive one day late, third day running. News Lab later revises the previous day's Nikkei, Hang Seng and crypto rows. Next Flow: Tokyo inflation (consensus 3.2 % core), whether China confirms the truce, chip bill deadline 1 Jan.
- 23 Dec 2026 (F003 run): News Lab again had no nightly run by 03:15 Berlin (started by hand) and no European closes or EEM for the previous day, second day running. Next Flow: report the PCE result (consensus 3.7 % headline, 3.4 % core, Newsquawk) and the new CFTC positions of Mon 21 Dec.
- 22 Dec 2026 (F002 run): FRED series are current again (to 18 Dec), so the gap below is closed. The 00:05 UTC News Lab run had not fired by 03:15 Berlin; the writer started it by hand (workflow_dispatch). Still open: flow_data.py compares Monday with Sunday-evening futures/FX ticks instead of Friday, and News Lab's Brent row is on a different contract from the settled front month.
- 21 Dec 2026 (F001 run): News Lab macro.csv FRED series stop at 3-4 Dec (DGS2, DGS10, T10YIE, IG/HY OAS, VIX) and 27 Nov (broad dollar): US 2-year, spreads and VIX could not be spoken. Needs a fix in market-news-lab (FRED fetch). DXY vs EURUSD inconsistent on 18 Dec (different closing times?). CFTC is now twice weekly (Wed = Monday positions, Fri = Wednesday positions, from 16 Dec; release 9336-26); flow_data.py still labels the report 'as of Tuesday', counts a mid-day crypto row as a finished day, and does not flag futures contract switches (Brent 18 Dec).
- 20 Dec 2026: Ehsan approved The Flow going live (PR 6 merged). First live run Mon 21 Dec 03:15 Berlin reuses F001 (unpublished pilot) with fresh numbers. Slot A drops its news from Tue 22 Dec.
- 10 Dec 2026: Ehsan chose to upgrade The Flow into his one daily news episode: headlines block (3 to 5 market-moving stories, sourced), writer moved to 03:15 Berlin (push by 04:35; at 04:25 switch to a fallback without headlines, push by 04:50).
- Nightly Flow writer (03:15 Berlin): created 20 Dec 2026 with Ehsan's OK, scheduled task trig_01Cws9S15rZUAPFe8tWhobnj (new thread per run; first run Mon 21 Dec).
- CALENDAR.csv: 2027 FOMC and all ECB rows are "check" (taken from a summary of the official pages; confirm before use). Missing: Eurostat, Destatis, BoJ, BoE, PCE, GDP, and anything 18 Dec 2026 to 4 Jan 2027.
- ICI fund flows: ici.org blocks GitHub's servers (403); the writer reads the weekly release on the web.
