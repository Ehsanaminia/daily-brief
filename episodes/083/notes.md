# Ep 083 notes (Fri 18 Dec 2026, slot C, OD-07 On the Desk: Prime brokers, level 1)

Curriculum: CURRICULUM.md s10, OD-07 "Prime brokers: financing, lending and custody for hedge funds"; real example "Lehman Brothers International (Europe), 2008: client assets stuck in administration". Archegos deliberately not used (curriculum: it stays in W21). Friday C rotation = OD; OD this week (Mon 14 to Sun 20 Dec): 3 of 3 (OD-05 ep 073, OD-06 ep 078, this one). Gate: level 1, open. Style: three ideas, everyday picture + two examples each, checkpoints, recap (Ehsan 6 Dec). Link to A (ep 081) in the dated opening only.
No forward links: short selling and margin (MM W7 #6, not yet played) not taught; hedge funds' "bet that prices will fall" mentioned in one clause only, with "today we only need the first part". Securities lending explained only as "finds shares the fund does not own and lends them, for a fee, e.g. to deliver them in a trade" (no short-selling mechanics). Haircut not named (example uses "lends another fifty million secured on the shares").
fund-manager (tier 4): docs/curriculum.md and docs/plan.md checked 18 Dec 2026: no prime brokerage, custody or rehypothecation lesson (grep "prime broker|rehypothec|securities lending" = no hits). Not used.

## Primer (all FULL earlier, TAUGHT.md)
- Broker vs dealer: row 386 (ep 076 FULL).
- Custody, kept separate, weaker if pledged: row 304 (ep 058 FULL) — Q4 with cue.
- Collateral: row 208 (ep 034 FULL) — re-explained in primer.
- Counterparty risk: row 377 (ep 072 FULL) — re-explained in primer, used in checkpoint 3.
- Hedge fund: defined in the episode (private fund for wealthy/professional investors; may borrow, trade almost anything, bet on falls). Earlier only mentioned (row 242).

## Facts and sources
| Claim | Source |
|---|---|
| Prime broker services: custody, financing (margin lending against securities), securities lending, clearing/settlement of trades executed with other brokers ("executing brokers") | SEC, prime brokerage no-action letter (1994) framework; general: Hull/CFA L1 market organization; FINRA descriptions. Standard industry description. |
| Lehman earned about $1 billion a year in prime brokerage revenue | Euromoney, "Prime brokerage: the day the music stopped", 29 Oct 2008 https://www.euromoney.com/article/b1322h65c9hbf8/prime-brokerage-the-day-the-music-stopped |
| 100 m own + 50 m loan → controls 150 m; gains and losses grow by half | made-up round numbers (notes: exposure 150/100 = 1.5x) |
| Rehypothecation = re-pledging by the lender of collateral the client pledged; lowers financing cost | IMF WP/10/172, Singh and Aitken, "The (sizable) role of rehypothecation in the shadow banking system" (2010) https://www.imf.org/en/publications/wp/issues/2016/12/31/the-sizable-role-of-rehypothecation-in-the-shadow-banking-system-24075 |
| Once re-used, title passes; client has a contractual claim for equivalent securities (unsecured creditor) | PwC LBIE FAQ Q36: rehypothecated assets "will not be available for return"; title passes to the estate under prime brokerage agreements https://www.pwc.co.uk/services/business-restructuring/administrations/lehman/lehman-faq.html |
| US cap: securities worth more than 140% of the customer's debit balance are "excess margin securities" that must be kept in possession or control (cannot be re-used) | 17 CFR 240.15c3-3(a)(5) and (d) https://www.law.cornell.edu/cfr/text/17/240.15c3-3 |
| UK: re-use by a prime broker "can be for an unlimited amount of the customer's assets" (contract decides) | IMF WP/10/172 (2010), as above. Script says "before 2008 there was no such limit in the law" (true; no statutory cap added since to our knowledge; not claimed). Practice note: hedge funds often booked prime brokerage with UK entities partly for this reason (Singh and Aitken) — not said on air. |
| Example: owes 100 m, pledged 300 m → up to 140 m may be re-used, 160 m protected | 140% x 100 m = 140 m; 300 − 140 = 160 m (made-up numbers) |
| LBIE entered administration 7.56 am, Monday 15 Sep 2008; PwC partners administrators | PwC LBIE FAQ (above). Script says "Early on Monday, the fifteenth of September two thousand and eight". |
| LBIE held about $32 billion of client assets at administration; more than $35 billion frozen across Lehman; $13.3 billion returned by Dec 2009 | IBTimes/Reuters, "Lehman to distribute more frozen assets in 2010" (Dec 2009) https://www.ibtimes.com/lehman-distribute-more-frozen-assets-2010-356775 . Second source: HF Law Report, 5 Aug 2009, "$13 billion of the $32 billion in clients assets held at LBIE" https://www.hflawreport.com/2538661/how-can-hedge-funds-get-their-money-out-of-lehman-brothers-international-europe-.thtml . Press figure, not PwC. Script: "According to later press reports, it held about thirty-two billion dollars of client assets when it failed." |
| "It is believed" more than $22 billion of non-cash securities rehypothecated by LBIE (single, hedged source: script says "by Euromoney's estimate" / "by one estimate", "clients' securities") | Euromoney 29 Oct 2008 (above) |
| More than 140,000 failed LBIE trades | PwC LBIE FAQ (above) |
| Oak Group: about $25 million at LBIE, about a quarter left as of Oct 2008 (told to Euromoney; mainly securities lent out, so placed with re-used assets) | Euromoney 29 Oct 2008 (above) |
| Claim Resolution Agreement declared effective 29 Dec 2009 | PwC update 12 Jan 2010 https://www.pwc.co.uk/services/business-restructuring/administrations/lehman/lehman-client-assets-update-120110.html |
| c. £23 bn returned to clients (custodied securities, investments and associated cash); c. £13 bn to unsecured creditors, 100p in the pound; surplus c. £8 bn incl. interest | PwC, LBIE 10-year chronology https://www.pwc.co.uk/business-recovery/administrations/assets/LBIE_10_Year_Chronology_and_Key_Events.pdf |
| Unsecured creditors paid in full with (statutory, 8%) interest; court allowed the administration to end 8 Oct 2025, "a little over 17 years" | Reuters via Spokesman-Review, 8 Oct 2025 https://www.spokesman.com/stories/2025/oct/08/lehmans-london-arm-to-close-17-years-and-28-billio ; PwC LBIE Final Report Oct 2025 https://www.pwc.co.uk/business-recovery/administrations/lehman/lbie/LBIE_Final_Report_October_2025.pdf |
| After 2008 funds moved to multiple prime brokers; custodians for safekeeping | Euromoney 29 Oct 2008 (Advent's Momsen; BCG's Spellacy) |
| Limits on rehypothecation negotiated in contracts after Lehman | Singh and Aitken, IMF WP/09/42 ( "Deleveraging after Lehman: evidence from reduced rehypothecation", IMF WP/09/42, 2009: reduced rehypothecation after Lehman) https://www.imf.org/en/publications/wp/issues/2016/12/31/deleveraging-after-lehman-evidence-from-reduced-rehypothecation-22785 |
| UK Investment Bank Special Administration Regulations 2011 (SI 2011/245), reg 10: Objective 1 "to ensure the return of client assets as soon as is reasonably practicable" | https://legislation.gov.uk/uksi/2011/245/regulation/10 |
| Counter-view: collateral re-use lowers funding cost and adds liquidity; limits raise costs | Singh and Aitken 2010 (re-use "lubricates" the system; drop in re-use after Lehman = deleveraging) |

## Concepts needed for questions (TAUGHT.md grades)
| Question | Concepts | Grade |
|---|---|---|
| Checkpoint 1, Q1 | prime broker's jobs | taught today: FULL (def, mechanism, builder's merchant, 100/50 example, Lehman revenue) |
| Checkpoint 2, Q2 | rehypothecation, why agreed, owner → creditor | taught today: FULL (pawn shop, mechanism, US/UK examples, Lehman) |
| Q3 | US 140% cap | taught today: FULL (rule, why, 100/300 example) |
| Checkpoint 3 | multiple prime brokers; counterparty risk | today FULL (two-broker example); counterparty risk row 377 FULL (ep 072) re-explained in primer |
| Q4 | custody kept separate (row 304, ep 058 FULL, cue in question) + rehypothecation (today) | PASS with cue |
| Interview | rehypothecation, Lehman case, multiple PBs | today FULL |
Teaser: next ep 084 = Friday mock interview (STATUS.md Next episodes).

## Voice check
"rehypothecation" (ree-hy-POTH-uh-KAY-shun), "hypothecation", "P w C" spelled, "U B S" not used, "Euromoney", "Manmohan Singh", "Aitken" (AYT-kin), "I M F", "S E C".


## Round 1 fixes (critic report, 18 Dec 00:35 Berlin)
- FIX 1: $32bn now "according to later press reports ... when it failed"; second source HF Law Report (5 Aug 2009) added; Reuters 29 Dec 2009 via IBTimes.
- FIX 2: $22bn attributed as Euromoney's estimate ("it is believed"), "clients' securities" (not "hedge funds'"), in lesson and interview answer.
- FIX 3: Oak Group moved to the re-used-assets paragraph, "about twenty-five million dollars", "only about a quarter was left" that autumn.
- FIX 4: freeze no longer overstated: "many assets ... frozen for more than a year" (recap, interview); "The main agreement for returning the remaining client assets" took effect 29 Dec 2009 (about $13bn had been returned before it).
- NOTE 5: administration "ended" Oct 2025 (LBIE entered members' voluntary liquidation; PwC https://www.pwc.co.uk/lbie).
- NOTE 6: year style "two thousand and nine".
- NOTE 7: UK: "no such limit in the law at the time, and there still is none" (IMF WP/10/172: unlimited by contract; UK/EU rules require consent and disclosure, e.g. SFTR Art. 15, no cap).
- NOTE 8: brackets removed from "Lehman Brothers International Europe" in spoken text.
- NOTE 9: Q1 answer now "A fund's home base at a bank" (hedge fund stays LIGHT, not quizzed).


## Round 2 fixes
Applied the round-2 critic's own replacement text (see CRITIC_REPORT.md, Round 2); no third round per WRITER.md.
