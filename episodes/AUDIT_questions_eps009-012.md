# Audit: were the questions really taught? Episodes 009 to 012

Critic: independent agent, 29 Nov 2026. Source: `daily-brief/episodes/0NN/script.txt` (spoken text). The grades come from `TAUGHT_draft.md` (same folder). Read only; nothing in the repo was changed.

**Rules applied (stricter than the 001-008 audit):**
- **OK**: every concept needed for the question *and* its model answer is FULL (definition + mechanism + example in a lesson), in that episode or earlier.
- **GAP**: at least one needed concept is only LIGHT or MENTIONED.
- **RISK**: everything is FULL, but the question asks for recall of a concept last explained more than 3 episodes earlier, with no review in between.
- Severity, my judgement: **core** = the concept being asked about is the weak one. **minor** = the weak concept is only in the model answer, or is one of several acceptable answers.

## Summary

- **Items checked: 37.** These are 4 interview questions with model answers, 20 quiz questions with model answers, and 13 sprint words (ep 012).
- **OK: 25. GAP: 9. RISK: 3.**
- **The GAPs, by concept:** expense ratio / net-of-fees (3 items: 011 Q4, 012 sprint "net return", 012 interview), tracking error, survivorship bias / peer group (2 items), asset allocation, inflation, IRR / GIPS / private equity, and risk-adjusted performance.
- **The RISKs** are all in the ep 012 "from last week" block: credit risk (Q5), mutual fund vs ETF (Q6) and lenders before shareholders (Q7). Each was last explained 6 to 9 episodes earlier, with no review in between.
- **Ep 011 Q4 (expense ratio)** fails on both counts. It was LIGHT in ep 004: one paragraph whose "why" lives only inside a 20-year calculation. Since then it got only one-line mentions (ep 005 sprint, ep 006, ep 009). The listener's complaint is justified.
- **Pattern to fix in the pipeline.** Terms defined in one clause on the way to something else get quizzed later as if they were lessons. This happened with expense ratio in 004, survivorship bias and tracking error in 010, and gross/net and IRR in 009. Rule suggestion: before a term goes into a quiz or sprint, check the TAUGHT ledger. If the term is not FULL, either re-teach it in that episode's lesson (definition, mechanism, example) or drop it from the quiz.

## Task 2: per-item audit

| Ep | Item | Concepts needed → grade (ep) | Verdict |
|---|---|---|---|
| 009 | Interview: when do TWR and MWR differ, which judges the manager? (model answer adds IRR, GIPS, private equity) | TWR FULL (009); MWR FULL (009); cash-flow timing FULL (009); **IRR LIGHT (009)**; **GIPS LIGHT (009)**; **private equity LIGHT (009)** | **GAP (minor)**: the core answer is taught; the model answer leans on three one-line terms |
| 009 | Q1 price +5% plus dividend: total return higher or lower? | Total vs price return FULL (009); dividend FULL (002) | OK |
| 009 | Q2 −50% then +50%: back to start? | Loss/gain asymmetry FULL (009) | OK |
| 009 | Q3 money pours in before a fall: which is lower, TWR or MWR? | TWR, MWR FULL (009) | OK |
| 009 | Q4 (from ep 006) return left after inflation? | Real return FULL (006, one-line review in 009 lesson); **inflation LIGHT (never given its own definition)** | **GAP (minor)**: "real return" is taught, but the word it depends on, inflation, was never defined |
| 010 | Interview: what makes a good benchmark, why does it matter? | Benchmark FULL (010); 5 properties FULL (010); total-return basis FULL (009); currency FULL (010); fake-skill example FULL (010) | OK |
| 010 | Q1 fund 8%, benchmark 10%: value added? | Active return FULL (010) | OK |
| 010 | Q2 dollar rises vs euro: euro return higher or lower? | Currency effect FULL (010); exchange rate LIGHT (003 news) but the mechanism is taught in 010 | OK |
| 010 | Q3 why is a peer-group middle fund a weak benchmark? | **Peer group LIGHT (010)**; **survivorship bias LIGHT (010)**; investable / specified in advance FULL (010) | **GAP (core)**: the subject of the question got 3 sentences and no example. Partly saved because "you can't invest in it" uses a FULL property |
| 010 | Q4 (from ep 004) fund that copies an index? | Passive FULL (004), re-explained in 010 lesson | OK |
| 011 | Interview: what does 20% volatility mean in practice? | SD, volatility FULL (011); two-thirds / 95% range FULL (011); fat tails FULL (011); permanent loss FULL (011) | OK |
| 011 | Q1 gold or S&P 500: which swung more? | Volatility FULL (011); data recall from the same lesson | OK |
| 011 | Q2 does volatility grow in a straight line with time? | Square root of time FULL (011) | OK |
| 011 | Q3 same average return, one more volatile: which ends with more? | Arithmetic vs geometric FULL (009); volatility drag FULL (009+011) | OK |
| 011 | Q4 (from ep 004) fund's yearly fee as % of your money? | **Expense ratio LIGHT (004)**: one paragraph, "why" only inside a calculation; one-line mentions in 005, 006, 009; never re-taught | **GAP (core)** + weak recall support (7 episodes since the only explanation) |
| 012 | Sprint: total return | FULL (009) | OK |
| 012 | Sprint: net return | **Gross/net LIGHT (009)**; **expense ratio LIGHT (004)** | **GAP (core)** |
| 012 | Sprint: geometric mean | FULL (009) | OK |
| 012 | Sprint: time-weighted return | FULL (009) | OK |
| 012 | Sprint: money-weighted return | FULL (009) | OK |
| 012 | Sprint: benchmark | FULL (010) | OK |
| 012 | Sprint: active return | FULL (010) | OK |
| 012 | Sprint: survivorship bias | **LIGHT (010)**: one sentence inside the peer-group paragraph | **GAP (core)** |
| 012 | Sprint: standard deviation | FULL (011) | OK |
| 012 | Sprint: volatility | FULL (011) | OK |
| 012 | Sprint: fat tails | FULL (011) | OK |
| 012 | Sprint: tracking error | **LIGHT (010, 011)**: two definitions, no example, and the "how far" is never shown with a number | **GAP (core)** |
| 012 | Sprint: volatility drag | FULL (009+011) | OK |
| 012 | Q1 price-only 6% plus income: total higher or lower? | FULL (009) | OK |
| 012 | Q2 tech fund vs S&P 500 in a tech-led week | Wrong benchmark FULL (010) | OK |
| 012 | Q3 15% vs 57% vol: wider range of normal years? | Volatility + range reading FULL (011) | OK |
| 012 | Q4 (ep 003) rates up: bond prices, and why? | See-saw FULL (003), reviewed 004, 005, 006, 007 and in the 012 lesson; coupon FULL (003) | OK |
| 012 | Q5 (ep 003) strong government or weaker company: who pays more, why? | Credit risk FULL (003), last touched 006/007 in one-line form; **no review 008 to 011**; not in the 012 lesson | **RISK** |
| 012 | Q6 (ep 004) mutual fund vs ETF: how bought and sold | Mutual fund, ETF FULL (004); ETF sprint line in 005; **mutual fund not mentioned since 004** | **RISK** |
| 012 | Q7 (ep 002) who is paid first, lenders or shareholders; what it says about share risk | Claim priority FULL (002), last explained 003; **no review 004 to 011** | **RISK** |
| 012 | Q8 (ep 001) decision on how much goes into stocks, bonds, other? (answer links to blended benchmark) | **Asset allocation LIGHT (001)**: defined and called "the most important decision", but *why* is never explained; 60/40 example only as an aside in 010. Blended benchmark FULL (010) | **GAP (core, recall is fine)** |
| 012 | Interview: client says 12%, was it good? | Total vs price FULL (009); **after fees: gross/net LIGHT (009), expense ratio LIGHT (004)**; TWR/MWR FULL (009); benchmark + currency FULL (010); volatility FULL (011); **"extra risk is not skill" LIGHT (010 aside, 012 link)** | **GAP (minor)**: the structure is taught, but two of the four checks rest on LIGHT concepts |

Note outside the question list: the ep 012 worked example says a copy fund lands "just below, by about its fee" and the active return is "roughly minus the fee". This also relies on the LIGHT expense ratio.

## Task 3: "Fixing gaps" refreshers (spoken style, for the next episode)

No formulas and no step-by-step arithmetic. Each refresher gives the mechanism, then one round-number example.

**1. Expense ratio (GAP, ep 011 Q4).**
Every fund charges a yearly fee for running it, and that fee is called the expense ratio. It is quoted as a percentage of the money you have in the fund. It is taken quietly out of the fund's value, so you never get a bill, and that is why people forget it. Put ten thousand euros in a cheap index fund and the fee is a few euros a year. In an expensive active fund it can be around a hundred. The fee comes out every year, whether the fund went up or down. So the higher the fee, the less of the market's return reaches you, and over many years that gap keeps growing, because the money lost to fees never gets to grow.

**2. Net return, gross versus net (GAP, 012 sprint and interview).**
Gross return is what the investments earned before costs. Net return is what is left for you after the fund takes its fees, so net is always a little lower. The gap between the two is roughly the expense ratio. If a fund's investments earned eight percent and the fee is one percent, you keep about seven. When someone quotes you a return, the first question is: is that before or after fees? Only the net number is money in your pocket.

**3. Inflation (GAP, 009 Q4).**
Inflation is the general rise in prices over time: the same shopping basket costs more each year. When prices rise, each euro buys a bit less, so your money loses buying power even if the number in your account stays the same. If your savings grow five percent but prices rise three percent, you can only buy about two percent more than before. That leftover is the real return. When inflation goes up, the real return goes down, unless the interest you earn rises too.

**4. Survivorship bias and peer-group benchmarks (GAP, 010 Q3, 012 sprint).**
Funds that do badly often get closed or merged, and then they disappear from the list of funds people look at. So if you average only the funds that still exist today, you are averaging the survivors, and the group looks better than it really was. Imagine a hundred funds started ten years ago, and the twenty worst were shut down: the average of the eighty left looks good because the losers have quietly left the room. That is why comparing a fund with "the middle of its peer group" is weak. The group changes after the fact, you don't know who is in it in advance, and you cannot invest in it.

**5. Tracking error (GAP, 012 sprint).**
Tracking error measures how much a fund's return wanders away from its benchmark from period to period. It does not measure whether the fund is above or below the benchmark. It measures how unpredictable the gap is. An index fund that copies the benchmark almost exactly has a tiny tracking error, maybe a tenth of a percent a year. An active manager making bold bets might be several points away in either direction, so its tracking error might be five percent. More tracking error means the manager is taking bigger bets. Without any, an active fund is just an expensive copy.

**6. Asset allocation (GAP, 012 Q8).**
Asset allocation is how you split money between big groups like stocks, bonds and cash. It matters most because these groups behave very differently: stocks swing a lot and grow more over time, while high-quality bonds swing less and often hold up when stocks fall. So the split decides most of how bumpy the ride is and roughly how much you can expect to earn. Picking which single company to buy matters far less. A portfolio that is ninety percent stocks might fall by about a third in a bad year. One that is thirty percent stocks might fall about a tenth. Same market, very different experience, just from the split.

**7. Taking more risk is not skill (GAP, 012 interview).**
In a rising market, a manager who holds riskier things than the benchmark, like small or very volatile companies, will often beat it without any real skill. They simply had more exposure to the rise. The same bet usually hurts them when markets fall. So when a fund beats its benchmark, ask whether it also swung much more than the benchmark. If it did, the "win" may just be extra risk that happened to pay off this time. Professionals look at return and risk side by side, and later in the course you'll meet tools that put them in one number.

**8. IRR, GIPS and private equity (GAP, 009 interview model answer).**
The internal rate of return is the investor's own yearly return, after taking into account exactly when they put money in and took it out. It is the money-weighted return under its professional name. Money that sat in the fund during a good year counts heavily, and money that arrived late counts less. Most fund reports instead use the time-weighted number, because the global reporting rules for asset managers, called GIPS, say so for normal funds. Private equity is the exception: there the manager decides when to collect investors' cash and when to pay it back, so the manager controls the timing and is judged on the IRR.

**9. Credit risk (RISK, 012 Q5).**
Credit risk is the chance that a borrower doesn't pay you back in full. Lenders want to be paid for that danger, so a weaker borrower has to offer a higher interest rate to find anyone willing to lend. A strong government might borrow at around four percent, while a shaky company might have to pay eight or more. So a higher rate is not a free gift. It is the price of the extra chance of losing money.

**10. Mutual fund versus ETF (RISK, 012 Q6).**
Both are baskets of investments shared by many people. The difference is how you buy and sell. A mutual fund is priced once a day, after the markets close, so every order that day gets the same price. An ETF trades on the stock exchange all day like a single share. You can buy at ten in the morning and sell at two in the afternoon at the live price. That flexibility, plus usually low fees, is why ETFs became so popular.

**11. Lenders are paid before shareholders (RISK, 012 Q7).**
When a company gets into trouble, it pays the people it owes first: workers, suppliers and lenders, including bondholders. Shareholders are owners, so they only get what is left after everyone else, and sometimes nothing is left. If a failed company has a hundred left over but owes a hundred to lenders, the shareholders get zero. That is why shares are riskier than bonds of the same company. It is also why shareholders expect a higher return over time for carrying that risk.

## Suggested segment order for the next episode

Run 1 (expense ratio) and 2 (net return) back to back as one block, because they are one idea. Then 3, 6, 9, 10 and 11, the basics. Then 4, 5, 7 and 8, last week's newer terms. If time is short, 1+2, 4, 5 and 6 are the most important. Do not quiz any of these terms again until they have had this segment.
