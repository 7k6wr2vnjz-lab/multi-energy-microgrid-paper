"""Rebuild tables from exported evidence without an optimizer."""
from pathlib import Path
import csv,itertools,json,sys,collections,statistics
d=Path('r31')
thr=1.000005
def read(path):
 with path.open() as f:return list(csv.DictReader(f))
def write(name,rows):
 with (d/(name+'.csv')).open('w') as f:
  w=csv.DictWriter(f,list(dict.fromkeys(k for row in rows for k in row)));w.writeheader();w.writerows(rows)
def load(path):return json.loads(path.read_text())
def day():
 rows=[]
 for l,r in itertools.product(range(-1,5),['PE','GE','PC','GC']):
  name=f'{r}_{l}';x=load(d/'day'/(name+'.json'));z=read(d/'day'/(name+'.csv'))
  assert x['peak']<=x['target']+1e-6 and x['residual']<1e-6
  a=dict(rule=r,level=l,ceiling=x['cap'],cost=x['J'],native=x['peak'],bat2=x['K'][1][3])
  assert len(set(j['date'] for j in z))==len(z)==1024
  for group,n in [('train',359),('later',302),('2017',363)]:
   sub=[j for j in z if j['sample']==group];assert len(sub)==n
   bad=[j for j in sub if float(j['grade'])>thr];assert all(float(j['pool_if_failed'])<=float(j['grade'])+1e-6 for j in bad)
   a[group]=len(bad);a[group+'_worst']=max(float(j['grade']) for j in sub)
   a[group+'_local']=sum(float(j['pool_if_failed'])<=thr for j in bad)
  rows.append(a)
  print(name,*[round(a[s],5) for s in ['cost','native','train','train_worst','later','2017','bat2']])
 write('budget',rows)
def weather():
 a=read(d/'weather.csv')
 assert len(a)==16384 and len({(j['date'],j['tie'],j['plan']) for j in a})==len(a)
 data=[];switch=[]
 for s,t in itertools.product(['train','later','2017'],[0.,.25,.50,4.]):
  v={(j['date'],j['plan']):j for j in a if j['sample']==s and float(j['tie'])==t}
  days=sorted({k[0] for k in v});assert len(days)==dict(train=359,later=302,**{'2017':363})[s]
  x=dict(sample=s,tie=t,n=len(days))
  for p in 'PMGU':
   u=[v[k,p]['status'] for k in days]
   x[p]=len(days)-u.count('pass');x[p+'_local']=u.count('local');x[p+'_total']=u.count('total')
   assert x[p]==x[p+'_local']+x[p+'_total']
  for k in days:
   m,g=[v[k,p]['status'] for p in 'MG']
   if (m=='pass')!=(g=='pass'):switch.append(dict(sample=s,tie=t,date=k,M=m,G=g))
  for p,q in ['GM','MG']:x[p+'only']=sum(v[k,p]['status']=='pass' and v[k,q]['status']!='pass' for k in days)
  assert x['G']-x['M']==x['Monly']-x['Gonly']
  data.append(x)
 write('weather_counts',data);write('switch',switch)
def mix():
 rows=[]
 for case,p in itertools.product(['bat','lag_b','lag','warm'],'PG'):
  folder=Path('r30/bat') if case=='bat' else d/'mix'/case
  file=max(folder.glob(p+'*.json'),key=lambda f:int(f.stem[1:]))
  a=load(file);r=list(map(json.loads,file.with_suffix('.jsonl').read_text().splitlines()))
  assert all(u['native'] for u in r) and sorted(u['id'] for u in r)==list(range(100))
  assert a['residual']<1e-6 and all(u['res']<1e-6 for u in r)
  bad=[u for u in r if not u['grade']]
  assert all(u['ratio']>thr and u['ratio_res']<1e-6 for u in bad)
  v=dict(case=case,plan=p,cost=a['objective'],**dict(zip(['CHP','boiler','HP','battery','thermal'],map(sum,zip(*a['K'])))),fail=len(bad),events=' '.join(str(u['id']) for u in bad),worst_fail=max((u['ratio'] for u in bad),default=None))
  rows.append(v);print(v)
 write('portfolios',rows)
def phase():
 a=[load(f) for f in (d/'ac').glob('phase*.json')]
 a.sort(key=lambda r:(r['event'],r['start'],r['hours'],r['plan']))
 assert {(r['event'],r['start'],r['hours'],r['plan']) for r in a}==set(itertools.product([19,21,23,25],range(0,25,3),[12,24,30,36,42,48,54,60,66],'PG'))
 write('phases',a)
 v={(j['event'],j['start'],j['hours'],j['plan']):j for j in a}
 rows=[]
 for ev,h in itertools.product([19,21,23,25],[12,24,30,36,42,48,54,60,66]):
  x=dict(event=ev,hours=h);b=[v[ev,o,h,p] for o in range(0,25,3) for p in 'PG']
  for p in 'PG':
   c=[j for j in b if j['plan']==p]
   for s in ['pass','local','total','heat']:x[p+'_'+s]=sum(j['status']==s for j in c)
   x[p+'_acflag']=sum(not j.get('ac_ok',True) for j in c)
   x[p+'_joint']=sum(j['status']=='pass' and j['ac_ok'] for j in c)
  rows.append(x)
 write('phase_counts',rows)
if __name__=='__main__':
 for cmd in sys.argv[1:] or ['day','weather','mix','phase']:
  {'day':day,'weather':weather,'mix':mix,'phase':phase}[cmd]()
