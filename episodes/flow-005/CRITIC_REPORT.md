# CRITIC_REPORT: F005 (Tue 29 Dec 2026), round 1

**Verdict: FIX (4 FAIL, 5 FIX). Blocks the build until the lines below are changed.** Numbers recomputed with the critic's own script from prices.csv, macro.csv and cot.csv (commit 9832249); source pages re-opened 29 Dec, about 03:25 to 03:40 Berlin. Pages were read through a summarising fetch tool, not as raw text.

## FIX and FAIL
| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L53 "I compare them with Thursday, because New York and Frankfurt were closed on Friday." | Wrong base day for the DAX. Xetra was also closed on Thu 24 Dec (CALENDAR.csv row 24 Dec; F004 script said so; last DAX row in prices.csv is 23 Dec). The DAX +0.57 % is against Wed 23 Dec. The Nikkei is against Friday. | FAIL | "I compare them with each market's last close before Christmas. For New York, that is Thursday. For the German DAX, it's Wednesday, because Frankfurt was already closed on Christmas Eve." |
| 2 | L5 "And America's trade gap is the biggest on record." | The record is for goods only (Census advance report; Reuters: "goods trade deficit"). Services are not in it. | FAIL | "And America's trade gap in goods is the biggest on record." |
| 3 | L31 "The gap is about one hundred sixty-three billion dollars. Reuters calls it a record." | Same point: say that services are left out. | FIX | "The gap is about one hundred sixty-three billion dollars. That counts goods only, not services such as software or tourism. Reuters calls it a record." |
| 4 | L35 "Step one ... Step two: that usually makes its own growth number lower. Reuters says trade cut more than three percentage points from America's growth in the third quarter." | Mechanism misleads. Imports are subtracted only because they are already inside consumption and investment; an imported machine is about neutral for GDP (notes.md says this itself, and L47 says "things made abroad don't count"). Reuters also gives Q3 growth of 4.3 %, annualised; without it the listener hears a slump. | FAIL | "Step two: that spending adds nothing to America's own growth number, because the goods were made abroad. And when a country also sells less abroad, its growth is usually lower. Reuters says trade cut more than three percentage points from America's growth in the third quarter. The economy still grew, at a yearly pace of four point three percent." |
| 5 | L19 "Micron, a maker of memory chips, still lost almost two percent. So there is no simple story here." | Told inside the chip-bill story, so it sounds like an effect of the bill. The cited source (TheStreet) gives another reason: the Pentagon said it is removing the Chinese memory maker CXMT from its list of Chinese military companies, raising worry about competition. | FAIL | "Micron, a maker of memory chips, still lost almost two percent. But TheStreet links that to other news: the Pentagon is taking a Chinese rival off its list of military companies. So there is no simple story here." |
| 6 | L39 "Separately, price says: US government bonds hardly reacted. The ten-year yield stayed close to five percent on Monday." | Number right (AP 5.03 % from 5.04 %), but "reacted" joins news and price (FLOW.md headline rule 3), and the number is not in our data, so the source must be spoken. | FIX | "Separately, price says: US government bonds hardly moved on Monday. The AP puts the ten-year yield at about five percent, almost unchanged." |
| 7 | L63 "Bitcoin fell almost two percent." | Number right (Babypips, -1.87 %), but L55 promises to name each source, and this one has none. | FIX | "Bitcoin fell almost two percent, also according to Babypips." |
| 8 | L23 "Cuba denies that it has such weapons." | AP: President Diaz-Canel denied that Cuba has acquired or developed *offensive* weapons. The script turns that into a denial of the whole drone and missile program. | FIX | "Cuba's president denies that his country has offensive weapons." |
| 9 | L93 "In the night to Thursday, at half past two, China publishes..." | Time right (09:30 Beijing = 02:30 Berlin), but this is not natural English and is easily heard as Thursday night. | FIX | "Very early on Thursday, at half past two in the morning, China publishes its survey of factory managers." |

## PASS
| # | Claim | Check and source | Result |
|---|---|---|---|
| 10 | Truce to 10 July; Tokyo core 3.1 % against 3.2 % | Reuters (investing.com; KFGO) | PASS |
| 11 | Christmas Eve pledge, won't sign, no veto, becomes law | PBS/AP; Reuters; ABC News | PASS |
| 12 | Limits start on Friday | AP closing bell: "go into effect on Friday" (Al Jazeera only says early January; the script attributes it to AP) | PASS |
| 13 | Most advanced chips blocked, older ones with notice to Congress | ABC News (Blackwell; H200, 15 days) | PASS |
| 14 | Foreign ministry, "resolute countermeasures"; China asked the US not to do it | Spokesperson Guo Jiakun, Fri 25 Dec (PTI via Greater Kashmir). The Reuters piece in notes.md says only "China's government": add the PTI link to notes.md | PASS |
| 15 | Chip index low almost -2 %, close +0.8 % | TheStreet (-1.8 %, +0.8 %); Seoul Economic Daily (+0.8 %) | PASS |
| 16 | Shipyard, Port of Havana, one injured, ties cut | AP via KSL; AP closing bell (severing remaining ties) | PASS |
| 17 | Brent -0.7 %, about 90; brief spike; Cuba not a major supplier | Reuters via Euronext (90.15, -0.65). AP's 87.88 is the March contract | PASS |
| 18 | Cruise lines and airlines fell after the strikes, Carnival about -2 % | AP closing bell (-1.9 %) | PASS |
| 19 | Imports 374, exports 211, gap 163; expected 147; AI imports; exports down | Census 373.6 / 210.9 / 162.7; investingLive 147.2; Reuters | PASS |
| 20 | S&P -0.2 %, about 7,420, a fifth of a normal day | 7,418.97, -0.16 %; own sd 1.00 % | PASS |
| 21 | DAX +0.6 %, Euro Stoxx +0.5 %, London closed | Yahoo +0.57 %; ad hoc news +0.53 % (6,257.19 = prices.csv 24 Dec) | PASS (base day: item 1) |
| 22 | Nikkei -0.5 % against Friday; Hang Seng -1.4 %, a bit more than normal | Armenpress 59,947.27, against 60,245.04 = -0.49 %; 22,383.55 = -1.38 %, own sd 1.17 % | PASS |
| 23 | Asia this morning, Taiwan and South Korea lead | Bloomberg via swissinfo, 02:47; said as not a close | PASS |
| 24 | Gold a bit more than -1 %, about 3,600; dollar index +0.3 %; Bitcoin a normal day | AP 3,603.10, -43.60 (-1.2 %); Babypips 106.44, +0.27 %; Bitcoin sd about 2.5 to 2.6 % | PASS |
| 25 | VIX a bit over 15, up a little | Yahoo 15.43, +0.61 | PASS |
| 26 | Bund 3.3 % and HY spread about 3.5 points, Wed 23 Dec | macro.csv 3.30; 3.58 to 3.55 | PASS |
| 27 | Yen almost 163, weakest since July | Bloomberg via swissinfo, 162.91 | PASS |
| 28 | Leveraged funds net short 28k to 18k, about a third smaller, sells -10k, buys flat | cot.csv: -27,749 to -18,220 (-34 %); shorts -9,928; longs -399; 16 to 21 Dec = five days | PASS |
| 29 | Money funds about 8.1 trillion, +13 billion | ICI 8,081.02 bn, +13.45 bn, week to 23 Dec | PASS |
| 30 | Fed minutes Wed 20:00, CFTC later, Frankfurt 14:00 close, holidays, NYSE open 31 Dec | CALENDAR.csv; aktiencheck.de; NBS calendar | PASS |
| 31 | Fed raised rates in December | AP closing bell | PASS |
| 32 | Santa Claus rally window, three falls in a row, one good day and one weak | Yahoo 24 and 28 Dec; prices.csv +0.71 %, then -0.16 %. Not in DESK_TALK.md | PASS |
| 33 | Pictures, plain-word definitions, no advice, at most two numbers per sentence, closing line | Read line by line. No quiz or Call it, so no check 6 table | PASS |

No 28 Dec snapshot row from prices.csv is spoken as a close.

## Not proven (change nothing)
- Length: 2,042 words without pause tags, slightly over 2,000. The fixes add about 65 words. Optional cut: L103.
- Yen: from 16 to 21 Dec the net short shrank, but on 8 Dec it was only 644 contracts. "Less negative" is true for the five days spoken, not for the month.
- Reuters' oil report also covers new tanker hits near Hormuz, arguably the bigger oil story than Cuba. L25 names Hormuz, but not the new hits.
- AP and investingLive say chip shares were among Monday's biggest weights, while the chip index closed higher. "More mixed" is fair.
- "Asia fell": Tokyo's broader TOPIX rose 0.14 % (Armenpress). The two indexes named did fall.
- L101 "the trade truce probably still holds" is the script's own view, but it is framed as a check.
- L49 "in front of his": "in front of theirs" is more neutral.

# Round 2 (final; changed lines only)

**Final verdict: PASS once the one-sentence FIX below is applied exactly as written. No FAIL left, and no further check is needed.** (Line numbers are those of the round 2 script.)

| # | Changed line | Check | Result | Exact fix |
|---|---|---|---|---|
| R1 | L61, emerging markets sentence cut | FLOW.md, scoreboard: "Always cover: ... emerging markets". The gap must be said, not dropped silently (EEM ends 24 Dec) | FIX | Add at the end of L61: "For emerging markets, meaning developing economies like India or Brazil, we have no Monday number." |
| R2 | L53 "each market's last trading day before that" | New York Thu, DAX Wed; also right for the Nikkei (Fri, said in L61), Euro Stoxx and Hang Seng (Thu). Better than the round 1 wording | PASS | |
| R3 | L5, L31, L35 trade gap in goods, services, growth mechanism, 4.3 % | Census; Reuters. L31 reordered: 147 still attributed to investingLive | PASS | |
| R4 | L19 Micron and the Pentagon list | TheStreet | PASS | |
| R5 | L23 denial; L39 yield from AP; L63 Bitcoin from Babypips; L93 time; L49 "theirs" | As in round 1 | PASS | |
| R6 | L79 car-maker hedge cut | "Hedge vs bet" is FULL in TAUGHT.md (row 498, ep 101) and leveraged funds too (row 512, ep 106), so the short form is enough | PASS | |
| R7 | L103 shorter CIO question two; L107 football fan cut | Still a question; the phrase is still explained and sourced | PASS | |
| R8 | notes.md: DAX base day, PTI link, EEM | Correct. After R1, change EEM "(not spoken)" back to "(said so)" | PASS | |

Not proven: length is 2,083 words without pause tags (about 2,100 with R1), slightly over the 2,000 guide.
