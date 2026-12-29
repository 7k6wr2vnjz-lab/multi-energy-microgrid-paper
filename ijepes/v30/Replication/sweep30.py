from daily30 import em,dr,dp,np,pd,json,Path,W
import inspect,itertools
# Preserve total load. Only replace the two curtailment caps.
s=inspect.getsource(em.System.add_day)
assert s.count('up[:,:,11]=.6*L;up[:,:,12]=.4*L')==1
import textwrap
env=dict(vars(em))
exec(textwrap.dedent(s.replace('up[:,:,11]=.6*L;up[:,:,12]=.4*L','up[:,:,11]=self.frac*L;up[:,:,12]=(1-self.frac)*L')),env)
class One(em.System):
 add_day=env['add_day']
sy=One(3,'complete');sy.w=np.ones(1)
plans={p:np.array(json.load(open(dr.V10/f'daily_{p}_screen_plan.json'))['K']) for p in 'PG'}
plans['M']=np.array(json.load(open(W/'dailyM.json'))['K'])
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
rows=[]
for day in ['2019-01-15','2019-01-24','2020-01-22']:
 d=int(np.where(em.DATES==day)[0][0])
 for share,gas,tie,h in itertools.product([.5,.6,.7],[.8,.9,.95,1.],[0,.25,.5,1,2,4],range(4,9)):
  I=np.arange(16,16+h);sy.ts[4]=I;sy.frac=share
  sy.g[4][:]=20;sy.g[4][:,I]=0;sy.q[4][:]=4;sy.q[4][:,I]=tie
  for p,k in plans.items():
   g=one(d,k,dp.B['G'],gas);a=one(d,k,None,gas) if np.isfinite(g) else np.inf
   assert a<=g+1.e-6
   rows.append([day,share,gas,tie,h,p,g,a,'physical' if not np.isfinite(g) else 'total' if a>1.000005 else 'local' if g>1.000005 else 'pass'])
 df=pd.DataFrame(rows,columns='date critical fuel tie hours plan grade pool status'.split())
 df.to_csv(W/'sweep.csv',index=False);print(pd.crosstab(df.plan,df.status),flush=True)
