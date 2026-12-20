import csv,sys
rows={(r['date'],r['symbol']):float(r['close']) for r in csv.DictReader(open(sys.argv[1]))}
chg={}
for r in csv.DictReader(open(sys.argv[1])): chg[(r['date'],r['symbol'])]=r['change_pct']
for s in ['SPX','NDX','DAX','SX5E','GOLD','BTC','US10Y','BRENT','EURUSD','DXY','USDJPY']:
    a=rows.get(('2026-12-04',s)); b=rows.get(('2026-12-10',s)); c=rows.get(('2026-12-09',s))
    print(s,'Thu',b,'Thu chg vs Wed %.2f%%'%((b/c-1)*100),'file',chg[('2026-12-10',s)],'week Fri4->Thu10 %.2f%%'%((b/a-1)*100))
print('US10Y change bp Fri4->Thu10: %.1f'%((rows[('2026-12-10','US10Y')]-rows[('2026-12-04','US10Y')])*100))
