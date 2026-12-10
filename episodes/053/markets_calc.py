"""Ep 053 market numbers. Usage: python3 -I markets_calc.py path/to/prices.csv"""
import csv, sys
rows = {}
for r in csv.DictReader(open(sys.argv[1])):
    rows[(r['date'], r['symbol'])] = (float(r['close']), float(r['change_pct'] or 'nan'))
def ch(sym, a, b):
    x, y = rows[(a, sym)][0], rows[(b, sym)][0]
    return x, y, (y / x - 1) * 100
for sym in ['SPX','NDX','DAX','SX5E','EEM','GOLD','BRENT','US10Y','EURUSD','DXY','USDJPY','BTC','ETH']:
    for d in ['2026-12-04','2026-12-07','2026-12-08','2026-12-09','2026-12-10']:
        if (d, sym) in rows: print(sym, d, rows[(d, sym)])
    if ('2026-12-09', sym) in rows:
        x, y, p = ch(sym, '2026-12-04', '2026-12-09')
        print(f'  {sym} Fri 4 -> Wed 9 Dec: {x} -> {y}: {p:+.2f}%  diff {y-x:+.3f}')
print('AP Thu 10 Dec S&P close 7046.57 vs file Wed 7258.07:', f'{(7046.57/7258.07-1)*100:+.2f}%')
print('AP week S&P 7046.57 vs Fri 4 Dec file 7297.07:', f'{(7046.57/7297.07-1)*100:+.2f}%')
