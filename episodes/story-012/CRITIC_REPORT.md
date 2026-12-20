# CRITIC_REPORT: S012, Harry Markowitz: the man who priced diversification (Sat 26 Dec 2026)
Critic: fresh agent, 19 Dec 2026, round 1. Checks: CRITIC.md 1-5 and 7-10 (check 6 not applicable), STORIES.md sections 2, 3, 4, 7 (S1-S6), stories/TOPICS.md rows S012/S013.
Sources fetched independently: nobelprize.org Markowitz biographical (autobiography, Les Prix Nobel 1990); nobelprize.org Sharpe biographical; UC San Diego Today obituary (3 Jul 2023); Varian 1993 JEP (Miami U. copy); Miller 1999 JPM (Kentucky PSC copy); Estrada (EFMA 2008 PDF); jasonzweig.com "What Harry Markowitz Meant"; JOIM index page for Markowitz 2006 "de Finetti Scoops Markowitz" (title and issue only, text behind login). Searches: Michaud 1989 FAJ abstract wording; Roy/FAJ 1999 wording. Not reached (web-fetch budget ran out / paywall): the Nobel lecture page itself (Friedman passage checked via Varian and Miller instead); full FAJ 1999 text.
Mechanical: spoken words (grep -v '^\[pause' | wc -w) = 1,744; `[pause 60]` once; model retelling 94 words; last line exactly "Educational, not financial advice."

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Opening question: "who first turned the old advice ... into a method" | Not safe. The script itself says Roy had a similar idea the same year, and Markowitz himself later published "de Finetti Scoops Markowitz" (J. Investment Management 4(3), Q3 2006), crediting Bruno de Finetti's 1940 work. "First" is contradicted by Markowitz's own words | FIX | Line 1: "Today's question: who turned the old advice "don't put all your eggs in one basket" into a method, and what did he do with his own savings?" (Optional, not blocking, for the people map: "And in two thousand six, Markowitz himself wrote a paper crediting the Italian mathematician Bruno de Finetti, who had used a similar idea years earlier, for insurance." If used, add Markowitz 2006 JOIM 4(3) to notes.md.) |
| 2 | Course links ep 027, 035 (opening), 036, 057 | 027/script.txt line 9 (Markowitz 1952, Nobel); 035 lines 33-37 (frontier, Markowitz 1952 J. Finance, sell-off correlations), line 39 (Michaud, optimiser piles in by luck; also line 57); 036 line 19 (Sharpe, CAPM, 1990 Nobel); 057 lines 9, 33-35 (ability vs willingness). All played (3, 5, 5, 12 Dec) | PASS | |
| 3 | Died June 2023, aged 95; born Chicago, August 1927 | UCSD: died June 22, aged 95, born Aug. 24, 1927, Chicago | PASS | |
| 4 | Only child of Morris and Mildred, small grocery store; never aware of the Great Depression | NOB-HM verbatim ("the only child of Morris and Mildred Markowitz who owned a small grocery store"; "I never was aware of the Great Depression") | PASS | |
| 5 | Comics, adventure magazines, popular physics and astronomy, then philosophers; Hume's ball | NOB-HM (comic books and adventure magazines such as The Shadow; popular accounts of physics and astronomy; then philosophers and Darwin; Hume: no "necessary proof that it will fall the thousand-and-first time"). Paraphrase fair; Hume was Scottish | PASS | |
| 6 | Chicago, chose economics; drawn by the economics of uncertainty | NOB-HM ("eventually it was the 'Economics of Uncertainty' which interested me") | PASS | |
| 7 | Student member of Cowles Commission; adviser Marschak | NOB-HM (student member); UCSD ("His dissertation advisor was Jacob Marschak") | PASS | |
| 8 | Chance conversation; Marschak thought it reasonable; finance professor's reading list | NOB-HM ("a chance conversation suggested ... applying mathematical methods to the stock market"; Marschak "reasonable"; Marshall Ketchum "provided a reading list"). NOB-HM does not call Ketchum a finance professor (see Not proven) | PASS | |
| 9 | One afternoon in the library, Williams, The Theory of Investment Value (1938); share worth today's value of future payments | NOB-HM ("one afternoon in the library while reading John Burr Williams's Theory of Investment Value"; "present value of its future dividends") | PASS | |
| 10 | Expected return only -> one share; investors spread money; so risk too; variance | NOB-HM ("one need invest only in a single security"; "Variance came to mind as a measure of risk") | PASS | |
| 11 | Portfolio risk depends on how parts move together; beach shop picture | NOB-HM ("portfolio variance depended on security covariances"); picture correct and clear | PASS | |
| 12 | March 1952, J. Finance, "Portfolio Selection"; aged 24; about fifteen pages | Varian 1993 references: J. Finance, March 1952, pp. 77-91 = 15 pages; Aug 1927 to Mar 1952 = 24 | PASS | |
| 13 | Part three placed before part four's "In nineteen fifty-two, Markowitz joined RAND" | Time order (STORIES s.2): the defence came later (PhD 1954 per UCSD notes, after he had left for RAND in 1952 per NOB-HM). As written, part four jumps back without saying so, and listeners will hear RAND as after the defence | FIX | Line 43: "Back in nineteen fifty-two, before that defence, Markowitz had joined the RAND Corporation in California, a research centre that worked on hard planning problems." |
| 14 | Friedman objected at defence: not economics, so no economics doctorate; later Nobel; he got the degree | Varian 1993 (Friedman argued portfolio theory was not part of economics, so he should not get a Ph.D. in economics); Miller 1999 (Friedman initially voted against it, felt it wasn't really economics); Friedman Nobel 1976 | PASS | |
| 15 | Markowitz conceded: "not part of economics. But now it is." | Varian quotes Markowitz (1991, J. Finance, "Foundations of portfolio theory"): "...portfolio theory was not part of Economics. But now it is." Spoken quote is only "But now it is." Nobel lecture page itself not fetched | PASS | |
| 16 | Miller: business-school in character; Sharpe turned it into economics | Miller 1999 JPM: Markowitz model "business school, micro normative"; Sharpe turned it into the CAPM, an "economics department, macro normative" model. Script paraphrase fair | PASS | |
| 17 | RAND 1952; met Dantzig; credited Dantzig's techniques; linear programming defined | NOB-HM ("joined the RAND Corporation in 1952"; Dantzig joined shortly after; later work reflects "the optimization techniques I learned from George") | PASS | |
| 18 | Tobin invitation to Yale 1955-56; book 1959; "might never have been written" | NOB-HM ("written at the Cowles Foundation at Yale during the academic year 1955-56"; "not clear that Markowitz (1959) would ever have been written if it were not for Tobin's invitation") | PASS | |
| 19 | Tobin's 1958 paper on risk and money | Tobin 1958, "Liquidity Preference as Behavior Towards Risk", RES 25(2), 65-86 (whole no. 67); Varian 1993 describes it (riskless asset, straight line). Citation in notes correct | PASS | |
| 20 | People map: "Williams was the book that set the problem." | Williams is a person, not a book: wrong as spoken | FIX | Line 47: "Now the map. Williams wrote the book that set the problem. Marschak was the adviser. Dantzig supplied the tools. Tobin gave him the time to write the book." (rest of line unchanged) |
| 21 | Roy 1952 paper called "Safety First" | Title is "Safety First and the Holding of Assets", Econometrica 20(3), July 1952, 431-449. A quoted title must be the real title | FIX | Line 47: "...the British economist A. D. Roy published a paper called "Safety First and the Holding of Assets", with a similar idea." |
| 22 | 1999: Roy could claim an equal share of the honour of being called the father of portfolio theory | FAJ 1999 full text not reached (CFA login; Emerald Sullivan page paywalled). The wording matches the widely reproduced sentence (p. 6: "I am often called the father of modern portfolio theory (MPT), but Roy (1952) can claim an equal share of this honor"). Paraphrase, said as "Markowitz wrote" | PASS (not fetched; see Not proven) | |
| 23 | Around 1960 Sharpe at RAND needed a topic; told to ask Markowitz; not on committee, role like adviser; "My debt to him is truly enormous." | NOB-WS: joined RAND 1956; "Fred Weston suggested that I might see if Harry Markowitz, who was then at RAND, had any ideas"; "Although Harry was not on my committee, he filled a role similar to that of dissertation advisor"; "My debt to him is truly enormous." (verbatim); PhD 1961 | PASS | |
| 24 | Sharpe built CAPM (ep 036); 1990 Nobel shared by Markowitz, Sharpe, Miller | NOB-WS; Miller 1999; ep 036 line 19 | PASS | |
| 25 | Early 1960s at RAND, SIMSCRIPT; later a product of a company he co-founded | NOB-HM (returned to RAND early 1960s; SIMSCRIPT; co-founded CACI with H. Karr; CACI supports SIMSCRIPT II.5) | PASS | |
| 26 | IBM, several universities, UCSD portfolio theory 2007-2019 | UCSD (RAND, IBM; Rutgers, Wharton, UCLA, UCSD; adjunct professor 2007 until retiring 2019, taught portfolio theory) | PASS | |
| 27 | Zweig interview published 1998; savings set up in the 1950s; should have computed co-variances and frontier; grief image; quote "minimize my future regret ... fifty-fifty" | jasonzweig.com: interview late 1997, Money, January 1998; allocation mid-1950s (2009 interview: 1952); "I should have computed the historical co-variances of the asset classes and drawn an efficient frontier. Instead, I visualized my grief..."; quote verbatim ("50/50") | PASS | |
| 28 | 2009 interview: 50/50 then, not now; now spread across asset classes like efficient portfolios; Zweig warns against "experts never follow own advice" | jasonzweig.com ("Now I don't do that..."; asset classes like efficient portfolios; "misleading to use them as evidence that economists never do that or can't do that") | PASS | |
| 29 | What it teaches 1: move together; sell-off correlations rise | ep 035 line 37; mechanism stated (what goes up/down, why) | PASS | |
| 30 | Michaud 1989: optimisers maximise the effects of errors in inputs | FAJ 45(1) abstract wording "maximize the effects of errors in the input assumptions" (search result; also ep 035 line 39) | PASS | |
| 31 | 1959 book: semi-variance tends to produce better portfolios; variance kept for cost, convenience, familiarity; several times as long to compute | Estrada quotes Markowitz 1959 ch. IX: analyses based on S "tend to produce better portfolios than those based on V"; variance has an edge "with respect to cost, convenience, and familiarity"; "two to four times as much computing time" is Estrada's paraphrase (not quoted in script, so fine). "Several times" for 2-4 is acceptable | PASS | |
| 32 | Fourth lesson: regret, link to ep 057 willingness | Ep 057 teaches willingness vs ability (no mention of regret). "You met this split" is a fair pointer: his fear chose the mix (willingness), not a computation | PASS | |
| 33 | Counter-view / limit (check 4, portrait rule) | Friedman and Miller (not economics), Roy's equal claim, Michaud estimation error, his own semi-variance doubt, 50/50 savings as the real limit, told fairly with 2009 clarification and Zweig's caution. Strongest scholarly counter on priority (de Finetti 1940) handled by #1 | PASS (after #1) | |
| 34 | Causes (check 3, S3) | Every "why" is Markowitz's own published reason (library reasoning, regret, cost/convenience); no market-move causes | PASS | |
| 35 | Overlap S4 (ep 035 frontier, ep 036 CAPM) | Frontier given in one sentence ("for any level of risk, find the mix with the highest expected return") and pointed back; CAPM named only and pointed to 036; no re-teaching of mechanics | PASS | |
| 36 | At most two numbers per sentence (check 7) | Scripted scan plus hand check: max two (e.g. "June twenty twenty-three, aged ninety-five"; "nineteen fifty-five and fifty-six"; "from two thousand seven to two thousand nineteen") | PASS | |
| 37 | Spoken formula or worked arithmetic | None | PASS | |
| 38 | New terms explained (check 5) | Cowles Commission, variance, linear programming, semi-variance, SIMSCRIPT ("a computer language for simulation") explained; frontier, optimiser, expected return, CAPM point back to 035/036 | PASS | |
| 39 | Tell-back prompt and model retelling use only told facts | Every fact told in parts one to five; 94 words | PASS | |
| 40 | Model retelling: "Yet for his own savings, to minimise regret, he simply split them fifty-fifty." | Drops the "at first / back then" the episode stresses; heard alone it repeats the claim Zweig warns against and that his 2009 words correct (portrait fairness, S1) | FIX | Line 81 (last sentence of the retelling): "Yet when he first set up his own savings, to minimise regret, he simply split them fifty-fifty." |
| 41 | Teaser: Germany 1923, Monday | TOPICS S013 Mon 28 Dec, Germany 1923 hyperinflation and the Bundesbank. Teaser claims no cause ("how it happened", "what Germany's central bank took from it") | PASS | |
| 42 | Sources line, show notes | Names his autobiography and papers, Sharpe, Varian, Miller, UCSD, Zweig; "The sources are in the show notes" present. Not a listed-company leader, so no shares line needed | PASS | |
| 43 | Shape S6 | Opening, five parts with [pause 1], What it teaches, tell it back, [pause 60], model, teaser, sources, last line. 1,744 words | PASS | |
| 44 | Rules (check 10) | No advice; ends "Educational, not financial advice."; no personal data | PASS | |
| 45 | Language and TTS (check 8) | No typos found; numbers written as words; quote keeps American "minimize" (fine, it is his spelling). See TTS note below | PASS | |

## Not proven (listed; they change nothing)
- FAJ 1999 "equal share of this honor" (#22): wording matches the widely reproduced p. 6 sentence, but the critic could not open the FAJ text; the writer should keep the paraphrase (not a direct quote) and, if possible, confirm page 6 from the FAJ PDF.
- Ketchum as "a finance professor": NOB-HM names Professor Marshall Ketchum but not his field. He taught finance at the Chicago business school (critic's knowledge, not fetched). If unsure, say "Another professor gave him a reading list."
- Friedman passage: checked via Varian 1993 and Miller 1999, not on the Nobel lecture page itself (fetch budget ran out). Both secondary sources are tier 2 and agree.
- Estrada (#31) is cited as a working paper; it was also published (Journal of Applied Finance, 2008). Notes could add that; it is a quote of Markowitz's own 1959 book either way.
- "Germany's central bank" in the teaser: in 1923 that was the Reichsbank; the Bundesbank (the lesson's subject) came later. "What Germany's central bank took from it" is still correct for the Bundesbank. S013 should make the distinction clear.
- edge-tts may read "SIMSCRIPT" letter by letter, and "Michaud" or "Marschak" oddly; check on the render.
- "Part five. The man who split his savings in half": strictly he split his retirement contributions; fine as a headline since the quote says "contributions".

Overall: 40 PASS, 5 FIX (#1, #13, #20, #21, #40), 0 FAIL.

## Writer response, round 1 (19 Dec 2026)
| # | Change made |
|---|---|
| 1 | Line 1: "first" removed (critic's text). |
| 13 | Line 43: "Back in nineteen fifty-two, before that defence, Markowitz had joined the RAND Corporation..." |
| 20 | Line 47: "Williams wrote the book that set the problem." |
| 21 | Line 47: full title "Safety First and the Holding of Assets"; notes updated with Econometrica 20(3), July 1952. |
| 40 | Line 81: "Yet when he first set up his own savings, to minimise regret, he simply split them fifty-fifty." |
| not proven (Ketchum) | Line 19: "Another professor gave him a reading list." (field not claimed). |
Spoken words now 1,756.

## Round 2 (critic, 19 Dec 2026)
Scope: only the lines changed in the writer response (script lines 1, 19, 43, 47, 81) and matching notes.md rows (39, 55, 78). No new web fetches; judged against round 1 evidence (NOB-HM, UCSD, Econometrica citation, Markowitz 2006 JOIM).
Mechanical: spoken words (grep -v '^\[pause' | wc -w) = 1,756 (within 1,600-1,850); `[pause 60]` present (line 79); last line exactly "Educational, not financial advice." (ends with newline only).

| # | Changed line | Result | Exact fix |
|---|---|---|---|
| 1 | Line 1: "who turned the old advice ... into a method, and what did he do with his own savings?" | PASS. "First" gone, so no priority claim against Roy 1952 or de Finetti 1940; no numbers; grammar fine. Notes row 78 records the reason | |
| 13 | Line 43: "Back in nineteen fifty-two, before that defence, Markowitz had joined the RAND Corporation in California, a research centre that worked on hard planning problems." | PASS. Time order now clear (RAND 1952 per NOB-HM, before the Chicago defence; PhD 1954 per UCSD); past perfect correct; one number; "that defence" points clearly to part three; RAND explained in the same sentence | |
| 20 | Line 47: "Williams wrote the book that set the problem." | PASS. Person/book error fixed; parallel with the other map sentences | |
| 21 | Line 47: "published a paper called "Safety First and the Holding of Assets", with a similar idea." | PASS. Real full title (Econometrica 20(3), July 1952, 431-449), matches notes rows 22 and 55; sentence has one number ("nineteen fifty-two"; "the same year" adds none) | |
| 40 | Line 81: "Yet when he first set up his own savings, to minimise regret, he simply split them fifty-fifty." | PASS. Now matches part five ("first set up", 2009 clarification) and Zweig's caution; uses only told facts (S5); one number; model retelling still about 95 words | |
| Ketchum | Line 19: "Another professor gave him a reading list." | PASS. No field claimed, consistent with NOB-HM; notes row 39 updated to match; "Another" reads naturally after Marschak | |

No new problems found: no new fact beyond the cited sources, no sentence with more than two numbers, no unexplained term, no unsourced cause, no grammar or typo issue in the changed lines.

Round 2 verdict: PASS
