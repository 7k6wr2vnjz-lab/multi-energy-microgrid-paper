"""Investment and matched-budget experiments. Execute from the expanded replication directory."""
from daily26 import dp,em,dr,np,pd,Path,json
import sys,time,os
from concurrent.futures import ProcessPoolExecutor
out=Path('r31/day');out.mkdir(exist_ok=True,parents=True)
def base(k):return json.loads((dr.V10/f'daily_{k}_screen_plan.json').read_text())
def read30(n):return json.loads(Path('r30',n+'.json').read_text())
j0,j1,j2=base('P')['objective'],base('G')['objective'],read30('uniform')['cost']
caps=[j0,(j0+j1)/2,j1,(j1+j2)/2,j2]
# Shaped early profiles, with all load scales and the three priority allowances frozen.
df=pd.read_csv('r30/year.csv',index_col=0)
early=np.arange(len(em.X),len(em.X)+len(df)//24)
em.X=np.concatenate((em.X,df.values.reshape(-1,24,3,3).transpose(0,2,1,3)))
em.DATES=np.r_[em.DATES,pd.to_datetime(df.index,utc=True)[::24].strftime('%Y-%m-%d').to_numpy()]
sy=dp.sy=em.System(3,'complete')
G=dp.B['G'];weights=sy.w
def metric(lp,U,rule,t):
 if rule[0]=='P':
  v=lp.var((1,len(weights)))
  lp.rows([(v[0],2)]+[(x,-1) for x in U],eq=True)
 else:
  v=lp.var(U.shape)
  lp.rows([(v,G[:,None]),(U,-1)],eq=True)
 if rule[1]=='C':lp.cvar(v,weights,limit=0,target=t)
 else:lp.rows([(v[:,i],w) for i,w in enumerate(weights)]+[(t,-1)])
def oracle(k,d,rule):
 lp=em.LP();K=lp.var(k.shape,lo=k,hi=k)
 U,_,_=sy.add_day(lp,K,d,'check',budget=None);t=lp.var(1,cost=1)[0]
 metric(lp,U,rule,t)
 r=lp.solve();assert lp.last_residual<1e-6
 a=r.x[U]
 u=a.sum(axis=0,keepdims=True)/2 if rule[0]=='P' else a/G[:,None]
 val=max(em.tail(u,weights) if rule[1]=='C' else u@weights)
 assert abs(val-r.fun)<1e-6
 return max(0.,r.fun)
def master(active,rule,cap=None,target=1.):
 lp=em.LP();K=lp.var((3,5),hi=em.CAPMAX,cost=em.ANCHOR)
 t=lp.var(1,hi=target if cap is None else np.inf)[0]
 for d in [em.ANCH]+active:
  a=d==em.ANCH
  u,_,_=sy.add_day(lp,K,d,'econ' if a else 'check',weight=int(a),reserve=a,emcap=350 if a else None,rho=.02 if a else 0,budget=None)
  metric(lp,u[:,1:] if a else u,rule,t)
 c=np.concatenate(lp.c)
 if cap is not None:
  lp.rows([(j,c[j]) for j in np.flatnonzero(c)],cap)
  v=np.zeros(lp.n);v[t]=1;lp.c=[v]
 r=lp.solve();assert lp.last_residual<1e-6
 return r.x[K],float(c@r.x),r.x[t],lp.last_residual
def fit(rule,level):
 cap=None if level<0 else caps[level]
 active=[int(np.where(em.DATES==d)[0][0]) for d in ['2019-01-15','2019-01-24']]
 for iteration in range(360):
  k,j,t,res=master(active,rule,cap)
  if cap is not None and t<1e-8:
   # Break ties with the least cost attaining zero in the restricted problem.
   k,j,t,res=master(active,rule,None,0.)
   assert j<=cap+1e-5
  bound=1 if cap is None else t
  vals=[oracle(k,d,rule) for d in em.TRAIN]
  peak=max(vals)
  print(rule,level,len(active),j,t,peak,flush=True)
  if peak<=bound+1e-6:break
  x=int(em.TRAIN[np.argmax(vals)]);assert x not in active+[em.ANCH]
  active.append(x)
 else:raise RuntimeError
 if cap is not None:assert abs(peak-t)<1e-6 and j<cap+1e-6
 return dict(rule=rule,level=level,cap=cap,J=j,target=bound,peak=peak,active=em.DATES[active].tolist(),residual=res,K=k.tolist(),train_ratio=vals)
def trial(arg):
 rule,level=arg
 name=f'{rule}_{level}';js=out/(name+'.json');csv=out/(name+'.csv')
 if csv.exists() and len(pd.read_csv(csv))==1024:return name
 if js.exists():z=json.loads(js.read_text())
 else:
  z=fit(rule,level);js.write_text(json.dumps(z))
 k=np.array(z['K']);rows=[]
 for tag,ds in [('train',em.TRAIN),('later',em.TEST),('2017',early)]:
  for i,d in enumerate(ds):
   u=z['train_ratio'][i] if rule=='GC' and tag=='train' else oracle(k,d,'GC')
   total=(z['train_ratio'][i] if rule=='PC' and tag=='train' else oracle(k,d,'PC')) if u>1.000005 else None
   rows.append([name,tag,str(em.DATES[d]),u,total])
 frame=pd.DataFrame(rows,columns='name sample date grade pool_if_failed'.split())
 frame.to_csv(csv,index=False)
 print('done',name,frame.groupby('sample').grade.agg(['max',lambda v:sum(v>1.000005)]).values.tolist(),flush=True)
 return name
if __name__=='__main__':
 jobs=[(r,l) for l in [-1,2,0,4,1,3] for r in ['PE','GE','PC','GC']]
 with ProcessPoolExecutor(int(sys.argv[1])) as pool:list(pool.map(trial,jobs))
