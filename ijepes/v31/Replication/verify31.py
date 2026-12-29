"""Read-only recomputation of numerical claims from the delivered records. No solver needed."""
from pathlib import Path
import json,csv,math,itertools,collections,hashlib,sys
if not __debug__:raise RuntimeError('Use Python without -O')
d=Path('r31')
def tab(n):
 with (d/(n+'.csv')).open() as f:return list(csv.DictReader(f))
def j(n):return json.loads((d/(n+'.json')).read_text())
def near(x,y,tol=1.e-6):assert abs(float(x)-float(y))<tol,(x,y)
T=1.000005
def budget():
 b=tab('budget');assert len(b)==24
 defs=[('PE',(60,6,5,3,0,0)),('GE',(60,8,2,0,0,0)),('PC',(7,7,4,3,0,0)),('GC',(0,8,2,0,0,0))]
 for k,nums in defs:
  for level,n in enumerate(nums,start=-1):
   name=k+'_'+str(level);p=j('day/'+name);r=tab('day/'+name)
   a,=[z for z in b if z['rule']==k and int(z['level'])==level]
   assert len(set(x['date'] for x in r))==len(r)==1024
   assert len(p['train_ratio'])==359 and p['residual']<1e-6
   near(p['peak'],max(p['train_ratio']));near(a['native'],p['peak']);near(p['J'],a['cost'])
   if level>=0:
    assert p['J']<=p['cap']+1e-6
    near(p['peak'],p['target']);near(p['cap'],a['ceiling'])
   else:assert p['peak']<=T
   for g,h in [('train',359),('later',302),('2017',363)]:
    z=[x for x in r if x['sample']==g];assert len(z)==h
    bad=[x for x in z if float(x['grade'])>T]
    assert len(bad)==int(a[g])
    near(max(float(x['grade']) for x in z),a[g+'_worst'])
    assert sum(float(x['pool_if_failed'])<=T for x in bad)==int(a[g+'_local'])
    if g=='train':assert len(bad)==n
    if level==2:
     near(a['cost'],300.42092826)
     if g=='train' and k.startswith('P'):assert [x['date'] for x in bad]==['2019-01-15','2019-01-16','2019-01-17']
     if g=='later':assert not bad
     if g=='2017':assert len(bad)==(12 if k.startswith('P') else 10)
   if k[1]=='E' and (k[0]=='G' and level>=0 or level>=2):
    other=j('day/'+k[0]+'C_'+str(level));near(p['peak'],.1*other['peak'])
    for x,y in zip(sum(p['K'],[]),sum(other['K'],[])):near(x,y)
 bounds=tab('optimal_ties')
 for k in ['PE','PC']:
  for i,lo in [(15,1.805),(16,1.308),(17,1.267)]:
   a,=[x for x in bounds if x['rule']==k and x['date']=='2019-01-'+str(i)]
   assert lo<float(a['lower_bound'])<lo+.001 and float(a['residual'])<1e-6
 print('PASS 24 investment models, 24,576 date checks and optimal-face lower bounds')
def weather():
 a=tab('weather');q={(r['date'],float(r['tie']),r['plan']):r for r in a}
 assert len(q)==len(a)==16384
 for r in a:
  g=float(r['grade'])
  if g>T:
   pool=float(r['pool_if_failed']);assert pool<=g+1.e-6
   assert r['status']==('total' if pool>T else 'local')
  else:assert r['status']=='pass'
 dates=sorted({r['date'] for r in a})
 assert len(dates)==1024
 for r,counts in [(0,(43,20,16,7,6,2)),(.25,(8,6,5,0,1,0)),(.5,(7,5,5,0,0,0)),(4,(7,5,5,0,0,0))]:
  fail={p:{t for t in dates if q[t,r,p]['status']!='pass'} for p in 'PMGU'}
  assert tuple(map(len,[*fail.values(),fail['M']-fail['G'],fail['G']-fail['M']]))==counts
  if r>=.5:assert all(q[t,r,p]['status']=='total' for p in 'MG' for t in fail[p])
  for row in tab('weather_counts'):
   if float(row['tie'])!=r:continue
   same={t for t in dates if q[t,r,'P']['sample']==row['sample']}
   for p in 'PMGU':assert len(same&fail[p])==int(row[p])
 print('PASS 16,384 deterministic tie tests and all paired outcomes')
def mix():
 z=tab('portfolios');assert len(z)==8
 for a in z:
  pre=Path('r30/bat') if a['case']=='bat' else d/'mix'/a['case']
  f=max(pre.glob(a['plan']+'*.json'),key=lambda f:int(f.stem[1:]))
  plan=json.loads(f.read_text());rows=list(map(json.loads,f.with_suffix('.jsonl').read_text().splitlines()))
  assert sorted(u['id'] for u in rows)==list(range(100)) and all(u['native'] for u in rows)
  assert plan['residual']<1.e-6 and all(u['res']<1.e-6 for u in rows)
  near(a['cost'],plan['objective'])
  for x,k in zip(zip(*plan['K']),['CHP','boiler','HP','battery','thermal']):near(sum(x),a[k])
  bad=[u for u in rows if not u['grade']];assert len(bad)==int(a['fail'])
  if bad:near(max(u['ratio'] for u in bad),a['worst_fail']);assert all(u['ratio']>T for u in bad)
  if a['plan']=='G':assert not bad
 print('PASS eight sensitivity investments and 800 final hourly event audits')
def phases():
 rows=tab('phases')
 D=[12,24,30,36,42,48,54,60,66];q={(int(r['event']),int(r['start']),int(r['hours']),r['plan']):r for r in rows}
 assert len(q)==len(rows)==648 and set(q)==set(itertools.product([19,21,23,25],range(0,25,3),D,'PG'))
 for r in rows:
  if r['status']=='heat':
   assert float(r['heatgap'])>1.e-6 and not r['grade'];continue
  assert float(r['heatgap'])<=1e-6 and float(r['lp_error'])<1.e-6
  t=float(r['grade']);assert t>=float(r['initial'])-1.e-6
  if t>T:
   a=float(r['pool_if_failed']);assert a<=t+1.e-6
   assert r['status']==('local' if a<=T else 'total')
  else:assert r['status']=='pass'
  good=max(float(r[x]) for x in ['volt','pviol','qviol','heatviol','ramp','mismatch'])<=1.e-6 and float(r['loading'])<=1.000001
  assert good==(r['ac_ok']=='True')
  if good:assert float(r['vmin'])>=.949999 and float(r['vmax'])<=1.050001
 for r in tab('phase_counts'):
  for p in 'PG':
   sub=[q[int(r['event']),s,int(r['hours']),p] for s in range(0,25,3)]
   for k in ['heat','pass','total','local']:assert int(r[p+'_'+k])==sum(x['status']==k for x in sub)
   assert int(r[p+'_joint'])==sum(x['ac_ok']=='True' and x['status']=='pass' for x in sub)
   assert int(r[p+'_acflag'])==sum(x['ac_ok']=='False' for x in sub)
 assert len(tab('grid'))==8
 for x in tab('grid'):assert float(x['residual'])<1e-6 and float(x['pmin'])>=0 and float(x['pmax'])<5000 and float(x['qabs'])<3000
 for p,n in [('P',2),('G',7)]:assert sum(q[19,s,36,p]['status']=='pass' for s in range(0,25,3))==n
 print('PASS 648 chronological tests and eight intact schedules')
 print('  classifications',dict(collections.Counter(x['status'] for x in rows)),'AC flags',sum(x['ac_ok']=='False' for x in rows))
if __name__=='__main__':
 for k in sys.argv[1:] or ['budget','weather','mix','phases']:
  {'budget':budget,'weather':weather,'mix':mix,'phases':phases}[k]()
def thermal():
 rows=tab('spillage')
 assert len(rows)==4
 for p in 'PG':
  x,y=[next(r for r in rows if r['case']==a and r['plan']==p) for a in ['lag_b','warm']]
  for s in [x,y]:
   near(.45*float(s['fuel']),float(s['heat'])+float(s['rejection']),1e-4)
   assert float(s['residual'])<1e-6
  near(1.25*float(x['heat']),y['heat'],1e-5)
  obj=float(y['cost'])-float(x['cost']);near(obj,-1957.31,.005)
  near((float(x['rejection'])-float(y['rejection']))*.001,1978.60,.005)
  decomp=j('heat')[p]
  near(decomp['objective_change'],obj,1e-4);near(decomp['capacity_cost_increase'],21.24,.005)
 print('PASS heat balances and annual repricing at four fixed portfolios')
def alternate():
 bad=[r for r in tab('phases') if r['ac_ok']=='False']
 for row in bad:
  suffix='_'.join(row[k] for k in ['event','start','hours','plan'])
  a=j('alternate/alt_'+suffix);b=j('alternate/detail_'+suffix)
  near(a['original_grade'],row['grade'])
  assert a['reserve_kvar']==math.ceil(max(float(row['maxdq']),float(row['dq'])))+2
  for test in [a,*b]:
   assert test['lp_error']<1e-6
   good=max(test[x]for x in ['volt','pviol','qviol','heatviol','ramp','mismatch'])<=1.e-6 and test['loading']<=1.000001
   assert good==test['ac_ok']
  if suffix=='21_0_60_G':near(a['grade'],11.0421,.00005);near(b[0]['grade'],.8278,.00005);assert b[0]['ac_ok']
 print('PASS directional and symmetric replays for',len(bad),'flagged cases')
if __name__=='__main__' and len(sys.argv)==1:
 thermal();alternate()
