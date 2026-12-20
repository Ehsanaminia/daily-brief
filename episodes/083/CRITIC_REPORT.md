# CRITIC REPORT, ep 083 (OD-07 Prime brokers), round 1, 17 Dec 2026

**Verdict: FIX** (4 FIX, 0 FAIL, 5 NOTE)

The structure, definitions, US/UK rules, dates and PwC figures check out. All four FIX items are about attribution or overstatement in the Lehman (LBIE) case. No market numbers are used, so there was nothing to check against prices.csv.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | "According to reports at the time, it held about thirty-two billion dollars of client assets." | Two press sources back the figure, but PwC does not. HF Law Report, 5 Aug 2009: "$13 billion of the $32 billion in clients assets held at LBIE" https://www.hflawreport.com/2538661/how-can-hedge-funds-get-their-money-out-of-lehman-brothers-international-europe-.thtml . Reuters (Chelsea Emery), 29 Dec 2009, via IBTimes: "held some $32 billion of client assets on September 15, 2008". Press Trust of India repeats it (Business Standard, 30 Dec 2009). I found no PwC primary figure. Both reports are from 2009, not "at the time" (Sep 2008). Risk.net (1 Dec 2008) gives a different, wider figure: "$40 billion in hedge fund collateral" across Lehman. | FIX | Script: "According to later press reports, it held about thirty-two billion dollars of client assets when it failed." Notes: add the HF Law Report URL as a second source and mark the figure "press, not PwC". |
| 2 | "And more than twenty-two billion dollars of hedge funds' securities had been rehypothecated, according to Euromoney." The interview model answer also has "more than twenty-two billion dollars of hedge funds' securities had been re-used", with no attribution. | There is only one source, and it is hedged. Euromoney, 29 Oct 2008: "it is believed that more than $22 billion of non-cash securities were rehypothecated by LBIE". It does not say whose securities these were. I found no other source (IMF WP/09/42 and WP/10/172 have no such figure; the Risk.net body is paywalled). The interview answer states the estimate as fact. | FIX | Lesson: "And by Euromoney's estimate, more than twenty-two billion dollars of clients' securities had been rehypothecated." Interview model answer: "...in September two thousand and eight, by one estimate more than twenty-two billion dollars of clients' securities had been re-used, so those clients became creditors, and many assets that were not re-used were frozen for more than a year." (This also covers item 4.) |
| 3 | "A small fund called Oak Group had almost all of its twenty-five million dollars at the London arm, and told Euromoney only about a quarter was left." This sits in the paragraph that begins "Even assets that were not re-used were frozen." | Euromoney says Oak Group's funds had about $25 m held at LBIE, and "only about a quarter is left". The article's account points mainly to securities that LBIE lent out, plus cash wires that were only partly sent. So the example belongs with re-used assets, not with assets that were only frozen. "Almost all of its" mixes this up with Euromoney's "lost almost the entire $25 million". "Only a quarter left" was the position in Oct 2008, not the final result. | FIX | Delete the sentence from the "Even assets..." paragraph. After "Those clients became creditors." insert: "One small fund manager, Oak Group, had about twenty-five million dollars at the London arm. That autumn, it told Euromoney that only about a quarter was left." |
| 4 | Interview: "even assets that were not re-used were frozen for more than a year". Recap: "When Lehman's London arm failed, assets were frozen for years". Script: "The agreement to return most of these assets only took effect at the end of December twenty oh nine". | This overstates the freeze. Large returns came before the Claim Resolution Agreement: about $13 bn had been returned by Aug 2009 (HF Law Report) and $13.3 bn by 29 Dec 2009 (Reuters). The CRA took effect on 29 Dec 2009 (PwC update 12 Jan 2010, which confirms the date). It covered the remaining trust property of the clients who signed it. It did not cover "most" of the assets. | FIX | Interview: see item 2 ("many assets that were not re-used were frozen for more than a year"). Recap: "When Lehman's London arm failed, many assets were frozen for more than a year, and funds learned to spread their assets and limit re-use." Script: "The main agreement for returning the remaining client assets only took effect at the end of December two thousand and nine, more than a year later." |
| 5 | "The administration was only closed in October twenty twenty-five, seventeen years later." | The facts are right. The court allowed the end on 8 Oct 2025, "a little over 17 years" (Reuters via Spokesman-Review). PwC says that "the administration has concluded and LBIE has entered members' voluntary liquidation" https://www.pwc.co.uk/lbie . The company has not closed. | NOTE | Optional: "The administration only ended in October twenty twenty-five, seventeen years later." |
| 6 | "twenty oh nine" (twice, in the item 4 line), next to "two thousand and eight", "twenty ten" and "twenty eleven" | The year style is mixed. Earlier episodes say "two thousand and nine" 7 times and "twenty oh nine" once. | NOTE | "two thousand and nine". |
| 7 | "In the United Kingdom, before two thousand and eight, there was no such limit in the law" | True: Singh and Aitken, IMF WP/10/172, say re-use "can be for an unlimited amount". But "before 2008" suggests a cap came later. None did: the UK and EU still require consent and disclosure (for example SFTR Art. 15) but set no cap. | NOTE | Optional: "In the United Kingdom, there was no such limit in the law at the time, and there still is none:" |
| 8 | "Lehman Brothers International (Europe), the London arm of Lehman," | The TTS voice drops the brackets and runs the commas together, so it is clunky to hear. | NOTE | "Lehman Brothers International Europe, the London arm of Lehman," |
| 9 | Q1 answer "A hedge fund's home base at a bank" uses "hedge fund", which the ledger grades LIGHT | The question tests the prime broker's jobs, which are FULL today. "Hedge fund" only names the client, and it is defined in this episode. The ledger grade of LIGHT is correct, so it must not be quizzed later until it is taught FULL. | NOTE | none |

### Verified, PASS
- LBIE went into administration at 7.56 am on Mon 15 Sep 2008, with PwC as administrators (PwC LBIE FAQ). "Early on Monday" is correct, and 15 Sep 2008 was a Monday.
- PwC: "If assets have been rehypothecated, these will not be available for return to you"; title transfers under prime brokerage agreements; "over 140,000 failed LBIE trades" (PwC LBIE FAQ).
- About £23 bn returned to clients, about £13 bn to unsecured creditors at 100p, with interest (PwC LBIE 10-year chronology). Reuters 8 Oct 2025: "paid in full with statutory interest, which is 8%".
- Claim Resolution Agreement effective 29 Dec 2009 (PwC update 12 Jan 2010).
- US cap: 17 CFR 240.15c3-3(a)(5) defines excess margin securities as those worth more than 140% of the debit balances; (b)(1) and (d) require the broker to keep possession or control of them. "An S E C rule limits it" is accurate. Regulation T sets the 50% initial margin and does not conflict with the 100/300 example.
- 100/300 example: up to 140 re-usable, 160 protected. This is correct, with the result stated and no spoken arithmetic.
- UK Investment Bank Special Administration Regulations 2011 (SI 2011/245), reg 10(1)(a), Objective 1: "to ensure the return of client assets as soon as is reasonably practicable".
- Euromoney: "Lehman Brothers as a whole earned about $1 billion in revenue a year from its prime brokerage business"; funds "spread their counterparty risk by using more than one prime broker".
- IMF WP/09/42: rehypothecation fell substantially after Lehman, partly because firms feared losing collateral. This supports "funds negotiated limits on re-use".
- Hard-lesson rule (6 Dec): met. Three ideas, each with an everyday picture (builder's merchant, pawn shop, cloakroom) and two examples, three checkpoints and a recap. 1,903 spoken words.
- Mechanisms, not math: no spoken formulas, and no sentence has more than two numbers.
- Short selling and margin: not taught and not presented as taught. There is one clause, "bet that prices will fall", explicitly parked. Securities lending is described without short-selling mechanics, and the words margin and leverage are not used. This is consistent with W7 #6 on Sat 19 Dec.
- Opening line (ep 081 is the week review and markets episode): correct. Teaser for ep 084 (mock interview) matches STATUS.md. The ep 082 teaser matches the content of this episode.
- No causes of market moves are claimed. No advice. Ends with "Educational, not financial advice."
- Counter-view: the script gives the pro-re-use view (cheaper borrowing, more liquidity; Singh and Aitken 2010). The strongest opposing view is Singh's own later work (collateral velocity as hidden leverage). The script's "know how much is re-used" is fair to both sides.

## Check 6: questions vs teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint 1, Q1 | Prime broker's jobs (custody, financing, lending shares, settlement) | New today, FULL (builder's merchant picture; 100/50 example; "A prime broker is that home base for a hedge fund.") | PASS (see NOTE 9 on "hedge fund") |
| Checkpoint 2, Q2 | Rehypothecation; why a fund agrees (cheaper loans); owner becomes creditor | New today, FULL (pawn shop picture; US/London examples; PwC quote) | PASS |
| Q3 | US 140% cap | New today, FULL (rule, why, 100/300 example) | PASS |
| Checkpoint 3 | Spreading across several prime brokers; counterparty risk | Today FULL (one vs two brokers example). Counterparty risk: row 377 FULL (ep 072), re-explained in the primer as a one-sentence cue | PASS |
| Q4 | Custody kept separate; rehypothecation | Row 304 FULL (ep 058), last reviewed in ep 062, more than 4 episodes ago, but the question gives a one-sentence cue. Rehypothecation today, FULL | PASS |
| Interview + model answer | Rehypothecation; LBIE case; several prime brokers; contract caps | Today FULL ("administration" is glossed in the lesson as "the British insolvency process") | PASS on teaching. Wording FIX in items 2 and 4 |
| Repeated wording | grep episodes/*/script.txt for "prime broker" and "rehypoth" | No earlier quiz uses these | PASS |

Ledger check (LEDGER.md): the rows marked FULL each have a definition, mechanism and example in the script. "Hedge fund" is correctly LIGHT. The row for item 4 should change "client assets frozen for over a year" to "many client assets frozen for over a year". The row for item 2 should say "by Euromoney's estimate, more than 22 bn dollars of clients' securities".

## Not proven (these change nothing)
- Whether the Claim Resolution Agreement returned the majority of the remaining trust property by value. I could not confirm it, so item 4 avoids "most".
- Whether the UK cap point could be extended to "and still none" with a tier 1 citation. NOTE 7 is optional for that reason.

## Round 2 (fresh critic, 17 Dec 2026)

**Verdict: FIX** (script.txt PASS; 2 FIX items outside the script, both in text that will be published or merged)

### Round-1 items re-checked in script.txt
| # | Round-1 item | Current line | Result |
|---|---|---|---|
| 1 | $32 bn attribution | L79 "According to later press reports, it held about thirty-two billion dollars of client assets when it failed." Matches Reuters 29 Dec 2009 ("held some $32 billion of client assets on September 15, 2008") and HF Law Report 5 Aug 2009; both now in notes. | PASS |
| 2 | $22 bn attribution | L79 "by Euromoney's estimate, more than twenty-two billion dollars of clients' securities"; L113 "by one estimate more than twenty-two billion dollars of clients' securities had been re-used". Matches Euromoney 29 Oct 2008 "it is believed". Interview sentence has 2 numbers (2008, 22 bn). | PASS |
| 3 | Oak Group placement | L79, now after "Those clients became creditors.", "about twenty-five million dollars", "That autumn ... only about a quarter was left". One number per sentence. | PASS |
| 4 | Freeze overstated | L83 "The main agreement for returning the remaining client assets only took effect at the end of December two thousand and nine, more than a year later." (CRA effective 29 Dec 2009, PwC 12 Jan 2010); L103 and L113 say "many assets ... frozen for more than a year". | PASS |
| 5-8 | NOTEs | L83 "only ended in October twenty twenty-five" (PwC: administration concluded, MVL); "two thousand and nine" style; L57 "no such limit in the law at the time, and there still is none" (IMF WP/10/172; UK-onshored SFTR Art. 15 and FCA CASS 9 require consent/disclosure, no cap); L77 brackets removed. | PASS |
| 9 | Q1 wording | L123 "A fund's home base at a bank". | PASS |

New-problem scan of changed lines: no spoken formulas, at most 2 numbers per sentence, numbers written for TTS, no causes of market moves, no advice; L145 still ends "Educational, not financial advice." Style note only (no change required): L57 "at the time" has no time anchor in Idea two (Lehman comes later); optional: "In the United Kingdom, the law set no such limit, then or now: the contract decided, and it could allow re-use of everything."

### Remaining items
| # | Where | Evidence | Result | Exact fix |
|---|---|---|---|---|
| R2-1 | meta.json "description" (goes into the feed) | Still carries the pre-fix wording that round 1 corrected in the script: "more than 22 billion dollars of hedge funds' securities re-used, client assets frozen for over a year", "no legal cap in the UK before 2008", "by the close in October 2025". Same overstatements as round-1 items 2, 4, 5 and 7. | FIX | Replace the description's Lehman/UK parts so it reads: "...the US cap at 140 percent of what the client owes versus no legal cap in the UK (IMF, Singh and Aitken 2010). Lehman Brothers International (Europe), 15 September 2008: by Euromoney's estimate more than 22 billion dollars of clients' securities re-used, many client assets frozen for over a year, about 23 billion pounds returned and creditors paid in full; the administration ended in October 2025. What funds changed afterwards. ..." (rest unchanged) |
| R2-2 | LEDGER.md row "Rehypothecation limits" | Says "UK law had no cap before 2008", contradicting script L57 ("there still is none"). | FIX | "UK law has no statutory cap (then or now; consent and disclosure only), contract decides (Singh and Aitken, IMF 2010)". |
