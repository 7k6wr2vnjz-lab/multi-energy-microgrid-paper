"""Read the evidence afresh, without using any summary or solver code. Run with assertions on."""
import csv,hashlib,sys,json,math,itertools
from pathlib import Path
from collections import Counter
from datetime import date,timedelta
assert __debug__
A=Path('analysis26')
def load(f):return json.loads((A/f).read_text())
def table(f):return list(csv.DictReader((A/f).open()))
def data(f):return [json.loads(row) for row in (A/(f+'.jsonl')).read_text().splitlines()]
eps=5e-6
def check(r):
 if 'error' in r:raise AssertionError(r['error'])
 if r['heatgap']>1e-6:
  assert r['status']=='heat' and r['agg'] is None and r['local'] is None
  return
 l,a=r['local'],r['agg']
 assert math.isfinite(l) and math.isfinite(a) and -eps<=a<=l+eps
 for k in ('local','agg'):
  if k+'_res' in r:
   assert 0<=r[k+'_res']<=1e-6 and 'Optimal' in r[k+'_message']
  else:assert k=='agg' and l<1e-9 and a==0
 actual='aggregate' if a>1+eps else 'masked' if l>1+eps else 'pass'
 assert r['status']==actual,(actual,r)
def counts(rs):
 return {p:dict(Counter(r['status'] for r in rs if r['plan']==p)) for p in 'PG'}
def paired(f):
 rs=data(f);ind={n*999//99 for n in range(100)}
 ids=set(range(1000))-ind if f=='held' else set(range(1000,1066))
 assert len(rs)==2*len(ids) and set((r['event'],r['plan']) for r in rs)==set(itertools.product(ids,'PG'))
 old={i for z in load('../verification/work/revision_v11/event_sampling_indices.json') for i in z['event_ids']}
 assert len(old)==90 and not(old&ind)
 pairs={}
 for r in rs:
  check(r);i=r['event'];t=r['kind']
  assert r['scope']==f and t==i%3+1 if f=='held' else r['scope']==f and t==(i-1000)%3+1
  assert (r['onset'],r['hours'])==[(18,30),(12,48),(24,36)][t-1]
  assert r['group']==(('S18' if i in old else 'new') if f=='held' else '2015')
  key=(r['date'],t,r['hours'],r['onset'])
  assert pairs.setdefault(i,key)==key
 assert len(set(pairs.values()))==len(ids)
 if f=='hind':
  days=sorted(set(date.fromisoformat(v[0]) for v in pairs.values()))
  assert len(days)==22 and all(d.year==2015 for d in days)
  assert all(b-a>=timedelta(days=3) for a,b in zip(days,days[1:]))
 else:
  for g in ['S18','new']:print(g,counts([x for x in rs if x['group']==g]))
 print(f,len(ids),counts(rs),'closest distance to unit threshold',min(abs(r[k]-1) for r in rs for k in ['local','agg'] if r[k]!=None))
 if f=='held' and Path('results26.json').exists() and '--partial' not in sys.argv:
  z=load('../results26.json')
  for row in z['heldtable'][1:]:
   group={'90':'S18','810':'new','900':None}[row[0]]
   q=[r for r in rs if r['plan']==row[1] and (not group or r['group']==group)]
   c=Counter(r['status'] for r in q);assert list(map(int,row[2:6]))==[c[k] for k in ('pass','heat','aggregate','masked')]
   ls=[r['local'] for r in q if r['local'] is not None]
   assert abs(float(row[6])-max(ls))<=.000051 and abs(float(row[7])-sum(max(0,w-1) for w in ls))<=.000051
def daily():
 for p in 'PGE':
  for g,n in [('train',359),('later',302),('2015',68)]:
   base='share_'+p+'_'+g
   r=table(base+'.csv');assert len(r)==len(set(z['day'] for z in r))==n
   c=load(base+'.json')[-1];assert abs(sum(c['b'])-c['sum'])<1e-6 and min(c['b'])>-1e-6
   assert max(c['res'],c['max_excess'],max(float(x['res']) for x in r))<1e-6
   a,b,d=[max(float(x[k]) for x in r) for k in ('pooled','free','fixed')]
   assert a<=b+1e-6 and b<=c['sum']+1e-6<=d+2e-6
   if p=='P':print(g,'A B C D',a,b,c['sum'],d,c['witness'])
   if (p,g)==('P','train'):assert {i for i in c['witness']}=={'2019-01-15','2019-01-24'}
 j=load('joint.json');assert abs(sum(j['budgets'])-2)<1e-6 and j['master_res']<1e-6
 t=[x for x in table('joint.csv') if x['sample']=='train']
 assert len(t)==359 and max(float(x['excess']) for x in t)<1e-6
 assert sum(float(x['grade'])>1+eps for x in t)==1
 t=table('inc.csv');z=load('inc.json')
 assert len(t)==359 and max(float(v['residual']) for v in t)<1e-6
 i=max(t,key=lambda v:float(v['delta'])); assert i['day']==z['witness'][0] and abs(float(i['delta'])-z['witness'][1])<1e-8
 assert not any(x['fails'] for x in z['validation'].values())
 print('increment',i)
 v=table('legacy.csv');assert len(v)==302 and all(float(x['flat'])>2/3+1e-6 and float(x['tou'])<2/3+1e-6 for x in v)
 total=0
 for p,k in itertools.product(['P','G','cheap'],['foresight','tou','flat','50','70','80','90']):
  v=table(f'prep_{p}_{k}.csv');assert len(v)==len(set(r['date'] for r in v))==370
  for r in v:
   assert float(r['res'])<=1e-6 and r['status']==('exceed' if float(r['ratio'])>1+eps else 'pass')
   if k.isdigit():assert float(r['soc'])>=int(k)/100-1e-6
  total+=len(v)
 print('common history',total)
def durations():
 cert=table('normal.csv');assert len(cert)==20
 for r in cert:
  assert max(float(r[k]) for k in ['res','crit'])<1e-6 and min(float(r[k]) for k in ['up_margin','down_margin'])>=-1e-6
 rows=table('durations.csv'); assert len(rows)==1812
 full={(int(r['event']),r['plan'],int(r['onset']),int(r['hours'])):r['status'] for r in rows}
 assert len(full)==1812
 br=table('breaks.csv');assert len(br)==28
 endpoints=set()
 for b in br:
  key=int(b['event']),b['plan'],int(b['onset']);n=int(b['hi']);assert n==min(66,72-key[2])
  vals=[full[key+(h,)] for h in range(1,n+1)]
  order=[['pass','masked','aggregate','heat'].index(v) for v in vals];assert order==sorted(order)
  endpoints.add(key+(n,))
  for k,level in [('local',1),('agg',2)]:
   v=next((i+1 for i,l in enumerate(order) if l>=level),n+1)
   assert v==int(b[k])
   for u in [v-1,v]:
    if 1<=u<=n:endpoints.add(key+(u,))
 for f in ['bridge','sweep']:
  keys=set()
  for r in data(f):
   check(r);kk=r['event'],r['plan'],r['onset'],r['hours'];keys.add(kk)
   assert r['kind']==3 and full[kk]==r['status']
  print(f,len(keys),'LP or heat checks')
  if f=='bridge':assert endpoints<=keys
 print('duration verification',len(full),Counter(full.values()))
def ac():
 for folder,n in [('ac',20),('acReserve',12),('acMapped',10)]:
  files=list((A/folder).glob('check*.csv')); assert len(files)==n
  for file in files:
   q=table(file.relative_to(A));assert len(q)==72
   r=table(folder+'/'+file.name.replace('check_','guard_ac_'))
   assert len(r)==72 and max(float(x['residual']) for x in r)<1e-6
   assert max(float(x['max_loading']) for x in r)<=1+1e-6
  print('balanced sweep',folder,n)
if __name__=='__main__':
 daily();durations()
 if '--partial' not in sys.argv:
  ac();paired('held');paired('hind')
  if '--hash' in sys.argv:
   for row in Path('SHA256SUMS_v26.txt').read_text().splitlines():
    digest,n=row.split('  ',1);assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==digest,n
   print('v26 manifest verified')
 print('PASS',sys.argv[1:])
