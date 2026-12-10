# Ep 039: Sharpe, Sortino, Treynor, M-squared on Damodaran US annual returns 1928-2025.
# Stocks S and 10-year bonds B copied from ../035/frontier_calc.py; T-bills from tbill_1928_2025.txt
# (Damodaran histretSP.html, "3-month T.Bill" column). All ratios on EXCESS returns (return minus T-bill).
import statistics as st, math, os
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'..','035','frontier_calc.py')).read()
exec(src.split('yrs=')[0])
T=[float(x) for x in open(os.path.join(here,'tbill_1928_2025.txt')).read().split(',')]
assert len(T)==len(S)==98
mex=[s-t for s,t in zip(S,T)]
for w in [1,0.6,0.4,0.2,0]:
    p=[w*s+(1-w)*b for s,b in zip(S,B)]
    ex=[a-t for a,t in zip(p,T)]
    sharpe=st.mean(ex)/st.stdev(ex)
    dd=math.sqrt(sum(min(0,e)**2 for e in ex)/len(ex))   # downside deviation below the T-bill rate
    sortino=st.mean(ex)/dd
    beta=st.covariance(ex,mex)/st.variance(mex)
    treynor=st.mean(ex)/beta
    m2=sharpe*st.stdev(mex)+st.mean(T)                     # return if scaled to the stock market's swing
    print("stocks %3d%%: mean %.2f excess %.2f sd(excess) %.2f Sharpe %.2f downside dev %.2f Sortino %.2f beta %.2f Treynor %.2f M2 %.2f (stocks %.2f) losing-vs-bills years %d"%(
        w*100,st.mean(p),st.mean(ex),st.stdev(ex),sharpe,dd,sortino,beta,treynor,m2,st.mean(S),sum(e<0 for e in ex)))
# leverage check: 2x the 60/40 financed at the T-bill rate
p=[0.6*s+0.4*b for s,b in zip(S,B)]; L=[2*a-t for a,t in zip(p,T)]; exL=[a-t for a,t in zip(L,T)]
print("60/40 levered 2x: excess %.2f sd %.2f Sharpe %.2f"%(st.mean(exL),st.stdev(exL),st.mean(exL)/st.stdev(exL)))
