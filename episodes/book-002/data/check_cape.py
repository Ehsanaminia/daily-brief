"""K002 data check: does a low starting price relative to ten-year average profits (CAPE) go with a
better next-ten-year real return? Run: python3 -I check_cape.py ../../book-001/data/shiller_monthly_mirror.csv
Real total return: each month hold for price change plus 1/12 of the annual dividend, all after inflation."""
import csv,sys
R=list(csv.DictReader(open(sys.argv[1])))
f=lambda x:float(x) if x else None
P=[f(r['Real Price']) for r in R];D=[f(r['Real Dividend']) for r in R];C=[f(r['PE10']) for r in R]
dt=[r['Date'][:7] for r in R]
# real total return index, stops at the last month with a dividend
W=[1.0]
for i in range(1,len(R)):
    d=D[i]
    if d is None: break
    W.append(W[-1]*(P[i]+d/12)/P[i-1])
last=len(W)-1
def ann(i,n=120): return 100*((W[i+n]/W[i])**(12/n)-1)
def med(v): v=sorted(v);n=len(v);return (v[n//2]+v[(n-1)//2])/2
def corr(a,b):
    n=len(a);ma=sum(a)/n;mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
def rank(v):
    o=sorted(range(len(v)),key=lambda i:v[i]);r=[0]*len(v)
    for k,i in enumerate(o): r[i]=k
    return r
def run(a,b,label,step=1,k=5,show=True):
    S=[i for i in range(len(R)) if C[i] and dt[i]>=a and dt[i]<=b and i+120<=last][::step]
    pts=sorted((C[i],ann(i),i) for i in S);n=len(pts)
    print(f"\n{label}: {n} starts {dt[min(S)]}..{dt[max(S)]}; rank corr {corr(rank([p[0] for p in pts]),rank([p[1] for p in pts])):.2f}")
    for g in range(k):
        q=pts[g*n//k:(g+1)*n//k];r=[p[1] for p in q]
        m=sum(r)/len(r)
        print(f"  group {g+1}: CAPE {q[0][0]:.1f}-{q[-1][0]:.1f} n={len(q)} mean {m:.1f}% median {med(r):.1f}% min {min(r):.1f} max {max(r):.1f} lost {100*sum(x<0 for x in r)/len(r):.0f}%  100->{100*(1+m/100)**10:.0f}, median->{100*(1+med(r)/100)**10:.0f}")
    return pts
print('last total-return month',dt[last])
allp=run('1881-01','2100','All')
run('1881-01','1949-12','to 1949');run('1950-01','2100','since 1950');run('1990-01','2100','since 1990')
run('1881-01','2100','one start every ten years from Jan 1881',120,2)
for m in (12,36,60,84,108):
    S=[i for i in range(len(R)) if C[i] and i+120<=last and dt[i]>='1881-01'][m::120]
    h=sorted((C[i],ann(i)) for i in S);n=len(h)
    print('offset',m,'cheap half',round(sum(x[1] for x in h[:n//2])/(n//2),1),'dear half',round(sum(x[1] for x in h[n//2:])/(n-n//2),1),n)
lo,hi=allp[:len(allp)//5],allp[-(len(allp)//5):]
print('worst cheap',[(dt[p[2]],p[0],round(p[1],1)) for p in sorted(lo,key=lambda p:p[1])[:3]])
print('best dear',[(dt[p[2]],p[0],round(p[1],1)) for p in sorted(hi,key=lambda p:-p[1])[:3]])
print('dear starts by decade',{d:sum(dt[p[2]][:3]==d for p in hi) for d in sorted({dt[p[2]][:3] for p in hi})})
for d in ('1929-09','1932-06','1982-08','2000-03','2009-03','2014-01','2016-09'):
    i=dt.index(d)
    if i+120<=last: print(d,C[i],round(ann(i),1))
print('latest CAPE',dt[-1],C[-1],'share of months since 1881 lower', round(100*sum(c<C[-1] for c in C if c)/sum(1 for c in C if c)))
