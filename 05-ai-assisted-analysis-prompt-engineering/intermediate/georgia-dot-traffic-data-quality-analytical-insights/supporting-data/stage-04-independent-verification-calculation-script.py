from openpyxl import load_workbook
from collections import Counter,defaultdict
from statistics import mean,median,pstdev
from pathlib import Path
root=Path('/mnt/data')
def rows(file):
 w=load_workbook(root/file,read_only=True,data_only=True);s=w.active;it=iter(s.values);headers=next(it);return s.title,[dict(zip(headers,r)) for r in it if any(x is not None for x in r)]
ha,h=rows('aadt_and_truckpct_2025 1.xlsx');ba,b=rows('annualized_statistics_2025 1.xlsx')
cs={'067':'Cobb','121':'Fulton','135':'Gwinnett'}
h=[r for r in h if isinstance(r['Station ID'],str) and r['Station ID'][:3] in cs and r['Station ID'][3:4]=='-'];b=[r for r in b if isinstance(r['Station ID'],str) and r['Station ID'][:3] in cs and r['Station ID'][3:4]=='-']
idx=defaultdict(list)
for r in h:idx[r['Station ID']].append(r)
print('INVENTORY',ha,ba,len(h),len(idx),len(b),len(set(r['Station ID'] for r in b)))
for c in cs:
 hh=[r for r in h if r['Station ID'].startswith(c+'-')];bb=[r for r in b if r['Station ID'].startswith(c+'-')];print('COUNTY',cs[c],len(hh),len(set(r['Station ID'] for r in hh)),len(bb))
dups={k:v for k,v in idx.items() if len(v)>1};print('DUPLICATES',len(dups),list(dups))
for k,v in dups.items():print('DUP DETAIL',k,'identical',v[0]==v[1],'coords identical',len(set((r['Latitude'],r['Longitude']) for r in v))==1,'different fields',sum(len(set(str(r[f]) for r in v))>1 for f in v[0]))
bs={r['Station ID'] for r in b};print('MATCH',len(bs&set(idx)),len(set(idx)-bs),len(bs-set(idx)))
for f,g in [('AADT_2025','AADT'),('Functional Class','Functional Class'),('Latitude','Latitude'),('Longitude','Longitude')]:
 matches=sum(any(x[f]==r[g] for x in idx[r['Station ID']]) for r in b)
 ambiguous=sum(r['Station ID'] in dups for r in b)
 print('CROSS',f,matches,'of',len(b),'matched ids with duplicates',ambiguous)
print('MISSING HIST denominator',len(h))
for y in range(2015,2026):
 for f in [f'AADT_{y}',f'Truck%_{y}']:
  n=sum(r[f] is None for r in h);print('MISSING',f,n,round(100*n/len(h),2))
for f in ['Functional Class','Latitude','Longitude']:
 n=sum(r[f] is None for r in h);print('MISSING',f,n,round(100*n/len(h),2))
print('MISSING ANNUAL denominator',len(b))
for f in ['Single-Unit Truck AADT','Combo-Unit Truck AADT','% Peak SU Trucks','% Peak CU Trucks','K-Factor','D-Factor','Functional Class','Latitude','Longitude']:
 n=sum(r[f] is None for r in b);print('MISSING',f,n,round(100*n/len(b),2))
for c in cs:
 hh=[r for r in h if r['Station ID'].startswith(c+'-')];bb=[r for r in b if r['Station ID'].startswith(c+'-')]
 for y in range(2015,2026):
  v=[r[f'AADT_{y}'] for r in hh if isinstance(r[f'AADT_{y}'],(int,float))];print('YEAR',cs[c],y,len(v),round(mean(v),1),round(median(v),1),round(pstdev(v),1))
 pairs=[v[0] for k,v in idx.items() if k.startswith(c+'-') and len(v)==1 and all(v[0][f'AADT_{y}'] is not None for y in (2015,2025))]
 old=[r['AADT_2015'] for r in pairs];new=[r['AADT_2025'] for r in pairs];delta=[y-x for x,y in zip(old,new)]
 print('PAIR',cs[c],len(pairs),round(mean(old),1),round(mean(new),1),round(mean(new)-mean(old),1),round((mean(new)/mean(old)-1)*100,2),median(delta),sum(x>0 for x in delta),sum(x<0 for x in delta),sum(x==0 for x in delta))
 print('STATS',cs[c],dict(Counter(r['Statistics type'] for r in bb)))
 for f in ['Truck%_2015','Truck%_2025']:
  vals=[r[f] for r in hh if r[f] is not None];print('TRUCK',cs[c],f,len(vals),round(mean(vals),2),round(median(vals),2))
 groups=defaultdict(list)
 for r in bb:groups[r['Functional Class']].append(r['AADT'])
 for fc,v in sorted(groups.items()):print('CLASS',cs[c],fc,len(v),round(mean(v),1),round(median(v),1))
# Rounding: compare strict rule for positive numbers using the VALUE to select increment, boundary cases need special treatment
for y in range(2015,2026):
 vals=[r[f'AADT_{y}'] for r in h if isinstance(r[f'AADT_{y}'],(int,float))]
 def inc(x):return 10 if x<1000 else 100 if x<10000 else 500 if x<100000 else 1000
 n=sum(x>0 and x%inc(x)!=0 for x in vals)
 print('ROUND',y,n,len(vals))
# check sum truck exceeding AADT, no negative; check 2025 truck pct vs implied (SU+CU)/AADT among unique matched stations
viol=[r['Station ID'] for r in b if r['Single-Unit Truck AADT'] is not None and r['Combo-Unit Truck AADT'] is not None and r['Single-Unit Truck AADT']+r['Combo-Unit Truck AADT']>r['AADT']]
print('TRUCK_EXCEED',len(viol),viol[:8]);recs=[]
for r in b:
 hs=idx[r['Station ID']]
 if len(hs)==1 and hs[0]['Truck%_2025'] is not None and r['Single-Unit Truck AADT'] is not None and r['Combo-Unit Truck AADT'] is not None and r['AADT']>0:
  derived=100*(r['Single-Unit Truck AADT']+r['Combo-Unit Truck AADT'])/r['AADT'];recs.append((r['Station ID'],hs[0]['Truck%_2025'],derived))
print('TRUCK_RECON',len(recs),'abs difference >0.1pp',sum(abs(a-d)>0.1 for _,a,d in recs),'median abs difference',round(median(abs(a-d) for _,a,d in recs),3),'examples',[(k,a,round(d,2)) for k,a,d in recs if abs(a-d)>1][:5])
