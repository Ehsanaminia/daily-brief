"""Builds the Company File order (company-file/SCHEDULE.csv). usage: build_schedule.py <weights file> <out csv>
Primers, then companies; each sector tour just before its first company; sectors interleaved; giant parts back to back."""
import csv, datetime as dt, sys
W={}
for l in open(sys.argv[1]):
    r,t,c,w,s=l.strip().split('|'); W[t]=(c,float(w),s)
SECT={'IT':'Information Technology','CS':'Communication Services','FIN':'Financials','CD':'Consumer Discretionary',
 'HC':'Health Care','CST':'Consumer Staples','IND':'Industrials','EN':'Energy','RE':'Real Estate','UT':'Utilities','MAT':'Materials','MIX':'Mixed sectors','CASE':'Case file (sector checked by the writer)'}
GIANTS=['AAPL','NVDA','MSFT','GOOGL','AVGO','META','TSLA','LLY']  # top 10 index lines (Alphabet has 2); Amazon solo (story told in Stories S002)
IN_GROUPS={'LIN','GILD'}
SOLO=[t for t,(c,w,s) in sorted(W.items(),key=lambda x:-x[1][1]) if w>=0.32 and t not in GIANTS and t not in IN_GROUPS]
NONUS_SOLO=[('TSMC','IT'),('ASML','IT'),('Samsung Electronics','IT'),('Novo Nordisk','HC'),('SAP','IT')]
GROUPS=[
 ('IT','More chip designers',['QCOM','MRVL','ADI']),
 ('IT','Memory and storage',['STX','WDC','SNDK']),
 ('IT','Chip tools, design software and specialty glass',['KLAC','CDNS','GLW']),
 ('IT','Business software',['CRM','NOW','ADBE']),
 ('IT','Consulting, app ads and PCs',['ACN','APP','DELL']),
 ('IT','Networks, connectors and security',['ANET','FTNT','MSI','APH']),
 ('MIX','Nasdaq names outside the S&P 500',['Arm*','Shopify*','MercadoLibre*']),
 ('CS','Phones and cable',['VZ','T','CMCSA']),
 ('MIX',"China's internet platforms",['Tencent*','Alibaba*','PDD Holdings*']),
 ('FIN','Card lenders and a global bank',['AXP','COF','C']),
 ('FIN','Regional banks and a custodian',['PNC','USB','BNY']),
 ('FIN','Money managers and a broker',['BLK','BX','SCHW']),
 ('FIN','Insurers and an insurance broker',['CB','PGR','MRSH']),
 ('FIN','Exchanges and ratings',['SPGI','CME','ICE']),
 ('CD','Burgers, coffee, bargains and DIY',['MCD','SBUX','TJX','LOW']),
 ('CD','Travel and luxury',['BKNG','MAR','LVMH*','Hermès*']),
 ('HC','Big pharma, second row',['PFE','BMY','GILD']),
 ('HC','Biotech',['VRTX','REGN','MRNA']),
 ('HC','Medical devices',['ABT','ISRG','MDT','SYK']),
 ('HC','Lab tools, drug wholesale and pharmacies',['DHR','MCK','CVS']),
 ('HC',"Europe's drug makers",['Roche*','AstraZeneca*','Novartis*']),
 ('CST','Snacks, food and cigarettes',['PEP','MDLZ','MO','Nestlé*']),
 ('IND','Defence and aerospace',['LMT','GD','BA','HWM']),
 ('IND','Moving goods and people',['UNP','CSX','UPS','UBER']),
 ('IND','Machines and the power grid build-out',['DE','ETN','PH','PWR']),
 ('IND','Buildings and factories: climate and controls',['EMR','TT','JCI']),
 ('IND','Payroll, rubbish and a conglomerate',['ADP','WM','MMM']),
 ('EN','Oil producers',['COP','Saudi Aramco*','Shell*']),
 ('EN','Refiners',['VLO','MPC','PSX']),
 ('RE','Landlords: care homes, warehouses, data centres, towers',['WELL','PLD','EQIX','AMT']),
 ('UT','Power companies',['NEE','SO','DUK']),
 ('MAT','Gases, gold and mining',['LIN','NEM','BHP*']),
]
units=[]  # (sector, kind, title, members, weight)
def nm(t): return W[t][0] if t in W else t.rstrip('*')
for t in GIANTS:
    c,w,s=W[t]; units.append((s,'giant',c+' part 1: the story',[t],w)); units.append((s,'giant',c+' part 2: the business today',[t],w))
for t in SOLO:
    c,w,s=W[t]; units.append((s,'solo',c,[t],w))
for c,s in NONUS_SOLO: units.append((s,'solo (non-US)',c,[c+'*'],0))
for s,title,m in GROUPS:
    units.append((s,'group',title,m,sum(W[x][1] for x in m if x in W)))
# per sector: giants first, then by weight
bys={}
for u in units: bys.setdefault(u[0],[]).append(u)
order_in={}
for s,L in bys.items():
    mx=lambda u:max([W[x][1] for x in u[3] if x in W] or [0])
    seq=sorted([u for u in L if u[1]!='solo (non-US)'],key=lambda u:(-mx(u),'part 2' in u[2]))
    order_in[s]=seq
secw={s:sum(W[t][1] for t in W if W[t][2]==s) for s in SECT}
sects=sorted(SECT,key=lambda s:-secw[s])
plan=[('-','primer','How an analyst reads a company, part 1: the business and its people',[]),
      ('-','primer','How an analyst reads a company, part 2: the money, the debt and what could go wrong',[])]
# proportional interleave: unit i of sector s gets key (i+0.5)/n
keyed=[]
for s,seq in order_in.items():
    n=len(seq)
    for i,u in enumerate(seq): keyed.append(((i+0.5)/n,-secw[s],i,u))
keyed.sort(key=lambda k:(k[0],k[1]))
NU={u[2]:u for u in units if u[1]=='solo (non-US)'}
AFTER={'Nvidia part 2: the business today':['TSMC','ASML'],'Micron':['Samsung Electronics'],'Oracle':['SAP'],'Eli Lilly part 2: the business today':['Novo Nordisk']}
# Company stories dropped from Stories (Ehsan 21 Dec 2026: "also the stories"): case files next to the closest episode
CASES={'Tesla part 2: the business today':[('CASE','BMW: the 1959 rescue and the premium car')],
 'Visa':[('CASE','Wirecard: the DAX company with missing money')],
 'Netflix':[('CASE','Kodak: it invented the digital camera, and still lost')],
 'Disney':[('CASE','Sony: Walkman, PlayStation and reinvention')],
 'Moving goods and people':[('CASE','Maersk: shipping boxes through boom and bust')],
 'Defence and aerospace':[('CASE','Boeing: the 737 MAX and a culture under pressure')]}
for k,v in CASES.items():
    AFTER.setdefault(k,[])
    for sec_,title in v:
        NU[title]=(sec_,'case file',title,[]); AFTER[k].append(title)
# keep giant part1/part2 consecutive
seen=[]
for k in keyed:
    u=k[3]
    if u in seen: continue
    seen.append(u)
    if u[1]=='giant' and 'part 1' in u[2]:
        p2=[x for x in order_in[u[0]] if x[3]==u[3] and 'part 2' in x[2]][0]; seen.append(p2)
mapped=set()
for u in seen:
    if u[0]=='MIX': continue
    if u[0] not in mapped:
        mapped.add(u[0]); plan.append((u[0],'sector map',SECT[u[0]]+': who is who in the sector',[]))
    plan.append((u[0],u[1],u[2],u[3]))
    for n in AFTER.get(u[2],[]): x=NU[n]; plan.append((x[0],x[1],x[2],x[3]))
# Lessons that teach the same company's angle at level 1: play after them (SP-09 ~2 Feb, SP-10 ~5 Feb incl. drift)
NOT_BEFORE={'HC':dt.date(2027,2,4)}
NOT_BEFORE_T={'JPM':dt.date(2027,2,8)}
def nb(item):
    s_,k,t,m=item
    x=NOT_BEFORE.get(s_,dt.date(2000,1,1))
    for c in m: x=max(x,NOT_BEFORE_T.get(c,dt.date(2000,1,1)))
    return x
plan+= [ (u[0],u[1],u[2],u[3]) for u in seen if u[0]=='MIX']
first_item=plan[0]; rest=[]
for it in plan[1:]:
    if it[1]=='giant' and 'part 2' in it[2]: rest[-1].append(it)
    else: rest.append([it])
d=dt.date(2027,1,4); out=csv.writer(open(sys.argv[2],'w',newline=''))
out.writerow(['no','date','weekday','sector','type','title','companies','weight_in_VOO_pct_US_members_only'])
out.writerow(['P001','2026-12-31','Thu','-',first_item[1],first_item[2]+' (pilot)','',''])
i=1
while rest:
    while d.weekday()>4: d+=dt.timedelta(1)
    j=next(j for j,it in enumerate(rest) if nb(it[0])<=d)
    for s_,k,t,m in rest.pop(j):
        while d.weekday()>4: d+=dt.timedelta(1)
        i+=1; w=round(sum(W[x][1] for x in m if x in W),2)
        out.writerow([f'P{i:03d}',d.isoformat(),d.strftime('%a'),SECT.get(s_,'-'),k,t,'; '.join(nm(x) for x in m),w if m else ''])
        d+=dt.timedelta(1)
print(i,'episodes, last',d-dt.timedelta(1))
allm=[x for _,_,_,m in plan for x in m]; us=[x for x in allm if x in W]
print('US covered',len(set(us)),'of',len(W),'missing',set(W)-set(us))
