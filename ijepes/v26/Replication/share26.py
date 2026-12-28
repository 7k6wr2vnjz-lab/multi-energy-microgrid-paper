"""Minimum total budget with free shares. Every feasibility test uses joint dispatch."""
from daily26 import em,dr,dp,sy,A,pd,np,json,Path
dp.sy=sy
import time
def free(k,dates):
 lp=em.LP();K=lp.var(k.shape,lo=k,hi=k);b=lp.var(3,cost=1)
 for d in dates:
  u,_,_=sy.add_day(lp,K,d,'check',budget=None)
  lp.cvar(u,sy.w,limit=0,target=b)
 r=lp.solve();assert lp.last_residual<1e-6
 return r.x[b],lp.last_residual
def check(k,d,b):
 lp=em.LP();K=lp.var(k.shape,lo=k,hi=k)
 u,_,_=sy.add_day(lp,K,d,'check',budget=None)
 t=lp.var(1,cost=1)[0];lp.cvar(u,sy.w,limit=b,target=t)
 r=lp.solve();assert lp.last_residual<1e-6
 return r.fun
def common(k,dates,first):
 active=[first];hist=[]
 while True:
  b,res=free(k,active)
  e=np.array([check(k,d,b) for d in dates])
  hist.append(dict(b=b.tolist(),sum=float(sum(b)),witness=list(map(lambda x:str(em.DATES[x]),active)),max_excess=float(e.max()),res=res))
  if e.max()<=1.e-6:return hist
  nxt=dates[e.argmax()];assert nxt not in active;active.append(nxt)
if __name__=='__main__':
 for pol in 'PGE':
  k=np.array(json.load(open(dr.V10/f'daily_{pol}_screen_plan.json'))['K'])
  for name,ds in [('later',em.TEST),('2015',em.HIND),('train',em.TRAIN)]:
   out=A/f'share_{pol}_{name}.csv';path=out.with_suffix('.json')
   if path.exists():continue
   rows=[]
   for d in ds:
    b,res=free(k,[d]);a=dp.oracle(k,d,None)[0]*dp.TOTAL;c=dp.oracle(k,d,dp.B0 if hasattr(dp,'B0') else dp.B['G'])[0]*dp.TOTAL
    assert np.isfinite([a,c]).all() and a<=sum(b)+1e-6 and sum(b)<=c+1.e-5,(pol,d,a,b,c)
    rows.append(dict(day=str(em.DATES[d]),pooled=a,free=float(sum(b)),fixed=c,b1=b[0],b2=b[1],b3=b[2],res=res))
   tab=pd.DataFrame(rows);tab.to_csv(out,index=False)
   hist=common(k,ds,ds[tab.free.argmax()]);path.write_text(json.dumps(hist,indent=2))
   print(pol,name,tab[['pooled','free','fixed']].max().to_dict(),hist[-1],flush=True)
