"""Verify exported numerical evidence without an optimizer or an Internet connection."""
import sys,json,csv,datetime as dt
from collections import Counter
from pathlib import Path
import math
assert __debug__, 'use standard Python without -O'
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'r30'
def rows(f):return list(csv.DictReader((root/(f+'.csv')).open()))
def obj(f):return json.loads((root/(f+'.json')).read_text())
T=1.000005
m=obj('dailyM')
assert abs(m['objective']-300.42092826)<1e-6 and abs(m['peak_train']-m['native_limit'])<1e-6
assert 1.8052<obj('tie')['minimum']<1.80521
assert abs(obj('uniform')['cost']-304.638866)<1e-5
for k,r in zip('MPELG',[(3,0,6),(7,5,14),(4,0,2),(3,0,2),(0,0,4)]):
 a=rows('daily'+k);b=obj('daily'+k)
 assert len(a)==len(set(x['date'] for x in a))==729
 assert tuple(sum(float(x['grade'])>T for x in a if x['sample']==s) for s in ['train','later','2015'])==r
 if k!='M':
  z=next(u for u in rows('annual') if u['plan']==k)
  assert math.isclose(b['capital']+sum(float(x['operating']) for x in a if x['sample']=='train')*365/359,float(z['replay']),abs_tol=.001)
  assert abs(b['objective']-float(z['objective']))<1e-5
ex=rows('extra')
for k,n in zip('PELGUM',[17,11,9,10,2,12]):
 a=[x for x in ex if x['plan']==k and x['sample']=='2017']
 assert len(a)==len(set(x['date'] for x in a))==363 and sum(float(x['grade'])>T for x in a)==n
d=rows('sweep');assert len(d)==3240
key=lambda x:tuple(x[k] for k in 'date critical fuel tie hours'.split())
sets={k:{key(x) for x in d if x['plan']==k and float(x['grade'])<=T} for k in 'PMG'}
assert [len(sets[k]) for k in 'PMG']==[381,433,443] and sets['M']<sets['G']
assert Counter(float(x[3]) for x in sets['G']-sets['M'])=={0.:5,.25:5}
print('Daily comparisons, seasonal costs and the transfer grid passed.')
o=rows('overlap');assert len(o)==900 and Counter(int(x['common_hours']) for x in o)=={72:198,48:582,24:117,0:3}
assert all(x['POOL']==x['GRAD'] for x in o) and sum(x['POOL']=='pass' for x in o)==895
y=rows('feeder2017');assert len(y)==720
dates=sorted({dt.date.fromisoformat(x['date']) for x in y})
assert len(dates)==120 and min((b-a).days for a,b in zip(dates,dates[1:]))>=3
l={};g={}
for p,idx in [('P',l),('G',g)]:
 h=[x for x in y if x['plan']==p]
 assert len(set((x['date'],x['kind']) for x in h))==360
 assert Counter(x['status'] for x in h)=={'pass':356,'heat':4}
 for x in h:
  if x['status']=='heat':assert float(x['heatgap'])>1e-6
  else:
   assert float(x['heatgap'])<=1e-6 and float(x['local'])<=T and float(x['local_res'])<=1e-6
   idx[x['event']]=float(x['local'])
 b=obj('bat/'+p+'0')
 assert abs(b['objective']-{'P':2813472.074,'G':2814360.012}[p])<.001 and b['residual']<1e-6
 z=list(map(json.loads,(root/f'bat/{p}0.jsonl').read_text().splitlines()))
 assert len(z)==len(set(u['id'] for u in z))==100 and all(u['native'] and u['res']<1e-6 for u in z)
 assert [u['id'] for u in z if not u['grade']]==([8,13,19] if p=='P' else [])
assert l.keys()==g.keys() and sum(g[i]<l[i]-5e-6 for i in l)==7 and sum(g[i]>l[i]+5e-6 for i in l)==13
print('Overlaps, 2017 pairs and 200 storage checks passed.')
a=rows('ac')
for k,j,b in [('P',39,34),('G',53,40)]:
 for mode,c in [('ac',j),('acMapped',b)]:
  h=[x for x in a if x['plan']==k and x['mode']==mode]
  assert sorted(int(x['hours']) for x in h)==list(range(1,67))
  assert all((float(x['grade'])>T)==(int(x['hours'])>=c) for x in h)
  assert max(float(x['residual']) for x in h)<1e-6
  if mode=='acMapped':
   assert max(float(x[n]) for x in h for n in ['volt','heat','P','Q','ramp'])<1e-6
   assert max(float(x['load']) for x in h)<=1+1e-6
print('All 264 dispatch and sweep records passed.')
