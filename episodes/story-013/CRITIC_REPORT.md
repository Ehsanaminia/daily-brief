# CRITIC_REPORT: S013, Germany 1923: hyperinflation, and why the Bundesbank hates inflation (Wed 30 Dec 2026)
Critic: fresh agent, 26 Dec 2026, round 1. Checks: CRITIC.md 1-5 and 7-10 (check 6 not applicable), STORIES.md sections 2-5 and 7, stories/TOPICS.md rows S013/S016.
Opened independently (WebFetch returns a small model's extract, not the full page): Hetzel 2002 [HET] twice; Bundestag page [BT] twice; FHR 2020 paper [FHR] twice; Redeker 2019 [RED]; Sargent 1982 [SAR]; Weidmann 2017 [WEI]; Barkhausen/Teupe 2025 [BT25]; new: "In Search of the Reichsbank", chapter in Mee's *Central Bank Independence and the Legacy of the German Past* (Cambridge UP) [MEE], https://www.cambridge.org/core/services/aop-cambridge-core/content/view/754D3270DF774775D5F68193DC066707/9781108499781c1_33-89.pdf/in_search_of_the_reichsbank.pdf
Not re-fetched (shared fetch budget ran out): Haffert/Redeker/Rommel abstract [HRR], Nagel 2023 [NAG23]. Never opened: Holtfrerich, Feldman, Bresciani-Turroni, Helfferich.
Mechanical: 1,816 spoken words; `[pause 60]` present; model retelling 108 words; last line correct; meta.json valid. With all fixes below applied: 1,850 or fewer (tested on a scratch copy).

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | Line 75: new central bank built so the government could not use it; 1922 law not mentioned | Omission misleads: the listener concludes that independence was what was missing. MEE: the Autonomy Law was passed in May 1922, the directorate "could now decide monetary policy on its own", and the bank kept discounting government paper. This closes notes weak point 3 | FIX | After "...to pay its bills." insert: "A law alone isn't enough: the Reichsbank became independent in May nineteen twenty-two, yet kept funding the state." Add MEE to notes.md. Say only "May" (MEE gives 21 May; other references may use the date of the law's signing) |
| 2 | Line 65: Hetzel, "reparations were the political cause" | Wrong. HET p. 2: "The political cause lay in the inability of a fragile democracy to impose the taxes necessary to pay war reparations." | FAIL | "The American economist Robert Hetzel puts it this way: creating money was the economic cause. The political cause was a fragile democracy that couldn't raise the taxes for reparations." |
| 3 | Line 81: "Hetzel argues that this deflation ... mattered more for Hitler's rise than the hyperinflation did" | HET makes no such explicit ranking in the passages found. He ties Nazi success to the Depression and unemployment (p. 20), and n. 35 says no significant electoral support, "not even after hyperinflation", until 1929 | FIX | "Hetzel links Hitler's rise to this deflation, this long fall in prices. Even after the hyperinflation, he notes, the Nazis had little electoral support until the Depression. But the inflation had already damaged trust in the republic." |
| 4 | Line 83: "fewer than one in twenty-five knew that prices fell" | The report's introduction does say "fewer than 1 in 25 Germans are aware", but its data say something narrower: in an open question about 4% named falling prices as a key issue. In a separate estimate question about 10% put 1932 inflation below 2%, almost nobody below zero. Not naming is not the same as not knowing | FIX | "In a related report by Redeker, only about one in twenty-five named falling prices as a key problem of the Great Depression." |
| 5 | Line 67: 2020 paper, sudden stop then Reichsbank | Drops the paper's middle step (CRITIC check 9). FHR: depreciation, then a wage-price spiral from social conflict; "This spiral was accommodated by monetary authorities, leading in turn to explosive inflation" | FIX | "In that paper's view, this set off a currency crisis. Prices and wages then chased each other, and the Reichsbank made it explosive by supplying the money." |
| 6 | Line 41: Stinnes "used short-term credit from the Reichsbank" | BT names Reichsbank credit for industrial firms in general; for Stinnes it says only that he built his empire "durch die Aufnahme hoher Schulden" | FIX | "The industrialist Hugo Stinnes built a business empire by taking on large debts." |
| 7 | Line 47: on 15 November "One Rentenmark replaced one trillion paper marks... A dollar now cost four point two" | The dollar peg came on 20 November (HET p. 8; the notes say so too). "Replaced" suggests an instant swap; BT says one "equalled" a trillion | FIX | "One Rentenmark was worth one trillion paper marks. That's a one with twelve zeros. Five days later, the dollar was fixed at four point two of the new marks, the same as before the war." |
| 8 | Line 91: "Land tends to hold up better." | General asset claim with no source in notes.md; BT only says landowners gained in 1923 | FIX | Cut the sentence |
| 9 | Length after fixes 1-8 | Slightly over 1,850 | FIX | Line 53: cut "And here's the surprise." Line 81: cut "Politics needs care too." |
| 10 | Opening: Wed 30 Dec, moved from Mon 28 Dec | Both weekdays right; matches stories/STATUS.md | PASS | |
| 11 | Gold duty lifted, August 1914 | BT: 4 August 1914 | PASS | |
| 12 | War paid mostly by debt; losers to pay | BT: war bonds, debts to be repaid by the enemies' reparations | PASS | |
| 13 | About 150 billion marks of debt | BT: about 150 bn at the end of 1918 | PASS | |
| 14 | Reparations in foreign money or gold marks | BT | PASS | |
| 15 | Holtfrerich: more than half of spending not covered | HET p. 3: deficits above 50% of expenditure, 1919-23 | PASS (second-hand) | |
| 16 | Treasury bills taken by the Reichsbank | SAR; HET; MEE | PASS | |
| 17 | Rathenau, June 1922; foreign trust broke down | BT | PASS | |
| 18 | Ruhr, January 1923; passive resistance; wages paid | BT: 11 January, resistance called two days later | PASS | |
| 19 | Bread: 250; 1.5 million; about 200 billion | BT: 250, 1.5 million, 201 billion. No weight or place given; script says none | PASS | |
| 20 | Bread price above the 1918 debt | 201 bn against 150 bn, both nominal | PASS | |
| 21 | Wages weekly, daily, lunchtime; handcart; half the value gone; riots, looting | BT, close paraphrase | PASS | |
| 22 | Losers and winners | BT; HET p. 10 ("nearly everything") | PASS | |
| 23 | Mortgage backing; hard limits; no new credit | BT; SAR: 3.2 bn total, 1.2 bn to the government; borrowing from the central bank stopped | PASS | |
| 24 | 400,000 public jobs, about a quarter | BT; SAR: 25% | PASS | |
| 25 | Prices stopped within weeks; central bank money kept growing | SAR: late November 1923; "substantial growth" of notes and deposits. The belief reading is hedged | PASS | |
| 26 | Helfferich's chain | FHR quotes him: burdens, weaker mark, import prices, domestic prices and wages, money | PASS (second-hand) | |
| 27 | Havenstein: Treasury notes the only way | HET p. 6 | PASS (second-hand) | |
| 28 | Bresciani-Turroni: spending covered by new money | FHR cites him for the monetary view | PASS (second-hand) | |
| 29 | Holtfrerich: 10% of income; direct taxes; inflation tax | HET pp. 3-4 (10% for 1919-22) | PASS (second-hand) | |
| 30 | 1948 reform; Bundesbank 1957 | NAG23 as cited in notes; not re-fetched | PASS (not re-fetched) | |
| 31 | Weidmann: warning; lowest G7 inflation to 1998 | WEI: both found, average 1956-1998 | PASS | |
| 32 | Feldman: lasting trauma | BT reports him in these terms | PASS (second-hand) | |
| 33 | Memoirs: almost half; trauma put together later | BT25: 80 of 179; findings "rebut the persistence thesis" | PASS | |
| 34 | Mee; independence from Allied plans, heavy resistance | BT25, citing Mee 2019 and Buchheim 2001 | PASS | |
| 35 | 1932 unemployment above a quarter | HET Table 2: 28.1% | PASS | |
| 36 | Haffert/Redeker/Rommel: many merged the two crises | RED supports it: 1923 and 1932 estimates distributed alike; almost a quarter put high unemployment and inflation together. HRR abstract not re-fetched | PASS | |
| 37 | Course links: ep 006, 105, 109, story 007 | Opened: 006 lines 35/43, 105 line 27, 109 lines 17-23, story-007 line 81. All played; no forward links | PASS | |
| 38 | At most two numbers per sentence | Sentence-by-sentence pass, a date counted as one | PASS | |
| 39 | Tell it back and model retelling | Only facts told; 108 words | PASS | |
| 40 | Teaser | S016, Thu 31 Dec, Delors report to 1 January 1999 | PASS | |
| 41 | Causes, terms, rules, meta.json | Causes attributed; new terms explained; no advice, nothing personal; meta.json accurate | PASS | |

## Not proven (listed; they change nothing)
- Holtfrerich, Feldman, Bresciani-Turroni and Helfferich are reported fairly as far as the citing works show, but nobody has opened the originals. Optional, if words allow, in the sources line: "Some older authors are quoted through these works."
- 15 to 20 November: HET gives the peg date; the market rate on 15 November was not checked in an opened source.
- Reparations were also partly paid in goods such as coal. The script's "foreign money or gold marks" follows BT.
- BT also counts workers among the losers; HET says unionised workers kept their real wages. The script takes no side.
- BT's 1922 dollar rates look inconsistent (notes weak point 2). None is spoken.
- TTS: check "I O Us" (may be read "I O us"), Helfferich, Bresciani-Turroni and Teupe on the render.

Overall: 32 PASS, 8 FIX (#1, #3-#9), 1 FAIL (#2).
Round 1 verdict: BLOCKED until #1-#9 are applied; then re-check the changed lines only.

## Round 2
Critic: second fresh agent, 26 Dec 2026. Changed lines only. 1,849 words.

| Round 1 item | Check | Result |
|---|---|---|
| #1 1922 independence | Applied; matches the MEE passages in round 1 (chapter not re-opened) | PASS |
| #2 Hetzel's two causes | Applied; matches the p. 2 quote | PASS |
| #3 Hetzel and Hitler's rise | Applied; no ranking claimed; reads well | PASS |
| #4 One in twenty-five | Applied; "named", not "knew" | PASS |
| #5 2020 paper | Applied; all three steps told | PASS |
| #6 Stinnes; #7 Rentenmark and peg | Applied; at most two numbers per sentence | PASS |
| #8, #9 cuts | Done; no gap left in the text | PASS |
| Retelling, meta.json | Only told facts; accurate | PASS |
| notes.md | New rows match, but three older lines now contradict the script | FIX (notes only) |

Remaining fixes, notes.md only (the script is final):
1. 2020 paper row, last column: "the script also tells the wage-price step; the paper rejects both the reparations view and Sargent's budget view".
2. Weak point 1: remove Mee from the unopened authors and add "One chapter of Mee was read by the critic."
3. Weak point 3: "The May 1922 law that made the Reichsbank formally independent is now in the script, on one source [MEE]; the script says only 'May'."

Round 2 verdict: script PASS; FIX the three notes.md lines above, no further critic round needed.

After round 2 (writer, 26 Dec 2026): the three notes.md lines were corrected as listed. Result: PASS.
