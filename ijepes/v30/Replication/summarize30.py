from pathlib import Path
import csv,json,sys,math
from collections import Counter
import numpy as np,pandas as pd
w=Path('r30');v=Path('verification/work/revision_v10');d=Path('analysis26')
E=1.000005
def load(p):return json.loads(p.read_text())
def rows(p):return list(map(json.loads,p.read_text().splitlines()))
def ac():
 r=[]
 for h in range(1,67):
  for plan in 'PG':
   for mode in ['ac','acMapped']:
    f=w/mode;key=f'{plan}_19_{h}';p=f/f'check_{key}.csv'
    if not p.exists():continue
    val=float((f/f'ratio_{key}.txt').read_text());ch=pd.read_csv(p);q=pd.read_csv(f/f'guard_ac_{key}.csv')
    assert len(ch)==len(q)==72 and q.residual.max()<1e-6
    r.append([plan,h,mode,val,q.outside.sum(),q.max_loading.max(),q.residual.max(),*ch.iloc[:,2:].max()])
 a=pd.DataFrame(r,columns='plan hours mode grade volt load residual P heat Q ramp'.split())
 a.to_csv(w/'ac.csv',index=False)
 for (p,m),x in a.groupby(['plan','mode']):
  print(p,m,len(x),x.loc[x.grade>E,'hours'].min(),x.loc[x.grade<=E,'hours'].max(),x[['volt','load','P','heat','Q','ramp']].max().round(6).tolist())
 return a
def year():
 q=pd.DataFrame(rows(w/'year.jsonl'));assert not q.duplicated(['event','plan']).any()
 assert not (q.status=='unknown').any()
 assert q[['local_res','agg_res']].max().max()<1e-6
 q[['event','date','kind','plan','status','local','agg','heatgap','local_res','agg_res']].to_csv(w/'feeder2017.csv',index=False)
 print(pd.crosstab([q.plan,q.kind],q.status))
 if len(q)==720:
  assert len(q.date.unique())==120 and q.groupby('date').size().min()==6
  assert pd.to_datetime(sorted(q.date.unique())).to_series().diff().dt.days.min()>=3
  for k in ['status','local']:
   a=q.pivot(index='event',columns='plan',values=k)
   if k=='status':print(pd.crosstab(a.P,a.G))
   else:
    delta=(a.G-a.P).dropna();print('change',sum(delta<-5e-6),sum(delta>5e-6),sum(abs(delta)<=5e-6),a.max())
 return q
def daily():
 a=pd.read_csv(w/'extra.csv');assert not a.duplicated(['plan','sample','date']).any()
 print(a.groupby(['plan','sample']).grade.agg(['max',lambda x:sum(x>E)]))
 data=[]
 for p in 'PELG':
  f=w/f'daily{p}.csv'
  if not f.exists():continue
  u=pd.read_csv(f);j=load(f.with_suffix('.json'))
  assert len(u)==729 and j['peak_train']<2.00001
  data.append([p,j['capital'],j['objective'],j['capital']+u.operating.mean()*365,*[sum(u[u['sample']==s].grade>E) for s in ['train','later','2015']]])
 a1=pd.DataFrame(data,columns='plan ann_cost objective replay train later early'.split());a1.to_csv(w/'annual.csv',index=False);print(a1)
 s=pd.read_csv(w/'sweep.csv');assert len(s)==3240
 b=s.pivot(index=['date','critical','fuel','tie','hours'],columns='plan',values='status')
 print(pd.crosstab(b.M,b.G));print(pd.crosstab(b.P,b.G))
 for n in ['critical','tie','fuel','hours']:
  print((b=='pass').groupby(level=n).sum())
 m=pd.read_csv(w/'dailyM.csv');print(m.loc[m.grade>E,['date','grade']].head())
def bat():
 for p in 'PG':
  i=max(int(q.stem[1:]) for q in (w/'bat').glob(p+'*.json'))
  path=w/'bat'/f'{p}{i}.json';j=load(path);a=rows(path.with_suffix('.jsonl'))
  print('battery',p,j['objective'],np.array(j['K']).sum(0),len(a),sum(z['grade'] for z in a),[z for z in a if not z['grade']][:3])
if __name__=='__main__':
 for name in sys.argv[1:]:globals()[name]()
