"""Place Instrument Atlas cards on weekday slot E, respecting main-course gates.
Gate = main-course block that must be finished; a card may play from the day after that block's last lesson.
Fridays from the opening of W21's successor become 'Mystery term sheet' (decoder practice).
Usage (repo root): python3 atlas/atlas_schedule.py SCHEDULE.csv > atlas/ATLAS_SCHEDULE.csv
"""
import csv, sys, datetime as dt

CARDS = """
00 Decoder|D1 How to decode any product: the five questions|W2
00 Decoder|D2 The Lego kit: claims, coupons, options, swaps, wrappers|W2
06 Equity|Common shares: what you really own|W7
06 Equity|Dual-class shares and voting rights|W7
06 Equity|ADRs and GDRs: owning a foreign share at home|W7
06 Equity|[plumbing] IPO allocations: who gets the shares|W7
12 Commodities|Physical gold and silver: bars, coins, vaults|W7
01 Cash|Current and savings deposits, deposit insurance|W8
01 Cash|Term deposits and sweep accounts|W8
02 Government|Savings bonds|W8
07 Funds|Fund legal forms: SICAV, ICAV, OEIC, unit trust, FCP|W9
07 Funds|Mutual funds: UCITS and the 40 Act|W9
07 Funds|ETFs: creation, redemption, physical replication; active ETFs|W9
07 Funds|Index funds vs active funds|W9
07 Funds|Closed-end funds and investment trusts: the discount|W9
07 Funds|Hedge funds as a wrapper (strategies are in W39)|W9
07 Funds|Funds of funds|W9
07 Funds|[plumbing] Separately managed accounts and model portfolios|W9
07 Funds|Target-date funds|W9
07 Funds|[plumbing] Robo-advisor portfolios|W9
07 Funds|Retirement and tax wrappers worldwide: 401(k), IRA, ISA, SIPP, NISA, Riester|W9
07 Funds|Unit-linked insurance|W9
06 Equity|Employee stock options and RSUs|W11
06 Equity|Preferred shares|W12
06 Equity|Rights issues|W12
06 Equity|Tracking stocks|W12
06 Equity|[plumbing] Buybacks as a tool|W12
06 Equity|PIPEs and private secondary shares|W12
01 Cash|Treasury bills|W14
01 Cash|Certificates of deposit|W14
01 Cash|Commercial paper|W14
01 Cash|Repo and reverse repo, including tri-party|W14
01 Cash|Money market funds: EU CNAV/LVNAV/VNAV and US government/prime|W14
01 Cash|Bankers' acceptances (mostly history)|W14
01 Cash|[plumbing] Securities lending|W14
08 Rates|Short-term rate futures: SOFR, Euribor, ESTR|W15
10 Equity deriv|Single-stock and index futures|W15
10 Equity deriv|Dividend futures and dividend swaps|W21
11 FX|FX spot|W15
11 FX|FX outright forwards|W15
11 FX|Currency futures|W15
02 Government|Conventional government bonds: Bund, Treasury, gilt, JGB|W16
02 Government|Floating rate notes: government and corporate|W16
02 Government|Agency bonds|W16
02 Government|Supranational bonds: EIB, World Bank|W16
02 Government|Eurobonds and foreign bonds: Yankee, Samurai, Panda, Dim Sum|W16
02 Government|Perpetual government bonds: consols (history)|W16
02 Government|STRIPS|W17
08 Rates|Forward rate agreements|W17
08 Rates|Bond futures and the cheapest-to-deliver|W17
03 Corporate|Plain vanilla fixed-rate corporate bond|W18
03 Corporate|Fixed-to-float bonds|W18
03 Corporate|Zero-coupon corporates|W18
03 Corporate|Step-up coupons|W18
03 Corporate|Medium-term notes|W18
03 Corporate|Private placements: Schuldschein, US PP|W18
03 Corporate|High-yield bonds|W18
03 Corporate|Covered bonds (Pfandbriefe)|W18
03 Corporate|Danish mortgage bonds: match funding|W18
03 Corporate|Senior preferred and non-preferred|W18
03 Corporate|Tier 2 bank debt|W18
03 Corporate|AT1 and CoCos (Credit Suisse 2023 and the court case, as of airing)|W18
03 Corporate|PIK and PIK toggle|W18
02 Government|Municipal bonds: GO and revenue|W18
02 Government|Brady bonds (history)|W18
02 Government|EM sovereign debt: hard vs local currency, index inclusion|W18
02 Government|China LGFV bonds|W18
02 Government|Green, social and sustainability bonds|W18
02 Government|Sustainability-linked bonds|W18
02 Government|State-contingent debt: GDP-linked bonds and climate-resilient clauses|W18
04 Loans|Syndicated loans: revolvers, TLA, TLB|W18
04 Loans|Trade finance and supply chain finance (Greensill 2021)|W18
04 Loans|Peer-to-peer and marketplace loans|W18
04 Loans|Distressed debt|W18
04 Loans|Non-performing loan portfolios|W18
04 Loans|Lombard (securities-backed) loans|W18
04 Loans|Litigation finance|W18
14 Insurance|Funding-agreement-backed notes|W18
07 Funds|ETNs: an index promise backed by a bank|W18
07 Funds|China wealth management and trust products|W18
17 Islamic|Islamic finance principles mapped to the Lego kit|W18
17 Islamic|Murabaha, ijara, musharaka and mudaraba|W18
17 Islamic|Sukuk types (ijara, wakala, mudaraba): Dana Gas 2017|W18
17 Islamic|Sharia-screened funds and indices; takaful|W18
10 Equity deriv|Listed calls and puts|W19
10 Equity deriv|LEAPS|W19
10 Equity deriv|OTC equity options|W19
06 Equity|Company warrants|W19
06 Equity|SPAC shares and warrants|W19
14 Insurance|Annuities: fixed, variable, indexed (and RILAs)|W19
15 Structured|Capital-protected notes|W19
15 Structured|Discount certificates|W19
15 Structured|Reverse convertibles (buyer and bank side)|W19
15 Structured|Bank-issued warrants|W19
15 Structured|Structured deposits|W19
15 Structured|Outperformance certificates|W19
03 Corporate|Callable bonds and make-whole calls|W20
03 Corporate|Puttable bonds|W20
03 Corporate|Convertible bonds|W20
03 Corporate|Exchangeable bonds|W20
03 Corporate|Mandatory convertibles|W20
03 Corporate|Hybrid corporate bonds|W20
02 Government|Inflation-linked bonds: TIPS, linkers, OATi and OAT€i|W20
05 Securitised|Agency MBS pass-throughs|W20
05 Securitised|[plumbing] The TBA market|W20
05 Securitised|CMOs: PAC, IO and PO|W20
05 Securitised|Non-agency RMBS|W20
05 Securitised|CMBS|W20
05 Securitised|Auto, card and student-loan ABS|W20
05 Securitised|CLOs: debt and equity tranches|W20
05 Securitised|CDOs and CDO-squared (history)|W20
05 Securitised|CDO of ABS in 2008|W20
05 Securitised|ABCP conduits and SIVs (2007)|W20
05 Securitised|Whole-business securitisation|W20
05 Securitised|[plumbing] Covered bond vs securitisation|W20
05 Securitised|Esoteric ABS: royalties, aircraft, data centres|W20
14 Insurance|Catastrophe bonds, industry loss warranties and ILS|W20
08 Rates|Interest rate swaps: fixed vs floating|W21
08 Rates|Overnight index swaps|W21
08 Rates|Basis swaps|W21
08 Rates|Cross-currency swaps|W21
08 Rates|Amortising and forward-starting swaps|W21
08 Rates|Caps and floors|W21
08 Rates|Collars|W21
08 Rates|Swaptions: payer, receiver, Bermudan|W21
08 Rates|Inflation swaps: zero-coupon and year-on-year|W21
08 Rates|Inflation caps and floors|W21
08 Rates|Constant maturity swaps|W21
08 Rates|Inverse floaters (Orange County 1994)|W21
09 Credit|Total return swaps on bonds and loans|W21
09 Credit|Single-name CDS|W21
09 Credit|CDS indices: CDX and iTraxx; ABX and CMBX|W21
09 Credit|Sovereign CDS|W21
09 Credit|[plumbing] CDS auctions and the 2009 Big Bang and Small Bang|W21
09 Credit|Credit-linked notes (Lehman "minibonds")|W21
09 Credit|Loan CDS and recovery swaps|W21
10 Equity deriv|Equity swaps and CFDs (Swiss franc 2015 retail losses)|W21
10 Equity deriv|Equity total return swaps: Archegos|W21
07 Funds|Synthetic ETFs|W21
11 FX|FX swaps|W21
05 Securitised|Synthetic risk transfer (SRT)|W21
05 Securitised|Credit risk transfer notes: CAS, STACR|W21
14 Insurance|Longevity swaps and mortality bonds|W21
04 Loans|BDCs: listed private credit|W21
14 Insurance|Guaranteed investment contracts|W18
14 Insurance|Pension buy-ins and buyouts|W22
14 Insurance|With-profits policies|W22
14 Insurance|Life settlements|W22
14 Insurance|Collateralised reinsurance and sidecars|W22
06 Equity|China A and H shares and Stock Connect (access routes)|W23
06 Equity|India access routes: FPI and P-notes|W23
13 Real assets|Direct property: residential, office, logistics|W28
06 Equity|REITs: listed, J-REITs, and REITs vs direct property|W28
13 Real assets|Non-traded REITs (BREIT limits, Dec 2022)|W28
13 Real assets|Real estate debt|W28
13 Real assets|Infrastructure equity|W28
13 Real assets|Infrastructure debt|W28
13 Real assets|Farmland and timberland|W28
13 Real assets|Ground rents and sale-leasebacks|W28
13 Real assets|Renewable energy projects|W28
13 Real assets|Data centres and towers|W28
13 Real assets|Aircraft and shipping leases|W28
13 Real assets|Collectibles and fractional platforms|W28
06 Equity|MLP units|W30
12 Commodities|Commodity futures: energy, metals, ags, softs|W30
12 Commodities|ETCs: commodity exposure in a note|W30
12 Commodities|Commodity options|W30
12 Commodities|Commodity swaps: airline fuel hedges|W30
12 Commodities|[strategy] Spread trades: crack, spark, calendar|W30
12 Commodities|Commodity index products and roll yield|W30
12 Commodities|Carbon allowances (EU ETS)|W30
12 Commodities|Power contracts and PPAs|W30
12 Commodities|Freight: forward freight agreements and freight futures|W30
12 Commodities|Royalty and streaming deals|W30
12 Commodities|[strategy] How storage arbitrage works|W30
12 Commodities|Weather derivatives|W30
11 FX|Non-deliverable forwards|W32
11 FX|Vanilla FX options|W32
11 FX|Currency-hedged share classes|W32
11 FX|Dual-currency deposits and Uridashi bonds|W32
11 FX|[strategy] The carry trade: mechanism and crashes|W32
10 Equity deriv|Barrier options|W33
10 Equity deriv|Quanto and compo options|W33
10 Equity deriv|Weekly and 0DTE options|W33
11 FX|Barrier and digital FX options|W33
11 FX|Target redemption forwards (TARFs) and Korean KIKO 2008|W33
15 Structured|Bonus certificates|W33
15 Structured|Autocalls, express and Phoenix notes (retail side)|W33
15 Structured|Twin-win certificates|W33
15 Structured|Shark fins|W33
15 Structured|Leverage certificates: knock-outs, Turbos and mini-futures|W33
15 Structured|Worst-of baskets and the 2024 Korean ELS losses|W33
10 Equity deriv|Accumulators ("I kill you later")|W33
08 Rates|Range accruals|W33
08 Rates|Callable and snowball rate structures|W33
11 FX|Risk reversals and butterflies|W34
10 Equity deriv|Autocallables: the bank's side of the risk|W34
15 Structured|Constant-leverage certificates|W34
07 Funds|Leveraged and inverse ETFs: volatility decay|W34
07 Funds|Covered-call and buffer (defined-outcome) ETFs|W34
08 Rates|CMS spread options|W34
10 Equity deriv|Variance and volatility swaps|W34
10 Equity deriv|VIX futures and options|W34
10 Equity deriv|[strategy] Correlation and dispersion trades|W34
09 Credit|CDS index options|W34
15 Structured|CPPI products|W35
15 Structured|Fund-linked notes|W35
16 Digital|Bitcoin|W36
16 Digital|Ether and staking|W36
16 Digital|Stablecoins: fiat, crypto-backed, algorithmic (Terra)|W36
16 Digital|Spot crypto ETFs and ETPs|W36
16 Digital|Crypto futures and perpetual swaps|W36
16 Digital|Crypto options|W36
16 Digital|Tokenised money market funds and bonds|W36
16 Digital|DeFi lending|W36
16 Digital|Liquidity pools|W36
16 Digital|NFTs|W36
16 Digital|[plumbing] CBDCs (context)|W36
16 Digital|Tokenised real-world assets and tokenised shares|W36
07 Funds|Private equity funds: buyout, growth, VC|W38
07 Funds|Secondaries and co-investments|W38
07 Funds|Infrastructure funds|W38
07 Funds|Real estate funds: core, value-add, open-ended|W38
07 Funds|Semi-liquid funds: ELTIF 2.0, interval, evergreen|W38
04 Loans|Direct lending and unitranche|W38
04 Loans|Mezzanine|W38
04 Loans|Venture debt|W38
04 Loans|Asset-based lending|W38
04 Loans|NAV loans|W38
09 Credit|CDS index tranches|W47
09 Credit|First-to-default baskets|W47
09 Credit|Contingent CDS|W47
""".strip().splitlines()

sched = list(csv.DictReader(open(sys.argv[1])))
starts, order = {}, []
for r in sched:
    if r['series'] == 'MM':
        b = r['lesson'].split()[0]
        if b not in starts:
            starts[b] = r['date']; order.append(b)
def alias(g):
    for b in order:
        if b == g or b.startswith(g + '-') or ('-' in b and b.split('-')[1] == g[1:]) : return b
    raise KeyError(g)
lasts = {}
for r in sched:
    if r['series'] == 'MM':
        lasts[r['lesson'].split()[0]] = r['date']
def opens(g):
    b = alias(g)
    return (dt.date.fromisoformat(lasts[b]) + dt.timedelta(days=1)).isoformat()

cards = []
for n, line in enumerate(CARDS):
    fam, name, gate = line.split('|')
    cards.append(dict(family=fam, card=name, gate=gate, opens=opens(gate), n=n))
cards.sort(key=lambda c: (c['opens'], c['n']))

BUFFER = {'2026-12-24','2026-12-25','2026-12-31','2027-01-01','2027-03-26','2027-03-29'}
mystery_from = opens('W21')
COURSE_END = sched[-1]['date']
d = dt.date(2026, 12, 3)  # Atlas from Thu 3 Dec 2026 (Ehsan 2 Dec; was Mon 7 Dec)
out = []; pending = cards[:]; mno = 0
while pending:
    ds = d.isoformat()
    if d.weekday() < 5 and ds not in BUFFER:
        if d.weekday() == 4 and ds >= mystery_from:
            mno += 1; out.append((ds, 'Fri', 'Decoder', f'Mystery term sheet #{mno}', '', ''))
        else:
            ok = [c for c in pending if c['opens'] <= ds]
            per_day = 2 if ds > COURSE_END else 1  # after the main course ends, free slots allow two cards a day
            for c in ok[:per_day]:
                pending.remove(c)
                out.append((ds, d.strftime('%a'), c['family'], c['card'], c['gate'], c['opens']))
            if ok:
                pass
            else:
                out.append((ds, d.strftime('%a'), '-', 'no card (nothing open): E review only', '', ''))
    d += dt.timedelta(days=1)
w = csv.writer(sys.stdout)
w.writerow(['date', 'weekday', 'family', 'card', 'gate', 'gate_opens'])
w.writerows(out)
print(f'# cards={len(cards)} mystery={mno} gaps={sum(1 for o in out if o[2]=="-")} last={out[-1][0]}', file=sys.stderr)
