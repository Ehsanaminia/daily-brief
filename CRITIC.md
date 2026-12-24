# CRITIC: the two-force check for every Daily Brief episode (27 Nov 2026)

Ehsan, 27 Nov 2026: two forces work on everything. Force 1, the writer, finds the best material and makes sure it is correct. Force 2, the critic, tries to disprove it before anything is published, then the writer fixes every issue.

## Force 1: the writer
- Builds each lesson from the vetted list in `SOURCES.md` (tier 1 official and syllabus, tier 2 textbooks and courses, tier 3 podcasts for ideas and examples only, tier 4 Ehsan's fund-manager repo, which must always be consulted). Podcasts are never copied and never the only source for a fact.
- Every number and claim goes into `notes.md` with its source. Market numbers come from News Lab `prices.csv`, re-fetched first.
- Every lesson has a plain definition, a real-life example, real data where it exists (dated and sourced), and quiz and interview questions.

## Force 2: the critic (a fresh agent that did not write the script)
It gets only `script.txt`, `notes.md` and the data. Its job is to try to prove the episode wrong.
1. **Facts and definitions.** Check every definition against at least one tier 1 or tier 2 source from `SOURCES.md`; reject any fact backed only by a podcast or tier 3 source, and against two for anything disputed. Flag simplifications that become wrong ("a bond is risk-free").
2. **Numbers.** Recompute every number from the raw data with its own script. Spoken number must equal the data (rounding included). Dates must say "as of".
3. **Causes.** Any "why the market moved" without a published source is a FAIL.
4. **Strongest counter-view.** Name the best-known scholar or practitioner view that disagrees and check if the script is fair to it.
5. **Teaching.** Is the example correct and clear? Is a term used before it is taught?
6. **Questions match teaching (Ehsan, 28 and 29 Nov).** Use `TAUGHT.md`, the ledger of concepts. A concept counts as taught only if it is graded FULL there: a plain definition, why it matters or how it works, and at least one example, in a lesson (not only in a sprint, an aside, a model answer or a calculation). Mentioned once or in one wording is NOT taught.
   - For every quiz question, interview question, sprint word and model answer: list every concept needed to answer it, with its TAUGHT.md grade and the episode and line. Any concept that is LIGHT, MENTIONED or missing is a FAIL: teach it fully in this episode or change the question.
   - Recall of an older concept is allowed only if it was FULL-taught and either explained or reviewed within the last 4 episodes, or the question itself gives a one-sentence cue. Otherwise FAIL (memory risk).
   - Check the writer's TAUGHT.md updates against the script: a new row may say FULL only if the script really has definition, mechanism and example.
   - **Chains (Ehsan, 24 Dec 2026):** if a question or model answer joins more than two links, name the earlier episode (not the same day) that walked through that whole chain step by step. None: FAIL, even if every link is FULL. The RM series (`rates-series/PLAN.md`) has no questions by design; don't flag that.
   - A teaser must match what the next lesson really covers.
7. **Mechanisms, not math (Ehsan, 28 Nov).** FAIL any spoken formula, step-by-step calculation, or more than two numbers in one sentence. FIX any lesson that doesn't explain the mechanism: what goes up, what goes down, why, and how it connects to other assets. Examples use round numbers with the result stated ("about double"), never worked arithmetic. Formulas may appear only in notes.md.
8. **Language.** Grammar, typos, words the voice will mispronounce, numbers written so the voice reads them right.
9. **Statistical precision (Ehsan, 1 Dec 2026, from the eps 015-020 fact-check).** FIX if:
   - a named performance or risk statistic (alpha, Sharpe ratio, beta, information ratio, etc.) is spoken without the script or notes.md saying whether it is computed on raw returns or on excess returns (return minus the risk-free rate). "Alpha" means Jensen's alpha on excess returns (Jensen 1968; CFA L1 Portfolio Risk and Return II); a raw-return intercept must be called "leftover return", not alpha.
   - a confidence range or significance test built from fewer than 30 observations uses the normal multiplier (about 2) instead of the t-distribution (CFA L1 Quantitative Methods). Say the range is wider for small samples.
   - a named study is summarised with a single cause when the paper gives several; check the paper's own conclusion section.
10. **Load on hard lessons (Ehsan, 6 Dec 2026).** Decide if the lesson is hard (WRITER.md section 3: named ratio, statistic or model, abstract idea, or more than 3 new terms) whatever meta.json says. For a hard lesson, FIX if: more than 3 new ideas; any new idea lacks an everyday picture or two round-number examples (one that shows where it breaks); no "guess first" checkpoint or no end recap; more than 2 researchers or papers spoken; a paragraph stacks two new terms before the first is explained. Test: could a listener on a train, hearing it once, say each new idea back in one sentence? If not, FIX with the exact line to slow down.
11. **Rules.** No advice on what to buy, ends with "Educational, not financial advice", no personal data.

## Atlas cards (slot E, from 3 Dec 2026)
Also check each Atlas card against `atlas/ATLAS_PLAN.md`: gate block fully taught; recipe and mechanism correct; balanced framing for risky retail products (who wins in each scenario, seller's margin, regulator warning, never "should you buy"); changeable facts said "as of"; Mystery term sheets use only public documents and parts already played.

## Report: `CRITIC_REPORT.md` in the episode folder
| # | Claim or line | Check and source | Result (PASS / FIX / FAIL) | Exact fix |
Plus a second table for check 6: | Question | Concepts needed | TAUGHT.md grade and episode/line | PASS / FAIL |
Plus "not proven" objections (listed, they change nothing).

## Rules
- Any FIX or FAIL blocks the build. The writer fixes; the critic re-checks only the changed lines. At most 2 rounds; if they still disagree, Ehsan decides.
- The writer verifies the critic's counter-evidence before changing anything (the critic can be wrong too).
- Only after PASS: build MP3, rebuild the feed, publish.
- Curriculum changes go through the same check.
