# Deep dives: practical one-off episodes (Ehsan, 2 Dec 2026)

Ehsan asked for a practical session on Monte Carlo and bootstrapping: "how the asset manager does it", plain simple examples, mechanisms not math, what they are used for in real life. He has built simulations himself, so skip the basics: ep 021 (2 Dec) already taught what both methods are (recap them in 30 seconds only). He chose "two episodes on Sundays" on 2 Dec.

Slot: C on the date below (the Sunday catch-up slot). meta.json: `"series": "MM"`, `"series_no": "DD-1"` / `"DD-2"`, `"level": 2`. All usual rules apply (PROJECT.md, WRITER.md, CRITIC.md): one real sourced example at least, round numbers with results, no spoken formulas, only FULL concepts in quiz and interview questions, "Educational, not financial advice." Every fact below is a lead to verify at writing time (tier 1 or 2 source, or the organisation's own document); drop any you cannot confirm.

## DD-1 Monte Carlo at work: how asset managers use it (Sun 6 Dec 2026)
Thread through the episode: a made-up pension fund with 1 billion euros, and the jobs simulation does for it.
1. Pension planning and liabilities: Dutch pension funds must run DNB's uniform scenario set (the regulator's own set of simulated economies) to test whether they can pay future pensions (check: dnb.nl, "scenarioset", CPB background document).
2. Return ranges instead of single forecasts: Vanguard's capital markets model (VCMM) publishes ranges of possible returns per asset class; how advisers turn them into fan charts for clients (check: Vanguard's own VCMM paper and outlook).
3. Private-equity cash planning (pacing): commitments are called over years and distributions come late; simulation asks "will we have the cash when the calls come?" (mechanism only; plain words for capital call and distribution).
4. Pricing path-dependent products: why a bank simulates thousands of price paths to price a product whose payout depends on the path (link forward only in general words; no forward link to unplayed lessons by name).
5. What goes wrong: inputs (garbage in, garbage out), correlations that jump in a crisis, false precision.
Format idea: tell five simulated paths of the fund as 20-second stories (calm, crash early, crash late, inflation, boom) before any statistic.
Show notes: a short free Python script (numpy only) Ehsan can run to make the fan chart himself.

## DD-2 Bootstrap at work: how asset managers use it (Sun 13 Dec 2026)
1. Skill or luck: Fama and French, "Luck versus Skill in the Cross-Section of Mutual Fund Returns", Journal of Finance 2010: they simulate a world where no fund has skill by resampling, and compare it with real results (check the paper for its exact conclusion and wording before stating it).
2. Testing a backtest honestly: block bootstrap keeps calm and stormy spells together; why plain resampling of single days is too kind (builds on ep 022).
3. Sequence risk for retirees: the same returns in a different order can make savings run out (round-number example with stated result).
4. How sure is a 3-year track record? Ranges around a fund's Sharpe ratio or alpha from few years (ties to the ep 015 t-distribution correction).
5. Limits: a bootstrap never draws a day worse than its history; regime changes.
Show notes: a short free Python script for a bootstrap of a fund's yearly returns.
