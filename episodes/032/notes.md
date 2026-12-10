# Ep 032 notes (Fri 4 Dec 2026, slot C: OD-01 What a market screen shows)

Series: On the Desk (OD), level 1, open now (CURRICULUM.md section 10). Friday C rotation = OD; OD used 0 of 3 this week. Real example: SAP's quote page on Xetra (CURRICULUM.md OD-01).

## Sources and claims
- Deutsche Börse SAP page: https://live.deutsche-boerse.com/equity/DE0007164600?mic=XETR (read 4 Dec 2026 ~00:40 Berlin). Shows "ISIN: DE0007164600 | WKN: 716460 | Symbol: SAP"; field labels Last price, Bid, Ask (with units), Spread absolute/relative, Turnover, Turnover in units, Closing price prev trading day, Day range, 52 week range, Dividend, Market capitalization, Designated sponsor(s), Trading model; "Regular trading hours: 09:00-17:30"; "Trading hours incl. early and late trading: 08:00-22:00". The fetched page did not render live prices, so NO SAP price, spread or volume is quoted; all price examples are made-up round numbers, said as "made-up".
- Xetra hours: Deutsche Börse trading calendar page (https://cashmarket.deutsche-boerse.com/cash-en/trading/trading-calendar-and-trading-hours): "Trading on Xetra takes place from Mondays to Fridays from 9 until 17:30 CET."
- Longer hours: https://live.deutsche-boerse.com/en/xetraplus: "Longer Xetra trading hours for private investors: now from 8:00 a.m. to 10:00 p.m."; "Since December 2025"; "only apply if your bank or broker participates". Said "as of today".
- Delayed quotes: many free sites delay quotes, often 15 minutes (e.g. Yahoo Finance labels SAP.DE "XETRA - Delayed Quote EUR"). Said as "often fifteen minutes", not as a rule.
- ISIN: 12-character international code (ISO 6166), starts with the country code (DE). WKN: 6-character German securities identification number (here 716460, six digits).
- Same share on several venues: SAP pages exist on Xetra (XETR), Frankfurt (XFRA), Boerse Stuttgart, Borsa Italiana Global Equity Market (search results 4 Dec), plus bank/broker venues (MiFID II multilateral and systematic internaliser venues; Hull/Bodie-Kane-Marcus on market microstructure).
- SAP "one of the biggest companies in the DAX": SAP has been among the largest DAX members by market value (DAX index weighting, Deutsche Börse/STOXX). Generic, no number.
- Bid, ask, spread, order book (limit order book), market depth, price impact: Bodie, Kane, Marcus, Investments ch. 3 (How securities are traded); CFA L1 Equity: Market organisation and structure (bid, ask, limit order book, market orders execute at the best ask/bid).
- Spreads widen with lower liquidity, higher uncertainty/volatility and information risk (dealer inventory and adverse selection: Glosten-Milgrom 1985; CFA L1 market organisation). Spreads widening in stress, e.g. March 2020 (BIS Quarterly Review). Stated as mechanism, "usually".
- Designated sponsors on Xetra: firms that quote binding buy and sell prices in less liquid shares to provide liquidity (Deutsche Börse, Designated Sponsor concept; the SAP page has a "Designated sponsor(s)" field). Not claimed that SAP has one.
- Turnover = Deutsche Börse's term for value traded; "Turnover in units" = shares traded (page labels).
- Candlesticks: body = open to close, wicks = high and low; colours vary by site ("usually").
- Made-up example: bid 99.90 / ask 100.10: buy and sell at once loses 0.20 per share = 0.2% of 100 = "about a fifth of a percent".
- Quiz Q1 made-up: 49.95 / 50.05, buy at the ask.

## TAUGHT check (quiz and interview)
| Question | Concepts | Grade |
|---|---|---|
| Interview: last price vs what you pay | last price, ask, spread, order book/size, time stamp | taught FULL in this lesson (def + mechanism + example) |
| Q1 bid/ask, which price | bid, ask, spread | FULL here |
| Q2 wider spread for small company | order book mechanism | FULL here |
| Q3 low-volume move | volume | FULL here |
| Q4 log scale | row 183 FULL (023); one-sentence cue given in the question |

Primer (standalone series rule): share (row 14), price = expectations (row 22), volatility (row 116). No forward pointer to unplayed lessons. Teaser = ep 033 mock interview.

## Critic round 1 (1 FAIL, 5 FIX): all applied with the critic's exact text; also 'always' -> 'usually' measured from the previous close and the 'as of' made a date (critic's not-proven notes). Extended hours effective 1 Dec 2025 (Deutsche Börse circular). Voice risk: 'Xetra' and 'Börse' first appear in the feed.
Round 2: 1 FAIL (three numbers in the new 'as of' sentence) fixed with the critic's exact split; critic: passes once made, no third round needed.
