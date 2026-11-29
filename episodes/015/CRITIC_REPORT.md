# CRITIC REPORT: episode 015 (Mon 30 Nov 2026, slot C), round 1

Critic: fresh agent, did not write the episode. Inputs: `script.txt`, `notes.md`, `TAUGHT.md`, eps 013 and 014 scripts (same-day, FULL lessons count), `STATUS.md` (slot plan), `market-news-lab/data/prices.csv`. Data: `git fetch` shows origin/main = f098c9d "Update prices for 2026-11-28", local is level with it, no newer rows; the SPX `change_pct` column agrees with close-to-close returns (mean 0.03, sd 0.947). Own scripts: `/tmp/claude-0/-home-user/75e5e8a0-379f-5285-a83a-560201600c42/scratchpad/critic015/calc.py` (all numbers) and `nums.py` (numbers per sentence, word count), run with `python3 -I`.

Line numbers refer to `script.txt` (blank lines counted). External facts were checked against tier 1/2 knowledge (CFA L1 Quant "Sampling and Estimation"; BKM; Hull RMFI; Ang). No web lookup was needed: nothing here is disputed.

**Verdict: BLOCKED.** 2 FAIL (check 7, more than two numbers in one sentence), 3 FIX (two teaching/precision lines in the script, one TAUGHT.md row name in notes.md). Every market number, every worked number, the CLT statement, the confidence-interval reading and all quiz and interview questions pass.

Convention for counting numbers (same as the ep013 report): episode numbers, dates and counts ("two assets", "one way") count; index names ("S and P 500") and question labels ("Question three") do not; the same number said twice counts once.

## Main table

| # | Claim or line | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | L1 "episode fifteen… third of today's four episodes… markets were in episode thirteen" | 9. STATUS.md L37: Mon 30 Nov runs A=013 (markets), B=014, C=015, D=016 | PASS | |
| 2 | L1 recap of ep014 (correlation −1 to +1, lower correlation = more cancelling = diversification, beta, correlations rise in a crisis) | 5. Matches ep014 summary paragraph almost word for word | PASS | |
| 3 | L1 "Correlation measures how two assets move together, from minus one to plus one." | 7. Three numbers in one sentence (two, minus one, plus one). Borderline, but the house convention counts "two assets"-type counts. | FAIL | Replace with: "Correlation measures how two assets move together. It runs from minus one to plus one." |
| 4 | L9 population, sample, statistic as an estimate of the population value | 1. CFA L1 Quant "Sampling and Estimation" (population, sample, statistic vs parameter); BKM | PASS | |
| 5 | L11 soup: sampling error shrinks with more data, sampling bias does not | 1/5. CFA L1 Quant (sampling error vs sample selection bias); correct and well chosen | PASS | |
| 6 | L13 CLT: "take the average of many independent draws, and that average follows something close to a bell curve, even if the single draws do not" | 1. CFA L1 Quant: random sample (i.i.d.), finite variance, large n → sample mean approximately normal. The finite-variance condition comes later in plain words (L29 "not too wild"); "identically distributed" is not stated, which is an acceptable beginner simplification (see not-proven #1). | PASS | |
| 7 | L15 dice: one die flat; two-dice average peaks at 3.5; "only one way to get a double six"; thirty dice → tight bell | 1/2. Sum 7: 6 of 36 ways; double six 1 of 36. SD one die 1.708, mean of 30 dice 0.312 (about a fifth). Correct. | PASS | |
| 8 | L15 "Averages near three and a half suddenly become the most common, because there are many ways to get them and only one way to get a double six." | 7. Three numbers in one sentence (three and a half, one way, double six) | FAIL | Replace with: "Averages near three and a half suddenly become the most common. There are many ways to get them, and only one way to get a double six." |
| 9 | L15 link to ep013 binomial → bell | 1. de Moivre–Laplace, a special case of the CLT; ep013 L41 says the same | PASS | |
| 10 | L17 "the spread of an average shrinks with the square root of the number of observations… Four times as much data halves… A hundred times… a tenth" | 1/2. SE = σ/√n: 1/√4 = 1/2, 1/√100 = 1/10. Results stated, no working. | PASS | |
| 11 | L17 link to ep011 square root of time, "same mechanism: ups and downs partly cancel" | 1. Variance of a sum of independent returns grows with n, so SD of the sum grows with √n and SD of the mean falls with √n. Same mechanism, correctly linked. | PASS | |
| 12 | L19 CI definition: "if you repeated the whole exercise many times, the range would catch the true value most of the time… about ninety-five percent of repeats" | 1. Correct frequentist coverage interpretation (CFA L1 Quant). It does not slip into "95% chance this range holds the value". | PASS | |
| 13 | L19 three width drivers (more variable data wider; more data narrower; more confidence wider) and "more data is the only way to get both" | 1. Correct (width ∝ z·σ/√n) | PASS | |
| 14 | L23 "average day… a gain of about three hundredths of a percent" | 2. SPX, 250 daily returns, close 28 Nov 2025 to close 27 Nov 2026: mean 0.0298% | PASS | |
| 15 | L23 "typical daily move was about one percent" | 2. SD 0.947%. Same wording as eps 011 and 013. | PASS | |
| 16 | L23 "uncertainty around that average is about twice as big as the average itself" | 2. Standard error 0.947/√250 = 0.0599%; ratio 2.01 (t-stat 0.50) | PASS | |
| 17 | L23 "range runs from a small loss per day to a small gain" | 2. 95% CI −0.088% to +0.147% per day | PASS | |
| 18 | L23 "A whole year of daily data cannot even tell us for certain that the market tends to go up." | 1/5. The bar is wrong. Statistics never tells anything "for certain", and the lesson just taught that more data narrows the range but never removes it. The finding is that the range includes zero, so the data cannot show a positive average *with confidence*. "For certain" suggests that enough data would give certainty. | FIX | Replace with: "A whole year of daily data cannot even show, with any confidence, that the market tends to go up." |
| 19 | L23 → L25 jump from 250 daily observations to "With only one year of data… about thirty points either side" | 5. Teaching gap. L19 and L17 say "more data" narrows the range, and L23 has 250 observations. Then L25 says one year gives only ±30 points. A listener will ask why 250 observations count as "one year". The reason is a key professional point (Merton 1980, J. Financial Economics 8; BKM ch. 5): for an *average return*, precision depends on how many years you watched, not how often you sampled. Checked: the daily interval ×252 = −22% to +37% a year, the same as one yearly observation with 15% vol (7.5 ± 29.4). Without one bridging sentence, the episode invites the wrong inference that slicing a year into days pins down the yearly average. | FIX | Replace "Now think in years." with: "Notice that cutting the year into days did not help. For an average return, what counts is how many years you watched, not how often you looked. So now think in years." |
| 20 | L25 "volatility of about fifteen percent a year, roughly what the S and P 500 showed this past year" | 2. 0.947 × √252 = 15.03% | PASS | |
| 21 | L25 one year: "about thirty points either side"; 25 years "about six"; "about three points… about a century" | 2. 1.96 × 15/√n: 29.4; 5.88; n for ±3 = 96 years. Assumes independent yearly returns and a known 15% vol (stated in notes) | PASS | |
| 22 | L25 "over a century, the economy, the companies and the rules all change, so the population itself does not stay the same" | 1. Non-stationarity / time-period bias (CFA L1 Quant; Ang ch. 8). Fair. | PASS | |
| 23 | L27 fund: 10% average, 3 years, 20% vol → "about minus thirteen to about plus thirty-three percent a year" | 2. 10 ± 1.96 × 20/√3 = −12.6 to +32.6. Honest description? Yes: if the 20% vol is measured from the fund's monthly returns (the normal way), the 95% interval with t (35 df) is −13.4 to +33.4, which still rounds to the spoken numbers. If vol came from only 3 yearly numbers, the honest range would be far wider (t, 2 df: −39.7 to +59.7). Either way, the spoken range is not too wide, and the conclusion "almost no evidence" holds. "The usual range" ties back to L25's "usual ninety-five percent range". | PASS | |
| 24 | L29 CLT "needs the draws to be independent and not too wild"; clustering → not fully independent; fat tails → few days carry weight; slower convergence | 1. Volatility clustering = returns nearly uncorrelated but not independent (Cont 2001; Hull RMFI). Equity tails are heavy but usually with finite variance, so "bend" (not "break") plus "takes longer to get there" is the correct reading (Berry–Esseen: heavier tails → slower convergence). | PASS | |
| 25 | L29 "monthly returns are closer to a bell curve than daily returns" | 1. Aggregational Gaussianity: Cont (2001) Quantitative Finance 1(2); also Campbell, Lo and MacKinlay ch. 1 / Hull RMFI on daily kurtosis. Own check: SPX daily excess kurtosis this year 4.5. | PASS | |
| 26 | L31 counter-view: Bayesian critique of CI interpretation; prior + update; "a confidence interval describes how reliable the method is, not a guarantee about this one range" | 4. Fair and correctly stated (Hoekstra et al. 2014; CFA L1 Bayes). The other strong counter-view (Mandelbrot: infinite variance, CLT fails) is covered in substance by L29 and ep013. | PASS | |
| 27 | L33 professional checks; L35 summary | 5. Summary matches the lesson; no new claims | PASS | |
| 28 | L39/L43 interview question and model answer | 1/2. Statement matches L13/L17; "fifteen percent… twenty-five years… about six points" = 5.88; limits (fat tails, clusters, biased sample) correct. Structure note helpful. | PASS | |
| 29 | L49 to L65 quiz answers | 1. Q1 halves (√4); Q2 bell curve; Q3 no, wide range; Q4 square root of time. All correct. | PASS | |
| 30 | L69 teaser ep016 (review of distributions, correlation, samples + credit risk, mutual fund vs ETF, who gets paid first, what sits inside a fund) | 6. STATUS.md L43 slot D gap list; ep016 script opening and body cover exactly these | PASS | |
| 31 | Causes of market moves | 3. None given. No sentence explains why the market moved. | PASS | |
| 32 | Spoken formulas / step-by-step calculations | 7. None. The √n rule is stated in words with results ("halves", "a tenth"); ranges are given as results. | PASS | |
| 33 | Mechanism in the lesson | 7. Why averages form a bell (many ways to reach the middle, swings cancel); why spread shrinks (cancelling); what widens or narrows a CI; why returns converge more slowly (clusters, fat tails). Present. | PASS | |
| 34 | Language and TTS | 8. Numbers are written as words; "S and P 500" and "E T Fs" are house style; no typos found | PASS | |
| 35 | L69 ends "Educational, not financial advice."; no buy advice; no personal data | 9 | PASS | |
| 36 | Length | 1,689 spoken words (pauses excluded): inside 1,650 to 1,950. The fixes add about 25 words. | PASS | |
| 37 | notes.md "TAUGHT.md updates": "New FULL: … standard error / square-root-of-n rule" | 6. The term "standard error" is never said in the script, which uses "the spread of an average" / "uncertainty". If the row says "standard error", a later quiz using that word would pass check 6 for a term Ehsan has never heard. | FIX | In notes.md, replace "standard error / square-root-of-n rule" with "spread of an average shrinks with the square root of the number of observations (the term 'standard error' NOT yet taught)". Use that wording for the TAUGHT.md row. |

## Check 6: questions match teaching

| Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
|---|---|---|---|
| Interview (L39): What is the CLT and why does it matter for an investor? | CLT; spread of an average and the √n rule; confidence interval; volatility; fat tails; volatility clustering; sampling bias; normal distribution | CLT: FULL ep015 L13 to L15 (definition, mechanism, dice example). √n rule: FULL ep015 L17 (+ L23 to L27 examples). CI: FULL ep015 L19 to L27. Volatility: FULL ep011 (#116), used ep015 L25. Fat tails: FULL ep011 (#120) + ep013 L43 to L45. Clustering: FULL ep013 L47 (mechanism now present) + ep015 L29. Sampling bias: FULL ep015 L11. Normal: FULL ep013 L27 to L31. | PASS |
| Model answer (L43) | same as above, plus "independent observations" | Independence: explained ep013 (binomial "tries must not affect each other") and ep015 L29 | PASS |
| Q1 (L49): 4× years of data → CI width? | CI; √n rule | FULL ep015 L17, L19 | PASS |
| Q2 (L53): what does the CLT say about an average of many independent draws? | CLT; bell curve | FULL ep015 L13 to L15; normal FULL ep013 | PASS |
| Q3 (L57): 10% over 3 years, strong evidence? | CI; short track record | FULL ep015 L27 (exact same example) | PASS |
| Q4 (L61): does volatility grow linearly with time? (older term) | square root of time | FULL ep011 (#117), ep011 is within the last 4 episodes (011 to 014), and it is re-explained in ep015 L17 | PASS |
| Sprint words | none in this episode | n/a | PASS |
| Teaser ep016 (L69) | review + 4 gap concepts | matches STATUS.md L43 and the ep016 script | PASS |

**Writer's proposed TAUGHT.md updates**

| Proposal | Script evidence | Verdict |
|---|---|---|
| New FULL: population vs sample | L9 definition (statistic as estimate), L11 soup example, L7 why it matters | Agree |
| New FULL: sampling error vs sampling bias | L11 definition, mechanism (more data helps one, not the other), soup example; L33 | Agree |
| New FULL: central limit theorem | L13 to L15, L17, L29 (conditions) | Agree |
| New FULL: "standard error / square-root-of-n rule" | L17 mechanism + examples; the term "standard error" is never spoken | Agree on the concept, not the name. See FIX #37 |
| New FULL: confidence interval | L19 definition + width drivers, L23 to L27 examples, L31 interpretation | Agree |
| New FULL: uncertainty of average returns / short track records | L23 to L27, Q3 | Agree. It reaches its full clarity once FIX #19 is applied (years, not observations). |
| New LIGHT: Bayesian view | L31 only | Agree |

## "Not proven" objections (listed; they change nothing)
1. L13/L29 The CLT conditions are given as "independent" and "not too wild". The textbook form is i.i.d. with finite variance. "Identically distributed" is missing. Volatility clustering breaks that too, which L29 partly covers ("population does not stay the same" in L25). That is fine for a beginner, but an interviewer at CFA level may expect "i.i.d., finite variance". "Variance" is not yet taught, so it cannot be added without a lesson.
2. L25 "With only one year of data, the usual ninety-five percent range…": with one observation you cannot estimate volatility from the sample itself. The example works only because the 15% vol is taken as known (from daily data). The script says "Say a stock market has a volatility of…", so this is implicit and acceptable.
3. L25 15% is this year's S&P vol. Long-run S&P yearly vol is closer to 18 to 20% (Damodaran / DMS data), which would make every range wider. Using 15% therefore errs on the generous side, and the lesson's message only gets stronger.
4. L27 notes.md justifies the fund range against a t-distribution with 2 df. The more realistic comparison is vol measured from 36 monthly returns (t, 35 df: −13.4 to +33.4). The spoken numbers hold either way. The writer may want to note this in notes.md.
5. L31 The "people misread a CI" point is made by frequentist teachers too, not only Bayesians. Attributing it to Bayesian statisticians is a framing choice, not an error.
6. Counter-view not mentioned: pooling many countries (Dimson, Marsh and Staunton) narrows the estimate of the long-run equity premium more than one country's history can. It fits naturally into a later equity-premium lesson.
7. L7 "Every number in finance is a guess about something you cannot see directly": rhetorical. Prices themselves are observed. The next sentence makes clear it means true averages.

## Round 2 (changed lines only)

Re-checked against the current `script.txt`, `notes.md` and `TAUGHT.md`. `nums.py` re-run: no sentence in the changed lines has more than two numbers. Length is now 1,718 words, inside the target.

| # | Changed line | Check | Result |
|---|---|---|---|
| 3 | L1 "Correlation measures how two assets move together. It runs from minus one to plus one." | 7. At most two numbers in each sentence. The ep014 recap is still accurate. | PASS |
| 8 | L15 "Averages near three and a half suddenly become the most common. There are many ways to get them, and only one way to get a double six." | 7. One and two numbers. The meaning is unchanged, and "them" clearly refers to the averages. | PASS |
| 18 | L23 "A whole year of daily data cannot even show, with any confidence, that the market tends to go up." | 1/5. Matches the interval that includes zero (−0.088 to +0.147); "for certain" is gone. | PASS |
| 19 | L25 "Notice that cutting the year into days did not help. For an average return, what counts is how many years you watched, not how often you looked. So now think in years." | 1/5. Correct (Merton 1980, JFE 8(4); the daily interval scaled to a year equals the one-year interval). It does not clash with L17/L19 "more data" or with Q1, which says "years". No numbers, no formula. It also does not contradict L33 "How many independent observations are behind it, really?" but supports it. | PASS |
| 37 | notes.md L42 and TAUGHT.md row 144: "Spread of an average shrinks with the square root of the number of observations (term "standard error" NOT yet taught)", FULL ep015 | 6. The row name matches what is spoken. FULL is justified: L17 has the definition and the mechanism (cancelling), L17 and L23 to L27 have the examples. | PASS |

New issues created by the changes: none.

**Round 2 verdict: PASS.** No open FIX or FAIL. The build may proceed.

Not proven (changes nothing): notes.md L34 (question map) still writes "standard error / square root rule" as a label. The script and TAUGHT.md are correct, but the writer may want to align the wording for consistency.
