# Ep 101 notes (Tue 22 Dec 2026, slot C, FP-1 Net long, net short and netting)
Futures positioning mini-series 1 of 3 (Ehsan, 21 Dec; WRITER.md section 2). HARD lesson. Three ideas: open interest, netting, hedge vs bet.

## Claims and sources
- Futures recap (long, short, margin): CFTC education pages; ep 067, ep 090 (clearing house deposits).
- Open interest = futures contracts entered into and not yet offset; "The aggregate of all long open interest is equal to the aggregate of all short open interest." CFTC explanatory notes https://www.cftc.gov/MarketReports/CommitmentsOfTraders/ExplanatoryNotes/index.htm ; CME https://www.cmegroup.com/education/courses/introduction-to-futures/open-interest.html . (CME's course example counts both sides; we use the CFTC count, one per contract.)
- Gold futures, managed money, futures only, positions as of Wed 16 Dec 2026: long 131,231, short 24,321, net +106,910; open interest 365,321 (not spoken). News Lab data/cot.csv, from CFTC Disaggregated report (publicreporting.cftc.gov 72hh-3qpy). Spread positions of the group net to zero, so everyone else is net short 106,910.
- Hedge with a wheat farmer selling futures: CFTC https://www.cftc.gov/LearnAndProtect/EducationCenter/economicpurpose . Our euro numbers are made up: sell at 200; price 150: wheat -50, futures +50 = 200; price 250: wheat +50, futures -50 = 200. Basis risk and margin calls ignored (first lesson).
- Trader classification by the CFTC is one category per trader per commodity, an approximation: same explanatory notes.
- Barrick: fixed-price "Gold Hedges" on 3.0 m ounces, mark-to-market about -1.9 bn dollars at 7 Sep 2009 (spot 993); Form F-10, Sep 2009 https://www.sec.gov/Archives/edgar/data/0000756894/000119312509188593/df10.htm . 1 Dec 2009: "Barrick's gold production and reserves are now completely unhedged"; "will now fully benefit from increases in the gold price"; settled for 2.1 bn at an average 1,070 an ounce; funded by 3.9 bn net equity plus 1.25 bn debt. https://www.barrick.com/English/news/news-details/2009/Barrick-Completes-Elimination-of-All-Gold-Hedges/default.aspx . These were contracts with banks, not exchange futures: said so. Barrick itself cited "an increasingly positive outlook on the gold price" (F-10).

## Questions: concepts needed
Q1 open interest (101). Q2, Q3 netting (101). Q4 short selling loss without limit (row 424 FULL ep 087, cue given) + hedge (101). Interview: hedge vs bet (101).
Teaser: Wed 23 Dec C = FP-2 trader groups; Sat 26 Dec = FP-3 paired trades.
