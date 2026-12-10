"""Ep 048 market numbers from market-news-lab/data/prices.csv (main, commit df9bc48).
Usage: python3 markets_calc.py /home/user/market-news-lab/data/prices.csv"""
import csv, sys
rows = {}
for r in csv.DictReader(open(sys.argv[1])):
    rows[(r['date'], r['symbol'])] = (float(r['close']), r['change_pct'])
def v(d, s): return rows[(d, s)][0]
def pct(a, b): return (a / b - 1) * 100
for s in ['SPX','NDX','DAX','SX5E','GOLD','BRENT','US10Y','EURUSD','BTC','ETH','EEM','USDJPY','DXY']:
    for d in ['2026-12-04','2026-12-07','2026-12-08','2026-12-09']:
        if (d, s) in rows: print(d, s, round(v(d,s),4), rows[(d,s)][1])
print('--- Mon-Tue vs Fri 4 Dec close')
for s in ['SPX','NDX','DAX','SX5E','GOLD','BRENT']:
    print(s, 'Tue 8 vs Fri 4: %.2f%%' % pct(v('2026-12-08',s), v('2026-12-04',s)))
print('--- Corrections (revised data, commit 0272a58)')
print('Gold week Fri 27 Nov -> Fri 4 Dec: %.2f%% (ep 039 said about 5%%, old value 3820.10 gave +4.96%%)' % pct(v('2026-12-04','GOLD'), v('2026-11-27','GOLD')))
print('Brent week: %.2f%%' % pct(v('2026-12-04','BRENT'), v('2026-11-27','BRENT')))
print('BTC Fri 4 Dec vs Thu 3 Dec: %.2f%%' % pct(v('2026-12-04','BTC'), v('2026-12-03','BTC')))
print('BTC Sat 5 snapshot vs Fri 4: %.2f%%' % pct(v('2026-12-05','BTC'), v('2026-12-04','BTC')))
print('BTC Sat 5 vs Fri 27 Nov: %.2f%%' % pct(v('2026-12-05','BTC'), v('2026-11-27','BTC')))
print('BTC Fri 4 vs Fri 27 Nov: %.2f%%' % pct(v('2026-12-04','BTC'), v('2026-11-27','BTC')))
print('BTC Tue 8 vs Fri 4: %.2f%%, vs Sat 5: %.2f%%' % (pct(v('2026-12-08','BTC'), v('2026-12-04','BTC')), pct(v('2026-12-08','BTC'), v('2026-12-05','BTC'))))
print('ETH Fri 4 vs Thu 3: %.2f%%' % pct(v('2026-12-04','ETH'), v('2026-12-03','ETH')))
