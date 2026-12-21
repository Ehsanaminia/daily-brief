"""The Paper: order of landmark papers on Fridays, each after its lesson block (gate). Run from the repo root: python3 papers/build_schedule.py papers/SCHEDULE.csv"""
import csv, datetime as dt, re, sys
first={}
for r in csv.DictReader(open('SCHEDULE.csv')):
    m=re.match(r'(W\d+(?:-\d+)?[a-z]?) #',r['lesson'])
    if m and m.group(1) not in first: first[m.group(1)]=dt.date.fromisoformat(r['date'])
DRIFT=6; BLOCK=7  # course drift ~6 days (STATUS.md, 20 Dec); a block takes about a week
P=[  # (gate block, authors and year, exact title, the question in plain words, journal, copy to read)
('W5','Markowitz 1952','Portfolio Selection','Why spread your money, and how to choose the mix?','Journal of Finance 7(1)','journal; many university copies'),
('W5','Sharpe 1964','Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk','Which risk does the market pay you for?','Journal of Finance 19(3)','journal; university copies'),
('W6','Kahneman and Tversky 1979','Prospect Theory: An Analysis of Decision under Risk','Why does losing 100 hurt more than winning 100 pleases?','Econometrica 47(2)','university copies'),
('W14','Diamond and Dybvig 1983','Bank Runs, Deposit Insurance, and Liquidity','Why can a healthy bank still collapse overnight?','Journal of Political Economy 91(3)','Minneapolis Fed Quarterly Review reprint (2000)'),
('W5','Fama 1970','Efficient Capital Markets: A Review of Theory and Empirical Work','Do prices already know everything?','Journal of Finance 25(2)','journal; university copies'),
('W8','Kydland and Prescott 1977','Rules Rather than Discretion: The Inconsistency of Optimal Plans','Why do central banks need independence and credibility?','Journal of Political Economy 85(3)','Minneapolis Fed / university copies'),
('W8','Taylor 1993','Discretion versus Policy Rules in Practice','Can a simple rule describe what central banks do?','Carnegie-Rochester Conference Series on Public Policy 39','Stanford author page'),
('W6','Barber and Odean 2000','Trading Is Hazardous to Your Wealth: The Common Stock Investment Performance of Individual Investors','Do people who trade more earn more?','Journal of Finance 55(2)','author page (UC Berkeley)'),
('W25','Harvey, Liu and Zhu 2016','... and the Cross-Section of Expected Returns','How many "discoveries" in finance are luck?','Review of Financial Studies 29(1)','NBER w20592'),
('W8','Friedman 1968','The Role of Monetary Policy','What can a central bank do, and what can it not?','American Economic Review 58(1)','university copies'),
('W11','Sloan 1996','Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?','Is profit backed by cash worth more than profit on paper?','The Accounting Review 71(3)','check: only third-party workshop copies; label if not read in full'),
('W12','Modigliani and Miller 1958','The Cost of Capital, Corporation Finance and the Theory of Investment','Does it matter how a company is financed?','American Economic Review 48(3)','university copies'),
('W11','Piotroski 2000','Value Investing: The Use of Historical Financial Statement Information to Separate Winners from Losers','Can nine simple accounting checks separate cheap winners from cheap losers?','Journal of Accounting Research 38 (Supplement)','SSRN / Chicago working paper'),
('W12','Jensen and Meckling 1976','Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure','What happens when managers spend other people\'s money?','Journal of Financial Economics 3(4)','SSRN'),
('W17','Campbell and Shiller 1991','Yield Spreads and Interest Rate Movements: A Bird\'s Eye View','What does the slope of the yield curve tell us?','Review of Economic Studies 58(3)','NBER'),
('W17','Litterman and Scheinkman 1991','Common Factors Affecting Bond Returns','Why do three moves explain most bond-curve changes (in their US Treasury sample)?','Journal of Fixed Income 1(1)','no free copy found: read Bliss 1997 (Atlanta Fed Economic Review), labelled'),
('W18','Altman 1968','Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy','Can a few ratios warn of bankruptcy?','Journal of Finance 23(4)','university copies'),
('W20','Gorton and Metrick 2012','Securitized Banking and the Run on Repo','How did 2008 become a bank run nobody saw?','Journal of Financial Economics 104(3)','NBER w15223'),
('W24','Shiller 1981','Do Stock Prices Move Too Much to be Justified by Subsequent Changes in Dividends?','Are prices far more volatile than the dividends behind them?','American Economic Review 71(3)','NBER w0456'),
('W25','Mehra and Prescott 1985','The Equity Premium: A Puzzle','Why have shares paid much more than safe bills, more than theory can explain?','Journal of Monetary Economics 15(2)','Minneapolis Fed'),
('W25','Fama and French 1992 and 1993','The Cross-Section of Expected Stock Returns (1992); Common Risk Factors in the Returns on Stocks and Bonds (1993)','Is beta enough, or do size and value matter?','Journal of Finance 47(2); Journal of Financial Economics 33(1)','university copies'),
('W25','Jegadeesh and Titman 1993','Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency','Do recent winners keep winning?','Journal of Finance 48(1)','university copies'),
('W24','Campbell and Shiller 1998','Valuation Ratios and the Long-Run Stock Market Outlook','Do high valuations mean low future returns? (data check: the 1998 forecast vs what followed, not the CAPE chart The Shelf uses)','Journal of Portfolio Management 24(2)','Yale/Harvard author pages'),
('W25','Asness, Moskowitz and Pedersen 2013','Value and Momentum Everywhere','Do value and momentum work in every market?','Journal of Finance 68(3)','NBER / AQR'),
('W25','Berg, Kölbel and Rigobon 2022','Aggregate Confusion: The Divergence of ESG Ratings','Why do ESG ratings of the same company disagree so much?','Review of Finance 26(6)','SSRN / journal open access'),
('W26','Carhart 1997 (with Jensen 1968 and Sharpe 1991 as the world before)','On Persistence in Mutual Fund Performance','Do winning funds keep winning, and why must the average active dollar trail the index?','Journal of Finance 52(1)','university copies; Jensen 1968 on SSRN; Sharpe 1991 on Stanford author page'),
('W26','Grinold 1989','The Fundamental Law of Active Management','Is skill or the number of bets what matters?','Journal of Portfolio Management 15(3)','no free copy found: read Clarke, de Silva and Thorley 2002 (FAJ) if free, else label'),
('W26','Grossman and Stiglitz 1980','On the Impossibility of Informationally Efficient Markets','If markets are efficient, who pays for the research?','American Economic Review 70(3)','university copies'),
('W26','Frazzini and Pedersen 2014','Betting Against Beta','Why have low-risk shares done better than CAPM says?','Journal of Financial Economics 111(1)','NBER w16601'),
('W27-28','Geltner 1991','Smoothing in Appraisal-Based Returns','Why do property funds look calmer than they really are?','Journal of Real Estate Finance and Economics 4(3)','check free copy; else label'),
('W29-30','Gorton and Rouwenhorst 2006','Facts and Fantasies about Commodity Futures','Do commodity futures belong in a portfolio?','Financial Analysts Journal 62(2)','NBER w10595'),
('W29-30','Erb and Harvey 2013','The Golden Dilemma','Is gold a hedge against inflation?','Financial Analysts Journal 69(4)','NBER w18706'),
('W31-32','Meese and Rogoff 1983','Empirical Exchange Rate Models of the Seventies: Do They Fit Out of Sample?','Can anyone forecast exchange rates?','Journal of International Economics 14(1-2)','university copies'),
('W31-32','Brunnermeier, Nagel and Pedersen 2008','Carry Trades and Currency Crashes','Why does the carry trade go up by the stairs and down by the lift?','NBER Macroeconomics Annual 23','NBER w14473'),
('W33','Black and Scholes 1973','The Pricing of Options and Corporate Liabilities','How do you price an option without guessing the future?','Journal of Political Economy 81(3)','university copies'),
('W33','Merton 1974','On the Pricing of Corporate Debt: The Risk Structure of Interest Rates','Why is a company\'s debt like selling an option?','Journal of Finance 29(2)','university copies'),
('W34','Engle 1982 and Bollerslev 1986','Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation (1982); Generalized Autoregressive Conditional Heteroskedasticity (1986)','Why do calm and stormy markets come in clusters?','Econometrica 50(4); Journal of Econometrics 31(3)','university copies'),
('W34','Carr and Wu 2009','Variance Risk Premiums','Why do option buyers pay more for protection than volatility later turns out to be? (with how today\'s VIX is built)','Review of Financial Studies 22(3)','author pages'),
('W36','Nakamoto 2008','Bitcoin: A Peer-to-Peer Electronic Cash System','How can strangers agree on who owns what, without a bank?','white paper (bitcoin.org); author anonymous','bitcoin.org'),
('W37-38','Kaplan and Schoar 2005','Private Equity Performance: Returns, Persistence, and Capital Flows','Does private equity beat the stock market?','Journal of Finance 60(4)','NBER w9807'),
('W39','Shleifer and Vishny 1997','The Limits of Arbitrage','Why can mispricing last when smart money sees it?','Journal of Finance 52(1)','NBER w5167'),
('W39','Fung and Hsieh 2001','The Risk in Hedge Fund Strategies: Theory and Evidence from Trend Followers','What are trend followers really selling?','Review of Financial Studies 14(2)','author pages (Duke)'),
('W40','Rey 2013','Dilemma not Trilemma: The Global Financial Cycle and Monetary Policy Independence','Can any country escape the Fed and the global money cycle?','Jackson Hole Economic Policy Symposium 2013 (Kansas City Fed)','Kansas City Fed; NBER w21162'),
('W41','Schularick and Taylor 2012','Credit Booms Gone Bust: Monetary Policy, Leverage Cycles, and Financial Crises, 1870-2008','Do credit booms predict financial crises?','American Economic Review 102(2)','NBER w15512'),
('W44','Froot, Scharfstein and Stein 1993','Risk Management: Coordinating Corporate Investment and Financing Policies','Why should a company hedge at all?','Journal of Finance 48(5)','NBER w4084'),
('W44','Froot 2001','The Market for Catastrophe Risk: A Clinical Examination','Why is hurricane and earthquake insurance so expensive?','Journal of Financial Economics 60(2-3)','NBER w8110'),
('W46','Artzner, Delbaen, Eber and Heath 1999','Coherent Measures of Risk','What should a good risk number do, and when does VaR fail the test?','Mathematical Finance 9(3)','ETH Zurich author pages'),
('W47','Li 2000','On Default Correlation: A Copula Function Approach','How did one formula price default risk, and what went wrong in 2008?','Journal of Fixed Income 9(4)','RiskMetrics working paper 99-07'),
('W49','Brunnermeier and Pedersen 2009','Market Liquidity and Funding Liquidity','Why does liquidity vanish exactly when you need it?','Review of Financial Studies 22(6)','NBER w12939'),
('W52','Black and Litterman 1992','Global Portfolio Optimization','How do you add your views without wrecking the portfolio?','Financial Analysts Journal 48(5)','no free copy found: read He and Litterman 1999 (SSRN), labelled'),
('W53','Almgren and Chriss 2000','Optimal Execution of Portfolio Transactions','Trade fast and pay costs, or slow and take risk?','Journal of Risk 3(2)','author pages'),
('W54','Brinson, Hood and Beebower 1986, with Ibbotson and Kaplan 2000','Determinants of Portfolio Performance; Does Asset Allocation Policy Explain 40, 90, or 100 Percent of Performance?','How much of a fund\'s ups and downs come from its asset mix, and why the famous "90%" is often misread?','Financial Analysts Journal 42(4); 56(1)','no free BHB copy: read Ibbotson-Kaplan (free) and cite BHB through it, labelled'),
]
def gate(b): return first[b]+dt.timedelta(DRIFT+(14 if '-' in b else BLOCK))
d=dt.date(2027,1,8); rest=list(P); out=csv.writer(open(sys.argv[1],'w',newline=''))
out.writerow(['no','date','paper','title','question','after_block','block_start_nominal','journal','copy_to_read'])
i=0
while rest:
    j=next((j for j,p in enumerate(rest) if gate(p[0])<=d),None)
    if j is not None:
        p=rest.pop(j); i+=1
        out.writerow([f'R{i:03d}',d.isoformat(),p[1],p[2],p[3],p[0],first[p[0]].isoformat(),p[4],p[5]])
    d+=dt.timedelta(7)
print(i,'papers, last',d-dt.timedelta(7))
