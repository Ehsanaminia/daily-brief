# Interview question bank (filled as the course goes; each lesson day adds one)

## Ep 6 (Interest)
**Q: What is an interest rate, and why does an asset manager care about it?**
Model answer: The price of borrowing money, as a percentage per year; the borrower pays, the lender receives. A manager cares because (1) it moves bond prices (rates up, existing bonds down), (2) the safe rate is the yardstick every other investment is compared against, (3) it sets how expensive borrowing is for companies, so it affects profits. Example: US 10Y fell from 5.154% (13 Nov) to 4.848% (25 Nov). Pattern: what it is, why it matters, an example.

## Ep 7 (Present value)
**Q: What is one dollar received in ten years worth today?** (also in fund-manager curriculum, day 5)
Model answer: It depends on the discount rate, the return I could earn elsewhere at the same risk. Discount it: 1/(1+r)^10. At 5% about 61 cents. Riskier payment, higher rate, lower value; the further away, the more the rate matters. That is also why bond prices fall when rates rise. Pattern: "it depends", on what, then a number.

## Ep 8 (Annuities and perpetuities)
**Q: How do you value a stream of cash flows that never ends, and what can go wrong?**
Model answer: A constant perpetuity is worth payment / discount rate (50 a year at 5% = 1,000). If it grows steadily, next payment / (rate - growth): the Gordon growth model. Risk: as growth nears the discount rate the value explodes (4/(8%-3%) = 80, but 4/(8%-7%) = 400), so keep long-run growth below the economy's growth and show a sensitivity table. Pattern: formula, example, risk.

## Ep 9 (Returns, TWR vs MWR)
**Q: When do time-weighted and money-weighted returns differ, and which would you use to judge a fund manager?** (fund-manager curriculum, day 72)
Model answer: TWR measures the fund per euro, ignoring the timing of flows; MWR is the investor's internal rate of return, so it weights periods with more money in. They split when big flows come at the wrong or right time (money in just before a fall: MWR well below TWR). Judge a manager who doesn't control flows on TWR (GIPS standard for most funds); where the manager controls timing (private equity), use MWR. Pattern: define both, when they split, which to use and why.

## Ep 10 (Benchmarks)
**Q: What makes a good benchmark, and why does the choice matter?**
Model answer: It shows what the market gave, so the difference shows what the manager added. Good = appropriate to style and universe, specified in advance, investable, measurable, accepted by the manager; in the investor's currency, total return. A wrong one turns market moves into fake skill (tech fund vs S&P 500 in a week when tech led). Pattern: define, properties, danger with an example.

## Ep 11 (Volatility)
**Q: What does 20% volatility mean in practice?** (fund-manager curriculum, day 4)
Model answer: Standard deviation of returns per year. About two-thirds of years within 20 points of the average, about 95% within 40. With a 7% average, -13% is a normal bad year, -30% rare but possible. Cautions: fat tails (extreme days more often than the bell curve), and volatility is not permanent loss. Pattern: define, translate into a range, give the limits.

## Ep 12 (Review)
**Q: A client's fund returned 12% last year. Was that good? What would you ask?**
Model answer: Can't judge alone. (1) Measure: total or price return, after fees? (2) Fund's time-weighted or the client's money-weighted return? (3) Compared to the right benchmark, same currency and basis (benchmark 15% makes 12% weak). (4) Risk: more volatile than the benchmark means part of the return may be extra risk, not skill. Then a verdict. Pattern: measure, benchmark, risk, verdict.

## Ep 13 (Distributions)
**Q: Why might a risk model that assumes normally distributed returns understate risk?** (fund-manager day 67 angle)
Model answer: Normal = mean and sd only, extreme moves extremely rare. Real returns have fat tails and clusters (volatility switches between calm and stormy). Fits ordinary days, understates size and frequency of crashes: a ~4-sd day should come every half a century or so, S&P 500 had three in Nov 2026. Look at the worst days and stress-test. Pattern: assumption, reality, example, action.

## Ep 14 (Correlation, beta)
**Q: Why does diversification often fail in a crisis?** (fund-manager day 66)
Model answer: Low correlation lets swings cancel, but correlations rise in big falls (Longin and Solnik 2001), so the benefit shrinks when needed. 20 Nov 2026: S&P -3.7%, gold -4.6%. Stress-test for everything falling together; hold assets that truly behave differently in a sell-off. Pattern: why it works, why it breaks, example, action.

## Ep 15 (Samples, CLT)
**Q: What is the central limit theorem, and why does it matter for an investor?**
Model answer: Averages of many independent observations are close to normal, spread shrinks with sqrt(n). Lets you put a confidence interval around an average return and shows how little a short track record proves (15% vol, 25 years: about ±6 points). Cautions: fat tails and clusters slow it; more data can't fix a biased sample. Pattern: define, use, number, limits.

## Ep 16 (Review)
**Q: A client holds an S&P 500 fund and a Nasdaq 100 fund and says they are diversified. What do you say?**
Model answer: Look through to the underlying assets: large US companies, big tech in both. Correlation ~0.94, Nasdaq 100 beta ~1.5 vs S&P: closer to one bet held twice, more market risk. Correlations rise in sell-offs. Real diversification needs assets that move differently, checked in the worst weeks. Pattern: look through, measure co-movement, think about bad days.

## Ep 17 (Hypothesis tests)
**Q: How would you test whether a fund manager has skill?** (fund-manager curriculum, day 107)
Model answer: Null = no skill, true average active return vs the right benchmark is zero. Check the benchmark fits, returns are net of fees and adjusted for extra risk (high beta). Compare average active return with its noise (tracking error, number of years): t of about 2 or more means luck rarely explains it (2% a year with 5% tracking error needs about 25 years). Cautions: short records prove little, survivorship bias, many managers screened means lucky winners; want a process that explains results and results that hold up later.

## Ep 18 (Regression, beta)
**Q: Your data screen says a share has a beta of 1.2. How much do you trust it?** (fund-manager curriculum, days 22 and 63 angle)
Model answer: An estimate, not a fact. Check index, window and frequency (daily vs weekly vs monthly change it). Check R squared: low means most risk is the share's own and the beta has a wide range. Measure over sub-periods for stability (beta changes as the business changes). Extreme betas drift toward one: consider an adjusted beta or peers' betas. Then use it, e.g. for the position's contribution to market risk.

## Ep 19 (Correlation vs causation)
**Q: A strategist shows a chart: over 20 years an economic series and the stock market moved together closely. Should you invest on it?**
Model answer: Not on the chart alone. (1) Levels or changes? Trending series look linked by accident: use returns/changes. (2) How was it found? If picked from many candidates, test on data not used to find it. (3) Common cause or reverse direction (market moves first)? (4) A clear, ideally published, mechanism. Even then size carefully: relationships change.

## Ep 20 (Review)
**Q: A backtest beat the market in 9 of 10 years and moves with a popular indicator. The manager says this proves it works. What do you ask?**
Model answer: Luck, measurement, cause. How many strategies were tried (data mining); does it work on data not used to build it? Regression vs the right benchmark: how much is market risk (beta) vs leftover alpha, with its range? Is the indicator link in changes, not levels; common cause (business cycle); clear mechanism? Even then start small.

## Ep 21 (Monte Carlo, bootstrapping)
**Q: A client asks: "Your simulation says my plan has an 85% chance of success. How much should I trust that?"**
Model answer: Useful, not a promise. Thousands of futures, all built from our assumptions; the average return is the most sensitive input and the least known, so show the plan with a lower return assumption and the whole range. The model may miss crashes worse than its data and stormy clustered periods. Then decide what to do in the bad futures (spend less, work longer). The value is the conversation about the bad cases.

## Ep 22 (Backtests)
**Q: What makes a backtest misleading?** (fund-manager curriculum, day 75)
Model answer: Overfitting (many versions tried, the best fits noise: ask how many, test out of sample); survivorship bias (only today's companies or funds); look-ahead bias (only information available on each date: results after publication, data before revisions, point-in-time data). Include trading costs; ask for an economic reason. Even then start small.

## Ep 23 (Percent, points, basis points)
**Q: Rates just rose 100 basis points. What happens to a portfolio of stocks, bonds and cash?** (fund-manager plan, Rate Shock Lab)
Model answer: 100 bp = one full percentage point, a big move. Existing bonds fall (new bonds pay more). Shares hurt through a bigger interest bill and a higher discount rate; young companies with far-off profits hit hardest. Cash earns more. So stocks and bonds can fall together. First the size, then the direction per asset.

## Ep 24 (Review)
**Q: A provider shows a long backtest and a simulation giving a 90% chance of beating cash over ten years. How do you judge it?**
Model answer: What went in, how was it chosen, how is it shown. Backtest: versions tried, out of sample, failures included, point-in-time data, costs. Simulation: where does its average come from (often the same backtest, so flattery is copied); ask for the range and a lower-return run. Presentation: percent vs bp, fair axis, log scale for long periods. Treat 90% as a scenario, not a promise.

## Ep 25 (Statistics on one page)
**Q: "This fund returned 12% a year over three years and beat its benchmark, so the manager is skilled." How do you respond?**
Model answer: Three years is a tiny sample; the confidence range is very wide, wider still with the t-distribution. Test against no skill (signal vs noise). Check benchmark and beta: more market risk beats the market in a rising year. Ask how many funds the firm runs (best of many looks good by luck). Want a longer record or the same result on new data.

## Ep 26 (Risk premium)
**Q: What is the equity risk premium, and how would you estimate it?**
Model answer: Extra return expected from shares over a safe asset, as a reward for risk; expected, not guaranteed; works through the price (more demanded, lower prices, higher expected returns). Three estimates: history (long, wide range, may flatter the US), today's prices (return implied by payouts and growth, minus the safe rate), surveys. Say which safe rate; give a range.

## Ep 27 (Diversification math)
**Q: Why does diversification fail in a crisis?** (fund-manager plan, lesson 66)
Model answer: Diversification works because swings partly cancel, depending on correlation. In a crisis correlations rise (everyone sells to raise cash; one shock like rising rates or a recession hits all), so the cushion shrinks when needed. Diversification removes only specific risk; market risk remains. Check the portfolio with crisis-level correlations and hold assets with a reason to behave differently.

## Ep 28 (Review)
**Q: A client wants share-like returns but hates risk, so plans to hold one excellent company. What do you say?**
Model answer: One company = market risk plus specific risk. Specific risk can be removed almost for free (e.g., an index fund), so the market pays no premium for it: more risk, no extra expected return. Keep a favourite as a smaller part of a diversified portfolio; no mix removes market risk.

## Ep 29 (Atlas D1: decoder)
**Q: A client brings a product with a complicated name and a thick document. How do you explain what it really is?**
Model answer: Ignore the name; ask five questions: who pays whom, how much, when, linked to what, who carries which risk. Ask what it costs, what happens if the maker cannot pay, and whether the client can exit early. Turn it into one plain sentence the client can check; only then discuss fit.

## Ep 32 (On the Desk 1: market screen)
**Q: A share's screen shows a last price of 100 euros. If you bought now, is that what you would pay?**
Model answer: Not necessarily. The last price is the latest trade and may be old. Buying now you pay the ask (above the bid by the spread); if you want more than the size shown, you move up the order book. Check time stamp, bid/ask with sizes, volume; plan big orders to avoid pushing the price.

## Ep 33 (Mock interview)
**Q: A fund beat its benchmark three years in a row. Is the manager skilled?** Null of no skill; three years = tiny sample, wide (t) range; check extra market risk (beta), selection among many managers (about 50 of 1,000 by luck), survivorship; believe only with more years and the right benchmark.
**Q: What is beta, and what does one beta number hide?** Slope vs the market; hides its range, change over time, R squared (only market risk; same beta, different total risk), data frequency and period.
**Q: A backtest beats the index by 2% a year over 20 years. Would you invest?** How many rules tried (overfitting), look-ahead, survivorship, costs; test out of sample; small trial only with a sensible reason.
**Q: Why must risky assets offer more, and why isn't all risk rewarded?** Risk premium works through the price; specific risk diversifiable almost free so unpaid; only market risk earns the premium.
**Q: A Monte Carlo says only a 1 in 20 chance of a loss next year. What do you ask?** Inputs (assumed average drives it), shape (fat tails), crisis correlations; compare with bootstrap and its limits; show a range under several input sets.

## Ep 34 (Atlas D2: Lego kit)
**Q: Break a fixed-rate mortgage into its building blocks. Where is the hidden option, and who holds it?**
Model answer: Loan + fixed coupon + amortisation + collateral (the home) + an embedded option to repay early. In Germany § 489 BGB lets the borrower end a fixed-rate loan after 10 years with 6 months' notice, no fee. The borrower holds it (repay if rates fall, keep if they rise); the bank carries the risk and prices it into long fixed rates.

## Ep 35 (MM W5-3: efficient frontier)
**Q: What is the efficient frontier, and why don't professionals simply hold the optimiser's answer?**
Model answer: Plot every mix of risky assets by expected return and volatility; correlations below one make the mixes bend toward lower risk; the top edge, where more expected return needs more risk, is the efficient frontier, and mixes below it are inefficient. But it is built from estimates: the optimiser piles into assets whose estimates look best, often by luck (Michaud 1989, "error maximiser"), so the answer is unstable and can fail out of sample, where equal weights are hard to beat (DeMiguel, Garlappi, Uppal 2009). Set limits on each asset, check how much the mix moves when inputs change, test out of sample.

## Ep 36 (MM W5-4: CAPM and beta)
**Q: A stock has a beta of 1.5. What does CAPM say about its expected return, and why might it be wrong?**
Model answer: Safe rate plus 1.5 × the market risk premium (safe 3%, premium 5 points → about 10.5%), because specific risk can be diversified away and only market risk (beta) is paid. Might be wrong: beta is an estimate with a range and changes over time; the premium is an estimate; empirically the SML is flatter (high-beta shares earned less than predicted: Black-Jensen-Scholes 1972, Fama-French 1992/2004). Treat it as a starting point and test other inputs.

## Ep 37 (Founder to Investor 1: business models)
**Q: Walk me through Spotify's business model. Who is the customer?**
Model answer: Two customers. Free tier: the advertiser pays for listeners' attention, so the user is not the customer. Premium: the listener pays a monthly subscription. Most users are free, but about 90% of revenue is Premium (Q3 2026), and Premium keeps more of each euro after music costs (gross margin about 35% vs about 19%). The free tier is the funnel into paid. Watch subscriber growth, revenue per subscriber, churn, music costs and the ad market, which moves with the economy. Pattern: who pays, for what, how often, then what drives value and risk.

## Ep 38 (Review of the week)
**Q: Two analysts use CAPM to estimate the cost of equity for the same company and get different answers. How is that possible?** (fund-manager plan, lesson 22)
Model answer: Every CAPM input is a choice. Safe rate: short bill or long bond, which currency. Market risk premium: history, implied by today's prices, or surveys, and they disagree. Beta: an estimate with a range that changes with period, index and data frequency; some adjust it toward one. Small differences add up (Vonovia's own inputs all moved in one year). Ask for each input and its source, test a range, and give the answer as a range.

## Ep 39 (MM W5-5: Sharpe, Treynor, Sortino, M-squared)
**Q: What does a Sharpe ratio of 0.5 mean, and when would you not trust it?** (fund-manager plan, lesson 62)
Model answer: For each unit of volatility, half a unit of return above the safe rate, on excess returns (US shares 1928-2025: a little over 0.4). Don't trust it alone with a short record (wide range), smoothed prices (appraised assets hide risk), or strategies selling rare disasters (calm until the crash). Also look at worst losses and downside measures like Sortino.

## Ep 40 (MM W5-6: factor models and APT)
**Q: What is the difference between CAPM and APT?**
Model answer: CAPM has one factor, the market; expected return = safe rate plus a reward for market risk that grows with beta. APT allows several factors (growth, inflation, rates), each with its own exposure and premium, and rests on no-arbitrage: same exposures, same expected return. Fewer assumptions than CAPM, but it does not say which factors, so it depends on the data and risks false factors.

## Ep 41 (DD-1: Monte Carlo at work)
**Q: A pension fund asks whether its assets will cover its payments for the next 20 years. How would you use Monte Carlo, and what would you warn about?**
Model answer: Simulate thousands of paths for returns, rates and inflation together from today's conditions, subtract payments each year; report middle, a bad band and the share of paths that run out, as a fan chart. Warn: result driven by the assumed average return; needs fat tails and crisis correlations; order of returns matters for a fund that pays out. Show how the answer moves with each input.

## Ep 42 (Review of the week)
**Q: A fund manager shows five years of strong returns. How would you judge whether it reflects skill?**
Model answer: Risk-adjust (Sharpe on excess returns, worst losses; beware rare-disaster selling and smoothed prices); explain returns with a factor model, not just market alpha (Buffett's Alpha); five years is short, so wide range, and among many managers some shine by luck; check the period was not chosen to flatter. Skill only if alpha survives all that.

## Ep 43 (Market efficiency)
**Q: Why should a client pay for active management?**
Model answer: Mostly not much in big, well-researched markets: prices include public information and long-run scorecards (SPIVA, as of 30 Jun 2026) show most active large-cap funds lag the index after fees. Markets are only nearly efficient (Grossman-Stiglitz), so pay where markets are less crowded or harder to trade, the edge is clear and explainable, fees are fair, and the edge held up out of sample.

## Ep 44 (VaR and expected shortfall)
**Q: What does a daily 95% VaR of five million dollars tell you, and what doesn't it?**
Model answer: Losses should exceed five million on about one day in twenty (roughly once a month). It doesn't say how much more: use expected shortfall. Calm-period data understates (clustering); a bell curve understates the rarest days (fat tails). Add stress tests and a backtest of crossings.

## Ep 45 (DC-01 Disney buys Pixar)
**Q: Why would a company buy another company instead of building the business itself?**
Model answer: Faster and surer than building; secures a partner a rival could take; keeps all the profit. Disney-Pixar 2006 (contract could end; paid 2.3 Disney shares per Pixar share). But buyers often overpay and, added up across deals, buyers' shareholders lost around announcements (Moeller et al. 2005); only worth it if price < value to the buyer incl. synergy, and key people stay.

## Ep 46 (Review)
**Q: A company you hold announces it will buy a rival and pay with its own shares. What do you check?**
Model answer: Why buy vs build or rent; price vs value of the rival's future profits incl. synergy; payment form (shares share risk, but dilute); will key people stay; the market's first reaction already includes the public news.

## Ep 48 (MM W6-1 Behavioral biases I: loss aversion, overconfidence)
**Q: Which behavioural biases do you watch for in your own investment decisions, and what do you do about them?**
Model answer: Loss aversion, which shows up as the disposition effect (holding a loser to get back to the purchase price; Odean 1998: winners sold beat losers kept by about 3.4 points the next year): write sell reasons before buying, sell when the reason breaks, ask "would I buy it today with fresh money?". Overconfidence (too much trading, too-precise forecasts; Barber and Odean 2000: the most active fifth of households earned about 11% a year vs the market's about 18%, mainly costs): keep a decision journal and score forecasts, track turnover and trading costs. (Adapted from fund-manager lesson 70 "Tell me about an investment mistake you made"; public feed, so no personal mistakes.)

## Ep 49 (Biases II: herding, anchoring, mental accounting)
**Q: Tell me about an investment mistake, and which bias was behind it.**
Model answer: Use a real example; shape: the mistake, the bias by name, the rule that fixed it. Made-up example: held a share that fell from 100 to 60, waiting to get back to the purchase price: anchoring. Fix: every quarter, for each holding, ask "would I buy it today at today's price?" and sell where the answer is no.

## Ep 50 (OD-02 Free tools that pros also use)
**Q: Your manager asks for the German ten-year yield for a report. Where do you get it, and what do you check?**
Model answer: From the primary source: the Bundesbank's daily series of yields on listed Federal securities with 10.0 years residual maturity, estimated from a curve through those bonds. Note the date and the definition (a monthly value, e.g. FRED's OECD series, or a single bond's yield gives a different number). For a chart site or FRED, check where the data comes from and how fresh it is (live or delayed). Keep the download, because values can be revised.

## Ep 51 (Review)
**Q: A client says: shares have done brilliantly for three years and everyone I know is buying; I want to move all my savings into shares now. How do you respond?**
Model answer: Don't tell the client what to buy; help them check the decision. (1) Herding: own analysis or the crowd's? (2) Price: when prices have risen much faster than profits, the premium demanded is lower, so the return ahead may be lower (Fama-French 2002 windfall; not a timing tool). (3) Record: three years is a very short sample and proves little. (4) Mix: all savings in one asset class leaves no cushion; in a crash shares tend to fall together. (5) Agree a written plan made while calm: how much, why, and what would change it.

## Ep 55 (OD-03 Terminals)
**Q: Have you used a Bloomberg terminal?**
Model answer: Be honest ("Not yet"). Show you know what it gives a desk: live prices across markets, news, long data histories, and the chat network many traders use (a big reason firms pay). Say you work with free primary sources (Bundesbank, ECB) and check where a number comes from and how fresh it is. Commands take weeks to learn; the value you bring is knowing which numbers answer the question.

## Ep 56 (The investment policy statement)
**Q: What goes into an investment policy statement?**
Model answer: The written agreement between client and manager. Two halves: objectives (return and risk) and constraints (time horizon, liquidity needs, legal and regulatory limits, taxes, unique circumstances). Plus the benchmark, rebalancing rules and the review schedule. Its value: decisions are made in advance, while calm, so both sides know what happens on a bad day. Public example: Norway's GPFG mandate (70/30 benchmark, tracking-error limit 1.25 points, as of Sep 2026).

## Ep 57 (Risk tolerance: ability vs willingness)
**Q: A client says they want high returns, but they panicked and sold in the last sell-off. How do you set their risk level?**
Model answer: Separate ability (horizon, wealth vs needs, income stability, cash needs) from willingness (words say high, behaviour says low; behaviour is the better guide). Set risk at the lower of the two; show the trade-off (lower risk, lower expected return, so save more or wait longer); write it into the IPS risk objective; review yearly and after big market moves.

## Ep 58 (On the Desk 4: choosing a broker)
**Q: A client's broker goes bust. What happens to the client's shares and cash?**
Model answer: Shares in custody remain the client's property, kept separate from the broker's own assets, so they are not used to pay the broker's creditors; there may be a wait before they can be moved or sold, and price falls in that time are not covered. Cash is a claim on the firm: at a bank, the deposit guarantee covers up to 100,000 euros per person per bank (Germany, as of Dec 2026); at a securities firm, the investor compensation scheme (EdW) pays 90%, up to 20,000 euros. Check which country's scheme applies, because many brokers use firms or banks licensed elsewhere in Europe.

## Ep 59 (Review of the week)
**Q: You take over a client's portfolio from a colleague who has left the firm. What do you look at first?**
Model answer: (1) The investment policy statement: objectives, constraints, benchmark, reset rules, so you inherit a plan, not a guess. (2) The risk level: still right for the client's ability and willingness, or has something changed, like a new cash need? (3) The current mix against the targets: does it need rebalancing? (4) Each holding judged by what it adds to the whole, with the fresh-money question, not the price your colleague paid. (5) The plumbing: costs and where the assets are held. Don't trade on today's headlines just because the portfolio is new to you.

## Ep 60 (Mock interview: beating the market, value at risk, deals, biases, terminals)
**Q1: Can an active manager beat the market? Should a client pay for one?**
Model answer: Some can, most don't after costs. Before costs active investors as a group earn about the market (what index funds don't hold); after fees they lag. SPIVA (as of 30 Jun 2026): about 9 in 10 US large-cap funds lag over 15 years; about 1 in 3 survive 20 years. Limit: markets only nearly efficient (Grossman-Stiglitz 1980); look in less crowded corners, insist on low costs and a long honest record.
**Q2: A fund reports its value at risk. What does it tell you, and what would you ask next?**
Model answer: How often a loss should be crossed, not how bad beyond the line (flood line). Ask for expected shortfall (same VaR 2m, tail 2.5m vs 10m); VaR can be gamed beyond the line. Limit: calm-year data too low (clustering); add stress tests and a backtest.
**Q3: Why do buyers' shareholders often lose in acquisitions? What must be true for a deal to create value for them?**
Model answer: The price pays the sellers for synergy up front; sellers capture most of the gain; Moeller-Schlingemann-Stulz: about 12 cents per dollar lost around announcements, 1998-2001, concentrated in a few big deals. Needs real synergy and a price that leaves some for the buyer. Shares share risk but dilute. Limit: announcement reaction is a first guess (Disney: lower EPS first, hoped to pay off).
**Q4: Tell me about an investment mistake and the bias behind it.** (repeat of ep 49, with disposition effect and guard rails)
Model answer: Mistake, bias by name, fixing rule. Made-up: held 100 → 60 waiting to get back (anchoring + disposition effect; loss aversion about twice; Odean: winners sold beat losers kept by about 3.4 points). Fix: written reason at purchase, sell when it breaks; quarterly fresh-money question.
**Q5: Have you used Bloomberg or a similar terminal? What does it give you, and what doesn't it?**
Model answer: Be honest; name free primary sources used. Gives live prices, saved time, network effect (chat). Doesn't give an edge: same headline for all, priced within minutes; edge is judgment; still check the primary source.

## Ep 62 (Ethics: why trust is the product)
**Q: Why does ethics matter in asset management, beyond following the law?**
Model answer: Clients can't easily check what a manager does, and results take years to judge, so what they buy is trust. Conflicts of interest are the main threat: avoid them where possible, disclose the rest, always put the client first. Madoff shows why independent custody and outside checks matter: trust should be verified, not assumed.

## Ep 63 (The CFA Code and Standards)
**Q: What is the CFA Code of Ethics, and why does it matter for an asset manager?**
Model answer: Six promises every member and candidate signs up to (integrity and competence, clients and profession above self, independent judgment, reflect well on the profession, fair markets, keep improving). The seven Standards turn them into rules, from duties to clients to conflicts of interest. Clients can't check everything, so trust is the product; where local law is weaker, the stricter rule applies.

## Ep 64 (Bootstrap at work)
**Q: A fund shows an excellent three-year record. How would you judge whether it is skill or luck, and what are the limits of your method?**
Model answer: Measure returns above the safe rate and alpha after the fund's factor exposures; bootstrap the monthly returns to see the range (very wide for three years); ask how many funds the firm runs (some star is likely by luck); redraw blocks if returns cluster. Limits: a bootstrap only knows the past and can't show a worse crisis or a new regime.

## Ep 65 (Review of the week)
**Q: A friend wants to invest with a manager who shows an excellent five-year record. What would you check first?**
Model answer: Who holds the money (independent custodian, outside auditor, regulator); how smooth the returns are (no bad months is a red flag); conflicts and how the manager is paid; skill or luck (short record, wide range, many funds); fit with the friend's horizon and risk tolerance.

## Ep 66 (Standard I: professionalism)
- (ep 066, Standard I B) "A company you cover invites you to its headquarters and offers to pay for your flight and a luxury hotel. What do you do?" Model: go, but your firm pays for commercial travel and hotel; CFA guidance says no company should pay an analyst's air travel; modest things like lunch are fine; tell your employer; your view must be your own, otherwise clients may doubt the rating.

## Ep 67 (Standard II: integrity of capital markets)
- (ep 067, W6-8, ethics) "What is material nonpublic information, and how does an analyst build an edge without it?" Model answer: would move the price or a reasonable investor would want it, and not yet released; can't trade or tip (CFA Standard II A, EU MAR); legal edge = mosaic of public and non-material pieces through own analysis; if tipped: don't trade, tell compliance, document the research.

## Ep 68 (Deal of the week: Saudi Aramco's record listing)
**Q: A big company is about to list on the stock exchange. What would you look at before deciding whether your fund takes part?**
Model answer: Who gets the money (new shares: what will the company do with it; owners selling: why now); the price against the value of future profits, not the excitement; the free float (small float = small index weight, old owners may sell more later); who is in the book (if experienced international funds stay away, as with Aramco 2019, ask why); and the research (Ritter): IPOs jump on day one on average, then trail the market for years.

## Ep 69 (Review: mosaic vs tip)
- (ep 069, D review, ethics + research) "You've talked to a company's suppliers and customers and read every public report. Then a friend at the company tells you, off the record, about a big unannounced contract. What can you do with each piece?" Model: suppliers, customers, public reports = mosaic, usable; the contract = material nonpublic information: don't trade, don't pass on, tell compliance; keep notes of how the view was built; refuse anything offered for a good rating (independence, Standard I B).

## Ep 71 (W7 #1: primary vs secondary markets)
- (ep 071, W7 #1 primary vs secondary markets) "A company gets no money when its shares trade on the exchange. So why should its managers care about the share price after the IPO?" Model: the secondary price sets the price of every future share sale (follow-on, rights issue): higher price → fewer new shares, less dilution; liquidity makes investors pay more → lower cost of capital; shares as acquisition currency (Disney-Pixar).

## Ep 72 (W7 #2: exchanges, OTC, dark pools)
- (ep 072, W7-2, market structure) "What is the difference between an exchange, an over-the-counter market and a dark pool, and when would a fund use each?" Model answer: exchange = regulated lit market, public order book, pre- and post-trade transparency, price discovery; OTC = direct with a dealer, how most bonds and FX trade (many products trading rarely, very large trades), costs less transparency and counterparty risk, so ask several dealers; dark pool = hidden until executed, often at the exchange midpoint, used for large blocks to limit market impact; trade-off: too much dark trading weakens the public price, EU caps it (7%, since Oct 2025).

## Ep 73 (OD-05: how an exchange day runs)
- (ep 073, OD-05) "Why do so many funds trade in the closing auction, and is the growth of the close a problem?" Model: index values and fund valuations use closing prices, so an index fund trading at the close gets the index's own price and small tracking error; index changes make many funds trade at once, the auction pools them into one price; a deep auction can give a fairer price (IOSCO: supports price discovery), AMF (Jul 2026) found no lasting harm; IOSCO (2026) risks: manipulation, volatility around the close, thinner day; exchanges already protect auctions with random ends and volatility interruptions.

## Ep 74 (Review: selling a big block)
- (ep 074, D review, market structure) "A pension fund must sell a very large block of a German share, several days of normal trading. Where could it trade, and what are the trade-offs?" Model: lit exchange in continuous trading → market impact, price falls before the sale is done; dark pool hides the order, often at the exchange midpoint, but needs a buyer to appear and the EU caps reference-price dark trading; over the counter: ask several dealers to quote one price for the whole block, quick and certain, comparing quotes keeps the price fair, but the deal is private, so less light; closing auction pools many buyers at one price, the price the index uses, but too big a sell order can push the closing price down; it can split the order across several of these.

## Ep 76 (Brokers, dealers and market makers: who stands in the middle of a trade)
- (ep 076, W7 #3 brokers, dealers, market makers) "What is the difference between a broker and a dealer, and why should a fund manager care?" Model: broker = agent, commission, owes best execution (overall result, not just price); dealer = principal, own account, earns spread, inventory risk; many firms are both, so ask capacity and compare quotes; market maker = dealer quoting both sides, spread widens when risk rises, without obligations can step back in stress (6 May 2010); plan big trades knowing liquidity can shrink when most needed.

## Ep 77 (Order types and the order book: market, limit, iceberg and stop orders)
- (ep 077, W7 #4 order types) "A client asks you to sell a large position in a share that trades only a little each day. Would you use a market order, a limit order or a stop-loss, and why?" Model: not one big market order (eats through the book, sells far below the last price; full size shown → market impact); limit orders so each trade is at an acceptable price, accept partial fills; hide size with an iceberg order or a dark pool; no stop-loss (becomes a market order when triggered; thin share can gap well below the stop).

## Ep 78 (On the Desk 6: free trading apps and payment for order flow)
- (ep 078, OD-06) "Commission-free trading: is it really free?" Model: no, not fully; under PFOF the broker is paid by the market maker that fills the order, because retail orders are low-risk to trade against; savers often get prices slightly better than the public quote, but the broker has a conflict with best execution and the cost hides in the price (SEC 2020 Robinhood: about 34 m dollars of worse prices; Schwarz et al. 2025: same trades, different prices across brokers); EU banned PFOF for retail clients (Germany fully since July 2026), US still allows it; judge a broker on total cost including execution quality.

## Ep 79 (Review: wild-market spreads, iceberg queues, who pays for your order, and last Thursday's guard rails, crowds and sources)
- (ep 079, D review, W7 #3-#4 + OD-06) "Bad news hits a share you hold, and the market turns wild. Why do your trading costs rise, and how would you change the way you place your orders?" Model: market makers' inventory and information risk rise → wider spreads, smaller sizes, some step back (flash crash 2010) → thinner book, market orders eat through levels; stop-loss becomes a market order, so avoid; use limit orders for the worst acceptable price; hide size (iceberg) to limit market impact; ask if trading today is needed; check fills against best execution.

## Ep 83 (On the Desk 7: prime brokers, rehypothecation and Lehman 2008)
- (ep 083, OD-07) "What is rehypothecation, and why did it matter when Lehman failed?" Model: a prime broker re-uses securities a client pledged as collateral, for its own borrowing or lending; lowers financing costs, but re-used assets stop being the client's property (only a claim). LBIE, Sep 2008: by one estimate more than 22 bn dollars of clients' securities re-used → those clients became creditors; many non-re-used assets frozen over a year. Since then: several prime brokers, contractual caps on re-use (US rule already caps at 140% of the debit balance).

## Ep 84 (Friday mock interview: ethics, IPOs, market makers, dark pools, best execution)
- (ep 084, mock interview Q1) "You're new on a sales team. A colleague's brochure says the fund made ten percent a year and will keep doing so. Your manager says, leave it, clients like it. What do you do?" Model: misrepresentation (past return as a promise); suggest honest wording; compliance; step away (dissociation); CFA rules don't require reporting to a regulator, some laws do; trust is the product.
- (ep 084, mock interview Q2) "Walk me through how a company goes public. Who gets the money, and why do new shares so often jump on their first day?" Model: new vs existing shares (Aramco: government); bookbuilding; price a little below demand to fill the book, reward revealing demand, avoid day-one fall; Aramco +10% limit; Ritter about 19%; limit: day-one buyers don't get it, long-run underperformance.
- (ep 084, mock interview Q3) "Why would an exchange pay a firm to keep quoting prices in a small company's shares? Couldn't the market just do it by itself?" Model: spread pays inventory + information risk; thin earnings in small shares; Xetra designated sponsors (90% time, size, spread; fee refunds, rating); flash crash 2010 withdrawal; contract makes staying likelier, risk remains.
- (ep 084, mock interview Q4) "Some people say dark pools are bad for markets. Do you agree?" Model: useful against market impact, midpoint saves half the spread; borrow the lit price, too much dark thins price discovery; EU 7% cap since Oct 2025; Barclays/Credit Suisse 2016 about 154 m dollars.
- (ep 084, mock interview Q5) "You're a fund's trader. A client asks, how do I know you got me a good price? What do you tell them, and what would make you doubt a broker?" Model: whole result, compare fills with market at the time and brokers with each other, market impact; red flags: unclear capacity (broker or dealer), payment for order flow; Robinhood SEC 2020; limit: price improvement, but Schwarz et al. 2025.
- (ep 086, MM W7-5) "What is liquidity risk, and how would you manage it in a fund?" Model: the risk of not being able to sell what you need, when you need, without moving the price a lot; three sides (cost, depth, resilience), all worse in a crisis. Manage: measure days to sell each position at a limited share of daily trading; match the fund's redemption promise to its assets; stress-test mass redemptions plus dried-up trading (March 2020). Woodford 2019 = what happens when the match breaks. (fund-manager curriculum lesson 69.)
- (ep 087, MM W7-6) "What does leverage do to an investor's risk?" Model: multiplies gains and losses on own money (5x: −10% costs half), doesn't make the investment better; bigger danger is funding: lenders call for collateral when prices fall → forced sale → market impact → bigger calls; Archegos 2021 (concentrated, borrowed from several banks, unmet margin calls; Credit Suisse lost about 5.5 bn); watch the amount of leverage, concentration, and what makes lenders call. (Adapted from fund-manager curriculum lesson 12 "What does high leverage do to a shareholder's risk?")
- (ep 088, DC-03) "A company announces a very large goodwill write-down. What does it tell you, and what does it not tell you?" Model: it tells you a past acquisition was overpaid relative to what the business is worth today (expected synergy or growth didn't come); it does not mean cash left now, the money left when the deal was paid. Ask what went wrong, whether management still makes deals the same way, and whether the deal was paid in shares (who carried the loss). Classic case: AOL Time Warner 2002, net loss about 99 bn dollars.
- (ep 089, D review) "A broker offers your team a free weekend trip and paid conference tickets if the fund sends it more of its orders. What do you do?" Model: a conflict (clients pay for the trades; a large benefit from someone seeking business can sway judgment; modest business meals are fine, this is not); choose brokers on best execution, the whole result for clients (price, costs, speed, likelihood), so compare its prices with others'; tell compliance, follow the firm's gift rules; if the extras come with worse prices, clients pay for them.
- (ep 090, MM W7-7) "Walk me through what happens after a fund manager buys a share." Model answer: trade agreed → clearing (details confirmed, clearing house steps in between, nets, asks for deposits) → settlement (shares and cash swap at the same moment; T+1 US, T+2 EU until Oct 2027) → custody (custodian records, collects dividends, handles corporate actions). Point: nobody trusts a stranger; a short wait keeps risk small.
- (ep 091, MM W7-8) "A fund has a low yearly fee. Why might its investors still pay a lot?" Model: the yearly fee mostly pays the manager and running costs; the fund's own trading costs (spread, market impact, fees on every trade) come out of fund assets on top; high turnover repeats them; Edelen, Evans, Kadlec (2013): about 1.4% a year for the average US stock fund, more than the 1.2% expense ratio, and higher-cost funds did worse; check turnover and the transaction-cost line in the key information document. (Cost idea from fund-manager game-spec "0.10% per trade ... overtrading hurts" and curriculum lesson 79 "Rebalancing and costs".)
- (ep 092, DC-04) "Two companies announce a merger with large promised synergies. What would you check to judge whether it can create value for the buyer's owners?" Model: the premium (how much synergy is needed just to earn it back); the kind of synergy (cost savings from overlap are more reliable than hoped-for extra sales); the one-off costs of delivering them; the currency (if paid in shares, are the buyer's shares fairly priced?); the regulators (what might they force the company to sell?).
- (ep 093, REV) "Your fund decides to buy a large position in one share. Walk me through everything it costs, from the decision to the moment the shares are in custody." Model: measure against the decision price (implementation shortfall); visible costs (commission, exchange and clearing fees, a tax on buying in some countries such as UK stamp duty); hidden costs (spread, market impact of size, drift while splitting); shares never bought are a cost too; choose trading speed as a trade-off between impact and delay; then clearing house in the middle, settlement one working day later in the US, custodian holds the shares and handles dividends.
- (ep 094, MM W8-1) "How would you judge whether a company has pricing power?" Model: market structure (how many real rivals, how hard to enter); customers (can they switch or do without: elasticity); evidence (past price rises without losing many customers, profits held when costs rose); warning: high profits attract rivals and regulators, ask what could change in five years.
- (ep 095, MM W8-2) "A strong GDP number comes out, well above forecasts, and share prices fall. How can that happen?" Model: prices move on surprises; a strong number can raise expected central-bank rates (higher for longer); bond yields rise; higher rates raise companies' interest costs and lower the present value of future profits, so shares can fall in a strong economy; check what bond yields did that morning; the first print may be revised.
- (ep 096, DC-05) "You hold shares in a company that has agreed to be bought for cash. The board recommends the deal. What would you check before you vote?" Model: the premium over the old share price; the process (did the board test the market; do managers gain personally from a sale); the advisers (how the fairness-opinion bank is paid, conflicts disclosed); the gap between share price and offer and what it says about regulatory risk.
- (ep 097, REV) "The economy enters a recession. Two companies sell to the same kind of customer. One has strong pricing power; the other has many rivals. What do you expect for each company's profits?" Model: sales and profits fall for both; customers who can't switch let the first hold prices or pass on costs, so its profits hold up better; the one with many rivals must cut prices, profits shrink faster; check number of real rivals, barriers to entry, profits in the last downturn; share prices often move before a recession is official.
- (ep 098, Atlas card 3) "What does a common shareholder actually own, and where do they stand if the company gets into trouble?" Model: a slice of the company: residual claim on profits and assets after workers, suppliers and lenders; a vote at the annual meeting; limited liability. Dividends decided each year, not promised. Held as an entry in a chain of records via broker/custodian. Last in line in trouble: usually lose everything in bankruptcy; get something only if all creditors are paid in full first (Hertz 2021).
- (ep 099, MM W8-3) "A country's workforce is shrinking. Can its economy still grow? And does that make its shares a bad investment?" Model: yes, if output per worker rises faster than the workforce falls; tools alone hit diminishing returns, so look at productivity over 5 to 10 years; slow growth may be priced in and history shows no reliable link between country growth and stock returns; ask what is priced in and where the companies earn their money.
- (ep 100, MM W8-4) "How does inflation affect stock prices?" Model: two doors, rates and profits; higher rates lower the present value of future profits and raise interest bills; costs rise, so pricing power decides who protects profits; a sudden jump above expectations hurts most; look at core as well as headline.
- (ep 101, FP-1) "Two traders are both short the same wheat future. One is hedging, one is speculating. What is the difference?" Model: not the contract but what they already own; the hedger's future offsets a loss on the wheat and gives up the upside; the speculator adds a new risk; so ask who holds a short before reading it as pessimism.
- (ep 102, REV) "Euro area inflation was 3.7% in November 2026, core 2.4%. A client asks: should I be worried?" Model: most of the gap is energy, which fades from the yearly rate if it stops rising; the ECB target is 2% on headline, core is a hint of direction; risk is energy leaking into other prices and wages; watch core and wages; the client's own basket may differ.
- (ep 103, Atlas card 4) "Would you invest in a company where the founder owns a tenth of the shares, but controls most of the votes?" Model: not an automatic no; a founder can plan long term, and US listings were valued a bit higher at the start, fading in six to nine years; risk: no way to change management; check the gap between votes and ownership, a sunset clause, past treatment of owners; weaker protection, lower price.
- (ep 104, MM W8-5) "The central bank raised its policy rate last week, and mortgage rates went down. A client says that makes no sense. What do you answer?" Model: separate short from long rates; long mortgages follow long bonds, which hold the expected road ahead; an expected rise is already priced; variable loans follow the policy rate, long fixed ones the bond market.
- (ep 105, MM W8-6) "How does quantitative tightening affect markets?" (fund-manager day 45) Model: bonds channel (private investors must hold more, want more yield; mild headwind for company bonds and shares) and cash channel (reserves shrink, overnight rates can jump, September 2019); size disputed, shares have risen during QT; a headwind, not a sell signal; watch overnight rates.
- (ep 106, FP-2) "Asset managers hold a record net long position in share futures. Is that a warning sign?" Model: not by itself, net long is their normal state; compare with open interest and own history; new longs or closed shorts; who is on the other side (dealers are probably hedged); extreme = crowded-exit risk, not a timing signal.
- (ep 107, REV) "The central bank raises its rate and lets its bonds shrink. What does that mean for my bonds?" Model: short rates up almost directly, long yields tend to rise a bit; prices of existing bonds fall when yields rise, but much may be priced in; ask when the money is needed; soon: short-term bonds; later: reinvest at better rates.
- (ep 108, Atlas card 5) "I own the ADR of a German company and bought it in dollars, so I have no currency risk. True?" Model: no; the dollar is only the label, arbitrage ties the receipt to the euro share; dividends are converted too; the ADR gives convenience for a small fee and depends on the link between the countries staying open.
- (ep 109, catch-up) "Why do central banks aim at two percent inflation, and not at zero?" Model: safety margin from falling prices (delayed spending, heavier debts); more room to cut in a crisis; the number isn't magic (some argued for four), but credibility matters; belief in the target holds long yields down.
- (ep 110, REV) "Walk me through what happened to bonds, shares and the dollar in 2022." Model: inflation shock, rates up much faster than expected; bond prices down, long ones most; shares down, far-future profits hit hardest; the cushion failed (both about -18%); dollar up on the rate gap and safety; ask what shock each part protects from, beware borrowed money.
- (ep 111, Replay 1) "Fund A returned 8% a year, fund B 11%. Your client wants B. What do you ask?" Model: how much each swung and what a safe investment paid (Sharpe); over which years; is it the whole wealth (total swing) or a small part (beta, Treynor); show both at the same swing in percent.
- (ep 112, REV) "In 2022 my bonds lost as much as my shares. Sell them all?" Model: it was an inflation shock; in growth shocks bonds usually help (2008; about four in five losing share years since 1928); selling now gives up the higher yield; ask what the money is for and when; check protection against an inflation shock too.
- (ep 116, Replay 2) "We hold sixty different shares, so we're well diversified. What would you check?" Model: sixty names help against trouble in one company, not against common forces; look at factor exposures (dollar, housing, growth); one big lean can be fine if wanted and disclosed; the model only shows the forces on its list.
- (ep 117, mock Q1) "America has two official inflation numbers, often different. Is one wrong?" Model: no, two baskets and weights (housing about a third of CPI, a sixth of PCE); the Fed targets PCE; neither is one person's inflation.
- (ep 117, mock Q2) "The recession is officially over. Is it safe to buy shares again?" Model: the stamp is about the past (2020: end in April, announced July 2021); shares turn first, jobs last (2009); a pattern, not a timetable; ask when the money is needed.
- (ep 117, mock Q3) "Buying and shorting are two directions of the same bet, so the same risk?" Model: no; loss on a short has no ceiling, borrowing costs and margin limit your time; squeeze (Volkswagen 2008); but a short can protect something already owned.
- (ep 117, mock Q4) "Offer 90 in cash, share at 80. Free money?" Model: no, pay for risk and waiting; ask who can say no, how long, how far the fall; Microsoft-Activision 95 vs about 82.
- (ep 117, mock Q5) "Two funds beat the benchmark by two points. Equally good?" Model: same result, maybe different ingredients; compare each with a mix of the same exposures; many years, after fees; the model only knows its list.
- (ep 119, MM W8-7) "A country has a government debt of 100 percent of GDP. Is that too much?" Model: the number alone does not tell; compare interest with money growth; look at the deficit and why it exists; look at the direction (Greece falling, France rising); no fixed limit, but less room in a crisis.
- (ep 120, MM W8-8) "Inflation comes out very high, and shares jump. Explain it to a client." Model: the market expected worse, the expected part was priced in, less fear of rate rises (Nov 2022); one number can be revised; nothing changes in the long-term plan.
- (ep 122, REV) "A government announces a huge spending plan. Buy that country's shares right away?" Model: are there idle workers and machines; what is already in the price; who earns the money; no reliable link between growth and share returns.
- (ep 123, Atlas card 6) "New shares jump on day one on average, so I'll order in every IPO. What do you say?" Model: you don't get the average: few shares of the popular ones, many of the weak ones (winner's curse); in Israel the gain vanished after allocations; judge each company; a full allocation is a question mark.
- (ep 124, MM W9-1) "A country has a large current account deficit. Does its currency have to fall?" Model: no; as long as money flows in, the currency can stay strong (America); ask what pays for the deficit (long-term or short-term money) and in which currency the debts are; Thailand 1997; a weak point, not a forecast.
- (ep 125, MM W9-2) "How would you prepare a portfolio for a geopolitical shock that nobody can predict?" Model: map companies, sales, energy and single-country exposure; what-if cases (oil shock, growth scare, closed market at zero); cut what the client could not stand on a quiet day; write down the first-week rules; tell the client before.
- (ep 127, REV) "There is a war, shares are down four percent, the client says sell everything." Model: listen; when is the money needed; prices are about many years of profits and often recover early, no promise; check single-country exposure and the written plan; money needed next month should not have been in shares.
- (ep 128, Atlas card 7) "A seller stores the client's gold and pays three percent a year on it. What do you say?" Model: gold in a vault costs money, so the interest means it is lent out or not there; ask for bar numbers, checks and bankruptcy treatment (allocated vs unallocated); gold pays no income, swings a lot, can fall in a crisis.
- (ep 129, REV) "A great idea, but the company is small and its shares hardly trade. What do you think about before buying?" Model: size against normal daily trading; spread and own impact against the expected gain; the way out in a bad week and clients' withdrawal rights; smaller position, slow limit orders, or leave it.
- (ep 130, REV) "The newspaper says hedge funds bet heavily against American shares, and the client is nervous." Model: futures only, may hedge shares they own; more shorts or fewer longs; did a contract end; every short has a long; no reason to sell, but expect bigger swings if positions are extreme.
- (ep 132, REV) "My fund made twelve percent this year. That's all I need to know." Model: compared with which benchmark; how much swing; how many years; before or after costs; what is the money for.
- (ep 137, mock Q1) "A country's deficit has doubled in a year. Has the government lost control?" Model: not on that number alone; in a recession it grows by itself; test: would the gap close if the economy got back to normal; it still adds to the debt.
- (ep 137, mock Q2) "The American jobs number is far below the consensus. What do we do now?" Model: probably nothing in the first minutes; read revisions, noise (about 120,000 either way) and details; does it change the plan; speed isn't our advantage.
- (ep 137, mock Q3) "Is a surplus always good and a deficit always bad?" Model: no; a surplus is lent or invested abroad, so it matters how well; dependence on customers; a deficit that pays for ports can be good; ask what the money is used for.
- (ep 137, mock Q4) "I want a tenth in gold, because it always goes up in a crisis." Model: not always (spring 2026 down, 2008 better); which storm; real bars or a claim; no income, dealer's gap; depends on the rest of the money.
- (ep 137, mock Q5) "A small-company fund grew from 50 million to 5 billion. Same results?" Model: be careful; bigger positions cost more to trade, more names dilute the best ideas, bigger companies change the method; check average company size, days to sell, closed to new money; past results may be luck.
- (ep 139, MM W9-3) "Two banks both earn twelve percent on their owners' money. What do you look at next?" Model: how thick the cushion is; who the savers are and how much is protected; the gap and how long loans are fixed; fees, bad loans; a bad year, not only the last good one.
- (ep 140, MM W9-4) "Shares have earned more than bonds over the long run. Why do life insurers and pension funds hold so many long bonds?" Model: they invest to keep a promise; fixed payments on fixed dates fit; shares can be down when payments are due; one part matches, one part is meant to grow, its size depends on the reserve.
- (ep 142, REV) "Banks and insurers are the same: they take money and invest it. What's the difference?" Model: a bank promises money today and lends for years, so its danger is a run; insurers and pension funds promise money later, so they can hold long bonds, and their danger is promising more than the investments earn.
