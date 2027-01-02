# CRITIC_REPORT: S021, David Swensen and the Yale model (Wed 6 Jan 2027)
Critic: fresh agent, 2 Jan 2027, round 1. Checks: CRITIC.md 1-5, 7-10; STORIES.md sections 2-4 and 7.
Verdict: **3 FIX, 0 FAIL** in the script (all wording), plus 1 FIX in notes.md. Blocked until fixed.

Access, honestly: 7 web fetches (LEC, YN26, YAM, ENN, YN21, YE21, BW). The tool returns short quotes and summaries of stored copies, not the full page. Direct download was blocked by the network settings. "Partly" below means the tool paraphrased instead of quoting. Not opened: the official Yale transcript, Wikipedia, the World Bank chapter, Barron's, the two books, the last 5,000 characters of BW.
Mechanical: 1,836 words; one `[pause 60]` and nine `[pause 1]`; last line correct; no sentence with more than two numbers; model retelling 106 words.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Wed 6 Jan; Thu 7 Jan; teaser Sweden; number 21 after 19 | Calendar; TOPICS.md row S022; S020 struck through | PASS | |
| 2 | Links: stories 12 and 18, episodes 27 and 86 | story-012 line 45, story-018 lines 23-31, 027 line 9, 086 (theatre). All dated before 6 Jan | PASS | |
| 3 | Worked on the 1981 IBM and World Bank swap; helped to create the swap | YE21 p. 6: credits him with "inventing the derivative instrument known as the swap" at Salomon, and says he arranged the deal that let IBM reverse its foreign-currency exposure using World Bank dollar bonds. "Helped to create" is the careful wording. The year 1981 rests on search-result titles only ("40th anniversary of currency swaps") and general knowledge, not on an opened page | PASS | see 24 |
| 4 | Brainard and Tobin guided him; provost; came back 1985, aged 31; 80% pay cut | YN21 (advised the dissertation; provost; "early 30s"); YE21 p. 6 ("A pay cut of 80 percent"). Exact age 31 not re-fetched | PASS | |
| 5 | 50 / 40 / 10 average mix | LEC: "on average, 50% of their portfolio in U.S. stocks"; "40% of their portfolio in U.S. bonds and cash" | PASS | |
| 6 | "the basic common sense test"; "way too much"; free lunch | LEC: "failed the basic common sense test of diversification and equity orientation"; "Half your assets in a single asset class is way too much."; "diversification is a free lunch" | PASS | |
| 7 | Less efficient markets | YE21 p. 13: "focusing on less efficient markets" | PASS | |
| 8 | Manager gaps: half a point, two, more than forty | LEC: 0.50% a year; 43.2 points. The "about two" for large shares was not re-confirmed | PASS | |
| 9 | Refused a firm over conflicts of interest | YE21 p. 25: "always objected to managers or firms that risked conflicts of interest"; he declined one firm | PASS | |
| 10 | About 13% a year over 35 years to 2020; plain mix about four points less | YN21: 13.1% to 30 June 2020, 4.3 points above 60/40. YE21 p. 10 gives 13.7% for 1985 to 2021, so it includes the very strong year to June 2021. Own check: 35 years at 13.1% plus one year at about 40% (Yale's fiscal 2021 return, from memory) averages 13.8%, so the two figures agree. Script names the right end date | PASS | |
| 11 | At least fifteen; Princeton, Stanford, MIT | YN21 | PASS | |
| 12 | Year to June 2009: about a quarter; average 19% | BW: "dropping by 24.5%"; mean -18.7% | PASS | |
| 13 | Many universities cut spending | BW: "were forced to slash spending" | PASS | |
| 14 | "Swensen told Yale's alumni magazine that the lower support for the university was 'a difficult reality to deal with'." | Quoted words are right, but not what they describe. YAM: he says Yale's ability to keep producing ever-increasing support is not in the cards for the next few years, and calls that "a difficult reality to deal with". That is the end of growth, not "lower support" | FIX | Swensen told Yale's alumni magazine that support for the university couldn't keep growing for now. He called it "a difficult reality to deal with". |
| 15 | "The unusual corners, it said, gave too little protection, and were too hard to sell." | Barron's was not opened; its case is known only from the lecture of the man it criticised (LEC). The listener must hear that (S1) | FIX | The unusual corners, as Swensen retold it, gave too little protection, and were too hard to sell. |
| 16 | Ten years: almost 9% against about 4% | LEC: "8.9% per annum"; "about 4.0% per annum"; attributed to him | PASS | |
| 17 | Advice: index funds; "passive end"; "fair fight"; mediocre results | YAM, partly: same sense; "just not a fair fight" matches. The tool paraphrased the "passive end" sentence as "almost everyone", so that quote is not confirmed word for word. LEC: "paying high fees for mediocre active results" | PASS | |
| 18 | Two books and audiences; death May 2021 at 67 | YAM, YN21 (5 May 2021); the year 2000 not re-fetched | PASS | |
| 19 | Barber and Wang: average fund like a simple mix; elite edge mostly disappears; allocation, not manager picking | BW: average 4 bps a year. Ivy League 3.15% and 3.82%, falling to 46 bps with hedge fund and private equity indexes; top-SAT schools -99 bps. Elite returns "completely explained by their strategic asset allocation decisions". Elite funds are treated fairly | PASS | |
| 20 | Alpha not spoken | notes.md says regression alpha on index factors | PASS | |
| 21 | "In twenty twenty-four, Richard Ennis wrote an article for the C F A Institute's blog, with the title 'The Endowment Syndrome: Why Elite Funds Are Falling Behind'." | Title, author, date right (4 Dec 2024). But the strongest counter-view is reduced to a title and then answered with Yale's good year. His argument can now be told: since the 2008 crisis (16 years) the Ivy League average returned 8.3% a year against 9.8% for an 85/15 index mix; he blames mainly costly alternatives. Opened at https://rpc.cfainstitute.org/blogs/enterprising-investor/2024/the-endowment-syndrome-why-elite-funds-are-falling-behind | FIX | In twenty twenty-four, Richard Ennis argued on the C F A Institute's blog that elite funds fall behind. Since the financial crisis, he wrote, Yale's group, the Ivy League, had trailed an index mix. |
| 22 | Year to June 2026: about 26%, 54.5 billion, ten years ahead of a simple mix | YN26: 26.3% net; $54.5 billion on 30 June 2026; 11.7% a year, 2.7 points above 70/30. Said as Yale's claim | PASS | |
| 23 | Retelling uses only told facts; new words explained; teaching | Read through: endowment, swap, venture capital, buyout, absolute return, hedge fund, illiquid, aligned interests, index fund, passive and active all explained at first use | PASS | |
| 24 | notes.md, rows SWAP and ENN | Both are out of date | FIX (notes only) | SWAP row: "YE21 p. 6 (he arranged the IBM and World Bank deal at Salomon); the year 1981 not confirmed in an opened source". ENN row: "opened by the critic; Ivy League average 8.3% a year against 9.8% for an 85/15 index mix, 16 years since the 2008 crisis" |

With all three script fixes the script has 1850 words (limit 1,850).

## Not proven (changes nothing)
- Official transcript not read; LEC is a third-party copy.
- Ennis compares with 85/15, Yale with 70/30, so the two results are not like for like. The script doesn't say they are.
- "Lost about a quarter" is the investment return; spending made the pot shrink more.
- The dollar-franc picture is simplified; the real deal also involved German marks.

## Round 2
Same critic role, fresh agent, 2 Jan 2027. Only changed lines and their neighbours checked, against round 1 and the evidence the main session fetched and passed on. No web fetches by me. 1,850 words, exactly at the limit: add nothing. No sentence above two numbers.

| Row | Changed line | Result |
|---|---|---|
| 14 | "...support for the university couldn't keep growing for now. He called it 'a difficult reality to deal with'." | PASS |
| 15 | "The unusual corners, as Swensen retold it, gave..." | PASS |
| 21 | Ennis: "elite funds fall behind... had trailed an index mix." | PASS, and the next line ("But Yale's latest year...") still follows |
| 24 | Notes rows SWAP and ENN | PASS |
| - | Notes, weak point 3: "Ennis is used by title only; his argument isn't described." | FIX (notes only), now untrue. Replace those two sentences with: "Ennis's main argument is told in two sentences; his 85/15 index mix differs from Yale's 70/30 comparison." |
| - | Retelling, teaching section, meta.json | PASS, consistent |

**Round 2 verdict: script PASS; one notes-only FIX, which does not block the recording.**
