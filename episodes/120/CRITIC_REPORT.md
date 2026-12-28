# Critic report, ep 120 (Reading an economic number on the day), round 1: FAIL (1 FAIL, 5 FIX)

Line numbers are those of script.txt.

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L87 10 Dec 2026 as "an even clearer case" that the fall wasn't about the number; only AI named | AP via adn.com 10 Dec: the ten-year yield jumped after the inflation report (up to 4.99%), high inflation and two more likely rate rises weighed on shares. Business Today 11 Dec: Fed, inflation and AI financing. ep 053 notes: "sticky inflation" named first. The script leaves out the reasons that point back to the number | FAIL (check 3) | F1 |
| 2 | L47 "can easily be off by about 120,000" | BLS technical note: 90% interval, plus or minus 122,000. That is the edge of the usual range (about 9 in 10), not an easy miss | FIX (check 9) | F2 |
| 3 | L75 "That's good for shares" | No reason given; the mechanism is missing (check 7), and Q3 and the interview depend on it. Ep 100 L117 and ep 110 step 5 have it | FIX | F3 |
| 4 | Title, description and ep 119 teaser promise "why good news can make prices fall" | The script only walks through bad news lifting shares. Good news lowering shares is never said, and Q1's answer leaves it out | FIX (checks 5, 6) | F4 |
| 5 | L99 "Only the surprise against the consensus moves the price" | Too absolute: ideas two and three show details, revisions and other news also move it | FIX | F5 |
| 6 | L137 Q4 answer | Asks about bond investors but never reaches the bond price | FIX | F6 |
| 7 | 10 Nov 2022: 7.7% vs about 8%, S&P +5.5%, ten-year -0.27 points | Irish Times | PASS | |
| 8 | 4 Dec report: -6,000 vs +90,000; -57,000 and -21,000 = -78,000; rate 4.0% | leprivatebanker, pandaforecast (labour force -178,000, household employment +22,000) | PASS | |
| 9 | S&P 4 Dec -1.47%, yield 5.076 to 5.022; S&P 10 Dec -2.91% | Recomputed from prices.csv | PASS | |
| 10 | Unemployment-news study | NBER w8092 abstract page: rate news dominates in expansions, profit news in contractions | PASS | |
| 11 | Next jobs report 8 Jan 2027, 14:30 Berlin | BLS schedule, 8:30 ET | PASS | |
| 12 | Numbers per sentence, formulas, advice, closing line, load (3 ideas, pictures, checkpoint, recap) | Read through | PASS | |

## Check 6
| Question | Concepts needed | TAUGHT.md grade and episode/line | Result |
|---|---|---|---|
| Checkpoint | consensus, noise | today L17, L39 to L47 (rows 523, 524 FULL) | PASS |
| Q1 | surprise; other news the same day | rows 523, 526, today | PASS after F1, F4 |
| Q2 | revisions, noise | row 524 today; row 467 FULL ep 095 | PASS |
| Q3 | main worry, rate message | row 525 today | PASS after F3 |
| Q4 | core inflation, surprise, bond prices | row 492 FULL ep 100, cue given; row 32 FULL, ep 110 step 4; chain walked in ep 110 steps 2 to 4 | PASS after F6 |
| Interview | already in the price, surprise, rates and shares | row 503 FULL ep 104; row 523 today; chain walked in ep 110 steps 3 to 5 | PASS |

## Fixes
See the exact old and new text below.

**F1 (L87)** Replace the whole paragraph with:
"Another case came six days later. American inflation was three point seven percent, about what economists had expected. No real surprise in the headline. And yet the S and P 500 fell by almost three percent that day. Reporters named several reasons. Inflation was still high. The central bank had signalled more rate rises the day before. And there were worries about the boom in artificial intelligence. So the number was part of the story, but not the whole story."
Also LEDGER row 526: quote "the number was part of the story, but not the whole story"; name "A move on the day of a number isn't always because of the number alone". Add the AP and Business Today links to notes.md.

**F2 (L47)** Old: "The office that makes the report says that the monthly number can easily be off by about one hundred and twenty thousand, in either direction."
New: "The office that makes the report gives a range for the error: about one hundred and twenty thousand, in either direction. Nine times out of ten, the truth should be inside that range."

**F3 (L75)** Old: "That's good for shares. Message two"
New: "That's good for shares, because loans stay cheaper, and future profits are worth more today. Message two"

**F4 (L77 and L119)** L77 old: "People say: bad news is good news."
New: "People say: bad news is good news. It also works the other way round. In such a year, a very strong number can push shares down, because people fear higher rates."
L119 old: "Then three is a disappointment. Or something else happened on the same day."
New: "Then three is a disappointment. Or growth was stronger than expected, and people feared higher rates. Or something else happened on the same day."

**F5 (L99)** Old: "Only the surprise against the consensus moves the price."
New: "The market reacts to the surprise against the consensus, not to the number itself."

**F6 (L137)** Old: "so rates may have to stay high."
New: "so rates may have to stay high. Then yields tend to rise, and the bonds they already own lose value."

## Not proven (change nothing)
- L95 "less than a second" and L53 "the price turns round once people have read page two" have no source in notes.md. Both are plausible and L53 is hedged.
- L17: the consensus is only an approximation of what the market expects.
- L95 spreads: the cited study covers US Treasuries, not all markets.
- Counter-view (trading on releases) is fair.

## Round 2 (28 Dec 2026): PASS
F1 to F6 are in. The 10 December paragraph fits episode 121 (rate rise on 9 December), and "good news can push shares down" is now taught before Q1 needs it. No remaining FIX.
