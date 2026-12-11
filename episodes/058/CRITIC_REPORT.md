# CRITIC REPORT: ep 058 (slot C, OD-04 Choosing a broker), round 1, 11 Dec 2026

**Verdict: FIX (2 FIX, 0 FAIL). Build blocked until the 2 fixes are applied.** Spoken words now 1,898 (without pause tags); with both fixes about 1,893 (inside 1,700 to 1,900; the fixes include a trim so it stays under 1,900).

## Main table
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L43 "German law requires firms to keep clients' securities **and clients' money** separate from their own" | WpHG § 84 (gesetze-im-internet.de, read 11 Dec): Abs. 2 (client money in trust accounts) applies to securities firms, but **Abs. 3a says Abs. 1 to 3 do not apply to client money that firms with a deposit licence (banks) hold as deposits**. So at a bank broker, cash is not kept separate: it is a deposit, a claim on the bank (which L47 says correctly). As written, L43 contradicts L47 and wrongly says bank cash is separated. Abs. 4 (protect ownership of instruments, incl. insolvency) confirmed. Also "insolvent" is not in TAUGHT.md; "goes bust" is plainer. | **FIX** | Replace with: "German law requires firms to keep clients' securities separate from their own, and to protect clients' ownership even if the firm goes bust." (Cash is then covered only in L47, which is correct.) Notes: add WpHG § 84 Abs. 3a. |
| 2 | L27 "A custody fee of a fifth of a percent a year ... Over thirty years, it leaves your final pot about six percent smaller" and L107 Q2 answer | Recomputed: one sum invested once: 1 − 0.998^30 = 5.83%, so "about six percent" is right. But L27 follows the 100-euro-a-month savings-plan example and does not say it is a one-off sum. For a monthly plan over 30 years, the same fee leaves the pot only about 3 to 4% smaller (my script: 2.95% at 0% gross, 3.6% at 5%, 3.9% at 7%). A listener applying it to his savings plan gets a wrong number. | **FIX** | L27, replace the last two sentences with: "On a sum invested once, over thirty years, it leaves the pot about six percent smaller than with no fee. Add currency margins, and the small numbers stack up." L107, replace "Over thirty years, the final pot ends about six percent smaller." with "On a sum invested once, the pot ends about six percent smaller." Notes: add "monthly plan: about 3 to 4 percent smaller, not spoken". |
| 3 | L47 deposit guarantee "up to one hundred thousand euros per person, per bank" | EinSiG § 8 (1) "begrenzt auf den Gegenwert von 100 000 Euro"; BaFin page: per customer per bank regardless of number of accounts. Said "as of December twenty twenty-six" in same paragraph. | PASS | — |
| 4 | L47 EdW "pays ninety percent of your claim, up to twenty thousand euros"; for clients of securities firms | AnlEntG § 4 (2) "90 Prozent der Verbindlichkeiten aus Wertpapiergeschäften und den Gegenwert von 20 000 Euro"; § 4 (4) one cap per creditor per institution; BaFin page same. Two numbers in the sentence, "as of" in the next. | PASS | — |
| 5 | L47/L51 "never pays for a fall in prices, or a bad investment choice" | BaFin page: losses or lost profits from a faulty investment strategy are not replaced; AnlEntG covers only the firm's liabilities from securities business. | PASS | — |
| 6 | L43 securities are the customers' property, bank only keeps them; L43 "not part of what its creditors share out"; L45 pledge warning | BaFin page (property of customers; can demand return or transfer "sofern die Papiere nicht als Kreditsicherheit dienen"); DepotG § 6 co-ownership; InsO § 47 Aussonderung (page fetch failed at the site today; text well established, writer's citation correct). | PASS | — |
| 7 | L47 securities firm "must hold clients' cash in separate trust accounts at banks" | WpHG § 84 (2): trust accounts at a credit institution, central bank or qualified money market fund. "At banks" is a fair simplification. | PASS | — |
| 8 | L21/L69 BaFin 2021 neo-broker article: not free of charge, pay through prices; few venues and order types | BaFin, "The promises neo-brokers make – and the ones they keep", 22.07.2021 (bafin.de/ref/19619974): "not free of charge"; margin through the bid-ask spread; "selection of available trading venues is very limited"; limit/stop orders often not offered for every venue. Dated "in twenty twenty-one". Payment for order flow correctly not named (OD-06, no forward link). | PASS | — |
| 9 | L67 BaFin company database; home-country schemes, rules can differ | BaFin databases page (authorised firms and EU firms that notified); DGSD 2014/49/EU Art. 14 (1), ICSD 97/9/EC Art. 7 (1); BaFin page: EEA rules can differ, ask the scheme. | PASS | — |
| 10 | L71 tax: German broker usually withholds, abroad often declare yourself | EStG § 43, § 44 (1), § 32d (3); hedged "usually/often", LIGHT, not quizzed. | PASS | — |
| 11 | L25 1 euro on 100 euros = 1% of each purchase | 1/100. Round numbers, result stated, no arithmetic spoken. | PASS | — |
| 12 | Causes (check 3) | No market-move explanations. | PASS | — |
| 13 | Counter-view (check 4) | Strongest objection: segregation can fail in practice (shortfalls in pooled accounts, fraud; Lehman Brothers International clients waited years). Script is fair: says getting shares back "can take time", price falls while waiting not covered, and EdW applies when a firm "cannot return the money or securities it owes you"; model answer says "should be safe". | PASS | — |
| 14 | Balance (no broker recommended) | No broker named; L73 "Neither is simply better", both sides given. | PASS | — |
| 15 | Teaching (check 5): primer, terms before taught, forward links | Primer covers bid/ask/spread (row 199 FULL), venues (row 198 FULL), credit risk (row 31 FULL) in about 30 s. Broker defined L11; custody glossed L13, defined L43 (L21 "custody fee" is clear in context). Limit order defined L69. Xetra back-referenced (ep 032). No forward link to OD-05/06/08. | PASS | — |
| 16 | Mechanisms, not math (check 7) | No spoken formula or worked arithmetic. Checked every sentence: max two numbers (L1, L27, L47, L49, L75, L91). | PASS | — |
| 17 | Language (check 8) | "E D W", "E T Fs" spelled for the voice; "twenty twenty-one/-six" written out. "Xetra" and "BaFin": accepted since ep 032 (STATUS.md voice check). "pledged your securities as security" slightly clumsy but correct. No typos found. | PASS | — |
| 18 | Statistical precision (check 9) | No named performance/risk statistic, no confidence ranges, no named study. | PASS | — |
| 19 | Rules (check 10) | No buy advice, no personal data (made-up amounts), ends "Educational, not financial advice." | PASS | — |
| 20 | Teaser L123 "episode fifty-nine: the review of the week" | ep 059 script/meta: Saturday D review of the week. Matches. | PASS | — |
| 21 | Length | 1,898 spoken words (1,934 incl. pause tags); about 1,893 after fixes. | PASS | — |

## Check 6: questions match teaching
| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Checkpoint 1 (L31): zero per trade, three other costs | full cost of a broker; spread | new row FULL ep058 L21 (def, flight picture, examples L25-27, L75); row 199 FULL ep032, primer L7 | PASS |
| Checkpoint 2 (L55): shares or cash better protected, what never | custody; cash as a claim, guarantee limits; price falls not covered | new rows FULL ep058 L41-51 (cloakroom, two examples) | PASS |
| Interview (L85-91): broker goes bust, shares and cash | custody/segregation; deposit guarantee; EdW; home-country scheme | FULL ep058 L43-51; home-country scheme L67 (def + why) + L77 example: FULL | PASS |
| Q1 (L97): no order fee, two ways to still pay | spread on venues; currency margin; custody fee | FULL ep058 L21; row 199 FULL ep032 + primer | PASS |
| Q2 (L103): 0.2% over 30 years | fee drag as compounding in reverse | row 56 LIGHT ep006 → FULL ep058 L23 (def + mechanism) + L25, L27 examples | PASS (number fixed by FIX 2) |
| Q3 (L109): shares in custody, creditors? | custody, property, separation | FULL ep058 L41-45 | PASS |
| Q4 (L115): one venue costs more even at zero fee | same share on many venues; spread | rows 198, 199 FULL ep032; last reviewed 050/052 (more than 4 eps ago) but the question gives a one-sentence cue; also L21, L75 today | PASS |
| Ledger: proposed TAUGHT rows | broker LIGHT, full cost FULL, custody FULL, cash-claim FULL, checks FULL (licence + home country) / LIGHT (access, tax), limit order LIGHT, row 56 → FULL | all match the script (definition, mechanism, example present where FULL) | PASS (after FIX 1, the custody row's "WpHG § 84" note should say cash separation applies to securities firms only, § 84 Abs. 3a) |

## Not proven (listed, change nothing)
- L73 "Branch banks usually charge more ... app-based brokers usually charge much less": general, no tier 1 source; hedged with "usually", fine.
- Investor compensation only covers claims in euro or an EU currency (BaFin page): dollar cash at a securities firm may not be covered. Not spoken; detail beyond level 1.
- German bank terms usually give the bank a general pledge on securities in custody for its own claims; L45 warning covers only loans the client took. Detail, not wrong.
- Clients of failed banks also have investor compensation via the banks' statutory scheme (EdB), not only EdW; script says EdW is for securities firms, which is correct.
- InsO § 47 page could not be fetched today (site error); relied on the writer's citation and well-known text.

## Round 2
Critic: fresh agent, round 2, 11 Dec 2026. Checked only the changed lines (L1, L27, L43, L85, L107) and notes.md. Own word count (pause tags removed): 1,893.

| # | Round-1 item | Check | Result |
|---|---|---|---|
| 1 | Cash separation at banks (WpHG § 84 Abs. 3a) | L43 has the exact fix text: securities only, "goes bust". Cash is now covered only at L47 (claim on the bank), so no contradiction. notes.md adds § 84 Abs. 3a. | PASS |
| 2 | Six percent applied to a monthly plan | L27 and L107 now say "On a sum invested once"; 1 - 0.998^30 = 5.83% recomputed, "about six percent" right. Q2 question (L103) says "over thirty years" and L27 sets the one-off framing, so the answer is consistent. Monthly-plan 3-4% in notes, not spoken. | PASS |
| - | L1 "Welcome back to your Daily Brief." | House style, as eps 053-057. | PASS |
| - | L85 interview question now "goes bust" | Plainer, matches L43; same concepts (FULL per round 1). | PASS |
| - | New problems in changed lines | Max two numbers per sentence (L27 "a fifth of a percent"; "thirty years ... six percent"). No spoken formula. Length 1,893, inside 1,700-1,900. | PASS |

ROUND 2: PASS
