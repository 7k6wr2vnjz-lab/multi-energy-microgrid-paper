"""New pre-onset experiments and one-site certificates. Use cleaned data."""
import local_increment25 as old
import numpy as np,pandas as pd,sys,json,time,os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
em=old.em;dr=old.dr;dp=dr.dp;sy=old.sy;A=Path('analysis26');A.mkdir(exist_ok=True)
def small():
 lp=em.LP();cost=em.ANCHOR.copy();cost[3]=.5
 K=lp.var((3,5),hi=em.CAPMAX,cost=cost)
 sy.add_day(lp,K,em.ANCH,'econ',weight=1,reserve=True,emcap=350*3/3,rho=.02,budget=em.EPS)
 for day in ['2019-01-24','2019-01-15']:sy.add_day(lp,K,int(np.where(em.DATES==day)[0][0]),'check')
 r=lp.solve()
 return r.fun,r.x[K]
def increment():
 k=np.array(old.D['Net2']['K']);rows=[]
 for d in em.TRAIN:
  lp=em.LP();hi=k.copy();hi[1,0]=em.CAPMAX[0];cost=np.zeros_like(k);cost[1,0]=1
  K=lp.var(k.shape,lo=k,hi=hi,cost=cost)
  if d==em.ANCH:sy.add_day(lp,K,int(d),'econ',weight=0,reserve=True,emcap=350,rho=0,budget=em.EPS)
  else:sy.add_day(lp,K,int(d),'check',budget=em.EPS)
  r=lp.solve();rows.append([str(em.DATES[d]),r.x[K][1,0]-k[1,0],lp.last_residual])
 a=max(rows,key=lambda row:row[1]);k[1,0]+=a[1]
 pd.DataFrame(rows,columns=['day','delta','residual']).to_csv(A/'inc.csv',index=False)
 out=dict(witness=a,objective=old.fixed_objective(k),validation=old.scan(k))
 print(out,flush=True);(A/'inc.json').write_text(json.dumps(out,indent=2))
class PhysicalLP(em.LP):
 def cvar(self,U,*args,**kwargs):
  if U.shape[1]==1:return
  super().cvar(U,*args,**kwargs)
def intact(k,d,policy):
 lp=PhysicalLP();K=lp.var(k.shape,lo=k,hi=k)
 _,v,_=sy.add_day(lp,K,d,'check',scenario_indices=[0],budget=None)
 v=v[0]
 price=em.PRICE if policy=='tou' else np.full(24,.75)
 c=np.zeros(lp.n)
 for j,rate in [(0,.32),(1,.32),(4,price),(5,.015),(6,.015),(7,.015),(8,.015),(11,30),(12,2),(13,.01)]:c[v[:,:,j]]=rate
 lp.c=[c]
 if policy.isdigit():
  lp.rows([(v[:,15:18,9],-1)],-int(policy)/100*k[:,3,None],shape=(3,3))
 r=lp.solve();return r.fun,r.x[v]
def run(args):
 plan,policy=args
 if plan=='cheap':k=small()[1];b=dp.B['E']
 else:k=np.array(json.load(open(dr.V10/f'daily_{plan}_screen_plan.json'))['K']);b=dp.B['G']
 rows=[];start=time.time()
 # Multipliers apply only from interruption onset in this additional experiment.
 for d in np.r_[em.TEST,em.HIND]:
  d=int(d);lp=PhysicalLP();K=lp.var(k.shape,lo=k,hi=k)
  vs=[];us=[];intcost=np.nan;charge=np.nan
  row=dict(plan=plan,policy=policy,date=str(em.DATES[d]),sample='later' if d in em.TEST else '2015')
  try:
   if policy!='foresight':
    intcost,prefix=intact(k,d,policy);charge=prefix[:,15,9].sum()/k[:,3].sum()
   for j in range(1,5):
    s=sy.scenarios[j];a=s['start'];load,res=s['load'],s['res']
    s['load']=np.r_[np.ones(a),np.full(24-a,load)]
    s['res']=np.r_[np.ones(a),np.full(24-a,res)]
    try:U,V,_=sy.add_day(lp,K,d,'check',scenario_indices=[j],budget=None)
    finally:s['load'],s['res']=load,res
    if policy!='foresight':
     lp.rows([(V[0,:,:a,:],1)],prefix[:,:a,:],eq=True)
    us.append(U[:,0]);vs.append(V[0])
   scaled=lp.var((3,4));lp.rows([(scaled,b[:,None]),(np.stack(us,axis=1),-1)],eq=True)
   m=lp.var(1,cost=1)[0];lp.cvar(scaled,sy.w,limit=0,target=m)
   r=lp.solve();assert lp.last_residual<1e-6
   row.update(ratio=r.fun,cost=intcost,soc=charge,res=lp.last_residual,status='exceed' if r.fun>1.000005 else 'pass')
  except RuntimeError as err:row.update(status='unresolved',error=str(err))
  rows.append(row)
 frame=pd.DataFrame(rows);frame.to_csv(A/f'prep_{plan}_{policy}.csv',index=False)
 return (args,round(time.time()-start,1),frame.groupby(['sample','status']).size().to_dict())
if __name__=='__main__':
 v,k=small();print(v,k,k[:,3].sum(),flush=True)
 if sys.argv[1]=='inc':increment()
 else:
  assert abs(v-279.573617)<1e-4 and abs(k[:,3].sum()-115.19783)<1e-4
  todo=[(p,r) for r in ['foresight','flat','tou','50','70','80','90'] for p in ['P','G','cheap'] if not (A/f'prep_{p}_{r}.csv').exists()]
  with ProcessPoolExecutor(2) as ex:
   for x in ex.map(run,todo):print(x,flush=True)
