import csv,sys
R=[r for r in csv.DictReader(open(sys.argv[1]))]
k=list(R[0]);print(k)
f=lambda x:float(x) if x not in('',None) else None
P=[f(r['Real Price']) for r in R];D=[f(r['Real Dividend']) for r in R];E=[f(r['Real Earnings']) for r in R];C=[f(r['PE10']) for r in R]
T=[p/c if c else None for p,c in zip(P,C)]
i0=[i for i,r in enumerate(R) if r['Date']=='1881-01-01'][0]
for n,X in(('price',P),('div',D),('e1',E),('e10',T)):
    v=[100*(X[i]/X[i-12]-1) for i in range(i0+12,len(R)) if X[i] and X[i-12]]
    print(n,len(v),'>=20:',round(100*sum(abs(a)>=20 for a in v)/len(v),1),'maxabs',round(max(map(abs,v)),1))
    v=[100*(X[i]/X[i-12]-1) for i in range(i0+12,len(R)) if X[i] and X[i-12] and R[i]['Date']>='2024-07']
    print('  since Jul 2024 min/max',min(v),max(v),len(v))
Rm={r['Date'][:7]:i for i,r in enumerate(R)}
for a,b in(('1973-10','1974-10'),('2008-03','2009-03')):
    print(a,b,{n:round(100*(X[Rm[b]]/X[Rm[a]]-1),1) for n,X in(('price',P),('div',D),('e1',E),('e10',T))})
