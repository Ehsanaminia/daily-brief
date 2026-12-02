CUR_WD=None
CUR_WEEK=None
import re, csv, datetime as dt, sys
from collections import OrderedDict
ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]
SRC = ROOT / "CURRICULUM.md"
OUT = ROOT / "SCHEDULE.csv"  # planning estimate only
text = open(SRC).read()

# --- main course blocks (order, count, level) after ep 012 ---
blocks = [("W2",2,1,"W2 Money and time (7-8)"),("W3",8,1,""),("W5",8,1,""),("W6",8,1,""),("W7",8,1,""),("W8",8,1,""),("W9",8,1,""),
 ("W10",8,2,""),("W11",8,2,""),("W12",8,2,""),("W13",8,2,""),("W14",8,2,""),("W15",8,2,""),("W16",8,2,""),("W17",8,2,""),("W18",8,2,""),
 ("W19",8,2,""),("W20",8,2,""),("W21",8,2,""),("W22",8,2,""),("W23",11,2,""),("W24",8,2,""),("W25",14,2,""),("W26",8,2,""),
 ("W27-28",16,2,""),("W29-30",16,2,""),("W31-32",16,2,""),("W33",8,3,""),("W34",8,3,""),("W35",8,3,""),("W36",8,2,""),
 ("W37-38",16,3,""),("W39",8,3,""),("W40",8,3,""),("W41",8,3,""),("W42-43",16,3,""),("W44",8,3,""),("W45",8,3,""),("W46",9,3,""),
 ("W47",8,3,""),("W48",8,3,""),("W49",9,3,""),("W50",8,3,""),("W51",8,4,""),("W52",8,4,""),("W53",8,4,""),("W54",8,4,""),
 ("W54b",4,4,""),("W55",8,4,""),("W56",11,4,""),("W57-58",16,4,""),("W59-60",16,4,"")]
main = []
for b,n,lvl,_ in blocks:
    start = 7 if b=="W2" else 1
    for i in range(n):
        main.append((b, start+i, lvl))
def block_end_key(b):  # gate key like W17 -> block containing it
    for name,_,_,_ in blocks:
        parts = name[1:].replace("b","").split("-")
        nums = [int(p) for p in parts]
        if int(b[1:]) in range(nums[0], nums[-1]+1): return name
    raise KeyError(b)

# --- series lessons with gates ---
series = OrderedDict((k, []) for k in ["DC","FI","SP","RI","OD"])
gate = None
cur_series = None
for line in text.splitlines():
    m = re.match(r"## \d+\. Series \d: .*\((\w\w)\)", line)
    if m: cur_series = m.group(1); continue
    if line.startswith("## ") :
        if not re.match(r"## \d+\. Series", line): cur_series=None
    if not cur_series or cur_series=="MM": continue
    g = re.search(r"\*\*Level (\d)[^*]*\*\* \((open now|opens? after ([W\d, and-]+))\)", line)
    if g:
        lvl = int(g.group(1))
        if g.group(2)=="open now": gate=[]
        else: gate=[block_end_key(x) for x in re.findall(r"W\d+", g.group(3))]
        continue
    for sid,title in re.findall(r"\| ((?:RI|DC|SP|FI|OD)-\d+) \| ([^|]+)", line):
        if cur_series=="SP":
            # sector table rows: L1 then L2 in same row; keep separate lists then sort by number
            pass
        series[cur_series].append([sid, title.strip(), lvl, gate])
# SP L2 shares a header with L1 ("Level 1 ... and Level 2"); fix levels by number
for s in series["SP"]:
    n=int(s[0][3:]); s[2] = 1 if n<=12 else 2 if n<=24 else 3 if n<=36 else 4
series["SP"].sort(key=lambda s:int(s[0][3:]))
for k,v in series.items(): print(k, len(v), file=sys.stderr)

# --- buffers: review-only days (no new lessons) ---
def buffers(year_days):
    b=set()
    for d in ["2026-12-24","2026-12-25","2026-12-26","2026-12-31","2027-01-01",
              "2027-03-26","2027-03-29"]:  # Christmas, New Year, Good Friday, Easter Monday 2027
        b.add(dt.date.fromisoformat(d))
    return b
BUF = buffers(None)
# plus one catch-up day: last Sunday of each month
d=dt.date(2026,12,1)
while d.year<2028:
    nxt=(d.replace(day=28)+dt.timedelta(days=4)).replace(day=1)
    last=nxt-dt.timedelta(days=1)
    while last.weekday()!=6: last-=dt.timedelta(days=1)
    BUF.add(last); d=nxt

START_SWITCH = dt.date(2026,12,3)  # Ehsan 2 Dec 2026: v5 from Thu 3 Dec (was Mon 7 Dec)
# Switch day Thu 3 Dec: C stays a main-course lesson (W5 #2 Diversification math, promised for Thursday in ep 020)
TRANSITION_C_MAIN = {dt.date(2026,12,3)}
# Practical deep dives in the Sunday C slot (Ehsan, 2 Dec 2026; briefs in DEEP_DIVES.md)
DEEP_DIVE_C = {dt.date(2026,12,6):"DD-1 Monte Carlo at work: how asset managers use it",
               dt.date(2026,12,13):"DD-2 Bootstrap at work: how asset managers use it"}
# v4 until switch: Nov 30 .. Dec 2 -> 3 main lessons a day
mi=0
d=dt.date(2026,11,30)
rows=[]
while d<START_SWITCH:
    n = 1 if d.weekday()==4 else 3
    for slot in (["C"] if n==1 else ["A","B","C"]):
        b,i,l=main[mi]; rows.append((d,slot,"MM",f"{b} #{i}",l)); mi+=1
    d+=dt.timedelta(days=1)
done_blocks=set()
def update_done():
    taught = main[:mi]
    for name,n,_,_ in blocks:
        if all(x for x in [any(t[0]==name for t in taught)]) and (mi>=len(main) or main[mi][0]!=name) and any(t[0]==name for t in taught):
            done_blocks.add(name)
update_done()
ptr={k:0 for k in series}
rot={0:"DC",1:"FI",2:"SP",3:"RI",4:"OD",5:"SP"}
fallback=["FI","OD","DC","SP","RI"]
wk_count={}
def is_open(k):
    if ptr[k]>=len(series[k]): return False
    if wk_count.get((CUR_WEEK,k),0)>=3: return False
    if k=='FI' and 'Consultant' in series[k][ptr[k]][1] and CUR_WD!=1: return False
    g=series[k][ptr[k]][3]
    return all(x in done_blocks for x in g)
def take_series(k,d):
    wk_count[(CUR_WEEK,k)]=wk_count.get((CUR_WEEK,k),0)+1
    s=series[k][ptr[k]]; ptr[k]+=1; rows.append((d,"C",k,f"{s[0]} {s[1]}",s[2]))
def take_main(d,slot):
    global mi
    if mi>=len(main): return False
    b,i,l=main[mi]; rows.append((d,slot,"MM",f"{b} #{i}",l)); mi+=1; update_done(); return True
last_main=None; last_series={}
while (mi<len(main) or any(ptr[k]<len(series[k]) for k in series)) and d<dt.date(2028,6,1):
    if d in BUF: d+=dt.timedelta(days=1); continue
    CUR_WEEK=d.isocalendar()[:2]
    wd=d.weekday(); CUR_WD=wd
    if wd!=4:
        for slot in "AB":
            if not take_main(d,slot):
                # main done: series fill A/B
                opn=[k for k in fallback if is_open(k)]
                if opn: take_series(max(opn,key=lambda k:len(series[k])-ptr[k]),d)
    # C slot
    if d in DEEP_DIVE_C:
        rows.append((d,'C','DD',DEEP_DIVE_C[d],2)); d+=dt.timedelta(days=1); continue
    if d in TRANSITION_C_MAIN:
        take_main(d,"C"); d+=dt.timedelta(days=1); continue
    if wd==6 and d.day<=7 and 'W25' in done_blocks and (mi<len(main)):
        rows.append((d,'C','LAB','Valuation lab',3)); d+=dt.timedelta(days=1); continue
    k = rot.get(wd)
    if k is None:
        opn=[x for x in series if is_open(x)]
        k = max(opn,key=lambda x:len(series[x])-ptr[x]) if opn else None
    if k and not is_open(k):
        opn=[x for x in fallback if is_open(x)]; k=opn[0] if opn else None
    if k: take_series(k,d)
    else: take_main(d,"C")
    d+=dt.timedelta(days=1)

with open(OUT,"w",newline="") as f:
    w=csv.writer(f); w.writerow(["date","weekday","slot","series","lesson","level"])
    for r in rows: w.writerow([r[0].isoformat(),r[0].strftime("%a"),r[1],r[2],r[3],r[4]])
# summaries
print("main end", max(r[0] for r in rows if r[2]=="MM"))
for k in series:
    rs=[r for r in rows if r[2]==k]
    print(k, len(rs), rs[0][0], rs[-1][0])
    for lv in range(1,5):
        x=[r for r in rs if r[4]==lv]
        if x: print("   L%d %s to %s (%d)"%(lv,x[0][0],x[-1][0],len(x)))
print("last day", rows[-1][0], "total rows", len(rows), "buffers", len([b for b in BUF if b<=rows[-1][0] and b>=START_SWITCH]))
# month table
from collections import defaultdict
mon=defaultdict(lambda:{"MM":[], "S":defaultdict(int)})
for r in rows:
    key=r[0].strftime("%Y-%m")
    if r[2]=="MM": mon[key]["MM"].append(r[3].split(" #")[0])
    else: mon[key]["S"][r[2]]+=1
for k in sorted(mon):
    mm=mon[k]["MM"]; blocks_m=list(OrderedDict.fromkeys(mm))
    print(k, (blocks_m[0]+" to "+blocks_m[-1]) if blocks_m else "-", len(mm), dict(mon[k]["S"]))
