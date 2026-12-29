"""Same six-hour island on every available date. Re-use only the model definition."""
from daily31 import dr,dp,em,np,pd,json,Path,early,base,read30,G
from concurrent.futures import ProcessPoolExecutor
import sys
sy=em.System(3,'complete');sy.w=np.ones(1)
plans={p:np.array(x['K']) for p,x in [('P',base('P')),('M',read30('dailyM')),('G',base('G')),('U',read30('uniform'))]}
def one(d,k,b,gas):
 lp=em.LP();K=lp.var(k.shape,lo=k,hi=k)
 u,_,_=sy.add_day(lp,K,d,'check',budget=None,gas=gas,scenario_indices=[4])
 if b is not None:
  t=lp.var(1,cost=1)[0];lp.rows([(u[:,0],1),(t,-b)])
 else:
  c=np.zeros(lp.n);c[u.ravel()]=.5;lp.c=[c]
 try:r=lp.solve()
 except RuntimeError as e:
  if 'infeasible' in str(e).lower():return np.inf
  raise
 assert lp.last_residual<1e-6
 return r.fun
def test(arg):
 tag,d=arg
 rows=[];I=np.arange(16,22);sy.ts[4]=I
 sy.g[4][:]=20;sy.g[4][:,I]=0;sy.q[4][:]=4
 for p,k in plans.items():
  last=np.inf
  for tie in [0.,.25,.5,4.]:
   sy.q[4][:,I]=tie
   t=one(d,k,G,1.)
   assert t<=last+1e-6;last=t
   a=one(d,k,None,1.) if np.isfinite(t) and t>1.000005 else np.nan
   assert np.isnan(a) or a<=t+1.e-6
   rows.append([tag,str(em.DATES[d]),p,tie,t,a,'physical' if not np.isfinite(t) else 'pass' if t<=1.000005 else 'total' if a>1.000005 else 'local'])
 return rows
if __name__=='__main__':
 args=[(tag,d) for tag,dates in [('train',em.TRAIN),('later',em.TEST),('2017',early)] for d in dates]
 with ProcessPoolExecutor(int(sys.argv[1])) as pool:
  z=pd.DataFrame([r for rows in pool.map(test,args,chunksize=8) for r in rows],columns='sample date plan tie grade pool_if_failed status'.split())
 z.to_csv('r31/weather.csv',index=False)
 print(pd.crosstab([z['sample'],z.tie,z.plan],z.status))
