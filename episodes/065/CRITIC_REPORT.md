Overall: FIX/FAIL (3 FIX items, no FAIL; all one-sentence changes)

# CRITIC REPORT: ep 065, D "Review of the week" (Sun 13 Dec 2026, round 1)
Critic: a fresh agent that did not write the script. Inputs: script.txt, notes.md, meta.json, scripts of eps 043, 044, 048, 049, 050, 056, 057, 058, 059, 060, 061, 062, 063, 064 (current files), ledgers 062/063/064, TAUGHT.md, WRITER.md section 2, CRITIC.md, CURRICULUM_v4.md W6, STATUS.md.

Spoken words (without [pause] lines): 1,818 (target about 1,600 to 1,900). With the fixes: about 1,850. Ends with "Educational, not financial advice." No market numbers (review; Friday closes pointed to ep 062), so check 2 has nothing to recompute.

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 date, slot, "markets closed, go back to episode sixty-two" | meta 062: A, 13 Dec, Friday closes | PASS | — |
| 2 | L7 "the most important check is custody: a separate firm holds the clients' securities, and its records don't depend on the manager's word" | Ep 058 / TAUGHT row 304: custody = a firm holds and keeps safe clients' securities (not necessarily a separate firm). Ep 062 L67: "If that custodian is independent, its records don't depend on the manager's word." As written, custody is defined as independent custody, so the next sentence (Madoff's own firm held the assets, i.e. self-custody) contradicts the definition. Check 1 / faithfulness | FIX | Replace "So the most important check is custody: a separate firm holds the clients' securities, and its records don't depend on the manager's word." with "So the most important check is independent custody: a separate firm holds the clients' securities, so its records don't depend on the manager's word." |
| 3 | L7 Madoff: own firm held assets and wrote statements; returns unusually steady | Ep 062 L69, L73 | PASS | — |
| 4 | L9-13 Q1 two warning signs; "Good checks make trust cheap" | Ep 062 L65, L73 (near-verbatim, same day) | PASS | (see not-proven 1) |
| 5 | L15-21 priority of transactions, Standard six; big order pushes price up; client may pay more | Ep 063 L69, L77; CFA Standards of Practice Handbook VI(B) (front-running disadvantages clients). "client may pay a higher price" is the standard consequence, not a new claim | PASS | — |
| 6 | L23 Fama-French method (subtract own alpha, redraw whole months many thousands of times, count stars) | Ep 064 L19 (10,000 runs, same months for all funds). Check 9: alpha basis stated in notes.md (064 multi-factor alpha on excess returns) | PASS | — |
| 7 | L29 "And Fama and French found that, after costs, few funds have enough skill to cover them." | Check 4 and 8. Ep 064 L27 gave the counter-view (Kosowski et al. 2006, "a sizable minority" cover costs) and the honest summary "skill is rare after costs, but not proven absent"; the review drops it, so the star question reads one-sided. Also "after costs ... to cover them" is redundant | FIX | Replace with: "And Fama and French found that few funds have enough skill to cover their costs, though another study found a sizable minority that do. Skill is rare after costs, but not proven absent." |
| 8 | L35-41 anomaly definition; risk vs mistake; publishing doesn't remove a risk; "study you heard on Monday ... shrank after publication but did not vanish: some of each" | Ep 043 L42-56 (Mon 7 Dec, meta); McLean and Pontiff 2016 via 043 notes; TAUGHT rows 259, 260. Answer direction (little shrink → more towards risk) consistent with 043 checkpoint | PASS | (see not-proven 2) |
| 9 | L43-49 history VaR uses real past days; can't show a worse day; stress tests (2008 replay, jump in rates) | Ep 044 L51, L59; ep 064 L67, Q4; TAUGHT rows 264, 173, 139 | PASS | (see not-proven 3) |
| 10 | L51-57 turnover definition; fees + bid-ask spread; household study busiest traders earned least after costs | Ep 048 L55-57; Barber and Odean 2000 (most active quintile had the lowest net return); TAUGHT 276, 277 | PASS | — |
| 11 | L59-65 herding, career risk; crowd can push price from value | Ep 049 L13-21, L69; TAUGHT 279 | PASS | — |
| 12 | L67-73 freemium; free does not mean worse; two years not a cycle, ten years of own reports; primary source | Ep 050 L44-46; TAUGHT 285, 283 | PASS | — |
| 13 | L75-81 horizon and liquidity shape the mix; couple 40 + 25 years, now 63 with two years to go | Ep 056 L39, L71-73; 40 + 25 = 65, so 63 leaves two years: consistent. Continuation is labelled as "the couple from that lesson", no new fact | PASS | — |
| 14 | L83-89 human capital; teacher bond-like; stockbroker bonuses share-like; "lower than his age suggests" | Ep 057 L19-25 (verbatim last clause); TAUGHT 298, 299 | PASS | — |
| 15 | L91-97 scheme from the country where the firm or bank is licensed; broker's terms; "BaFin's free company database shows whether the firm is authorised for Germany" | Ep 058 L67: the database shows firms authorised in Germany "including firms from other European countries that have notified BaFin". In Q11's exact case (broker licensed in another EU country) the firm is authorised by its home regulator and appears in BaFin's database as a notified firm; "authorised for Germany" blurs exactly the distinction the question is about (which country's rules and scheme apply). Check 1 | FIX | Replace "and BaFin's free company database shows whether the firm is authorised for Germany." with "and BaFin's free company database shows whether the firm is authorised in Germany, or is a firm from another European country that has told BaFin it offers services here." |
| 16 | L101 week chain | Every link taught (043, 044, 048, 049, 056, 057, 062, 063, 064); no new claim | PASS | — |
| 17 | L105-109 interview and model answer | Built only from 062 (custody, auditor, regulator, smooth returns, conflicts and disclosure), 064 (short-record range, many funds), 056/057 (horizon, risk tolerance) | PASS | — |
| 18 | L117 teaser: ep 066 = markets + Standard one, professionalism; later the deal of the week, Saudi Aramco's listing | CURRICULUM_v4.md W6 #7 "Standard I: professionalism" follows W6 #6 (ep 063); 063 teaser "the next main-course lesson walks into the first district: Standard one, professionalism"; WRITER.md 2: Mon A = markets + next MM lesson, Mon C = DC; STATUS.md series table: next DC = DC-02 Saudi Aramco IPO (CURRICULUM.md L160). "later in the day" does not name a slot wrongly | PASS | — |
| 19 | Check 3 causes | No market move explained | PASS | — |
| 20 | Check 7: numbers per sentence, formulas | Max two numbers per sentence (L9 "one percent ... ten years"; L25 "two hundred ... three"; L53 "a tenth ... all"; L77 "forty ... twenty-five", "sixty-three ... two years"). No formula, no worked arithmetic | PASS | — |
| 21 | Check 8 language | Names already voiced in earlier eps (Madoff, Fama, BaFin). Numbers written as words. Only issue is L29 (row 7) | PASS | — |
| 22 | Check 9 statistics | "alpha" (L23) basis stated in notes.md; no statistic spoken with a value; no small-sample range | PASS | — |
| 23 | Check 10 rules | No buy advice, no personal data, ends with "Educational, not financial advice." | PASS | — |
| 24 | Slot D rules (WRITER.md 2, Sat/Sun D = review of the week) | No new teaching; not the last Sunday of the month (27 Dec), so no load-check question needed; eps 045, 055 skipped because all their FULL ideas were quizzed in 059/060 (checked: Disney build/rent/buy and network effect in 059, synergy and terminals in 060); ep 053 headlines LIGHT | PASS | — |
| 25 | No repeat of 059 / 060 quizzes | Compared each question with 059 (IPS reset in a boom, ability vs willingness, custody and price fall, crowded vs neglected, backtest, build/rent/buy, sell the loser, jars, Bund falling, network effect) and 060 (active management, VaR and ES, acquirers, bias story, terminals). No question repeats one. Stress tests appear in 060 Q2's model answer only (see not-proven 3) | PASS | — |

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Q1 Madoff-like fund, two warning signs | independent custody / trust but verify; too-smooth returns as a red flag | 062 ledger row 311 FULL (062 L63-73, today); row 242 FULL (039; 061 E review; 062 L73 link) | PASS |
| Q2 own trade before big client order | priority of transactions; price impact of a big order; client's interest first | 063 ledger row 323 FULL (063 L77, today); row 321 FULL (063 L39) | PASS |
| Q3 three stars of two hundred funds | no-skill world; FF result; multiple testing | 064 ledger rows 332, 333 FULL (064 L13-27, today); row 153 FULL (017, re-used 064 L15) | PASS |
| Q4 anomaly that survives publication | anomaly; risk vs mistake test | rows 259 (FULL for anomaly), 260 FULL (043 L42-56); reviewed 061 E (4 episodes back) and re-explained L35 | PASS |
| Q5 history VaR shares bootstrap's weakness | three ways to build VaR; bootstrap limit; stress test | row 264 FULL (044 L51); row 173 FULL (021; re-taught 064 L3, L67, Q4 today); row 139 FULL ep044 (L59); re-explained L43 | PASS |
| Q6 low vs high turnover | portfolio turnover; trading costs (fees + spread) | rows 277, 276 FULL (048 L55-57); spread re-defined in L51 | PASS |
| Q7 career risk and herding | herding incl. career risk | row 279 FULL (049 L13-21); re-explained L59 | PASS |
| Q8 free tier, two years of accounts | freemium limits; primary source | row 285 FULL (050 L44-46); row 283 FULL (050); re-explained L67 and answer | PASS |
| Q9 couple now 63 | horizon and liquidity shape the mix; IPS review | row 297 FULL (056 L71-73); row 294 FULL (056); re-explained L75 | PASS |
| Q10 teacher vs stockbroker | human capital, market-linked pay; ability to take risk | row 299 FULL (057 L19-25); row 298 FULL; re-explained L83 | PASS |
| Q11 foreign-licensed app broker | checking a broker: which firm/bank/country's scheme, BaFin database; cash as a claim | row 306 FULL for licence + home-country scheme (058 L67); row 305 FULL; re-explained L91 | PASS |
| Interview: excellent five-year record | custody/verify (311); smooth returns (242); conflicts, disclosure (309, 310); short-record range (064 row 336; row 185); multiple testing (153); ability/willingness (298, 300, 301); horizon (297) | all FULL; 309-311, 336 today; 298-301 and 297 from 056/057 (Sat, within 4 episodes of the D 059 review and 062 L3 recap) | PASS |
| Ledger updates | 065 proposes no new rows (review, no teaching) | — | PASS |
| Teaser | ep 066 Standard I professionalism; DC-02 Aramco | see main row 18 | PASS |

## Not proven (listed, they change nothing)
1. Q1 is almost a word-for-word replay of 062 L73 ("about one percent every single month", "a warning sign, not a comfort"), heard the same morning, and its custody half overlaps 062 Q3. Allowed for a same-day review, but it is easy recall rather than a new angle.
2. Q4 (risk vs mistake after publication) was also asked in 061 E Q5 yesterday, in both directions. Not in 059/060, and 043 has no other unquizzed FULL idea (efficient markets in 060, Grossman-Stiglitz in 059), so no better choice exists.
3. Q5's answer ("can't show a worse day, so professionals add stress tests, replay of 2008 or a rate jump") repeats 064 Q4's answer from today and the end of 060 Q2's model answer. The question itself (link history VaR to the bootstrap) is new, so this is not counted as a repeat of a 059/060 question; the writer may prefer to end the answer on why a stress test escapes the weakness (044 L59: "it doesn't depend on how calm the recent data was").
4. L41 "the study you heard on Monday": correct for ep 043 (meta date Mon 7 Dec), but a listener who caught up later may not have heard it on Monday; "earlier this week" would be safer.

## Round 2 (12 Dec 2026, fresh critic; re-checked changed lines only)

Spoken words (pauses removed): 1,852. In range (1,600-1,900).

| # | Round-1 item | Current line | Check and source | Result |
|---|---|---|---|---|
| 2 | L7 custody | "the most important check is independent custody: a separate firm holds the clients' securities, so its records don't depend on the manager's word." | Now matches ep 062 L67 and TAUGHT row 304 (custody itself does not have to be a separate firm). No clash with Madoff's self-custody in the next sentence | PASS |
| 7 | L29 counter-view | "And Fama and French found that few funds have enough skill to cover their costs, though another study found a sizable minority that do. Skill is rare after costs, but not proven absent." | Matches ep 064 L23 and L27 (Fama-French 2010 conclusions; Kosowski et al. 2006 abstract "a sizable minority"). Redundancy gone. Check 7: no numbers. Check 6: rows 332 and 333 FULL (064, today) | PASS |
| 15 | L97 BaFin database | "shows whether the firm is authorised in Germany, or is a firm from another European country that has told BaFin it offers services here." | Matches ep 058 L67 (the database includes firms from other European countries that have notified BaFin). It keeps the home-country distinction that Q11 asks about | PASS |
| — | Check 8 | Grammar clean; "authorised" UK spelling consistent | — | PASS |

Round 2 overall: PASS
