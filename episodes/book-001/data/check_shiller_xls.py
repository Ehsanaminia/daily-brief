import xlrd,sys,statistics as st
s=xlrd.open_workbook(sys.argv[1]).sheet_by_name('Data')
R=[]
for r in range(8,s.nrows):
    v=s.row_values(r)
    if not isinstance(v[0],float): continue
    y=int(v[0]); m=round((v[0]-y)*100)
    f=lambda x:x if isinstance(x,float) else None
    R.append((y,m,v[1],f(v[7]),f(v[8]),f(v[10]),f(v[12])))
def chg(col,start,n=12):
    out=[]
    for i in range(n,len(R)):
        a,b=R[i-n],R[i]
        if a[0]<start: continue
        x,y=col(a),col(b)
        if x and y: out.append((b[0],b[1],100*(y/x-1)))
    return out
P=lambda r:r[3];D=lambda r:r[4];E=lambda r:r[5];T=lambda r:(r[3]/r[6] if r[6] else None)
for start,lab in((1881,'1881+'),(1928,'1928+'),(1950,'1950+'),(1990,'1990+')):
    print(lab)
    for n,c in(('price',P),('div',D),('earn1y',E),('earn10y avg',T)):
        x=chg(c,start);v=[a[2] for a in x];ab=sorted(map(abs,v))
        print(f"  {n:12} n={len(v)} sd={st.stdev(v):.1f} medabs={st.median(ab):.1f} >=20%:{100*sum(a>=20 for a in ab)/len(ab):.1f}% >=10:{100*sum(a>=10 for a in ab)/len(ab):.1f}% min={min(x,key=lambda t:t[2])} max={max(x,key=lambda t:t[2])}")
    # calendar december only
# calendar-year range: high/low of monthly nominal avg price
Y={}
for r in R: Y.setdefault(r[0],[]).append(r)
for start in(1881,1928,1950):
    ys=[y for y in Y if y>=start and len(Y[y])==12]
    rg=[max(r[2] for r in Y[y])/min(r[2] for r in Y[y])-1 for y in ys]
    print(start,len(ys),'median hi/lo range',round(100*st.median(rg),1),'>=1/3',sum(x>=1/3 for x in rg),'>=20%',sum(x>=.2 for x in rg))
    ty=[y for y in ys if all(T(r) for r in Y[y])]
    rt=[max(T(r) for r in Y[y])/min(T(r) for r in Y[y])-1 for y in ty]
    print('   T10 range median',round(100*st.median(rt),1),'>=20',sum(x>=.2 for x in rt),'>=1/3',sum(x>=1/3 for x in rt),len(ty))
    rd=[max(D(r) for r in Y[y])/min(D(r) for r in Y[y])-1 for y in ys if all(D(r) for r in Y[y])]
    print('   div range median',round(100*st.median(rd),1),'>=20',sum(x>=.2 for x in rd),len(rd))
for a in((2007,10),(2008,6),(2009,3),(2009,6),(2010,3),(2019,12),(2020,2),(2020,3),(2020,12),(2021,3)):
    r=[r for r in R if r[:2]==a][0]; print(a,[round(x,1) for x in r[2:]],round(T(r),1))
