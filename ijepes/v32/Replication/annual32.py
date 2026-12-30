"""Annual matched-budget models and independent redispatch checks. Run in a clean replication workspace."""
from daily31 import em,dp,early,metric,weights,base,read30,np,pd,json,Path,ProcessPoolExecutor
import sys
out=Path('r32');out.mkdir(exist_ok=True)
annual=em.System(3,'complete',season=True)
plain=em.System(3,'complete')
econ={int(i):float(w) for i,w,*_ in em.reps(annual)}
assert len(econ)==12 and abs(sum(econ.values())-365)<1e-8
cap=read30('dailyG')['objective']
tol=5e-6
def oracle(k,d,rule,system=annual,b=None):
 lp=em.LP();K=lp.var(k.shape,lo=k,hi=k)
 U,_,_=system.add_day(lp,K,d,'check',budget=None);t=lp.var(1,cost=1)[0]
 if b is None: metric(lp,U,rule,t)
 else:
  V=lp.var(U.shape)
  lp.rows([(V,b[:,None]),(U,-1)],eq=True)
  lp.cvar(V,weights,limit=0,target=t)
 try:r=lp.solve()
 except RuntimeError as ex:
  if 'infeasible' in str(ex).lower():return float('inf')
  raise
 assert lp.last_residual<1e-6
 a=r.x[U]
 u=a.sum(axis=0,keepdims=True)/2 if rule[0]=='P' else a/(dp.B['G'] if b is None else b)[:,None]
 value=max(em.tail(u,weights) if rule[1]=='C' else u@weights)
 assert abs(value-r.fun)<1e-6
 return max(0.,r.fun)
def model(active,rule,limit=cap,recheck=None,target=None,evaluation="GC"):
 lp=em.LP();K=lp.var((3,5),hi=em.CAPMAX,cost=em.ANNCAP)
 t=lp.var(1,hi=(target+1e-7) if target is not None else (1. if limit is None else np.inf))[0]
 for d in dict.fromkeys(list(econ)+active):
  a=d in econ
  u,_,_=annual.add_day(lp,K,d,'econ' if a else 'check',weight=econ.get(d,0),budget=None)
  metric(lp,u[:,1:] if a else u,rule,t)
 if recheck:
  q=lp.var(1)[0]
  for d in recheck:
   u,_,_=annual.add_day(lp,K,d,'check',budget=None)
   metric(lp,u,evaluation,q)
 c=np.concatenate(lp.c)
 if limit is not None:
  # Express annual cost in thousands of CNY for the cost inequality.
  lp.rows([(i,c[i]/1000) for i in np.flatnonzero(c)],limit/1000)
  obj=np.zeros(lp.n);obj[q if recheck else t]=1;lp.c=[obj]
 r=lp.solve();cost=float(c@r.x)
 assert lp.last_residual<1e-6 and (limit is None or cost<=limit+1e-5)
 return r.x[K],cost,float(r.x[t]),float(r.fun),float(lp.last_residual)
def fit(rule):
 active=[int(np.flatnonzero(em.DATES==x)[0]) for x in ('2019-01-15','2019-01-24')]
 for it in range(360):
  k,c,t,_,res=model(active,rule)
  print('fit',rule,it,c,t,res,k.sum(0),flush=True)
  vals=[oracle(k,d,rule) for d in em.TRAIN]
  if max(vals)<=t+1e-6:break
  new=int(em.TRAIN[np.argmax(vals)])
  assert new not in active and new not in econ
  active.append(new)
 else:raise RuntimeError
 assert abs(max(vals)-t)<1e-6
 return dict(rule=rule,cap=cap,cost=c,capital=float((k*em.ANNCAP).sum()),t=t,achieved=max(vals),residual=res,K=k.tolist(),active=active,train=vals,econ={str(em.DATES[k]):v for k,v in econ.items()})
def replay(rule):
 path=out/f'ann_{rule}.json';csv=path.with_suffix('.csv')
 if rule in ('P','G'):
  z=read30('daily'+rule)
 else:
  z=json.loads(path.read_text()) if path.exists() else fit(rule)
  path.write_text(json.dumps(z,indent=2))
 k=np.array(z['K']);rows=[]
 for tag,ds in [('train',em.TRAIN),('later',em.TEST),('2017',early)]:
  for i,d in enumerate(ds):
   u=z['train'][i] if rule=='GC' and tag=='train' else oracle(k,d,'GC')
   total=(z['train'][i] if rule=='PC' and tag=='train' else oracle(k,d,'PC')) if u>1+tol else None
   st='heat' if not np.isfinite(u) else 'pass' if total is None else 'system' if total>1+tol else 'local'
   rows.append([rule,tag,str(em.DATES[d]),u,total,st])
 a=pd.DataFrame(rows,columns='policy sample date grade pool_if_failed status'.split())
 a.to_csv(csv,index=False)
 print(rule,a.groupby('sample').grade.agg(['max',lambda v:sum(v>1+tol)]),flush=True)
 if rule in ('G','P'):
  v=pd.read_csv(f'r30/daily{rule}.csv');b=a.merge(v,on='date')
  assert len(b)==661 and abs(b.grade_x-b.grade_y).max()<1e-5
 if rule in ('PC','PE'):
  failed=a.loc[(a['sample']=='train')&(a.grade>1+tol),'date'].tolist()
  estimates=[]
  for s in failed:
   d=int(np.flatnonzero(em.DATES==s)[0])
   _,c,t,q,err=model(list(dict.fromkeys(z['active']+[d])),rule,cap+1.e-5,[d],z['t'])
   estimates.append([rule,s,z['t'],t,c,q,err]);print('bound',estimates[-1],flush=True)
  pd.DataFrame(estimates,columns='rule date optimum relaxed_risk cost lower_bound error'.split()).to_csv(out/f'bounds_{rule}.csv',index=False)
if __name__=='__main__':
 jobs=sys.argv[2:] or ['PC','GC','PE','GE','G','P']
 with ProcessPoolExecutor(int(sys.argv[1])) as pool:list(pool.map(replay,jobs))
