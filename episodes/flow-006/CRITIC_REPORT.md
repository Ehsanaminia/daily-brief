# F006 critic report (Force 2), Wed 30 Dec 2026, round 1

**Verdict: FAIL, blocked until fixed (2 FAIL, 28 FIX).** All recomputed market numbers match the data. Length: 2201 words without pause tags; 1997 after all fixes (limit 2,000).

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Google break-in facts, 24 and 25 Dec, code of two models, login weakness, normal operations | Alphabet 8-K on StockTitan; Reuters via AOL. Weights not mentioned in the filing. 'Experts said' first disclosed theft from a major Silicon Valley firm | PASS | |
| 2 | Alphabet -1.6 %, Okta +4.5 % | AP closing bell | PASS | |
| 3 | 7-year sale: 44 bn, 4.985 %, 2.30, lowest since Dec 2021; tail 1.5 bp, largest since Dec 2023 | TheStreet; Wallstreetcn on Longbridge (2.296). Monday's 2- and 5-year sales both tailed | PASS | |
| 4 | US 10-year 5.04 to 5.06; touched 5.10 | prices.csv 5.036 to 5.064; AP: 5.03 to 5.06, 'highest level in nearly four weeks' | PASS | |
| 5 | Tankers Monday and Tuesday, fire put out, no casualties reported | Reuters via duke.fm | PASS | |
| 6 | Brent -0.87 % to 89.37, first up over 1 %; API +8.5 m, small fall expected; -0.9 % early Wed | AsiaOne; The Nation; Reuters via AOL (88.57) | PASS | |
| 7 | S&P 500 -0.3 %, about 7,390, a third of a normal day | own script: 7,393.40, -0.34 %, size 0.34 | PASS | |
| 8 | Chip index almost -2 %; chip law Friday | TheStreet -1.9 %; AP 'lost ground recently ahead of Friday's implementation' | PASS | |
| 9 | DAX, Euro Stoxx +0.1 %; Nikkei +1.3 %; Hang Seng +0.5 % | finanzen.ch; ad hoc news 60,755.81 (+1.349 % on our Monday close) and 22,496.09 | PASS | |
| 10 | EEM -0.6 % Monday; Bund 3.37, +4 bp, normal | own script: -0.60 %; sd 4.0 bp | PASS | |
| 11 | Gold -1.26 % and -1.20 %, 3,558; DXY +0.35 % | own script; 22-month high: Reuters | PASS | |
| 12 | Bitcoin about 48,000; VIX about 15.5; HY 3.52 Monday | investingLive 47,890; Yahoo 15.55; macro.csv 3.53 to 3.52 | PASS | |
| 13 | Gold managed money 21 Dec: 129,294 / 23,643 / +105,651; ratio 5.5; 16 Dec +106,910 | own read of cot.csv; Monday date correct (cftc.gov schedule) | PASS | |
| 14 | Calendar: 14:00, 20:00, 21:30, Thu 02:30, holidays | CALENDAR.csv; CFTC schedule re-read (30 Dec, 15:30 ET). Other official pages not re-opened | PASS | |
| 15 | Fed raised in December; over 80 % for January | AP; Yahoo 82 % (CME FedWatch) | PASS | |
| 16 | Desk Talk 'tail' | Correct: high yield above the when-issued yield just before the deadline; not in DESK_TALK.md | PASS | |
| 17 | Two-number limit, advice, disclaimer | Read in full; no advice; checks are questions; disclaimer present | PASS | |
| 18 | "The website TheStreet calls it the biggest drag on the market that day." | Page says 'Alphabet and semiconductors did most of the damage'; chips took about 17 of the 26 points. It never calls Alphabet the biggest drag | **FAIL** | Replace with: "TheStreet says Alphabet and the chip makers did most of the damage to the market that day." |
| 19 | "So the government pays more, but lenders are not more afraid of weak companies." | F2: joins Tuesday's yield rise and auction with Monday's spread. The 29 Dec HY value is not in macro.csv | **FAIL** | Replace with: "So up to Monday, lenders were not more afraid of weak companies. Tuesday's number isn't out yet." |
| 20 | "But on Tuesday, that extra didn't last. The news site AsiaOne reports that Brent, the oil price most of the world looks at, first rose more than one percent. Then it ended the day almost one percent lower, at about eighty-nine dollars a barrel. We did not find a reason that two good sources agree on. So the price tells us what happened, not why." | 'That extra didn't last' is an invented cause (nobody measured the risk premium; an analyst in AsiaOne even speaks of a 'resurgence' of it). FLOW.md also requires 'Separately, price says' | **FIX** | Replace with: "Separately, price says: Brent, the oil price most of the world looks at, first rose more than one percent on Tuesday, reports the news site AsiaOne. Then it ended almost one percent lower, at about eighty-nine dollars a barrel. That tells us what happened, not why." |
| 21 | "A security expert told Reuters much the same. If the thief took only the software that runs the model, he's not that worried. If he took the trained brain of the model, that's a different level of concern. Alphabet's report says code. It doesn't mention the brain." | Content matches Reuters; 'he' means the expert, then the thief, which confuses a listener. Shorter | **FIX** | Replace with: "A security expert told Reuters much the same: stolen software that runs the model isn't that worrying. The trained brain of the model would be a different level of concern. Alphabet's report says code. It doesn't mention the brain." |
| 22 | "If the next auctions go well, this week was just quiet. If they are weak too, America may have to pay more for longer." | 'This week was just quiet' states a cause for the weak auctions; no source read gives the holidays as the reason | **FIX** | Replace with: "If the next auctions go well, the warning light goes out. If they are weak too, America may have to pay more for longer." |
| 23 | "One caution. This was a quiet week between the holidays. Three weak auctions are a warning light, not a proof that lenders have had enough." | Same: hints at a holiday cause without a source (TheStreet does not link them). Also length | **FIX** | Replace with: "One caution: three weak auctions are a warning light, not a proof that lenders have had enough." |
| 24 | "Step three: dearer oil usually means dearer petrol and transport, so inflation rises, and central banks find it harder to cut interest rates." | The Fed is raising, not cutting (AP; the script says so later), so 'harder to cut' misleads | **FIX** | Replace with: "Step three: dearer oil usually makes petrol and transport dearer. That pushes inflation up, and can keep interest rates high." |
| 25 | "to about three thousand five hundred sixty dollars." | Unit missing | **FIX** | Replace with: "to about three thousand five hundred sixty dollars an ounce." |
| 26 | "Later today, the US government publishes its own numbers for oil in storage. If they also show a big rise, that usually pushes oil down." | Release time not confirmed in notes, so 'is due'; mechanism already told in story three. Length | **FIX** | Replace with: "Later today, the US government is due to publish its own oil storage numbers." |
| 27 | "Our three boxes, as always. Price says: what moved, and how much. Flow data says: who holds what, always a little older. And published sources say: news and views, from a named source." | Length | **FIX** | Replace with: "Our three boxes, as always. Price says: what moved. Flow data says: who holds what. Published sources say: news and views, from a named source." |
| 28 | "A picture: a bakery has a famous bread. A thief copies some pages from the kitchen's notebook. How bad is it? That depends on the pages. If they only say how to run the oven, it's annoying. If they hold the full recipe, it's serious." | Length | **FIX** | Replace with: "A picture: a thief copies pages from a famous bakery's notebook. If they only say how to run the oven, it's annoying. If they hold the full recipe, it's serious." |
| 29 | "At the same time, companies that sell protection against hackers often get more customers." | Length | **FIX** | Replace with: "And companies that sell protection against hackers often get more customers." |
| 30 | "The news site Quartz names two reasons: Monday's weak auctions, and waiting for tonight's news from the Fed, the US central bank. We come to that in the calendar." | Quartz names three things, not two (it also names the seven-year sale) | **FIX** | Replace with: "The news site Quartz points to Monday's auctions, and to waiting for Tuesday's auction and tonight's news from the Fed, the US central bank." |
| 31 | "Later that evening came another number. The American Petroleum Institute" | Length | **FIX** | Replace with: "Later, the American Petroleum Institute" |
| 32 | "In plain English. Four words from today." | Follows from the next row | **FIX** | Replace with: "In plain English. Three words from today." |
| 33 | "Inventories. Oil in storage tanks. The cellar full of potatoes." | 'Inventories' is never spoken in the episode, so it is not a word 'from today'; the potato picture was already told | **FIX** | Delete |
| 34 | "Demand. Here, it simply means how many lenders show up, and with how much money. Think of a school play: two bids for each ticket is fine, but last month there was a longer line." | Bid-to-cover measures the amount bid, not the number of lenders; nobody bids for school play tickets | **FIX** | Replace with: "Demand. Here, it means how much money lenders offer. Think of a school play: two people for each ticket is fine, but last month the line was longer." |
| 35 | "But this morning looks weaker. Reuters reports falling shares in early trading in Asia, with South Korea down more than one percent." | F7: an intraday report sits inside the scoreboard of closes. FLOW.md: 'never mixed into the scoreboard of closes' | **FIX** | Delete |
| 36 | "Gold has fallen two days in a row. So who was betting on what, before that?" | Repeats the scoreboard. Length | **FIX** | Delete |
| 37 | "And because so many already expect a rise, the bigger surprise would be doubt." | Our own view on what would surprise traders, without a source. Length | **FIX** | Delete |
| 38 | "If it stays with some code, this is probably a bad week for one company. If more AI companies report the same, it becomes a question for the whole industry: how safe is what they spend all that money on?" | Length | **FIX** | Replace with: "If it was only some code, this is mostly one company's problem. If more AI companies report the same, it becomes a question for the whole industry." |
| 39 | "That's today's Flow. The next big moment is tonight at eight, with the Fed minutes." | Length | **FIX** | Replace with: "That's today's Flow. Next up: the Fed minutes, tonight at eight." |
| 40 | "For Europe and Asia, our own data doesn't have Tuesday's final closes yet, so I use published reports." | Length | **FIX** | Replace with: "For Europe and Asia, I use published reports, because our own data isn't final yet." |
| 41 | "After the holidays, more buyers are at their desks." | Repeats the unsourced holiday explanation. Length | **FIX** | Delete |
| 42 | "We can't see yet if that happened. New numbers come tonight." | The 21:30 release is in the calendar. Length | **FIX** | Replace with: "We can't see yet if that happened." |
| 43 | "usually helps shares in Asia, and the price of copper." | Length | **FIX** | Replace with: "usually helps shares in Asia." |
| 44 | "at two in the afternoon. That's the end of its trading year." | Already said in the first line. Length | **FIX** | Replace with: "at two in the afternoon." |
| 45 | "Here's how it works. If the minutes" | Length | **FIX** | Replace with: "If the minutes" |
| 46 | "Now the real numbers. This group" | Length | **FIX** | Replace with: "This group" |
| 47 | "That sounds like plenty, but it's the lowest number since December 2021." | Length | **FIX** | Replace with: "That's the lowest since December 2021." |

## Check 6: questions
No quiz or interview question, no Call it today (next: jobs report on 8 Jan). Nothing to grade.

## Not proven (change nothing)
- ICI: I could not confirm on ici.org that the week to 16 Dec is still the newest; the script relies on notes.md.
- The Alphabet filing says the attacker entered a standalone cloud testing environment; the script leaves that out.
- Bond auction: the script does not say that all winners get the same rate; acceptable simplification.
- The BoJ, Xetra, NYSE and China PMI pages were not re-opened.

Educational, not financial advice.

## Round 2 (changed lines, flow and length)

**Verdict: PASS.** All 30 replacements (2 FAIL, 28 FIX) are in the script word for word; no old text is left. Length: 1,997 words without pause tags (limit 2,000). "Three words from today" matches the three words explained. The deleted lines leave no broken references, and no new cause, number or advice was added. The "Not proven" points of round 1 stay as they are.
