# Historical VaR and expected shortfall on Damodaran S&P 500 total returns 1928-2025 (same 98 values as ../035/frontier_calc.py)
import statistics as st, math, re
src=open('../035/frontier_calc.py').read()
S=eval(re.search(r'S=(\[.*?\])',src).group(1))
yrs=list(range(1928,2026)); assert len(S)==98
pairs=sorted(zip(S,yrs))
print("worst 10 years:",pairs[:10])
for k in (5,10):
    worst=pairs[:k]
    print(f"worst {k} of 98 (~{k/98*100:.1f}%): threshold (k-th worst) {worst[-1]}, average of worst {k}: {st.mean(x for x,_ in worst):.2f}")
m,s=st.mean(S),st.stdev(S)
print(f"mean {m:.2f} sd {s:.2f}")
# normal-curve 95% VaR: mean - 1.645 sd ; 99%: mean-2.326 sd
for z,l in ((1.645,95),(2.326,99)):
    print(f"normal {l}% VaR: {m-z*s:.2f}")
# normal ES 95: mean - sd*phi(z)/0.05
phi=lambda z: math.exp(-z*z/2)/math.sqrt(2*math.pi)
print(f"normal 95% ES: {m-s*phi(1.645)/0.05:.2f}")
print("years below -20:", [(y,x) for x,y in pairs if x<-20])
print("years below -30:", [(y,x) for x,y in pairs if x<-30])
